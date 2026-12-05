# wrs_compat_ace

Loaded only with ACE3 (`skipWhenMissingDependencies`).

- Gives the stations (`wrs_common_stationBase`) the ACE interaction node `ACE_MainActions`. ACRE2 adds its Racks menu there (`acre_sys_rack_fnc_initActionVehicle`), and plain props (ThingX) don't have it. ACRE2's racks are used only through ACE's interaction menu, so without ACE3 a station's radio can't be used; that is ACRE2's requirement.
