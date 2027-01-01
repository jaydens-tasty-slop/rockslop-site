---
layout: player
title: YP3-A
parent: YP3
grand_parent: Players
nav_order: 2.1
permalink: /players/yp3-a/

# --- Identity ---
player: yp3-a
state: released          # a key of _data/states.yml
name_from: ours
name_note: "A for aluminum."
blurb: "A YP3 in an aluminum case and micro USB. B- "
stock_firmware: "yp3_2.0.0"
build_quality: { grade: "C+", note: "Sharp aluminum edges, cheap plastic on the top and bottom, a recessed screen that flexes, printed lettering." }

intro: |-
  A sibling of the [YP3](/players/yp3/) in a cheap feeling aluminum case and micro-usb. I'd avoid.

  **Watch out for look-alikes:** another aluminum model looks almost exactly like it but isn't a
  YP3-A. Look for a micro-USB port and no speaker grill: [how to tell them apart](#yp3-a-lookalike).

  {: .note #black-case }
  **Looks like a YP3-S, but is a YP3-A:** a black one with a round pad (M, VOL, previous, next), and an
  ON/OFF switch and **micro-USB** at the bottom. The speaker is on the back, and there's no brand on it.
  Pick **YP3-A** in rockslop, and hold Right or M for download mode. With stock version 2603231641
  ([GitHub issue #75](https://github.com/jaydens-tasty-slop/rockbox/issues/75)) you need
  rockslop 20270101_091008-507a095 or newer. Rockbox isn't confirmed on that one yet.

  {: .note }
  **YP3-A2:** some YP3-As are wired differently inside ([GitHub issue #65](https://github.com/jaydens-tasty-slop/rockbox/issues/65)).
  rockslop recognizes them and offers a [test build](https://github.com/jaydens-tasty-slop/rockbox/releases/tag/8e6f7061fd-261228-a2),
  marked PRE. For download mode, try Left first, then Right.

  {: .warning #mp230 }
  <span id="yp3-a3"></span>**YP3-A3 (MP230, K177):** the info screen says "MP230" or "K177"
  ([MP230](https://github.com/jaydens-tasty-slop/rockbox/issues/42), [K177](https://github.com/jaydens-tasty-slop/rockbox/issues/71)).
  They have another boot loader, so the ordinary YP3-A build doesn't fit them. There is only a
  [test build](https://github.com/jaydens-tasty-slop/rockbox/releases/tag/c662465957-261231-a3), and nobody has run it on a real one yet:
  pick **YP3-A** in the newest rockslop. The screen could stay dark and the player restart over and over.
  The release notes say how to get back: read them first.
  If rockslop refuses your K177, there is no build for it yet.
  The K177 has USB-C, not micro-USB, and "fPod" on the back: [pictures](#k177).

hardware_notes: |-
  How it differs from the YP3:

  - **Screen:** an ST7735-type panel instead of the YP3's GC9106
  - **Keys:** wired differently, to keep things interesting
  - **Power:** a cheapo slide switch on top, next to the microSD slot
  - **USB:** micro-USB, not USB-C (the [look-alike](#yp3-a-lookalike) has mini-USB)

problems: |-
  - **Clock:** sliding the power switch off resets the time, as it does on stock. Hold the center key
    to switch off instead, and the time is kept.
  - **No speaker:** the YP3-A doesn't have one, so the Speaker setting does nothing.
  - **Headphones:** distortion measures a little higher than the YP3's. We haven't compared it with
    the YP3-A's stock firmware yet.
  - **CHIP-8 games:** some diagonal moves can't be pressed.
  - **Battery life:** not measured against stock yet. It's the YP3's chip, so we don't expect a difference.
  - **As on the YP3:** some Opus files say "Not enough memory to play", and skipping into very large
    folders can take several seconds. After the FM radio, some themes leave too little memory for AAC,
    Opus, Vorbis or WMA files: see the [YP3's known problems](/players/yp3/#known-problems).
install: |-
  Install it with rockslop, following the [install guide](/install/). Three things differ from the YP3:

  1. On rockslop's connect screen, pick **YP3-A** under WHICH ONE?
  2. Turn it off with the slide switch, not by holding the center key.
  3. Hold **Right**, not Down, while you plug in USB.

  rockslop reads the player before it writes anything, and won't install a build that isn't made for it.
  The YP3, YP3-S, YP3-A and YP3-V share one build, which works out which board it's on when it
  starts. Before the first install, rockslop backs up the whole flash to your computer: keep that backup, because it's
  how rockslop takes you back to stock.

  After installing:

  - The first time it starts without USB, Rockbox shows a welcome screen. Press Home to close it. If you
    don't, it closes after 30 seconds and comes back next time.
  - **Home** is Up + Left, as on the YP3.
  - **Switching off:** hold the center key. That keeps the clock; the slide switch cuts the power at once.
  - **Leave the SD card in.** Without one, the player shows a "no card" picture and waits. On battery it
    switches itself off after 5 minutes; press the center key to start it again.
  - Games whose way out isn't obvious show their exit keys before they start.
# battery_note: ""

# --- Also known as ---
sold_as:
  names:
    - { name: ZYZY, note: "the brand on the box" }
    - { name: UP-TECH, note: "the brand on the back of a YP3-A2" }
    - { name: "Finesse fPod", note: "a YP3-A3" }
    - { name: K177, note: "a YP3-A3" }
    - { name: MP230, note: "a YP3-A3" }

buy:
  - { store: AliExpress, url: "https://www.aliexpress.us/item/3256809631908053.html", price: "$12.29" }

# --- Hardware (one value per row of _data/hardware.yml; "?" = unknown) ---
hardware:
  Processor:
    SoC: "SmartLink SL6801"
    CPU: "2x Cortex-M4, 64 MHz normal / 192 MHz max"
  Memory:
    RAM: "512 KiB SRAM"
    Code storage: "2 MiB SPI NOR"
    Execute in place (XIP): "Yes, as the YP3"
    Music storage: "microSD (slot on top)"
  Display & input:
    Display: "1.8\", 128x160, ST7735-type"
    Touch: "No"
    Buttons: "D-pad ring + center (marked MENU, VOL, ⏮, ⏭), power slide switch"
  Wireless & audio:
    Bluetooth: "Yes (no factory address)"
    Stock Bluetooth name: "spark_…"
    FM radio: "?"
    Microphone: "? (a MIC hole on the bottom)"
    Speaker: "No (the one in the black YP3-S case: on the back)"
  Physical:
    USB: "Micro-USB (the K177, a YP3-A3: USB-C)"
    Battery: "?"
    Case: "Aluminum with plastic end caps (ours is silver; a YP3-A2 came in blue). Some are in a black YP3-S case"

# --- Getting to download mode ---
download:
  short: "Switch off, hold Right + plug in USB"     # one line for the comparison table
  how: |-
    1. Unplug USB and slide the power switch off.

    2. Hold Right on the d-pad.

    3. Plug in USB, then let go of Right.

    4. The screen stays off. If it lights up, the player started normally: unplug and try again.

    ### Exiting download mode

    1. Unplug device
    2. Switch off

    (you can also unplug & press and hold center key for 10s+)
   
    > *NOTE:* Don't leave the player in download mode: the screen stays dark and it doesn't switch itself off and will drain the battery

  usb:
    stock: { id: "301a:2801", name: "SMTLINK CARDREADER" }
    download: { id: "301a:2800", name: "SMTLINK DEVICE 2.00" }
    rockbox: { id: "1209:0001", name: "Rockbox media player" }

# --- Battery: hours played from full to empty, same files, level-matched ---
battery:   # omit a value if not measured yet
  []

# --- Features (states for the comparison table; the released build's) ---
features:
  Audio formats: { state: partial, note: "As the YP3: plays MP3, AAC, WMA, FLAC, ALAC, Vorbis, Opus and WAV; no Musepack, WMA Pro, RealAudio or chiptunes." }
  DSP and effects: { state: partial, note: "As the YP3: no crossfade, pitch and speed control or surround." }
  Cuesheets: { state: missing, note: "Left out to save RAM, as on the YP3." }
  Skins and themes: working
  Theme backdrop pictures: { state: missing, note: "As the YP3: no RAM for them." }
  Album art: { state: missing, note: "As the YP3: no RAM for cover bitmaps." }
  Other UI languages: { state: missing, note: "English only, as the YP3." }
  Voice and spoken menus: { state: missing, note: "As the YP3." }
  Key lock: { state: missing, note: "As the YP3." }
  Browse and play from folders: working
  Large folders: { state: partial, note: "As the YP3: up to 512 files per folder." }
  Long playlists: { state: partial, note: "As the YP3: up to 400 tracks." }
  Database (tag browser): { state: partial, note: "As the YP3." }
  Directory cache: { state: missing, note: "As the YP3." }
  Bookmarks: working
  Plugins and games: { state: working, note: "As the YP3." }
  Plugins run while music plays: { state: missing, note: "As the YP3: music stops while a plugin runs." }
  Wired audio playback: { state: working, note: "Distortion a little higher than the YP3's; not yet compared with stock." }
  Bluetooth audio (A2DP): { state: working, note: "No factory address: Rockbox makes one from the SD card, so a new card means pairing again." }
  Bluetooth gamepads and keyboards: working
  Video playback: working
  Built-in speaker: { state: na, note: "It has no speaker; the Speaker setting does nothing." }
  FM radio: unknown
  FM recording: unknown
  Microphone recording: unknown
  Real power-off and wake: { state: working, note: "Hold the center key to switch off; that keeps the clock. The slide switch cuts the power at once." }
  Touchscreen: na
  Real-time clock and alarm: { state: partial, note: "Keeps time while on. Sliding the switch off resets it, as on stock; holding the center key to switch off keeps it. The alarm isn't tested." }
  Charge limit: working
  Flash with rockslop: { state: working, note: "Pick YP3-A under WHICH ONE? on the connect screen." }
  Return to stock with rockslop: { state: working, note: "Writes back the backup rockslop made before the first install." }

# --- Status table (state: a key of _data/states.yml; the released build's) ---
status:
  Core:
    - { name: Boot and power-on, state: working, note: "Boots from the SPI NOR like the YP3, and starts from its power switch." }
    - { name: Real power-off and wake, state: working, note: "Hold the center key to switch off; that keeps the clock. The slide switch cuts the power at once." }
    - { name: Recovery to download mode, state: working, note: "Switch off, Right + USB. Rockbox and stock can also be sent there over USB, without the keys." }
  Display & input:
    - { name: LCD 128x160, state: working, note: "ST7735-type, right way up, right colors." }
    - { name: Buttons, state: working, note: "Hand-tested, Up + Left (Home) included. One stray Right seen once." }
  Audio:
    - { name: MP3 / FLAC / Vorbis / Opus / AAC / WMA, state: working, note: "Codecs load from the SD card, as on the YP3." }
    - { name: Headphone output, state: working, note: "Distortion a little higher than the YP3's; not yet compared with stock." }
    - { name: Speaker, state: na, note: "No speaker." }
    - { name: Recording from the mic, state: unknown, note: "" }
  Radio & wireless:
    - { name: FM radio, state: unknown, note: "" }
    - { name: Bluetooth audio (A2DP + AVRCP), state: working, note: "All our Bluetooth tests pass. Address made from the SD card." }
    - { name: Bluetooth gamepads and keyboards, state: working, note: "" }
  Storage & USB:
    - { name: microSD, state: working, note: "4-bit bus." }
    - { name: USB, state: working, note: "" }
  Power:
    - { name: Battery monitoring, state: working, note: "" }
    - { name: Charging control, state: working, note: "Charge Limit stops at the set level." }
  Software:
    - { name: Real-time clock and alarm, state: partial, note: "Sliding the switch off resets the time, as on stock; a center-key switch-off keeps it. Alarm untested." }
    - { name: Plugins and games, state: working, note: "As the YP3." }
    - { name: Video playback, state: working, note: "" }
---

## Telling it from the look-alike
{: #yp3-a-lookalike }

{% include yp3-a-vs-lookalike.md %}

## The K177
{: #k177 }

![The K177: front, back with "fPod", bottom with headphone jack, microphone and USB-C, top with card slot and power switch]({{ '/assets/images/yp3-a/k177.jpg' | relative_url }})
