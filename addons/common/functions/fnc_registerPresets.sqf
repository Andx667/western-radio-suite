#include "..\script_component.hpp"
/*
 * Author: Andx
 * Registers the four ACRE2 presets of a radio: the shared channel plan (CHANNEL_COUNT VHF FM
 * channels per preset, see script_component.hpp), each preset on separate frequencies so modules
 * can give each side its own preset.
 *
 * Arguments:
 * 0: Radio class <STRING>
 * 1: Transmit power in mW <NUMBER>
 * 2: Squelch in dB above the receiver's sensitivityMin <NUMBER> (default: 0)
 *
 * Return Value:
 * None
 *
 * Example:
 * ["ACRE_WRS_PRC119F", 5000] call wrs_common_fnc_registerPresets
 *
 * Public: No
 */

params ["_radioClass", "_power", ["_squelch", 0]];

{
    private _presetIndex = _forEachIndex;
    private _channels = [];
    for "_i" from 0 to (CHANNEL_COUNT - 1) do {
        private _channel = call acre_main_fnc_fastHashCreate;
        private _frequency = PRESET_BASE_FREQUENCY + _presetIndex * PRESET_SPACING + _i * CHANNEL_SPACING;
        {
            _channel setVariable _x;
        } forEach [
            ["mode", "singleChannel"],
            ["frequencyTX", _frequency],
            ["frequencyRX", _frequency],
            ["power", _power],
            ["modulation", "FM"],
            ["encryption", 0],
            ["TEK", ""],
            ["trafficRate", 16],
            ["syncLength", 256],
            ["CTCSSTx", 0],
            ["CTCSSRx", 0],
            ["squelch", _squelch]
        ];
        _channels pushBack _channel;
    };
    private _presetData = call acre_main_fnc_fastHashCreate;
    _presetData setVariable ["channels", _channels];
    [_radioClass, _x, _presetData] call acre_sys_data_fnc_registerRadioPreset;
} forEach ["default", "default2", "default3", "default4"];
