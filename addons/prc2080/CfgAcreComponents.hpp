class CfgAcreComponents {
    class ACRE_BaseAntenna;
    class EGVAR(common,radioBase);
    class EGVAR(common,rackBase);

    // Values from the real radio where ACRE2 has a parameter for them (docs/research.md):
    // 30.2-87.775 MHz, 5 W (the handheld).
    class RADIO_CLASS: EGVAR(common,radioBase) {
        name = CSTRING(DisplayName);
        isPackRadio = 0;
        isDeployable = 0;

        // Receiver: no published figures, so those of ACRE2's AN/PRC-152 (a VHF handheld)
        sinadRating = -118;
        sensitivityMin = -118;
        sensitivityMax = -50;

        connectors[] = {
            {"Antenna", CONNECTOR_TNC},
            {"Audio/Data", CONNECTOR_U_283},
            {"Vehicle", CONNECTOR_WRS_RACK}
        };
        // ACRE2's 1 m VHF whip, the AN/PRC-152's
        defaultComponents[] = {
            {0, "ACRE_100CM_VHF_TNC"}
        };

        wrs_dialog = QGVAR(RadioDialog);
        wrs_battery = QGVAR(battery);
        // Battery life in hours while switched on (not published: an estimate, see docs/research.md);
        // transmitting drains this many times faster
        wrs_batteryLife = 12;
        wrs_batteryTransmitFactor = 5;
        wrs_knobImages = QPATHTOF(data\ui\knobs\%1_%2_ca.paa);
        wrs_transmitPower = 5000;
        wrs_frequencyMin = 30.2;
        wrs_frequencyMax = 87.775;
        // The knob on the top panel: volume, all the way down is off
        wrs_volumeIsPower = 1;
        // The keypad handset has no enter key; # sets (see RscRadioDialog.hpp)
        wrs_enterKey = "#";
    };

    // The vehicle dock (the real PRC-2082+ mobile package's docking station and 50 W amplifier), for
    // the station and for vehicles, with ACRE2's vehicle whip like the other WRS racks: the mounted
    // radio transmits through it, with the amplifier's 50 W.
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
        wrs_transmitPower = 50000;
    };

    // ACRE2's ground spike antenna (VHF30108, with or without mast) takes the radio, like ACRE2's
    // AN/PRC-152: both are TNC like its antenna connector
    class ACRE_243CM_VHF_TNC: ACRE_BaseAntenna {
        compatibleRadios[] += {QUOTE(RADIO_CLASS)};
    };
    class ACRE_643CM_VHF_TNC: ACRE_BaseAntenna {
        compatibleRadios[] += {QUOTE(RADIO_CLASS)};
    };
};
