class RscText;
class RscButton;
class RscProgress;

// Base controls for the radio dialogs. Each radio's dialog places them from its gui_layout.hpp.

// LCD: everything with wrs_lcd = 1 is hidden while the radio is off, and shown only on the pages
// of its wrs_page layout ("home": the home page, "menu": the other pages). renderGui fills controls
// that name an wrs_field from the current menu page (format with wrs_format, default "%1"):
// text controls show it, bars (LcdBar) take it as 0-1, segments (wrs_segment = n) show while
// it is at least n. Controls without a field are fixed labels.
class GVAR(LcdText): RscText {
    wrs_lcd = 1;
    wrs_page = "home";
    wrs_field = "";
    wrs_format = "";
    wrs_segment = 0;
    style = 0; // ST_LEFT
    font = "LCD14";
    colorText[] = {0.19, 0.2, 0.36, 1};
    colorBackground[] = {0, 0, 0, 0};
    shadow = 0;
};
class GVAR(LcdSegment): GVAR(LcdText) {
    colorBackground[] = {0.19, 0.2, 0.36, 1};
};
class GVAR(LcdBar): RscProgress {
    idc = -1; // RscProgress has none
    wrs_lcd = 1;
    wrs_page = "home";
    wrs_field = "";
    wrs_format = "";
    wrs_segment = 0;
    texture = "#(argb,8,8,3)color(1,1,1,1)";
    colorFrame[] = {0.19, 0.2, 0.36, 1};
    colorBar[] = {0.19, 0.2, 0.36, 1};
};

class GVAR(Knob): RscButton {
    text = "";
    colorText[] = {0, 0, 0, 0};
    colorDisabled[] = {0, 0, 0, 0};
    colorBackground[] = {0, 0, 0, 0};
    colorBackgroundDisabled[] = {0, 0, 0, 0};
    colorBackgroundActive[] = {1, 1, 1, 0.08};
    colorFocused[] = {0, 0, 0, 0};
    colorShadow[] = {0, 0, 0, 0};
    colorBorder[] = {0, 0, 0, 0};
    shadow = 0;
};

// Covers the keypad (never a knob, whose button it would hide); onKey finds the key under the mouse
class GVAR(KeyArea): GVAR(Knob) {
    idc = IDC_KEYS;
    colorBackgroundActive[] = {0, 0, 0, 0};
    onMouseButtonUp = QUOTE(_this call FUNC(onKey));
};
// Darkens a key while it is pressed (moved there and faded by onKey)
class GVAR(KeyPressed): RscText {
    idc = IDC_KEY_PRESSED;
    text = "";
    colorBackground[] = {0, 0, 0, 0.45};
    fade = 1;
    x = 0;
    y = 0;
    w = 0;
    h = 0;
};

class GVAR(RadioDialog) {
    idd = IDD_RADIO;
    movingEnable = 0;
    wrs_keys[] = {};
    // {key, menu action, digit it types}, see menuKey
    wrs_keyActions[] = {};
    // {knob, idc} of rockers inside the key area, see onKey
    wrs_rockers[] = {};
    onLoad = QUOTE(_this call FUNC(renderGui));
    onUnload = "['closeGui'] call acre_sys_data_fnc_guiInteractEvent";
};
