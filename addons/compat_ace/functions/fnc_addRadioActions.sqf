#include "..\script_component.hpp"
/*
 * Author: Andx
 * Adds the battery entry to ACRE2's radio menu for each WRS radio a unit carries and doesn't
 * have one yet. Entries are never removed (ACE has no public function for that); an entry only
 * shows while its radio is carried, so a radio that was dropped or handed over hides it.
 *
 * Arguments:
 * 0: Unit <OBJECT>
 *
 * Return Value:
 * None
 *
 * Example:
 * [player] call wrs_compat_ace_fnc_addRadioActions
 *
 * Public: No
 */

params ["_unit"];

if (isNull _unit) exitWith {};

private _added = _unit getVariable [QGVAR(radios), []];
{
    private _action = [
        QGVAR(battery),
        LLSTRING(Battery),
        "",
        {},
        {(_this select 2) in ([_this select 1] call EFUNC(common,getCarriedRadios))},
        {[_this select 2] call FUNC(batteryActions)},
        _x,
        {[0, 0, 0]},
        2,
        [false, false, false, false, false],
        {
            // Show the charge in the entry: "Battery: 74%" / "Battery: none"
            params ["", "", "_radioId", "_actionData"];
            private _charge = [_radioId, "getState", "batteryCharge"] call acre_sys_data_fnc_dataEvent;
            private _level = [LLSTRING(NoBattery), format ["%1%2", round (_charge * 100), "%"]] select (_charge >= 0);
            _actionData set [1, format [LLSTRING(Battery), _level]];
        }
    ] call ace_interact_menu_fnc_createAction;
    [_unit, 1, ["ACE_SelfActions", "ACRE_Interact", _x], _action] call ace_interact_menu_fnc_addActionToObject;
    _added pushBack _x;
} forEach (([_unit] call EFUNC(common,getCarriedRadios)) - _added);
_unit setVariable [QGVAR(radios), _added];
