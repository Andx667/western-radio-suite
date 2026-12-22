#include "..\script_component.hpp"
/*
 * Author: Andx
 * Updates the radio dialog: LCD (layout and fields of the current menu page, see menuHome), knob
 * positions, knob tooltips, and the battery picture and its button.
 *
 * Arguments:
 * 0: Radio dialog <DISPLAY> (default: the open radio dialog)
 *
 * Return Value:
 * None
 *
 * Example:
 * [findDisplay 17300] call wrs_common_fnc_renderGui
 *
 * Public: No
 */

params [["_display", findDisplay IDD_RADIO, [displayNull]]];

if (isNull _display) exitWith {};

private _radioId = GVAR(currentRadioId);
private _on = ([_radioId, "getOnOffState"] call acre_sys_data_fnc_dataEvent) == 1;
// The power switch's position: on with an empty battery, while the radio itself is off
private _switchedOn = ([_radioId, "getState", "radioOn"] call acre_sys_data_fnc_dataEvent) == 1;
private _channel = [_radioId, "getCurrentChannel"] call acre_sys_data_fnc_dataEvent;
private _volume = [_radioId, "getState", "volume"] call acre_sys_data_fnc_dataEvent;

// The dialog's LCD controls, looked up once per dialog (openGui clears the list)
if (GVAR(lcdControls) isEqualTo []) then {
    private _dialog = configFile >> getText (GVAR(currentGuiConfig) >> "wrs_dialog") >> "controls";
    {
        private _config = _dialog >> ctrlClassName _x;
        if (getNumber (_config >> "wrs_lcd") == 1) then {
            private _format = getText (_config >> "wrs_format");
            GVAR(lcdControls) pushBack [_x, getText (_config >> "wrs_page"), getText (_config >> "wrs_field"), [_format, "%1"] select (_format == ""), getNumber (_config >> "wrs_segment"), getNumber (_config >> "wrs_char")];
        };
    } forEach allControls _display;
};
// The home page has its own layout; the other pages share the menu layout
private _layout = ["menu", "home"] select (GVAR(menuPage) == "home");
private _fields = createHashMap;
if (_on) then {
    _fields = ["render"] call (GVAR(menuPages) get GVAR(menuPage));
    // The menu pages' position, without the home page
    private _pages = GVAR(menuOrder) - ["home"];
    _fields set ["number", format ["%1/%2", (_pages find GVAR(menuPage)) + 1, count _pages]];
    if (GVAR(menuMessage) != "") then {_fields set ["hint", GVAR(menuMessage)]};
};
{
    _x params ["_ctrl", "_page", "_field", "_format", "_segment", "_char"];
    private _shown = _on && {_page == _layout};
    _ctrl ctrlShow _shown;
    if (_shown && {_field != ""}) then {
        private _value = _fields getOrDefault [_field, ""];
        switch (true) do {
            case (_segment > 0): {_ctrl ctrlShow (_value >= _segment)};
            // One character of the field, for readouts with a window per figure (SEM 35)
            case (_char > 0): {_ctrl ctrlSetText (_value select [_char - 1, 1])};
            case (ctrlType _ctrl == 8): {_ctrl progressSetPosition _value}; // CT_PROGRESS
            default {_ctrl ctrlSetText format [_format, _value]};
        };
    };
} forEach GVAR(lcdControls);

// ACRE2's own tooltip texts, so they read (and translate) like on its radios
(_display displayCtrl IDC_CHANNEL) ctrlSetTooltip format ["%1: %2", localize "STR_ACRE_sys_radio_ui_CurrentChannel", _channel + 1];
(_display displayCtrl IDC_POWER) ctrlSetTooltip localize (["STR_ACRE_sys_radio_ui_Radiooff", LSTRING(RadioOn)] select _switchedOn);
(_display displayCtrl IDC_VOLUME) ctrlSetTooltip format ["%1: %2%3", localize "STR_ACRE_sys_radio_ui_CurrentVolume", round (_volume * 100), "%"];
// Battery picture (a battery that shows, the AN/PRQ-7's): shown while a battery is in; changeBattery
// runs it while animating. The battery button (onBattery) takes the battery out or puts the
// fullest carried one in.
private _batteryButton = _display displayCtrl IDC_BATTERY;
if (!isNull _batteryButton) then {
    private _charge = [_radioId, "getState", "batteryCharge"] call acre_sys_data_fnc_dataEvent;
    if !(GVAR(batteryAnimating)) then {
        (_display displayCtrl IDC_BATTERY_PICTURE) ctrlShow (_charge >= 0);
    };
    private _clickable = GVAR(batteries) && {_radioId in ([acre_player] call FUNC(getCarriedRadios))};
    _batteryButton ctrlShow _clickable;
    if (!_clickable) exitWith {};
    private _battery = getText (([_radioId] call FUNC(getRadioConfig)) >> "wrs_battery");
    private _counts = ((magazinesAmmo acre_player) select {(_x select 0) == _battery}) apply {_x select 1};
    private _slot = getText (configFile >> getText (GVAR(currentGuiConfig) >> "wrs_dialog") >> "wrs_batteryButton") == "slot";
    _batteryButton ctrlSetTooltip (switch (true) do {
        case (_slot && {_charge >= 0}): {format [LLSTRING(RemoveBattery), floor (_charge * 100), "%"]};
        case (_counts isEqualTo []): {LLSTRING(NoSpareBattery)};
        case (_charge >= 0): {format [LLSTRING(SwapBattery), selectMax _counts, "%"]};
        default {format [LLSTRING(InsertBattery), selectMax _counts, "%"]};
    });
};
// Frequency knobs (radios tuned by knobs): the MHz knob's picture repeats every 10 MHz, the step
// knob's has one per step after the comma
private _frequency = ([_radioId, "getCurrentChannelData"] call acre_sys_data_fnc_dataEvent) getVariable ["frequencyRX", 0];
private _stepSize = getNumber (GVAR(currentGuiConfig) >> "wrs_frequencyStep");
private _mhz = floor (_frequency + 0.0001);
private _stepPosition = 0;
if (_stepSize > 0) then {_stepPosition = round ((_frequency - _mhz) / _stepSize) mod round (1 / _stepSize)};
{
    (_display displayCtrl _x) ctrlSetTooltip format [LLSTRING(Frequency), _frequency toFixed 3];
} forEach [IDC_FREQUENCY_MHZ, IDC_FREQUENCY_STEP];
// Knob pictures, one per position (tools/build_models.py gui step); displayCtrl returns null for
// knobs a radio doesn't have.
private _knobImages = getText (GVAR(currentGuiConfig) >> "wrs_knobImages");
if (_knobImages != "") then {
    private _volumePosition = [round (_volume / VOLUME_STEP), parseNumber _switchedOn] select (getNumber (GVAR(currentGuiConfig) >> "wrs_powerSwitch") == 1);
    {
        _x params ["_idc", "_knob", "_position"];
        (_display displayCtrl _idc) ctrlSetText format [_knobImages, _knob, _position];
    } forEach [
        [IDC_CHANNEL_PICTURE, "channel", _channel],
        [IDC_VOLUME_PICTURE, "volume", _volumePosition],
        [IDC_POWER_PICTURE, "power", parseNumber _switchedOn],
        [IDC_FREQUENCY_MHZ_PICTURE, "frequencyMHz", _mhz mod 10],
        [IDC_FREQUENCY_STEP_PICTURE, "frequencyStep", _stepPosition]
    ];
};
