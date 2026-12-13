---
description: The bot's own version of BetSniper's multi builder, with filler legs and Power Play. Sportsbet only.
---

# Multis

The bot builds multis from your BetSniper feed the same way BetSniper's multi builder does (the **+EV** button on Top-Down EV): legs multiplied, fair odds multiplied. Before it places one, it always checks the **real price Sportsbet will pay** for that multi against your minimum EV.

![Multis](../.gitbook/assets/multis_full.png)

## Buttons

* **Build now** — builds multis from the feed right now and places any new ones (dry run if DRY RUN is on).
* **Save multis** — saves this page. Nothing changes until you save.

## Multi builder

| Setting | What it does |
| --- | --- |
| **Multis** (Off / Dry run / Live) | The multis' own switch, separate from singles and from Sportsbet's mode. **Live** still needs the main DRY RUN switch off. |
| **Bookie** | Which bookie builds multis. Sportsbet only for now. |
| **Sport / Markets** | Which legs can be used. None ticked = any. |
| **Multis of** | **2 legs**, **3 legs**, and/or **2 legs + filler** (see [Filler leg](#filler-leg)). |
| **Leg odds** | Each leg's odds must be in this range. |
| **Each leg's EV at least** | Minimum EV for every leg. |
| **Combined EV at least** | Minimum EV for the whole multi — checked at Sportsbet's real price. |
| **Multi price** | The multi's total odds must be in this range. |
| **Games** | **Different games only**, **Same game allowed**, or **Same game only**. |
| **Allow two legs of the same market on the same game** | e.g. two card markets in one match. Off by default. |
| **Same game price may be under the legs multiplied by** | Sportsbet prices same game multis itself, usually lower than the legs multiplied. A same game multi is only placed if Sportsbet's price is at most this % lower **and** it still clears your combined EV. |
| **Legs start within** | All legs must start within this many hours. |
| **Multis one leg can be in** | Stops the same pick being used in lots of multis. |
| **Multis per day** | The most multis it places in a day. |

## Stake

How much goes on each multi.

| Setting | What it does |
| --- | --- |
| **Stake** | **Kelly fraction (like BetSniper's builder)**, **Fixed units**, or **Fixed $**. |
| **Value** | The Kelly fraction (e.g. 0.25 = quarter Kelly), the number of units, or the dollar amount. |
| **Kelly bankroll** | The bankroll Kelly works from, in units (e.g. 10 units at $50 = $500). |
| **Max per multi** | Never more than this many units on one multi. |

### How the Kelly stake works

1. **Fair odds** = every leg's fair odds multiplied together.
2. **Price** = what Sportsbet will actually pay (or the boosted price if Power Play is used).
3. **Kelly %** = (chance to win × price − 1) ÷ (price − 1), where chance to win = 1 ÷ fair odds.
4. **Stake** = Kelly % × your fraction × your Kelly bankroll (in units), capped at **Max per multi**, then × your unit.
5. Your normal limits then apply (max stake, daily caps, balance), and it's rounded down to your bookie's stake step.

{% hint style="info" %}
**Why the bot's stake is often lower than BetSniper's:** BetSniper works out its stake from the legs multiplied, but Sportsbet usually pays less than that for a same game multi. The bot uses the price you'll really get. BetSniper also uses its own bankroll setting, while the bot uses your unit × Kelly bankroll. To get closer to BetSniper's stakes, raise **Kelly bankroll**.
{% endhint %}

## Filler leg

For **2 legs + filler**: the bot adds a short-priced leg it finds on Sportsbet itself, on a **different game**, to lift the price. Its fair odds come from Sportsbet's own market with the margin removed.

| Setting | What it does |
| --- | --- |
| **Odds** | The filler's odds range (e.g. 1.05 to 1.15). |
| **Market** | **Line / handicap**, **Head to head**, or **Any market**. Line includes Sportsbet's **Pick Your Own Line**. |
| **Game starts within** | How far from the other legs' start the filler's game can be. |
| **Sports** | Which sports the filler can come from. |

If no filler can be found, the multi is skipped and the reason says what the closest price was.

## Power Play (Sportsbet)

Power Play is a Sportsbet boost token that gets used up.

* **Use Power Play** — let the bot use it.
* **Only when it adds at least X% EV** — only spend the token when the boost adds at least this much EV. Same game multis only, for now.

## Legs as singles

What happens to a feed pick that's also a leg of one of these multis:

* **Always bet as singles too (as now)**
* **Only as a single when the leg's EV is above** *X%*
* **Never as a single (multi only)**

## Multis right now

What your settings build from the feed at the moment, best EV first (updated every 30 s): **EV**, **Pays** (total odds), the **Legs**, how many **Games**, **Type** and **Status**.

## Recent multi attempts

Every multi the bot tried — placed, dry-run, or why not (e.g. "real multi price is under your EV", "no filler found").
