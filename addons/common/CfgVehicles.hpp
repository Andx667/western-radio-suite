class CfgVehicles {
    class ThingX;

    // Base of the placeable stations: a radio set standing on the ground, with an ACRE2 rack
    // (AcreRacks, "external" position) that holds the radio. XEH_postInit sets the rack up on the
    // server. The ACE interaction node ACRE2 adds its Racks menu to comes from compat_ace.
    class GVAR(stationBase): ThingX {
        author = AUTHOR;
        scope = 0;
        scopeCurator = 0;
        editorCategory = "EdCat_Things";
        editorSubcategory = "EdSubcat_Electronics";
        vehicleClass = "Items";
        class AcreRacks {};
    };
};
