#include "..\script_component.hpp"
/*
 * Author: Andx
 * Shows or hides a rack's radio on the model of the station or vehicle the rack is in, when ACRE2 mounts or unmounts it. The vehicle's AcreRacks entry names a user animation source (wrs_emptySource) whose phase is 1 while the rack is empty; entries without one are left alone. ACRE2 rack interface (unmountRadio, and mountRadio through fnc_rackMountRadio). Runs where the radio was mounted or unmounted; animateSource's effect is global.
 *
 * Arguments:
 * 0: Rack ID <STRING>
 * 1: Event name, "mountRadio" or "unmountRadio" <STRING>
 *
 * Return Value:
 * None
 *
 * Example:
 * ["acre_wrs_prc2080_rack_id_1", "mountRadio"] call wrs_common_fnc_rackShowRadio
 *
 * Public: No
 */

params ["_rackId", "_event"];

private _vehicle = [_rackId] call acre_sys_rack_fnc_getVehicleFromRack;
if (isNull _vehicle) exitWith {};

// ACRE2 keeps the rack's short name, not its config entry, so the entry is found by that
private _shortName = [_rackId, "getState", "shortName"] call acre_sys_data_fnc_dataEvent;
private _entries = configProperties [configOf _vehicle >> "AcreRacks", "isClass _x", true] select {getText (_x >> "shortName") == _shortName};
if (_entries isEqualTo []) exitWith {};

private _source = getText ((_entries select 0) >> "wrs_emptySource");
if (_source == "") exitWith {};

_vehicle animateSource [_source, parseNumber (_event != "mountRadio"), true];
