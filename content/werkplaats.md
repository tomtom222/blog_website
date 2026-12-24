---
# Generated from the project README by sync.py. Edit it there, not here.
title: "Werkplaats: A Feature Request Button for Everything I Build"
author: "Thomas"
date: 2026-11-25
image: "static/images/werkplaats-board.png"
image_alt: "The Werkplaats task board with five columns and example tasks for three products"
tags: ["software", "rust", "self-hosted", "web"]
excerpt: "One small program with a task board, and an inbox that fills itself from a button in each of my apps."
---

I have more projects than I can keep in my head. Ideas for them come in from everywhere, and I had no single place to put them.

Werkplaats is Dutch for workshop. It is a web page with a task board, plus a "Feature request" button that I can put in anything I build. Press the button, type a message, and it lands in my inbox.

I built it with Claude, and the first version was working the same day. The tasks in the picture are examples.

## Two halves

The board has five columns: Backlog, Planned, Doing, Review and Done. You drag tasks between them. Nothing new there.

The inbox is why I made it. A request shows which product and version it came from. I can turn it into a new task, add it to an existing one, or dismiss it.

The first product with the button is [Seinhuis](seinhuis-train-control.html), my train control program. Before you send anything, the form shows exactly what will go out: your message, the version, a random number for that installation, and an e-mail address if you want an answer. The number tells me that two requests came from the same copy. It doesn't tell me whose copy it is.

## Two keys

I also wanted to see the open requests inside my own copy of Seinhuis, without giving everyone else that page.

So every product has two keys. The one in every copy can only send. The other is for my own builds and can read that product's requests. The page that shows them isn't in the normal version at all. We checked the built files to be sure.

A key that ships in every copy isn't a secret, because anyone can dig it out. That is why it can only send, and why there is a limit on how many messages one installation or address may send in an hour.

## Two doors

The apps have to reach Werkplaats over the internet. The page where I log in doesn't need to be there.

The program therefore opens two ports. One has the board and the login, and stays on my home network. The other only accepts requests and answers my own builds. It has no pages and no login to attack.

All of it is one Rust program with one database file, and the web pages are packed inside.

## Where it stands

On my own PC the whole route works: a message typed in Seinhuis shows up in the inbox, becomes a task, and can be followed from my own copy. It isn't running on the server yet, so no app that other people have can send anything.

There is no notification when a request arrives, and I can't attach a picture to a task. The next idea is to let an AI agent pick up a task from the board. First I have to decide what it may do there without asking me.
