#include "..\script_component.hpp"
/*
 * Author: Andx
 * Returns which ear the radio plays in. ACRE2 itself reads this state by name. ACRE2 radio interface.
 *
 * Arguments:
 * 0: Radio ID <STRING>
 * 1: Event name <STRING>
 * 2: Event data <ANY>
 * 3: Radio data <HASH>
 *
 * Return Value:
 * Spatial setting <NUMBER>
 *
 * Example:
 * ["acre_wrs_prc119f_id_1", "getSpatial", nil, _radioData] call wrs_common_fnc_getSpatial
 *
 * Public: No
 */

params ["", "", "", "_radioData"];

_radioData getVariable ["ACRE_INTERNAL_RADIOSPATIALIZATION", 0]
