#include "..\script_component.hpp"
/*
 * Author: Andx
 * Sets up a new radio instance from its preset: channels, volume, power, channel and a full battery. ACRE2 radio interface.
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
// The battery in it: [item ("" when taken out), charge 0-1, CBA_missionTime of that charge] (see
// getBatteryCharge). Radios without wrs_battery don't use batteries and get no battery state.
private _battery = getText (configFile >> "CfgAcreComponents" >> _baseName >> "wrs_battery");
if (_battery != "") then {
    _radioData setVariable ["battery", [_battery, 1, CBA_missionTime]];
};

[_radioId, "transmissions", []] call acre_sys_data_fnc_setScratchData;
