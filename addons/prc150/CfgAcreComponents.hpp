class CfgAcreComponents {
    class ACRE_BaseAntenna;
    class EGVAR(common,radioBase);
    class EGVAR(common,rackBase);

    // Values from the real radio where ACRE2 has a parameter for them (docs/research.md): its VHF
    // FM part (20-60 MHz) at 10 W, from 30 MHz: ACRE2's antenna gain files (sys_antenna's binary
    // folder) all start at 30 MHz and its extension gives -1000 dB below, so nothing lower is
    // heard. The HF part (1.6-30 MHz) is left out for that reason and because ACRE2 has no skywave.
    class RADIO_CLASS: EGVAR(common,radioBase) {
        name = CSTRING(DisplayName);
        isPackRadio = 1;
        isDeployable = 0;

        // Receiver: no published figures, so those of ACRE2's AN/PRC-117F (Harris, same family)
        sinadRating = -118;
        sensitivityMin = -118;
        sensitivityMax = -50;

        connectors[] = {
            {"Antenna", CONNECTOR_TNC},
            {"Audio/Data", CONNECTOR_U_283},
            {"Vehicle", CONNECTOR_WRS_RACK}
        };
        // ACRE2's 1.23 m Harris VHF whip, the AN/PRC-117F's
        defaultComponents[] = {
            {0, "ACRE_123CM_VHF_TNC"}
        };

        wrs_dialog = QGVAR(RadioDialog);
        wrs_battery = QGVAR(battery);
        // Battery life in hours while switched on (BB-2590/U: 16-20 h in an Army battery comparison; no published PRC-150 figure);
        // transmitting drains this many times faster
        wrs_batteryLife = 18;
        wrs_batteryTransmitFactor = 5;
        wrs_knobImages = QPATHTOF(data\ui\knobs\%1_%2_ca.paa);
        wrs_transmitPower = 10000;
        wrs_frequencyMin = 30;
        wrs_frequencyMax = 59.975;
    };

    // The station's rack, also for vehicles, with ACRE2's vehicle whip (as on its VRC-110): the
    // mounted radio transmits through it, with the RF-5833H vehicle amplifier's 60 W (its VHF
    // figure, 30-60 MHz; 150 W is HF only)
    class RACK_CLASS: EGVAR(common,rackBase) {
        name = CSTRING(Rack_DisplayName);
        connectors[] = {
            {"Antenna", CONNECTOR_BNC},
            {"Radio", CONNECTOR_WRS_RACK}
        };
        defaultComponents[] = {
            {0, "ACRE_270CM_VEH_BNC"}
        };
        wrs_radios[] = {QUOTE(RADIO_CLASS)};
        wrs_transmitPower = 60000;
    };

    // ACRE2's ground spike antenna (VHF30108, with or without mast) takes the radio, as it takes
    // ACRE2's AN/PRC-117F: both are TNC like its antenna connector
    class ACRE_243CM_VHF_TNC: ACRE_BaseAntenna {
        compatibleRadios[] += {QUOTE(RADIO_CLASS)};
    };
    class ACRE_643CM_VHF_TNC: ACRE_BaseAntenna {
        compatibleRadios[] += {QUOTE(RADIO_CLASS)};
    };
};
