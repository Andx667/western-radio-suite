#include "..\script_component.hpp"
/*
 * Author: Andx
 * Returns the data of the selected channel. ACRE2 radio interface.
 *
 * Arguments:
 * 0: Radio ID <STRING>
 * 1: Event name <STRING>
 * 2: Event data <ANY>
 * 3: Radio data <HASH>
 *
 * Return Value:
 * Channel data <HASH>
 *
 * Example:
 * ["acre_wrs_prc119f_id_1", "getCurrentChannelData", nil, _radioData] call wrs_common_fnc_getCurrentChannelData
 *
 * Public: No
 */

params ["_radioId", "", "", "_radioData"];

private _index = _radioData getVariable ["currentChannel", 0];
private _channel = (_radioData getVariable ["channels", []]) param [_index];
[_radioId, _radioData, _index, _channel] call FUNC(applyChannelSettings)
