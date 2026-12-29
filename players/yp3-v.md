---
layout: player
title: YP3-V
parent: YP3
grand_parent: Players
nav_order: 2.3
permalink: /players/yp3-v/

# --- Identity ---
player: yp3-v
state: released          # a key of _data/states.yml
name_from: ours
name_note: "V for its volume keys."
blurb: "A YP3 look-alike with power and volume keys on the side"
stock_firmware: "MP3-01F (no version number)"
photo_credit: "Photos: squidink7"

intro: |-
  A look-alike of the [YP3](/players/yp3/), sold as the MP3-01F, with power and volume keys on the side,
  available in white or black.

hardware_notes: |-
  How to tell it from the YP3 and the [other look-alikes](/players/yp3/#yp3-family):

  - Keys: Unlike the rest of the YP3s, volume + power on the side
  - Stock firmware calls itself MP3-01F

install: |-
  Install it with rockslop, following the [install guide](/install/).

  - Press power button once to go home. Up + Left works too.
  - **In Now Playing:** Press Power + up to go back to files, power + down to stop playback
  - **In games:** Vol+ is the YP3's Select + Up (menus).

problems: |-
  - **As on the YP3:** some Opus files say "Not enough memory to play", and skipping into very large
    folders can take several seconds. After the FM radio, some themes leave too little memory for AAC,
    Opus, Vorbis or WMA files: see the [YP3's known problems](/players/yp3/#known-problems).
  - **Some games say Select + Up:** Blackjack, Pegbox and Solitaire's help screens and Apple Grabber's
    game-over text still name the YP3's keys (Select + Up). Press Vol+ instead.
# battery_note: ""

# --- Also known as ---
sold_as:
  names:
    - { name: MP3-01F, note: "the name it gives itself" }
  ids: ["219-259625, printed on the back"]
  note: "Sold in white and black."

buy:
  - { store: AliExpress, url: "https://www.aliexpress.com/item/1005010478808910.html", note: "Out of stock (December 26, 2026), may come back at a new link" }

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
    Display: "1.8\", 128x160"
    Touch: "No"
    Buttons: "D-pad ring + play/pause center key; Power and a volume rocker on the right edge"
  Wireless & audio:
    Bluetooth: "Yes"
    Stock Bluetooth name: "?"
    FM radio: "Yes"
    Microphone: "Yes"
    Speaker: "Yes, on the back"
  Physical:
    USB: "USB-C (bottom)"
    Battery: "?"
    Case: "Plastic, white or black"

# --- Getting to download mode ---
download:
  short: "Switch off, hold Vol+, plug in USB"     # one line for the comparison table
  how: |-
    1. Unplug USB and turn the player off

    2. Hold Vol+.

    3. Plug in USB

    ### Exiting download mode

    Unplug USB, then hold Power for 10 seconds or more.

    > *NOTE:* Don't leave the player in download mode. The screen stays off but the player stays on, so it drains the battery.

  usb:
    download: { id: "301a:2800", name: "SMTLINK DEVICE 2.00" }
    rockbox: { id: "1209:0001", name: "Rockbox media player" }

# --- Battery: hours played from full to empty, same files, level-matched ---
battery:   # omit a value if not measured yet
  []

# --- Features (states for the comparison table; the test build's, from its first owner's report) ---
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
  Plugins and games: { state: partial, note: "In games, Vol+ is the YP3's Select + Up (menus). Four games still say Select + Up; press Vol+." }
  Plugins run while music plays: { state: missing, note: "As the YP3: music stops while a plugin runs." }
  Wired audio playback: { state: unknown, note: "Not tried on a YP3-V yet." }
  Bluetooth audio (A2DP): { state: unknown, note: "Not tried on a YP3-V yet." }
  Bluetooth gamepads and keyboards: unknown
  Video playback: { state: unknown, note: "Not tried on a YP3-V yet." }
  Built-in speaker: working
  FM radio: working
  FM recording: unknown
  Microphone recording: unknown
  Real power-off and wake: { state: unknown, note: "Hold Power for 3 seconds to switch off. Not confirmed on a YP3-V yet." }
  Touchscreen: na
  Real-time clock and alarm: unknown
  Charge limit: unknown
  Flash with rockslop: { state: working, note: "rockslop 20261218_043635-f3ecad7 or newer." }
  Return to stock with rockslop: { state: unknown, note: "Not tried on a YP3-V yet. It writes back the backup rockslop made before the first install." }

# --- Status table (state: a key of _data/states.yml; the test build's, from its first owner's report) ---
status:
  Core:
    - { name: Boot and power-on, state: working, note: "Boots from the SPI NOR like the YP3." }
    - { name: Real power-off and wake, state: unknown, note: "Hold Power for 3 seconds to switch off. Not confirmed yet." }
    - { name: Recovery to download mode, state: working, note: "Switch off, Vol+ + USB: tried from Rockbox." }
  Display & input:
    - { name: LCD 128x160, state: working, note: "" }
    - { name: Buttons, state: working, note: "Every key works. A tap of Power is Home; the rocker sets the volume." }
  Audio:
    - { name: MP3 / FLAC / Vorbis / Opus / AAC / WMA, state: working, note: "Codecs load from the SD card, as on the YP3." }
    - { name: Headphone output, state: unknown, note: "Not tried yet." }
    - { name: Speaker, state: working, note: "" }
    - { name: Recording from the mic, state: unknown, note: "" }
  Radio & wireless:
    - { name: FM radio, state: working, note: "" }
    - { name: Bluetooth audio (A2DP + AVRCP), state: unknown, note: "Not tried yet." }
    - { name: Bluetooth gamepads and keyboards, state: unknown, note: "" }
  Storage & USB:
    - { name: microSD, state: working, note: "" }
    - { name: USB, state: working, note: "rockslop copies the Rockbox files over Rockbox's own USB disk." }
  Power:
    - { name: Battery monitoring, state: unknown, note: "" }
    - { name: Charging control, state: unknown, note: "Not tried yet." }
  Software:
    - { name: Real-time clock and alarm, state: unknown, note: "" }
    - { name: Plugins and games, state: partial, note: "In games, Vol+ is the YP3's Select + Up (menus)." }
    - { name: Video playback, state: unknown, note: "" }
---
