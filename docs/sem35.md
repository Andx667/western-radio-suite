# SEM 35

The Bundeswehr's VHF FM manpack radio (Standard Elektrik Lorenz, 1960s-70s), working as an ACRE2 radio at 30-69.95 MHz and 1 W, with the backpack it is carried in. ACRE2's own radios don't include it; its US counterpart in ACRE2 is the AN/PRC-77.

## Using the radio

The SEM 35 works like the ACRE2 manpacks: carry it in your backpack, select it with the ACRE2 radio keys and talk with your PTT key. Open it with ACRE2's *Open radio* key.

In the radio window:

![The SEM 35 radio window with its controls](images/sem35_controls.png#only-light)
![The SEM 35 radio window with its controls](images/sem35_controls_dark.png#only-dark)

| Control | Left click | Right click |
| --- | --- | --- |
| Power switch (AUS / 24V) | Switch the radio on (24V) or off (AUS) | The same |
| Left frequency knob (left of "MHz") | Frequency up 1 MHz | Frequency down 1 MHz |
| Right frequency knob (right of "MHz") | The digits after the comma up 250 kHz (,00 ,25 ,50 ,75, then round to ,00) | The same, down |
| Volume knob (the bar knob, far left) | Volume up | Volume down |

While the radio is on, the readout shows the frequency like the real radio's counter, one figure per window, e.g. 36,25 for 36.250 MHz. The other controls (LEISTUNG GROSS/KLEIN, EB on the power switch) are only part of the picture.

The radio starts on the first channel of its preset (36.000 MHz by default) and is tuned with the two knobs from 30,00 to 69,75 MHz. The right knob doesn't carry into the MHz: from ,75 it goes back to ,00 of the same MHz, as on the real radio.

## Backpack

*SEM 35 Backpack* (`wrs_sem35_backpack`) is the backpack the radio was carried in. Its model shows the radio, but it starts empty: put a SEM 35 in it. It holds the radio and a little more. Any other backpack takes the radio too.

## Ground spike antenna

Like ACRE2's SEM 70 and AN/PRC-77, the radio connects to ACRE2's [ground spike antenna](https://acre2.idi-systems.com/wiki/user/ground-spike-antenna) (VHF30108, with or without its mast): place the antenna, then ACE3 interaction on it > connect your radio. It then transmits and receives from the antenna, higher up and with its gain. It also connects to the [SATCOM antennas of other mods](index.md#satcom-antennas-from-other-mods).

## Channels and sides

The radio starts on the first channel of its preset, like the other Western Radio Suite radios ([AN/PRC-119F](prc119f.md#channels-and-sides)): 36.000 MHz in `default`, 38.500 in `default2`, 41.000 in `default3`, 43.500 in `default4`. Players then tune it with the knobs. Like the real radio it has no tone squelch and sends no CTCSS tone: a radio that requires a tone doesn't hear it. The other Western Radio Suite radios have no tone by default; leave their TONE page OFF on the channel you share with a SEM 35. ACRE2's AN/PRC-117F, AN/PRC-148 and AN/PRC-152 require 250.3 Hz by default, so they only hear the SEM 35 with their tone squelch switched off. To give each side its own starting frequency, call this on every client before the radios are handed out, for example in `initPlayerLocal.sqf`:

```sqf
private _preset = switch (side group player) do {
    case east: {"default2"};
    case west: {"default3"};
    case independent: {"default4"};
    default {"default"};
};
["ACRE_WRS_SEM35", _preset] call acre_api_fnc_setPreset;
```

## The real radio and the game

| Real radio | In the game |
| --- | --- |
| 26.00-69.95 MHz in 50 kHz steps (880 channels), set with the MHz and kHz switches | 30,00-69,75 MHz in 250 kHz steps, set with the same two knobs; frequencies below 30 MHz are left out: ACRE2's antennas have no gain data there, so a signal reaches nobody |
| 1 W (LEISTUNG GROSS) or 150 mW (KLEIN) | Always 1 W |
| Range not published; about 6-7 km estimated | ACRE2 works out the range from power, antenna and terrain: less than ACRE2's AN/PRC-77, which it gives 3.5 W |
| Battery box with twelve D cells, or vehicle supply | No battery: it never runs empty |
| Vehicle installation kit, rebroadcast kit | Not included |

The receiver's sensitivity and squelch aren't published; it uses the values of ACRE2's AN/PRC-77. Specs and sources: [Research](research.md).

## Classnames

| Item | Classname | Use |
| --- | --- | --- |
| SEM 35 | `ACRE_WRS_SEM35` | Inventory item (backpack), e.g. `player addItemToBackpack "ACRE_WRS_SEM35"` |
| SEM 35 (on the ground) | `wrs_sem35_item` | Eden and Zeus: *Equipment > Inventory Items*. The radio lying on the ground, to be picked up. |
| SEM 35 Backpack | `wrs_sem35_backpack` | Backpack, e.g. `player addBackpack "wrs_sem35_backpack"` |

## Model

Based on [Military/Tactical Radio & Backpack](https://sketchfab.com/3d-models/militarytactical-radio-backpack-8209d4ac220e4ae09cadd9be49a5119f) by Neslihan Çakmak, licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
