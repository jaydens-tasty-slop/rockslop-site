---
layout: player
title: YP3-A
parent: Players
nav_order: 1.2
permalink: /players/yp3-a/

# --- Identity ---
player: yp3-a
state: dev          # a key of _data/states.yml
name_from: ours
name_note: "A for aluminum."
no_flasher: true    # rockslop can't install it yet: no Download button
blurb: "A YP3 in an aluminum case and micro USB. B- "
stock_firmware: "yp3_2.0.0"
build_quality: { grade: "C+", note: "Sharp aluminum edges, cheap plastic on the top and bottom, a recessed screen that flexes, printed lettering." }

intro: |-
  A sibling of the [YP3](/players/yp3/) in a cheap feeling aluminum case and micro-usb. I'd avoid.

  **Watch out for look-alikes:** another aluminum model looks almost exactly like it but isn't a
  YP3-A. Look for a micro-USB port and no speaker grill: [how to tell them apart](#yp3-a-lookalike).

hardware_notes: |-
  How it differs from the YP3:

  - **Screen:** an ST7735-type panel instead of the YP3's GC9106
  - **Keys:** wired differently, to keep things interesting
  - **Power:** a cheapo slide switch on top, next to the microSD slot
  - **USB:** micro-USB, not USB-C (the [look-alike](#yp3-a-lookalike) has mini-USB)

problems: ""
# install: ""
# battery_note: ""

# --- Also known as ---
sold_as:
  names:
    - { name: ZYZY, note: "the brand on the box" }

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
    Speaker: "?"
  Physical:
    USB: "Micro-USB"
    Battery: "?"
    Case: "Aluminum with plastic end caps (ours is silver)"

# --- Getting to download mode ---
download:
  short: "Switch off, hold Right + plug in USB"     # one line for the comparison table
  how: |-
    1. Unplug USB and slide the power switch off.

    2. Hold Right on the d-pad.

    3. Plug in USB, then let go of Right.

    4. The screen stays off. If it lights up, the player started normally: unplug and try again.

    ### Exiting download mode

    There's no reset button. Unplug USB: with the switch off, that turns the player off. Slide the
    switch on to start it normally.

  usb:
    stock: { id: "301a:2801", name: "SMTLINK CARDREADER" }
    download: { id: "301a:2800", name: "SMTLINK DEVICE 2.00" }
    rockbox: { id: "1209:0001", name: "Rockbox media player" }

# --- Battery: hours played from full to empty, same files, level-matched ---
battery:   # omit a value if not measured yet
  []

# --- Features (states for the comparison table; the development build's) ---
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
  Wired audio playback: working
  Bluetooth audio (A2DP): { state: working, note: "No factory address: Rockbox makes one from the SD card, so a new card means pairing again." }
  Bluetooth gamepads and keyboards: working
  Video playback: working
  Built-in speaker: unknown
  FM radio: unknown
  FM recording: unknown
  Microphone recording: unknown
  Real power-off and wake: { state: partial, note: "The slide switch turns it off and on. Switching on is fixed in the latest build but not re-tested here yet; Rockbox's own power-off isn't tested." }
  Touchscreen: na
  Real-time clock and alarm: { state: partial, note: "The alarm isn't tested, nor whether the time survives the switch." }
  Charge limit: working
  Flash with rockslop: { state: planned, note: "Not until the flasher can tell this board from a YP3." }
  Return to stock with rockslop: planned

# --- Status table (state: a key of _data/states.yml; the development build's) ---
status:
  Core:
    - { name: Boot and power-on, state: partial, note: "Boots from the SPI NOR like the YP3. The battery estimate can start near empty right after switch-on." }
    - { name: Real power-off and wake, state: partial, note: "The slide switch does it. Switch-on fixed, not re-tested on this board yet." }
    - { name: Recovery to download mode, state: working, note: "Switch off, Right + USB. Rockbox and stock can also be sent there over USB, without the keys." }
  Display & input:
    - { name: LCD 128x160, state: working, note: "ST7735-type, right way up, right colors." }
    - { name: Buttons, state: working, note: "Hand-tested, Up + Left (Home) included. One stray Right seen once." }
  Audio:
    - { name: MP3 / FLAC / Vorbis / Opus / AAC / WMA, state: working, note: "Codecs load from the SD card, as on the YP3." }
    - { name: Headphone output, state: working, note: "" }
    - { name: Speaker, state: unknown, note: "" }
    - { name: Recording from the mic, state: unknown, note: "" }
  Radio & wireless:
    - { name: FM radio, state: unknown, note: "" }
    - { name: Bluetooth audio (A2DP + AVRCP), state: working, note: "All our Bluetooth tests pass. Address made from the SD card." }
    - { name: Bluetooth gamepads and keyboards, state: working, note: "" }
  Storage & USB:
    - { name: microSD, state: working, note: "4-bit bus." }
    - { name: USB, state: working, note: "" }
  Power:
    - { name: Battery monitoring, state: partial, note: "Reads the cell. Right after switch-on the estimate starts too low." }
    - { name: Charging control, state: working, note: "Charge Limit stops at the set level." }
  Software:
    - { name: Real-time clock and alarm, state: partial, note: "Alarm and keeping time across the switch untested." }
    - { name: Plugins and games, state: working, note: "As the YP3." }
    - { name: Video playback, state: working, note: "" }
---

## Telling it from the look-alike
{: #yp3-a-lookalike }

{% include yp3-a-vs-lookalike.md %}
