---
layout: player
title: YP3-T24MS
parent: YP3
grand_parent: Players
nav_order: 2.26
permalink: /players/yp3-t24ms/

# --- Identity ---
player: yp3-t24ms
state: triage          # a key of _data/states.yml
name_from: ours
name_note: "T24M + switch."
blurb: "YP3 touchscreen with a power slider."
stock_firmware: "yp3_2.0.46"

intro: |-
  YP3 touchscreen with a power slider ([GitHub issue #66](https://github.com/jaydens-tasty-slop/rockbox/issues/66)).

  {: .warning }
  **There is no Rockbox for this player yet.** Don't install another player's build on it.

problems: ""

# --- Also known as ---
sold_as:
  names:
    - { name: Zenwire K1 }
    - { name: P1 }

# --- Hardware (one value per row of _data/hardware.yml; "?" = unknown) ---
hardware:
  Processor:
    SoC: "SmartLink SL6801"
    CPU: "2x Cortex-M4, as the YP3"
  Memory:
    RAM: "512 KiB SRAM, as the YP3"
    Code storage: "2 MiB SPI NOR"
    Execute in place (XIP): "Yes, as the YP3"
    Music storage: "microSD (slot on the left)"
  Display & input:
    Display: "2.4\", 240x320, GC9306/GC9307 type"
    Touch: "Yes (FocalTech type, not confirmed)"
    Buttons: "Vol+, lock/power, Vol- on the right edge; ON/OFF slide switch at the bottom"
  Wireless & audio:
    Bluetooth: "Yes"
    Stock Bluetooth name: "YP3_…"
    FM radio: "Yes (RDA5807 type)"
    Microphone: "Yes (stock has a voice recorder)"
    Speaker: "Yes, on the back"
  Physical:
    USB: "USB-C and 3.5 mm jack at the bottom"
    Battery: "?"
    Case: "Black: aluminum frame, glass back"

# --- Getting to download mode ---
download:
  short: "Switch off, hold Vol+ + plug in USB"     # one line for the comparison table
  how: |-
    1. Unplug USB and switch the player off.

    2. Hold Vol+.

    3. Plug in USB.

  usb:
    download: { id: "301a:2800", name: "SMTLINK DEVICE 2.00" }
---
