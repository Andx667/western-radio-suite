#include "script_component.hpp"

ADDON = false;

#include "XEH_PREP.hpp"

GVAR(radioConfigs) = createHashMap;
GVAR(radioClasses) = (configProperties [configFile >> "CfgAcreComponents", "isClass _x && {getNumber (_x >> 'wrs_isRadio') == 1}", true]) select {
    configName _x != QGVAR(radioBase)
};

// Every machine needs the presets: ACRE2 initialises radios from them.
{
    [configName _x, getNumber (_x >> "wrs_transmitPower"), getNumber (_x >> "wrs_squelch")] call FUNC(registerPresets);
} forEach GVAR(radioClasses);

#include "initSettings.inc.sqf"

// A transmission's extra battery drain, stored on the machine of the radio's holder (handlePTTUp)
[QGVAR(transmitDrain), {
    params ["_radioId", "_extra"];
    [_radioId, _extra] call FUNC(updateBattery);
}] call CBA_fnc_addEventHandler;

if (hasInterface) then {
    GVAR(currentRadioId) = "";
    GVAR(batteryAnimating) = false;
    GVAR(lcdControls) = [];
    // Radio menu pages, see fnc_menuHome. GVAR(menuOrder), the open radio's pages in order, comes
    // from its wrs_menuPages[] (openGui).
    GVAR(menuOrder) = [];
    GVAR(menuPages) = createHashMapFromArray [
        ["home", FUNC(menuHome)],
        ["channel", FUNC(menuChannel)],
        ["frequency", FUNC(menuFrequency)],
        ["tone", FUNC(menuTone)],
        ["volume", FUNC(menuVolume)],
        ["audio", FUNC(menuAudio)],
        ["antenna", FUNC(menuAntenna)],
        ["battery", FUNC(menuBattery)],
        ["link", FUNC(menuLink)]
    ];
    GVAR(menuPage) = "home";
    GVAR(menuInput) = "";
    GVAR(menuMessage) = "";
    // Until when (diag_tickTime) the home screen shows the volume level, see menuHome
    GVAR(volumeShownUntil) = 0;
};

ADDON = true;
