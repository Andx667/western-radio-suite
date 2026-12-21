#include "..\script_component.hpp"
/*
 * Author: Andx
 * Opens the radio dialog. ACRE2 radio interface.
 *
 * Arguments:
 * 0: Radio ID <STRING>
 * 1: Event name <STRING>
 * 2: Event data <ANY>
 * 3: Radio data <HASH>
 *
 * Return Value:
 * Whether the dialog opened <BOOL>
 *
 * Example:
 * ["acre_wrs_prc119f_id_1", "openGui", nil, _radioData] call wrs_common_fnc_openGui
 *
 * Public: No
 */

params ["_radioId"];

if !([_radioId] call acre_sys_radio_fnc_canOpenRadio) exitWith {false};

private _guiConfig = [_radioId] call FUNC(getRadioConfig);

GVAR(currentRadioId) = _radioId;
GVAR(currentGuiConfig) = _guiConfig;
GVAR(menuOrder) = getArray (_guiConfig >> "wrs_menuPages");
// The BAT page only for radios with a battery
if (getText (_guiConfig >> "wrs_battery") == "") then {GVAR(menuOrder) = GVAR(menuOrder) - ["battery"]};
GVAR(menuPage) = "home";
GVAR(menuInput) = "";
GVAR(menuMessage) = "";
GVAR(lcdControls) = [];
createDialog getText (_guiConfig >> "wrs_dialog");
// Keep the LCD current (reception, transmission, battery) while the dialog is open
[{
    if (isNull findDisplay IDD_RADIO) exitWith {[_this select 1] call CBA_fnc_removePerFrameHandler};
    [] call FUNC(renderGui);
}, LCD_REFRESH_INTERVAL] call CBA_fnc_addPerFrameHandler;
// Keep CBA keybinds (e.g. PTT) working while the dialog is open
(findDisplay IDD_RADIO) call (uiNamespace getVariable "CBA_events_fnc_initDisplayCurator");
[_radioId, true] call acre_sys_radio_fnc_setRadioOpenState;
true
