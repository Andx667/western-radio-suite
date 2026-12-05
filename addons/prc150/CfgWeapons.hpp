class CfgWeapons {
    class CBA_MiscItem_ItemInfo;
    class ACRE_BaseRadio;

    // ACRE2 radio. The matching CfgAcreComponents class has the same name.
    class RADIO_CLASS: ACRE_BaseRadio {
        author = AUTHOR;
        scope = 2;
        scopeCurator = 2;
        displayName = CSTRING(DisplayName);
        useActionTitle = CSTRING(DisplayName);
        descriptionShort = CSTRING(DescriptionShort);
        model = QPATHTOF(data\wrs_prc150.p3d);
        picture = QPATHTOF(data\ui\wrs_prc150_ca.paa);
        // ACE3 arsenal stats, shown by ACRE2's ace_interact: band in Hz (as in
        // CfgAcreComponents.hpp), power in mW, range as text like ACRE2's own radios (between
        // its 5 W AN/PRC-152 and 20 W AN/PRC-117F)
        acre_arsenalStats_frequencyMin = 20e6;
        acre_arsenalStats_frequencyMax = 59.975e6;
        acre_arsenalStats_transmitPower = 10000;
        acre_arsenalStats_effectiveRange = "10-15km (5-10km)";
        acre_arsenalStats_externalSpeaker = 1;
        class ItemInfo: CBA_MiscItem_ItemInfo {
            // As ACRE2's AN/PRC-117F; backpack only, like it
            mass = 120;
            allowedSlots[] = {901};
            scope = 0;
        };
        class Library {
            libTextDesc = CSTRING(DisplayName);
        };
    };

    WRS_RADIO_IDS(ACRE_WRS_PRC150)
};
