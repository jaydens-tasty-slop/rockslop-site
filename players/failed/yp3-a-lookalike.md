---
layout: player
title: YP3-A look-alike
parent: Failed Ports
grand_parent: Players
nav_order: 3
permalink: /players/failed/yp3-a-lookalike/

# --- Identity ---
player: yp3-a-lookalike
failed: true
state: unknown          # a key of _data/states.yml ("Untested")
name_from: ours
name_note: "A description, not a model name."
chip: "?"
blurb: "Looks just like the YP3-A but isn't one. Mine was defective & returned, not much known about it."

intro: |-
  Looks just like the [YP3-A](/players/yp3-a/) but isn't one. Mine arrived with 
  swollen battery and broken buttons so I returned it, not much is known about it.

# --- Also known as ---
sold_as:
  names:
    - { name: NVPONE, note: "the brand on the back sticker" }
  ids: ["Model M01 (back sticker; the D30 has the same one)"]

# buy: the listing isn't recorded

# --- Hardware (one value per row of _data/hardware.yml; "?" = unknown) ---
hardware:
  Processor:
    SoC: "?"
    CPU: "?"
  Memory:
    RAM: "?"
    Code storage: "?"
    Execute in place (XIP): "?"
    Music storage: "microSD (slot on top)"
  Display & input:
    Display: "? (the YP3-A's size)"
    Touch: "No"
    Buttons: "D-pad ring + center (marked MENU, VOL, ⏮, ⏭), power slide switch"
  Wireless & audio:
    Bluetooth: "?"
    FM radio: "?"
    Microphone: "? (a MIC hole on the bottom)"
    Speaker: "Yes (star-shaped grill on the back)"
  Physical:
    USB: "Mini-USB"
    Battery: "? (ours was swollen)"
    Case: "Aluminum (ours was silver)"

# --- Why it failed ---
why:
  Unit: "Arrived with a swollen battery that wouldn't hold a charge. Returned."
  Triage: "None."
  Verdict: "Unknown. If you want the YP3-A, check that you aren't getting this one."
---

## Telling it from the YP3-A

{% include yp3-a-vs-lookalike.md %}
