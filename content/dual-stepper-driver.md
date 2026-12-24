---
# Generated from the project README by sync.py. Edit it there, not here.
title: "Two Big Stepper Motors on One Board"
author: "Thomas"
date: 2019-11-08
image: "static/images/stepper-driver-front.jpg"
image_alt: "Assembled green stepper driver board with an ESP32, screw terminals and a large black heatsink"
tags: ["electronics", "pcb", "esp32", "altium"]
excerpt: "A board I designed for a customer: an ESP32, two heavy motor drivers and everything around them that keeps the chips alive."
---

Most hobby projects with stepper motors use a stack of small modules and a lot of loose wires. That is fine on a workbench. In a machine that has to keep working, every loose wire is a future fault.

In the autumn of 2019 I designed a board for a customer that puts it all in one place: the processor, the drivers for two motors, the power supplies and the terminals. By 8 November the first one was assembled.

## What is on it

The processor is an ESP32. The motors are driven by two TB6600HG chips from Toshiba, a type that is popular in small CNC machines. The power input is marked 36 volts, and the board makes its own 5 and 3.3 volts from that.

All connections are screw terminals: power, both motors, a fan, a display, a rotary encoder, two switches and a Hall sensor. You can wire the whole machine with one screwdriver.

![The board from above](static/images/stepper-driver-top.jpg)

## Step, direction, enable

A stepper driver needs three signals. Each pulse on *step* turns the motor a tiny bit, *direction* says which way, and *enable* switches the motor on.

Those signals go through optocouplers, small parts that pass a signal on with light. There are two kinds on the board, because the signals have different needs. The step pulses are fast and get a fast type. The enable signal changes once in a while, so a slow, ordinary one will do.

Each motor has a block of four DIP switches. Three of them set the size of the steps, and the fourth decides what happens after a fault: stay off or try again. A small trimmer sets the current.

## A motor that stands still

A stepper motor draws current even when it isn't moving, because that is how it holds its position. The driver and the motor both get hot from doing nothing.

The TB6600HG has a pin that lowers the current. I added a small circuit that watches the step pulses and controls that pin, so the hardware takes care of it. The software doesn't have to remember.

## Heat and copper

At these currents the circuit board is a component too. The copper is twice as thick as normal, and the production notes say that this is not optional. Thin tracks would act as heaters.

Both driver chips are bolted to one large heatsink along the edge, with a connector for a fan next to it. The board is 90 by 130 mm, and the heatsink decided a good part of that.

## Lights

I put six lights on it, each with one job:

- two blue ones for the 5 and 3.3 volt supplies
- a green one per motor that follows the step pulses
- a red one per motor for a fault

If somebody calls to say that the machine doesn't work, you ask which lights are on. No blue means power, no green means the software isn't sending anything, and red means the driver has shut itself down. That answers most of the question before anyone picks up a screwdriver.

## What I would add

I found no protection against connecting the power the wrong way around when I looked at the schematic again. There is a fuse, but a fuse is slow and chips are not. With screw terminals it is only a matter of time before someone swaps plus and minus, and one extra part would have covered it.
