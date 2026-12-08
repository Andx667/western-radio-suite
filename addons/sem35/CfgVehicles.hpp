class CfgVehicles {
    class Item_Base_F;
    class Bag_Base;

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

    // The backpack the SEM 35 is carried in. Its model shows the radio, but the radio is a separate
    // item that goes inside: the backpack holds the radio and a little more, nothing is in it to
    // begin with.
    class GVAR(backpack): Bag_Base {
        author = AUTHOR;
        scope = 2;
        scopeCurator = 2;
        displayName = CSTRING(Backpack_DisplayName);
        descriptionShort = CSTRING(Backpack_DescriptionShort);
        picture = QPATHTOF(data\ui\wrs_sem35_backpack_ca.paa);
        model = QPATHTOF(data\wrs_sem35_backpack.p3d);
        editorCategory = "EdCat_Equipment";
        editorSubcategory = "EdSubcat_Backpacks";
        // The radio (120, as ACRE2's AN/PRC-77) and its accessories
        maximumLoad = 160;
        mass = 20;
    };
};
