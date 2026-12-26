---
layout: player
title: YP4
parent: Players
nav_order: 1.3
permalink: /players/yp4/

# --- Identity ---
recommended: "Prettiest Screen"   # on the Players page's recommendations: listed first, with a star
player: yp4
state: triage          # a key of _data/states.yml
name_from: firmware
name_note: "Its stock firmware calls itself the yp4 firmware."
blurb: "A YP3-like body around a bigger chip: more keys, twice the RAM, a lovely screen."
stock_firmware: "v1.3.3 (\"yp4\"; the D30 and M7 run it too)"
build_quality: { grade: "A-", note: "Molded buttons, a nice screen, hard plastic (no grippy coating), and a pleasing rounded design." }

intro: |-
  A white, black or other-colored player with a rounded screen. More buttons, and a surprisingly nice screen with good black levels and
  vivid colors. Unfortunantly it is rounded though. I quite like it.


problems: "The screen's resolution isn't confirmed: the manual says 240x296."
# hardware_notes: ""
# install: ""
# battery_note: ""

# --- Also known as ---
sold_as:
  note: "No brand. It comes in the same box as the YP3."

buy:
  - { store: AliExpress, url: "https://www.aliexpress.us/item/3256812251924708.html", price: "was $22.89", note: "Out of stock (December 26, 2026), may come back at a new link" }

# --- Hardware (one value per row of _data/hardware.yml; "?" = unknown) ---
hardware:
  Processor:
    SoC: "SmartLink SL6806"
    CPU: "2x Cortex-M4 (clock: ?)"
  Memory:
    RAM: "1 MiB SRAM"
    Code storage: "4 MiB SPI NOR"
    Execute in place (XIP): "Probably, as the SL6801 (not proven)"
    Music storage: "microSD (slot on the left)"
  Display & input:
    Display: "2\" (sold as 1.8\"), GC9307; 240x296 per the manual (unconfirmed)"
    Touch: "No"
    Buttons: "M, Back, d-pad + center (center is power), reset pinhole"
  Wireless & audio:
    Bluetooth: "Yes"
    Stock Bluetooth name: "P20 Player_…"
    FM radio: "Yes"
    Microphone: "Yes"
    Speaker: "? (the box says it has one)"
  Physical:
    USB: "USB-C"
    Battery: "?"
    Case: "Hard plastic (white, black or another color), no grippy coating"

# --- Getting to download mode ---
download:
  short: "Hold M + plug in USB"     # one line for the comparison table
  how: |-
    1. Turn the player off and unplug USB.

    2. Hold M.

    3. Plug in USB.

    4. If the player starts up normally instead, unplug it and try again.

    The stock firmware's MTP mode has the same USB ID as download mode.

    ### Exiting download mode

    1. Unplug USB
    2. Hold center key for 10s+ 
    
    OR

    1. Unplug USB
    2. Press Reset pinhole
    
    > *NOTE:* Don't leave the player in download mode: the screen stays dark and it doesn't switch itself off.

  usb:
    stock: { id: "301a:2800", name: "USB2.0 Device (MTP)" }
    download: { id: "301a:2800", name: "SMTLINK DEVICE 2.00" }
---
