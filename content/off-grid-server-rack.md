---
title: "What a 75-Watt Server Rack Teaches You About Living Off-Grid"
author: "Thomas"
date: 2026-12-14
image: "static/images/offgrid-battery-vs-grid.svg"
image_alt: "Bar chart of yearly grid use for three battery sizes and for different amounts of solar"
tags: ["homelab", "solar", "energy", "simulation"]
excerpt: "I simulated five years of running my home servers from a 48 V battery. A bigger battery barely helps."
---

One day I would like to run a house off-grid. To learn how, I am starting with something smaller: my home server rack. It draws 74.5 watts on average, day and night, measured over 30 days. That adds up to 1.8 kWh a day and about 655 kWh a year.

The plan is to run the rack from a 48 V battery. The grid becomes the backup, through a charger that switches on when the battery runs low. Solar panels can join later.

Before buying anything I simulated it hour by hour, using weather data for the central Netherlands from 2019 to 2023 from the EU's [PVGIS](https://re.jrc.ec.europa.eu/pvg_tools/en/) service.

## Skip the inverter

My first design was the usual one: a battery, and an inverter making 230 V for the rack. But every device in the rack turns that 230 V straight back into low-voltage DC. The inverter also uses power just by being on.

Feeding the rack directly from the battery at 48 V removes both losses. Without any solar, the simulated inverter design used 206 kWh a year more than plugging the rack into the wall. The DC design used 89 more.

It also removes the switch-over. The battery is always connected, so in a power cut the charger stops and the servers carry on. Telephone exchanges have worked this way for a very long time.

## A bigger battery does not fix winter

Battery size looks like the obvious thing to spend money on. With 1.2 kWp of panels, about three of them, the simulation disagrees:

| Battery | From the grid per year |
|---|---|
| 2.6 kWh | 123 kWh |
| 5.1 kWh | 95 kWh |
| 10.2 kWh | 80 kWh |

Four times the battery saves 43 kWh. Changing the panels does far more:

| Panels (5.1 kWh battery) | From the grid per year |
|---|---|
| none | 746 kWh |
| 0.4 kWp | 303 kWh |
| 0.8 kWp | 154 kWh |
| 1.2 kWp | 95 kWh |
| 2.0 kWp | 47 kWh |

The reason is December. One kWp of panels produces 4.55 kWh a day in June and 0.86 in December, while the rack needs 1.8 every day. A battery carries energy from noon to midnight. It cannot carry it from July to January. Even with 2 kWp, more than a quarter of December's power still comes from the grid.

Meanwhile the summer surplus has nowhere to go. With 1.2 kWp, about 650 kWh a year is thrown away, which is as much as the rack uses.

For a house in the Netherlands the lesson is uncomfortable: whatever the battery, you need a second source for winter, or a roof far larger than summer would suggest.

## Details that only show up when you design it

**The controller must fail safe.** If the unit that switches the charger dies with the charger off, the battery drains and the rack goes down. The relay has to be wired so that no signal means "charge".

**The monitoring cannot be in charge.** My home automation runs on a server in this rack. It can watch the power system, but it must not control it.

**48 V is safe to touch and dangerous to short.** A lithium battery can push thousands of amps into a short circuit, so the main fuse sits right at the battery and every branch has its own breaker.

## Will it pay for itself?

No. Without panels it costs slightly more to run than the wall socket. With panels it would save 560 kWh a year, perhaps €140, against well over €1,500 in parts. I am treating it as tuition.

The simulation assumes a flat 75 W load and a charger efficiency I have not verified. After a full winter with the real thing I will know how wrong it was.
