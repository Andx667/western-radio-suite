#include "..\script_component.hpp"
/*
 * Author: Andx
 * Called when a transmission this radio was receiving ends. ACRE2 radio interface.
 *
 * Arguments:
 * 0: Radio ID <STRING>
 * 1: Event name <STRING>
 * 2: Event data [transmitting radio ID] <ARRAY>
 * 3: Radio data <HASH>
 *
 * Return Value:
 * true <BOOL>
 *
 * Example:
 * ["acre_wrs_prc119f_id_1", "handleEndTransmission", nil, _radioData] call wrs_common_fnc_handleEndTransmission
 *
 * Public: No
 */

params ["_radioId", "", "_eventData"];
_eventData params ["_txId"];

private _transmissions = ([_radioId, "transmissions", []] call acre_sys_data_fnc_getScratchData) - [_txId];
[_radioId, "transmissions", _transmissions] call acre_sys_data_fnc_setScratchData;
if (_transmissions isEqualTo []) then {
    [_radioId, false] call FUNC(setReceiving);
};
true
