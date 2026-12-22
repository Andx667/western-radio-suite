class CfgAcreComponents {
    class ACRE_BaseAntenna;
    class EGVAR(common,radioBase);
    class EGVAR(common,rackBase);

    // Values from the real radio where ACRE2 has a parameter for them (docs/research.md):
    // 30-69.95 MHz, 1 W. The real band starts at 26 MHz, but ACRE2's antenna gain files all start
    // at 30 MHz, so nothing lower would be heard.
    class RADIO_CLASS: EGVAR(common,radioBase) {
        name = CSTRING(DisplayName);
        isPackRadio = 1;
        isDeployable = 0;

        // Receiver: no published figures, so those of ACRE2's AN/PRC-77 (the US VHF manpack of the
        // same era)
        sinadRating = -118;
        sensitivityMin = -118;
        sensitivityMax = -50;
        // ACRE2's AN/PRC-77 starts with its squelch on, opening at -113 dBm
        wrs_squelch = 5;

        connectors[] = {
            {"Antenna", CONNECTOR_BNC},
            {"Audio/Data", CONNECTOR_U_283},
            {"Vehicle", CONNECTOR_WRS_RACK}
        };
        defaultComponents[] = {
            {0, QGVAR(antenna)}
        };

        wrs_dialog = QGVAR(RadioDialog);
        wrs_battery = QGVAR(battery);
        // Battery life in hours while switched on (not published (twelve D cells): an estimate, see docs/research.md);
        // transmitting drains this many times faster
        wrs_batteryLife = 24;
        wrs_batteryTransmitFactor = 5;
        wrs_knobImages = QPATHTOF(data\ui\knobs\%1_%2_ca.paa);
        wrs_transmitPower = 1000;
        wrs_frequencyMin = 30;
        wrs_frequencyMax = 69.95;
        // The knob right of "MHz" steps the digits after the comma by 250 kHz (common's frequency
        // knobs); the real radio's switch has 50 kHz steps
        wrs_frequencyStep = 0.25;
    };

    // The radio's whip, fixed like ACRE2's AN/PRC-77 antenna. Gain: ACRE2's AT-271 fishpole of the
    // AN/PRC-77, ACRE2's nearest VHF manpack whip.
    class GVAR(antenna): ACRE_BaseAntenna {
        name = CSTRING(Antenna_DisplayName);
        shortName = "SEM 35";
        connector = CONNECTOR_BNC;
        height = 1.5;
        binaryGainFile = "\idi\acre\addons\sys_antenna\binary\AT-271_gain.aba";
        compatibleRadios[] = {QUOTE(RADIO_CLASS)};
    };

    // The station's rack, also for vehicles, with ACRE2's vehicle whip like the other WRS racks
    // (the real radio's vehicle installation kit had its own vehicle antenna): the mounted radio
    // transmits through it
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
    };

    // ACRE2's ground spike antenna (VHF30108, with or without mast) takes the radio, as it takes
    // ACRE2's SEM 70, whose antenna connector is BNC too
    class ACRE_243CM_VHF_TNC: ACRE_BaseAntenna {
        compatibleRadios[] += {QUOTE(RADIO_CLASS)};
    };
    class ACRE_643CM_VHF_TNC: ACRE_BaseAntenna {
        compatibleRadios[] += {QUOTE(RADIO_CLASS)};
    };
};
