---
title: "Three Years of Designing My Own Keyboards"
author: "Thomas"
date: 2020-10-13
image: "static/images/ergodox-finished.jpg"
image_alt: "Both halves of a finished Ergodox with white cases, black keycaps and coloured lights"
tags: ["electronics", "pcb", "keyboards", "altium"]
excerpt: "From a split Ergodox with a light under every key to a 90-key board with USB-C, all on the same ATmega32U4."
---

I ran a small business called Loch Engineering, designing and assembling custom mechanical keyboards. My keyboard folder holds four boards from 2017 to 2020: two revisions of a split Ergodox, a Nyquist and a design that began as a 75% board and grew into one with 90 keys.

## The split one

I wanted an ergonomic keyboard, and the Ergodox is a well-known split layout with a block of thumb keys on each side. At the time you could only get it through group buys on Massdrop, and the ones I read about had quality problems. So I designed my own, with something you couldn't buy: an addressable APA102 light under every key.

Each half has 38 switches, 38 diodes and 38 lights. An ATmega32U4 reads the keys and talks to the computer over USB. The same circuit board serves as the left half and the right half, so I only had to order one design.

Here is the parts list for one half of revision 1.1, from February 2018:

| Part | Per half |
|---|---|
| Cherry-style switch | 38 |
| 1N4148 diode | 38 |
| APA102 RGB light | 38 |
| 0.1 µF capacitor | 42 |
| ATmega32U4 | 1 |
| 16 MHz crystal | 1 |
| USB protection chip | 1 |
| Micro USB connector | 1 |

The capacitors outnumber the switches. Nearly every light has its own, and that adds up to a lot of tiny parts to place by hand.

![One half of a keyboard while the parts are placed by hand](static/images/ergodox-placing.jpg)

The lights also needed changes to the existing keyboard firmware. That is written in C, which I had never used before. [This short video](https://youtu.be/ZQHLbbsX48s) shows the brightness control and an animation working.

![Finished Ergodox boards in a rack, before the switches go on](static/images/ergodox-rack.jpg)

## What a keyboard costs

I kept a spreadsheet that worked out the price at 1, 10, 50, 100, 500 and 1000 keyboards. It covers electronics, switches and circuit boards, and leaves out the case.

| Keyboards | Parts per keyboard |
|---|---|
| 1 | 167 |
| 10 | 101 |
| 50 | 73 |
| 100 | 70 |
| 1000 | 63 |

One keyboard only uses about 70 worth of parts. The first one costs 167 because nobody sells you 76 diodes and two crystals at a sensible price. You buy the bag of 100, and ten circuit boards when you need two.

Past a hundred keyboards the price hardly drops any further. The switches and lights cost what they cost.

## The bigger one

The 75% board started in 2018 with the same recipe: ATmega32U4, a diode and a light per key. In September 2020 I stretched it to 90 keys and swapped the micro USB connector for USB-C.

This one also got a proper mechanical design. I exported the circuit board to Autodesk Inventor, drew a switch plate and a case around it, and split the case into four pieces to print. The last of those files is from 13 October 2020.

![Layout of the Ergodox board next to a 3D model of the 90-key board](static/images/keyboards-pcb.png)

## What I took from it

Keyboards are a good way to learn circuit boards. The circuit is simple and repeats itself dozens of times, so you get a lot of practice at layout and soldering. A mistake is easy to find too: the key doesn't work, or the lights stop at the one with the bad joint.

It also taught me to do the sums on parts before falling in love with a design.
