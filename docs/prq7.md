# AN/PRQ-7 (CSEL)

The AN/PRQ-7, the handheld of Boeing's Combat Survivor Evader Locator (CSEL): the survival radio of US aircrews, working as an ACRE2 radio with its voice channels (AM, 121.5-300 MHz). ACRE2's own radios don't include it.

## Using the radio

The AN/PRQ-7 works like the ACRE2 handhelds: carry it in your uniform, vest or backpack, select it with the ACRE2 radio keys and talk with your PTT key. Open it with ACRE2's *Open radio* key.

In the radio window:

![The AN/PRQ-7 radio window with its controls](images/prq7_controls.png#only-light)
![The AN/PRQ-7 radio window with its controls](images/prq7_controls_dark.png#only-dark)

| Key | What it does |
| --- | --- |
| PWR | Switch the radio on or off |
| Up / down arrow | On the home screen: next / previous channel. In the menu: previous / next page |
| MAIN | Open the menu, then step to the next menu page and back to the home screen |
| BACK | Back to the home screen |
| ENTER | On the AUDIO page: switch headset and loudspeaker |
| VOL + / VOL - (right side) | Volume up / down, not below the lowest step: switch off with PWR |
| Battery (under the radio) | With [batteries](index.md#batteries) on: take it out, or click the empty slot to put in your fullest spare |

The home screen shows the channel, the transmit power, RX or TX, the frequency and the modulation (always AM). After the volume is changed, it shows the level (VOL 1 to VOL 5) instead of the frequency for two seconds. The menu pages are AUDIO (headset or loudspeaker), BATTERY (charge and time left, with batteries on) and LINK (transmit power and signal strength).

The radio has no number keys, so frequencies can't be typed on it. HELP, the left and right arrows, IMM and ZEROIZE do nothing: the satellite messages, GPS and encryption keys they are for don't exist in ACRE2.

The radio has only its own antenna. It doesn't connect to ACRE2's ground spike antenna (VHF30108), which is made for 30-108 MHz, or to the SATCOM antennas of other mods, because the real radio uses satellites only for data.

## Channels and sides

| Channel | Frequency (AM) | Use |
| --- | --- | --- |
| 1-6 | `default` 250.000-251.250 MHz, `default2` 252.500-253.750, `default3` 255.000-256.250, `default4` 257.500-258.750 | The side's own channels, 0.25 MHz apart |
| 7 | 243.000 MHz | UHF guard (military distress) |
| 8 | 282.800 MHz | Rescue scene |
| 9 | 121.500 MHz | VHF guard (civil distress) |
| 10 | 123.100 MHz | VHF rescue scene |

Channels 7 to 10 are the same in every preset: whoever is on them hears every side. The radio starts on channel 1.

**Talking to other radios:** the AN/PRQ-7 is AM and above 100 MHz, so it can't talk to the suite's other radios, which are VHF FM. It can talk to ACRE2's AN/PRC-148, AN/PRC-152 and AN/PRC-117F, in the hands of a rescue team or in an aircraft's rack: set a channel on them to the same frequency, e.g. 243.000 MHz, and the modulation to AM. AM has no tone squelch, so no tone needs to be set.

To give each side its own preset, call this on every client before the radios are handed out, for example in `initPlayerLocal.sqf`:

```sqf
private _preset = switch (side group player) do {
    case east: {"default2"};
    case west: {"default3"};
    case independent: {"default4"};
    default {"default"};
};
["ACRE_WRS_PRQ7", _preset] call acre_api_fnc_setPreset;
```

Missions can set other frequencies per channel with ACRE2's preset functions (`acre_api_fnc_copyPreset`, `acre_api_fnc_setPresetChannelField`), as for ACRE2's own radios.

## The real radio and the game

| Real radio | In the game |
| --- | --- |
| VHF and UHF line-of-sight voice: six programmable channels and four fixed frequencies | Six channels from the preset and 243.0, 282.8, 121.5 and 123.1 MHz |
| Transmit power not published | 1 W (assumed) |
| Messages and position by UHF satellite (data) | Left out: ACRE2 has no data or satellite network |
| Distress beacons (line of sight and SARSAT, 406 MHz) | Left out |
| GPS receiver | Left out |
| Encryption keys, erased with ZEROIZE | No encryption; the flap does nothing |
| Channels loaded before the mission | From the preset |
| Battery (over 450 hours, mostly idle) | With [batteries](index.md#batteries) on: a battery lasting 48 hours (setting, its maximum), shown under the radio in the window and swapped there or with ACE3; without, it never runs empty |

The receiver's sensitivity isn't published; it uses the values of ACRE2's AN/PRC-152. Specs and sources: [Research](research.md).

## Classnames

| Item | Classname | Use |
| --- | --- | --- |
| AN/PRQ-7 | `ACRE_WRS_PRQ7` | Inventory item, e.g. `player addItem "ACRE_WRS_PRQ7"` |
| AN/PRQ-7 Battery | `wrs_prq7_battery` | Battery item (magazine, round count = charge in percent), e.g. `player addMagazine "wrs_prq7_battery"` |
| AN/PRQ-7 (on the ground) | `wrs_prq7_item` | Eden and Zeus: *Equipment > Inventory Items*. The radio lying on the ground, to be picked up. |

## Model

Based on [Aviation CSEL Radio](https://sketchfab.com/3d-models/aviation-csel-radio-ce9896fd926a447c849f3a2d21398ee4) by Joseph Montalvo, licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
