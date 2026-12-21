#include "..\script_component.hpp"
/*
 * Author: Andx
 * Swaps a radio's battery with an animation in its window: opens the window, slides the battery
 * off, runs the code that changes the battery, then slides a battery back on if one is in. Like
 * ACRE2's AN/PRC-343 handle: the dialog's battery picture flips through pre-rendered frames.
 * Radios without battery frames (wrs_batteryFrames of the dialog; only the AN/PRQ-7 has them) run the code straight away,
 * as does the code when the window can't be opened or is closed during the animation. Ignored
 * while an animation runs. Run where the player is local.
 *
 * Arguments:
 * 0: Radio ID <STRING>
 * 1: Code that changes the battery, e.g. calls removeBattery or insertBattery <CODE>
 * 2: Arguments of the code <ARRAY> (default: [])
 *
 * Return Value:
 * None
 *
 * Example:
 * ["acre_wrs_prc2080_id_1", {_this call wrs_common_fnc_removeBattery}, ["acre_wrs_prc2080_id_1", player]] call wrs_common_fnc_changeBattery
 *
 * Public: No
 */

params ["_radioId", "_code", ["_args", []]];

private _dialog = getText (([_radioId] call FUNC(getRadioConfig)) >> "wrs_dialog");
private _frames = getNumber (configFile >> _dialog >> "wrs_batteryFrames");
if (GVAR(batteryAnimating)) exitWith {};
if (_frames < 2) exitWith {_args call _code};

if (GVAR(currentRadioId) != _radioId) then {[_radioId] call acre_sys_radio_fnc_openRadio};
private _picture = (findDisplay IDD_RADIO) displayCtrl IDC_BATTERY_PICTURE;
if (isNull _picture || {GVAR(currentRadioId) != _radioId}) exitWith {_args call _code};

// Without a battery in, there is nothing to slide off: change it now and slide the new one on
private _phase = "out";
if (([_radioId, "getState", "batteryCharge"] call acre_sys_data_fnc_dataEvent) < 0) then {
    _args call _code;
    _phase = "in";
};
GVAR(batteryAnimating) = true;

[{
    params ["_state", "_handle"];
    _state params ["_radioId", "_code", "_args", "_frames", "_images", "_phase", "_start"];

    private _picture = (findDisplay IDD_RADIO) displayCtrl IDC_BATTERY_PICTURE;
    private _done = isNull _picture || {GVAR(currentRadioId) != _radioId};
    if (!_done) then {
        private _progress = ((diag_tickTime - _start) / BATTERY_SLIDE_TIME) min 1 max 0;
        // How far the battery is off: 0 in, 1 all the way down. It fades out over the second
        // half, uncovering the window picture, which has no battery.
        private _off = [1 - _progress, _progress] select (_phase == "out");
        _picture ctrlShow true;
        _picture ctrlSetText format [_images, "battery", round (_off * (_frames - 1))];
        _picture ctrlSetFade ((2 * _off - 1) max 0);
        _picture ctrlCommit 0;
        if (_progress < 1) exitWith {};
        if (_phase == "out") then {
            _args call _code;
            if (([_radioId, "getState", "batteryCharge"] call acre_sys_data_fnc_dataEvent) >= 0) then {
                _state set [5, "in"];
                _state set [6, diag_tickTime + BATTERY_SWAP_PAUSE];
            } else {
                _done = true;
            };
        } else {
            _done = true;
        };
    } else {
        // Window closed early: the battery still gets changed
        if (_phase == "out") then {_args call _code};
    };
    if (!_done) exitWith {};

    GVAR(batteryAnimating) = false;
    if (!isNull _picture) then {
        _picture ctrlSetText format [_images, "battery", 0];
        _picture ctrlSetFade 0;
        _picture ctrlCommit 0;
        [] call FUNC(renderGui);
    };
    [_handle] call CBA_fnc_removePerFrameHandler;
}, 0, [_radioId, _code, _args, _frames, getText (GVAR(currentGuiConfig) >> "wrs_knobImages"), _phase, diag_tickTime]] call CBA_fnc_addPerFrameHandler;
