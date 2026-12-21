#include "gui_layout.hpp"

class RscPicture;
class EGVAR(common,LcdText);
class EGVAR(common,KeyArea);
class EGVAR(common,KeyPressed);
class EGVAR(common,Knob);
class EGVAR(common,RadioDialog);

// Positions come from gui_layout.hpp (fractions of the picture box, see common's
// script_radio.hpp). The region names are written out: the preprocessor doesn't expand
// pasted macro names.
#define LCD_BOX_X BOX_X
#define LCD_BOX_Y BOX_Y
#define LCD_BOX_W BOX_W
#define LCD_BOX_H BOX_H
#define LCD_DISPLAY_X GUI_DISPLAY_X
#define LCD_DISPLAY_Y GUI_DISPLAY_Y
#define LCD_DISPLAY_H GUI_DISPLAY_H
#define LCD_DISPLAY_W GUI_DISPLAY_W

// Reflective LCD: dark segments on grey-green
class GVAR(LcdText): EGVAR(common,LcdText) {
    colorText[] = {0.08, 0.1, 0.08, 1};
};

class GVAR(RadioDialog): EGVAR(common,RadioDialog) {
    wrs_keys[] = GUI_KEYS;
    // As on the real ASIP: MENU steps through the menu pages and back home, and deletes the last
    // typed digit while something is typed (the key is MENU and CLR); FREQ opens the frequency
    // page, BATT the battery page, STO stores what was typed, the number keys type. The other keys' functions (COMSEC,
    // hopping, GPS, data) aren't in ACRE2. See common's menuKey.
    // The battery box is on the back and doesn't show: its button puts the fullest spare in
    wrs_batteryButton = "swap";
    wrs_keyActions[] = {
        {"1", "", "1"}, {"2", "", "2"}, {"3", "", "3"}, {"freq", "frequency", ""},
        {"4", "", "4"}, {"5", "", "5"}, {"6", "", "6"}, {"erf", "", ""},
        {"7", "", "7"}, {"8", "", "8"}, {"9", "", "9"}, {"time", "", ""},
        {"menu", "menuClear", ""}, {"0", "", "0"}, {"sto", "enter", ""}, {"batt", "battery", ""}
    };
    class controlsBackground {
        class Radio: RscPicture {
            idc = -1;
            text = QPATHTOF(data\ui\wrs_prc119f_gui_ca.paa);
            x = QUOTE(BOX_X);
            y = QUOTE(BOX_Y);
            w = QUOTE(BOX_W);
            h = QUOTE(BOX_H);
        };
    };

    class controls {
        // The display while the radio is on, one per layout (renderGui shows a control only on
        // its own wrs_page)
        class Screen: GVAR(LcdText) {
            colorBackground[] = {0.52, 0.57, 0.48, 1};
            LCD_POS(0,0,1,1);
        };
        class MenuScreen: Screen {wrs_page = "menu";};

        // Home page: power, mode, channel and COMSEC under the labels printed above the display
        // (mode is always single channel and COMSEC plain text: ACRE2 has neither hopping nor
        // encryption), then the frequency and receive/transmit
        class LcdPower: GVAR(LcdText) {LCD_POS(0.04,0.06,0.2,0.4); style = 2; wrs_field = "power";};
        class LcdMode: GVAR(LcdText) {LCD_POS(0.26,0.06,0.22,0.4); style = 2; text = "SC";};
        class LcdChannel: GVAR(LcdText) {LCD_POS(0.52,0.06,0.22,0.4); style = 2; wrs_field = "channel2";};
        class LcdComsec: GVAR(LcdText) {LCD_POS(0.76,0.06,0.22,0.4); style = 2; text = "PT";};
        class LcdFrequency: GVAR(LcdText) {LCD_POS(0.04,0.54,0.7,0.4); wrs_field = "frequency";};
        class LcdRxTx: GVAR(LcdText) {LCD_POS(0.76,0.54,0.22,0.4); style = 2; wrs_field = "rxtx";};

        // Menu pages: title and page number, two lines and a hint
        class MenuTitle: GVAR(LcdText) {LCD_POS(0.04,0.02,0.66,0.24); wrs_page = "menu"; wrs_field = "title";};
        class MenuNumber: MenuTitle {LCD_POS(0.7,0.02,0.26,0.24); style = 1; wrs_field = "number";};
        class MenuLine1: MenuTitle {LCD_POS(0.04,0.26,0.92,0.24); wrs_field = "line1";};
        class MenuLine2: MenuTitle {LCD_POS(0.04,0.5,0.92,0.24); wrs_field = "line2";};
        class MenuHint: MenuTitle {LCD_POS(0.04,0.74,0.92,0.24); wrs_field = "hint";};

        // Keys: the shade, and the keypad region createKeys puts a button over each key in
        class KeyPressed: EGVAR(common,KeyPressed) {};
        class Keys: EGVAR(common,KeyArea) {
            x = QUOTE(BOX_X + GUI_KEYPAD_X * BOX_W);
            y = QUOTE(BOX_Y + GUI_KEYPAD_Y * BOX_H);
            w = QUOTE(GUI_KEYPAD_W * BOX_W);
            h = QUOTE(GUI_KEYPAD_H * BOX_H);
        };

        // Function switch (FCTN): picture (off or on, set by renderGui) under its invisible button
        class VolumePicture: RscPicture {
            idc = IDC_VOLUME_PICTURE;
            text = QPATHTOF(data\ui\knobs\volume_1_ca.paa);
            x = QUOTE(BOX_X + GUI_VOLUME_X * BOX_W);
            y = QUOTE(BOX_Y + GUI_VOLUME_Y * BOX_H);
            w = QUOTE(GUI_VOLUME_W * BOX_W);
            h = QUOTE(GUI_VOLUME_H * BOX_H);
        };
        class VolumeKnob: EGVAR(common,Knob) {
            idc = IDC_VOLUME;
            x = QUOTE(BOX_X + GUI_VOLUME_X * BOX_W);
            y = QUOTE(BOX_Y + GUI_VOLUME_Y * BOX_H);
            w = QUOTE(GUI_VOLUME_W * BOX_W);
            h = QUOTE(GUI_VOLUME_H * BOX_H);
            onMouseButtonUp = QUOTE([ARR_2('volume',_this select 1)] call EFUNC(common,onKnob));
        };

        // The slot under the function switch: puts the fullest spare battery in
        // (common's onBattery)
        class BatteryButton: EGVAR(common,Knob) {
            idc = IDC_BATTERY;
            x = QUOTE(BOX_X + 0.16 * BOX_W);
            y = QUOTE(BOX_Y + 0.785 * BOX_H);
            w = QUOTE(0.37 * BOX_W);
            h = QUOTE(0.06 * BOX_H);
            onMouseButtonUp = QUOTE(_this call EFUNC(common,onBattery));
        };
    };
};

#undef LCD_BOX_X
#undef LCD_BOX_Y
#undef LCD_BOX_W
#undef LCD_BOX_H
#undef LCD_DISPLAY_X
#undef LCD_DISPLAY_Y
#undef LCD_DISPLAY_W
#undef LCD_DISPLAY_H
