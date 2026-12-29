---
layout: player
title: YP3
parent: Players
has_children: true
has_toc: false
nav_order: 1.2
permalink: /players/yp3/

# --- Identity ---
recommended: "Best Value"   # on the Players page's recommendations: listed first, with a star
player: yp3
state: released          # a key of _data/states.yml
# Where the name comes from: ours (made up: marked * in lists), firmware (stock's own name) or maker.
name_from: firmware
name_note: "Its stock firmware is yp3_2.0.43, and its Bluetooth name starts YP3_."
# no_flasher: true        # rockslop can't install it yet: hides the Download button
blurb: "$9 mp3 player with bluetooth, running rockbox! Best budget option"
stock_firmware: "yp3_2.0.43"
# Our own, subjective grade for how the player feels in the hand (shown in "At a glance" and the hardware table).
build_quality: { grade: "B", note: "Cheap and functional. Grippy coating; the buttons feel nice and have their symbols molded in." }

intro: |-
  Rockbox on a $9 MP3 player! Cheap, but usable, and working bluetooth. 512 KiB SRAM means some features had to be cut.

  **Important:** Up and Left on D-Pad are the home guesture!

  **Four look-alikes share its chip.** One build runs on the YP3, YP3-S, YP3-A and YP3-V, but each gets into
  download mode with a different key: [which one is yours?](#yp3-family)
  
hardware_notes: |-
  ### Pros
  * Excellent battery life - around 20 hours screen off. You'll want a screen protector.
  * Swanky 2 core 192mhz processor
  * Build quality feels better than TS17 somehow

  ### Cons
  * Only 5 buttons: makes some games hard to use.
  * Only English (for now)
  * No speech
  * **DSP:** No pitch/speed control, surround, crossfade
  * Cuesheets, key lock, 
  * album art
  * Theme backdrop pictures
  * No dircache, so folders are read straight from SD card
    * Large folders are truncated by default at 256 (configurable from 32 to 512)
  * Playlists are capped at 400
  * Missing Codecs: WMA Pro, Musepack (MPC), RealAudio (Cook), and the chiptune formats 
    SID, NSF, VGM, KSS, HES, SGC, ASAP. WavPack (16-bit), (24-bit/96 kHz)

  ## Telling the YP3 family apart
  {: #yp3-family }

  Five players use the same chip: the YP3 and four look-alikes. Over USB they look identical: the same IDs, names and serial number.
  One Rockbox build runs on the YP3, YP3-S, YP3-A and YP3-V: it works out which board it's on when it starts.

  You still need to know which you have, because each gets into download mode with a different key.

  | | YP3 | [YP3-S](/players/yp3-s/) | [YP3-A](/players/yp3-a/) | [YP3-T28M](/players/yp3-t28m/) | [YP3-V](/players/yp3-v/) |
  | --- | --- | --- | --- | --- | --- |
  | Keys | D-pad + center only | D-pad + center | D-pad + center | Power, Vol+, Vol- | D-pad + center, power and volume on the side |
  | Key markings | Symbols molded into the keys | M, VOL and arrows printed on a round pad | MENU, VOL and arrows on a white ring | None | Arrows on a round pad |
  | Turned on and off by | Holding center | Slide switch on the bottom | Slide switch on top | Power key | Power key on the side |
  | Reset pinhole | On the right | None | None | Yes | On the left |
  | Screen | 128x160 | 128x160 | 128x160 | 2.8" touchscreen | 1.8" |
  | Look | Black, as far as we know | Plastic, in six colors, black included | Aluminum | Metal frame, black | White or black |
  | SD card slot | Left | Right edge | Top | Left | Left |
  | USB | USB-C | USB-C | Micro-USB | USB-C | USB-C |
  | Stock Bluetooth name | YP3_… | spark_… | spark_… | YP3_… | ? |
  | **Download mode key** | **Down** | **Left** | **Right** | **Vol Up** | **Vol Up** |
  | Rockbox | Released | Released | Released | Not yet | Released |

  A black YP3-S looks a lot like a YP3, so go by the keys, not the color: printed labels and a slide
  switch on the bottom make a YP3-S; symbols molded into the keys and no switch make a YP3.

  YP3-S, YP3-A, YP3-T28M and YP3-V are names we made up: nothing on those players or their boxes says them.

  Beware the [YP3-A look-alike](/players/failed/yp3-a-lookalike/), a different model that looks almost
  exactly like the YP3-A but has a mini-USB port and a speaker grill on the back. We never found out
  what's inside it.

  ### Identifying a YP3

  There are lots of clones that look like each other. The YP3 specifically:

  - Only has 5 buttons - dpad and center
    * no power, volume
    * symbols molded into buttons, not printed on them in white
  - Has a reset pinhole on the _right_
  - Speaker on *top* rear
  - USB on bottom right, headphone jack on left
  - SD card on the left
  - I think they're all black
# install: ""
problems: |-
  - **After the FM radio:** some themes don't leave enough memory for AAC, Opus, Vorbis or WMA files,
    which then say "Not enough memory to play. Try a lighter theme.". Restarting the player clears it.
  - **Skipping:** now and then there's a short dropout in the first seconds after skipping to an AAC or
    Opus song.
  - **Opus:** some Opus files say "Not enough memory to play"\
  - skipping into very large folders can take several seconds.
# battery_note: ""

# --- Also known as ---
sold_as:
  note: "Wholesalers sell these cheap on Aliexpress and Alibaba, no consistent brand."

buy:
  - { store: AliExpress, url: "https://www.aliexpress.us/item/3256807764385286.html", price: "paid $9.79" }

# --- Hardware (one value per row of _data/hardware.yml; "?" = unknown) ---
hardware:
  Processor:
    SoC: "SmartLink SL6801"
    CPU: "2x Cortex-M4, 64 MHz normal / 192 MHz max"
  Memory:
    RAM: "512 KiB SRAM"
    Code storage: "2 MiB SPI NOR"
    Execute in place (XIP): "Yes, uncached: hot code is copied to SRAM; codecs and plugins load from SD"
    Music storage: "microSD"
  Display & input:
    Display: "128x160, GC9106"
    Touch: "No"
    Buttons: "D-pad + center, reset pinhole"
  Wireless & audio:
    Bluetooth: "Yes"
    Stock Bluetooth name: "YP3_…"
    FM radio: "RDA5807"
    Microphone: "On the board, no port in the case"
    Speaker: "Yes (mono)"
  Physical:
    USB: "USB-C"
    Battery: "?"
    Case: "Plastic with a grippy coating"

# --- Getting to download mode ---
download:
  short: "Hold Down + plug in USB (or Down + RESET)"     # one line for the comparison table
  how: |-
    1. Turn player off, remove USB

    2. Hold "Down" on the dpad

    3. Plug in USB

    4. Screen will not turn on, if it turns on the player booted

    ### Exiting download mode

    1. Unplug USB
    2. Hold the center key for 10 seconds

    OR 

    1. Unplug USB
    2. Press reset pinhole


    > *NOTE:* Don't leave the player in download mode: the screen stays dark and it doesn't switch itself
    > off

    The YP3 is almost unbrickable, you can always enter download mode (baked into bootloader).

    ### Alternative (USB In)

    1. Hold down on the dpad
    
    2. Press the "Reset" button on the right

  usb:
    stock: { id: "301a:2801", name: "SMTLINK CARDREADER 1.00" }
    download: { id: "301a:2800", name: "SMTLINK DEVICE 2.00" }
    rockbox: { id: "1209:0001", name: "Rockbox media player" }

# --- Battery: hours played from full to empty, same files, level-matched ---
battery:   # omit a value if not measured yet
  - { mode: wired, title: "Headphone jack", stock: 21.29, rockbox: 20.07 }
  - { mode: bt, title: "Bluetooth (A2DP to a PC, 1 m)", stock: 20.82, rockbox: 19.55 }

# --- Features (states for the comparison table) ---
features:
  Audio formats: { state: partial, note: "Plays MP3, AAC (incl. HE-AAC), WMA, FLAC, ALAC, Vorbis, Opus and WAV. Limited: WavPack (24/96 is too slow), Vorbis and Opus (small Ogg pages only). Missing: Musepack, WMA Pro, RealAudio and the chiptune formats (too big for the RAM)." }
  DSP and effects: { state: partial, note: "Missing: crossfade, pitch and speed control, surround (left out to save RAM). EQ, compressor, tone and ReplayGain work." }
  Cuesheets: { state: missing, note: "Left out to save RAM." }
  Skins and themes: working
  Theme backdrop pictures: { state: missing, note: "Each is a 40 KiB frame; skins keep their colors and icons." }
  Album art: { state: missing, note: "No RAM for cover bitmaps." }
  Other UI languages: { state: missing, note: "English only. Translations are planned." }
  Voice and spoken menus: { state: missing, note: "No voice files or talk support." }
  Key lock: { state: missing, note: "No key-lock action on this keypad." }
  Browse and play from folders: working
  Large folders: { state: partial, note: "Up to 512 files per folder (default 256); more are cut off." }
  Long playlists: { state: partial, note: "Up to 400 tracks (upstream: 32000)." }
  Database (tag browser): { state: partial, note: "Read from the card: no first-letter menus or play statistics." }
  Directory cache: { state: missing, note: "Folders are read from the card each time." }
  Bookmarks: working
  Plugins and games: { state: working, note: "Over 350 extra plugins, but several big ones don't fit." }
  Plugins run while music plays: { state: missing, note: "One module at a time: music stops while a plugin runs." }
  Wired audio playback: working
  Bluetooth audio (A2DP): working
  Bluetooth gamepads and keyboards: working
  Video playback: working
  Built-in speaker: working
  FM radio: working
  FM recording: working
  Microphone recording: working
  Real power-off and wake: working
  Touchscreen: na
  Real-time clock and alarm: working
  Charge limit: working
  Flash with rockslop: working
  Return to stock with rockslop: working

# --- Status table (state: a key of _data/states.yml) ---
status:
  Core:
    - { name: Boot and power-on, state: working, note: "Runs in place from SPI NOR; the stock bootloader hands over." }
    - { name: Real power-off and wake, state: working, note: "Center key, about 3 s to power on. On USB the chip restarts instead of powering off, as stock." }
    - { name: Recovery to download mode, state: working, note: "A watchdog returns a hung player to the ROM's USB mode." }
    - { name: Second CPU core, state: planned, note: "Both cores are Cortex-M4. Rockbox runs on one." }
  Display & input:
    - { name: LCD 128x160, state: working, note: "GC9106, RGB565, DMA frame push." }
    - { name: Backlight, state: working, note: "PWM, 10 brightness levels, timeout and wake." }
    - { name: Buttons, state: working, note: "Five keys and a reset pinhole; Rockbox's usual keymap with a few extras." }
  Audio:
    - { name: MP3 / FLAC / Vorbis / Opus / AAC / WMA, state: working, note: "Codecs load from the SD card on demand." }
    - { name: Headphone output, state: working, note: "44.1 kHz and others, correct pitch and channels." }
    - { name: Speaker, state: working, note: "The jack cuts it in hardware; there is no detect line." }
    - { name: Recording from the mic, state: working, note: "WAV, AIFF, WavPack and MP3 encoders." }
  Radio & wireless:
    - { name: FM radio, state: working, note: "RDA5807; autoscan, presets, RDS and FM recording." }
    - { name: Bluetooth audio (A2DP + AVRCP), state: working, note: "Source role; reconnects when the same headset returns." }
    - { name: Bluetooth gamepads and keyboards, state: working, note: "DualShock 4 and keyboards act as the player's buttons." }
  Storage & USB:
    - { name: microSD (FAT, state: working, note: "4-bit bus, DMA." }
    - { name: USB mass storage, state: working, note: "About 1 MB/s read and write." }
  Power:
    - { name: Battery monitoring, state: working, note: "Voltage only; the reading is not calibrated." }
    - { name: Charging control, state: working, note: "Charge Limit setting, 50 to 100 %." }
    - { name: CPU voltage scaling, state: planned, note: "CPU switches 64 / 192 MHz; core voltage is not scaled." }
  Software:
    - { name: Real-time clock and alarm, state: working, note: "" }
    - { name: Plugins and games, state: working, note: "Over 350 extra plugins, loaded from the SD card." }
    - { name: Video playback, state: working, note: "AVI, MKV and MP4." }
---
