#include "..\script_component.hpp"
/*
 * Author: Andx
 * TONE page of the radio menu: type the current channel's CTCSS tone as four digits (Hz with one
 * decimal, e.g. 2503 for 250.3) or 0 for off, and confirm with ENT. Only the standard tones
 * (CTCSS_TONES) are accepted. The tone is both sent and required to hear a transmission. Like the
 * frequency it is synced radio state ("tones", [channel index, Hz] pairs), applied to the channel's
 * data by applyChannelSettings. Clear deletes the last digit, and with nothing typed goes back home.
 * See menuHome for the events.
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
 * ["render"] call wrs_common_fnc_menuTone
 *
 * Public: No
 */

params ["_event", ["_action", ""], ["_digit", ""]];

private _radioId = GVAR(currentRadioId);
private _channel = [_radioId, "getCurrentChannel"] call acre_sys_data_fnc_dataEvent;

if (_event == "key") exitWith {
    if (_digit != "") exitWith {
        if (count GVAR(menuInput) < 4) then {GVAR(menuInput) = GVAR(menuInput) + _digit};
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
            private _typed = parseNumber GVAR(menuInput) / 10;
            GVAR(menuInput) = "";
            // The list's own value, so it compares equal with other radios' tones
            private _tone = 0;
            if (_typed > 0) then {
                private _index = CTCSS_TONES findIf {abs (_x - _typed) < 0.05};
                _tone = [-1, CTCSS_TONES select _index] select (_index != -1);
            };
            if (_tone < 0) exitWith {
                GVAR(menuMessage) = "NO SUCH TONE";
                true
            };
            private _tones = [_radioId, "getState", "tones"] call acre_sys_data_fnc_dataEvent;
            if (isNil "_tones") then {_tones = []};
            _tones = (_tones select {_x select 0 != _channel}) + [[_channel, _tone]];
            [_radioId, "setState", ["tones", _tones]] call acre_sys_data_fnc_dataEvent;
            GVAR(menuPage) = "home";
            true
        };
        default {false};
    };
};

private _tone = ([_radioId, "getCurrentChannelData"] call acre_sys_data_fnc_dataEvent) getVariable ["CTCSSRx", 0];
// Typed digits fill ###.# from the left
private _typed = GVAR(menuInput) + ("____" select [0, 4 - count GVAR(menuInput)]);
createHashMapFromArray [
    ["title", "TONE"],
    ["line1", [
        [format ["%1 Hz", _tone toFixed 1], "OFF"] select (_tone == 0),
        format ["%1.%2", _typed select [0, 3], _typed select [3, 1]]
    ] select (GVAR(menuInput) != "")],
    ["line2", format ["CH%1%2 CTCSS TX+RX", ["", "0"] select (_channel < 9), _channel + 1]],
    ["hint", format ["0 = OFF  %1 = SET", getText (([_radioId] call FUNC(getRadioConfig)) >> "wrs_enterKey")]]
]
