---
description: Your dashboard — is the bot running, how much is in your accounts, and what it just did.
---

# Overview

![Overview](../.gitbook/assets/overview.png)

## Buttons (top right)

| Button | What it does |
| --- | --- |
| **Check setup** | Lists everything the bot needs (Chrome extension, BetSniper feed, your unit, each bookie, webhook) with a ✅ or ❌ and how to fix it. Start here whenever something seems off. |
| **Refresh balances** | Reads every switched-on bookie's balance right now (it also does this on a timer). |
| **Open folder** | Opens the bot's data folder (settings, bet history, logs, reports). |

## The four cards

* **Auto-betting** — *Running*, *Running · dry-run* or *Paused*, and why. While paused, nothing is bet.
* **Balance** — the total of your linked bookie balances, and how much is in pending bets. If it says **$0.00 — No linked bookie balances**, no bets can be placed: link your bookies (see [Setup](../getting-started/setup.md#step-5-log-in-to-your-bookies-in-chrome)).
* **Today's P/L** — today's profit or loss, how much you've staked and how many bets.
* **Feed** — whether your BetSniper feed is **Live** and how many opportunities it holds. Anything else (logged out, tab closed, Cloudflare check) means betting is on hold until it's fixed. See [BetSniper Feed](betsniper-feed.md#feed-status).

## Bookies table

One row per bookie: its **Mode** (LIVE, Dry-run, Off), **Session** (Linked / Not linked), **Balance**, money in **Pending** bets and **Staked** today.

## Recent activity

The last things the bot did with picks: placed, dry-run, skipped, no-match and so on. Click through to [Activity](activity.md) for the full list and the reasons.

## Footer

Where your data folder is, plus your all-time totals (bets, pending, P/L, ROI).

## Around every page

These are on screen whatever page you're on:

* **Top bar** — your **Balance**, money in **Pending** bets and **Today**'s P/L. The sun/moon button switches light and dark mode. The pill next to the version says whether betting is running or paused.
* **Start betting / Pause** (bottom left) — the main on/off switch for auto-betting. When it's paused, the bot still reads the feed but bets nothing.
* **Red number on Activity** — how many bets were rejected or hit an error today. Go to [Activity](activity.md) to see why.
