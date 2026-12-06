#include "..\script_component.hpp"
/*
 * Author: Andx
 * Puts one invisible button over each key of the radio dialog (the dialog's wrs_keys[],
 * {name, x, y, w, h}, fractions of the key area IDC_KEYS). Separate buttons don't overlap the
 * knobs between the keys (the AN/PRC-150(C)'s rockers), so those keep their clicks and tooltips.
 *
 * Arguments:
 * 0: Radio dialog <DISPLAY>
 *
 * Return Value:
 * None
 *
 * Example:
 * [findDisplay 17300] call wrs_common_fnc_createKeys
 *
 * Public: No
 */

params ["_display"];

private _area = _display displayCtrl IDC_KEYS;
if (isNull _area) exitWith {};

(ctrlPosition _area) params ["_areaX", "_areaY", "_areaW", "_areaH"];
private _dialog = configFile >> getText (GVAR(currentGuiConfig) >> "wrs_dialog");
{
    _x params ["_key", "_x0", "_y0", "_w", "_h"];
    private _button = _display ctrlCreate [QGVAR(Key), -1];
    _button ctrlSetPosition [_areaX + _x0 * _areaW, _areaY + _y0 * _areaH, _w * _areaW, _h * _areaH];
    _button ctrlCommit 0;
    _button setVariable [QGVAR(key), _key];
    _button ctrlAddEventHandler ["MouseButtonUp", {_this call FUNC(onKey)}];
} forEach getArray (_dialog >> "wrs_keys");
