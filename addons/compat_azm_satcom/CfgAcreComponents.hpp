class CfgAcreComponents {
    class ACRE_BaseAntenna;

    // The mod's SatCom is an ACRE2 ground spike antenna, so it takes the radios like ACRE2's own
    // (TNC, like their antenna connectors). See common's README, antennas.
    class ACRE_GEN_km_VHF_TNC: ACRE_BaseAntenna {
        compatibleRadios[] += {"ACRE_WRS_PRC119F", "ACRE_WRS_PRC150", "ACRE_WRS_PRC2080", "ACRE_WRS_PRQ7", "ACRE_WRS_SEM35"};
    };
};
