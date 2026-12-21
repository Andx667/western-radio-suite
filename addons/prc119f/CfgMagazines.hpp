class CfgMagazines {
    class CA_Magazine;

    // A magazine, so each battery keeps its own charge: the round count is the charge in percent
    class GVAR(battery): CA_Magazine {
        author = AUTHOR;
        scope = 2;
        scopeArsenal = 2;
        scopeCurator = 2;
        displayName = CSTRING(Battery_DisplayName);
        descriptionShort = CSTRING(Battery_DescriptionShort);
        model = QPATHTOF(data\wrs_prc119f_battery.p3d);
        picture = QPATHTOF(data\ui\wrs_prc119f_battery_ca.paa);
        count = 100;
        mass = 22;
        // ACE3: listed with the misc items in its Arsenal, never repacked like ammunition
        ACE_asItem = 1;
        ace_disableRepacking = 1;
    };
};
