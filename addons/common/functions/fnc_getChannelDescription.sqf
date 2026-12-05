#include "..\script_component.hpp"
/*
 * Author: Andx
 * Returns the text ACRE2 shows for the radio, e.g. in the radio list and transmission hint. ACRE2 radio interface.
 *
 * Arguments:
 * 0: Radio ID <STRING>
 * 1: Event name <STRING>
 * 2: Event data <ANY>
 * 3: Radio data <HASH>
 *
 * Return Value:
 * Description <STRING>
 *
 * Example:
 * ["acre_wrs_prc119f_id_1", "getChannelDescription", nil, _radioData] call wrs_common_fnc_getChannelDescription
 *
 * Public: No
 */

params ["_radioId"];

private _channel = [_radioId, "getCurrentChannel"] call acre_sys_data_fnc_dataEvent;
format [LLSTRING(ChannelDescription), _channel + 1]
