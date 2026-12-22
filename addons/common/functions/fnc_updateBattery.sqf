#include "..\script_component.hpp"
/*
 * Author: Andx
 * Stores a radio's current battery charge in its (synced) radio data. Called before anything that
 * changes whether the battery drains (switching on or off, mounting in a rack or unmounting) and at the end of a transmission,
 * which drains extra. Does nothing while batteries are disabled.
 *
 * Arguments:
 * 0: Radio ID <STRING>
 * 1: Extra drain, in seconds of being switched on <NUMBER> (default: 0)
 *
 * Return Value:
 * None
 *
 * Example:
 * ["acre_wrs_prc2080_id_1", 12] call wrs_common_fnc_updateBattery
 *
 * Public: No
 */

params ["_radioId", ["_extra", 0]];

if (!GVAR(batteries)) exitWith {};

private _charge = [_radioId, "getState", "batteryCharge"] call acre_sys_data_fnc_dataEvent;
if (isNil "_charge" || {_charge < 0}) exitWith {};

private _battery = ([_radioId, "getState", "battery"] call acre_sys_data_fnc_dataEvent) select 0;
// Transmitting from a rack runs on vehicle power
private _rackPower = [_radioId, "getState", "rackPower"] call acre_sys_data_fnc_dataEvent;
if (!isNil "_rackPower" && {_rackPower > 0}) then {_extra = 0};
_charge = (_charge - _extra / ([_radioId] call FUNC(getBatteryLife))) max 0;
[_radioId, "setStateCritical", ["battery", [_battery, _charge, CBA_missionTime]]] call acre_sys_data_fnc_dataEvent;
