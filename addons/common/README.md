# wrs_common

The ACRE2 radio implementation shared by all WRS radios. A radio addon only adds its config, model and radio window picture.

This addon is a copy of Russian Radio Suite's `rusr_common` (version 1.0.1), renamed to `wrs`, which started as a copy of M3TR Radio Suite's `m3trs_common` (version 1.0.0); the mods don't depend on each other. It has been cut down to what ACRE2's own radios do: the mod adds radio models, not new radio features. Batteries, swappable antennas, GPS, the M3TR's receive-only mode and the M3TR's rack power and rack windows were removed for that reason. Racks themselves stay, cut down to what ACRE2's VRC-64 does for its PRC-77: they hold the manpacks in their radio stations. Where this README names the MR3000P or the M3TR manpacks, it describes how M3TR Radio Suite uses a feature, as an example.

## How it works

### Adding a radio

1. Item (`CfgWeapons`): a class inheriting `ACRE_BaseRadio`, plus `WRS_RADIO_IDS(<class>)` from `main/script_radio_ids.hpp` for the 512 unique ID classes ACRE2 swaps in when a radio is handed out. ACRE2 builds the ID names with `format ["%1_id_%2", ...]`, so that naming is fixed.
2. The classname has to start with `ACRE` (we use `ACRE_WRS_<RADIO>`): ACRE2 ignores every other inventory item when looking for radios (`acre_sys_core_fnc_getGear`, `acre_sys_server_fnc_masterIdTracker`). A radio without the prefix never gets an ID, and nothing errors.
3. ACRE2 component (`CfgAcreComponents`): a class of the same name inheriting `wrs_common_radioBase`, which wires every interface to the functions here. The radio sets `name`, `isPackRadio`, receiver (`sinadRating`, `sensitivityMin/Max`), `connectors[]`, `defaultComponents[]` (its antenna on connector 0, an ACRE2 antenna component) and:
   - `wrs_dialog`: its dialog class
   - `wrs_transmitPower`: transmit power in mW for its presets
   - `wrs_squelch`: squelch of its presets in dB above `sensitivityMin` (default 0); `fnc_handleMultipleTransmissions` drops signals below `sensitivityMin` plus the channel's `squelch`
   - `wrs_frequencyMin` / `wrs_frequencyMax`: its band in MHz, for the FREQ menu page
   - `wrs_volumeIsPower`: 1 if volume all the way down switches the radio off (radios without a power switch)
   - `wrs_powerSwitch`: 1 if the volume knob is a two-position power switch (the manpacks): any click switches the radio on or off and the volume keeps its value, so the radio comes back at the volume it had. The switch shows knob picture 0 when off and 1 when on.
   - `wrs_frequencyStep`: for radios tuned by knobs (the SEM 35), the step in MHz of the knob for the digits after the comma; see *Frequency knobs*
   - `wrs_knobImages`: format string for its knob pictures (`%1` knob, `%2` position), usually `QPATHTOF(data\ui\knobs\%1_%2_ca.paa)`
4. Dialog: inherits `wrs_common_RadioDialog`, with a picture, LCD controls (`wrs_common_LcdText`, `LcdSegment`, `LcdBar`, placed with `LCD_POS`), `wrs_common_Knob` controls and the key area (`wrs_common_KeyArea`, `KeyPressed`, `wrs_keys[] = GUI_KEYS`), all placed from the radio's generated `gui_layout.hpp`. All radio dialogs share the IDD and IDCs in `script_radio.hpp` (`IDC_CHANNEL`, `IDC_VOLUME`, ...); a radio only adds the controls it has.

`XEH_preInit` registers the presets of every `CfgAcreComponents` class with `wrs_isRadio = 1`, so radio addons need no scripts.

### Radio data and presets

- ACRE2 calls the interface functions with `[radioId, event, eventData, radioData]` and syncs `radioData` between machines itself; the functions only read and write that hash.
- Radio data: `channels` (array of channel hashes copied from the preset), `currentChannel` (from 0), `volume` (knob position 0-1; `getVolume` returns its cube as the gain), `radioOn` (0/1) and ACRE2's own `ACRE_INTERNAL_RADIOSPATIALIZATION`, which ACRE2 reads by name.
- Presets (`fnc_registerPresets`): all radios share one channel plan (`script_component.hpp`), so a handheld and a manpack are in the same net by default. The four presets `default` to `default4` are on separate frequencies, so missions can give each side its own preset with `acre_api_fnc_setPreset`, as ACRE2's `setupMission` does for its own radios. Each channel hash holds every key ACRE2's signal code reads (`mode`, `frequencyTX/RX`, `power`, `modulation`, `encryption`, `TEK`, `trafficRate`, `syncLength`, `CTCSSTx/Rx`, `squelch`), so `getChannelData` returns the stored hash unless the FREQ or TONE page changed the channel.
- `setChannelData` is a no-op. Presets can be changed with ACRE2's `acre_api_fnc_setPresetChannelField` before radios are created, because `initializeRadio` copies the channels from the preset and the channel keys are ACRE2's standard field names.
- `fnc_getRadioConfig` maps a radio or rack ID (CfgWeapons, or CfgVehicles for a rack) to its `CfgAcreComponents` class and caches it, because reception reads the receiver sensitivity many times a second.

### Reception

`fnc_handleMultipleTransmissions`: the strongest compatible transmission wins (same modulation, same encryption and key, matching CTCSS tone if set). With ACRE2's interference setting on, it keeps `best / (best + others)` of its strength. Anything below the radio's `sensitivityMin` (plus the channel squelch) is dropped. `fnc_setReceiving` plays the squelch clicks when reception starts or stops.

### Radio window

`fnc_openGui` opens the radio's `wrs_dialog`; `fnc_renderGui` fills the LCD, turns the knobs and sets the tooltips; `fnc_onKnob` handles `channel` and `volume` clicks (left click up, right click down; on a rocker, `fnc_onRocker` turns a click on its top half into up, on its bottom half into down; after a volume change the home screen's frequency field shows the level, `VOL 1`-`VOL 5`, for `VOLUME_SHOWN_TIME` seconds, `GVAR(volumeShownUntil)`) and `power`, a power switch of its own for radios that also have a volume control (any click switches on or off; pictures 0 off, 1 on). While the window is open, a PFH runs `renderGui` every 0.25 s (`LCD_REFRESH_INTERVAL`), so reception and transmission show live; it removes itself when the window closes.

**LCD.** The build takes the fixed reading baked into the texture off the window picture, and the dialog draws its own, laid out like the original's home screen (common's controls use Arma's `LCD14` segment font; a radio with a colour screen overrides font and colours). Controls with `wrs_lcd = 1` are hidden while the radio is off and shown only on their layout (`wrs_page`, `home` or `menu`). A control with an `wrs_field` shows that field of the current menu page: text controls through `wrs_format`, bars (`LcdBar`) as 0-1, segments (`wrs_segment = n`) while the value is at least n, and with `wrs_char = n` only the field's nth character (a readout with a window per figure, the SEM 35). Controls without a field are the radio's fixed markings. `renderGui` collects the LCD controls once per window.

**Keys and menu.** The key area (`wrs_common_KeyArea`, `IDC_KEYS`) only marks the keypad region (`GUI_KEYPAD`); it is a text control, so it can't take focus. When the window opens, `fnc_createKeys` puts one invisible button (`wrs_common_Key`) over each key in the dialog's `wrs_keys[]` (`{name, x, y, w, h}`, fractions of the keypad region, generated by the build from the key objects). One button over the whole keypad would take the clicks and hide the tooltips of the knobs inside it (the AN/PRC-150(C)'s rockers) whenever it had focus, which it gets when the window opens and after every key press. `fnc_onKey` darkens the clicked key briefly (`IDC_KEY_PRESSED`) and clicks. While the radio is on, it looks the key up in the dialog's `wrs_keyActions[]` (`{key, action, digit}`) and passes action and digit to `fnc_menuKey`. So the radios differ only in config: keys can type digits, have an action (`menu`, `home`, `up`, `down`, `clear`, `enter`), or both; keys with both type only once something is typed, so they still turn pages. On the menu pages `up` / `down` turn pages; on the home page they change the channel.

`fnc_menuKey` gives the key to the current page first (`GVAR(menuPage)`, a function in `GVAR(menuPages)`); a page returns whether it used it. Otherwise `menu` enters the menu from the home page and steps to the next page inside it, from the last page back home; `up` / `down` turn the menu pages (`GVAR(menuOrder)` without the home page, wrapping round), `home` leaves the menu, and an action that is a page's name (e.g. `frequency`) opens that page; `clear` with nothing typed does nothing. `menuClear` is `menu`, or `clear` while something is typed, for a key that is both MENU and CLR (the AN/PRC-119F's). The pages and their order are the radio's `wrs_menuPages[]` (copied to `GVAR(menuOrder)` when the window opens), so a radio without number keys can leave out the pages that need them. `volume` (`fnc_menuVolume`, levels 1-5 in the volume knob's steps) isn't in the default list: it is for radios without a volume control (the AN/PRC-119F). Frequencies must be in 25 kHz steps. A page takes `["render"]` and returns the LCD fields as a hashmap, or `["key", action, digit]`. The home page uses the home layout; all other pages share the menu layout (`wrs_page = "menu"` controls: `title`, `number` (filled in by `renderGui`, the page's place among the menu pages, e.g. `1/6`), `line1`, `line2`, `hint`). `GVAR(menuInput)` holds typed digits (cleared on page change and when the window opens), `GVAR(menuMessage)` a one-off message shown as the hint until the next key. The LCD texts are the radio's own wording, not translated.

| Page | Function | Keys |
|---|---|---|
| HOME | `fnc_menuHome` | `up` / `down`: channel |
| CHAN | `fnc_menuChannel` | digits, `enter` switches channel, `clear` deletes a digit |
| FREQ | `fnc_menuFrequency` | five digits (`##.###` MHz: every radio of the mod is below 100 MHz), `enter` sets the current channel's frequency, `clear` deletes a digit |
| TONE | `fnc_menuTone` | four digits (`###.#` Hz) or `0` for off, `enter` sets the current channel's CTCSS tone (one of `CTCSS_TONES`), `clear` deletes a digit |
| AUDIO | `fnc_menuAudio` | `enter` switches between headset and loudspeaker: synced radio state `speaker`, read by `fnc_isExternalAudio` |
| ANT | `fnc_menuAntenna` | none: the radio's own antenna (its default component, by ACRE2's `shortName`: the full `name` is longer than the displays), or ACRE2's ground spike antenna while connected |
| LINK | `fnc_menuLink` | none: transmit power, received or last signal in dBm (`handleMultipleTransmissions` keeps it as scratch `signal`) |

**Frequencies and tones.** Like programming ACRE2's AN/PRC-152 or PRC-148 in play. FREQ only accepts frequencies in the radio's band (`wrs_frequencyMin` / `wrs_frequencyMax`, MHz), TONE only the standard CTCSS tones (`CTCSS_TONES`, stored as the list's own value so it compares equal with ACRE2's radios). Channel hashes can't be sent over the network, so the changes are the radio states `frequencies` (`[channel index, MHz]`) and `tones` (`[channel index, Hz]`, 0 = off), set with `setState`, so every machine and JIP get them. `fnc_applyChannelSettings` gives the channel a local copy with that frequency (TX and RX) and tone (`CTCSSTx` and `CTCSSRx`), cached per channel in scratch data. The cache must be an array (or ACRE2 hash): ACRE2's garbage collector deletes every ACRE2 hash it can't reach through `missionNamespace`, arrays and ACRE2 hashes, and it doesn't look inside a HashMap. Presets have no tone; ACRE2's own radios send and require 250.3 Hz by default, so talking to them needs that tone set on TONE. ACRE2's `setChannelData` stays unsupported.

**Frequency knobs.** A radio without keypad can be tuned by two knobs instead (the SEM 35): `frequencyMHz` (`IDC_FREQUENCY_MHZ`) moves the current channel's frequency by whole MHz, `frequencyStep` (`IDC_FREQUENCY_STEP`) turns the digits after the comma round in `wrs_frequencyStep` steps without carrying into the MHz, as the real switches do. Both stay in the band and set the frequency through `fnc_setFrequency`, the same radio state as the FREQ page. Their pictures (`IDC_FREQUENCY_MHZ_PICTURE`, `IDC_FREQUENCY_STEP_PICTURE`) are the MHz's last digit and the step's index. The home page's `readout` field shows the frequency as MHz, comma and two figures (`36,25`), without the volume level `frequency` shows after a volume change.

Knobs turn by swapping pictures: each knob has a picture control (`IDC_CHANNEL_PICTURE`, `IDC_VOLUME_PICTURE`) under its invisible button, and `renderGui` shows the frame for the current state: channel index or `round (volume / 0.2)`. The frames come from the `gui` step of `tools/build_models.py`, which also fixes the positions' angles. `renderGui` runs on every change from the window and on the LCD refresh, so changes made elsewhere (keybinds, API) show too.

### Antennas

Each radio has a fixed antenna, like ACRE2's handhelds: an ACRE2 antenna component (gain data is ACRE2's, referenced by path) as its default component on connector 0. ACRE2's ground spike antenna (VHF30108) works with a radio that is listed in its antenna classes' `compatibleRadios[]` (`ACRE_243CM_VHF_TNC`, `ACRE_643CM_VHF_TNC`); ACRE2 then attaches it to connector 0, sets the radio state `externalAntennaConnected` and puts the default antenna back when it is disconnected.

### Racks and stations

- A rack is a `CfgAcreComponents` class inheriting `wrs_common_rackBase` plus a `CfgVehicles` class of the same name (base `ACRE_BaseRack`) with `WRS_RADIO_IDS`, named `ACRE_WRS_<RADIO>_RACK`. It sets `connectors[]` (`{"Antenna", ...}`, `{"Radio", CONNECTOR_WRS_RACK}` at index 1) and `wrs_radios[]`, the radio classes it takes. Its `defaultComponents[]` holds its antenna, ACRE2's vehicle whip `ACRE_270CM_VEH_BNC` on a BNC `Antenna` connector. ACRE2 attaches a rack's antennas only from the vehicle's `AcreRacks` entry (`defaultComponents[]`) or `acre_api_fnc_addRackToVehicle`'s components, never from the rack's own config, so `fnc_rackInitialize` hands ACRE2's `initializeRack` the rack's own `defaultComponents[]` when the entry gives none. Its `CfgVehicles` `displayName` is the second half of ACRE2's Racks menu entry, "<rack name> (<displayName>)" (ACRE2's "Dash (AN/VRC-103)"), so it names the rack, not the station.
- A radio that fits a rack has a `{"Vehicle", CONNECTOR_WRS_RACK}` connector at index 2. `CONNECTOR_WRS_RACK` (103; M3TR Radio Suite 100, Russian Radio Suite 101, ER-315 Radio 102, Western Radio Suite 103: each mod has its own) is our own type: ACRE2 only connects equal types, so our radios and ACRE2's racks never mix.
- State and antenna handling are ACRE2's rack functions, wired in `wrs_common_rackBase` as ACRE2's VRC racks use them; initialisation is ACRE2's through `fnc_rackInitialize`. `fnc_rackMountableRadio` (rack empty, radio in `wrs_radios[]`) and `fnc_rackMountRadio` (connects the rack's radio connector to the radio; ACRE2 looks for a mounted radio's antennas through the rack (`acre_sys_components_fnc_findAntenna`), and takes the best signal of all of them, so the radio's own whip counts too) are ours; ACRE2 detaches the radio itself on unmounting. A mounted radio keeps its own transmit power and window.
- Showing the mounted radio on the model: a vehicle's `AcreRacks` entry can name a user animation source, `wrs_emptySource`, with phase 1 while the rack is empty (e.g. a `hide` animation on the radio's selection). `fnc_rackShowRadio` sets it on mounting (called by `fnc_rackMountRadio`) and unmounting (the rack's `unmountRadio`). ACRE2 runs both on the machine of the player who mounts or unmounts, and `animateSource` carries the phase to every machine, JIP included. ACRE2 keeps a rack's short name but not its config entry, so the entry is found by its `shortName`: a vehicle's racks need different short names for this. Entries without the property are left alone. Used by the PRC-2080+ twin dock.
- Stations (`wrs_common_stationBase`, a ThingX) are objects with an `AcreRacks` class: one rack, position `"external"` (usable from outside within ACRE2's 10 m), radio mounted and not removable. ACRE2 sets up a vehicle's racks only when a player gets in, so `XEH_postInit` sets up every station on the server with `acre_api_fnc_initVehicleRacks` (public), once a player is in the mission (it hands the setup to a player; a dedicated server starts without). ACRE2 adds its Racks menu to the class's ACE `ACE_MainActions` node, which `compat_ace` gives the stations.

### ACRE2 internals used

ACRE2 has no public API for implementing radios; its own guide ("Creating New Radio") builds radios on these functions, all marked `Public: No`. This is a deliberate exception to the "public functions only" rule. Check them when updating ACRE2:

- `acre_sys_data_fnc_dataEvent`, `guiDataEvent`, `guiInteractEvent`, `getPresetData`, `registerRadioPreset`, `getScratchData`, `setScratchData`
- `acre_sys_radio_fnc_canOpenRadio`, `setRadioOpenState`, `canUnitTransmit`, `canUnitReceive`, `playRadioSound`, `getRadioObject`
- `acre_sys_sounds_fnc_loadSound`, `playSound`; `acre_main_fnc_fastHashCreate`, `fastHashCopy`
- Antennas: gain files under `\idi\acre\addons\sys_antenna\binary\`; the radio state `externalAntennaConnected`
- Racks: `acre_sys_rack_fnc_getMountedRadio`, `getVehicleFromRack`, the rack state `shortName`, and in config `getState`, `setState`, `attachComponent`, and `initializeRack` (called by `fnc_rackInitialize`); `acre_sys_components_fnc_attachComplexComponent`
- Settings `acre_sys_core_defaultRadioVolume`, `fullDuplex`, `interference`

The code is our own implementation of that interface. ACRE2 and this mod are both GPL-3.0; code adapted from ACRE2 keeps its original author in the function header.

## Known limits

- Channels come from the preset; only frequency and tone can be changed in play (FREQ, TONE).
- No encryption.
