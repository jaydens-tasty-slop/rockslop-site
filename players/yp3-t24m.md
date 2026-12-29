---
layout: player
title: YP3-T24M
parent: YP3
grand_parent: Players
nav_order: 2.25
permalink: /players/yp3-t24m/

# --- Identity ---
player: yp3-t24m
state: triage          # a key of _data/states.yml
name_from: ours
name_note: "Touch, 2.4\", metal."
blurb: "A smaller T28M."
stock_firmware: "yp3_2.0.43"

intro: |-
  A smaller [YP3-T28M](/players/yp3-t28m/), with a 2.4" touchscreen ([GitHub issue #52](https://github.com/jaydens-tasty-slop/rockbox/issues/52)).

  {: .warning }
  **There is no Rockbox for this player yet.** Don't install another player's build on it.

problems: ""

# --- Also known as ---
sold_as:
  names:
    - { name: Jolike M4 }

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
    Display: "2.4\", 240x320"
    Touch: "Yes (CST816D)"
    Buttons: "3 on the right edge, volume keys among them"
  Wireless & audio:
    Bluetooth: "Yes"
    Stock Bluetooth name: "?"
    FM radio: "Yes (RDA5807M)"
    Microphone: "Yes (stock has a voice recorder)"
    Speaker: "? (it has a speaker amplifier)"
  Physical:
    USB: "?"
    Battery: "?"
    Case: "Metal"

# --- Getting to download mode ---
download:
  short: "Hold Vol+ + plug in USB"     # one line for the comparison table
  how: |-
    1. Turn the player off and unplug USB.

    2. Hold Vol+.

    3. Plug in USB.

    > *NOTE:* Don't leave the player in download mode: on the YP3 family it doesn't switch itself off.

  usb:
    download: { id: "301a:2800", name: "SMTLINK DEVICE 2.00" }
---
