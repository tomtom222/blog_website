---
title: "I Built My Own Mail Client, and Every Account Is a Line"
author: "Thomas"
date: 2026-12-06
image: "static/images/mailclient-windows.png"
image_alt: "The mail client on Windows with three demo accounts shown as coloured lines down the message list"
tags: ["software", "dotnet", "android", "design"]
excerpt: "One inbox for all my accounts on Windows and Android, with a look borrowed from a metro map."
---

I like one thing in a mail program: a single inbox for all my accounts. I paid for a permanent licence of a program that did this well, and then a new version came out that my licence didn't cover.

Thunderbird would have solved it for free. I built my own anyway, for the challenge, together with Claude. The first version was working on 6 December 2026.

*Some of what follows, such as groups and push, was added in the two weeks after that.*

## What it does

It runs on Windows and Android from one code base, in .NET with MAUI. It talks directly to the mail providers and has no server in between. You can read, reply, forward, star, archive, delete and search, across all accounts or in one of them.

There are no plugins and no snooze button. I made a list of what I really use, and it was short.

## The lines

The first version worked and looked okay-ish. I asked for three new designs and picked the one called Lines.

Every account is a coloured line that runs down the message list, like a metro map. Every message is a stop on the line of the account it came in on. A filled dot is unread and an open one is read. Accounts are the only thing in the app with a colour, and everything else is black, white or grey.

It looks nice, but it also answers a question that every combined inbox has: which address did this arrive on? You see it without reading anything.

With ten accounts it became spaghetti, so you can now put accounts in a group. A group is one line in the big inbox. Open it, and the line splits into the lines of its accounts.

## Strangers send you HTML

An email is a web page written by someone you don't know. The app removes scripts and forms, and leaves pictures from the internet out until you ask for them. Loading a picture tells the sender that you opened the message.

I tested that with a message full of things that phone home, aimed at a small web server that wrote down every request. Before I clicked "Show pictures" there were none.

## The battery

After a week my phone seemed to use far more power than with my old mail app. There were two silly causes. The screen that shows a message kept redrawing 60 times a second while it was hidden, and the check for new mail kept running after you left the app.

Both now rest when nobody is looking. New mail comes in over a connection that stays open and sleeps until the server has something to say. On the emulator a message arrived within about half a second, and five minutes in the background cost 0.05 seconds of processor time. I haven't measured the difference on a real phone.

## Would I recommend it?

As a way to get a mail program, no. Mail is old, and every provider has its own exceptions. One of my accounts was refused for a day by a server that had already accepted the password, and I still don't know why it changed its mind.

As a project it is great. My real mailboxes are in it now, and when something annoys me I can change it.
