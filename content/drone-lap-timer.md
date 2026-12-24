---
# Generated from the project README by sync.py. Edit it there, not here.
title: "A Lap Timer That Listens to Drones"
author: "Thomas"
date: 2021-02-13
image: "static/images/drone-timer.jpg"
image_alt: "Two assembled black lap timer boards with an ESP32 and a video receiver module"
tags: ["electronics", "pcb", "esp32", "drones"]
excerpt: "Racing drones broadcast their own video. A small board with a cheap receiver can use that to time every lap."
---

Timing a race car is easy: put a beam across the finish line. A racing drone passes that line at high speed, at any height, and never in the same place twice.

Drones do carry something useful, though. Every pilot flies on a live video signal that the drone sends out all the time. If you put a receiver at the finish gate, the signal gets stronger as the drone comes closer and weaker as it flies away. The peak is the moment it passed.

## The board

I designed a small timer around that idea in the last days of January 2021. By 13 February I had two of them assembled.

- **ESP32.** It does the measuring and has WiFi, so a phone or laptop can show the laps.
- **RX5808.** This is a cheap receiver module for the 5.8 GHz band that analogue drone video uses. It has a pin that outputs the signal strength as a voltage, and that voltage is all the timer needs. The picture itself is ignored.
- **Buzzer**, so you can hear a lap being counted.
- **Battery input** with an XT60 connector. Every drone pilot has a bag full of those batteries.
- **Two power supplies**, 5 volts and 3.3 volts, each with a blue light.

![The schematic of the lap timer](static/images/lap-timer-schematic.png)

One board follows one drone, because one receiver can only listen to one channel at a time.

## Starting from an older board

It took three days to design because I didn't start from nothing. I had already made a board with an ESP32 to control a CNC machine, so the processor, the programming connector and the power supply were there to copy.

It is a good reason to keep old projects tidy. A power supply that worked once is worth more than a better one you still have to test.

## The software

There was no need to write that part. [Chorus32](https://github.com/AlessandroAU/Chorus32-ESP32LapTimer) is an open-source lap timer for the ESP32 with this same receiver. I changed the pin numbers to match my board and set it to a single receiver.

## The hard part

Finding a peak sounds simple until you look at a real signal. It jumps around because of reflections, and the drone's own body blocks the antenna when it turns. A pilot who flies past the back of the gate halfway through the lap also causes a peak, just a smaller one.

So the timer needs a threshold: only count a peak above a certain strength. Set it too low and you get extra laps, too high and you miss real ones. Every track needs its own setting.
