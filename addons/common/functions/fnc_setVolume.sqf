#include "..\script_component.hpp"
/*
 * Author: Andx
 * Sets the volume knob position. ACRE2 radio interface.
 *
 * Arguments:
 * 0: Radio ID <STRING>
 * 1: Event name <STRING>
 * 2: Event data Knob position 0-1 <NUMBER>
 * 3: Radio data <HASH>
 *
 * Return Value:
 * None
 *
 * Example:
 * ["acre_wrs_prc119f_id_1", "setVolume", nil, _radioData] call wrs_common_fnc_setVolume
 *
 * Public: No
 */

params ["", "", "_eventData", "_radioData"];

_radioData setVariable ["volume", _eventData];
