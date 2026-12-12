#include "..\script_component.hpp"
/*
 * Author: Andx
 * Registers the four ACRE2 presets of a radio, from its component config: by default the shared
 * channel plan (CHANNEL_COUNT VHF FM channels per preset, see script_component.hpp), each preset
 * on separate frequencies so modules can give each side its own preset, then the radio's
 * wrs_fixedFrequencies[], which are the same in every preset.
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

private _config = configFile >> "CfgAcreComponents" >> _radioClass;
private _baseFrequency = getNumber (_config >> "wrs_presetFrequency");
private _channelCount = getNumber (_config >> "wrs_presetChannels");
private _fixedFrequencies = getArray (_config >> "wrs_fixedFrequencies");
private _modulation = getText (_config >> "wrs_modulation");

{
    private _presetIndex = _forEachIndex;
    private _frequencies = [];
    for "_i" from 0 to (_channelCount - 1) do {
        _frequencies pushBack (_baseFrequency + _presetIndex * PRESET_SPACING + _i * CHANNEL_SPACING);
    };
    private _channels = (_frequencies + _fixedFrequencies) apply {
        private _frequency = _x;
        private _channel = call acre_main_fnc_fastHashCreate;
        {
            _channel setVariable _x;
        } forEach [
            ["mode", "singleChannel"],
            ["frequencyTX", _frequency],
            ["frequencyRX", _frequency],
            ["power", _power],
            ["modulation", _modulation],
            ["encryption", 0],
            ["TEK", ""],
            ["trafficRate", 16],
            ["syncLength", 256],
            ["CTCSSTx", 0],
            ["CTCSSRx", 0],
            ["squelch", _squelch]
        ];
        _channel
    };
    private _presetData = call acre_main_fnc_fastHashCreate;
    _presetData setVariable ["channels", _channels];
    [_radioClass, _x, _presetData] call acre_sys_data_fnc_registerRadioPreset;
} forEach ["default", "default2", "default3", "default4"];
