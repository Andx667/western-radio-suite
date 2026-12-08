class CfgVehicles {
    class Item_Base_F;
    class Bag_Base;
    class ACRE_BaseRack;
    class EGVAR(common,stationBase);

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

    // ACRE2 creates one of these per rack in play, as for its own racks
    // ACRE2's Racks menu shows "<rack name> (<this displayName>)", e.g. "Dash (AN/VRC-103)"
    class RACK_CLASS: ACRE_BaseRack {
        displayName = CSTRING(Rack_DisplayName);
    };
    WRS_RADIO_IDS(ACRE_WRS_SEM35_RACK)

    // The radio standing on the ground, panel up, in a rack that players use from outside (ACE
    // interaction, Racks) within ACRE2's 10 m. The radio's own model already stands panel up, so
    // the station uses it as it is.
    class GVAR(station): EGVAR(common,stationBase) {
        scope = 2;
        scopeCurator = 2;
        displayName = CSTRING(Station_DisplayName);
        model = QPATHTOF(data\wrs_sem35.p3d);
        class AcreRacks {
            class Rack_1 {
                displayName = CSTRING(DisplayName);
                // ACRE2 warns in the RPT about short names over 5 characters
                shortName = "SEM35";
                componentName = QUOTE(RACK_CLASS);
                allowedPositions[] = {"external"};
                mountedRadio = QUOTE(RADIO_CLASS);
                isRadioRemovable = 0;
                intercom[] = {};
            };
        };
    };
};
