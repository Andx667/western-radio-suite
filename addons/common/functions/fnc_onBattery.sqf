#include "..\script_component.hpp"
/*
 * Author: Andx
 * Clicks the battery button of the radio dialog, by its wrs_batteryButton: "slot" (a
 * battery that shows in the window, the AN/PRQ-7's) takes the battery out, or without one puts in the
 * fullest battery of the radio's kind the player carries; "swap" (the other radios, whose windows
 * don't show the battery) always puts in the fullest, swapping the one in it. Through changeBattery, so
 * animated where the dialog has frames. Only with batteries enabled and for carried radios, like
 * the ACE3 entries of wrs_compat_ace.
 *
 * Arguments:
 * 0: Battery button <CONTROL>
 * 1: Mouse button <NUMBER>
 *
 * Return Value:
 * None
 *
 * Example:
 * [_ctrl, 0] call wrs_common_fnc_onBattery
 *
 * Public: No
 */

params ["", "_button"];

private _radioId = GVAR(currentRadioId);
if (_button != 0 || {!GVAR(batteries)} || {GVAR(batteryAnimating)} || {!(_radioId in ([acre_player] call FUNC(getCarriedRadios)))}) exitWith {};

private _mode = getText (configFile >> getText (GVAR(currentGuiConfig) >> "wrs_dialog") >> "wrs_batteryButton");
if (_mode == "slot" && {([_radioId, "getState", "batteryCharge"] call acre_sys_data_fnc_dataEvent) >= 0}) exitWith {
    [_radioId, {_this call FUNC(removeBattery)}, [_radioId, acre_player]] call FUNC(changeBattery);
};

private _battery = getText (([_radioId] call FUNC(getRadioConfig)) >> "wrs_battery");
private _counts = ((magazinesAmmo acre_player) select {(_x select 0) == _battery}) apply {_x select 1};
if (_counts isEqualTo []) exitWith {};
[_radioId, {_this call FUNC(insertBattery)}, [_radioId, acre_player, selectMax _counts]] call FUNC(changeBattery);
// The quick change button has no animation to show it worked
if (_mode == "swap") then {
    ["Acre_GenericClick", [0, 0, 0], [0, 0, 0], 1, false] call acre_sys_sounds_fnc_playSound;
};
