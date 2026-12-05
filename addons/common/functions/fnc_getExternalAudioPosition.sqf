#include "..\script_component.hpp"
/*
 * Author: Andx
 * Returns where the radio's sound comes from: the carrier's shoulder, or the radio object itself. ACRE2 radio interface.
 *
 * Arguments:
 * 0: Radio ID <STRING>
 * 1: Event name <STRING>
 * 2: Event data <ANY>
 * 3: Radio data <HASH>
 *
 * Return Value:
 * Position ASL <ARRAY>
 *
 * Example:
 * ["acre_wrs_prc119f_id_1", "getExternalAudioPosition", nil, _radioData] call wrs_common_fnc_getExternalAudioPosition
 *
 * Public: No
 */

params ["_radioId"];

private _object = [_radioId] call acre_sys_radio_fnc_getRadioObject;
if (_object isKindOf "CAManBase") exitWith {
    AGLToASL (_object modelToWorld (_object selectionPosition "RightShoulder"))
};
getPosASL _object
