---
layout: player
title: YP3-AW
parent: YP3
grand_parent: Players
nav_order: 2.65
permalink: /players/yp3-aw/

# --- Identity ---
player: yp3-aw
state: triage          # a key of _data/states.yml
name_from: ours
name_note: "Landscape screen."
blurb: "A wide screen and five buttons in a ring."
stock_firmware: "?"

intro: |-
  A YP3 with a landscape screen and five buttons in a ring ([GitHub issue #76](https://github.com/jaydens-tasty-slop/rockbox/issues/76)).
  It looks like an iPod nano (3rd generation), but the wheel isn't a touch wheel. Inside it's close to the [YP3-A](/players/yp3-a/).

  {: .warning }
  **There is no Rockbox for this player yet.** It needs its own build, and there is no date for one.
  The YP3-A's build isn't made for it: the picture would lie on its side. Nobody has tried it.

problems: ""

# --- Also known as ---
sold_as:
  names:
    - { name: Drumstone Music Player }
  note: "[This one on Amazon India](https://www.amazon.in/dp/B0H1HTP83Y) looks the same. The photo is a shop's, of one with CASON on the back."

# --- Hardware (one value per row of _data/hardware.yml; "?" = unknown) ---
hardware:
  Processor:
    SoC: "SmartLink SL6801"
    CPU: "2x Cortex-M4, as the YP3"
  Memory:
    RAM: "512 KiB SRAM, as the YP3"
    Code storage: "2 MiB SPI NOR"
    Execute in place (XIP): "Yes, as the YP3"
    Music storage: "?"
  Display & input:
    Display: "160x128, landscape"
    Touch: "No"
    Buttons: "Five plain buttons in a ring, like a click wheel"
  Wireless & audio:
    Bluetooth: "?"
    Stock Bluetooth name: "?"
    FM radio: "?"
    Microphone: "?"
    Speaker: "?"
  Physical:
    USB: "?"
    Battery: "?"
    Case: "?"

# --- Getting to download mode ---
download:
  short: "Switch off, hold Right + plug in USB"     # one line for the comparison table
  how: |-
    1. Unplug USB and switch the player off.

    2. Hold Right.

    3. Plug in USB.

  usb:
    download: { id: "301a:2800", name: "SMTLINK DEVICE 2.00" }
---
