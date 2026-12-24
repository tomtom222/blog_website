---
# Generated from the project README by sync.py. Edit it there, not here.
title: "A Recipe Planner That Reads Any Website"
author: "Thomas"
date: 2026-08-09
image: "static/images/recipe-shopping-list.svg"
image_alt: "Two recipes in different languages merging into one shopping list line"
tags: ["software", "python", "self-hosted", "ai"]
excerpt: "Paste a link, get a clean recipe in English with metric amounts, and one shopping list for the whole week."
---

Recipe websites bury the recipe under a life story, use cups, or are in a language only one of us reads. I wanted one place where every recipe looks the same, plus a shopping list that adds itself up.

So I built a planner, together with Claude. You paste a link and it saves the ingredients and steps. You put recipes on a week calendar with the number of people, and it makes one shopping list.

*It has been running at home since 9 August 2026. The first import on the live version, described below, is from November.*

## Throwing away the clever part

The first version was built the sensible way. It used a library that knows hundreds of recipe sites, then looked for hidden recipe data in the page, and only asked a language model if both failed. It also had a list of Dutch words for spoons and cloves.

I deleted all of that. The current version strips the page down to plain text and sends it to a language model once, with a description of the exact fields it should return. The program checks the answer against that description and asks again if something is missing.

It is much less code, and it works for sites and languages I never thought of. It also asks more of the model than reading. The same call:

- translates the recipe to English
- converts the amounts to metric and keeps the original in brackets
- gives every ingredient a standard name and a supermarket category

There is a price. Without a key for a language model you can't add recipes at all, where the old version could still manage the well-known sites. And converting a cup of flour to grams is an estimate, which is why the original stays visible.

The model is a setting. Any provider with an OpenAI-compatible interface works, and a small fast one is good enough.

## The shopping list

For the days you pick, the program scales every ingredient to the number of people, converts everything to grams, millilitres or pieces, and adds up what belongs together.

That last step is where the standard names pay off. "Kipfilet" from a Dutch site and "chicken breast" from an American one both become chicken breast, so they end up on one line. The amounts are added by ordinary code. I wouldn't want a language model doing the sums.

You can open every line to see which recipes it came from, which helps when it says you need 1.4 kilos of onions.

## Does it work?

The first import on the live version was a butter chicken. It took 7 seconds and came back with 17 ingredients and 4 steps, all in metric.

Pages that only build their content with JavaScript will probably fail, because the program fetches the plain page and doesn't run a browser. Most recipe sites are fine, since they want to be found by search engines.
