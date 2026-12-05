#include "..\script_component.hpp"
/*
 * Author: Andx
 * Returns the output gain. The knob position is stored linearly; the gain is its cube, like ACRE2's radios. ACRE2 radio interface.
 *
 * Arguments:
 * 0: Radio ID <STRING>
 * 1: Event name <STRING>
 * 2: Event data <ANY>
 * 3: Radio data <HASH>
 *
 * Return Value:
 * Gain 0-1 <NUMBER>
 *
 * Example:
 * ["acre_wrs_prc119f_id_1", "getVolume", nil, _radioData] call wrs_common_fnc_getVolume
 *
 * Public: No
 */

params ["", "", "", "_radioData"];

(_radioData getVariable ["volume", 1]) ^ 3
