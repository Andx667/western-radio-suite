#include "script_component.hpp"

class CfgPatches {
    class ADDON {
        name = COMPONENT_NAME;
        author = AUTHOR;
        url = "https://github.com/Andx667/western-radio-suite";
        requiredVersion = REQUIRED_VERSION;
        requiredAddons[] = {"wrs_common", "ace_interact_menu", "ace_interaction"};
        skipWhenMissingDependencies = 1;
        units[] = {};
        weapons[] = {};
        VERSION_CONFIG;
    };
};

#include "CfgEventHandlers.hpp"

class CfgVehicles {
    class ThingX;

    // ACRE2 adds its Racks menu to ACE_MainActions of the stations' class (acre_sys_rack's
    // initActionVehicle); plain props (ThingX) don't have that node, so the stations get one
    class EGVAR(common,stationBase): ThingX {
        class ACE_Actions {
            class ACE_MainActions {
                displayName = "$STR_ace_interaction_MainAction";
                selection = "";
                distance = 2;
                condition = "true";
            };
        };
    };
};
