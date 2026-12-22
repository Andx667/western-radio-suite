#include "script_component.hpp"

if (isServer) then {
    // ACRE2 sets a vehicle's racks up when a player gets in; nobody gets into a station, so it is
    // set up here. acre_api_fnc_initVehicleRacks hands the setup to a player, so it waits for one
    // (a dedicated server starts without).
    [QGVAR(stationBase), "init", {
        params ["_station"];
        [{([] call CBA_fnc_players) isNotEqualTo []}, {
            params ["_station"];
            if (isNull _station) exitWith {};
            [_station] call acre_api_fnc_initVehicleRacks;
        }, [_station]] call CBA_fnc_waitUntilAndExecute;
    }, true, [], true] call CBA_fnc_addClassEventHandler;
};

if (!hasInterface) exitWith {};

// ACRE2's generic radio sounds, used for PTT, reception and knob clicks
{
    [_x] call acre_sys_sounds_fnc_loadSound;
} forEach ["Acre_GenericBeep", "Acre_GenericClick", "Acre_GenericClickOn", "Acre_GenericClickOff"];

// Tells the player when a radio's battery runs empty. The charge is worked out from the radio data
// when needed (see fnc_getBatteryCharge), so nothing fires at that moment: check every few seconds.
["CBA_settingsInitialized", {
    if (!GVAR(batteries)) exitWith {};
    GVAR(emptyRadios) = [];
    [FUNC(checkBatteries), BATTERY_CHECK_INTERVAL] call CBA_fnc_addPerFrameHandler;
}] call CBA_fnc_addEventHandler;
