---
description: Which bookies to use, how much to stake, your limits, and your staking rules.
---

# Bankroll & Limits

Everything about money: which bookies are on, your unit, how stakes are worked out, the limits that keep you safe, and your own staking rules.

![Bankroll & Limits](../.gitbook/assets/bankroll_full.png)

{% hint style="warning" %}
**Changes on this page only apply when you click Save limits.** If any bookie is set to LIVE, it asks you to confirm before saving. If a change clashes with another setting, the [Settings check](settings.md#settings-check) warns you.
{% endhint %}

## The cards at the top

* **Available balance** — your linked bookie balances added up. **$0.00 / No linked bookie** means nothing can be bet.
* **Pending bets** — money in bets still waiting on a result.
* **Staked today** — today's stakes, in units and against your daily stake cap.
* **P/L today** — today's profit or loss, against your daily loss cap.

## Bookies

One row per bookie. **The override columns replace the global limit for that bookie only.** Left on **global**, the bookie uses the global setting.

| Column | What it is |
| --- | --- |
| **Module** | **Ready** = the bot can match and bet there. *No BetSniper matching yet* = balance and results only. *direct* = it talks to the bookie directly (PointsBet). |
| **Session** | **Linked** when your Chrome has passed the bot a logged-in session. |
| **Connect…** | Setup steps and the current status for that bookie. Right-click it to save a login (only needed for auto re-login). |
| **Mode** | **Off**, **Dry-run** or **LIVE**. LIVE bets only happen when the main DRY RUN switch is also off. |
| **Balance / Pending bets / Updated** | The balance the bot last read, money in pending bets, and when it last read it. |
| **Staked today / P/L today** | For this bookie. |
| **Max stake override** | The most this bookie gets on one bet. |
| **Daily stake cap override** | The most staked at this bookie in a day. |
| **Daily loss cap override** | Stop betting at this bookie once today's loss there reaches this. |
| **Round to override** | This bookie's stake step (e.g. $1 stakes only). |
| **Min EV override** | This bookie's minimum EV, **instead of** the global one. Handy for a bookie that limits quickly (e.g. 20% at PointsBet). |
| **Odds range override** | This bookie's own min–max odds, **instead of** your singles odds range. The live price is checked again right before betting. |
| **Use my own stake** | Ticked: ignore BetSniper's Stake column for this bookie and work the stake out yourself. Type an amount (e.g. $10) to make that **this bookie's unit**: a normal bet is $10, a ×1.5 rule makes it $15, "Bet exactly 2 units" makes it $20. Leave the box on **my unit** to use your normal unit. |
| **Low balance warning** | Ping when this bookie's balance drops below this $ amount, instead of the global warning. |

## Staking: BetSniper Units

The bot stakes what BetSniper's **Stake** column says (normal rows and ladders). Match these to **Settings > Staking & Bankroll** in BetSniper.

| Setting | What it does |
| --- | --- |
| **Unit size** | **Read from my BetSniper tab** (your BetSniper unit, read from the Top-Down EV page) or **Set here**. |
| **Unit ($ per 1u)** | Your unit when it's set here, e.g. $50 per 1u. |
| **BetSniper rounds to** | The rounding you use in BetSniper (1c, 50c, $1, $5, $10). |
| **Odds scaling** | **Scale stake by odds**, like BetSniper: 1u, 0.75u from 2.50, 0.5u from 3.00, 0.25u from 5.00. |
| **Ladders** | A ladder is several lines of the same bet (e.g. Brunson 25+, 30+, 35+). Unticked (default): the stake is split across the lines, like BetSniper. Ticked (**Ignore ladders**): each line is bet on its own at the normal stake. |
| **Singles odds / EV** | Set these **the same as the odds / EV filter on your BetSniper Top-Down EV page**. Singles outside this range are **not bet** (BetSniper gives them no stake), and ladders only split across lines inside it. Multis use their own leg odds instead. |
| **Round stakes down to** | Every bookie's stake step, unless the bookie has its own override. |
| **Skip bets smaller than** | Don't bother with bets below this amount. |

## Global limits

Used for every bookie that has no override.

| Setting | What it does |
| --- | --- |
| **Minimum EV at live odds** | The bet only goes on if it's at least this EV **at the bookie's live price**. |
| **Max stake per bet** | The most on any one bet. |
| **Max units per day** | Units staked per day across every bookie (ladder lines count separately). |
| **Daily stake cap** | The most staked in a day across every bookie. |
| **Daily loss cap** | When today's loss reaches this, betting stops for the rest of the day (multis too). |
| **Low balance warning** | Ping when a bookie's balance drops below this — in **units** (your unit, or that bookie's own stake if it has one) or **dollars**. It pings once per drop, and again only after the balance has gone back above it. |
| **Same player** | **One bet per player per game.** Two props on the same player win and lose together, so the second is skipped. |
| **Same market** | **One bet per market per game.** BetSniper often lists several lines of the same market (Over 4.5 cards, team cards…). They win and lose together, so only the first is bet. Lines of one BetSniper ladder are the exception. |
| **Max bets per game** | The most bets on one game. |
| **Refresh balances every** | How often the bot reads your balances. |

## Staking rules

Change BetSniper's stake for some picks, e.g. "1.5× above 30% EV", or "never bet ice hockey".

* **Add rule / Edit / Delete**, and tick **On** to switch a rule on or off.
* **Every rule is checked — the order doesn't matter.**
  * If **any Skip** rule matches, the pick isn't bet.
  * Otherwise every matching rule applies: **Bet exactly** (the lowest if several) → each **Multiply** → **Cap** (the lowest).
  * Picks no rule matches keep BetSniper's stake.
  * Your limits (max stake, daily caps, balance) still apply afterwards.
  * Ladder lines are checked one by one.

![Editing a rule](../.gitbook/assets/rule_dialog.png)

### When (the conditions)

Leave anything empty to match everything.

| Condition | Matches on |
| --- | --- |
| **EV at the price** | The EV at the price being bet (live price vs fair odds). |
| **Bookie odds** | The bookie's price. |
| **Fair odds** | BetSniper's fair odds. |
| **Sport / Market / Bookie** | Tick the ones it applies to (none ticked = any). Markets use the same names as the Stats page (Points, Rebounds, Cards…). |
| **Market group** | Player props or Main markets. |
| **Stake type** | Normal or Ladder. |
| **League contains** | e.g. `NBA`, `Premier League`. |

### Then (the action)

| Action | Does |
| --- | --- |
| **Bet exactly** | This many units. |
| **Multiply BetSniper's stake by** | e.g. ×1.5. |
| **Cap at** | Never more than this many units. |
| **Skip (don't bet)** | Don't bet it at all. |

### Examples

* **Skip ice hockey:** Sport = Ice Hockey → Skip.
* **Big edges on short prices:** EV at the price from 30%, Fair odds up to 2.50 → Multiply ×1.5.
* **Smaller stakes on long shots:** Bookie odds from 4.00 → Cap at 0.5 units.

## Buttons

* **Refresh balances** — read every bookie's balance now.
* **Save limits** — save this page.
