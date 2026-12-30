---
layout: player
title: YP3-A2
parent: YP3
grand_parent: Players
nav_order: 2.15
permalink: /players/yp3-a2/

# --- Identity ---
player: yp3-a2
state: prerelease          # a key of _data/states.yml
name_from: ours
blurb: "Looks like a YP3-A, wired differently inside."
stock_firmware: "yp3_2.0.43"

intro: |-
  Looks like a [YP3-A](/players/yp3-a/) but is wired differently inside ([GitHub issue #65](https://github.com/jaydens-tasty-slop/rockbox/issues/65)).

  {: .warning }
  **There is only a test build for this player.** Don't install the YP3-A's build on it.

problems: "None reported yet."
pre_release: |-
  rockslop offers the [test build](https://github.com/jaydens-tasty-slop/rockbox/releases/tag/8e6f7061fd-261228-a2)
  when it finds a YP3-A2, marked PRE. Its notes list the keys.

# --- Status: one owner's report in issue 65 ---
status:
  Reported by one owner:
    - { name: Install with rockslop, state: working, note: "" }
    - { name: Music on headphones, state: working, note: "" }
    - { name: Bluetooth audio, state: working, note: "" }
    - { name: Charging, state: working, note: "Slow on purpose in this build." }
    - { name: "Radio, recording, speaker, battery life", state: unknown, note: "" }

# --- Also known as ---
sold_as:
  names:
    - { name: UP-TECH, note: "the brand on the back" }

# --- Hardware (one value per row of _data/hardware.yml; "?" = unknown) ---
hardware:
  Processor:
    SoC: "SmartLink SL6801"
    CPU: "2x Cortex-M4, as the YP3"
  Memory:
    RAM: "512 KiB SRAM, as the YP3"
    Code storage: "2 MiB SPI NOR"
    Execute in place (XIP): "Yes, as the YP3"
    Music storage: "microSD (slot on top)"
  Display & input:
    Display: "128x160"
    Touch: "No"
    Buttons: "D-pad ring + center (marked MENU, VOL, ⏮, ⏭), power slide switch on top"
  Wireless & audio:
    Bluetooth: "Yes"
    Stock Bluetooth name: "?"
    FM radio: "?"
    Microphone: "? (a MIC marking at the bottom)"
    Speaker: "?"
  Physical:
    USB: "Micro-USB and 3.5 mm jack at the bottom"
    Battery: "?"
    Case: "Aluminum with plastic end caps (blue)"

# --- Getting to download mode ---
download:
  short: "Switch off, hold Left + plug in USB"     # one line for the comparison table
  how: |-
    1. Unplug USB and slide the power switch off.

    2. Hold Left on the d-pad. If the player isn't found, try Right.

    3. Plug in USB.

  usb:
    download: { id: "301a:2800", name: "SMTLINK DEVICE 2.00" }
---
