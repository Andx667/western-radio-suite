#include "..\script_component.hpp"
/*
 * Author: Andx
 * Turns a knob on the radio dialog: left click turns it up, right click down. On radios with
 * wrs_volumeIsPower, volume all the way down switches the radio off. On radios with
 * wrs_powerSwitch, the volume knob is a power switch: any click switches the radio on or off.
 * "power" is a power switch of its own (radios that also have a volume control): any click
 * switches the radio on or off. A volume change shows the level on the home screen for a moment
 * (menuHome).
 *
 * Arguments:
 * 0: Knob, "channel", "volume" or "power" <STRING>
 * 1: Mouse button <NUMBER>
 * 2: Lowest volume to turn down to <NUMBER> (default: 0)
 *
 * Return Value:
 * None
 *
 * Example:
 * ["volume", 0] call wrs_common_fnc_onKnob
 *
 * Public: No
 */

params ["_knob", "_button", ["_volumeMin", 0]];

private _step = [1, -1] select (_button == 1);
private _radioId = GVAR(currentRadioId);

switch (_knob) do {
    case "volume": {
        // A two-position switch: stepping the volume behind an unchanging picture would leave the
        // radio on but nearly silent after the first click
        if (getNumber (([_radioId] call FUNC(getRadioConfig)) >> "wrs_powerSwitch") == 1) exitWith {
            private _on = [_radioId, "getOnOffState"] call acre_sys_data_fnc_dataEvent;
            ["setOnOffState", 1 - _on] call acre_sys_data_fnc_guiDataEvent;
            ["Acre_GenericClick", [0, 0, 0], [0, 0, 0], 1, false] call acre_sys_sounds_fnc_playSound;
        };
        private _volume = [_radioId, "getState", "volume"] call acre_sys_data_fnc_dataEvent;
        // Snap to whole knob steps, so a default volume between steps can't land just above off
        private _new = (((round (_volume / VOLUME_STEP) + _step) * VOLUME_STEP) max _volumeMin) min 1;
        // Also at the end of the range, so a click there shows that it is
        GVAR(volumeShownUntil) = diag_tickTime + VOLUME_SHOWN_TIME;
        if (_new == _volume) exitWith {};
        ["setVolume", _new] call acre_sys_data_fnc_guiDataEvent;
        if (getNumber (([_radioId] call FUNC(getRadioConfig)) >> "wrs_volumeIsPower") == 1) then {
            // Allow for float rounding: anything below half a step is the off position
            ["setOnOffState", parseNumber (_new > VOLUME_STEP / 2)] call acre_sys_data_fnc_guiDataEvent;
        };
        ["Acre_GenericClick", [0, 0, 0], [0, 0, 0], _new ^ 3, false] call acre_sys_sounds_fnc_playSound;
    };
    case "power": {
        private _on = [_radioId, "getOnOffState"] call acre_sys_data_fnc_dataEvent;
        ["setOnOffState", 1 - _on] call acre_sys_data_fnc_guiDataEvent;
        ["Acre_GenericClick", [0, 0, 0], [0, 0, 0], 1, false] call acre_sys_sounds_fnc_playSound;
    };
    case "channel": {
        private _channel = [_radioId, "getCurrentChannel"] call acre_sys_data_fnc_dataEvent;
        private _last = count ([_radioId, "getState", "channels"] call acre_sys_data_fnc_dataEvent) - 1;
        private _new = ((_channel + _step) max 0) min _last;
        if (_new == _channel) exitWith {};
        ["setCurrentChannel", _new] call acre_sys_data_fnc_guiDataEvent;
        ["Acre_GenericClick", [0, 0, 0], [0, 0, 0], 1, false] call acre_sys_sounds_fnc_playSound;
    };
};

[] call FUNC(renderGui);
