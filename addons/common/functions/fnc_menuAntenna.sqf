#include "..\script_component.hpp"
/*
 * Author: Andx
 * ANT status page of the radio menu: the radio's own antenna (its default component on
 * connector 0), or ACRE2's ground spike antenna while connected. See menuHome for the events.
 *
 * Arguments:
 * 0: Event, "render" or "key" <STRING>
 *
 * Return Value:
 * LCD fields for "render" <HASHMAP>, false for "key" (uses no keys) <BOOL>
 *
 * Example:
 * ["render"] call wrs_common_fnc_menuAntenna
 *
 * Public: No
 */

params ["_event"];

if (_event == "key") exitWith {false};

private _radioId = GVAR(currentRadioId);
private _groundSpike = [_radioId, "getState", "externalAntennaConnected"] call acre_sys_data_fnc_dataEvent;
private _antenna = (getArray (([_radioId] call FUNC(getRadioConfig)) >> "defaultComponents")) param [0, [0, ""]] select 1;

private _lines = if (!isNil "_groundSpike" && {_groundSpike select 0}) then {
    ["EXTERNAL", "GROUND SPIKE"]
} else {
    ["FITTED", toUpper getText (configFile >> "CfgAcreComponents" >> _antenna >> "shortName")]
};

createHashMapFromArray [
    ["title", "ANTENNA"],
    ["line1", _lines select 0],
    ["line2", _lines select 1],
    ["hint", ""]
]
