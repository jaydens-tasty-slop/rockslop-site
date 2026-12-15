---
title: Get rockslop
nav_order: 2
permalink: /install/
---

# Get rockslop

[Download rockslop]({{ site.releases_url }}){: .btn .btn-primary .fs-5 }

## 0. Before you flash

```
/*
* Your warranty will be VOID after installing a custom ROM.
*
* Get notified yourself that I am not responsible for bricked devices, dead SD cards,
* thermonuclear war, or you getting fired because the alarm app failed.
* Please do some research if you have any concerns about features included in this ROM
* before flashing it!
* YOU are choosing to make these modifications,
* and if you point the finger at me for messing up your device,
* I will laugh at you.
*/
```

## 1. Identify your player

See [supported players]({{ '/players/' | relative_url }}) to see if your player is supported.

If it isn't, check [Rockbox's](https://www.rockbox.org/) list.

## 2. [Download rockslop-flasher]({{ site.releases_url }}){: .btn .btn-primary .fs-5 }

MacOS, Linux, and Windows are supported.

## 3. Insert a high quality SD card

The YP3 particularly needs a fast SD card since there isn't RAM for large buffers. Use one with good random 4K read speeds!

Format it as FAT32. Cards of 64 GB and up usually come as exFAT, and rockslop won't write to those: it shows a guide to reformatting.

## 4. Follow on screen instructions

rockslop-flasher will walk you through it

Got a [YP3-S]({{ '/players/yp3-s/' | relative_url }}) or a [YP3-A]({{ '/players/yp3-a/' | relative_url }})? Pick the YP3 in rockslop, then your model under WHICH ONE? on the connect screen. Each player's page lists what's different.

rockslop-flasher can return you to stock whenever you want

## 5. Pick a theme!

[There are tons of fun themes that ship with your player](https://jayd.ml/2026/11/14/rockbox-on-yp3.html#themes). Pick one out! The stock one is the most boring one.


## Something went wrong!

If something isn't working, please open an issue on [GitHub](https://github.com/jaydens-tasty-slop/rockbox/issues)! Don't bother the rockbox folks, since these are unofficial builds.

If it's rockslop-flasher itself that fails (an error while installing or going back to stock), open it on [rockslop's issues]({{ site.repo_url }}/issues) instead.