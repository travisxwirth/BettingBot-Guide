---
description: From nothing to your first dry-run bets. Do the steps in order.
---

# Setup

This takes about 20 minutes. You'll need:

* A **Windows** PC that can stay on while the bot runs (see [Keep your PC awake](keep-your-pc-awake.md)).
* **Google Chrome**.
* Your own **BetSniper** subscription. New to BetSniper? It has a **free 7-day trial** — sign up at [betsniper.com.au](https://www.betsniper.com.au).
* Your own accounts at the bookies you want to use.
* A **licence key** from the bot owner (it starts with `BB2-`), and a **Discord** account (the licence website logs you in with Discord).

{% hint style="info" %}
Nothing is shared between you and anyone else except the program itself. Your BetSniper login, bookie logins, settings and bet history stay on your PC.
{% endhint %}

## Step 1: Download and install

1. Open the **licence website** the owner sent you and click **Log in with Discord**.
2. Click **Download BettingBot (latest)**. (The button only shows once your key is active.)
3. Run the installer. You don't need admin rights.
   * Windows may say *"Windows protected your PC"* because the program isn't code-signed. Click **More info** > **Run anyway**.
4. Start BettingBot from the Start menu or the desktop shortcut.

## Step 2: Activate your licence

The first time it starts, BettingBot asks for your licence key.

![Licence screen](../.gitbook/assets/licence_dialog.png)

1. Paste the key (starts with `BB2-`) and click **Activate**.
2. The key is now tied to **this PC**. It can't be used on a second PC at the same time.

{% hint style="info" %}
**Moving to a new PC or reinstalling Windows?** Either click **Deactivate this PC** in [Settings > Licence](../tabs/settings.md#licence) on the old PC first, or log in to the licence website with Discord and click **Reset** on your key. Then activate on the new PC.
{% endhint %}

The bot needs internet access when it starts (to check the key). If your connection drops while it's running, it keeps going.

The first time it starts you'll also see a short notice about **diagnostics**: the bot sends its health, recent bet attempts and settings (never passwords, tokens or webhooks) to the bot owner every minute so problems can be fixed quickly.

## Step 3: Install the Chrome extension (Session Link)

The extension connects your Chrome to the bot: it passes your BetSniper picks and your bookie logins (the site's own session — **never your password**) to the bot on your own PC.

1. In Chrome, go to `chrome://extensions`.
2. Turn on **Developer mode** (top right).
3. Click **Load unpacked** and choose this folder:\
   `%LOCALAPPDATA%\Programs\BettingBot\chrome_extension`\
   (paste that into the folder box and press Enter).
4. You should now see **BettingBot Session Link** in your extensions. Pin it to the toolbar if you like.

The extension updates itself whenever the bot updates. You don't need to reload it.

## Step 4: Open BetSniper

1. In Chrome, log in to BetSniper ([betsniper.com.au](https://www.betsniper.com.au) — or start the **free 7-day trial** there if you don't have an account).
2. Open the **Top-Down EV** page and leave that tab open.
3. Back in BettingBot, the [BetSniper Feed](../tabs/betsniper-feed.md) page should say **Live** within a minute.

{% hint style="warning" %}
The bot can only see what your Top-Down EV page shows. Set your filters on BetSniper the way you want them (sports, bookies, odds, min EV) — and set the **same odds and EV range** in the bot's [Bankroll & Limits](../tabs/bankroll-and-limits.md#staking-betsniper-units) page.
{% endhint %}

The bot also reads your **unit size** from that page, so leave it on Top-Down EV.

## Step 5: Log in to your bookies in Chrome

For each bookie you want to use:

1. Log in to the bookie in Chrome as normal.
2. Leave a tab open for it. It can be pinned (right-click the tab > **Pin**).
3. Within a minute, that bookie shows **Linked** in [Bankroll & Limits](../tabs/bankroll-and-limits.md) and on the [Overview](../tabs/overview.md).

{% hint style="danger" %}
**bet365 must be in a PINNED tab.** Right-click the bet365 tab > **Pin**. The bot only ever uses the pinned bet365 tab, and it opens its bet slips there. Keep only one pinned bet365 tab (the Dog Price Watch opens its own second one — that's fine).
{% endhint %}

The bot never logs in to a bookie by itself unless you turn on **auto re-login** (TAB, Sportsbet, bet365) in [Settings > Logins](../tabs/settings.md#logins).

## Step 6: Turn on your bookies

Go to [Bankroll & Limits](../tabs/bankroll-and-limits.md):

1. In the **Bookies** table, set each bookie's **Mode**:
   * **Off** — never used.
   * **Dry-run** — checked and logged, never bet.
   * **LIVE** — real bets (only once the main DRY RUN switch is off).
2. Click **Save limits**.

Start everything on **Dry-run**.

## Step 7: Set your unit and limits

Still in [Bankroll & Limits](../tabs/bankroll-and-limits.md):

1. **Unit size**: either read from your BetSniper tab, or **Set here** and type your unit (e.g. $50 per 1u).
2. **Singles odds / EV**: set these the same as the filters on your BetSniper Top-Down EV page.
3. **Global limits**: minimum EV, max stake per bet, daily caps. See [Recommended settings](recommended-settings.md) if you're not sure.
4. Click **Save limits**.

## Step 8: Add your Discord webhook (recommended)

Pings tell you when a bet goes on, a result comes in, a bookie logs out, or something needs you.

1. In Discord, open the channel you want pings in > **Edit Channel** > **Integrations** > **Webhooks** > **New Webhook** > **Copy Webhook URL**.
2. In BettingBot go to [Settings > Webhook](../tabs/settings.md#webhook), paste it, tick the pings you want, and click **Send test**.

See [Discord pings](../help/discord-pings.md) for what each one means.

## Step 9: Check setup, then dry run

1. On the [Overview](../tabs/overview.md), click **Check setup**. It lists everything the bot needs and how to fix anything that isn't ready. Work down from the top until it's all green.

![Check setup](../.gitbook/assets/setup_dialog.png)

2. Click **Start betting** (bottom left). With DRY RUN on, the bot now goes through every pick and logs what it *would* have bet.
3. Leave it running for a day. Look at the [BetSniper Feed](../tabs/betsniper-feed.md) (Result column) and [Activity](../tabs/activity.md) to see what it did and why.
4. Check the [Settings check](../tabs/settings.md#settings-check) box at the top of Settings for anything that clashes.

## Step 10: Go live

When you're happy with the dry runs:

1. Set the bookies you want to bet at to **LIVE** in [Bankroll & Limits](../tabs/bankroll-and-limits.md) and save.
2. Go to [Settings > Safety](../tabs/settings.md#safety), untick **DRY\_RUN**, and click **Save settings**. The bot asks you to confirm.
3. Make sure **Auto-betting** (bottom left) says **Running**.

{% hint style="danger" %}
From here the bot places **real bets with real money** at every bookie set to LIVE. Start with a small unit, and set a daily loss cap.
{% endhint %}

## Updates

When a new version is out, the app tells you (*"BettingBot 1.x.x is available"*) and shows the patch notes. Click **Update now** (or later, from [Settings > Updates](../tabs/settings.md#updates) > **Install update…**). It installs once no bet is being placed and restarts by itself. Your settings, bets and logins are kept.
