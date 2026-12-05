#include "..\script_component.hpp"
/*
 * Author: Andx
 * VOLUME page of the radio menu, for radios without a volume control of their own (the
 * AN/PRC-119F, whose function switch only switches it on and off): type a level 1-5 and confirm
 * with the enter key. The levels are the volume knob's steps (VOLUME_STEP); there is no 0, so the
 * menu can't silence a radio that is still on. Clear deletes the typed digit. See menuHome for the
 * events.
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
 * ["render"] call wrs_common_fnc_menuVolume
 *
 * Public: No
 */

params ["_event", ["_action", ""], ["_digit", ""]];

private _radioId = GVAR(currentRadioId);
private _levels = round (1 / VOLUME_STEP);

if (_event == "key") exitWith {
    if (_digit != "") exitWith {
        GVAR(menuInput) = _digit;
        true
    };
    switch (_action) do {
        case "clear": {
            if (GVAR(menuInput) == "") exitWith {false};
            GVAR(menuInput) = "";
            true
        };
        case "enter": {
            if (GVAR(menuInput) == "") exitWith {false};
            private _level = parseNumber GVAR(menuInput);
            GVAR(menuInput) = "";
            if (_level < 1 || {_level > _levels}) exitWith {
                GVAR(menuMessage) = format ["LEVELS 1-%1", _levels];
                true
            };
            ["setVolume", _level * VOLUME_STEP] call acre_sys_data_fnc_guiDataEvent;
            ["Acre_GenericClick", [0, 0, 0], [0, 0, 0], (_level * VOLUME_STEP) ^ 3, false] call acre_sys_sounds_fnc_playSound;
            true
        };
        default {false};
    };
};

private _volume = [_radioId, "getState", "volume"] call acre_sys_data_fnc_dataEvent;
private _level = round (_volume / VOLUME_STEP);
createHashMapFromArray [
    ["title", "VOLUME"],
    ["line1", [format ["LEVEL %1", _level], format ["LEVEL %1_", GVAR(menuInput)]] select (GVAR(menuInput) != "")],
    ["line2", format ["%1/%2", _level, _levels]],
    ["hint", format ["1-%1  %2 = SET", _levels, getText (([_radioId] call FUNC(getRadioConfig)) >> "wrs_enterKey")]]
]
