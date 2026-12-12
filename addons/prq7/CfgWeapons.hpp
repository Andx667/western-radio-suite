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
        model = QPATHTOF(data\wrs_prq7.p3d);
        picture = QPATHTOF(data\ui\wrs_prq7_ca.paa);
        // ACE3 arsenal stats, shown by ACRE2's ace_interact: band in Hz (as in
        // CfgAcreComponents.hpp), power in mW, range as text like ACRE2's own radios (that of the
        // SEM 35, 1 W too)
        acre_arsenalStats_frequencyMin = 121.5e6;
        acre_arsenalStats_frequencyMax = 300e6;
        acre_arsenalStats_transmitPower = 1000;
        acre_arsenalStats_effectiveRange = "2-3km (1-2km)";
        acre_arsenalStats_externalSpeaker = 1;
        class ItemInfo: CBA_MiscItem_ItemInfo {
            // As ACRE2's handhelds
            mass = 8;
            scope = 0;
        };
        class Library {
            libTextDesc = CSTRING(DisplayName);
        };
    };

    WRS_RADIO_IDS(ACRE_WRS_PRQ7)
};
