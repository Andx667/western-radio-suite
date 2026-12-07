#include "..\script_component.hpp"
/*
 * Author: Andx
 * Sets up a WRS rack with ACRE2's initializeRack, attaching the rack's own antennas (defaultComponents[] of its CfgAcreComponents class, the vehicle antenna) when the vehicle's AcreRacks entry or acre_api_fnc_addRackToVehicle gives none. ACRE2 only attaches those, never the rack's own; without this a mounted radio used its own antenna. ACRE2 rack interface.
 *
 * Arguments:
 * 0: Rack ID <STRING>
 * 1: Event name <STRING>
 * 2: Rack setup, ACRE2's: component, name, short name, removable, allowed, disabled, mounted radio, components, intercoms, vehicle <ARRAY>
 * 3: Rack data <HASH>
 *
 * Return Value:
 * None
 *
 * Example:
 * ["acre_wrs_prc119f_rack_id_1", "initializeComponent", _setup, _rackData] call wrs_common_fnc_rackInitialize
 *
 * Public: No
 */

params ["_rackId", "_event", "_eventData", "_rackData"];

if ((_eventData select 7) isEqualTo []) then {
    _eventData = +_eventData;
    _eventData set [7, getArray (([_rackId] call FUNC(getRadioConfig)) >> "defaultComponents") apply {_x select 1}];
};

[_rackId, _event, _eventData, _rackData] call acre_sys_rack_fnc_initializeRack;
