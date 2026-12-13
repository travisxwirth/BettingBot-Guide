---
description: The bot only works while your PC, Chrome and its tabs are awake. Here's how to keep them that way.
---

# Keep your PC awake

The bot runs through your Chrome. If the PC sleeps, Chrome is closed, or Windows treats Chrome as "hidden", the bot can't see BetSniper or use your bookies.

{% hint style="warning" %}
**The most common problem:** turning the monitor off or locking the screen. Windows then treats Chrome's windows as hidden and slows them right down — bet slips time out and tabs stop updating.
{% endhint %}

## Windows

1. **Settings > System > Power** (or Power & battery):
   * **Screen** and **Sleep**: **Never** while plugged in.
   * **Power mode**: **Best performance**.
2. Don't lock the PC (Windows key + L) while the bot is betting.
3. Turn off automatic restarts for updates at times you're betting (**Windows Update > Advanced options > Active hours**).

## Chrome

1. Go to `chrome://settings/performance` and turn **off**:
   * **Energy saver**
   * **Memory saver** (or add the bookie sites and BetSniper to "Always keep these sites active")
2. Go to `chrome://flags`, search for **Calculate window occlusion on Windows**, set it to **Disabled**, and relaunch Chrome. This stops Chrome treating covered windows as hidden.
3. Keep Chrome open. You can minimise the bot itself, but leave Chrome running.

## If you want the monitor off

A cheap **HDMI dummy plug** makes Windows think a screen is always connected and on, so you can switch the real monitor off without Chrome slowing down.

## Running it on a server (VPS)

A Windows VPS works well because it never sleeps and always has a "screen". Connect with Remote Desktop, set everything up as above, and **disconnect** the Remote Desktop window rather than signing out when you leave.

## Tabs to keep open

* BetSniper **Top-Down EV**.
* One tab for each bookie you use (logged in).
* bet365: **pinned**.

With **Reopen closed tabs** on ([Settings](../tabs/settings.md#reopen-closed-tabs)), the extension reopens these if you close one.
