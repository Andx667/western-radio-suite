#include "..\script_component.hpp"
/*
 * Author: Andx
 * Returns one value of the radio data. ACRE2 radio interface.
 *
 * Arguments:
 * 0: Radio ID <STRING>
 * 1: Event name <STRING>
 * 2: Event data State name <STRING>
 * 3: Radio data <HASH>
 *
 * Return Value:
 * Value <ANY>
 *
 * Example:
 * ["acre_wrs_prc119f_id_1", "getState", nil, _radioData] call wrs_common_fnc_getState
 *
 * Public: No
 */

params ["", "", "_eventData", "_radioData"];

_radioData getVariable _eventData
