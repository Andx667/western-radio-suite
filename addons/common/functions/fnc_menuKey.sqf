#include "..\script_component.hpp"
/*
 * Author: Andx
 * Handles a key in the radio menu. The current page gets it first (see menuHome: on the home page
 * "up" and "down" step the channel); what it doesn't use moves through the pages: "menu" enters the
 * menu from the home page, "down" and "up" turn the menu pages (GVAR(menuOrder) without the home
 * page) and "home" leaves the menu. A page change clears the input. A key with both an action and
 * a digit (e.g. arrows that are also digits) only types once something is typed, so it still turns
 * the pages of a page that takes digits.
 *
 * Arguments:
 * 0: Action, e.g. "menu", "enter", "clear", "up" or "" <STRING>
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

GVAR(menuMessage) = "";
if (_action != "" && {_digit != ""} && {GVAR(menuInput) == ""}) then {_digit = ""};
if (["key", _action, _digit] call (GVAR(menuPages) get GVAR(menuPage))) exitWith {};

private _pages = GVAR(menuOrder) - ["home"];
private _index = _pages find GVAR(menuPage);
private _page = switch (true) do {
    case (_action == "menu"): {["", _pages select 0] select (_index == -1)};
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
