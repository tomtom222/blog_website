---
# Generated from the project README by sync.py. Edit it there, not here.
title: "Replacing the Home Screen on My TV"
author: "Thomas"
date: 2026-11-28
image: "static/images/tv-launcher-layout.svg"
image_alt: "Sketch of the TV home screen: selected title on top, rows of films and apps below"
tags: ["software", "android", "kotlin", "self-hosted"]
excerpt: "A launcher for Android TV that shows my own films and apps, and nothing somebody paid to put there."
---

The home screen of a smart TV is an advertising space that also starts apps. I wanted one that shows two things: what I was watching and the apps I use.

On Android TV the home screen is an ordinary app, so you can write your own. I did that at the end of November 2026, in Kotlin, with Claude.

## What is on it

At the top is the selected title, with its artwork, a short description and how many minutes are left. Below that are three rows:

1. Continue watching
2. New films
3. New television

They come from [Jellyfin](https://jellyfin.org), the open-source media server I run at home. The apps have a row of their own. You can hide apps and change their order, and Settings is always the last tile.

If the server is switched off, the launcher keeps showing what it had. A home screen should never greet you with an error message.

## Logging in without a keyboard

Typing a password with a remote control is awful. Jellyfin has a good answer, called Quick Connect. The TV shows a short code, you enter it on your phone where you are already logged in, and the TV is connected.

You don't even have to type the address of the server. The launcher calls out on the home network, "who is JellyfinServer?", and the server answers. That is literally the message it sends.

## Making cheap hardware look good

The processors in TVs are slow, and a blurred full-screen background is a lot of work for them. The trick is to cheat. The launcher shrinks the artwork to 96 by 54 pixels, blurs that and stretches it over the whole screen. A blurry picture has no detail to lose, so nobody can tell.

The selected card grows a little and the others are slightly darkened. From the couch you need to see where you are at a glance.

## Small things you only notice on a TV

The back button does nothing. On a phone it takes you to the previous screen, but there is nothing behind a home screen, and leaving it would show an empty one.

Pressing Home while you are already there jumps to the first title. You press that button when you are lost, so it should always bring you to the same place.

The app has one job left to prove, and that is being used every evening by people who didn't write it.
