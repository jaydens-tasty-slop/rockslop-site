---
layout: player
title: YP3-CPR
parent: YP3
grand_parent: Players
nav_order: 2.6
permalink: /players/yp3-cpr/

# --- Identity ---
player: yp3-cpr
state: triage          # a key of _data/states.yml
name_from: ours
name_note: "Capacitive keys, Power switch, Record key."
blurb: "Touch keys, a power switch and a record key."
stock_firmware: "yp3_2.0.0"

intro: |-
  A YP3 with touch keys on the front, a power switch and a record key ([GitHub issue #70](https://github.com/jaydens-tasty-slop/rockbox/issues/70)).

  {: .warning }
  **There is no Rockbox for this player yet.** The YP3-S's build starts on it, but the front keys don't work.

problems: ""

# --- Also known as ---
sold_as:
  note: "Sold on Temu as a generic MP3 player."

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
    Display: "1.77\", 128x160"
    Touch: "No (touch keys only)"
    Buttons: "Touch keys on the front: up, down, previous, play/pause, next, menu, back; screen and record keys on the side; ON/OFF switch at the bottom"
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
  short: "?"     # one line for the comparison table
  how: "Which key to hold isn't known yet."
  usb:
    stock: { id: "301a:2801", name: "SMTLINK CARDREADER 1.00" }
    download: { id: "301a:2800", name: "SMTLINK DEVICE 2.00" }
---
