#include "..\script_component.hpp"
/*
 * Author: Andx
 * AUDIO page of the radio menu: the enter key switches between headset and loudspeaker. The choice is synced
 * radio state ("speaker", read by isExternalAudio), so every machine and JIP play the radio the
 * same way. See menuHome for the events.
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
 * ["render"] call wrs_common_fnc_menuAudio
 *
 * Public: No
 */

params ["_event", ["_action", ""]];

private _radioId = GVAR(currentRadioId);
private _speaker = [_radioId, "getState", "speaker"] call acre_sys_data_fnc_dataEvent;
if (isNil "_speaker") then {_speaker = false};

if (_event == "key") exitWith {
    if (_action != "enter") exitWith {false};
    [_radioId, "setState", ["speaker", !_speaker]] call acre_sys_data_fnc_dataEvent;
    true
};

createHashMapFromArray [
    ["title", "AUDIO"],
    ["line1", ["HEADSET", "SPEAKER"] select _speaker],
    ["line2", ""],
    ["hint", format [["%1 = SPEAKER", "%1 = HEADSET"] select _speaker, getText (([_radioId] call FUNC(getRadioConfig)) >> "wrs_enterKey")]]
]
