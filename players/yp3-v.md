---
layout: player
title: YP3-V
parent: Players
nav_order: 1.4
permalink: /players/yp3-v/

# --- Identity ---
player: yp3-v
state: triage          # a key of _data/states.yml
name_from: ours
name_note: "V for its volume keys."
no_flasher: true    # rockslop stops before writing (E301): no Download button
blurb: "A YP3 look-alike with power and volume keys on the side. Not supported yet."
stock_firmware: "? (close to the YP3's, its owner says)"

intro: |-
  A look-alike of the [YP3](/players/yp3/), sold as the MP3-01F, but featuring power and volume keys on the side.

  It looks like an older variant. We are investigating if we can add support, see
  [rockbox#16](https://github.com/jaydens-tasty-slop/rockbox/issues/16) for news.

problems: ""
# hardware_notes: ""
# install: ""
# battery_note: ""

# --- Also known as ---
sold_as:
  names:
    - { name: MP3-01F, note: "the name it gives itself" }
  note: "Sold in white and black. YP3-V is an internal codename."

buy:
  - { store: AliExpress, url: "https://www.aliexpress.com/item/1005010478808910.html", note: "" }

# --- Hardware (one value per row of _data/hardware.yml; "?" = unknown) ---
hardware:
  Processor:
    SoC: "SmartLink SL6801 (as rockslop reads it)"
    CPU: "?"
  Memory:
    RAM: "?"
    Code storage: "?"
    Execute in place (XIP): "?"
    Music storage: "?"
  Display & input:
    Display: "1.8\" (listing)"
    Touch: "No"
    Buttons: "D-pad + center, with power and volume keys on the side"
  Wireless & audio:
    Bluetooth: "? (the listing says yes)"
    Stock Bluetooth name: "?"
    FM radio: "? (the listing says yes)"
    Microphone: "? (the listing says it records)"
    Speaker: "? (a grill on the back in the listing photos)"
  Physical:
    USB: "?"
    Battery: "?"
    Case: "? (white or black)"
---
