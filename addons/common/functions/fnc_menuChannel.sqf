#include "..\script_component.hpp"
/*
 * Author: Andx
 * CHAN page of the radio menu: type a channel number and confirm with ENT to change to it. Clear
 * deletes the last digit, and with nothing typed goes back home. See menuHome for the events.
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
 * ["render"] call wrs_common_fnc_menuChannel
 *
 * Public: No
 */

params ["_event", ["_action", ""], ["_digit", ""]];

private _radioId = GVAR(currentRadioId);
private _count = count ([_radioId, "getState", "channels"] call acre_sys_data_fnc_dataEvent);

if (_event == "key") exitWith {
    if (_digit != "") exitWith {
        if (count GVAR(menuInput) < 2) then {GVAR(menuInput) = GVAR(menuInput) + _digit};
        true
    };
    switch (_action) do {
        case "clear": {
            if (GVAR(menuInput) == "") exitWith {false};
            GVAR(menuInput) = GVAR(menuInput) select [0, count GVAR(menuInput) - 1];
            true
        };
        case "enter": {
            if (GVAR(menuInput) == "") exitWith {false};
            private _channel = parseNumber GVAR(menuInput) - 1;
            if (_channel < 0 || {_channel >= _count}) exitWith {
                GVAR(menuMessage) = format ["CHANNELS 1-%1", _count];
                GVAR(menuInput) = "";
                true
            };
            ["setCurrentChannel", _channel] call acre_sys_data_fnc_guiDataEvent;
            GVAR(menuInput) = "";
            GVAR(menuPage) = "home";
            true
        };
        default {false};
    };
};

private _current = [_radioId, "getCurrentChannel"] call acre_sys_data_fnc_dataEvent;
private _frequency = ([_radioId, "getCurrentChannelData"] call acre_sys_data_fnc_dataEvent) getVariable ["frequencyRX", 0];
createHashMapFromArray [
    ["title", "CHANNEL"],
    ["line1", [
        format ["CH %1%2", ["", "0"] select (_current < 9), _current + 1],
        format ["CH %1_", GVAR(menuInput)]
    ] select (GVAR(menuInput) != "")],
    ["line2", [format ["%1 MHz", _frequency toFixed 3], format ["1-%1", _count]] select (GVAR(menuInput) != "")],
    ["hint", format ["%1 = SET", getText (([_radioId] call FUNC(getRadioConfig)) >> "wrs_enterKey")]]
]
