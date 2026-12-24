---
# Generated from the project README by sync.py. Edit it there, not here.
title: "Drawing a 2.1 Amplifier With a Valve Up Front"
author: "Thomas"
date: 2019-02-23
image: "static/images/amplifier-blocks.svg"
image_alt: "Block diagram: valve preamp feeding left, right and subwoofer power amplifiers"
tags: ["electronics", "audio", "pcb", "altium"]
excerpt: "Four power chips, two small valves and three power supplies: an amplifier design that still lives only on my screen."
---

In January 2019 I started on an amplifier for two speakers and a subwoofer. It mixes two eras: valves handle the small signal at the front and modern chips do the heavy lifting at the back.

I drew the schematics and most of the circuit boards over about two months. As far as my files show, it was never built.

## The power side

The power comes from the LM3886, a chip that DIY builders have used for decades. It is a complete amplifier in one package, with protection against short circuits and overheating.

The left and right speakers get one chip each and the subwoofer gets two. That is four chips on big heatsinks, and it makes the wiring harder than the circuit. The layout of the ground connections decides whether you hear music or a hum.

## The valve side

The preamplifier uses the 12AU7, a small double valve that is still made today. Two halves in one glass tube is handy for stereo.

Does a valve sound better? It adds a bit of distortion that many people find pleasant, and it glows. I wanted to try it and I won't pretend there was a deeper reason.

## Three power supplies

This is where the mix of old and new gets you. A chip amplifier wants a positive and a negative voltage with a lot of current. A valve wants about 300 volts with hardly any current, plus 6.3 volts for the heater that makes it glow. The small circuits want a tidy 12 volts.

So the power supply became a project of its own, with separate transformers and separate boards.

## Why it stopped

The schematic of the valve supply still carries a note in capitals: NEEDS PORTS. That means the connections to the other sheets were never finished. The parts list is an empty file.

I also think the 300 volts helped. Every circuit I had built until then could, at worst, burn my finger. Capacitors at that voltage can stay dangerous long after you pull the plug. You need a way to discharge them, a closed metal case connected to earth and the habit of measuring before touching.

I would still like to hear it. The sensible order is to build the LM3886 half first, use it with an ordinary preamp, and add the valves when the rest works.
