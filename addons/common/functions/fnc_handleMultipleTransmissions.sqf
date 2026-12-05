#include "..\script_component.hpp"
/*
 * Author: Andx
 * Decides which of the transmissions reaching this radio is heard: the strongest compatible one (same modulation, matching encryption key and CTCSS tone), weakened by the others when ACRE2's interference setting is on, and only above the receiver's sensitivity. ACRE2 radio interface.
 *
 * Arguments:
 * 0: Radio ID <STRING>
 * 1: Event name <STRING>
 * 2: Event data Transmissions: [unit, transmitting radio ID, [strength 0-1, dBm]] <ARRAY>
 * 3: Radio data <HASH>
 *
 * Return Value:
 * The heard transmission as a one-element array, or [] <ARRAY>
 *
 * Example:
 * ["acre_wrs_prc119f_id_1", "handleMultipleTransmissions", nil, _radioData] call wrs_common_fnc_handleMultipleTransmissions
 *
 * Public: No
 */

params ["_radioId", "", "_eventData"];

if !([_radioId] call acre_sys_radio_fnc_canUnitReceive) exitWith {[]};
if ([_radioId, "PTTDown", false] call acre_sys_data_fnc_getScratchData && {!acre_sys_core_fullDuplex}) exitWith {[]};

[_radioId, "transmissions", _eventData apply {_x select 1}] call acre_sys_data_fnc_setScratchData;

private _rx = [_radioId, "getCurrentChannelData"] call acre_sys_data_fnc_dataEvent;
if (isNil "_rx") exitWith {[]};
private _rxEncrypted = _rx getVariable ["encryption", 0];
private _rxTone = _rx getVariable ["CTCSSRx", 0];

// [signal strength 0-1, index in _eventData] of every compatible transmission. The index, not
// the transmission, so equal strengths don't make sort compare the units in it.
private _candidates = [];
{
    _x params ["", "_txId", "_signal"];
    private _tx = [_txId, "getCurrentChannelData"] call acre_sys_data_fnc_dataEvent;
    if (isNil "_tx") then {continue};
    if ((_tx getVariable ["modulation", ""]) != (_rx getVariable ["modulation", ""])) then {continue};
    if ((_tx getVariable ["encryption", 0]) != _rxEncrypted) then {continue};
    if (_rxEncrypted == 1 && {(_tx getVariable ["TEK", ""]) != (_rx getVariable ["TEK", ""])}) then {continue};
    if (_rxTone != 0 && {(_tx getVariable ["CTCSSTx", 0]) != _rxTone}) then {continue};
    _candidates pushBack [_signal select 0, _forEachIndex];
} forEach _eventData;

if (_candidates isEqualTo []) exitWith {
    [_radioId, false] call FUNC(setReceiving);
    []
};

_candidates sort false;
(_candidates select 0) params ["_strength", "_index"];
private _best = _eventData select _index;
_best params ["_unit", "_txId", "_signal"];
_signal params ["", "_dbm"];

// Everything else on the frequency takes its share of the receiver: the heard signal keeps
// best / (best + others) of its strength.
if (acre_sys_core_interference && {count _eventData > 1}) then {
    private _others = 0;
    {
        if ((_x select 1) != _txId) then {_others = _others + ((_x select 2) select 0)};
    } forEach _eventData;
    if (_others > 0 && {_strength > 0}) then {
        private _share = _strength / (_strength + _others);
        _dbm = _dbm + 10 * log _share;
        _best = [_unit, _txId, [_strength * _share, _dbm]];
    };
};

private _sensitivity = getNumber (([_radioId] call FUNC(getRadioConfig)) >> "sensitivityMin");
if (_dbm < _sensitivity + (_rx getVariable ["squelch", 0])) exitWith {
    [_radioId, false] call FUNC(setReceiving);
    []
};

// For the LINK menu page
[_radioId, "signal", _dbm] call acre_sys_data_fnc_setScratchData;
[_radioId, true] call FUNC(setReceiving);
[_best]
