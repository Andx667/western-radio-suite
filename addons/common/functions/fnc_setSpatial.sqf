#include "..\script_component.hpp"
/*
 * Author: Andx
 * Sets which ear the radio plays in, through a state change so it is synced. ACRE2 radio interface.
 *
 * Arguments:
 * 0: Radio ID <STRING>
 * 1: Event name <STRING>
 * 2: Event data Spatial setting <NUMBER>
 * 3: Radio data <HASH>
 *
 * Return Value:
 * None
 *
 * Example:
 * ["acre_wrs_prc119f_id_1", "setSpatial", nil, _radioData] call wrs_common_fnc_setSpatial
 *
 * Public: No
 */

params ["_radioId", "", "_eventData"];

[_radioId, "setState", ["ACRE_INTERNAL_RADIOSPATIALIZATION", _eventData]] call acre_sys_data_fnc_dataEvent;
