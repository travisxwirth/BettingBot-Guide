---
description: A Discord ping the moment a bet365 greyhound race goes from SP to real prices.
---

# Dog Price Watch

Watches bet365 greyhound races at the tracks you tick, and pings Discord the moment a race goes from **SP** to **real prices** — with every dog's price. It's **watch only**: it never places a bet.

![Dog Price Watch](../.gitbook/assets/dogs.png)

{% hint style="info" %}
Needs the Chrome extension running and you logged in to bet365 in Chrome. While the watch is on, the extension keeps a **second pinned bet365 tab** open and moves it through the races. Your betting tab isn't touched.
{% endhint %}

## Greyhound price watch

| Setting | What it does |
| --- | --- |
| **Watch** (Off / On) | Turns the watch on or off. The text next to it says what the watch tab is doing. |
| **Speed** (s per page) | How long the watch tab stays on each race page. Shorter = each race is checked more often (with 6 races on SP and 10 s, each one is checked about once a minute). Any number from 0.5 s up — but very short times make bet365 load a page every moment, which it may notice. 5–10 s is a sensible range. |
| **Save** (top right) | Saves the page. |

## Tracks

* Tick a **track** to watch every race there.
* Or open its drop-down and tick **single races**.
* The list comes from bet365's **Racing > Today** and the next day (UK evening meetings show up there). Australian and NZ meetings are left out.
* A ticked track stays ticked on later days. Single races are for that day only.

{% hint style="warning" %}
If the watch is **On** with nothing ticked, it keeps a bet365 tab open but can never ping. Tick something or switch it off.
{% endhint %}

## Races being watched

Every race you're watching: **Track**, **Race**, **Jumps** (start time), **Status** (on SP, or priced) and **Last checked**.

## Recent prices up

Races that went from SP to prices while being watched — the same list that was sent to Discord: **When**, **Race**, **Jumps** and every dog's **Prices**.

The Discord ping is called **Greyhound prices up** (🐕 PRICES UP) and includes an **Open in bet365** link. Turn it on or off in [Settings > Webhook](settings.md#webhook).
