#define COMPONENT common
#define COMPONENT_BEAUTIFIED Common
#include "\z\wrs\addons\main\script_mod.hpp"
#include "\z\wrs\addons\main\script_macros.hpp"
#include "script_radio.hpp"

// Channel plan shared by the VHF FM radios, so they are in the same net by default: 8
// channels per preset, 0.25 MHz apart. The four presets are 2.5 MHz apart so they don't share
// frequencies: default 36.000-37.750, default2 38.500-40.250, default3 41.000-42.750, default4
// 43.500-45.250. All of it lies in every radio's real band (the narrowest is the R-105D's,
// 36-46.1 MHz). A radio for another band sets its own (wrs_presetFrequency, wrs_presetChannels,
// wrs_fixedFrequencies[] and wrs_modulation, see CfgAcreComponents.hpp) with the same spacings.
#define CHANNEL_COUNT 8
#define PRESET_BASE_FREQUENCY 36
#define PRESET_SPACING 2.5
#define CHANNEL_SPACING 0.25

// How often (seconds) a player's radios are checked for an empty battery, for the hint
#define BATTERY_CHECK_INTERVAL 10

// Battery swap animation in the radio dialog (changeBattery): seconds per slide off or on, and
// the pause without battery between them
#define BATTERY_SLIDE_TIME 0.6
#define BATTERY_SWAP_PAUSE 0.3

// How often (seconds) the open radio dialog's LCD is updated
#define LCD_REFRESH_INTERVAL 0.25

// The 50 standard CTCSS tones (Hz) the TONE menu page accepts
#define CTCSS_TONES [67, 69.3, 71.9, 74.4, 77, 79.7, 82.5, 85.4, 88.5, 91.5, 94.8, 97.4, 100, 103.5, 107.2, 110.9, 114.8, 118.8, 123, 127.3, 131.8, 136.5, 141.3, 146.2, 151.4, 156.7, 159.8, 162.2, 165.5, 167.9, 171.3, 173.8, 177.3, 179.9, 183.5, 186.2, 189.9, 192.8, 196.6, 199.5, 203.5, 206.5, 210.7, 218.1, 225.7, 229.1, 233.6, 241.8, 250.3, 254.1]

// Volume knob step; five steps from off to full
#define VOLUME_STEP 0.2
// Seconds the home screen shows the volume level (VOL 1-5) after a change
#define VOLUME_SHOWN_TIME 2
