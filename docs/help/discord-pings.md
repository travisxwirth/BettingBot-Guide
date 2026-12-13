---
description: Every Discord ping the bot can send, what it means and what to do.
---

# Discord pings

Set up your webhook and choose which pings you get in [Settings > Webhook](../tabs/settings.md#webhook). **Send test** sends one of each so you can see them.

Each ping starts with an emoji and a label, so you can tell them apart at a glance (and in phone notifications).

## Bets

| Ping | Tick box | When | What to do |
| --- | --- | --- | --- |
| 🎯 **BET PLACED** | Bet placed | A real bet went on. Shows the bookie, odds, stake, EV and the bookie's balance after the bet. | Nothing. |
| 🧩 **MULTI PLACED** | Bet placed | A real multi went on, with its legs. | Nothing. |
| ✅ **WON** / ❌ **LOST** / ↩️ **VOID** / 💸 **CASHED OUT** | Bet settled | A result came in, with the P/L. | Nothing. |
| ⚠️ **BET REJECTED** / 🛑 **BET ERROR** | Bet rejected / error | The bookie refused a bet, or something went wrong. Never retried automatically. | Read the reason. If it says **UNCONFIRMED** or **check My Bets**, look at the bookie's My Bets to see whether it went on. |
| 📝 **DRY RUN** | Dry-run bets *(off by default)* | What the bot would have placed. Also says if one of your rules would skip it. | Nothing — handy while testing. |
| 🧩 **MULTI DRY RUN** | Multi dry runs | A multi the bot would have placed, with its legs. | Nothing. |
| 👀 **CHECK THIS PICK** | Alert-only picks | The bot found something but isn't sure it's the same bet, so it didn't bet. | Have a look yourself and bet it by hand if it's right. |
| 📥 **BET IMPORTED** | Bet imported | A bet you placed yourself on Sportsbet or bet365 was added to the tracker. More than 5 at once = one summary. | Nothing. |

## Accounts and connections

| Ping | Tick box | When | What to do |
| --- | --- | --- | --- |
| 🔒 **LOGGED OUT** | Bookie logged out | A bookie has been logged out for 3 minutes. Bets there stop. | Log back in in Chrome (or let auto re-login do it). |
| 🔓 **LOGGED BACK IN** | Bookie logged back in | It's back, and how long it was out. | Nothing. |
| 🔁 **RE-LOGIN** | Auto re-login | An automatic re-login started or failed. Sportsbet only pings once, after its 3rd failed try. | If it failed: log in yourself in Chrome. |
| 🪫 **LOW BALANCE** | Low balance | A bookie's balance dropped below your warning level. Once per drop. | Top up — bets there get cut down to the balance, then skipped. |
| 🔌 **NOT CONNECTED** / **CONNECTED AGAIN** | Site connection problems | Chrome or the extension stopped reporting, or a bookie's tab is closed or logged out, for 5 minutes. | Open Chrome / the tab and log in. |

## BetSniper

| Ping | Tick box | When | What to do |
| --- | --- | --- | --- |
| 📡 **FEED DOWN** / **FEED LIVE** | BetSniper feed problems | The feed stopped (logged out, tab closed, no updates…). Betting is on hold. | Fix the BetSniper tab — see [Feed status](../tabs/betsniper-feed.md#feed-status). |
| 🛡️ **CLOUDFLARE CHECK** / **CLEARED** | Cloudflare check started / cleared *(off by default)* | BetSniper is showing Cloudflare's check. | Usually clears by itself. |
| 🛡️ **Cloudflare not clearing** | Cloudflare not clearing | Still on the check after 3 minutes. | Tick **Verify you are human** in the BetSniper tab yourself. |

## Greyhounds

| Ping | Tick box | When |
| --- | --- | --- |
| 🐕 **PRICES UP** | Greyhound prices up | A watched race went from SP to prices — every dog's price and a link to the race. See [Dog Price Watch](../tabs/dog-price-watch.md). |
