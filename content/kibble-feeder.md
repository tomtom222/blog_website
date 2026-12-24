---
# Generated from the project README by sync.py. Edit it there, not here.
title: "Moving Kibble With a Printed Screw"
author: "Thomas"
date: 2019-07-04
image: "static/images/kibble-feeder-parts.png"
image_alt: "3D renders of the printed auger screw, funnel and motor mount"
tags: ["3d-printing", "esp32", "embedded", "pets"]
excerpt: "An automatic pet feeder with two printed augers, two stepper motors and an ESP32."
---

Dry pet food is hard to dose. The pieces are all slightly different, they wedge against each other, and they break into crumbs that get everywhere. In the summer of 2019 I designed a feeder that pushes them out with a screw.

## Why a screw

An auger moves a fixed amount per turn. If one turn gives you ten grams, three turns give you thirty, without a scale or a sensor. A trapdoor is simpler, but then the portion depends on how long it stays open and how the kibble happens to fall.

The parts, all drawn in Autodesk Inventor and meant for the 3D printer:

- a funnel that sits under the food container
- the screw
- a mount for the stepper motor
- a cover that keeps food away from the end of the screw
- a lid, with a knob

I drew the screw twice. The first had fine threads, and a day later I made a coarse one with more room between the turns. A thread has to be wider than the biggest piece of kibble, or it grinds the food instead of moving it.

## Two of everything

The feeder has two screws, each with its own motor, so two animals can get different portions from one machine. The controller is an ESP32 driving two stepper drivers.

The settings in the code are in turns of the screw:

```cpp
const float REVERSEREV = 1.00;
const float M1REV = 2.00;
const float M2REV = 10.00;
```

The first number is there for jams. After each portion the screw should turn back once, to take the pressure off any piece that is stuck between the thread and the wall.

There is also one pin that switches the power to both motors. A stepper motor draws current even when it stands still, and a feeder stands still nearly all day.

## Where the code stopped

The last version is from New Year's Eve 2019. It turns both screws slowly one way, then four times as fast the other way, forever. That is a test for the motors and the printed parts.

The function that should feed the animals looks like this:

```cpp
void foodCycle()
{
  //
};
```

It has a good description above it, though.

## What is left to do

It needs a clock, a button for an extra portion and a way to notice that a motor is stuck. Newer stepper drivers can detect a stall by themselves, which would make the last one easy.

I would also weigh what comes out. The idea that every turn gives the same amount is reasonable, but I never wrote down a measurement to prove it.
