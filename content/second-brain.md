---
title: "A Second Brain That Files Itself"
author: "Thomas"
date: 2026-07-16
image: "static/images/second-brain-flow.svg"
image_alt: "Diagram of one raw source becoming a summary page, which updates pages about concepts, things and projects"
tags: ["ai", "obsidian", "notes", "software"]
excerpt: "My notes live in a folder of plain text files. I choose what goes in, and a language model does the summarising, linking and bookkeeping."
---

I collect links. Pen plotters, model railways, split-flap displays, how to cut a vinyl record. A bookmark tells me where something was, but not why I saved it.

They now live in what people call a second brain. Mine is a folder of text files that I open in [Obsidian](https://obsidian.md/), and the unusual part is that I hardly write in it myself. Claude maintains it.

*I started it on 16 July 2026. The numbers below are from December.*

## The idea

The setup follows a pattern Andrej Karpathy described as an [LLM wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f). I pick the sources and ask the questions. The model does the work that makes people give up on a wiki: summarising, linking pages together and keeping them up to date.

There are four main folders:

- **Raw** holds the sources, saved as I found them. They are never edited.
- **Wiki** holds the pages the model writes: one summary per source, plus pages about concepts and things.
- **Projects** has a page for each thing I'm building or thinking about.
- **Inbox** is for quick notes that still have to be filed.

When I add a source, the model writes the summary and then goes through every page the source touches. An article about plotting may change the page on route planning as well as the page on drawing with a single line.

## The rule book

The whole system is one page of instructions at the top of the folder. It tells the model where things go and what it may not do. These rules matter most:

- Never invent facts. Anything without a source is marked as unverified.
- Never edit a raw source.
- Never delete a page without asking. Mark it as outdated and link to the new one.
- Write real dates. "Last week" means nothing a year later.

Every change is saved in git straight away with a short message, so I can see what changed and undo it.

## What it turned into

By December it held about forty sources. The project pages have grown much faster. The page for this [mail program](mail-client-lines.html) alone is longer than any of the articles I saved.

That is because the pages record decisions. When I come back to the [server rack](off-grid-server-rack.html) after a month, the page says which battery I chose, why, and what is still open. Claude reads the same page before it starts, so I don't have to explain the project again.

Most posts on this blog began there too. The project page supplied the dates and the numbers, including the parts that didn't work.

## The weak spots

The model writes confidently, also when it is wrong. The "unverified" marks help, but only if I read them.

It also writes a lot. The log of changes is over 200 kilobytes, and nobody is ever going to read that from start to finish.

And it only worked at my desk. To ask it something from my phone I needed a chat page, which became [a project of its own](personal-ai-os.html).
