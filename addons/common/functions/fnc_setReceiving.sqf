#include "..\script_component.hpp"
/*
 * Author: Andx
 * Tracks whether the radio is receiving and plays the squelch clicks when that changes. No click while the player transmits.
 *
 * Arguments:
 * 0: Radio ID <STRING>
 * 1: Receiving <BOOL>
 *
 * Return Value:
 * None
 *
 * Example:
 * ["acre_wrs_prc119f_id_1", true] call wrs_common_fnc_setReceiving
 *
 * Public: No
 */

params ["_radioId", "_receiving"];

if ([_radioId, "receiving", false] call acre_sys_data_fnc_getScratchData isEqualTo _receiving) exitWith {};
[_radioId, "receiving", _receiving] call acre_sys_data_fnc_setScratchData;

if ([_radioId, "PTTDown", false] call acre_sys_data_fnc_getScratchData) exitWith {};
private _volume = [_radioId, "getVolume"] call acre_sys_data_fnc_dataEvent;
private _sound = ["Acre_GenericClickOff", "Acre_GenericClickOn"] select _receiving;
[_radioId, _sound, [0, 0, 0], [0, 1, 0], _volume] call acre_sys_radio_fnc_playRadioSound;
