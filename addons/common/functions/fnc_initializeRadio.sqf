#include "..\script_component.hpp"
/*
 * Author: Andx
 * Sets up a new radio instance from its preset: channels, volume, power and channel. ACRE2 radio interface.
 *
 * Arguments:
 * 0: Radio ID <STRING>
 * 1: Event name <STRING>
 * 2: Event data [base class, preset name] <ARRAY>
 * 3: Radio data <HASH>
 *
 * Return Value:
 * None
 *
 * Example:
 * ["acre_wrs_prc119f_id_1", "initializeComponent", ["ACRE_WRS_PRC119F", "default"], _radioData] call wrs_common_fnc_initializeRadio
 *
 * Public: No
 */

params ["_radioId", "", "_eventData", "_radioData"];
_eventData params ["_baseName", "_preset"];

private _presetData = [_baseName, _preset] call acre_sys_data_fnc_getPresetData;
private _channels = (_presetData getVariable "channels") apply {_x call acre_main_fnc_fastHashCopy};

_radioData setVariable ["channels", _channels];
_radioData setVariable ["currentChannel", 0];
_radioData setVariable ["volume", acre_sys_core_defaultRadioVolume];
_radioData setVariable ["radioOn", 1];

[_radioId, "transmissions", []] call acre_sys_data_fnc_setScratchData;
