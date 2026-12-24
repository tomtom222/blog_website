---
# Generated from the project README by sync.py. Edit it there, not here.
title: "A Signal Decoder on a Tiny RISC-V Chip"
author: "Thomas"
date: 2024-04-19
image: "static/images/dcc-half-bits.svg"
image_alt: "Diagram of DCC track signal with short half-bits for a one and long half-bits for a zero"
tags: ["model-railway", "dcc", "electronics", "risc-v"]
excerpt: "I designed a board in 2024 that listens to the rails and drives three model signals. It still has no firmware."
---

In a folder last touched in April 2024 I found a finished circuit board design: a decoder that reads commands from the rails of a model railway and lights three signals. The schematic, the layout and the manufacturing files are all there. The firmware was never started.

Now that I am writing [my own train control software](seinhuis-train-control.html), I want something on the track for it to talk to.

*I finished the board design in April 2024. The firmware plan is from November 2026.*

## What is on the board

The processor is a WCH CH32V003, a 48 MHz RISC-V chip with 16 kB of flash and 2 kB of RAM. In digital model railways the track carries power and data on the same two rails, so the board takes both from one connector. A bridge rectifier and a 7805 regulator turn the track voltage into 5 V. A resistor divider and a small transistor turn the signal into something the chip can read.

Twelve outputs drive three signal heads with four lamps each: red, orange, green, and a fourth that I believe was meant for the illuminated number box on Dutch signals. I am reading my own schematic from two years ago, so some of this is archaeology.

## Reading the rails

DCC encodes bits in time. The signal flips polarity constantly, and the time between flips says whether a bit is a one or a zero:

| Bit | Half-bit sent | A decoder must accept |
|---|---|---|
| 1 | 58 µs | 52 to 64 µs |
| 0 | 100 µs | 90 to 10,000 µs |

At 48 MHz, the 42 µs between a one and a zero is about 2,000 clock cycles, which is plenty. The signal enters on a pin that I believe can feed a hardware timer, so the chip could timestamp every edge itself and the code would only have to compare numbers.

## What the schematic says I forgot

Reading a board with firmware in mind turns up different problems than designing it did.

There is no button, so there is no way to press "learn" and give the decoder its address. There is also no circuit for the current pulse a decoder uses to answer on a programming track. The address will have to be compiled in at first, and later set over the main track, which needs no answer.

The default serial pins both drive lamps, so debug output must go through the single-wire programming pin.

## The plan

1. Blink all twelve outputs, to prove the toolchain and the board.
2. Capture edges, assemble packets, and print them until a locomotive speed command shows up.
3. Respond to a fixed address.
4. Add signal aspects, with lamps that fade like bulbs.
5. Store the address in flash.

For the toolchain I am leaning towards [ch32fun](https://github.com/cnlohr/ch32v003fun), a minimal open-source framework, over the manufacturer's own environment. A quick search turned up no DCC decoder firmware for this chip to copy from.

Step zero is less technical: finding out whether I ever had the boards assembled.
