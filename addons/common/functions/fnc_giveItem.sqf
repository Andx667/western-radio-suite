#include "..\script_component.hpp"
/*
 * Author: Andx
 * Gives an item to a unit, or drops it at the unit's feet if there is no room. With a round count, the item is a magazine (a battery) with that many rounds.
 *
 * Arguments:
 * 0: Unit <OBJECT>
 * 1: Item <STRING>
 * 2: Round count, -1 for an item that isn't a magazine <NUMBER> (default: -1)
 *
 * Return Value:
 * None
 *
 * Example:
 * [player, "ACRE_WRS_PRC2080"] call wrs_common_fnc_giveItem
 * [player, "wrs_prc2080_battery", 74] call wrs_common_fnc_giveItem
 *
 * Public: No
 */

params ["_unit", "_item", ["_count", -1]];

if (_unit canAdd _item) exitWith {
    if (_count < 0) then {
        _unit addItem _item;
    } else {
        _unit addMagazine [_item, _count];
    };
};

private _holder = createVehicle ["GroundWeaponHolder", [0, 0, 0], [], 0, "CAN_COLLIDE"];
_holder setPosATL getPosATL _unit;
if (_count < 0) then {
    _holder addItemCargoGlobal [_item, 1];
} else {
    _holder addMagazineAmmoCargo [_item, 1, _count];
};
