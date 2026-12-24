"""Fill the blog from project READMEs.

A project next to this repo takes part when its README.md starts with a comment:

    <!-- blog
    slug: "my-project"
    title: "My project"
    date: 2026-01-31
    image: "docs/images/photo.jpg"
    image_alt: "What the photo shows"
    tags: ["one", "two"]
    excerpt: "One sentence."
    -->

    # My project

    The story, which becomes the post.

    <!-- blog:end -->

    The manual, which stays in the project.

    python sync.py --check    show what would change
    python sync.py            write content/ and static/images/, then run build.py

A project with a problem is reported and skipped as a whole; the exit code is then 1.
Posts without such a README are left alone.
"""
import argparse
import datetime
import ipaddress
import json
import re
import struct
import sys
import zlib
from pathlib import Path
from urllib.parse import unquote

import frontmatter
import yaml

BLOG = Path(__file__).resolve().parent
CONTENT = BLOG / 'content'
IMAGES = BLOG / 'static' / 'images'
POSTS_URL = 'https://blog.loch.au/posts/'
GENERATED = '# Generated from the project README by sync.py. Edit it there, not here.'
REQUIRED = ['slug', 'title', 'date', 'image', 'image_alt', 'tags', 'excerpt']
IMAGE_TYPES = {'.jpg', '.jpeg', '.png', '.gif', '.webp', '.svg'}

COMMENT = re.compile(r'<!--[ \t]*blog[ \t]*\n(.*?)-->', re.DOTALL)
END = re.compile(r'<!--[ \t]*blog:end[ \t]*-->')
MD_IMAGE = re.compile(r'!\[(.*?)\]\((.*?)\)')  # the same pattern build.py uses
HTML_IMAGE = re.compile(r'(<img\b[^>]*?\bsrc=)(["\'])(.*?)\2', re.IGNORECASE)
MD_LINK = re.compile(r'(?<!!)\[(?:[^\]]|!\[.*?\]\(.*?\))*\]\(([^)\s]+)')

SECRET_PATTERNS = [
    ('a password or key', re.compile(
        r'\b(?:password|passwd|pwd|passphrase|wachtwoord|secret|token|api[ _-]?key|\w+_key)\b'
        r'["\'`]?\s*(?:(?::|=|\bis\b)\s*["\'`]?[^\s"\'`]{4,}|["\'`][^\s"\'`]{4,}["\'`])', re.IGNORECASE)),
    ('a login inside a web address', re.compile(r'\w+://[^\s/:@]+:[^\s/@]+@')),
    ('a private key', re.compile(r'-----BEGIN [A-Z ]*PRIVATE KEY')),
    ('an access key', re.compile(
        r'\b(?:gh[pousr]_|github_pat_|glpat-|sk-|xox[abprs]-|AKIA|AIza|eyJ)[A-Za-z0-9_\-]{12,}')),
    ('a long random code', re.compile(
        r'\b(?=[A-Za-z0-9_]*[0-9])(?=[A-Za-z0-9_]*[A-Za-z])[A-Za-z0-9_]{32,}\b')),
]


class Problem(Exception):
    """Something in one project that has to be fixed first."""


# ---------- checks ----------

def check_private(text, where):
    """Stop on private addresses and secrets. The message never repeats the value."""
    for number, line in enumerate(text.splitlines(), 1):
        for quad in re.findall(r'(?<![\d.])\d{1,3}(?:\.\d{1,3}){3}(?![\d.]*\d)', line):
            try:
                address = ipaddress.ip_address(quad)
            except ValueError:
                continue
            if address.is_private and not address.is_loopback:
                raise Problem(f'{where}, line {number}: contains a private IP address')
        if re.search(r'\b(?:f[cd][0-9a-f]{2}|fe80):[0-9a-f:]*:[0-9a-f:]*', line, re.IGNORECASE):
            raise Problem(f'{where}, line {number}: contains a private IP address')
        for kind, pattern in SECRET_PATTERNS:
            if pattern.search(line):
                raise Problem(f'{where}, line {number}: contains what looks like {kind}')


def exif_has_gps(exif):
    """True if an EXIF block (a small TIFF file) points to a GPS section."""
    if exif.startswith(b'Exif\0\0'):
        exif = exif[6:]
    order = {b'II': '<', b'MM': '>'}.get(exif[:2])
    if not order:
        raise ValueError('unreadable EXIF')
    offset = struct.unpack_from(order + 'I', exif, 4)[0]
    count = struct.unpack_from(order + 'H', exif, offset)[0]
    return any(struct.unpack_from(order + 'H', exif, offset + 2 + 12 * i)[0] == 0x8825
               for i in range(count))


def metadata_blocks(data):
    """Yield (is_exif, bytes) for the metadata in a JPEG, PNG or WebP."""
    if data.startswith(b'\xff\xd8'):
        at = 2
        while at + 4 <= len(data):
            if data[at] != 0xff:
                raise ValueError('unreadable JPEG')
            marker = data[at + 1]
            if marker == 0xff:  # padding
                at += 1
                continue
            if marker in (0xda, 0xd9):  # the picture itself starts
                return
            size = struct.unpack_from('>H', data, at + 2)[0]
            block = data[at + 4:at + 2 + size]
            if 0xe0 <= marker <= 0xef or marker == 0xfe:
                yield block.startswith(b'Exif\0\0'), block
            at += 2 + size
    elif data.startswith(b'\x89PNG\r\n\x1a\n'):
        at = 8
        while at + 8 <= len(data):
            size, kind = struct.unpack_from('>I4s', data, at)
            block = data[at + 8:at + 8 + size]
            at += 12 + size
            if kind == b'eXIf':
                yield True, block
            elif kind == b'tEXt':
                yield from png_text(*block.split(b'\0', 1))
            elif kind == b'zTXt':
                name, rest = block.split(b'\0', 1)
                yield from png_text(name, zlib.decompress(rest[1:]))
            elif kind == b'iTXt':
                name, rest = block.split(b'\0', 1)
                text = rest[2:].split(b'\0', 2)[2]
                yield from png_text(name, zlib.decompress(text) if rest[0] else text)
    elif data[:4] == b'RIFF' and data[8:12] == b'WEBP':
        at = 12
        while at + 8 <= len(data):
            kind, size = struct.unpack_from('<4sI', data, at)
            if kind in (b'EXIF', b'XMP '):
                yield kind == b'EXIF', data[at + 8:at + 8 + size]
            at += 8 + size + size % 2


def png_text(name, text):
    """ImageMagick stores EXIF in PNG text as hexadecimal."""
    if name.startswith(b'Raw profile type'):
        raw = bytes.fromhex(b''.join(text.split()[2:]).decode('ascii'))
        yield raw.startswith((b'Exif\0\0', b'II*\0', b'MM\0*')), raw
    else:
        yield False, text


def check_image(path, shown):
    data = path.read_bytes()
    if path.suffix.lower() == '.svg':
        # A content credentials block (a signed origin record) is long codes by nature.
        text = re.sub(r'(<c2pa:manifest\b[^>]*>)[A-Za-z0-9+/=\s]*(</c2pa:manifest>)', r'\1\2',
                      data.decode('utf-8', 'replace'))
        check_private(text, shown)
        return data
    try:
        gps = any(exif_has_gps(block) if is_exif else b'GPSL' in block
                  for is_exif, block in metadata_blocks(data))
    except (ValueError, IndexError, struct.error, zlib.error):
        raise Problem(f'{shown}: the metadata cannot be read, so it cannot be checked for a location')
    if gps:
        raise Problem(f'{shown}: the photo has GPS data in it, remove that first')
    return data


# ---------- one project ----------

def read_project(folder):
    """Return the post of a project, or None when its README is not for the blog."""
    text = (folder / 'README.md').read_text(encoding='utf-8-sig')
    comment = COMMENT.search(text)
    if not comment:
        return None
    if text[:comment.start()].strip():
        raise Problem('the blog comment must be the first thing in the README')
    end = END.search(text, comment.end())
    if not end:
        raise Problem('the line <!-- blog:end --> is missing')
    try:
        meta = yaml.safe_load(comment.group(1))
    except yaml.YAMLError as error:
        mark = getattr(error, 'problem_mark', None)
        raise Problem('the blog comment cannot be read' + (f', near line {mark.line + 2}' if mark else ''))
    if not isinstance(meta, dict):
        raise Problem('the blog comment has no fields')
    missing = [name for name in REQUIRED if not meta.get(name)]
    if missing:
        raise Problem('missing in the blog comment: ' + ', '.join(missing))
    if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', str(meta['slug'])):
        raise Problem('the slug may only have small letters, digits and hyphens')
    if type(meta['date']) is not datetime.date:
        raise Problem('the date must look like 2026-01-31, without quotes')
    if not isinstance(meta['tags'], list):
        raise Problem('tags must be a list, like ["one", "two"]')

    # Line numbers in messages are those of the README.
    check_private(text[:end.start()], 'README.md')

    story = text[comment.end():end.start()].strip()
    heading = re.match(r'# +(.+?) *(?:\n|$)', story)
    if not heading:
        raise Problem('the story must start with the title as a "# " heading')
    if heading.group(1) != str(meta['title']):
        raise Problem('the title in the blog comment and the "# " heading are not the same')
    story = story[heading.end():].strip()

    images = {}

    def take(path):
        """Collect a local image and return its place in the blog."""
        shown = unquote(path)
        source = (folder / shown).resolve()
        if folder.resolve() not in source.parents:
            raise Problem(f'{shown}: the image is outside the project')
        if not source.is_file():
            raise Problem(f'{shown}: the image does not exist')
        if source.suffix.lower() not in IMAGE_TYPES:
            raise Problem(f'{shown}: use a jpg, png, gif, webp or svg image')
        if ' ' in source.name:
            raise Problem(f'{shown}: use an image name without spaces')
        data = check_image(source, shown)
        if images.setdefault(source.name, data) != data:
            raise Problem(f'{shown}: two different images have this name')
        return f'static/images/{source.name}'

    def is_web(path):
        return path.startswith(('http://', 'https://'))

    def md_image(match):
        path, _, title = match.group(2).strip().partition(' ')
        if is_web(path):
            return match.group(0)
        return f'![{match.group(1)}]({take(path)}{" " + title if title else ""})'

    def html_image(match):
        if is_web(match.group(3)):
            return match.group(0)
        # build.py only adjusts markdown images, so this path is already the final one.
        return f'{match.group(1)}{match.group(2)}../{take(match.group(3))}{match.group(2)}'

    for target in MD_LINK.findall(story):
        if not is_web(target) and not target.startswith('mailto:'):
            raise Problem(f'the link to {target} only works inside the project; use a full web address')
    story = MD_IMAGE.sub(md_image, story)
    story = HTML_IMAGE.sub(html_image, story)
    story = story.replace(f']({POSTS_URL}', '](')
    if not is_web(str(meta['image'])):
        meta['image'] = take(str(meta['image']))

    slug = str(meta.pop('slug'))
    lines = ['---', GENERATED]
    for name, value in meta.items():
        if isinstance(value, datetime.date):
            lines.append(f'{name}: {value.isoformat()}')
        else:
            lines.append(f'{name}: {json.dumps(value, ensure_ascii=False)}')
    return {'folder': folder, 'slug': slug, 'story': story, 'images': images,
            'text': '\n'.join(lines + ['---', '', story, ''])}


# ---------- all projects ----------

def drop_copies(posts):
    """Of several copies of one repo (git worktrees), keep the main one."""
    kept, problems = [], []
    for slug in sorted({post['slug'] for post in posts}):
        same = [post for post in posts if post['slug'] == slug]
        if len(same) > 1:
            same = [post for post in same if (post['folder'] / '.git').is_dir()]
        if len(same) == 1:
            kept.append(same[0])
        else:
            problems.append((slug, 'several projects use this slug'))
    return kept, problems


def check_target(post, posts):
    """Never replace a hand-edited post with other text, or an image of another post."""
    target = CONTENT / f'{post["slug"]}.md'
    if target.exists():
        old = target.read_text(encoding='utf-8')
        if GENERATED not in old and frontmatter.loads(old).content.strip() != post['story']:
            raise Problem(f'content/{target.name} was written by hand and has a different story. Put '
                          'its text in the README, or delete that file first if the README is right')
    for name, data in post['images'].items():
        for other in posts:
            if other is not post and other['images'].get(name, data) != data:
                raise Problem(f'{name}: another project has a different image with this name')
        existing = IMAGES / name
        if existing.exists() and existing.read_bytes() != data:
            for page in CONTENT.glob('*.md'):
                if page != target and re.search(rf'static/images/{re.escape(name)}(?![\w.-])',
                                                page.read_text(encoding='utf-8')):
                    raise Problem(f'{name}: another post uses a different image with this name')


def main():
    parser = argparse.ArgumentParser(description='Fill the blog from project READMEs.')
    parser.add_argument('--check', action='store_true', help='only show what would change')
    check = parser.parse_args().check

    posts, problems = [], []
    for folder in sorted(BLOG.parent.iterdir()):
        if folder.resolve() == BLOG or not (folder / 'README.md').is_file():
            continue
        try:
            post = read_project(folder)
            if post:
                posts.append(post)
        except (Problem, OSError, UnicodeDecodeError) as error:
            problems.append((folder.name, error))

    posts, doubles = drop_copies(posts)
    problems += doubles

    ready = []
    for post in posts:
        try:
            check_target(post, posts)
            ready.append(post)
        except Problem as error:
            problems.append((post['folder'].name, error))

    changes = 0
    for post in ready:
        files = {CONTENT / f'{post["slug"]}.md': post['text'].encode('utf-8')}
        files.update({IMAGES / name: data for name, data in post['images'].items()})
        for path, data in files.items():
            old = path.read_bytes() if path.exists() else None
            if path.suffix == '.md' and old is not None:
                old = old.replace(b'\r\n', b'\n')
            if old == data:
                continue
            changes += 1
            action = 'new' if old is None else 'changed'
            print(f'{"would write" if check else "wrote"} ({action}): {path.relative_to(BLOG).as_posix()}')
            if not check:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)

    print(f'{len(ready)} project(s) ready, {changes} file(s) {"would change" if check else "changed"}.')
    for name, error in problems:
        print(f'STOPPED {name}: {error}. Nothing was written for it.', file=sys.stderr)
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
