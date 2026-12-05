#include "..\script_component.hpp"
/*
 * Author: Andx
 * Returns all named states. WRS radios keep no extra states. ACRE2 radio interface.
 *
 * Arguments:
 * 0: Radio ID <STRING>
 * 1: Event name <STRING>
 * 2: Event data <ANY>
 * 3: Radio data <HASH>
 *
 * Return Value:
 * States <ARRAY>
 *
 * Example:
 * ["acre_wrs_prc119f_id_1", "getStates", nil, _radioData] call wrs_common_fnc_getStates
 *
 * Public: No
 */

[]
