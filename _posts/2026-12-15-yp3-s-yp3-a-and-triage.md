---
title: "Two more YP3 variants supported: YP3-S and YP3-A!"
description: Two more YP3 variants are supported!
# Draft: goes live with the YP3-S/A release (staging/make-release-patch.py removes this).
published: false
---

I just pushed builds for two new YP3 variants - the [YP3-S]({{ '/players/yp3-s/' | relative_url }}) and the [YP3-A]({{ '/players/yp3-a/' | relative_url }})!

The YP3-S has a power switch and comes in lots of pretty colors, the YP3-A has
a rather sharp aluminum shell! Note that the build quality is fairly poor on 
both of these players.

Note that both of these players have power switches. If you switch it off, the
clock gets reset. You can power them off instead by pressing and holding the
center key like a regular YP3 that doesn't have a switch.

## rockslop Triage: help us help you!

The latest builds of our rockslop flasher tool can triage an unknown player.
See See [Triage a new player]({{ '/development/triage/' | relative_url }}) if
you have a YP3/YP4/Tengsen player that isn't already supported.

## Other fixes

- Fix bugs that got the player stuck in recovery mode after a hang or reset
- Gracefully handle a missing SD card with a diagram and a message instead of panicing
- Fix a ghost select press on startup
- Fix recharging after battery running completely flat
- New plugins tell you how to escape them before launching
- First boot welcome screen telling you the "Home" shortcut for your device

## Rockslop 

Rockslop was heavily reworked to include newer players. There is a new quiz to 
help you ID your variant, and it rejects exFAT cards. There is also an update
check once a day.

- New: Quiz to help you ID new MP3 player variants
- New: way 
- Fix: spurious "battery too low" warnings
- New: once daily update checks
- Fix: Safer restores matching your variant
- New: `--all-gas-no-brakes-brick-my-player` flag for the flashers. Disables
  most of the checks. Probably a bad idea to use, but hey it's your player!

## Found a bug?

[Report it]({{ site.issues_url }}). If it's an issue with the rockslop flasher, use
[rockslop's issues]({{ site.repo_url }}/issues) instead.

[Download rockslop]({{ site.releases_url }}){: .btn .btn-primary }
