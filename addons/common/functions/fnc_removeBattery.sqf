#include "..\script_component.hpp"
/*
 * Author: Andx
 * Takes the battery out of a unit's WRS radio and gives it to the unit with its charge as round count (or drops it if there is no room). Without a battery the radio is off. Run where the unit is local.
 *
 * Arguments:
 * 0: Radio ID <STRING>
 * 1: Unit <OBJECT>
 *
 * Return Value:
 * Removed <BOOL>
 *
 * Example:
 * ["acre_wrs_prc2080_id_1", player] call wrs_common_fnc_removeBattery
 *
 * Public: No
 */

params ["_radioId", "_unit"];

private _charge = [_radioId, "getState", "batteryCharge"] call acre_sys_data_fnc_dataEvent;
if (isNil "_charge" || {_charge < 0}) exitWith {false};

private _battery = ([_radioId, "getState", "battery"] call acre_sys_data_fnc_dataEvent) select 0;
[_radioId, "setStateCritical", ["battery", ["", 0, CBA_missionTime]]] call acre_sys_data_fnc_dataEvent;
// Rounded down, so taking a battery out and back in never adds charge
[_unit, _battery, floor (_charge * 100)] call FUNC(giveItem);
true
