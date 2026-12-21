#include "..\script_component.hpp"
/*
 * Author: Andx
 * Returns how long a full battery lasts in a radio that is switched on, from its CBA setting.
 *
 * Arguments:
 * 0: Radio ID <STRING>
 *
 * Return Value:
 * Battery life in seconds <NUMBER>
 *
 * Example:
 * ["acre_wrs_prc2080_id_1"] call wrs_common_fnc_getBatteryLife
 *
 * Public: No
 */

params ["_radioId"];

private _config = [_radioId] call FUNC(getRadioConfig);
3600 * (missionNamespace getVariable [format [QGVAR(batteryLife_%1), configName _config], getNumber (_config >> "wrs_batteryLife")])
