#include "..\script_component.hpp"
/*
 * Author: Andx
 * Returns the CfgAcreComponents class of a radio or rack, from its unique ID (a CfgWeapons class,
 * or a CfgVehicles class for a rack). Cached per ID, because reception asks for it many times a second.
 *
 * Arguments:
 * 0: Radio or rack ID <STRING>
 *
 * Return Value:
 * Radio component config <CONFIG>
 *
 * Example:
 * ["acre_wrs_prc119f_id_1"] call wrs_common_fnc_getRadioConfig
 *
 * Public: No
 */

params ["_radioId"];

GVAR(radioConfigs) getOrDefaultCall [_radioId, {
    private _baseClass = getText (configFile >> "CfgWeapons" >> _radioId >> "acre_baseClass");
    if (_baseClass == "") then {
        _baseClass = getText (configFile >> "CfgVehicles" >> _radioId >> "acre_baseClass");
    };
    configFile >> "CfgAcreComponents" >> _baseClass
}, true]
