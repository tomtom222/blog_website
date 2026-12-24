---
# Generated from the project README by sync.py. Edit it there, not here.
title: "A Touch Probe That Runs on Anything from 4.5 to 48 Volts"
author: "Thomas"
date: 2020-03-19
image: "static/images/touch-probe-pcb.png"
image_alt: "Round 35 mm circuit board of the touch probe with the assembled probe model beside it"
tags: ["electronics", "pcb", "cnc", "altium"]
excerpt: "A 3D touch probe for a CNC machine, with a round circuit board, a ruby tip and no microcontroller."
---

A touch probe tells a CNC machine where the workpiece is. You mount it where the cutter normally goes and drive it slowly towards the part. When the tip touches, a signal changes and the machine writes down its position.

In early 2020 I designed one, starting from [a 3D touch probe on Hackaday.io](https://hackaday.io/project/168349-3d-touch-probe). I kept the idea and drew my own body and electronics.

## The mechanical trick

The stylus is an off-the-shelf one with a ruby ball and an M3 thread. It hangs in a holder with three steel dowel pins, 2 mm thick, that rest on 5 mm bearing balls. A spring pushes the holder down.

Three pins on pairs of balls can only sit in one position. Push the stylus from any side and at least one pin lifts off. Let go and the spring puts everything back where it was. That return is what makes the measurement repeatable.

The balls and pins are also the switch. Current runs through all the contacts in a row, so if any one of them opens, the circuit breaks.

## The electronics

I wanted one probe that would work with whatever controller it was plugged into. Some expect 5 volts, others 24, and I chose 48 as the upper limit.

An LM5166 converter takes anything from 4.5 to 48 volts and makes 3.3 volts for the probe's own circuit. A pair of transistors then shifts the output signal back up to the supply voltage, so the controller sees a signal at its own level.

Some controllers want the signal to go high on contact and others want it low. A solder jumper on the board picks which.

There is no microcontroller. Seven transistors do the whole job, including the feedback for the person standing next to the machine:

- four lights around the edge that can be red or green, so the state is visible from any side
- a buzzer

I tried the circuit in the [Falstad simulator](https://www.falstad.com/circuit/circuitjs.html) before drawing the board. It runs in the browser, and you can open a switch with the mouse and watch the current move to the other branch.

## Making it round

The board is a 35 mm disc with a hole in the middle for the shaft, and 43 components on one side. Round boards are awkward. The power converter, its coil and the buzzer all want space, and the lights have to sit evenly around the rim.

I loaded the finished board into Autodesk Inventor and built the probe around it, checking that the buzzer cleared the body. By 19 March 2020 I had drawings for the four turned parts: the body, the bottom cap, the probe holder and a plastic spacer that keeps the contacts insulated from the metal.

## The real thing

I built it, and the ring of lights glows green when the probe is at rest. [This video](https://youtu.be/WhotbvUXp9I) shows it working.

If I made another one I would test the mechanism first, with a multimeter and no electronics at all. How well the pins settle back between the balls decides how good the probe is. The circuit only reports it.
