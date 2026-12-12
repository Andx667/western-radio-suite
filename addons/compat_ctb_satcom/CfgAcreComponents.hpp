class CfgAcreComponents {
    class ACRE_643CM_VHF_TNC;

    // The mod's SATCOM antenna is an ACRE2 ground spike antenna, so it takes the radios like
    // ACRE2's own (TNC, like their antenna connectors). It sets its own compatibleRadios[], so it
    // doesn't get them from ACRE2's mast antenna. See common's README, antennas.
    class CTB_SATCOM_UHF_TNC: ACRE_643CM_VHF_TNC {
        compatibleRadios[] += {"ACRE_WRS_PRC119F", "ACRE_WRS_PRC150", "ACRE_WRS_PRC2080", "ACRE_WRS_PRQ7", "ACRE_WRS_SEM35"};
    };
};
