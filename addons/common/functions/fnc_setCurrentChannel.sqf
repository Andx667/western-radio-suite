#include "..\script_component.hpp"
/*
 * Author: Andx
 * Selects a channel, clamped to the radio's channels. ACRE2 radio interface.
 *
 * Arguments:
 * 0: Radio ID <STRING>
 * 1: Event name <STRING>
 * 2: Event data Channel index, from 0 <NUMBER>
 * 3: Radio data <HASH>
 *
 * Return Value:
 * None
 *
 * Example:
 * ["acre_wrs_prc119f_id_1", "setCurrentChannel", nil, _radioData] call wrs_common_fnc_setCurrentChannel
 *
 * Public: No
 */

params ["", "", "_eventData", "_radioData"];

private _last = count (_radioData getVariable ["channels", []]) - 1;
_radioData setVariable ["currentChannel", (_eventData max 0) min _last];
