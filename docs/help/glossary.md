---
description: The betting and bot words used in this guide.
---

# Glossary

| Word | Meaning |
| --- | --- |
| **+EV / EV** | Expected value — how much a bet is worth over the long run. **+15% EV** means that, on average, every $100 staked returns $115. EV = odds ÷ fair odds − 1. |
| **Fair odds** | BetSniper's odds with the bookies' margin taken out — the "true" price. A bet is +EV when the bookie's odds are higher than the fair odds. |
| **Live price / live EV** | The bookie's price at the moment the bot checks, and the EV at that price. Your minimum EV is checked against this. |
| **Unit (u)** | Your standard bet size, e.g. $50. Stakes are shown as dollars and units: `$25 / 0.5u`. |
| **Odds scaling** | Smaller stakes on longer odds: 1u, 0.75u from 2.50, 0.5u from 3.00, 0.25u from 5.00. |
| **Ladder** | Several lines of the same bet, e.g. a player 25+, 30+ and 35+ points. BetSniper splits one stake across them. |
| **Alt / alternate line** | A line other than the bookie's main one (e.g. −10.5 when the main line is −4.5). |
| **Pick Your Own Line** | Sportsbet's alternate lines market, where each team has a drop-down of lines. |
| **Dry run** | Checked and logged as if it were a bet, but nothing is sent to the bookie. |
| **DRY\_RUN** | The master switch in Settings. While it's on, no real bet is ever placed. |
| **Mode** | Each bookie's setting: Off, Dry-run or LIVE. |
| **Match / confidence** | How sure the bot is that it found the same bet at the bookie: exact, high, medium, low or none. Only exact and high are bet. |
| **no-match** | The exact bet wasn't found at the bookie. |
| **alert-only** | Found something close, but not sure enough to bet — you get a "check this pick" ping instead. |
| **Multi** | Several bets in one; all legs must win. |
| **Same game multi (SGM)** | A multi with legs from the same game. The bookie sets its price, usually below the legs multiplied. |
| **Filler leg** | A short-priced leg (e.g. 1.05–1.15) the bot adds to a 2-leg multi to lift the price. |
| **Power Play** | A Sportsbet boost token that raises a multi's price. It gets used up. |
| **Kelly / Kelly fraction** | A way of sizing a bet from its edge and odds. **Quarter Kelly (0.25)** uses a quarter of the full Kelly stake to keep swings down. |
| **CLV (closing line value)** | How much better your odds were than the odds just before the game started. Beating the closing line regularly is the best sign you're getting good value. |
| **Turnover** | Total staked. |
| **ROI** | Return on investment: profit ÷ turnover. |
| **Expected profit** | What your bets should have made from their EV. |
| **Luck** | Your actual P/L minus your expected profit. |
| **Void** | A bet that's refunded (e.g. a player didn't play). |
| **Cash out** | Settling a bet early with the bookie for a set amount. |
| **SP (starting price)** | Racing: a race with no fixed prices yet. The Dog Price Watch pings when a race goes from SP to real prices. |
| **Session / Linked** | The logged-in session your Chrome passes to the bot. Linked = the bot can use that bookie. |
| **Session Link** | The bot's Chrome extension. |
| **Pinned tab** | A Chrome tab you've pinned (right-click > Pin). bet365 must be in one. |
| **Webhook** | A Discord channel address the bot sends pings to. |
| **Settings check** | The box at the top of Settings that flags settings that clash, look risky, or do nothing. |
