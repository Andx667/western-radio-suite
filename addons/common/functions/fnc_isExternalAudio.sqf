#include "..\script_component.hpp"
/*
 * Author: Andx
 * Whether the radio plays on its loudspeaker (set on the AUDIO menu page, see menuAudio). ACRE2
 * then plays it at getExternalAudioPosition for everyone nearby, with its own attenuation and
 * occlusion. ACRE2 radio interface.
 *
 * Arguments:
 * 0: Radio ID <STRING>
 * 1: Event name <STRING>
 * 2: Event data <ANY>
 * 3: Radio data <HASH>
 *
 * Return Value:
 * Loudspeaker on <BOOL>
 *
 * Example:
 * ["acre_wrs_prc119f_id_1", "isExternalAudio", nil, _radioData] call wrs_common_fnc_isExternalAudio
 *
 * Public: No
 */

params ["", "", "", "_radioData"];

_radioData getVariable ["speaker", false]
