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
    wrs_char = 0;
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

// Marks the keypad region only: createKeys puts one invisible button (Key) over each key in it.
// A text control can't take focus, so it never takes a knob's clicks, even one inside it.
class GVAR(KeyArea): RscText {
    idc = IDC_KEYS;
    text = "";
    colorBackground[] = {0, 0, 0, 0};
};
class GVAR(Key): GVAR(Knob) {
    colorBackgroundActive[] = {0, 0, 0, 0};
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
    // Frames of the battery picture (IDC_BATTERY_PICTURE, see changeBattery); 0: no battery
    // animation
    wrs_batteryFrames = 0;
    // What its battery button (IDC_BATTERY, see onBattery) does: "slot" takes the battery out, or
    // without one puts the fullest spare in; "swap" puts the fullest spare in, swapping the
    // battery in it
    wrs_batteryButton = "";
    onLoad = QUOTE(_this call FUNC(createKeys); _this call FUNC(renderGui));
    onUnload = "['closeGui'] call acre_sys_data_fnc_guiInteractEvent";
};
