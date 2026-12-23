---
title: "Teaching a Pen Plotter to Stop Wandering"
author: "Thomas"
date: 2020-06-06
image: "static/images/plotter-game-maps.png"
image_alt: "Six plotter maps of real places drawn as fantasy map, treasure map, tile map, hex board, raised city and dungeon"
tags: ["pen-plotter", "generative-art", "python", "algorithms"]
excerpt: "A portrait needed 124 metres of travel with the pen in the air. Reordering the strokes brought that down to 2.5."
---

I converted a portrait photo to pen strokes for an A4 sheet, and the plotter would have moved 124.2 metres with its pen in the air. After sorting the strokes, that became 2.5 metres. The estimated plot time fell from about 53 minutes to 38.

The plotter is a DIY machine I designed around 2020, with 3D-printed parts and GRBL running on an ESP32. My early software could turn a picture into lines but drew them in whatever order they were generated. Most of a plot would have been spent moving a raised pen, and the project stalled there.

*I designed the plotter in June 2020. The software in this post is from November 2026.*

## Sorting the strokes

Ordering strokes is a version of the travelling salesman problem, with the twist that every stroke can be drawn from either end. The new program, `hatchplot`, does it in three steps:

1. Start somewhere, then keep jumping to the nearest unvisited end of any stroke.
2. Improve that route with 2-opt: pick two jumps, reverse everything between them, and keep the result if it is shorter. This runs until a time limit.
3. If two strokes end within a small gap of each other, optionally leave the pen down and join them.

The third step matters because lifting and lowering a pen takes time too. With joining at 1.5 mm (and a lighter picture setting) the same portrait went from 1,478 strokes to 353. The estimate dropped from about 39 minutes to 22.

## Then it got out of hand

With the route solved, adding drawing styles became cheap. I built this with Claude, and one day in November ended with 100 styles: crosshatching, stippling, single-line portraits, reaction-diffusion, Penrose tilings, slime mould, and a formula plotter that behaves like a small graphing calculator.

The maps are the part I would show someone first. Type a place name and the program fetches it from OpenStreetMap, then draws it as a street plan, a treasure map, a hex board or a dungeon.

![Street map of central Amsterdam drawn in black fineliner with white and green paint pens on kraft paper](static/images/plotter-kraft-map.png)

*Preview of central Amsterdam on kraft paper. Map data here and in the picture at the top © OpenStreetMap contributors.*

Small paper needs less detail. A street map on A5 started at 4,122 strokes, about 34 minutes. A slider that drops side streets and merges neighbouring buildings brought it to 667 strokes and roughly 9 minutes.

## Ink and paint

I plot with fineliners and Posca paint markers, and they behave differently. Ink soaks in and can only darken the paper, so a yellow fineliner disappears on black. Paint sits on top and covers what is below. The preview follows both rules and draws each line at the width of its pen, which shows early when hatching is going to fill in solid.

Paint also makes the order of pens matter. The program can skip any line that a later paint layer would cover anyway.

## What is still missing

A plot. Every time in this post is a software estimate, and the program has not driven the real machine. The pen-up and pen-down commands come from an old G-code file and need checking first. The next post on this should have paper in it.
