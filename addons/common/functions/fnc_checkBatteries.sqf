#include "..\script_component.hpp"
/*
 * Author: Andx
 * Shows a notification for each of the player's WRS radios whose battery has run empty while it was switched on, once per empty battery. Runs every few seconds while batteries are enabled.
 *
 * Arguments:
 * None
 *
 * Return Value:
 * None
 *
 * Example:
 * [] call wrs_common_fnc_checkBatteries
 *
 * Public: No
 */

private _empty = ([] call acre_api_fnc_getCurrentRadioList) select {
    getNumber (([_x] call FUNC(getRadioConfig)) >> "wrs_isRadio") == 1
    && {([_x, "getState", "radioOn"] call acre_sys_data_fnc_dataEvent) > 0}
    && {([_x, "getState", "batteryCharge"] call acre_sys_data_fnc_dataEvent) == 0}
};

{
    private _name = getText (configFile >> "CfgWeapons" >> configName ([_x] call FUNC(getRadioConfig)) >> "displayName");
    [format [LLSTRING(BatteryEmpty), _name]] call CBA_fnc_notify;
} forEach (_empty - GVAR(emptyRadios));
GVAR(emptyRadios) = _empty;
