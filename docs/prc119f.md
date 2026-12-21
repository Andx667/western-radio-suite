# AN/PRC-119F

The US Army's SINCGARS VHF manpack (30-87.975 MHz, 5 W), here its ASIP receiver-transmitter RT-1523E, working as an ACRE2 radio. ACRE2's own radios don't include it.

## Using the radio

The AN/PRC-119F works like the ACRE2 manpacks: carry it in your backpack, select it with the ACRE2 radio keys and talk with your PTT key. Open it with ACRE2's *Open radio* key.

In the radio window:

![The AN/PRC-119F radio window with its controls](images/prc119f_controls.png#only-light)
![The AN/PRC-119F radio window with its controls](images/prc119f_controls_dark.png#only-dark)

| Control | Click |
| --- | --- |
| Function switch (FCTN) | Switch the radio on (SQ ON) or off (OFF) |
| MENU CLR | Open the menu, then step to the next menu page and back to the home screen; while digits are typed, delete the last one |
| FREQ | Open the frequency page |
| STO | Store: confirm a typed channel, frequency or tone, or switch headset and loudspeaker |
| Number keys (1-9, LOAD 0) | Type digits on the menu pages |
| BATT CALL | Open the BATTERY page |
| ERF OFST, TIME | Nothing (their functions aren't in ACRE2) |

Like on the real ASIP, the volume is set in the menu: on the VOLUME page, type a level from 1 to 5 and press STO.

The home screen shows, under the labels printed above the display, the transmit power (PWR), the mode (always SC, single channel), the channel (CHAN) and COMSEC (always PT, plain text), and below them the frequency and RX or TX. MENU opens the menu and steps through its pages: CHANNEL (type a channel, STO), FREQUENCY (type a frequency as five digits in 25 kHz steps, e.g. 45500 for 45.500 MHz, STO), TONE (CTCSS tone), VOLUME (type a level 1-5, STO), AUDIO (headset or loudspeaker), ANTENNA, BATTERY (charge and time left, with [batteries](index.md#batteries) on) and LINK (transmit power and signal strength).

Like ACRE2's AN/PRC-117F, the radio connects to ACRE2's [ground spike antenna](https://acre2.idi-systems.com/wiki/user/ground-spike-antenna) (VHF30108, with or without its mast): place the antenna, then ACE3 interaction on it > connect your radio. It then transmits and receives from the antenna, higher up and with its gain; the ANTENNA page shows it. It also connects to the [SATCOM antennas of other mods](index.md#satcom-antennas-from-other-mods).

## Radio station

*AN/PRC-119F Radio Station* (Eden: *Things > Electronics*, also in Zeus) is the radio standing upright on the ground, panel up. Players use it from outside with ACE3's interaction menu, standing next to it (within 2 m): *Interactions > Racks > AN/PRC-119F (AN/PRC-119F Rack)* > *Use radio*, then it works like a carried radio (open it, PTT) as long as they stay within 10 m. The radio stays in the station; it can't be taken out. The radio transmits with the SINCGARS vehicle amplifier's 50 W through ACRE2's vehicle antenna (2.7 m vehicle whip), like a base station.

The station needs ACE3: ACRE2's racks are used only through ACE3's interaction menu. The station's radio takes the preset of the first player in the mission, as ACRE2's vehicle racks do (`acre_api_fnc_setVehicleRacksPreset` sets one for a station, as for a vehicle).

## Rack in a vehicle

The station's rack, `ACRE_WRS_PRC119F_RACK` ("AN/PRC-119F Rack"), also works in vehicles, like ACRE2's own racks. ACRE2's racks (VRC-103 and the others) don't take the AN/PRC-119F: each accepts only its own ACRE2 radio. This mod adds the rack to no vehicle; missions and vehicle mods do. Using a rack needs ACE3's interaction menu.

Add it with ACRE2's `acre_api_fnc_addRackToVehicle`, on the server, for example in `initServer.sqf`. Without a mounted radio and with the radio removable, players mount their own AN/PRC-119F from their inventory through ACE3's interaction menu (*Racks*) and take it back out:

```sqf
[_vehicle, [
    "ACRE_WRS_PRC119F_RACK",    // rack
    "Dash",                     // name in the Racks menu: "Dash (AN/PRC-119F Rack)"
    "119F",                     // short name, at most 5 characters
    true,                       // radio removable
    ["inside"],                 // who can use it
    [],                         // positions that can't
    "",                         // mounted radio: none, players bring their own ("ACRE_WRS_PRC119F" to mount one)
    [],                         // components
    []                          // intercoms
], true, {true}] call acre_api_fnc_addRackToVehicle;
```

The third argument sets the vehicle's racks up now: ACRE2 otherwise does that only when someone gets in, and refuses racks before. The fourth picks the player who sets the rack up (`{true}`: any); without it ACRE2 logs a warning in the RPT for vehicles without a rack preset. The setup takes a moment: to add a second rack to the same vehicle, wait for `acre_api_fnc_areVehicleRacksInitialized` instead of forcing it again.

In a vehicle's config, the same goes in its `AcreRacks` class (`componentName = "ACRE_WRS_PRC119F_RACK"`, `mountedRadio = ""`, `isRadioRemovable = 1`; see [ACRE2's vehicle rack documentation](https://acre2.idi-systems.com/wiki/frameworks/vehicle-racks)), with `"wrs_prc119f"` in your `requiredAddons[]`.

A mounted radio transmits with the SINCGARS vehicle amplifier's 50 W, and its display shows *50W*, through ACRE2's vehicle antenna (2.7 m vehicle whip), unless the vehicle's rack entry gives other antennas (`defaultComponents[]` in `AcreRacks`, or the components argument of `acre_api_fnc_addRackToVehicle`). Taken out, it uses its own power and whip again.

## Channels and sides

The radio has 8 FM channels per preset, 0.25 MHz apart, shared by all Western Radio Suite radios except the [AN/PRQ-7](prq7.md#channels-and-sides): `default` 36.000-37.750 MHz, `default2` 38.500-40.250, `default3` 41.000-42.750, `default4` 43.500-45.250. All of them lie in the band of each of these radios.

ACRE2 itself has no radios for a particular side: all sides use the same radios and are kept apart by giving them different presets. Its `acre_api_fnc_setupMission` does that for ACRE2's own radios only (east `default2`, west `default3`, independent `default4`). To do the same for the AN/PRC-119F, call this on every client before the radios are handed out, for example in `initPlayerLocal.sqf`:

```sqf
private _preset = switch (side group player) do {
    case east: {"default2"};
    case west: {"default3"};
    case independent: {"default4"};
    default {"default"};
};
["ACRE_WRS_PRC119F", _preset] call acre_api_fnc_setPreset;
```

The presets have no CTCSS tone. ACRE2's own radios send and require 250.3 Hz by default, so to talk to them, set that tone on the TONE page and the same frequency on both radios.

## The real radio and the game

| Real radio | In the game |
| --- | --- |
| 30-87.975 MHz in 25 kHz steps | Frequencies 30-87.975 MHz in 25 kHz steps on the FREQUENCY page |
| 1 mW, 100 mW or 5 W; 50 W with the vehicle amplifier | Always 5 W when carried; 50 W in the station or a vehicle rack |
| Single channel or frequency hopping (SC, FH, FH-M) | Single channel only |
| COMSEC (embedded encryption) | No encryption |
| Battery (BA-5590/U, about 10-30 hours) | With [batteries](index.md#batteries) on: a battery lasting 24 hours (setting), swapped with the strip below the function switch or with ACE3; without, it never runs empty |
| Function switch: Z/OFF, STBY, TST, LD, SQ ON, SQ OFF, RXMT, REM | OFF and SQ ON |
| Volume, power, mode and channel in the menu | Channel, frequency and volume in the menu, power fixed |

The receiver's sensitivity isn't published; it uses the values of ACRE2's AN/PRC-117F. Specs and sources: [Research](research.md).

## Classnames

| Item | Classname | Use |
| --- | --- | --- |
| AN/PRC-119F | `ACRE_WRS_PRC119F` | Inventory item (backpack), e.g. `player addItemToBackpack "ACRE_WRS_PRC119F"` |
| AN/PRC-119F Battery | `wrs_prc119f_battery` | Battery item (magazine, round count = charge in percent), e.g. `player addMagazine "wrs_prc119f_battery"` |
| AN/PRC-119F (on the ground) | `wrs_prc119f_item` | Eden and Zeus: *Equipment > Inventory Items*. The radio lying on the ground, to be picked up. |
| AN/PRC-119F Radio Station | `wrs_prc119f_station` | Eden and Zeus: *Things > Electronics*. The station with its radio mounted. |
| AN/PRC-119F rack | `ACRE_WRS_PRC119F_RACK` | ACRE2 rack component holding an AN/PRC-119F, for vehicle configs (`AcreRacks`) and `acre_api_fnc_addRackToVehicle` |

## Model

Based on [RT-1523 Military Radio](https://sketchfab.com/3d-models/rt-1523-military-radio-1e54994c204445448bf5c51d17bab285) by skyline5gtr, licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
