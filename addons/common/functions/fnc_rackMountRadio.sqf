#include "..\script_component.hpp"
/*
 * Author: Andx
 * Mounts a radio in a WRS rack: connects the rack's radio connector to the radio's vehicle connector, so the radio sends and receives through the rack's antenna, and shows it on the station's model (fnc_rackShowRadio). ACRE2 rack interface; ACRE2 detaches it again on unmounting.
 *
 * Arguments:
 * 0: Rack ID <STRING>
 * 1: Event name <STRING>
 * 2: Radio ID <STRING>
 *
 * Return Value:
 * None
 *
 * Example:
 * ["acre_wrs_prc119f_rack_id_1", "mountRadio", "acre_wrs_prc119f_id_1"] call wrs_common_fnc_rackMountRadio
 *
 * Public: No
 */

params ["_rackId", "_event", "_radioId"];

[_rackId, RACK_CONNECTOR_RADIO, _radioId, RADIO_CONNECTOR_RACK, call acre_main_fnc_fastHashCreate, false] call acre_sys_components_fnc_attachComplexComponent;
[_rackId, _event] call FUNC(rackShowRadio);
