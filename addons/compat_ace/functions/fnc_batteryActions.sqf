#include "..\script_component.hpp"
/*
 * Author: Andx
 * Returns the child actions of a radio's battery entry: Remove for the battery in it, and Insert /
 * Swap for each charge level of the radio's kind of battery the player carries, fullest first.
 *
 * Arguments:
 * 0: Radio ID <STRING>
 *
 * Return Value:
 * Child actions <ARRAY>
 *
 * Example:
 * ["acre_wrs_prc2080_id_1"] call wrs_compat_ace_fnc_batteryActions
 *
 * Public: No
 */

params ["_radioId"];

private _charge = [_radioId, "getState", "batteryCharge"] call acre_sys_data_fnc_dataEvent;
private _battery = getText (([_radioId] call EFUNC(common,getRadioConfig)) >> "wrs_battery");
private _picture = getText (configFile >> "CfgMagazines" >> _battery >> "picture");
private _actions = [];

if (_charge >= 0) then {
    private _action = [QGVAR(remove), format [LLSTRING(RemoveBattery), floor (_charge * 100), "%"], _picture, {
        params ["", "", "_radioId"];
        [_radioId, {_this call EFUNC(common,removeBattery)}, [_radioId, ACE_player]] call EFUNC(common,changeBattery);
    }, {true}, {}, _radioId] call ace_interact_menu_fnc_createAction;
    _actions pushBack [_action, [], ACE_player];
};

// One entry per charge level: batteries with the same charge are the same to the player
private _counts = ((magazinesAmmo ACE_player) select {(_x select 0) == _battery}) apply {_x select 1};
_counts = _counts arrayIntersect _counts;
_counts sort false;
{
    private _text = [LLSTRING(InsertBattery), LLSTRING(SwapBattery)] select (_charge >= 0);
    private _action = [format [QGVAR(insert_%1), _x], format [_text, _x, "%"], _picture, {
        params ["", "", "_params"];
        _params params ["_radioId", "_count"];
        [_radioId, {_this call EFUNC(common,insertBattery)}, [_radioId, ACE_player, _count]] call EFUNC(common,changeBattery);
    }, {true}, {}, [_radioId, _x]] call ace_interact_menu_fnc_createAction;
    _actions pushBack [_action, [], ACE_player];
} forEach _counts;

_actions
