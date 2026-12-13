---
description: Every pick the bot checked, what it decided, and exactly why.
---

# Activity

Every pick the bot looked at, with what it did and the reason. This is the first place to look when you want to know **why** something was or wasn't bet.

![Activity](../.gitbook/assets/activity.png)

The line at the top counts today's results: placed, dry-run, rejected, skipped, no-match, alert-only.

## The table

| Column | Meaning |
| --- | --- |
| **Time** | When it was checked. |
| **Status** | What happened (see below). |
| **Bookie / Event / Selection** | The bet. |
| **Matched as** | What the bot found at the bookie — the bookie's own wording for the bet. |
| **Feed** | The odds BetSniper showed. |
| **Live** | The bookie's price when the bot checked. |
| **Fair** | BetSniper's fair odds. |
| **Live EV** | The edge at the live price. This is what your minimum EV is checked against. |
| **Stake** | What was (or would have been) staked. |
| **Reason** | Why it did what it did. Hover for the full text. |

## Statuses

| Status | Meaning |
| --- | --- |
| **placed** | A real bet went on. |
| **dry-run** | It would have been placed. |
| **skipped** | Stopped by one of your settings: below min EV, a rule, a limit, the odds range, one bet per game, already have this bet, a bookie's balance, and so on. The reason says which. |
| **no-match** | The exact bet wasn't found at the bookie. |
| **alert-only** | Not sure enough it's the same bet, so not bet (you get a "check this pick" ping if that's on). |
| **rejected** | The bookie refused it (e.g. the price moved, the selection was suspended). |
| **error** | Something went wrong (e.g. the bookie didn't answer). |
| **imported** | A bet you placed yourself was added to the tracker (see [Bets > Import my bets](bets.md#import-my-bets)). |
| **TEST** | A test you ran from the [BetSniper Feed](betsniper-feed.md#right-click-a-pick) right-click menu. |

{% hint style="info" %}
**Rejected and error bets are never retried automatically.** The bot stops and tells you. The red number next to Activity in the menu counts today's rejected and error bets.
{% endhint %}

## The panel underneath

Click a row to see the details: exactly what the bot sent (or would have sent) to the bookie, and for bet365 what the bet slip showed. Copy this if the owner asks for it.

## Refresh

**Refresh** (top right) reloads the list. It also updates by itself.
