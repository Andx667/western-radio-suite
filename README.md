# Western Radio Suite

<p align="center">
    <img src="./img/banner.jpg" alt="Western Radio Suite">
</p>

<p align="center">
    <a href="https://github.com/Andx667/western-radio-suite/issues">
        <img src="https://img.shields.io/github/issues-raw/Andx667/western-radio-suite.svg?style=flat-square&label=Issues" alt="Western Radio Suite Issues">
    </a>
    <a href="https://steamcommunity.com/sharedfiles/filedetails/?id=3852012677">
        <img src="https://img.shields.io/steam/downloads/3852012677.svg?style=flat-square&label=Downloads" alt="Western Radio Suite Downloads">
    </a>
    <a href="https://github.com/Andx667/western-radio-suite/blob/main/LICENSE">
        <img src="https://img.shields.io/badge/License-GPL--3.0-blue?style=flat-square" alt="Western Radio Suite License">
    </a>
    <br>
    <img src="https://img.shields.io/github/actions/workflow/status/Andx667/western-radio-suite/check.yml?style=flat-square&label=Check" alt="Check">
    <img src="https://img.shields.io/github/actions/workflow/status/Andx667/western-radio-suite/validate.yml?style=flat-square&label=Validate" alt="Validate">
</p>

__Requires__ [CBA_A3](https://github.com/CBATeam/CBA_A3) and [ACRE2](https://github.com/IDI-Systems/acre2). [ACE3](https://github.com/acemod/ACE3) is optional: ACRE2 uses it for the ground spike antenna's interaction and the radio stations' racks.

__Western Radio Suite__ (WRS) adds western military radios to ACRE2 that ACRE2 doesn't have: the AN/PRC-119F SINCGARS, AN/PRC-150(C) Falcon II and Bundeswehr SEM 35 manpacks, the Barrett PRC-2080+ handheld and the AN/PRQ-7 CSEL survival radio. It works with ACRE2's own features, plus optional batteries (off by default).

The project is entirely __open-source__ and any contributions are welcome.

Radio Matrix: <https://radio.andx.eu>  
Documentation: <https://andx667.github.io/western-radio-suite/>  
Steam Workshop: <https://steamcommunity.com/sharedfiles/filedetails/?id=3852012677>  
Discord: <https://discord.gg/ag4v6kxYAa>  

## Features

- AN/PRC-119F (SINCGARS, RT-1523E) manpack, 30-87.975 MHz, 5 W, with its keypad and function switch in the radio window
- AN/PRC-150(C) (Harris Falcon II, RF-5800H-MP) manpack, VHF part only (30-60 MHz, 10 W): ACRE2 has no HF skywave, so the HF band is left out
- Barrett PRC-2080+ handheld, 30.2-87.775 MHz, 5 W, with its channel keys, volume knob and display in the radio window
- SEM 35 Bundeswehr manpack, 30-69.95 MHz, 1 W, tuned with its two frequency knobs, with its power switch and volume knob in the radio window, and the backpack it is carried in
- AN/PRQ-7 (CSEL) survival radio of US aircrews, 250-258.75 MHz and the guard and rescue frequencies (121.5, 123.1, 243 and 282.8 MHz), AM, 1 W, with its keys and display in the radio window: talks to ACRE2's AN/PRC-148, AN/PRC-152 and AN/PRC-117F set to AM
- Radio menu: channel select, frequency and CTCSS tone per channel (to talk to ACRE2's own radios; not on the AN/PRQ-7, which has no number keys), antenna (not on the AN/PRQ-7) and link status
- Four presets on separate frequencies, so missions can give each side its own, as ACRE2 does for its radios
- All radios except the AN/PRQ-7 connect to ACRE2's ground spike antenna and the SATCOM antennas of [AZM-9GU] Satcom for ACRE2 and CTB ACRE UHF SATCOM Antenna
- AN/PRC-119F, AN/PRC-150(C) and SEM 35 radio stations to place in Eden or Zeus: the radio standing on the ground, used from outside through ACE3's interaction menu like ACRE2's vehicle racks
- PRC-2080+ twin vehicle dock to place in Eden or Zeus: players mount their own radios in its two docks, and the model shows which docks hold one

## Contributing

For new contributors, see the [Contributing Setup & Guidelines](./.github/CONTRIBUTING.md). The models are built from the Blender sources in `assets/` with `tools/build_models.py`, the promo images with `tools/promo/build_promo.py`, the docs' labelled radio pictures with `tools/build_docs_pictures.py` (see [assets/README.md](./assets/README.md)).

## Credits

- AN/PRC-119F: [RT-1523 Military Radio](https://sketchfab.com/3d-models/rt-1523-military-radio-1e54994c204445448bf5c51d17bab285) by skyline5gtr, licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- AN/PRC-150(C): [Harris Falcon 2 Military Radio](https://sketchfab.com/3d-models/harris-falcon-2-military-radio-b460053272df4bd7803174069680fc24) by Arbuzz747, licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- PRC-2080+: [radio pcr-2080](https://sketchfab.com/3d-models/radio-pcr-2080-2db2e5a513f74ce2b0f15b278b7543b5) by VFX Stevenz, licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- SEM 35 and its backpack: [Military/Tactical Radio & Backpack](https://sketchfab.com/3d-models/militarytactical-radio-backpack-8209d4ac220e4ae09cadd9be49a5119f) by Neslihan Çakmak, licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- PRC-2080+ twin vehicle dock: [Military Radio](https://sketchfab.com/3d-models/military-radio-61c360bf5747423299849928c5d35dcb) by StudioUp, licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- AN/PRQ-7: [Aviation CSEL Radio](https://sketchfab.com/3d-models/aviation-csel-radio-ce9896fd926a447c849f3a2d21398ee4) by Joseph Montalvo, licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- The shared radio code and model pipeline come from [Russian Radio Suite](https://github.com/Andx667/russian-radio-suite), itself based on [M3TR Radio Suite](https://github.com/Andx667/m3tr-radio-suite)

## License

Western Radio Suite is licensed under the [GNU General Public License v3.0](./LICENSE), like ACRE2. The models and textures are based on assets licensed CC BY 4.0, see [Credits](#credits).
