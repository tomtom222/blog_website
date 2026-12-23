---
title: "A Lithophane Generator That Never Uploads Your Photos"
author: "Thomas"
date: 2026-12-23
image: "static/images/lithophane-thickness.svg"
image_alt: "Cross-section of a lithophane showing thin bright areas and thick dark areas in front of a light"
tags: ["3d-printing", "privacy", "javascript"]
excerpt: "I wanted to 3D print personal photos without sending them to a website, so the whole generator is one offline HTML file."
---

A lithophane is a photo made of thickness. Print a thin plastic sheet that is thicker where the picture is dark, hold it in front of a lamp, and the image appears. Good websites exist that turn a photo into a printable file. I wanted to print personal photos, and I did not want to send them to someone else's server to do it.

So I made my own, with Claude. It is one HTML file. Double-click it and it opens in a browser, with the internet unplugged if you like.

## Making the promise enforceable

"We don't upload your photos" is a sentence on a web page. I wanted the browser to enforce it.

The file contains no external scripts, fonts or images, and it carries a content security policy that bars the page from making network requests. If a bug or a careless change tried to send something, the browser would refuse. This is the whole rule:

```html
<meta http-equiv="Content-Security-Policy"
      content="default-src 'none'; script-src 'unsafe-inline';
               style-src 'unsafe-inline'; img-src blob: data:;
               form-action 'none'; base-uri 'none'">
```

It is a good pattern for any small tool that handles private files.

## From one shape to many

The first version copied the basics: a flat sheet, 100 mm wide, between 0.8 and 2.8 mm thick. Then I kept thinking of things to print:

- curved sheets that stand up by themselves;
- cylinders and lanterns that fit over an LED tea light;
- a light box with a pocket for the picture and pegs to wind an LED string around;
- prints in two to six colours, with a list of the heights at which to change filament.

The strangest one is a globe. We have Turkish lamps with round glass shades that have a neck at each end, and I wanted a printed replacement with a photo wrapped around it. A flat photo does not fit on a ball. Towards the top and bottom the ball gets narrower, so the program offers a choice: keep the photo's proportions and lose its corners, or squeeze the whole photo in.

## Will it print?

A slicer needs a closed solid, and a mesh with a hole in it can fail in confusing ways. The test for that is simple: in a watertight model, every edge is shared by exactly two triangles. I ran it on more than 200 combinations of shapes and settings, and all of them passed.

That proves the files are sound. It says nothing about how they print, because I have not printed one yet. The clearances for the light box are estimates, the globe's dimensions are placeholders until I measure our lamps, and near its necks the globe leans about 64 degrees from vertical, well past the 45 that printers usually manage without support.

First on the printer is the test strip, a small piece that steps from the thinnest setting to the thickest. It should show how much light my filament lets through before I spend hours on a photo.
