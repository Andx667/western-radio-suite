#include "script_component.hpp"
#include "\z\wrs\addons\main\script_radio_ids.hpp"

class CfgPatches {
    class ADDON {
        name = COMPONENT_NAME;
        author = AUTHOR;
        url = "https://github.com/Andx667/western-radio-suite";
        requiredVersion = REQUIRED_VERSION;
        requiredAddons[] = {"wrs_common", "A3_Weapons_F"};
        units[] = {QGVAR(item), QGVAR(station), QGVAR(station_1radio), QGVAR(station_2radios)};
        magazines[] = {QGVAR(battery)};
        weapons[] = {QUOTE(RADIO_CLASS)};
        VERSION_CONFIG;
    };
};

#include "CfgAcreComponents.hpp"
#include "CfgMagazines.hpp"
#include "CfgVehicles.hpp"
#include "CfgWeapons.hpp"
#include "RscRadioDialog.hpp"
