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

// A control over a region of the picture, given as its four GUI_* values: a pasted name
// (GUI_##name##_X) is left unexpanded in the config, and the control then has no position
#define REGION(rx,ry,rw,rh) \
    x = QUOTE(BOX_X + rx * BOX_W); \
    y = QUOTE(BOX_Y + ry * BOX_H); \
    w = QUOTE(rw * BOX_W); \
    h = QUOTE(rh * BOX_H)

// Dark text on the light grey-green LCD
class GVAR(LcdText): EGVAR(common,LcdText) {
    colorText[] = {0.05, 0.08, 0.07, 1};
};

class GVAR(RadioDialog): EGVAR(common,RadioDialog) {
    wrs_keys[] = GUI_KEYS;
    // MAIN opens the menu and steps through its pages, BACK leaves it, ENTER confirms. The up and
    // down arrows step the channel on the home page and turn the menu pages. Left, right, HELP and
    // IMM (messages by satellite) have no counterpart here, see common's menuKey. PWR is the power
    // switch (PowerButton below).
    wrs_keyActions[] = {
        {"main", "menu", ""}, {"back", "home", ""}, {"enter", "enter", ""},
        {"up", "up", ""}, {"down", "down", ""},
        {"volup", "volumeUp", ""}, {"voldown", "volumeDown", ""}
    };
    // The battery under the radio shows, and slides off when it is swapped
    wrs_batteryFrames = GUI_BATTERY_FRAMES;
    wrs_batteryButton = "slot";
    class controlsBackground {
        class Radio: RscPicture {
            idc = -1;
            text = QPATHTOF(data\ui\wrs_prq7_gui_ca.paa);
            x = QUOTE(BOX_X);
            y = QUOTE(BOX_Y);
            w = QUOTE(BOX_W);
            h = QUOTE(BOX_H);
        };
        // The background has no battery: this picture shows it, and its frames slide it off when
        // it is swapped (common's changeBattery). Its region reaches below the background.
        class Battery: RscPicture {
            idc = IDC_BATTERY_PICTURE;
            text = QPATHTOF(data\ui\knobs\battery_0_ca.paa);
            REGION(GUI_BATTERY_X,GUI_BATTERY_Y,GUI_BATTERY_W,GUI_BATTERY_H);
        };
    };

    class controls {
        // The display while the radio is on, one per layout (renderGui shows a control only on
        // its own wrs_page)
        class Screen: GVAR(LcdText) {
            colorBackground[] = {0.66, 0.76, 0.64, 1};
            LCD_POS(0,0,1,1);
        };
        class MenuScreen: Screen {wrs_page = "menu";};

        // Home page: channel, power and receive/transmit, the frequency and modulation, and what
        // the MAIN key does
        class LcdChannel: GVAR(LcdText) {LCD_POS(0.03,0.06,0.45,0.22); wrs_field = "channel2"; wrs_format = "CH %1";};
        class LcdPower: GVAR(LcdText) {LCD_POS(0.47,0.06,0.24,0.22); style = 2; wrs_field = "power";};
        class LcdRxTx: GVAR(LcdText) {LCD_POS(0.69,0.06,0.28,0.22); style = 1; wrs_field = "rxtx";};
        class LcdFrequency: GVAR(LcdText) {LCD_POS(0.03,0.34,0.76,0.36); wrs_field = "frequency";};
        class LcdModulation: GVAR(LcdText) {LCD_POS(0.69,0.45,0.28,0.22); style = 1; wrs_field = "modulation";};
        class LcdHint: GVAR(LcdText) {LCD_POS(0.03,0.76,0.94,0.19); text = "MAIN = MENU";};

        // Menu pages: title and page number, two lines and a hint
        class MenuTitle: GVAR(LcdText) {LCD_POS(0.03,0.03,0.7,0.23); wrs_page = "menu"; wrs_field = "title";};
        class MenuNumber: MenuTitle {LCD_POS(0.69,0.03,0.28,0.23); style = 1; wrs_field = "number";};
        class MenuLine1: MenuTitle {LCD_POS(0.03,0.27,0.94,0.23); wrs_field = "line1";};
        class MenuLine2: MenuTitle {LCD_POS(0.03,0.51,0.94,0.23); wrs_field = "line2";};
        class MenuHint: MenuTitle {LCD_POS(0.03,0.77,0.94,0.19); wrs_field = "hint";};

        // Keys: the shade, and the keypad region createKeys puts a button over each key in
        class KeyPressed: EGVAR(common,KeyPressed) {};
        class Keys: EGVAR(common,KeyArea) {
            REGION(GUI_KEYPAD_X,GUI_KEYPAD_Y,GUI_KEYPAD_W,GUI_KEYPAD_H);
        };

        // The PWR key, any click switches the radio on or off
        class PowerButton: EGVAR(common,Knob) {
            idc = IDC_POWER;
            REGION(GUI_POWER_X,GUI_POWER_Y,GUI_POWER_W,GUI_POWER_H);
            onMouseButtonUp = QUOTE([ARR_2('power',_this select 1)] call EFUNC(common,onKnob));
        };

        // Click the battery to take it out, or the empty slot to put the fullest spare in
        // (common's onBattery)
        class BatteryButton: EGVAR(common,Knob) {
            idc = IDC_BATTERY;
            REGION(GUI_BATTERY_VISIBLE_X,GUI_BATTERY_VISIBLE_Y,GUI_BATTERY_VISIBLE_W,GUI_BATTERY_VISIBLE_H);
            onMouseButtonUp = QUOTE(_this call EFUNC(common,onBattery));
        };
    };
};

#undef REGION
#undef LCD_BOX_X
#undef LCD_BOX_Y
#undef LCD_BOX_W
#undef LCD_BOX_H
#undef LCD_DISPLAY_X
#undef LCD_DISPLAY_Y
#undef LCD_DISPLAY_W
#undef LCD_DISPLAY_H
