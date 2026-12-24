---
# Generated from the project README by sync.py. Edit it there, not here.
title: "A USB Board for 32 Buttons and 10 Dials"
author: "Thomas"
date: 2017-08-03
image: "static/images/input-board.png"
image_alt: "Render of the InputBoard 10A32D circuit board, with ten analog connectors along the top and four rows of button connectors on the right"
tags: ["electronics", "pcb", "usb", "hardware"]
excerpt: "One small circuit board that connects a panel full of switches and dials to a computer over USB."
---

If you build a control panel, you soon have more switches than a microcontroller has pins. This board is my answer to that. It reads 32 buttons and 10 dials, and connects to a computer with one USB cable.

*This post was written in 2026 from the original design files. The picture is made from the files for the board factory.*

## What is on it

The chip is an ATmega32U4, the same one as on an Arduino Leonardo. It has USB built in, so it can present itself to a computer as a keyboard or a game controller without a second chip.

The board is 90 by 42 millimetres, with a mounting hole in each corner. The ten connectors along the top are for analog inputs, such as potentiometers. The four double rows on the right are for the buttons.

There is also a reset button, a connector for programming the chip, a light for power and one for debugging.

## 32 buttons on 12 wires

Giving every button its own pin would take 32 pins, and the chip doesn't have that many. The buttons are therefore wired as a grid of four rows and eight columns. The chip switches on one row at a time and looks at the columns to see which buttons are pressed. Four plus eight is twelve pins.

A plain grid has a known problem. Press three buttons that form the corners of a rectangle, and the fourth corner seems pressed too, because current finds a way back through the other three.

A diode at every button stops that, since current can then flow in only one direction. Those are the small parts in columns next to the button connectors, 32 of them. Keyboards work the same way, and I used the same trick in [my own keyboards](custom-keyboards.html).

## Two versions

There were two designs. This one is called 10A32D, for 10 analog and 32 digital inputs. The other is the 6A64D, which gives up four dials to make room for 64 buttons.

That swap makes sense when you count pins. Doubling the buttons takes four more rows, so four more pins, and those come from the analog side.

A panel with mostly switches wants the second one. A panel with levers and knobs wants the first.
