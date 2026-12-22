#include "..\script_component.hpp"
/*
 * Author: Andx
 * Switches the radio on or off. ACRE2 radio interface.
 *
 * Arguments:
 * 0: Radio ID <STRING>
 * 1: Event name <STRING>
 * 2: Event data 1 for on, 0 for off <NUMBER>
 * 3: Radio data <HASH>
 *
 * Return Value:
 * None
 *
 * Example:
 * ["acre_wrs_prc119f_id_1", "setOnOffState", nil, _radioData] call wrs_common_fnc_setOnOffState
 *
 * Public: No
 */

params ["_radioId", "", "_eventData", "_radioData"];

// The battery drains only while on: store its charge up to now. ACRE2 runs this event on every
// machine, so this writes the radio data directly instead of sending another event.
if (GVAR(batteries)) then {
    private _battery = _radioData getVariable ["battery", ["", 0, 0]];
    if ((_battery select 0) != "") then {
        _radioData setVariable ["battery", [_battery select 0, [_radioId, _radioData] call FUNC(getBatteryCharge), CBA_missionTime]];
    };
};
_radioData setVariable ["radioOn", _eventData];
