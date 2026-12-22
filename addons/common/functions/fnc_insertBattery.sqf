#include "..\script_component.hpp"
/*
 * Author: Andx
 * Puts a battery from a unit's inventory into one of its WRS radios. A battery already in the radio goes back to the unit with its charge. Only the radio's own kind of battery (wrs_battery) fits. Run where the unit is local.
 *
 * Arguments:
 * 0: Radio ID <STRING>
 * 1: Unit <OBJECT>
 * 2: Charge of the battery to take, in percent (its round count) <NUMBER>
 *
 * Return Value:
 * Inserted <BOOL>
 *
 * Example:
 * ["acre_wrs_prc2080_id_1", player, 100] call wrs_common_fnc_insertBattery
 *
 * Public: No
 */

params ["_radioId", "_unit", "_count"];

private _battery = getText (([_radioId] call FUNC(getRadioConfig)) >> "wrs_battery");
// Remove exactly that battery: the engine removes a magazine with a given round count when
// adding -1 of it to the container holding it
private _container = [uniformContainer _unit, vestContainer _unit, backpackContainer _unit] findIf {
    !isNull _x && {[_battery, _count] in magazinesAmmoCargo _x}
};
if (_container == -1) exitWith {false};
([uniformContainer _unit, vestContainer _unit, backpackContainer _unit] select _container) addMagazineAmmoCargo [_battery, -1, _count];

[_radioId, _unit] call FUNC(removeBattery);
[_radioId, "setStateCritical", ["battery", [_battery, _count / 100, CBA_missionTime]]] call acre_sys_data_fnc_dataEvent;
true
