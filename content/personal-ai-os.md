---
# Generated from the project README by sync.py. Edit it there, not here.
title: "PAIOS: A Chat Page for My Own Notes"
author: "Thomas"
date: 2026-11-21
image: "static/images/personal-ai-os.svg"
image_alt: "Diagram with two agents: a chat agent that may only write to the inbox, and an inbox agent that may write to the wiki"
tags: ["ai", "self-hosted", "python", "homelab", "software"]
excerpt: "My personal AI platform runs at home, answers from my own notes, and has no web access on purpose."
---

PAIOS stands for Personal AI OS, which is a big name for a chat page. I type a question on my phone, and an AI agent answers from [my own notes](second-brain.html).

It runs on the server at home, behind a login. I built it with Claude. The first version went live in October, and since 21 November it has a real model behind it.

## First, a chat that says nothing useful

The first version had no AI in it. The agent repeated whatever I typed.

That was the plan. Between the browser and the answer sit a login, a database, two live streams and an automatic deploy, and I wanted all of that to work before adding something unpredictable. When the real agent came, the page itself didn't have to change.

One stream carries the conversation. The other shows what the system did: which tool it called, and whether that worked. When an answer looks wrong, that is where I can check what it read.

## I built the agents twice

My first plan was a set of specialists in [n8n](https://n8n.io/), a tool for building automations out of blocks, with a router that picked the right one. I built the router and two of the agents, and then replaced them all before they were ever switched on.

Now there is one [Hermes Agent](https://hermes-agent.nousresearch.com/), an open-source agent from Nous Research. It has a list of tools and chooses for itself, so there is nothing left to route.

The notes sit behind a small service of their own. It searches them by meaning and by word, and it saves each edit as a git commit. That service survived the switch untouched, which convinced me that the tools should be separate from the agent.

## The model doesn't guard the door

You can tell a model "never delete anything", but that is a request. If it has no tool for deleting, it can't.

So the limits are in the code around it:

- The agent has no shell and no access to files on the server. A test stops the deploy if either one is switched on.
- It can only add notes to the inbox folder. The service refuses everything else.
- It has no web access. A web page could contain text that tells the agent to send my notes somewhere, and without the web there is nowhere to send them.

The third one costs something. I can't ask it to look things up. It can save a recipe to the [recipe planner](recipe-planner.html), but only from a link I typed, or one that a separate program found on a few supermarket sites.

## A second agent for the inbox

When a new note lands in the inbox, a second agent files it into the wiki. It may write there, so it gets a different set of limits. It can add to a page or change one passage, but it has no tool for replacing a whole page. That way it can't lose half a page while fixing a line.

It handles each note once, and every edit is a commit I can undo.

## Where it stands

The chat works and answers questions from my notes. The inbox agent is running, but at the time of writing it hasn't filed a real note yet, so I don't know how good it is.

There is one compromise. The index of my notes is made at home, but the passages the agent finds go to a hosted model to write the answer. I accepted that. The code to use a model on my own PC whenever it is switched on is written, and I still have to try it.
