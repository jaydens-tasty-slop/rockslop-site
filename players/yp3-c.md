---
layout: player
title: YP3-C
parent: YP3
grand_parent: Players
nav_order: 2.4
permalink: /players/yp3-c/

# --- Identity ---
player: yp3-c
state: released          # a key of _data/states.yml
name_from: ours
blurb: "YP3 with a clip."
stock_firmware: "yp3_2.0.43"

intro: |-
  YP3 with a clip. One owner runs Rockbox on it ([GitHub issue #60](https://github.com/jaydens-tasty-slop/rockbox/issues/60)); radio,
  recording and battery life haven't been tried on a real one.

problems: ""
# install: ""
# battery_note: ""

# --- Also known as ---
sold_as:
  note: "No brand or model name on it."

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
    Display: "1.8\", 128x160, GC9106, as the YP3"
    Touch: "No"
    Buttons: "Previous, Play/Pause (also power), Next; Vol+, Vol-, M on the right edge; reset pinhole"
  Wireless & audio:
    Bluetooth: "Yes"
    Stock Bluetooth name: "YP3_…"
    FM radio: "Yes"
    Microphone: "?"
    Speaker: "Yes, on the back"
  Physical:
    USB: "USB-C (bottom), 3.5 mm jack on top"
    Battery: "?"
    Case: "Black, with a clip on the back"

# --- Getting to download mode ---
download:
  short: "Switch off, hold M + plug in USB"     # one line for the comparison table
  how: |-
    1. Unplug USB and turn the player off: hold Play/Pause.

    2. Hold M, the lowest key on the right side.

    3. Plug in USB.

  usb:
    download: { id: "301a:2800", name: "SMTLINK DEVICE 2.00" }
---
