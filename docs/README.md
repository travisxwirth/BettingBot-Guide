---
description: The complete guide to BettingBot — setup, every tab, every feature.
---

# Welcome to BettingBot

BettingBot reads the +EV picks from your [**BetSniper**](https://www.betsniper.com.au) Top-Down EV page, finds the exact same bet at your bookies, checks the price is still good, and places it for you — within the limits you set. It also tracks every bet, settles the results, and shows you how you're going.

![BettingBot overview](.gitbook/assets/overview.png)

## What it does, in short

* **Watches BetSniper for you.** The picks on your BetSniper page come straight into the bot.
* **Finds the bet at the bookie.** Same game, same market, same line. If it isn't sure it's the right bet, it doesn't bet it — it tells you instead.
* **Checks the live price.** The bet only goes on if it's still above your minimum EV at the price the bookie is offering right now.
* **Stakes like BetSniper.** It uses BetSniper's Units staking (your unit, odds scaling, ladders), plus any staking rules and limits you add.
* **Keeps the books.** Every bet, result, P/L, closing line and ROI, with Discord pings when things happen.

## Bookies

| Bookie | Bets | Results | Your own bets imported |
| --- | --- | --- | --- |
| Sportsbet | ✅ (singles and multis) | ✅ | ✅ |
| bet365 | ✅ (through a pinned bet365 tab) | ✅ | ✅ |
| TAB | Not yet (picks show as "check this" only) | ✅ | — |
| Ladbrokes | ✅ | ✅ | — |
| Neds | ✅ | ✅ | — |
| PointsBet | ✅ | ✅ | — |

## Where to start

1. **New here?** Go to [Setup](getting-started/setup.md) and follow it top to bottom.
   * No BetSniper account yet? BetSniper has a **free 7-day trial**: [betsniper.com.au](https://www.betsniper.com.au).
2. Then read [Recommended settings](getting-started/recommended-settings.md) and [Keep your PC awake](getting-started/keep-your-pc-awake.md).
3. Every page of the app has its own page in this guide — see **The tabs** in the menu.
4. Something not working? [Troubleshooting](help/troubleshooting.md) and the [FAQ](help/faq.md).

{% hint style="warning" %}
**The bot starts in DRY RUN.** In dry run it checks and logs every pick but never places a real bet. Leave it on until you've watched it for a while and you're happy with what it would have bet. See [Going live](getting-started/setup.md#step-10-go-live).
{% endhint %}

{% hint style="info" %}
Screenshots in this guide use made-up demo data. Your numbers will be different.
{% endhint %}
