---
title: "Starting a G1000 Cockpit Panel With a Pen and a Scanner"
author: "Thomas"
date: 2022-04-18
image: "static/images/g1000-frame.png"
image_alt: "Hand-traced outline of an LCD panel next to the 3D model of the display frame"
tags: ["flight-sim", "cad", "aviation"]
excerpt: "I needed exact measurements of a bare LCD panel, so I drew around it and put the paper on the scanner."
---

The Garmin G1000 is the pair of big screens you find in many modern small aircraft. It replaces most of the round dials with one display, surrounded by a frame full of buttons and knobs. For my home flight simulator I want one I can touch, and in April 2022 I started on the frame.

## Measuring a screen

The plan is a real LCD panel behind a frame with the right cut-outs. So the frame has to fit the panel, and a bare LCD panel is an annoying thing to measure. It has mounting ears on the corners, small notches in the edges and no straight place to put calipers.

I put it on a sheet of paper and drew around it with a pen. I marked the screw holes through the ears, drew a line of exactly 50 mm in the middle and put the sheet on the scanner.

The line is what makes it work. A scan has no size of its own once it is inside a CAD program. With the line in the picture you stretch the image until 50 mm measures 50 mm, and the rest of the outline follows.

After that I traced the outline in Autodesk Inventor and had the panel as a 3D part.

## The frame

For the front I collected photos of the real unit as a reference. The frame has the opening for the screen, larger holes for the knobs and a row of small ones along the bottom for the softkeys.

The softkeys are the twelve buttons under the screen. Their meaning changes with the page you are on, and the screen shows the current label right above each one. If the spacing is off, the labels don't line up with the buttons, so that row decides the scale of everything else.

Most of the drawing was done in two days, and I last saved it a month later.

## What is missing

There are no electronics yet. It needs buttons, rotary encoders and a small controller that presents itself to the simulator as a joystick. I have built enough keyboards to know that part.

The knobs are the harder half. The G1000 uses double ones, a small knob on top of a larger ring, each turning separately, and most of them can be pressed too. Those encoders exist, but they cost far more than ordinary ones.

The scanner trick is worth remembering. It works for any flat part with an odd shape, and it needs a pen, a ruler and two minutes.
