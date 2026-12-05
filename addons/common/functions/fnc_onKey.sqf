#include "..\script_component.hpp"
/*
 * Author: Andx
 * Handles a click on the radio dialog's key area: finds the key under the mouse (the dialog's
 * wrs_keys[], regions as fractions of the key area, which covers the keypad), darkens it
 * briefly, clicks and, while the radio is on, passes the key to the menu as the action and digit
 * the dialog's wrs_keyActions[] give it ({key, action, digit}).
 *
 * Arguments:
 * 0: Key area control <CONTROL>
 * 1: Mouse button <NUMBER>
 * 2: Mouse X <NUMBER>
 * 3: Mouse Y <NUMBER>
 *
 * Return Value:
 * None
 *
 * Example:
 * _this call wrs_common_fnc_onKey
 *
 * Public: No
 */

params ["_area", "_button", "_mouseX", "_mouseY"];

if (_button != 0) exitWith {};

(ctrlPosition _area) params ["_areaX", "_areaY", "_areaW", "_areaH"];
private _pointX = (_mouseX - _areaX) / _areaW;
private _pointY = (_mouseY - _areaY) / _areaH;
private _dialog = configFile >> getText (GVAR(currentGuiConfig) >> "wrs_dialog");
private _keys = getArray (_dialog >> "wrs_keys");
private _index = _keys findIf {
    _x params ["", "_x0", "_y0", "_w", "_h"];
    _pointX >= _x0 && {_pointX <= _x0 + _w} && {_pointY >= _y0} && {_pointY <= _y0 + _h}
};
if (_index == -1) exitWith {};
(_keys select _index) params ["_key", "_x0", "_y0", "_w", "_h"];

private _shade = (ctrlParent _area) displayCtrl IDC_KEY_PRESSED;
_shade ctrlSetPosition [_areaX + _x0 * _areaW, _areaY + _y0 * _areaH, _w * _areaW, _h * _areaH];
_shade ctrlSetFade 0;
_shade ctrlCommit 0;
[{
    _this ctrlSetFade 1;
    _this ctrlCommit 0.15;
}, _shade, 0.1] call CBA_fnc_waitAndExecute;
["Acre_GenericClick", [0, 0, 0], [0, 0, 0], 0.6, false] call acre_sys_sounds_fnc_playSound;

// The keys do nothing while the radio is off
if (([GVAR(currentRadioId), "getOnOffState"] call acre_sys_data_fnc_dataEvent) != 1) exitWith {};
private _actions = getArray (_dialog >> "wrs_keyActions");
private _mapped = _actions findIf {_x select 0 == _key};
if (_mapped == -1) exitWith {};
(_actions select _mapped) params ["", "_action", "_digit"];
[_action, _digit] call FUNC(menuKey);
[] call FUNC(renderGui);
