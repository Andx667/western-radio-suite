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

## Radio station

*SEM 35 Radio Station* (Eden: *Things > Electronics*, also in Zeus) is the radio standing on the ground, panel up. Players use it from outside with ACE3's interaction menu, standing next to it (within 2 m): *Interactions > Racks > SEM 35 (SEM 35 Rack)* > *Use radio*, then it works like a carried radio (open it, PTT) as long as they stay within 10 m. The radio stays in the station; it can't be taken out. The radio transmits through ACRE2's vehicle antenna (2.7 m vehicle whip).

The station needs ACE3: ACRE2's racks are used only through ACE3's interaction menu. The station's radio takes the preset of the first player in the mission, as ACRE2's vehicle racks do (`acre_api_fnc_setVehicleRacksPreset` sets one for a station, as for a vehicle).

## Rack in a vehicle

The station's rack, `ACRE_WRS_SEM35_RACK` ("SEM 35 Rack"), also works in vehicles, like ACRE2's own racks. ACRE2's racks (VRC-64 and the others) don't take the SEM 35: each accepts only its own ACRE2 radio. This mod adds the rack to no vehicle; missions and vehicle mods do. Using a rack needs ACE3's interaction menu.

Add it with ACRE2's `acre_api_fnc_addRackToVehicle`, on the server, for example in `initServer.sqf`. Without a mounted radio and with the radio removable, players mount their own SEM 35 from their inventory through ACE3's interaction menu (*Racks*) and take it back out:

```sqf
[_vehicle, [
    "ACRE_WRS_SEM35_RACK",      // rack
    "Dash",                     // name in the Racks menu: "Dash (SEM 35 Rack)"
    "SEM35",                    // short name, at most 5 characters
    true,                       // radio removable
    ["inside"],                 // who can use it
    [],                         // positions that can't
    "",                         // mounted radio: none, players bring their own ("ACRE_WRS_SEM35" to mount one)
    [],                         // components
    []                          // intercoms
], true, {true}] call acre_api_fnc_addRackToVehicle;
```

The third argument sets the vehicle's racks up now: ACRE2 otherwise does that only when someone gets in, and refuses racks before. The fourth picks the player who sets the rack up (`{true}`: any); without it ACRE2 logs a warning in the RPT for vehicles without a rack preset. The setup takes a moment: to add a second rack to the same vehicle, wait for `acre_api_fnc_areVehicleRacksInitialized` instead of forcing it again.

In a vehicle's config, the same goes in its `AcreRacks` class (`componentName = "ACRE_WRS_SEM35_RACK"`, `mountedRadio = ""`, `isRadioRemovable = 1`; see [ACRE2's vehicle rack documentation](https://acre2.idi-systems.com/wiki/frameworks/vehicle-racks)), with `"wrs_sem35"` in your `requiredAddons[]`.

A mounted radio keeps its own power and transmits through ACRE2's vehicle antenna (2.7 m vehicle whip), unless the vehicle's rack entry gives other antennas (`defaultComponents[]` in `AcreRacks`, or the components argument of `acre_api_fnc_addRackToVehicle`). Taken out, it uses its own whip again.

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
| Battery box with twelve D cells, or vehicle supply | With [batteries](index.md#batteries) on: a battery box lasting 24 hours (setting, an estimate), swapped with the battery box under the panel or with ACE3; in the station or a rack it runs on vehicle power. Without, it never runs empty |
| Vehicle installation kit with its own vehicle antenna, on vehicle power, without an amplifier | The radio station and the rack, used through ACE3's interaction menu, with ACRE2's 2.7 m vehicle whip, at 1 W |
| Rebroadcast kit | Not included |

The receiver's sensitivity and squelch aren't published; it uses the values of ACRE2's AN/PRC-77. Specs and sources: [Research](research.md).

## Classnames

| Item | Classname | Use |
| --- | --- | --- |
| SEM 35 | `ACRE_WRS_SEM35` | Inventory item (backpack), e.g. `player addItemToBackpack "ACRE_WRS_SEM35"` |
| SEM 35 Battery Box | `wrs_sem35_battery` | Battery item (magazine, round count = charge in percent), e.g. `player addMagazine "wrs_sem35_battery"` |
| SEM 35 (on the ground) | `wrs_sem35_item` | Eden and Zeus: *Equipment > Inventory Items*. The radio lying on the ground, to be picked up. |
| SEM 35 Backpack | `wrs_sem35_backpack` | Backpack, e.g. `player addBackpack "wrs_sem35_backpack"` |
| SEM 35 Radio Station | `wrs_sem35_station` | Eden and Zeus: *Things > Electronics*. The station with its radio mounted. |
| SEM 35 rack | `ACRE_WRS_SEM35_RACK` | ACRE2 rack component holding a SEM 35, for vehicle configs (`AcreRacks`) and `acre_api_fnc_addRackToVehicle` |

## Model

Based on [Military/Tactical Radio & Backpack](https://sketchfab.com/3d-models/militarytactical-radio-backpack-8209d4ac220e4ae09cadd9be49a5119f) by Neslihan Çakmak, licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
