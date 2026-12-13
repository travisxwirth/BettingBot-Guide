---
description: Common problems, what they mean, and how to fix them.
---

# Troubleshooting

{% hint style="info" %}
**Start with Check setup** (Overview, top right). It lists everything the bot needs and how to fix what isn't ready. Then look at the **Reason** in [Activity](../tabs/activity.md) — it says exactly why something wasn't bet.
{% endhint %}

## Nothing is being bet

Work down this list:

1. **Auto-betting says Paused** → click **Start betting** (bottom left).
2. **DRY RUN is on** → that's on purpose until you go live: [Settings > Safety](../tabs/settings.md#safety).
3. **The bookie is on Dry-run or Off** → [Bankroll & Limits](../tabs/bankroll-and-limits.md) > Mode > LIVE > **Save limits**.
4. **Feed isn't Live** → see [Feed status](../tabs/betsniper-feed.md#feed-status).
5. **Balance $0.00 / No linked bookie** → log in to your bookies in Chrome and leave their tabs open.
6. **Results say "below min EV"** → the live price at the bookie is worse than BetSniper saw. Normal; it'll bet the next one that's still good.
7. **Results say "skipped"** → hover the Result (or read Activity) — it's one of your settings: a rule, a limit, the odds range, one bet per game, the daily loss cap…
8. **Check the [Settings check](../tabs/settings.md#settings-check)** for clashes.

## "no-match"

The bot couldn't find the **exact** bet at the bookie. Usually:

* The bookie has a **different line** (BetSniper says −15.5, the bookie only has −12.5). The bot never bets a different line.
* The market isn't offered at that bookie any more.
* The teams or league are named very differently. If you see the same one often, tell the owner — it can be added.

## "alert-only" / CHECK THIS PICK

The bot found something close but isn't sure it's the same bet (e.g. names differ a little, or two games fit). It won't bet it automatically. Check it yourself and bet by hand if it's right.

## A bookie keeps logging out

* Leave that bookie's tab open in Chrome — the extension keeps the session fresh.
* Turn on **auto re-login** for TAB or Sportsbet in [Settings > Logins](../tabs/settings.md#logins).
* Make sure Chrome isn't being put to sleep: [Keep your PC awake](../getting-started/keep-your-pc-awake.md).

## bet365

| Message | What it means | Fix |
| --- | --- | --- |
| **no pinned bet365 tab open in Chrome** | The bot only uses a **pinned** bet365 tab. | Right-click the bet365 tab > **Pin**. Keep it logged in. |
| **bet slip didn't open within 15 s … NOT placed** | bet365 was slow, the selection was gone, or you were logged out in that tab. Nothing was clicked. | Check you're logged in. If it keeps happening, check Chrome isn't sleeping (monitor off / locked screen). |
| **bet365 didn't add the selection to the slip** | bet365 had suspended, removed or re-listed it. Nothing was clicked. | Nothing — the bot tries once more with a fresh copy if bet365 shows a new one. |
| **UNCONFIRMED / check My Bets** | The bot clicked but didn't see a receipt. | Look at My Bets on bet365 to see whether it went on. |
| **you already have this bet on bet365** | The same bet is already in your My Bets > Open. | Nothing — it stops you doubling up. |

## BetSniper: Cloudflare check

BetSniper sometimes shows Cloudflare's **"Verify you are human"** box. Betting pauses while it's there. If it's still there after 3 minutes you get a ping — open the BetSniper tab and tick the box yourself.

## Feed says "No updates" or "Waiting for the BetSniper tab"

* The BetSniper Top-Down EV tab must be open in Chrome.
* The extension must be on (`chrome://extensions` > BettingBot Session Link).
* If BetSniper's list stays empty for 3 minutes, the bot refreshes the tab by itself.

## Chrome extension not reporting

* Chrome must be open, with **BettingBot Session Link** switched on in `chrome://extensions`.
* If it's missing, load it again: [Setup step 3](../getting-started/setup.md#step-3-install-the-chrome-extension-session-link).

## Bets aren't settling

* **Settle automatically** must be on ([Settings > General](../tabs/settings.md#general)).
* The bookie must be linked. Results are read from the bookie's own history, usually within minutes of the bookie settling it.
* For a bet you added by hand, mark it **Won / Lost / Void** yourself on [Bets](../tabs/bets.md).

## Licence problems

| Message | Fix |
| --- | --- |
| Key in use on another machine | On the licence website, log in with Discord and click **Reset**, then **Activate** again. |
| Expired / revoked | Contact the bot owner. |
| Can't reach the licence server | The bot needs internet access when it starts. Check your connection and try again. |

## Still stuck?

1. Click **Dry-run report** on the [BetSniper Feed](../tabs/betsniper-feed.md#buttons-top-right).
2. Copy the details from the [Activity](../tabs/activity.md) panel for the bet in question.
3. Send both to the bot owner. (They can also see your bot's diagnostics.)
