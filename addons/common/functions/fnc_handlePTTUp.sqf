#include "..\script_component.hpp"
/*
 * Author: Andx
 * Called when the player releases PTT on this radio. ACRE2 radio interface.
 *
 * Arguments:
 * 0: Radio ID <STRING>
 * 1: Event name <STRING>
 * 2: Event data <ANY>
 * 3: Radio data <HASH>
 *
 * Return Value:
 * true <BOOL>
 *
 * Example:
 * ["acre_wrs_prc119f_id_1", "handlePTTUp", nil, _radioData] call wrs_common_fnc_handlePTTUp
 *
 * Public: No
 */

params ["_radioId"];

private _volume = [_radioId, "getVolume"] call acre_sys_data_fnc_dataEvent;
[_radioId, "Acre_GenericClickOff", [0, 0, 0], [0, 1, 0], _volume] call acre_sys_radio_fnc_playRadioSound;
[_radioId, "PTTDown", false] call acre_sys_data_fnc_setScratchData;

// Transmitting drains wrs_batteryTransmitFactor times as fast: add the difference for this
// transmission. Cleared afterwards, so a refused PTT (no PTTDown) doesn't count an old one.
private _start = [_radioId, "PTTDownTime"] call acre_sys_data_fnc_getScratchData;
if (!isNil "_start") then {
    [_radioId, "PTTDownTime", nil] call acre_sys_data_fnc_setScratchData;
    if (!GVAR(batteries)) exitWith {};
    private _factor = getNumber (([_radioId] call FUNC(getRadioConfig)) >> "wrs_batteryTransmitFactor");
    // Someone else's manpack (ACRE2's external use): its holder's machine changes its battery
    // (insertBattery, removeBattery), so the drain is stored there, where the battery state is
    // current; a copy here may not have the holder's last change yet and would undo it.
    private _holder = [_radioId] call acre_sys_radio_fnc_getRadioObject;
    if (isNil "_holder" || {isNull _holder}) then {_holder = acre_player};
    [QGVAR(transmitDrain), [_radioId, (CBA_missionTime - _start) * (_factor - 1)], _holder] call CBA_fnc_targetEvent;
};
true
