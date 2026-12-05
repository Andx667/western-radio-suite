#include "..\script_component.hpp"
/*
 * Author: Andx
 * Returns the selected channel. ACRE2 radio interface.
 *
 * Arguments:
 * 0: Radio ID <STRING>
 * 1: Event name <STRING>
 * 2: Event data <ANY>
 * 3: Radio data <HASH>
 *
 * Return Value:
 * Channel index, from 0 <NUMBER>
 *
 * Example:
 * ["acre_wrs_prc119f_id_1", "getCurrentChannel", nil, _radioData] call wrs_common_fnc_getCurrentChannel
 *
 * Public: No
 */

params ["", "", "", "_radioData"];

_radioData getVariable ["currentChannel", 0]
