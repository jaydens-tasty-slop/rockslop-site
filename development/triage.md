---
title: Triage a new player
parent: Development
nav_order: 1
permalink: /development/triage/
---

# Triage a new player

If you have a player that isn't on our [list of players]({{ '/players/' | relative_url }})
do the following so we can see if it can be supported.

**Before you start:**

- **Check that we don't already know about it** See [currently supported players]({{ '/players/' | relative_url }})
  and the [failed ports]({{ '/players/failed/' | relative_url }})
- **Check for previous reports.** [Search the new player reports](https://github.com/jaydens-tasty-slop/rockbox/issues?q=is%3Aissue%20label%3A%22unknown%20board%22%2C%22new%20variant%22)
  (open and closed) for the brand, the model and anything printed on the box. If it's there, add what you
  have to that issue instead of opening a new one.

## 1. Run Triage in rockslop

Our flasher tool rockslop can pull what we need from your player and help you open
a GitHub issue with everything we need.

1. [Download rockslop]({{ site.releases_url }}) and run it
2. Choose **TRIAGE** on the main screen (under list of players). 
 
   You can also press **FIND OUT** on the top screen to see if you can ID a supported player
3. Plug the player in. rockslop should detect it
4. If it is a chip we know about we need to find how to enter download mode.
   1. Unplug the player and switch it off.
   2. Hold one key, plug in USB, and keep holding for about 3 seconds. rockslop suggests which keys to try.
   3. In download mode the screen stays dark, so you will know you succeeded if stock firmware doesn't come up
4. Follow rockslop's prompts. It may have you run some tests, press keys, etc.
5. Rockslop will save a .zip file triage kit for you to upload or email. Press the "Open Issue" button and fill in the form.

To get your player back to normal afterwards, unplug it and press the reset button or press and hold the power button for 10s plus.

### With the CLI flasher

```
rockslop-cli triage
```

Follow its instructions

## 2. File the issue with the kit

Follow the link in rockslop to fill out the new player form. 

Pictures are optional but super helpful, and then we can add them to the website

rockslop opens the [new player form](https://github.com/jaydens-tasty-slop/rockbox/issues/new?template=new-player.yml)
with what it found filled in. Attach the kit, add the photos, the link and the version string from the
steps below, and file it. If Triage couldn't find download mode, file it anyway, and say which keys you tried.

The kit holds a copy of your player's firmware and its settings, including its Bluetooth address. If
you'd rather not post that publicly, email it to [rockslop@jayd.ml](mailto:rockslop@jayd.ml) instead,
with the issue's number in the subject.

The kit is a file named `triage-` and then the chip and the date, ending in `.zip`, in rockslop's backups folder:

| Linux | `~/.local/share/rockslop/backups` |
| macOS | `~/Library/Application Support/rockslop/backups` |
| Windows | `%APPDATA%\rockslop\backups` |

rockslop shows the path when it's done, with a button to copy it.

## 3. Take photos (optional but very helpful)

Put the player on a plain white background, like a sheet of printer paper, in bright, even light.
No flash, the whole player in frame and in focus. We need:

- **Front, screen on**, showing the stock firmware's main screen
- **Front, back, left, right, top and bottom**
- Optional: **The box**, front and back, and any stickers on the box or the player
- Optional: **The manual**, the pages about keys and specifications

## 4. Where you bought it (optional but very helpful)

A link to the listing, and the price you paid. Listings change and disappear, so the name the seller
used helps too.

## 5. The firmware version (optional but very helpful)

On the player's own (stock) firmware, look in its settings for something like *About*, *System info*
or *Version*. Copy what it says exactly, or photograph that screen. 

You can check [known firmware versions]({{ '/players/firmware/' | relative_url }})
to see what we already know. Note that often the same version string in the 
player's UI is used for builds that are actually different byte for byte.
