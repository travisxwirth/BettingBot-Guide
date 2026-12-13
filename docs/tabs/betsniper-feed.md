---
description: Every pick from your BetSniper page, and what the bot did with each one.
---

# BetSniper Feed

This page is the bot's copy of your BetSniper **Top-Down EV** page. Every pick that shows there shows here, with what the bot did about it.

![BetSniper Feed](../.gitbook/assets/feed.png)

## How picks get here

* The Chrome extension copies what your BetSniper tab is already showing. The bot never asks BetSniper for anything itself, and it's never faster than your page.
* It also picks up BetSniper's **Benchmark** and **Line-out** picks, and shows each pick once with its best EV.
* So **your BetSniper filters decide what the bot sees.** Keep the Top-Down EV tab open in Chrome.

## Feed status

The pill under the title shows how the feed is:

| Status | What it means | What to do |
| --- | --- | --- |
| **Live** | Picks are coming in. | Nothing. |
| **Waiting for the BetSniper tab** | The bot hasn't heard from your BetSniper tab yet. | Open BetSniper's Top-Down EV page in Chrome. |
| **No updates** | The tab stopped sending picks. | Check the tab is open and not frozen. |
| **BetSniper tab closed** | No BetSniper tab is open. | Open it (the extension reopens it if you've left that on). |
| **Logged out of BetSniper** | BetSniper logged you out. | Log back in in Chrome. |
| **Cloudflare check** | BetSniper is showing Cloudflare's "Verify you are human" check. | Tick it yourself in the BetSniper tab. You get a ping if it's still there after 3 minutes. |
| **Feed format changed** | BetSniper changed its page and the bot can't read it. | Tell the bot owner. |
| **Resyncing** | The bot restarted and is catching up. | Wait a moment. |

{% hint style="warning" %}
**Anything other than Live puts betting on hold.** The bot won't bet from an out-of-date list.
{% endhint %}

If BetSniper's list stays **empty for 3 minutes**, the bot refreshes the BetSniper tab by itself (then again every 3 minutes while it stays empty).

A **DRY RUN** pill next to it means no real bets are being placed.

## The table

| Column | Meaning |
| --- | --- |
| **Seen** | When the pick first appeared. |
| **EV %** | BetSniper's edge at the odds it saw. |
| **Event / Market / Selection** | The bet. |
| **Bookie** | Where BetSniper found the price. |
| **Odds / Fair** | The bookie's odds and BetSniper's fair (no-margin) odds. |
| **Stake** | What the bot would stake: dollars and units, e.g. `$50 / 1u`, or **Skip** if your settings give it no stake (e.g. outside your odds range). Hover for how it was worked out. |
| **Starts** | Kick-off time, or **LIVE** if it's in play. |
| **Result** | What the bot did — see below. Hover for the full reason. |
| **Match** | How sure the bot is it found the right bet at the bookie — see below. |

### Result

| Result | Meaning |
| --- | --- |
| **placed** | Bet placed. |
| **dry-run** | Would have been placed (DRY RUN on, or the bookie is on Dry-run). |
| **below min EV** | At the bookie's live price, the EV is under your minimum. |
| **skipped** | Not bet because of one of your settings (a rule, a limit, one-bet-per-game, odds range…). Hover to see which. |
| **no-match** | The bot couldn't find this exact bet at the bookie (e.g. a different line). |
| **alert-only** | Found something, but not sure enough it's the same bet — so it pings you instead of betting. |
| **pending** | Waiting (e.g. the bookie's balance hasn't loaded yet). It's retried automatically. |
| **listed at start** | It was already in the list when the bot started, and **Skip picks already listed** is on. |
| **rejected / error** | The bookie refused the bet, or something went wrong. See [Activity](activity.md). |

### Match

* **exact / high** — sure enough to bet.
* **medium / low** — not sure enough: **alert-only**, never bet automatically.
* **none** — not found.

Only exact or high matches are ever bet. The line has to be exactly the same (Over 4.5 is never bet as Over 5.5).

## The panel underneath

Click a pick to see **how it matched** at the bookie: the event the bot found, the market and selection it picked, the live price, and why it did or didn't bet.

## Right-click a pick

* **Test this pick at *bookie* (dry run, nothing is placed)** — matches the pick and goes as far as the bet slip, ignoring your filters, EV, limits and pause. Never places a bet. It shows in [Activity](activity.md) as **TEST**. Handy for checking a bookie works.
* **bet365 only: Place a REAL $0.20 test bet at bet365…** — places a real 20-cent bet to prove bet365 betting works end to end. It asks you first.

## Buttons (top right)

| Control | What it does |
| --- | --- |
| **All bookies** drop-down | Show one bookie's picks only. |
| **Only my bookies** | Hide picks for bookies you've set to Off. |
| **Check listed picks** | If **Skip picks already listed** is on, picks that were already in the list when the bot started are skipped. Click this to check them now. |
| **Aliases** | Opens the folder with the name-matching files (team, player and league names per bookie). Only needed if the owner asks you to add a name. |
| **Dry-run report** | Writes a report of what the bot matched and why it skipped things (saved in the data folder's `reports`). Useful to send to the owner. |

The line at the bottom shows how many picks are shown, how many are in BetSniper's list, and how many different picks it's seen this session. The table shows the best 50 by EV.
