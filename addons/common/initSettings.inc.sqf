// Batteries are opt-in. Changing it needs a mission restart: radios already in play keep their
// bookkeeping from the start.
[
    QGVAR(batteries),
    "CHECKBOX",
    [LSTRING(Batteries), LSTRING(Batteries_Description)],
    [LSTRING(SettingsCategory), LSTRING(BatteriesCategory)],
    false,
    1,
    {},
    true
] call CBA_fnc_addSetting;

// How long a vehicle rack takes to charge an empty battery of a mounted radio; 0: no charging.
// Read by fnc_getBatteryCharge.
[
    QGVAR(rackChargeTime),
    "SLIDER",
    [LSTRING(RackChargeTime), LSTRING(RackChargeTime_Description)],
    [LSTRING(SettingsCategory), LSTRING(BatteriesCategory)],
    [0, 24, 2, 1],
    1
] call CBA_fnc_addSetting;

// Battery life per radio with a battery, default from its config (real-life value). Read by
// fnc_getBatteryLife.
{
    private _radio = configName _x;
    [
        format [QGVAR(batteryLife_%1), _radio],
        "SLIDER",
        [
            format [LLSTRING(BatteryLife), getText (configFile >> "CfgWeapons" >> _radio >> "displayName")],
            LLSTRING(BatteryLife_Description)
        ],
        [LSTRING(SettingsCategory), LSTRING(BatteriesCategory)],
        [0.1, 48, getNumber (_x >> "wrs_batteryLife"), 1],
        1
    ] call CBA_fnc_addSetting;
} forEach (GVAR(radioClasses) select {getText (_x >> "wrs_battery") != ""});
