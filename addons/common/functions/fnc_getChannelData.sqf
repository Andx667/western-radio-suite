#include "..\script_component.hpp"
/*
 * Author: Andx
 * Returns the data of one channel. Channels already hold every key ACRE2 reads, so the stored hash is returned as is, except when the FREQ or TONE page changed the channel (see applyChannelSettings). ACRE2 radio interface.
 *
 * Arguments:
 * 0: Radio ID <STRING>
 * 1: Event name <STRING>
 * 2: Event data Channel index, from 0 <NUMBER>
 * 3: Radio data <HASH>
 *
 * Return Value:
 * Channel data <HASH>, nil for an unknown channel
 *
 * Example:
 * ["acre_wrs_prc119f_id_1", "getChannelData", nil, _radioData] call wrs_common_fnc_getChannelData
 *
 * Public: No
 */

params ["_radioId", "", "_eventData", "_radioData"];

private _channel = (_radioData getVariable ["channels", []]) param [_eventData];
[_radioId, _radioData, _eventData, _channel] call FUNC(applyChannelSettings)
