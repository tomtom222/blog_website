---
title: "An E-Paper Calendar for the Fridge, Part 1: The Plan"
author: "Thomas"
date: 2026-08-19
image: "static/images/epaper-calendar-mockup.png"
image_alt: "Mock-up of an e-paper screen with four days of appointments on the left, and dinners and a shopping list on the right"
tags: ["e-paper", "esp32", "home-automation", "hardware"]
excerpt: "A battery-powered colour screen for the fridge door, with the calendar on one side and dinner on the other."
---

I want one thing on the fridge that answers two questions: what are we doing this week, and what are we eating?

A tablet could do it, but it needs a cable and it glows all evening. E-paper keeps its picture without using power, and you read it like a printed page. For something that changes a few times a day, that is enough.

*This is the plan. The picture is a mock-up with made-up appointments, and nothing runs on the real screen yet.*

## A screen that found me

In July I had picked a kit with a 13.3 inch colour panel, for about 164 dollars. I hadn't ordered it when a colleague gave me a [Seeed reTerminal E1002](https://wiki.seeedstudio.com/getting_started_with_reterminal_e1002/).

It is a finished device in a metal case, with a 7.3 inch screen that shows six colours: black, white, red, yellow, blue and green. Inside are an ESP32-S3, WiFi and a battery that should last up to three months according to the maker. There are three buttons on it.

Free is a good price, but it did change the plan. The new screen has 800 by 480 pixels, a fifth of what I was drawing for, and it lies on its side. A whole month doesn't fit if you want to read it from across the kitchen. So the left half shows the next few days, and the right half shows dinner and what to buy.

## Fifteen seconds of flashing

Colour e-paper is slow. This panel takes 15 to 20 seconds to draw a new picture, and it can't refresh just a part of itself.

That decides how you use it. There is no clock on it, because a clock would redraw all day. It wakes up a few times a day, gets a new picture, draws it and goes back to sleep. Every extra refresh also costs battery.

## Who draws the picture?

I see two ways to do this.

The first is to let the server at home draw everything. The [recipe planner](recipe-planner.html) already runs there and knows the dinners and the shopping list. It would make one picture of 800 by 480 in six colours, and the screen would only have to fetch it. Laying out a page is easy on a server and tedious on a microcontroller.

The second is [ESPHome](https://esphome.io/), which ties the screen into Home Assistant. That gives me updates over WiFi and the battery level for free, but I'd have to describe the layout line by line.

I hope to combine them: ESPHome on the device, showing a picture that the server made. Whether that works on this colour panel is the first thing to test.

## Still open

- **Which calendar?** Appointments are spread over several accounts, and the screen needs one place to get them from.
- **How does it stay on the door?** The device is 53 millimetres deep and made of metal, so it needs strong magnets or a bracket.
- **How long does the battery last?** I'll measure that with my own schedule.

Part 2 follows when there is something on the real screen.
