#include "gui_layout.hpp"

class RscPicture;
class EGVAR(common,LcdText);
class EGVAR(common,Knob);
class EGVAR(common,RadioDialog);

// The panel is about twice as wide as deep, so the picture box isn't common's square BOX:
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

// The frequency readout: like the real radio's mechanical counter, each figure dark on a light
// drum in a window of its own, in a narrow DIN-style typeface (Purista is Arma's DIN-like font)
class GVAR(ReadoutDigit): EGVAR(common,LcdText) {
    font = "PuristaMedium";
    style = 2;
    colorText[] = {0.08, 0.08, 0.08, 1};
    colorBackground[] = {0.86, 0.86, 0.82, 1};
    wrs_field = "readout";
};
// The comma between the figures, white on the dark window
class GVAR(ReadoutComma): EGVAR(common,LcdText) {
    font = "PuristaMedium";
    style = 2;
    colorText[] = {0.9, 0.9, 0.88, 1};
    text = ",";
};

class GVAR(RadioDialog): EGVAR(common,RadioDialog) {
    // The battery doesn't show in the window: its button puts the fullest spare in
    wrs_batteryButton = "swap";
    class controlsBackground {
        class Radio: RscPicture {
            idc = -1;
            text = QPATHTOF(data\ui\wrs_sem35_gui_ca.paa);
            x = QUOTE(WIDE_BOX_X);
            y = QUOTE(WIDE_BOX_Y);
            w = QUOTE(WIDE_BOX_W);
            h = QUOTE(WIDE_BOX_H);
        };
    };

    class controls {
        // The readout shows the frequency (MHz, comma and two figures, "36,25") while the radio is
        // on (no keypad, so only the home page; without the volume level): one control per figure
        // (wrs_char, the field's nth character; the comma is the 3rd) and the comma between them
        class ReadoutDigit1: GVAR(ReadoutDigit) {LCD_POS(0.12,0.22,0.1,0.56); wrs_char = 1;};
        class ReadoutDigit2: GVAR(ReadoutDigit) {LCD_POS(0.34,0.22,0.1,0.56); wrs_char = 2;};
        class ReadoutComma: GVAR(ReadoutComma) {LCD_POS(0.46,0.22,0.08,0.56);};
        class ReadoutDigit3: GVAR(ReadoutDigit) {LCD_POS(0.56,0.22,0.1,0.56); wrs_char = 4;};
        class ReadoutDigit4: GVAR(ReadoutDigit) {LCD_POS(0.78,0.22,0.1,0.56); wrs_char = 5;};

        // The two frequency knobs (whole MHz and the 250 kHz steps after the comma), volume knob and
        // power switch (AUS / 24V): pictures (one per position, set by renderGui) under their
        // invisible buttons
        class FrequencyMHzPicture: RscPicture {
            idc = IDC_FREQUENCY_MHZ_PICTURE;
            text = QPATHTOF(data\ui\knobs\frequencyMHz_0_ca.paa);
            REGION(GUI_FREQUENCYMHZ_X,GUI_FREQUENCYMHZ_Y,GUI_FREQUENCYMHZ_W,GUI_FREQUENCYMHZ_H);
        };
        class FrequencyMHzKnob: EGVAR(common,Knob) {
            idc = IDC_FREQUENCY_MHZ;
            REGION(GUI_FREQUENCYMHZ_X,GUI_FREQUENCYMHZ_Y,GUI_FREQUENCYMHZ_W,GUI_FREQUENCYMHZ_H);
            onMouseButtonUp = QUOTE([ARR_2('frequencyMHz',_this select 1)] call EFUNC(common,onKnob));
        };
        class FrequencyStepPicture: RscPicture {
            idc = IDC_FREQUENCY_STEP_PICTURE;
            text = QPATHTOF(data\ui\knobs\frequencyStep_0_ca.paa);
            REGION(GUI_FREQUENCYSTEP_X,GUI_FREQUENCYSTEP_Y,GUI_FREQUENCYSTEP_W,GUI_FREQUENCYSTEP_H);
        };
        class FrequencyStepKnob: EGVAR(common,Knob) {
            idc = IDC_FREQUENCY_STEP;
            REGION(GUI_FREQUENCYSTEP_X,GUI_FREQUENCYSTEP_Y,GUI_FREQUENCYSTEP_W,GUI_FREQUENCYSTEP_H);
            onMouseButtonUp = QUOTE([ARR_2('frequencyStep',_this select 1)] call EFUNC(common,onKnob));
        };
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

        // The battery box under the panel: puts the fullest spare battery in
        // (common's onBattery)
        class BatteryButton: EGVAR(common,Knob) {
            idc = IDC_BATTERY;
            x = QUOTE(WIDE_BOX_X + 0.19 * WIDE_BOX_W);
            y = QUOTE(WIDE_BOX_Y + 0.665 * WIDE_BOX_H);
            w = QUOTE(0.62 * WIDE_BOX_W);
            h = QUOTE(0.08 * WIDE_BOX_H);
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
