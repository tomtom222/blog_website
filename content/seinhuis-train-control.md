---
# Generated from the project README by sync.py. Edit it there, not here.
title: "Seinhuis: Writing My Own Train Control Software"
author: "Thomas"
date: 2026-11-21
image: "static/images/seinhuis-drive.png"
image_alt: "Seinhuis drive screen with two trains running automatically on an oval track plan"
tags: ["model-railway", "dcc", "rust", "software"]
excerpt: "Existing software either could not talk to my Arduino command station or was hard to use, so I started a new program."
---

My model railway is some track and an Arduino running [DCC-EX](https://dcc-ex.com/), an open-source command station. I wanted software where I draw the track, put trains on it, and let them run. The closest thing to that, Koploper, does not support DCC-EX. JMRI does, but it comes with four different panel editors and two systems for automatic running.

So I am building my own. It is called Seinhuis, Dutch for signal box, and that is a working title.

## Choosing a framework by looking at it

Before picking a language I had the same screen built six times: in Flutter, Tauri with Svelte, Qt Quick, Avalonia, React, and FastAPI with Datastar. All six were clickable and all six looked too much alike to choose on appearance.

The exercise did settle one thing. The FastAPI version could be opened on a phone and stayed in sync with the PC, and I wanted that. I also wanted one program to install, with no separate server. That led to Rust with Tauri: a small desktop program that also serves its interface to phones on the home network. Scan a QR code and you have a throttle in your hand.

## The command station does not know where the trains are

DCC-EX sends commands to locomotives and reports sensors switching on and off. It has no idea which train tripped a sensor. Seinhuis has to work that out, by tracking each train from block to block.

Automatic running builds on that. A train reserves the next block, waits until every turnout on its route reports the right position, and then leaves. The waiting came out of testing: a moving train could reach a turnout before it had finished moving.

## One drawing for building and driving

![The Seinhuis track planner with an oval divided into coloured blocks](static/images/seinhuis-planner.png)

The planner uses real track parts at real sizes, from systems including Piko, Roco, Märklin, Peco and Kato. I added Minitrix because I own it, and Trix Express because I inherited my grandfather's. The plan produces a shopping list and prints at full size across A4 sheets to use as a template.

One button then divides the same drawing into blocks and turnouts, and it becomes the control panel.

The demo oval was a useful check. Built from Piko's published dimensions, it closes to within 0.1 mm, which would not happen if those numbers disagreed with each other.

## Testing without a railway

Most of the code was written with Claude in a few days, and a simulator made that workable. It speaks the DCC-EX protocol and has a virtual railway behind it, where trains move, trip sensors and derail if a turnout is set wrong. The automated tests run several trains against it and fail if one derails or gets lost.

Later I added support for five other makes of command station, written from their published protocol documents. Four have a simulator. The licence for ESU's ECoS protocol appears to forbid implementing the server side, so that driver has never exchanged a message with anything.

There are now 423 automated tests, a timetable with a fast clock, and a manual in three languages.

## The gap

Seinhuis has never controlled a real train. A simulator written from the same document as the driver can share its misunderstandings, and I expect the first evening with my own Arduino to prove it. Automatic running also needs sensors in the track, and I still have to work out what to use for those.

That evening is next.
