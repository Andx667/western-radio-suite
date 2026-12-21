class CfgAcreComponents {
    class ACRE_BaseAntenna;
    class EGVAR(common,radioBase);

    // Values from the real radio where they are published (docs/research.md): AM voice on UHF
    // channels of its own and on the fixed rescue frequencies.
    class RADIO_CLASS: EGVAR(common,radioBase) {
        name = CSTRING(DisplayName);
        isPackRadio = 0;
        isDeployable = 0;

        // Receiver: no published figures, so those of ACRE2's AN/PRC-152 (a handheld that covers
        // the same band)
        sinadRating = -118;
        sensitivityMin = -118;
        sensitivityMax = -50;

        connectors[] = {
            {"Antenna", CONNECTOR_TNC},
            {"Audio/Data", CONNECTOR_U_283}
        };
        defaultComponents[] = {
            {0, QGVAR(antenna)}
        };

        wrs_dialog = QGVAR(RadioDialog);
        wrs_battery = QGVAR(battery);
        // Battery life in hours while switched on (over 450 h claimed (StrategyPage 2013) for a mostly idle survival radio: the setting's maximum);
        // transmitting drains this many times faster
        wrs_batteryLife = 48;
        wrs_batteryTransmitFactor = 5;
        // Not published: an assumption, see docs/research.md
        wrs_transmitPower = 1000;
        // Six programmed voice channels per preset, 250.000-258.750 MHz over the four presets: clear
        // of the guard frequencies and in the real radio's UHF band
        wrs_presetFrequency = 250;
        wrs_presetChannels = 6;
        // The four fixed ones, the same for every side: UHF guard, the rescue scene frequency, VHF
        // guard and its auxiliary
        wrs_fixedFrequencies[] = {243, 282.8, 121.5, 123.1};
        wrs_modulation = "AM";
        wrs_frequencyMin = 121.5;
        wrs_frequencyMax = 300;
        wrs_enterKey = "ENTER";
        // The battery's frames (common's changeBattery)
        wrs_knobImages = QPATHTOF(data\ui\knobs\%1_%2_ca.paa);
        // The radio has no number keys, so the pages that need them are left out: its channels are
        // loaded before the mission on the real radio too. AM has no tone squelch anyway. No antenna
        // page either: it only has its own.
        wrs_menuPages[] = {"home", "audio", "battery", "link"};
    };

    // The radio's flexible strap antenna, fixed. Gain: the AN/PRC-152's whip, ACRE2's nearest
    // handheld antenna with data for 121-300 MHz. It isn't added to ACRE2's ground spike antenna, a
    // 30-108 MHz one, or to other mods' SATCOM antennas: the real radio has only data by satellite.
    class GVAR(antenna): ACRE_BaseAntenna {
        name = CSTRING(Antenna_DisplayName);
        shortName = "AN/PRQ-7";
        connector = CONNECTOR_TNC;
        height = 0.5;
        binaryGainFile = "\idi\acre\addons\sys_antenna\binary\Thales_100cm_Whip_gain.aba";
        compatibleRadios[] = {QUOTE(RADIO_CLASS)};
    };
};
