---
# Generated from the project README by sync.py. Edit it there, not here.
title: "Turning a Picture Into a Stained Glass Pattern"
author: "Thomas"
date: 2025-11-07
image: "static/images/stained-glass-steps.png"
image_alt: "A simple sailing boat picture and two stained glass patterns made from it"
tags: ["software", "python", "making"]
excerpt: "A small web app that converts a picture to flat pieces of coloured glass, and what I learned from the pieces it gets wrong."
---

A stained glass window is a picture with strict rules. Every piece has one colour, every piece touches its neighbours, and a piece that is too small or too oddly shaped can't be cut from glass.

In November 2025 I made a small web app that takes a picture and follows those rules. You upload an image, move a few sliders and download the pattern as an SVG file.

## The sliders

- **Colours**, from 2 to 10. Every colour is a sheet of glass you have to buy.
- **Pieces**, from 10 to 150. More pieces means more detail and a lot more work.
- **Sides per piece**, from 3 to 10. Fewer sides are easier to cut.
- **Curve**, which bends the straight edges a little.

## How it works

The program is in Python, with Flask for the page and OpenCV for the image work.

1. It lays a grid over the picture and moves every crossing by a random amount, so the pattern doesn't look like bathroom tiles.
2. It cuts each cell into two triangles.
3. It joins neighbouring triangles, similar colours first, until the number of pieces is about what you asked for.
4. It gives every piece the average colour of the picture underneath.
5. It picks the final colours and joins neighbours that ended up the same.

Step 5 took some thought. The usual way to reduce colours is to average them into groups, and that turns a small bright area into mud. I choose colours that are far apart instead, starting with the one that covers the largest area. A small red boat then stays red.

## What the picture shows

At the top is a test picture followed by two results. The middle one asked for up to 60 pieces and 8 colours, the right one for 150 pieces and 10 colours.

You get fewer pieces than you ask for, 20 and 66 here, because of that last joining step. The sky becomes one big sheet, which is what you want.

The right-hand one is recognisable. The mountains and the boat are there, and the white and yellow sails kept their colours. In the middle one the boat is gone.

## What I would change

The problem is step 1. The grid knows nothing about the picture, so the lines of the pattern never follow the lines of the image. The sun is round and gets four squarish pieces.

Someone who designs a window by hand does it the other way around and draws the outlines first. The program should find the edges in the picture, place the points on them and only then divide up the space between. My first plan even said to do it that way, with a proper segmentation method. The grid is what I ended up building.

The other missing part is printing. A pattern is only useful at full size, so it should be split over several sheets of paper with some overlap to line them up.
