---
# Generated from the project README by sync.py. Edit it there, not here.
title: "Rebuilding My Espresso Machine, Part 1: The Software Came First"
author: "Thomas"
date: 2025-06-26
image: "static/images/espresso-ui-overview.png"
image_alt: "Five screens of the espresso controller interface, with a live pressure graph and the settings"
tags: ["espresso", "esp32", "embedded"]
excerpt: "A touch-screen controller for a KitchenAid dual-boiler, written and tested before the machine was opened."
---

There is a KitchenAid dual-boiler espresso machine on my bench, and I want to replace its thermostats and switches with a proper controller: PID on both boilers, a pump that follows a pressure profile, and a screen that shows what the shot is doing. I have not taken a single screw out of it yet. The software already works.

Starting with the software means the control logic gets debugged against a simulated boiler, where a mistake costs nothing. The real one runs on mains voltage.

*I made the first feature and parts lists in June 2025. The software is from November 2026.*

## The controller

The board is a LilyGo T-Display-S3-Long, an ESP32-S3 with a 180 x 640 touch screen. It is about 9 cm long and 3 cm wide, a good shape for the front of a coffee machine. After reserving the pins the display and touch controller need, 13 are left on the header. I estimate the machine needs 8 to 10.

The firmware, which I built with Claude, currently does this:

- Holds both boilers at temperature with PID, with an option to never fire both heaters at once.
- Runs five shot profiles with adjustable pre-infusion, soak, ramp and brew pressure. Pressure can decline towards the end of a shot, and a shot can stop on time or on volume.
- Draws pressure and flow live during the shot.
- Handles flushing, a five-cycle backflush, and reminders for backflushing and descaling.

## A coffee machine that runs on a PC

The control code is plain C++ with no Arduino code in it, so the same code runs on my PC against a simulated machine. The simulator models two boilers, a pump and a puck of coffee. Keyboard shortcuts let me empty the water tank or break a temperature sensor in the middle of a shot.

The controller passes 85 checks this way, covering warm-up, shot shape, volume stop and each of the faults. Another 16 scripted tests tap through the interface. Both firmware builds compile for the board.

The numbers inside the simulator are guesses. I have not measured the boilers or the pump, so every PID value will need tuning again on the real machine.

## Planning for failure

A heater that sticks on is the fault that worries me most. The firmware switches everything off, and waits for me to acknowledge it, when:

- a sensor fails;
- a boiler gets too hot;
- a heater is on and the temperature does not rise;
- a heater is off and the temperature rises anyway;
- the pressure goes too high.

Software cannot open a relay that has welded itself shut. The original thermal fuses therefore stay in series with the heating elements, and each boiler keeps a mechanical thermostat as a hard limit above the software's setpoint.

## What I expect to find inside

According to [a rebuild on the Coffeesnobs forum](https://coffeesnobs.com.au/forum/equipment/brewing-equipment-midrange-500-1500/926662-budget-project-kitchenaid-dual-boiler-gaggia), this machine is a relative of the Gaggia Classic with a second boiler. The Gaggia has a well-known open controller project, Gaggiuino. I searched for an equivalent for this KitchenAid and found none.

Pumps in this class usually vibrate on half-wave mains, which means ordinary DC speed control does not work on them. They are controlled by skipping mains cycles or cutting into each one, and both need a circuit that detects the zero crossing. I own a pump driver, and the first job is finding out whether it can do that.

## Next

Part 2 is the teardown: photographs of every connector, the resistance of both elements, and a hand-drawn diagram of the mains circuit. After that I will fit the sensors and log the machine with its original controls still in charge, before the firmware is allowed to switch anything.
