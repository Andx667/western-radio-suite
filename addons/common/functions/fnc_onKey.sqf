#include "..\script_component.hpp"
/*
 * Author: Andx
 * Handles a click on a key of the radio dialog (a button createKeys put over it): darkens the key
 * briefly, clicks and, while the radio is on, passes the key to the menu as the action and digit
 * the dialog's wrs_keyActions[] give it ({key, action, digit}).
 *
 * Arguments:
 * 0: Key button <CONTROL>
 * 1: Mouse button <NUMBER>
 *
 * Return Value:
 * None
 *
 * Example:
 * _this call wrs_common_fnc_onKey
 *
 * Public: No
 */

params ["_button", "_mouseButton"];

if (_mouseButton != 0) exitWith {};

private _shade = ctrlParent _button displayCtrl IDC_KEY_PRESSED;
_shade ctrlSetPosition ctrlPosition _button;
_shade ctrlSetFade 0;
_shade ctrlCommit 0;
[{
    _this ctrlSetFade 1;
    _this ctrlCommit 0.15;
}, _shade, 0.1] call CBA_fnc_waitAndExecute;
["Acre_GenericClick", [0, 0, 0], [0, 0, 0], 0.6, false] call acre_sys_sounds_fnc_playSound;

// The keys do nothing while the radio is off
if (([GVAR(currentRadioId), "getOnOffState"] call acre_sys_data_fnc_dataEvent) != 1) exitWith {};
private _key = _button getVariable [QGVAR(key), ""];
private _actions = getArray (configFile >> getText (GVAR(currentGuiConfig) >> "wrs_dialog") >> "wrs_keyActions");
private _mapped = _actions findIf {_x select 0 == _key};
if (_mapped == -1) exitWith {};
(_actions select _mapped) params ["", "_action", "_digit"];
[_action, _digit] call FUNC(menuKey);
[] call FUNC(renderGui);
