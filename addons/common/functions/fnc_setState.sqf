#include "..\script_component.hpp"
/*
 * Author: Andx
 * Sets one value of the radio data. ACRE2 radio interface.
 *
 * Arguments:
 * 0: Radio ID <STRING>
 * 1: Event name <STRING>
 * 2: Event data [state name, value] <ARRAY>
 * 3: Radio data <HASH>
 *
 * Return Value:
 * None
 *
 * Example:
 * ["acre_wrs_prc119f_id_1", "setState", nil, _radioData] call wrs_common_fnc_setState
 *
 * Public: No
 */

params ["", "", "_eventData", "_radioData"];
_eventData params ["_name", "_value"];

_radioData setVariable [_name, _value];
