---
# Generated from the project README by sync.py. Edit it there, not here.
title: "Scanning a Whole Drive in Under Two Seconds"
author: "Thomas"
date: 2026-12-04
image: "static/images/disk-scanner.png"
image_alt: "Disk scanner window with a coloured treemap of the repos folder and a list of the largest files"
tags: ["software", "rust", "windows"]
excerpt: "Most disk usage tools open every folder one by one. Reading the file table of the drive directly is a lot faster."
---

When a drive fills up you want to know what is eating it. The classic tools draw a map in which every file is a rectangle, and the big ones jump out. They also take a while, because they open every folder on the drive one after another.

I wrote my own in Rust with Claude, called rdirstat, to see how fast this can go. My C: drive has 1,087,573 files in 395,802 folders. It scans that in 1.8 seconds.

## The shortcut

Windows drives normally use NTFS, and NTFS keeps a list of every file in one place, the Master File Table. Each entry holds the name, the size and a reference to the folder it belongs to.

So you don't have to walk through the folders. You read that one table from start to end and rebuild the tree from the references.

On my C: drive the table is 1.6 GB. Reading it and picking out the entries takes 1.74 seconds, and building the tree out of nearly one and a half million entries takes 0.04.

| Drive | Files | Table | Time |
|---|---|---|---|
| C: | 1,087,573 | 1.6 GB | 1.8 s |
| F: | 380,294 | 526 MB | 9.3 s |

The F: drive has a third of the files and takes five times as long. Nearly all of that time goes into reading the table, so the speed of the drive decides the result.

## The catch

Reading a drive directly needs administrator rights. The program only ever opens it for reading, but it is still a lot to ask. Without those rights it falls back to walking the folders, on all processor threads at once. That is no slouch either: the 145,520 files in the picture took 0.12 seconds, probably helped by Windows still having them in memory.

## Do both ways agree?

I wasn't going to trust a file table reader I wrote myself, so I compared the two methods on `C:\Users`:

| Method | Files |
|---|---|
| File table | 500,205 |
| Walking the folders | 596,193 |

That looked like a bug. The difference is 95,988 files.

It turned out to be hard links. Windows lets one file have several names in different folders. Walking the folders counts every name, so the same data is counted more than once. The file table has one entry per file. I added up the extra names and got exactly 95,988, with zero unexplained differences.

So the fast way is also the more honest one. The walk reported 1.7 GB that doesn't exist.

## The window

The middle shows the map, coloured by file type. On the right is the list of types, and clicking one makes it light up. On the left you can switch between folders and the 300 largest files.

The picture is my own projects folder, and it was a useful first test. A third of the space was debug information from one Rust project.
