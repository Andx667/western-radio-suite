class CfgVehicles {
    class Item_Base_F;

    // The radio lying on the ground, to place in Eden or Zeus and pick up
    class GVAR(item): Item_Base_F {
        author = AUTHOR;
        scope = 2;
        scopeCurator = 2;
        displayName = CSTRING(DisplayName);
        vehicleClass = "Items";
        editorCategory = "EdCat_Equipment";
        editorSubcategory = "EdSubcat_InventoryItems";
        class TransportItems {
            class RADIO_CLASS {
                name = QUOTE(RADIO_CLASS);
                count = 1;
            };
        };
    };
};
