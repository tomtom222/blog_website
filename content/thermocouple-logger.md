---
# Generated from the project README by sync.py. Edit it there, not here.
title: "Eight Thermocouples and Eight Analogue Inputs on One Board"
author: "Thomas"
date: 2020-05-31
image: "static/images/thermocouple-logger.png"
image_alt: "3D view of the logger input board with rows of green screw terminals"
tags: ["electronics", "pcb", "embedded", "altium"]
excerpt: "The input board for a data logger that started as a list of everything you would want to measure on a small jet engine."
---

This board started as a spreadsheet called "setup jet engine controller". It lists what you would want to know about a small turbine while it runs: temperatures up to 1200 degrees, oil and fuel pressure, and a turbine speed of up to 99,999 rpm.

Controlling an engine is a big job. Measuring one is a smaller job that you need first, so in May 2020 I designed the measuring part.

## What it reads

The board is 60 by 100 mm, with screw terminals along one side.

**Eight thermocouples.** A thermocouple gives a few thousandths of a volt, so it needs a special chip. The board in the picture uses a single MAX31856, which reads one thermocouple at 19-bit resolution, with an electronic switch in front that connects the eight inputs in turn. That saves seven expensive chips and costs some speed, because every input has to settle before you can trust the reading. In September I changed the schematic to two of these chips with four inputs each.

**Eight analogue inputs.** These go to an ADS8166, a 16-bit converter with eight channels. They are for pressure sensors and anything else that outputs a voltage.

Every analogue input has its own jumper with three positions: up to battery voltage, up to 5 volts, or grounded when it isn't used. The jumper settings are printed on the board, since I knew I would never find the notes.

## Keeping it quiet

Small signals pick up noise easily. The analogue side gets its supply from its own low-noise regulator, separate from the 3.3 volts for the digital chips. There is also an op-amp in the analogue path.

The board has no processor. All the control lines come out on one 16-pin connector, so any microcontroller can sit on the other end.

## The software

That turned out to be useful, because I changed my mind about the processor. The first code is from 2021 and I came back to it in January 2022, on an STM32F407 board.

The switching code is short, but the order of the steps matters:

```cpp
digitalWrite(mEnablePin, LOW);   // disconnect everything
delay(2);
digitalWrite(mA0Pin, LOW);       // pick the channel
digitalWrite(mA1Pin, HIGH);
delay(2);
digitalWrite(mEnablePin, HIGH);  // connect it
```

Disconnect first, choose, then connect. If you change the channel while it is connected, two thermocouples can be joined for a moment and the reading that follows is wrong.

The last version reads one thermocouple, prints the temperature and blinks a light. It has no logging to a card, and it never got near an engine.

## Where it stands

The hardware is designed and the software proves one channel. The spreadsheet still has a long list below it: speed sensors, fuel pump, ignition and an emergency stop wired directly into the outputs. That last line is the one I would build first if I ever pick up the controller again.
