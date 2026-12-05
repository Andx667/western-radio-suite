#include "..\script_component.hpp"
/*
 * Author: Andx
 * Lets the radio change incoming signal data. WRS radios keep it unchanged. ACRE2 radio interface.
 *
 * Arguments:
 * 0: Radio ID <STRING>
 * 1: Event name <STRING>
 * 2: Event data Signal data <ARRAY>
 * 3: Radio data <HASH>
 *
 * Return Value:
 * Signal data <ARRAY>
 *
 * Example:
 * ["acre_wrs_prc119f_id_1", "handleSignalData", nil, _radioData] call wrs_common_fnc_handleSignalData
 *
 * Public: No
 */

params ["", "", "_eventData"];

_eventData
