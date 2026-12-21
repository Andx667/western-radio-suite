#include "script_component.hpp"

if (!hasInterface) exitWith {};

// The battery entries sit in ACRE2's radio menu (ACE_SelfActions > ACRE_Interact). Only while batteries are enabled, which needs a mission restart to change.
["CBA_settingsInitialized", {
    if (!EGVAR(common,batteries)) exitWith {};

    ["loadout", {
        params ["_unit"];
        [_unit] call FUNC(addRadioActions);
    }] call CBA_fnc_addPlayerEventHandler;

    ["unit", {
        params ["_unit"];
        [_unit] call FUNC(addRadioActions);
    }, true] call CBA_fnc_addPlayerEventHandler;
}] call CBA_fnc_addEventHandler;
