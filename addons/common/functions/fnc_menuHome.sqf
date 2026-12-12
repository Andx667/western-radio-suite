#include "..\script_component.hpp"
/*
 * Author: Andx
 * Home page of the radio menu. Menu pages (GVAR(menuPages), page name -> function, in the order
 * of GVAR(menuOrder)) take an event: "render" returns the LCD fields (field name -> value, see
 * RscRadioDialog.hpp), "key" gets a key's action and digit (see menuKey) and returns whether the
 * page used it; menuKey handles the rest. The home page uses the home layout of the LCD, the other
 * pages the menu layout (title, number, line1, line2, hint).
 *
 * Arguments:
 * 0: Event, "render" or "key" <STRING>
 * 1: Action, for "key" <STRING>
 * 2: Digit, for "key" <STRING>
 *
 * Return Value:
 * LCD fields for "render" <HASHMAP>, whether the key was used for "key" <BOOL>
 *
 * Example:
 * ["render"] call wrs_common_fnc_menuHome
 *
 * Public: No
 */

params ["_event", ["_action", ""], ["_digit", ""]];

private _radioId = GVAR(currentRadioId);

// Up and down (arrow keys, on radios that have them) step through the channels like the channel knob
if (_event == "key") exitWith {
    if !(_action in ["up", "down"]) exitWith {false};
    ["channel", parseNumber (_action == "down")] call FUNC(onKnob);
    true
};

private _channel = [_radioId, "getCurrentChannel"] call acre_sys_data_fnc_dataEvent;
private _channelData = [_radioId, "getCurrentChannelData"] call acre_sys_data_fnc_dataEvent;
private _power = _channelData getVariable ["power", 0];
private _receiving = [_radioId, "receiving", false] call acre_sys_data_fnc_getScratchData;
private _transmitting = [_radioId, "PTTDown", false] call acre_sys_data_fnc_getScratchData;
// For a moment after a volume change, the frequency field shows the level instead (onKnob)
private _frequency = if (diag_tickTime < GVAR(volumeShownUntil)) then {
    format ["VOL %1", round (([_radioId, "getState", "volume"] call acre_sys_data_fnc_dataEvent) / VOLUME_STEP)]
} else {
    (_channelData getVariable ["frequencyRX", 0]) toFixed 3
};

createHashMapFromArray [
    ["channel", str (_channel + 1)],
    ["channel2", (["", "0"] select (_channel < 9)) + str (_channel + 1)],
    ["frequency", _frequency],
    // A mechanical readout (SEM 35): MHz, comma and two figures, and no volume level
    ["readout", ((_channelData getVariable ["frequencyRX", 0]) toFixed 2) splitString "." joinString ","],
    ["modulation", _channelData getVariable ["modulation", "FM"]],
    ["rxtx", ["RX", "TX"] select _transmitting],
    // The radio's number from its ACRE2 ID ("acre_wrs_prc119f_id_3" -> "03")
    ["own", (["", "0"] select (count ((_radioId splitString "_") select -1) < 2)) + ((_radioId splitString "_") select -1)],
    ["signal", ["NO", "RX"] select _receiving],
    ["signalLevel", parseNumber _receiving],
    ["secure", "NO"],
    // Tone squelch: the CTCSS tone in whole Hz (the field is narrow), or OFF
    ["squelch", [(_channelData getVariable ["CTCSSRx", 0]) toFixed 0, "OFF"] select ((_channelData getVariable ["CTCSSRx", 0]) == 0)],
    // Power in watts; LO below 1 W
    ["power", ["LO", format ["%1W", round (_power / 1000)]] select (_power >= 1000)]
]
