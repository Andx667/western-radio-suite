class CfgAcreComponents {
    class ACRE_BaseRadio;

    // Intermediate class so Interfaces below can inherit ACRE_BaseRadio's fallback entries
    class GVAR(radioBase0): ACRE_BaseRadio {
        class Interfaces;
    };

    // Base of every WRS radio: wires ACRE2's interfaces to the common functions. A radio
    // inherits this and sets its name, receiver, connectors, default antenna and:
    //   wrs_dialog          - its dialog class (see RscRadioDialog.hpp)
    //   wrs_transmitPower   - transmit power in mW, for its presets
    //   wrs_squelch         - squelch of its presets in dB above sensitivityMin (default 0):
    //                          weaker signals aren't heard
    //   wrs_presetFrequency - first channel's frequency in its first preset, in MHz (default: the
    //                          channel plan all VHF FM radios share, see script_component.hpp)
    //   wrs_presetChannels  - how many channels each preset has on frequencies of its own
    //   wrs_fixedFrequencies[] - channels after those that are the same in every preset, in MHz
    //                          (default: none), e.g. the guard frequencies
    //   wrs_modulation      - "FM" (default) or "AM": ACRE2 only connects radios with the same
    //   wrs_frequencyMin/Max - its band in MHz, for frequencies entered on the FREQ menu page
    //   wrs_volumeIsPower   - 1 if turning the volume to zero switches the radio off
    //   wrs_powerSwitch     - 1 if the volume knob is a power switch instead: a click switches
    //                          the radio on or off, the volume stays as it is
    //   wrs_enterKey        - the name of its enter key, for the menu pages' hints
    //   wrs_battery         - its battery item (CfgMagazines, count = 100: the charge in percent),
    //                          "" for a radio without (default), which ignores batteries
    //   wrs_batteryLife     - hours a full battery lasts switched on (default for its setting)
    //   wrs_batteryTransmitFactor - how many times faster transmitting drains the battery
    //   wrs_menuPages[]     - its menu pages in order, "home" first (see XEH_preInit), for
    //                          radios whose keys can't use every page; "volume" (not in the
    //                          default) for radios without a volume control of their own
    class GVAR(radioBase): GVAR(radioBase0) {
        isAcre = 1;
        wrs_isRadio = 1;
        wrs_dialog = "";
        wrs_transmitPower = 5000;
        wrs_presetFrequency = PRESET_BASE_FREQUENCY;
        wrs_presetChannels = CHANNEL_COUNT;
        wrs_fixedFrequencies[] = {};
        wrs_modulation = "FM";
        wrs_frequencyMin = 30;
        wrs_frequencyMax = 512;
        wrs_volumeIsPower = 0;
        wrs_powerSwitch = 0;
        wrs_enterKey = "ENT";
        wrs_battery = "";
        wrs_batteryLife = 12;
        wrs_batteryTransmitFactor = 5;
        wrs_menuPages[] = {"home", "channel", "frequency", "tone", "audio", "antenna", "battery", "link"};
        wrs_knobImages = "";

        class InterfaceClasses {
            CfgAcreDataInterface = "DefaultRadioInterface";
            CfgAcreInteractInterface = "DefaultRadioInterface";
            CfgAcreTransmissionInterface = "DefaultRadioInterface";
            CfgAcrePhysicalInterface = "DefaultRadioInterface";
        };

        class Interfaces: Interfaces {
            class CfgAcreDataInterface {
                initializeComponent = QFUNC(initializeRadio);

                getState = QFUNC(getState);
                setState = QFUNC(setState);
                setStateCritical = QFUNC(setState);
                getStates = QFUNC(getStates);

                getVolume = QFUNC(getVolume);
                setVolume = QFUNC(setVolume);
                getSpatial = QFUNC(getSpatial);
                setSpatial = QFUNC(setSpatial);
                getOnOffState = QFUNC(getOnOffState);
                setOnOffState = QFUNC(setOnOffState);

                getCurrentChannel = QFUNC(getCurrentChannel);
                setCurrentChannel = QFUNC(setCurrentChannel);
                getChannelData = QFUNC(getChannelData);
                getCurrentChannelData = QFUNC(getCurrentChannelData);
                setChannelData = QFUNC(setChannelData);

                getChannelDescription = QFUNC(getChannelDescription);
                getListInfo = QFUNC(getChannelDescription);

                isExternalAudio = QFUNC(isExternalAudio);
                getExternalAudioPosition = QFUNC(getExternalAudioPosition);
            };

            class CfgAcrePhysicalInterface {
                getExternalAudioPosition = QFUNC(getExternalAudioPosition);
            };

            class CfgAcreTransmissionInterface {
                handleBeginTransmission = QFUNC(handleBeginTransmission);
                handleEndTransmission = QFUNC(handleEndTransmission);
                handleSignalData = QFUNC(handleSignalData);
                handleMultipleTransmissions = QFUNC(handleMultipleTransmissions);
                handlePTTDown = QFUNC(handlePTTDown);
                handlePTTUp = QFUNC(handlePTTUp);
            };

            class CfgAcreInteractInterface {
                openGui = QFUNC(openGui);
                closeGui = QFUNC(closeGui);
            };
        };
    };

    class ACRE_BaseRack;

    // Base of every WRS rack, like ACRE2's VRC-64 for its PRC-77. State, initialisation and the
    // antenna are ACRE2's rack functions, as its own racks use them; checking and mounting a radio
    // is ours. A rack inherits this and sets its name, connectors[] ({"Antenna", ...},
    // {"Radio", CONNECTOR_WRS_RACK}), its antenna in defaultComponents[] and:
    //   wrs_radios[]      - the radios it takes (classnames)
    //   wrs_transmitPower - transmit power in mW of a mounted radio (a vehicle amplifier), 0 for
    //                        the radio's own (default)
    class GVAR(rackBase0): ACRE_BaseRack {
        class Interfaces;
    };

    class GVAR(rackBase): GVAR(rackBase0) {
        wrs_radios[] = {};
        wrs_transmitPower = 0;

        class InterfaceClasses {
            CfgAcreDataInterface = "DefaultRackInterface";
            CfgAcreInteractInterface = "DefaultRadioInterface";
            CfgAcreTransmissionInterface = "DefaultRadioInterface";
            CfgAcrePhysicalInterface = "DefaultRadioInterface";
        };

        class Interfaces: Interfaces {
            class CfgAcreDataInterface {
                getState = "acre_sys_rack_fnc_getState";
                setState = "acre_sys_rack_fnc_setState";
                handleComponentMessage = "acre_sys_data_fnc_noApiSystemFunction";

                // ACRE2's initializeRack, with the rack's own defaultComponents[] (its antenna) when
                // the vehicle's rack entry gives none
                initializeComponent = QFUNC(rackInitialize);

                attachComponent = "acre_sys_rack_fnc_attachComponent";
                // ACRE2's rack code detaches the radio itself; an empty entry skips the rack-specific
                // call instead of logging a "not defined" warning on every unmount
                detachComponent = "";
                // Hides the radio on the station's model (AcreRacks wrs_emptySource) and puts it
                // back on its battery
                unmountRadio = QFUNC(rackUnmountRadio);
                mountableRadio = QFUNC(rackMountableRadio);
                mountRadio = QFUNC(rackMountRadio);
            };
        };
    };
};
