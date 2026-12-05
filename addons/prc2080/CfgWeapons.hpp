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
        model = QPATHTOF(data\wrs_prc2080.p3d);
        picture = QPATHTOF(data\ui\wrs_prc2080_ca.paa);
        // ACE3 arsenal stats, shown by ACRE2's ace_interact: band in Hz (as in
        // CfgAcreComponents.hpp), power in mW, range as text like ACRE2's own radios (that of
        // its 5 W AN/PRC-152)
        acre_arsenalStats_frequencyMin = 30.2e6;
        acre_arsenalStats_frequencyMax = 87.775e6;
        acre_arsenalStats_transmitPower = 5000;
        acre_arsenalStats_effectiveRange = "5-7km (3-5km)";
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

    WRS_RADIO_IDS(ACRE_WRS_PRC2080)
};
