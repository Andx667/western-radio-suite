#include "gui_layout.hpp"

class RscPicture;
class EGVAR(common,LcdText);
class EGVAR(common,KeyArea);
class EGVAR(common,KeyPressed);
class EGVAR(common,Knob);
class EGVAR(common,RadioDialog);

// The front panel is four times as wide as high, so the picture box isn't common's square BOX:
// 85 % of the screen height, or less where four times that wouldn't fit the screen width.
// pixelW / pixelH keeps the ratio on every aspect ratio.
#define WIDE_BOX_H ((0.85 * safeZoneH) min (0.95 * safeZoneW * pixelH / pixelW / 4))
#define WIDE_BOX_W (WIDE_BOX_H * 4 * pixelW / pixelH)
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

// Backlit LCD: dark text on blue-green
class GVAR(LcdText): EGVAR(common,LcdText) {
    colorText[] = {0.05, 0.08, 0.1, 1};
};

class GVAR(RadioDialog): EGVAR(common,RadioDialog) {
    wrs_keys[] = GUI_KEYS;
    // The number keys type; the arrows leave the menu (left) and step through its pages (right),
    // CLR deletes the last digit and ENT sets what was typed. See common's menuKey.
    wrs_keyActions[] = {
        {"0", "", "0"}, {"1", "", "1"}, {"2", "", "2"}, {"3", "", "3"},
        {"left", "home", ""}, {"right", "menu", ""},
        {"4", "", "4"}, {"5", "", "5"}, {"6", "", "6"}, {"clr", "clear", ""},
        {"7", "", "7"}, {"8", "", "8"}, {"9", "", "9"}, {"ent", "enter", ""}
    };
    // The battery doesn't show in the window: its button puts the fullest spare in
    wrs_batteryButton = "swap";
    class controlsBackground {
        class Radio: RscPicture {
            idc = -1;
            text = QPATHTOF(data\ui\wrs_prc150_gui_ca.paa);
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
            colorBackground[] = {0.45, 0.62, 0.66, 1};
            LCD_POS(0,0,1,1);
        };
        class MenuScreen: Screen {wrs_page = "menu";};

        // Home page: power and channel, the frequency, mode (always plain text: ACRE2 has no
        // encryption) and receive/transmit
        class LcdPower: GVAR(LcdText) {LCD_POS(0.04,0.04,0.3,0.28); wrs_field = "power";};
        class LcdChannel: GVAR(LcdText) {LCD_POS(0.66,0.04,0.3,0.28); style = 1; wrs_field = "channel2";};
        class LcdFrequency: GVAR(LcdText) {LCD_POS(0.04,0.36,0.92,0.32); style = 2; wrs_field = "frequency";};
        class LcdComsec: GVAR(LcdText) {LCD_POS(0.04,0.7,0.3,0.26); text = "PT";};
        class LcdRxTx: GVAR(LcdText) {LCD_POS(0.66,0.7,0.3,0.26); style = 1; wrs_field = "rxtx";};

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

        // Function switch (FCTN): picture (off or on, set by renderGui) under its invisible button
        class PowerPicture: RscPicture {
            idc = IDC_POWER_PICTURE;
            text = QPATHTOF(data\ui\knobs\power_1_ca.paa);
            REGION(GUI_POWER_X,GUI_POWER_Y,GUI_POWER_W,GUI_POWER_H);
        };
        class PowerKnob: EGVAR(common,Knob) {
            idc = IDC_POWER;
            REGION(GUI_POWER_X,GUI_POWER_Y,GUI_POWER_W,GUI_POWER_H);
            onMouseButtonUp = QUOTE([ARR_2('power',_this select 1)] call EFUNC(common,onKnob));
        };
        // Volume and preset rockers: top half up, bottom half down (onRocker). They lie inside the
        // keypad's region (gui_layout.hpp), between its keys
        class VolumeKnob: EGVAR(common,Knob) {
            idc = IDC_VOLUME;
            REGION(GUI_VOLUME_X,GUI_VOLUME_Y,GUI_VOLUME_W,GUI_VOLUME_H);
            onMouseButtonUp = QUOTE((['volume'] + _this) call EFUNC(common,onRocker));
        };
        class ChannelKnob: EGVAR(common,Knob) {
            idc = IDC_CHANNEL;
            REGION(GUI_CHANNEL_X,GUI_CHANNEL_Y,GUI_CHANNEL_W,GUI_CHANNEL_H);
            onMouseButtonUp = QUOTE((['channel'] + _this) call EFUNC(common,onRocker));
        };

        // The strip under the front panel: puts the fullest spare battery in
        // (common's onBattery)
        class BatteryButton: EGVAR(common,Knob) {
            idc = IDC_BATTERY;
            x = QUOTE(WIDE_BOX_X + 0.15 * WIDE_BOX_W);
            y = QUOTE(WIDE_BOX_Y + 0.875 * WIDE_BOX_H);
            w = QUOTE(0.7 * WIDE_BOX_W);
            h = QUOTE(0.065 * WIDE_BOX_H);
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
