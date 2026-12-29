---
layout: player
title: YP3-T28M
parent: YP3
grand_parent: Players
nav_order: 2.2
permalink: /players/yp3-t28m/

# --- Identity ---
player: yp3-t28m
no_flasher: true       # not in rockslop's normal list yet: hides the Download button
state: dev          # a key of _data/states.yml
name_from: ours
name_note: "Touch, 2.8\", metal."
blurb: "The YP3's chip behind a 2.8\" touchscreen."
stock_firmware: "yp3_2.0.43"
build_quality: { grade: "A-", note: "Metal frame, nice buttons, feels solid. The screen's pixel density isn't great." }

intro: |-
  The [YP3](/players/yp3/)'s chip in a metal frame with a 2.8" touchscreen.

  Note: YP3-T28M (touch, 2.8", metal) is a made up model name for rockslop.

  Over USB it looks exactly like a YP3. [Check which one you have](/players/yp3/#yp3-family)
  before you flash anything.

problems: ""
# hardware_notes: ""
# install: ""
# battery_note: ""

# --- Also known as ---
sold_as:
  note: "No name on the player or the box; YP3-T28M is ours."

# buy: the AliExpress listing in the triage notes may be the 2.4" model's: confirm it first
#  - { store: AliExpress, url: "https://www.aliexpress.us/item/3256812344521260.html", price: "paid $19.25" }

# --- Hardware (one value per row of _data/hardware.yml; "?" = unknown) ---
hardware:
  Processor:
    SoC: "SmartLink SL6801"
    CPU: "2x Cortex-M4, as the YP3"
  Memory:
    RAM: "512 KiB SRAM"
    Code storage: "2 MiB SPI NOR"
    Execute in place (XIP): "Yes, as the YP3"
    Music storage: "microSD (slot on the left)"
  Display & input:
    Display: "2.8\", 240x320, ST7789S"
    Touch: "Yes (CST726)"
    Buttons: "Power, Vol+, Vol- and a reset pinhole, on the right edge"
  Wireless & audio:
    Bluetooth: "Yes (5.3)"
    Stock Bluetooth name: "YP3_…"
    FM radio: "Yes"
    Microphone: "? (stock has a voice recorder)"
    Speaker: "? (grill on the top edge)"
  Physical:
    USB: "USB-C"
    Battery: "?"
    Case: "Metal frame"

# --- Getting to download mode ---
download:
  short: "Hold Vol Up + plug in USB"     # one line for the comparison table
  how: |-
    1. Turn the player off and unplug USB.

    2. Hold Vol Up (+).

    3. Plug in USB.

    4. If the player starts up normally instead, unplug it and try again.

    ### Exiting download mode

    1. Unplug USB
    2. Press reset pinhole

    > *NOTE:* Don't leave the player in download mode: the screen stays dark and it doesn't switch itself off.

  usb:
    stock: { id: "301a:2801", name: "USB2.0 Device" }
    download: { id: "301a:2800", name: "SMTLINK DEVICE 2.00" }
---
