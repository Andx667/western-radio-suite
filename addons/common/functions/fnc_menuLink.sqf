#include "..\script_component.hpp"
/*
 * Author: Andx
 * LINK status page of the radio menu: the power the radio transmits with and the strength of the
 * signal it receives, or of the last one it heard (handleMultipleTransmissions keeps it). See
 * menuHome for the events.
 *
 * Arguments:
 * 0: Event, "render" or "key" <STRING>
 *
 * Return Value:
 * LCD fields for "render" <HASHMAP>, false for "key" (uses no keys) <BOOL>
 *
 * Example:
 * ["render"] call wrs_common_fnc_menuLink
 *
 * Public: No
 */

params ["_event"];

if (_event == "key") exitWith {false};

private _radioId = GVAR(currentRadioId);
private _power = ([_radioId, "getCurrentChannelData"] call acre_sys_data_fnc_dataEvent) getVariable ["power", 0];
private _signal = [_radioId, "signal"] call acre_sys_data_fnc_getScratchData;
private _receiving = [_radioId, "receiving", false] call acre_sys_data_fnc_getScratchData;

createHashMapFromArray [
    ["title", "LINK"],
    // Watts, or mW below 1 W
    ["line1", ["PWR " + format ["%1mW", round _power], format ["PWR %1W", round (_power / 1000)]] select (_power >= 1000)],
    ["line2", if (isNil "_signal") then {"NO SIGNAL YET"} else {format ["%1 %2 dBm", ["LAST", "RX"] select _receiving, round _signal]}],
    ["hint", ""]
]
