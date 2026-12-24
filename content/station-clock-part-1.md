---
# Generated from the project README by sync.py. Edit it there, not here.
title: "Building a Station Clock Around a Sheet of Glass"
author: "Thomas"
date: 2026-09-24
image: "static/images/station-clock-cad.png"
image_alt: "CAD renders of three nested clock axles with toothed pulleys, and of the clock face"
tags: ["clock", "cad", "3d-printing", "build-log"]
excerpt: "I bought one part of a station clock, the glass plate. The housing, the hands and everything that turns them are mine to make."
---

I am building a station clock, and so far I have bought exactly one part of it: the glass plate. Everything else will be made.

The example I have in mind is the kind of clock made by the German company [Telefonbau und Normalzeit](https://www.telefonbau-und-normalzeit.de/), better known by the TN in its logo: a round black housing, a lit face with heavy black bars for the hours, a spade-shaped hour hand, and a red second hand with a ring on it.

This is a work in progress, and most of it still exists only in CAD.

*The design started in September 2026. The latest drawings are from November 2026.*

## It is a big clock

In the current design the housing is 864 mm across and 150 mm deep. The second hand measures 518 mm from tip to tail, and all three hands are 4 mm thick.

At that size, the small movement from a kitchen clock is no help. The hands need proper axles, on proper bearings.

## Three hands, one centre

All clocks with a central second hand share a problem: three hands turn around the same point at three different speeds. The usual answer is to nest the axles. The hour hand sits on a wide hollow tube, the minute hand on a narrower tube inside it, and the second hand on a shaft through the middle.

Mine works the same way. The left half of the picture at the top shows the three axles stepping down in size towards the front. Large locking nuts, in sizes from M25 to M35, are part of the design, and thin shims keep the moving parts from rubbing against each other.

At the back, each axle ends in its own toothed pulley with 80 teeth, made for the GT2 belts found in many 3D printers. The three pulleys are the same diameter but sit on axles of different lengths, so they stack up behind each other and each hand gets its own belt.

I started from an existing pulley model and changed it into three versions, which are exported and ready for 3D printing.

## Where it stands

The hands, the face, the housing, the axles and the bearing mounts are drawn. The main thing left on the mechanical side is finding out how well it all turns once it is made of real material. A 3D-printed axle inside another 3D-printed axle leaves plenty of room for friction.

Next up is turning drawings into parts. I will write part 2 when there is something to photograph.
