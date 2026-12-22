#include "gui_layout.hpp"

class RscPicture;
class EGVAR(common,LcdText);
class EGVAR(common,KeyArea);
class EGVAR(common,KeyPressed);
class EGVAR(common,Knob);
class EGVAR(common,RadioDialog);

// The top panel is about twice as wide as deep, so the picture box isn't common's square BOX:
// 85 % of the screen height, or less where twice that wouldn't fit the screen width.
// pixelW / pixelH keeps the ratio on every aspect ratio.
#define WIDE_BOX_H ((0.85 * safeZoneH) min (0.95 * safeZoneW * pixelH / pixelW / 2))
#define WIDE_BOX_W (WIDE_BOX_H * 2 * pixelW / pixelH)
#define WIDE_BOX_X (0.5 - WIDE_BOX_W / 2)
#define WIDE_BOX_Y (0.5 - WIDE_BOX_H / 2)

// Positions come from gui_layout.hpp (fractions of the picture box, see common's
// script_radio.hpp). The region names are written out: the preprocessor doesn't expand
// pasted macro names.
#define LCD_BOX_X WIDE_BOX_X
#define LCD_BOX_Y WIDE_BOX_Y
#define LCD_BOX_W WIDE_BOX_W
#define LCD_BOX_H WIDE_BOX_H
#define LCD_DISPLAY_X GUI_DISPLAY_X
#define LCD_DISPLAY_Y GUI_DISPLAY_Y
#define LCD_DISPLAY_H GUI_DISPLAY_H
#define LCD_DISPLAY_W GUI_DISPLAY_W

// A control over a region of the picture, given as its four GUI_* values: a pasted name
// (GUI_##name##_X) is left unexpanded in the config, and the control then has no position
#define REGION(rx,ry,rw,rh) \
    x = QUOTE(WIDE_BOX_X + rx * WIDE_BOX_W); \
    y = QUOTE(WIDE_BOX_Y + ry * WIDE_BOX_H); \
    w = QUOTE(rw * WIDE_BOX_W); \
    h = QUOTE(rh * WIDE_BOX_H)

// Backlit LCD: dark text on green
class GVAR(LcdText): EGVAR(common,LcdText) {
    colorText[] = {0.05, 0.08, 0.1, 1};
};

class GVAR(RadioDialog): EGVAR(common,RadioDialog) {
    wrs_keys[] = GUI_KEYS;
    // The keypad handset stands next to the top panel, as on the real radio, where menus and
    // programming are on the handset. Its FUNCTION key opens the menu and steps through its pages,
    // the number keys type, CLR deletes the last digit and # sets (the handset has no enter key).
    // Its arrows and the panel's CHAN keys step the channel on the home page and turn the menu
    // pages; its volume keys turn the volume like the knob. SEC and HOP (encryption and frequency
    // hopping, on panel and handset), LOCK, SELCALL and * have no counterpart in ACRE2. See
    // common's menuKey.
    wrs_keyActions[] = {
        {"up", "up", ""}, {"down", "down", ""},
        {"clr", "clear", ""},
        {"1", "", "1"}, {"2", "", "2"}, {"3", "", "3"},
        {"4", "", "4"}, {"5", "", "5"}, {"6", "", "6"},
        {"7", "", "7"}, {"8", "", "8"}, {"9", "", "9"},
        {"0", "", "0"}, {"hash", "enter", ""},
        {"hup", "up", ""}, {"volup", "volumeUp", ""},
        {"hdown", "down", ""}, {"function", "menu", ""}, {"voldown", "volumeDown", ""}
    };
    // The battery doesn't show in the window: its button puts the fullest spare in
    wrs_batteryButton = "swap";
    class controlsBackground {
        class Radio: RscPicture {
            idc = -1;
            text = QPATHTOF(data\ui\wrs_prc2080_gui_ca.paa);
            x = QUOTE(WIDE_BOX_X);
            y = QUOTE(WIDE_BOX_Y);
            w = QUOTE(WIDE_BOX_W);
            h = QUOTE(WIDE_BOX_H);
        };
    };

    class controls {
        // The display while the radio is on, one per layout (renderGui shows a control only on
        // its own wrs_page)
        class Screen: GVAR(LcdText) {
            colorBackground[] = {0.5, 0.66, 0.5, 1};
            LCD_POS(0,0,1,1);
        };
        class MenuScreen: Screen {wrs_page = "menu";};

        // Home page, two lines: channel, power and mode (always plain text: ACRE2 has no
        // encryption), then the frequency and receive/transmit
        class LcdChannel: GVAR(LcdText) {LCD_POS(0.04,0.08,0.3,0.4); wrs_field = "channel2";};
        class LcdPower: GVAR(LcdText) {LCD_POS(0.36,0.08,0.3,0.4); style = 2; wrs_field = "power";};
        class LcdComsec: GVAR(LcdText) {LCD_POS(0.68,0.08,0.28,0.4); style = 1; text = "PT";};
        class LcdFrequency: GVAR(LcdText) {LCD_POS(0.04,0.52,0.64,0.4); wrs_field = "frequency";};
        class LcdRxTx: GVAR(LcdText) {LCD_POS(0.68,0.52,0.28,0.4); style = 1; wrs_field = "rxtx";};

        // Menu pages: title and page number, two lines and a hint
        class MenuTitle: GVAR(LcdText) {LCD_POS(0.04,0.02,0.66,0.24); wrs_page = "menu"; wrs_field = "title";};
        class MenuNumber: MenuTitle {LCD_POS(0.7,0.02,0.26,0.24); style = 1; wrs_field = "number";};
        class MenuLine1: MenuTitle {LCD_POS(0.04,0.26,0.92,0.24); wrs_field = "line1";};
        class MenuLine2: MenuTitle {LCD_POS(0.04,0.5,0.92,0.24); wrs_field = "line2";};
        class MenuHint: MenuTitle {LCD_POS(0.04,0.74,0.92,0.24); wrs_field = "hint";};

        // Keys: the shade, and the keypad region createKeys puts a button over each key in
        class KeyPressed: EGVAR(common,KeyPressed) {};
        class Keys: EGVAR(common,KeyArea) {
            REGION(GUI_KEYPAD_X,GUI_KEYPAD_Y,GUI_KEYPAD_W,GUI_KEYPAD_H);
        };

        // Volume knob, off at zero: picture (set by renderGui) under its invisible button
        class VolumePicture: RscPicture {
            idc = IDC_VOLUME_PICTURE;
            text = QPATHTOF(data\ui\knobs\volume_4_ca.paa);
            REGION(GUI_VOLUME_X,GUI_VOLUME_Y,GUI_VOLUME_W,GUI_VOLUME_H);
        };
        class VolumeKnob: EGVAR(common,Knob) {
            idc = IDC_VOLUME;
            REGION(GUI_VOLUME_X,GUI_VOLUME_Y,GUI_VOLUME_W,GUI_VOLUME_H);
            onMouseButtonUp = QUOTE([ARR_2('volume',_this select 1)] call EFUNC(common,onKnob));
        };

        // The panel's bottom edge between the lower screws: puts the fullest spare battery in
        // (common's onBattery)
        class BatteryButton: EGVAR(common,Knob) {
            idc = IDC_BATTERY;
            x = QUOTE(WIDE_BOX_X + 0.17 * WIDE_BOX_W);
            y = QUOTE(WIDE_BOX_Y + 0.76 * WIDE_BOX_H);
            w = QUOTE(0.33 * WIDE_BOX_W);
            h = QUOTE(0.05 * WIDE_BOX_H);
            onMouseButtonUp = QUOTE(_this call EFUNC(common,onBattery));
        };
    };
};

#undef REGION
#undef WIDE_BOX_X
#undef WIDE_BOX_Y
#undef WIDE_BOX_W
#undef WIDE_BOX_H
#undef LCD_BOX_X
#undef LCD_BOX_Y
#undef LCD_BOX_W
#undef LCD_BOX_H
#undef LCD_DISPLAY_X
#undef LCD_DISPLAY_Y
#undef LCD_DISPLAY_W
#undef LCD_DISPLAY_H
