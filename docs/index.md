# Western Radio Suite

**Western Radio Suite** (WRS) adds western military radios to ACRE2 that ACRE2 doesn't have: the AN/PRC-119F SINCGARS, AN/PRC-150(C) Falcon II and Bundeswehr SEM 35 manpacks, the Barrett PRC-2080+ handheld and the AN/PRQ-7 CSEL survival radio. It works with ACRE2's own features and doesn't add new ones.

Get it on the [Steam Workshop](https://steamcommunity.com/sharedfiles/filedetails/?id=3852012677). The project is entirely open-source and any contributions are welcome.

!!! info "Requirements"
    Western Radio Suite requires [CBA_A3](https://github.com/CBATeam/CBA_A3/releases/latest) and [ACRE2](https://github.com/IDI-Systems/acre2/releases/latest). [ACE3](https://github.com/acemod/ACE3) is optional: ACRE2 uses it for the ground spike antenna's interaction and the radio stations' racks.

## Features

- [AN/PRC-119F](prc119f.md) (SINCGARS, RT-1523E) manpack, 30-87.975 MHz, 5 W, with its keypad and function switch in the radio window
- [AN/PRC-150(C)](prc150.md) (Harris Falcon II, RF-5800H-MP) manpack, VHF part only (30-60 MHz, 10 W), with its keypad, rockers and function switch in the radio window
- [Barrett PRC-2080+](prc2080.md) handheld, 30.2-87.775 MHz, 5 W, with its channel keys, volume knob and display in the radio window
- [SEM 35](sem35.md) Bundeswehr manpack, 30-69.95 MHz, 1 W, tuned with its two frequency knobs, with its power switch and volume knob in the radio window, and the backpack it is carried in
- [AN/PRQ-7](prq7.md) (CSEL) survival radio of US aircrews, 250-258.75 MHz and the guard and rescue frequencies (121.5, 123.1, 243 and 282.8 MHz), AM, 1 W, with its keys and display in the radio window: talks to ACRE2's AN/PRC-148, AN/PRC-152 and AN/PRC-117F set to AM
- Radio menu: channel select, frequency and CTCSS tone per channel (to talk to ACRE2's own radios; not on the AN/PRQ-7, which has no number keys), antenna (not on the AN/PRQ-7) and link status
- Four presets on separate frequencies, so missions can give each side its own, as ACRE2 does for its radios
- All radios except the AN/PRQ-7 connect to ACRE2's ground spike antenna and the [SATCOM antennas of other mods](#satcom-antennas-from-other-mods)
- AN/PRC-119F, AN/PRC-150(C) and SEM 35 radio stations to place in Eden or Zeus: the radio standing on the ground, used from outside through ACE3's interaction menu like ACRE2's vehicle racks
- PRC-2080+ twin vehicle dock to place in Eden or Zeus: players mount their own radios in its two docks, and the model shows which docks hold one

## SATCOM antennas from other mods

The radios, except the AN/PRQ-7, also connect to these mods' antennas, which work like ACRE2's ground spike antenna: place the antenna, then ACE3 interaction on it > connect your radio. Nothing to set up: the compatibility is loaded only when the mod is.

| Mod | Antenna |
|---|---|
| [[AZM-9GU] Satcom for ACRE2](https://steamcommunity.com/sharedfiles/filedetails/?id=3670774478) | [AZM-9GU] SatCom ACRE |
| [CTB ACRE UHF SATCOM Antenna](https://steamcommunity.com/sharedfiles/filedetails/?id=3733192126) | CTB Portable UHF SATCOM Antenna |

How far a radio reaches on them is set by those mods.

## Why the AN/PRC-150(C) has no HF

The real AN/PRC-150(C) is an HF radio (1.6-30 MHz) with a VHF FM part (20-60 MHz). HF reaches far because its signal bounces off the ionosphere (skywave). ACRE2 doesn't simulate that: an HF frequency would only reach as far as its ground signal over the terrain, and ACRE2's antennas are made for VHF. So the radio covers only its VHF part, where ACRE2 works as it does for its own radios, and it can share nets with the other radios here and ACRE2's. Its VHF part starts at 20 MHz on the real radio and at 30 MHz here: ACRE2's antennas have no gain data below 30 MHz, so a signal there reaches nobody.
