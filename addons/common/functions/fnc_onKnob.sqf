#include "..\script_component.hpp"
/*
 * Author: Andx
 * Turns a knob on the radio dialog: left click turns it up, right click down. On radios with
 * wrs_volumeIsPower, volume all the way down switches the radio off. On radios with
 * wrs_powerSwitch, the volume knob is a power switch: any click switches the radio on or off.
 * "power" is a power switch of its own (radios that also have a volume control): any click
 * switches the radio on or off. A volume change shows the level on the home screen for a moment
 * (menuHome). "frequencyMHz" and "frequencyStep" tune the current channel, for radios tuned by
 * knobs (SEM 35): whole MHz, and the digits after the comma in the radio's wrs_frequencyStep.
 *
 * Arguments:
 * 0: Knob, "channel", "volume", "power", "frequencyMHz" or "frequencyStep" <STRING>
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
            // radioOn, not getOnOffState: a radio with an empty battery reports off but is switched on
            private _on = [_radioId, "getState", "radioOn"] call acre_sys_data_fnc_dataEvent;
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
        // radioOn, not getOnOffState: a radio with an empty battery reports off but is switched on
        private _on = [_radioId, "getState", "radioOn"] call acre_sys_data_fnc_dataEvent;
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
    case "frequencyMHz";
    case "frequencyStep": {
        private _config = [_radioId] call FUNC(getRadioConfig);
        private _stepSize = getNumber (_config >> "wrs_frequencyStep");
        private _steps = round (1 / _stepSize);
        private _channel = [_radioId, "getCurrentChannel"] call acre_sys_data_fnc_dataEvent;
        private _frequency = ([_radioId, "getCurrentChannelData"] call acre_sys_data_fnc_dataEvent) getVariable ["frequencyRX", 0];
        private _mhz = floor (_frequency + 0.0001);
        // A frequency between the knob's steps (set elsewhere) snaps to the nearest step
        private _index = round ((_frequency - _mhz) / _stepSize) min (_steps - 1);
        // The MHz knob moves the whole MHz; the step knob turns round the digits after the comma
        // without carrying into the MHz, like the real radio's two switches
        if (_knob == "frequencyMHz") then {
            _mhz = _mhz + _step;
        } else {
            _index = (_index + _step + _steps) mod _steps;
        };
        private _new = _mhz + _index * _stepSize;
        if (_new < getNumber (_config >> "wrs_frequencyMin") || {_new > getNumber (_config >> "wrs_frequencyMax")}) exitWith {};
        [_radioId, _channel, _new] call FUNC(setFrequency);
        ["Acre_GenericClick", [0, 0, 0], [0, 0, 0], 1, false] call acre_sys_sounds_fnc_playSound;
    };
};

[] call FUNC(renderGui);
