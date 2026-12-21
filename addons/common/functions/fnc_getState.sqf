#include "..\script_component.hpp"
/*
 * Author: Andx
 * Returns one value of the radio data. ACRE2 radio interface. "batteryCharge" isn't stored but
 * worked out from the battery state (see getBatteryCharge).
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

params ["_radioId", "", "_eventData", "_radioData"];

if (_eventData == "batteryCharge") exitWith {[_radioId, _radioData] call FUNC(getBatteryCharge)};
_radioData getVariable _eventData
