---
layout: player
title: YP3-S
parent: YP3
grand_parent: Players
nav_order: 2
permalink: /players/yp3-s/

# --- Identity ---
player: yp3-s
state: released          # a key of _data/states.yml
name_from: ours
name_note: "S for its power slide switch."
blurb: "A YP3 with a power slide switch and a different screen."
stock_firmware: "yp3_2.0.43"
build_quality: { grade: "C", note: "The case doesn't quite line up, and the buttons feel chintzier, with printed markings. Pretty colors, though." }

intro: |-
  A sibling of the [YP3](/players/yp3/) with pretty colors and worse build quality.

hardware_notes: |-
  How it differs from the YP3:

  - **Screen:** an ST7735S instead of the YP3's GC9106
  - **Keys:** wired differently from the YP3 and YP3-A because nothing is sacred
  - **Power:** a slide switch on the bottom
  - **SD card:** the slot is on the right-hand edge.
  - **Colors:** sold in pink, red, blue, green, black and white, all with printed key labels. A black one
    looks a lot like a YP3: [the family table](/players/yp3/#yp3-family) shows how to tell them apart.

  **Micro-USB version:** we've seen one with a micro-USB port and the card slot on the left. Rockbox
  runs on it, but pick **YP3-A** in rockslop: its buttons are wired that way. Buttons mixed up? Run
  `rockslop-cli board-flag set yp3-a`. For download mode, hold **Right**, not Left.
  There's also a [black one](/players/yp3-a/#black-case) that is a YP3-A inside.

problems: |-
  - **Clock:** sliding the power switch off resets the time, as it does on stock. Hold the center key
    to switch off instead, and the time is kept.
  - **Home:** it's Up + Right (Down + Right works too). Up + Left reads as just Left.
  - **CHIP-8 games:** some diagonal moves can't be pressed.
  - **Bluetooth:** there's no factory Bluetooth address, so Rockbox keeps one on the SD card. A new or
    reformatted card means pairing your headphones again.
  - **Battery life:** not measured against stock yet. It's the YP3's chip, so we don't expect a difference.
  - **As on the YP3:** some Opus files say "Not enough memory to play", and skipping into very large
    folders can take several seconds. After the FM radio, some themes leave too little memory for AAC,
    Opus, Vorbis or WMA files: see the [YP3's known problems](/players/yp3/#known-problems).
install: |-
  Install it with rockslop, following the [install guide](/install/). Three things differ from the YP3:

  1. On rockslop's connect screen, pick **YP3-S** under WHICH ONE?
  2. Turn it off with the slide switch, not by holding the center key.
  3. Hold **Left**, not Down, while you plug in USB.

  rockslop reads the player before it writes anything, and won't install a build that isn't made for it.
  The YP3, YP3-S, YP3-A and YP3-V share one build, which works out which board it's on when it
  starts. Before the first install, rockslop backs up the whole flash to your computer: keep that backup, because it's
  how rockslop takes you back to stock.

  After installing:

  - The first time it starts without USB, Rockbox shows a welcome screen. Press Home to close it. If you
    don't, it closes after 30 seconds and comes back next time.
  - **Home** is Up + Right (Down + Right works too). Up + Left reads as just Left.
  - **Switching off:** hold the center key. That keeps the clock; the slide switch cuts the power at once.
  - **Leave the SD card in.** Without one, the player shows a "no card" picture and waits. On battery it
    switches itself off after 5 minutes; press the center key to start it again.
  - Games whose way out isn't obvious show their exit keys before they start.
# battery_note: ""

# --- Also known as ---
sold_as:
  note: "No brand on the player; the box says \"Mini music player\"."

buy:
  - { store: AliExpress, url: "https://www.aliexpress.us/item/3256809714451400.html", price: "$12.65" }

# --- Hardware (one value per row of _data/hardware.yml; "?" = unknown) ---
hardware:
  Processor:
    SoC: "SmartLink SL6801"
    CPU: "2x Cortex-M4, 64 MHz normal / 192 MHz max"
  Memory:
    RAM: "512 KiB SRAM"
    Code storage: "2 MiB SPI NOR"
    Execute in place (XIP): "Yes, as the YP3"
    Music storage: "microSD (slot on the right edge)"
  Display & input:
    Display: "128x160, ST7735S"
    Touch: "No"
    Buttons: "D-pad + center (marked M, VOL, ⏮, ⏭, ⏯), power slide switch"
  Wireless & audio:
    Bluetooth: "Yes (no factory address)"
    Stock Bluetooth name: "spark_…"
    FM radio: "? (the box says FM)"
    Microphone: "?"
    Speaker: "? (grill on the back)"
  Physical:
    USB: "USB-C"
    Battery: "150 mAh LiPo (from another owner's unit)"
    Case: "Plastic: pink, red, blue, green, black or white (mine is pink)"

# --- Getting to download mode ---
download:
  short: "Switch off, hold Left + plug in USB"     # one line for the comparison table
  how: |-
    1. Unplug USB and slide the power switch off.

    2. Hold Left on the d-pad.

    3. Plug in USB, then let go of Left.

    4. The screen stays off. If it lights up, the player started normally: unplug and try again.

    ### Exiting download mode

    1. Unplug device
    2. Switch off

    (you can also unplug & press and hold center key for 10s+)
   
    > *NOTE:* Don't leave the player in download mode: the screen stays dark and it doesn't switch itself off and will drain the battery

    Download mode is built into the chip, like the YP3's, so it's always there to recover with.

  usb:
    download: { id: "301a:2800", name: "SMTLINK DEVICE 2.00" }
    rockbox: { id: "1209:0001", name: "Rockbox media player" }

# --- Battery: hours played from full to empty, same files, level-matched ---
battery:   # omit a value if not measured yet
  []

# --- Features (states for the comparison table; the released build's) ---
features:
  Audio formats: { state: partial, note: "As the YP3: plays MP3, AAC, WMA, FLAC, ALAC, Vorbis, Opus and WAV; no Musepack, WMA Pro, RealAudio or chiptunes." }
  DSP and effects: { state: partial, note: "As the YP3: no crossfade, pitch and speed control or surround." }
  Cuesheets: { state: missing, note: "Left out to save RAM, as on the YP3." }
  Skins and themes: working
  Theme backdrop pictures: { state: missing, note: "As the YP3: no RAM for them." }
  Album art: { state: missing, note: "As the YP3: no RAM for cover bitmaps." }
  Other UI languages: { state: missing, note: "English only, as the YP3." }
  Voice and spoken menus: { state: missing, note: "As the YP3." }
  Key lock: { state: missing, note: "As the YP3." }
  Browse and play from folders: working
  Large folders: { state: partial, note: "As the YP3: up to 512 files per folder." }
  Long playlists: { state: partial, note: "As the YP3: up to 400 tracks." }
  Database (tag browser): { state: partial, note: "As the YP3." }
  Directory cache: { state: missing, note: "As the YP3." }
  Bookmarks: working
  Plugins and games: { state: working, note: "As the YP3." }
  Plugins run while music plays: { state: missing, note: "As the YP3: music stops while a plugin runs." }
  Wired audio playback: { state: working, note: "Distortion as low as the YP3's." }
  Bluetooth audio (A2DP): { state: working, note: "No factory address: Rockbox makes one from the SD card, so a new card means pairing again." }
  Bluetooth gamepads and keyboards: working
  Video playback: working
  Built-in speaker: unknown
  FM radio: unknown
  FM recording: unknown
  Microphone recording: unknown
  Real power-off and wake: { state: working, note: "Hold the center key to switch off; that keeps the clock. The slide switch cuts the power at once." }
  Touchscreen: na
  Real-time clock and alarm: { state: partial, note: "Keeps time while on. Sliding the switch off resets it, as on stock; holding the center key to switch off keeps it. The alarm isn't tested." }
  Charge limit: working
  Flash with rockslop: { state: working, note: "Pick YP3-S under WHICH ONE? on the connect screen." }
  Return to stock with rockslop: { state: working, note: "Writes back the backup rockslop made before the first install." }

# --- Status table (state: a key of _data/states.yml; the released build's) ---
status:
  Core:
    - { name: Boot and power-on, state: working, note: "Boots from the SPI NOR like the YP3." }
    - { name: Real power-off and wake, state: working, note: "Hold the center key to switch off; that keeps the clock. The slide switch cuts the power at once." }
    - { name: Recovery to download mode, state: working, note: "Switch off, Left + USB. Rockbox can also send it there over USB." }
  Display & input:
    - { name: LCD 128x160, state: working, note: "ST7735S, right way up, right colors." }
    - { name: Buttons, state: partial, note: "Home is Up + Right (or Down + Right): Up + Left reads as just Left." }
  Audio:
    - { name: MP3 / FLAC / Vorbis / Opus / AAC / WMA, state: working, note: "Codecs load from the SD card, as on the YP3." }
    - { name: Headphone output, state: working, note: "Distortion as low as the YP3's." }
    - { name: Speaker, state: unknown, note: "" }
    - { name: Recording from the mic, state: unknown, note: "" }
  Radio & wireless:
    - { name: FM radio, state: unknown, note: "" }
    - { name: Bluetooth audio (A2DP + AVRCP), state: working, note: "Address made from the SD card." }
    - { name: Bluetooth gamepads and keyboards, state: working, note: "" }
  Storage & USB:
    - { name: microSD, state: working, note: "" }
    - { name: USB, state: working, note: "" }
  Power:
    - { name: Battery monitoring, state: working, note: "" }
    - { name: Charging control, state: working, note: "Charge Limit stops at the set level." }
  Software:
    - { name: Real-time clock and alarm, state: partial, note: "Sliding the switch off resets the time, as on stock; a center-key switch-off keeps it. Alarm untested." }
    - { name: Plugins and games, state: working, note: "As the YP3." }
    - { name: Video playback, state: working, note: "" }
---
