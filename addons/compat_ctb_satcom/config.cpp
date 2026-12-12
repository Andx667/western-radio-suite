#include "script_component.hpp"

class CfgPatches {
    class ADDON {
        name = COMPONENT_NAME;
        author = AUTHOR;
        url = "https://github.com/Andx667/western-radio-suite";
        requiredVersion = REQUIRED_VERSION;
        requiredAddons[] = {"wrs_prc119f", "wrs_prc150", "wrs_prc2080", "wrs_prq7", "wrs_sem35", "ctb_satcom"};
        // Only loaded with "CTB ACRE UHF SATCOM Antenna"
        skipWhenMissingDependencies = 1;
        units[] = {};
        weapons[] = {};
        VERSION_CONFIG;
    };
};

#include "CfgAcreComponents.hpp"
