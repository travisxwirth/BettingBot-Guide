---
description: Your bet tracker — every bet the bot placed, plus the ones you placed yourself.
---

# Bets

Every bet in one list: the bot's bets, bets imported from your bookie accounts, and bets you add by hand.

![Bets](../.gitbook/assets/bets.png)

## Buttons (top right)

| Button | What it does |
| --- | --- |
| **Import my bets** | Adds bets you placed **yourself** on Sportsbet and bet365 right now. This also runs by itself — see below. |
| **Check results** | Asks the bookies for the results of pending bets right now. This also runs by itself every few minutes. |
| **Export CSV** | Saves every bet to a spreadsheet file. |
| **Add bet** | Log a bet by hand. |

## Mark selected

Select a bet, then:

* **Won / Lost / Void** — settle it yourself (for bets the bot can't settle, e.g. ones you added by hand).
* **Cash out…** — record a cash-out and how much you got back.
* **Edit** — change any detail (double-clicking a bet does the same).
* **Delete** — remove it. A deleted imported bet is remembered and never imported again.

**Show** (top right of the table) filters the list: **all**, **next up** (still to play or in play, soonest first), **in play** (started, no result yet), or a status: **pending, won, lost, void, cashout**.

## Columns

| Column | Meaning |
| --- | --- |
| **ID** | The bet's number in the tracker. |
| **Placed / Starts** | When it was placed, and when the game starts. |
| **Event / Market / Selection / Book** | The bet and the bookie. |
| **Odds** | The odds you got. |
| **Stake** | Dollars and units, and **Ladder** for a ladder line. |
| **EV %** | The edge when it was placed. |
| **Close / CLV %** | The closing odds and how much better your odds were than the close (**closing line value**). Beating the close consistently is the best sign your bets are good, win or lose. |
| **Status / P/L** | Pending, won, lost, void or cashout, and the profit or loss. |
| **Staking** | **Units (BetSniper)**, **Kelly era** (older bets), or **Manual** (added or imported). |

A multi shows its legs when you open it.

The line at the bottom totals everything: bets, pending, P/L (dollars and units), ROI and your balance.

## Results

With **Settle the bot's bets automatically** on ([Settings > General](settings.md#general)), the bot reads each bookie's bet history and settles your bets as won, lost, void or cashed out. A bet whose game started more than 4 hours ago and is still pending will be picked up once the bookie settles it.

## Import my bets

Bets you place yourself are added to the tracker automatically, so your stats show everything:

| Bookie | How | How often |
| --- | --- | --- |
| **Sportsbet** | Reads your Sportsbet bet history (singles and multis, open or settled). | Every 3 minutes, and 1 minute after the bot starts. The first check after a start looks back 7 days. |
| **bet365** | Reads **My Bets > Open** in your pinned bet365 tab (open singles and multis). The tab shows My Bets for a few seconds. | Every 3 minutes, only while bet365 is switched on. |

* The bot's own bets are never imported twice.
* When an imported bet matches a pick in your BetSniper feed, it gets BetSniper's fair odds and EV.
* Turn each one on or off in [Settings > General](settings.md#general). You can get a Discord ping for each imported bet (**Bet imported**).

## Add a bet by hand

![Adding a bet](../.gitbook/assets/bet_dialog.png)

Fill in the event, sport, market, selection, bookie, the odds you took, and (if you know them) BetSniper's fair odds. The **1u** button fills in one unit as the stake. You can also fill in the closing odds, status, a cash-out payout and notes.
