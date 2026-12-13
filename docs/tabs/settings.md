---
description: Dry run, notifications, Discord pings, logins, licence, updates — and the Settings check.
---

# Settings

![Settings](../.gitbook/assets/settings_full.png)

Click **Save settings** at the bottom to save the page. (The webhook saves as soon as you change it.)

## Settings check

A health check of **all** your settings (Settings, Bankroll & Limits, Rules, Multis, Dog Price Watch). It lists:

* **Clash** (red) — two settings fight, so one can never do anything, or nothing can be bet. Fix these.
* **Risk** (amber) — allowed, but probably not what you want (e.g. a daily loss cap of only two max-size bets).
* **FYI** (grey) — a setting that does nothing right now (e.g. bet365 import ticked while bet365 is off).

Each line says which page to fix it on. It refreshes when you open Settings or save anything; **Check again** re-runs it. Nothing is changed for you.

When you save Settings, Bankroll & Limits or Multis and the save would **add** a clash or risk, you get a pop-up listing it. You can still save anyway.

## Safety

* **DRY\_RUN: check and log every pick, never place a real bet** — the master switch. While it's on, nothing is ever sent to a bookie, whatever the bookie and multi modes say. Turning it off asks you to confirm.
* **Skip picks already listed when betting starts**
  * **Off (normal):** when the bot starts or you press Start betting, it catches up on everything already in BetSniper's list (with all your filters) and never bets a pick twice.
  * **On:** picks already listed are skipped; only new picks (and better odds on old ones) are bet. Use [Check listed picks](betsniper-feed.md#buttons-top-right) to bet them on demand.

## General

* **Appearance** — Dark or Light.
* **Notifications** — Windows pop-ups when a bet is placed, rejected, or a bookie logs out.
* **Results** — settle the bot's bets automatically from each bookie's bet history.
* **My bets**
  * **Add the bets I place on Sportsbet to the tracker** — checks every 3 minutes.
  * **Add the bets I place on bet365 to the tracker** — checks My Bets > Open in your pinned bet365 tab every 3 minutes, only while bet365 is on.

See [Bets > Import my bets](bets.md#import-my-bets).

## Licence

* **Status** — your key and when it ends.
* **This machine** — this PC's code.
* **Change key…** — enter a different key.
* **Deactivate this PC…** — frees your key so you can activate it on another PC.
* **Diagnostics** — the bot sends the owner a health report every minute (health, recent bet attempts, settings — never passwords, tokens or webhooks). Hover for what's included.

## Updates

The installed app updates itself (your licence key is all it needs). Every update is signed and checked before it runs.

* **Channel** — **Stable**, or **Beta (early builds)** to get new versions first.
* **Check now** — look for an update now (it also checks by itself).
* **Install update…** — install a waiting update. It installs once no bet is being placed, then restarts. Your settings, bets and logins are kept.
* **What's new** — the patch notes.

## Webhook

Pings to a Discord channel (or any URL that takes JSON).

1. Paste a **Discord channel webhook URL** (Discord: channel > Edit Channel > Integrations > Webhooks > New Webhook > Copy Webhook URL).
2. Tick what you want pinged under **Send for**.
3. **Send test** sends one sample of every kind of ping so you can see what they look like.

What each ping means: [Discord pings](../help/discord-pings.md).

## Logins

Logouts are spotted automatically (Windows pop-up + Discord ping). Three bookies can also log themselves back in through your Chrome:

| Bookie | How it logs back in | Needs |
| --- | --- | --- |
| **TAB** | Fills TAB's own login form in Chrome and presses Log In. Up to 3 tries, 10 minutes apart. | **Save TAB login…** |
| **Sportsbet** | Opens Sportsbet's own Log In box, fills your saved login, ticks *Keep me logged in* and presses Log In. Up to 3 tries, 10 minutes apart; after the 3rd failed try you get one ping and log in yourself. | **Save Sportsbet login…** |
| **bet365** | In the pinned bet365 tab, presses bet365's Log In, and if **Chrome** has already filled in your username and password, presses Log In on the form. Nothing is typed or saved in the bot. Stops at the first problem; no retries. | Your password saved in Chrome |

* Saved logins are kept in **Windows Credential Manager** on your PC — not in any file, and never sent anywhere.
* If a bookie asks for a verification code, auto re-login stops and you log in yourself.

## Reopen closed tabs

If you close one of these tabs, the extension opens it again (pinned, in the background) within about a minute: **BetSniper** and each bookie. Untick a site to leave it closed. Bookies set to Off are never reopened.
