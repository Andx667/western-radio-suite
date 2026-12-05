#include "..\script_component.hpp"
/*
 * Author: Andx
 * FREQ page of the radio menu: type the current channel's new frequency as five digits (MHz with
 * three decimals, e.g. 45500 for 45.500: every radio of the mod is below 100 MHz) and confirm with
 * the enter key. It must lie in the radio's band (wrs_frequencyMin/Max) and in 25 kHz steps, as on
 * the real radios. The change is the radio's "frequencies" state, synced to every machine and
 * applied to the channel's data by applyChannelSettings, for TX and RX alike. Clear deletes the
 * last digit. See menuHome for the events.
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
 * ["render"] call wrs_common_fnc_menuFrequency
 *
 * Public: No
 */

params ["_event", ["_action", ""], ["_digit", ""]];

private _radioId = GVAR(currentRadioId);
private _config = [_radioId] call FUNC(getRadioConfig);
private _min = getNumber (_config >> "wrs_frequencyMin");
private _max = getNumber (_config >> "wrs_frequencyMax");
private _channel = [_radioId, "getCurrentChannel"] call acre_sys_data_fnc_dataEvent;

if (_event == "key") exitWith {
    if (_digit != "") exitWith {
        if (count GVAR(menuInput) < 5) then {GVAR(menuInput) = GVAR(menuInput) + _digit};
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
            if (count GVAR(menuInput) < 5) exitWith {
                GVAR(menuMessage) = "5 DIGITS";
                true
            };
            private _kHz = parseNumber GVAR(menuInput);
            private _frequency = _kHz / 1000;
            GVAR(menuInput) = "";
            if (_kHz mod 25 != 0) exitWith {
                GVAR(menuMessage) = "25 KHZ STEPS";
                true
            };
            if (_frequency < _min || {_frequency > _max}) exitWith {
                GVAR(menuMessage) = "OUT OF BAND";
                true
            };
            private _frequencies = [_radioId, "getState", "frequencies"] call acre_sys_data_fnc_dataEvent;
            if (isNil "_frequencies") then {_frequencies = []};
            _frequencies = (_frequencies select {_x select 0 != _channel}) + [[_channel, _frequency]];
            [_radioId, "setState", ["frequencies", _frequencies]] call acre_sys_data_fnc_dataEvent;
            GVAR(menuPage) = "home";
            true
        };
        default {false};
    };
};

// Typed digits fill ##.### from the left
private _typed = GVAR(menuInput) + ("_____" select [0, 5 - count GVAR(menuInput)]);
private _frequency = ([_radioId, "getCurrentChannelData"] call acre_sys_data_fnc_dataEvent) getVariable ["frequencyRX", 0];
createHashMapFromArray [
    ["title", "FREQUENCY"],
    ["line1", [_frequency toFixed 3, format ["%1.%2", _typed select [0, 2], _typed select [2, 3]]] select (GVAR(menuInput) != "")],
    ["line2", format ["CH%1%2 %3-%4 MHz", ["", "0"] select (_channel < 9), _channel + 1, _min, _max]],
    ["hint", format ["%1 = SET", getText (_config >> "wrs_enterKey")]]
]
