#include "..\script_component.hpp"
/*
 * Author: Andx
 * Handles a key in the radio menu. The current page gets it first (see menuHome: on the home page
 * "up" and "down" step the channel); what it doesn't use moves through the pages: "menu" enters the
 * menu from the home page and steps to the next page in the menu, from the last one back home (the
 * AN/PRC-119F's MENU key); "down" and "up" turn the menu pages (GVAR(menuOrder) without the home
 * page), "home" leaves the menu and a page's name opens that page (the AN/PRC-119F's FREQ key).
 * A page change clears the input. A key with both an action and a digit (e.g. arrows that are also
 * digits) only types once something is typed, so it still turns the pages of a page that takes
 * digits. "menuClear" is "menu", or "clear" while something is typed, for a key that is both MENU
 * and CLR (the AN/PRC-119F's). "volumeUp" and "volumeDown" turn the volume like the volume knob,
 * on every page, down to the lowest step (the PRC-2080+ handset's volume keys).
 *
 * Arguments:
 * 0: Action, e.g. "menu", "menuClear", "enter", "clear", "up", "volumeUp" or "" <STRING>
 * 1: Digit the key types, or "" <STRING>
 *
 * Return Value:
 * None
 *
 * Example:
 * ["menu", ""] call wrs_common_fnc_menuKey
 *
 * Public: No
 */

params ["_action", "_digit"];

if (_action in ["volumeUp", "volumeDown"]) exitWith {
    // The keys stop at the lowest step: where zero is off, the keys couldn't switch the radio
    // back on (they do nothing while it is off), so only the knob switches it off
    private _volume = [GVAR(currentRadioId), "getState", "volume"] call acre_sys_data_fnc_dataEvent;
    if (_action == "volumeDown" && {round (_volume / VOLUME_STEP) <= 1}) exitWith {};
    ["volume", parseNumber (_action == "volumeDown")] call FUNC(onKnob);
};

GVAR(menuMessage) = "";
if (_action != "" && {_digit != ""} && {GVAR(menuInput) == ""}) then {_digit = ""};
if (_action == "menuClear") then {_action = ["menu", "clear"] select (GVAR(menuInput) != "")};
if (["key", _action, _digit] call (GVAR(menuPages) get GVAR(menuPage))) exitWith {};

private _pages = GVAR(menuOrder) - ["home"];
private _index = _pages find GVAR(menuPage);
private _page = switch (true) do {
    case (_action == "menu"): {(_pages + ["home"]) select (_index + 1)};
    case (_action in _pages): {_action};
    case (_index == -1): {""};
    case (_action == "down"): {_pages select ((_index + 1) mod count _pages)};
    case (_action == "up"): {_pages select ((_index - 1 + count _pages) mod count _pages)};
    case (_action == "home"): {"home"};
    default {""};
};
if (_page != "") then {
    GVAR(menuPage) = _page;
    GVAR(menuInput) = "";
};
