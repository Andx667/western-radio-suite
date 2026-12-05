#include "..\script_component.hpp"
/*
 * Author: Andx
 * Returns whether the radio is on. ACRE2 radio interface.
 *
 * Arguments:
 * 0: Radio ID <STRING>
 * 1: Event name <STRING>
 * 2: Event data <ANY>
 * 3: Radio data <HASH>
 *
 * Return Value:
 * 1 if on, 0 if off <NUMBER>
 *
 * Example:
 * ["acre_wrs_prc119f_id_1", "getOnOffState", nil, _radioData] call wrs_common_fnc_getOnOffState
 *
 * Public: No
 */

params ["", "", "", "_radioData"];

_radioData getVariable ["radioOn", 0]
