---
description: Quick answers to common questions.
---

# FAQ

## Do I need a BetSniper subscription?

Yes — the bot bets the picks from **your own** BetSniper page. BetSniper has a **free 7-day trial**, so you can try the bot (in dry run) before paying: [betsniper.com.au](https://www.betsniper.com.au).

{% hint style="info" %}
Use the trial to run the bot in **DRY RUN** for a few days and see what it would have bet.
{% endhint %}

## Does the bot need my passwords?

No. It uses the logins already in your Chrome (the site's own session, passed over by the extension on your own PC). The only exception is if **you** turn on auto re-login for TAB or Sportsbet — then the login you save is kept in Windows Credential Manager on your PC, never in a file and never sent anywhere.

## Does it place bets faster than BetSniper shows them?

No. It reads what your BetSniper page is already showing. It never asks BetSniper for anything itself.

## Will it bet a different line if the exact one isn't there?

Never. Over 4.5 is never bet as Over 5.5. It'll say **no-match** instead.

## Why didn't it bet a pick BetSniper showed?

Check the **Result** on the [BetSniper Feed](../tabs/betsniper-feed.md) (hover it) or the **Reason** in [Activity](../tabs/activity.md). The usual reasons: the live price had dropped below your minimum EV, it was outside your odds range, a rule skipped it, a limit was hit, or the exact bet wasn't at the bookie.

## Why is the stake different to BetSniper's?

The bot uses BetSniper's Stake column when your page shows one, then applies **your** rules and limits (max stake, daily caps, balance, the bookie's stake step). If a bookie has **Use my own stake** ticked, it works the stake out itself. Hover the Stake on the feed to see how it was worked out.

## Can I keep using the bookies myself?

Yes. Bets you place on Sportsbet and bet365 are imported into the tracker automatically (if that's on), and on bet365 the bot won't double up on a bet you already have open.

## Can I run it on two PCs?

One key works on one PC at a time. Move it with **Deactivate this PC** (Settings > Licence) or **Reset** on the licence website.

## Do I need to keep the bot window open?

The bot has to be running, and Chrome has to be open with the BetSniper and bookie tabs. You can minimise the bot.

## What happens if my internet drops?

The bot needs internet to start. If it drops while it's running, it keeps going, and betting picks up again when the feed is back. Bets aren't retried — anything that failed is shown in Activity.

## What happens when I update?

The update installs once no bet is being placed and the bot restarts. Your settings, bets and logins are kept, and the Chrome extension updates itself.

## Where is my data?

In your data folder (**Open folder** on the Overview): settings, the bet history, logs and reports. It's private — don't share it. You can export your bets any time with **Export CSV** on the [Bets](../tabs/bets.md) page.

## What does the bot owner see?

A health report every minute: the bot's version and status, your bookies' modes and whether they're linked, recent bet attempts and your settings. Never passwords, tokens, cookies or your webhook.
