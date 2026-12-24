---
title: "Building a Motion Platform for My Aviation Degree"
author: "Thomas"
date: 2012-04-30
image: "static/images/motion-platform.jpg"
image_alt: "3D model of the motion platform with three actuators on a triangular base"
tags: ["flight-sim", "aviation", "making", "software"]
excerpt: "My final year project was a machine that tilts with the aircraft in Flight Simulator, driven through a printer port."
---

Most students finish an aviation degree with a report. My final year project at Griffith University was a motion platform: a frame that pitches, rolls and heaves along with the aircraft in Microsoft Flight Simulator X.

## Borrowing a good design

The mechanical design isn't mine. A retired mechanical engineer had built a platform for himself and gave me permission to copy it.

It stands on a triangular base with three identical actuators. Each one is a black box with a motor, a belt, gears and a set of arms that push up a bar. Raise all three and the platform goes up. Raise one side and it rolls, raise the front and it pitches.

![One actuator with its motor, belt, gears and arms](static/images/motion-actuator.jpg)

*The pictures are 3D models I made later. The real one is in the video below.*

I machined most of the parts at home. Gears were beyond me, and a local gear manufacturer made them for free.

## Getting data out of the simulator

I wrote the software in Visual Basic. The simulator has to tell the platform what the aircraft is doing, and for that I used FSUIPC, an add-on that lets other programs read values such as pitch and bank.

My program read those values and sent them to the motors through the parallel port, the wide connector that printers used to have. It was already old-fashioned by then, but it has a big advantage for a beginner: you set a number, and eight pins go high or low. You can check it with a multimeter.

Old folders tell you how a project really went. Next to the main program there are separate testers for the parallel port, the serial port and the converter that turns numbers into a voltage. Every part got its own little program first. I still work that way.

## Did it move?

It did. [Here are 22 seconds of the motion platform in action](https://youtu.be/CaViHj0Yc-M).

## What came out of it

I went to university to fly, and I came home with a commercial licence and a taste for building machines. This project had metalwork, electronics and software in one, and nobody telling me which of the three was my job.

It also made me curious about 3D printers, which are three motors moving something to an exact position. [I built one of those next](diy-3d-printer.html).
