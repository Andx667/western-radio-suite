// Shared by the radio addons (config) and the common functions.

// ACRE2 component connector types (CfgAcreComponents connectors[])
#define CONNECTOR_TNC 1
#define CONNECTOR_BNC 2
#define CONNECTOR_U_283 3
// Our own type for the radio-to-rack connection. ACRE2 only connects matching types, so our
// radios and racks never mix with ACRE2's (whose types go up to 10) or the other radio mods'
// (M3TR Radio Suite 100, Russian Radio Suite 101, ER-315 Radio 102).
#define CONNECTOR_WRS_RACK 103
// Connector indexes: the rack's "Radio" connector and the radio's "Vehicle" connector
#define RACK_CONNECTOR_RADIO 1
#define RADIO_CONNECTOR_RACK 2

// Every radio dialog uses the same IDD and IDCs, so one set of functions drives them all.

#define IDD_RADIO 17300
#define IDC_CHANNEL 201
#define IDC_VOLUME 202
// A power switch of its own, for radios that also have a volume control (AN/PRC-150(C))
#define IDC_POWER 203
// Knob pictures, drawn under the buttons above
#define IDC_CHANNEL_PICTURE 301
#define IDC_VOLUME_PICTURE 302
#define IDC_POWER_PICTURE 303
// Frequency knobs, for radios tuned by knobs (SEM 35): whole MHz and the steps after the comma
// (wrs_frequencyStep)
#define IDC_FREQUENCY_MHZ 205
#define IDC_FREQUENCY_STEP 206
#define IDC_FREQUENCY_MHZ_PICTURE 305
#define IDC_FREQUENCY_STEP_PICTURE 306
// Invisible button over the keypad that finds the clicked key (wrs_keys[] of the dialog), and
// the shade that briefly darkens a pressed key
#define IDC_KEYS 204
#define IDC_KEY_PRESSED 304
// Invisible button for the battery (onBattery): take it out or put one in, see wrs_batteryButton
#define IDC_BATTERY 207
// Battery picture, for a battery that shows in the window (AN/PRQ-7): its frames slide the battery
// off when it is swapped (changeBattery)
#define IDC_BATTERY_PICTURE 307

// LCD controls are placed in fractions of the display region. A dialog defines LCD_BOX_X/Y/W/H
// (its picture box) and LCD_DISPLAY_X/Y/W/H (the display region from its gui_layout.hpp) and
// then places each control with LCD_POS(x, y, w, h); the text fills the control's height.
#define LCD_POS(fx,fy,fw,fh) \
    x = QUOTE(LCD_BOX_X + (LCD_DISPLAY_X + fx * LCD_DISPLAY_W) * LCD_BOX_W); \
    y = QUOTE(LCD_BOX_Y + (LCD_DISPLAY_Y + fy * LCD_DISPLAY_H) * LCD_BOX_H); \
    w = QUOTE(fw * LCD_DISPLAY_W * LCD_BOX_W); \
    h = QUOTE(fh * LCD_DISPLAY_H * LCD_BOX_H); \
    sizeEx = QUOTE(fh * LCD_DISPLAY_H * LCD_BOX_H)

// The radio picture is a square box, 85 % of the screen height, centred. pixelW / pixelH keeps
// it square on every aspect ratio. Regions from a radio's gui_layout.hpp are fractions of it.
#define BOX_H (0.85 * safeZoneH)
#define BOX_W (BOX_H * pixelW / pixelH)
#define BOX_X (0.5 - BOX_W / 2)
#define BOX_Y (0.5 - BOX_H / 2)
