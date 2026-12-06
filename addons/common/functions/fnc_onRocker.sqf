#include "..\script_component.hpp"
/*
 * Author: Andx
 * Rocks a rocker on the radio dialog: a click on its top half turns the knob it stands for up, on
 * its bottom half down, with either mouse button. See onKnob.
 *
 * Arguments:
 * 0: Knob, "channel" or "volume" <STRING>
 * 1: Rocker control <CONTROL>
 * 2: Mouse button <NUMBER>
 * 3: Mouse X <NUMBER>
 * 4: Mouse Y <NUMBER>
 *
 * Return Value:
 * None
 *
 * Example:
 * ["volume", _control, 0, 0.5, 0.7] call wrs_common_fnc_onRocker
 *
 * Public: No
 */

params ["_knob", "_control", "", "", "_mouseY"];

(ctrlPosition _control) params ["", "_top", "", "_height"];
[_knob, parseNumber (_mouseY > _top + _height / 2)] call FUNC(onKnob);
