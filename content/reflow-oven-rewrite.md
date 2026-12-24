---
# Generated from the project README by sync.py. Edit it there, not here.
title: "My Reflow Oven Could Never Have Switched On"
author: "Thomas"
date: 2020-10-18
image: "static/images/reflow-profile.svg"
image_alt: "Illustrative reflow temperature profile with preheat, soak, reflow and cooling stages"
tags: ["electronics", "esp32", "embedded", "soldering"]
excerpt: "I reopened my 2020 toaster-oven project and found code that did not link, inverted heater logic and no temperature limit."
---

In October 2020 I committed the first code for turning a toaster oven into a reflow oven: a machine that solders a whole circuit board at once by heating it along a precise temperature curve. I made two commits and moved on. Six years later I opened the code again to finish it.

It did not link, because two functions were declared and never written. The heater timing was inverted. The emergency-stop flag started out set, so the heater could never have come on at all. That last bug was a blessing, because nothing in the code checked for a broken temperature sensor or limited how hot the oven could get.

I kept the hardware choices and rewrote the firmware from scratch, with Claude.

*The project started in October 2020. The rewrite is from November 2026.*

## The control part

The controller is an ESP32 with a thermocouple in the oven and a solid-state relay switching the heating elements. A run follows a profile, a series of ramps and holds. If the oven cannot keep up with a ramp, the run waits for it.

The picture at the top shows the general shape; the solder paste's datasheet sets the real numbers.

There are built-in profiles for leaded, lead-free and low-temperature paste, plus two gentle ones for drying and curing. A web page shows the live curve against the planned one and lets me edit profiles. It is compiled into the firmware and needs no internet connection.

A small servo opens the door when heating finishes, so the board cools without me standing next to it.

## Safety rules

An oven that heats itself unattended is a fire risk, so most of the rules below exist to keep the heater off.

A run starts only when someone holds the button on the oven for one second. The web page can choose a profile and stop a run, but it cannot start one. That way the person starting it is standing in front of it.

These switch the heater off and stay latched until cleared:

| Fault | Trigger |
|---|---|
| Thermocouple | No valid reading for 2 seconds |
| Too hot | 270 °C, in any state |
| Overshoot | More than 25 °C above the profile's peak |
| No heat | Full power for 60 seconds with less than 3 °C rise |
| Heating while off | Temperature climbs with the heater commanded off |
| Unexpected restart | The chip rebooted, or lost power, in the middle of a run |

"No heat" looks harmless, but it also catches a thermocouple that has fallen out of the oven. In that case the controller sees a cold sensor and would keep the heater on forever.

"Heating while off" means the relay has failed closed. Software cannot fix that; it can only sound the alarm. A thermal cutout in series with the element and a second relay are on the list, and neither is fitted yet.

## Where it stands

The control code passes its tests against a simulated oven on my PC, and the firmware compiles. It has not run on the real oven. The first power-up will be an empty oven, a separate thermometer, and my hand near the plug.
