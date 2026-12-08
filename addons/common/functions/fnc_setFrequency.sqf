#include "..\script_component.hpp"
/*
 * Author: Andx
 * Sets a channel's frequency on a radio: the radio's "frequencies" state, synced to every machine
 * and JIP, which applyChannelSettings reads (the FREQ page and the frequency knobs).
 *
 * Arguments:
 * 0: Radio ID <STRING>
 * 1: Channel index, from 0 <NUMBER>
 * 2: Frequency in MHz <NUMBER>
 *
 * Return Value:
 * None
 *
 * Example:
 * ["acre_wrs_sem35_id_1", 0, 36.25] call wrs_common_fnc_setFrequency
 *
 * Public: No
 */

params ["_radioId", "_channel", "_frequency"];

private _frequencies = [_radioId, "getState", "frequencies"] call acre_sys_data_fnc_dataEvent;
if (isNil "_frequencies") then {_frequencies = []};
_frequencies = (_frequencies select {_x select 0 != _channel}) + [[_channel, _frequency]];
[_radioId, "setState", ["frequencies", _frequencies]] call acre_sys_data_fnc_dataEvent;
