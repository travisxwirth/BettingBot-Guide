---
description: A safe set of starting settings for new users, and why.
---

# Recommended settings

These are sensible **starting** settings. Change them once you've seen how the bot behaves for you.

## Before you go live

* Keep **DRY\_RUN** on for at least a day ([Settings > Safety](../tabs/settings.md#safety)).
* Run **Check setup** on the Overview until everything is green.
* Check the **Settings check** box at the top of Settings has no red **Clash** lines.

## Bankroll & Limits

| Setting | Start with | Why |
| --- | --- | --- |
| **Unit size** | Read from my BetSniper tab — or about **1–2% of your total bankroll** | A unit is a normal bet. Smaller units ride out the swings. |
| **Odds scaling** | On | Smaller stakes on longer odds, like BetSniper. |
| **Ladders** | Unticked (split like BetSniper) | Ladder lines win and lose together. |
| **Singles odds / EV** | **Exactly the same as your BetSniper Top-Down EV filters** | Otherwise the bot bets things your page wouldn't stake, or skips things it would. |
| **Minimum EV at live odds** | Your BetSniper min EV (e.g. 10–15%) | Prices move; this is checked at the bookie's live price. |
| **Max stake per bet** | 2 units | Stops one rule or a big unit blowing up a single bet. |
| **Daily loss cap** | Around 5–10 units | A safety net. Too tight (e.g. 2 bets' worth) stops betting most bad days, which cuts your volume without changing your edge. |
| **Daily stake cap / Max units per day** | Off at first | Add them if you want to limit how much goes out in a day. |
| **One bet per player per game** | On | Two props on one player win and lose together. |
| **One bet per market per game** | On | Same idea for several lines of one market. |
| **Low balance warning** | 1 unit | You get a ping before a bookie runs dry. |
| **Min EV override** | Higher at bookies that limit fast | Keeps your account alive longer there. |

## Bookies

* Start every bookie on **Dry-run**, then switch to **LIVE** one at a time.
* **bet365**: start with a pinned tab and Dry-run. Use the right-click **Test this pick** on the BetSniper Feed to check it works.

## Settings

* **Webhook**: turn on at least **Bet placed**, **Bet rejected / error**, **Bookie logged out**, **BetSniper feed problems**, **Site connection problems**, **Cloudflare not clearing** and **Low balance**. These are the ones that need you.
* **Auto re-login**: worth turning on for Sportsbet and TAB if you're away from the PC a lot.
* **Reopen closed tabs**: leave on.

## Multis

Leave multis **Off** or on **Dry run** until you've watched a week of multi dry runs. If you use them:

* **Combined EV at least** — 30–40%.
* **Stake** — Kelly fraction 0.25, **Max per multi** 1 unit.
* **Legs as singles** — "Always bet as singles too" unless you specifically want multi-only legs.
