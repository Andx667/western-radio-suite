class CfgAcreComponents {
    class ACRE_BaseAntenna;
    class EGVAR(common,radioBase);
    class EGVAR(common,rackBase);

    // Values from the real radio where ACRE2 has a parameter for them (docs/research.md):
    // 30-87.975 MHz, 5 W.
    class RADIO_CLASS: EGVAR(common,radioBase) {
        name = CSTRING(DisplayName);
        isPackRadio = 1;
        isDeployable = 0;

        // Receiver: no published figures, so those of ACRE2's AN/PRC-117F (a VHF manpack of the
        // same army and generation)
        sinadRating = -118;
        sensitivityMin = -118;
        sensitivityMax = -50;

        connectors[] = {
            {"Antenna", CONNECTOR_TNC},
            {"Audio/Data", CONNECTOR_U_283},
            {"Vehicle", CONNECTOR_WRS_RACK}
        };
        // ACRE2's 1.23 m VHF whip, the AN/PRC-117F's; the real radio's whips are of that size
        defaultComponents[] = {
            {0, "ACRE_123CM_VHF_TNC"}
        };

        wrs_dialog = QGVAR(RadioDialog);
        wrs_knobImages = QPATHTOF(data\ui\knobs\%1_%2_ca.paa);
        wrs_transmitPower = 5000;
        wrs_frequencyMin = 30;
        wrs_frequencyMax = 87.975;
        // The function switch (FCTN) is the volume knob's control: off or on (SQ ON). The volume
        // is set on the menu's VOLUME page, as on the ASIP
        wrs_powerSwitch = 1;
        wrs_menuPages[] = {"home", "channel", "frequency", "tone", "volume", "audio", "antenna", "link"};
        wrs_enterKey = "STO";
    };

    // The rack of its station, also for vehicles. The mounted radio keeps its own whip, as ACRE2's
    // radios do in its racks: ACRE2 attaches a rack's antennas only from the vehicle's AcreRacks
    // entry or acre_api_fnc_addRackToVehicle's components, not from defaultComponents[] here, and
    // finds a mounted radio's antenna through the rack
    class RACK_CLASS: EGVAR(common,rackBase) {
        name = CSTRING(Rack_DisplayName);
        connectors[] = {
            {"Antenna", CONNECTOR_TNC},
            {"Radio", CONNECTOR_WRS_RACK}
        };
        wrs_radios[] = {QUOTE(RADIO_CLASS)};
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
