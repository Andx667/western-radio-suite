class CfgVehicles {
    class Item_Base_F;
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

    // ACRE2 creates one of these per rack in play, as for its own racks
    // ACRE2's Racks menu shows "<rack name> (<this displayName>)", e.g. "Left dock (PRC-2080+ Dock)"
    class RACK_CLASS: ACRE_BaseRack {
        displayName = CSTRING(Rack_DisplayName);
    };
    WRS_RADIO_IDS(ACRE_WRS_PRC2080_RACK)

    // A twin vehicle dock on the ground with two empty racks that players use from outside (ACE
    // interaction, Racks) within ACRE2's 10 m: they mount their own PRC-2080+ and take it out again.
    // The model shows a radio in each dock bay while its rack holds one (wrs_emptySource, common's
    // fnc_rackShowRadio).
    class GVAR(station): EGVAR(common,stationBase) {
        scope = 2;
        scopeCurator = 2;
        displayName = CSTRING(Station_DisplayName);
        model = QPATHTOF(data\wrs_prc2080_station.p3d);
        class AnimationSources {
            // 1 while the rack is empty, hiding the radio (model.cfg)
            class radio_1_empty {
                source = "user";
                animPeriod = 0.01;
                initPhase = 1;
            };
            // Its own, so it stays empty in the variant that fills only the left dock
            class radio_2_empty: radio_1_empty {
                initPhase = 1;
            };
        };
        class AcreRacks {
            // Left and right seen from the front
            class Rack_1 {
                displayName = CSTRING(Station_Rack1);
                // ACRE2 warns in the RPT about short names over 5 characters; common's
                // fnc_rackShowRadio finds the entry by it, so the two differ
                shortName = "2080L";
                componentName = QUOTE(RACK_CLASS);
                allowedPositions[] = {"external"};
                mountedRadio = "";
                isRadioRemovable = 1;
                intercom[] = {};
                wrs_emptySource = "radio_1_empty";
            };
            class Rack_2: Rack_1 {
                displayName = CSTRING(Station_Rack2);
                shortName = "2080R";
                // Its own, so it stays empty in the variant that fills only Rack_1
                mountedRadio = "";
                wrs_emptySource = "radio_2_empty";
            };
        };
    };

    // The dock with a radio in the left dock, and with both: the radios start mounted and shown, and
    // stay removable
    class GVAR(station_1radio): GVAR(station) {
        displayName = CSTRING(Station_1Radio_DisplayName);
        class AnimationSources: AnimationSources {
            class radio_1_empty: radio_1_empty {
                initPhase = 0;
            };
        };
        class AcreRacks: AcreRacks {
            class Rack_1: Rack_1 {
                mountedRadio = QUOTE(RADIO_CLASS);
            };
        };
    };
    class GVAR(station_2radios): GVAR(station_1radio) {
        displayName = CSTRING(Station_2Radios_DisplayName);
        class AnimationSources: AnimationSources {
            class radio_2_empty: radio_2_empty {
                initPhase = 0;
            };
        };
        class AcreRacks: AcreRacks {
            class Rack_2: Rack_2 {
                mountedRadio = QUOTE(RADIO_CLASS);
            };
        };
    };
};
