# wrs_compat_azm_satcom

Lets the WRS radios except the AN/PRQ-7 (its real one uses satellites only for data) connect to the SatCom antenna of [[AZM-9GU] Satcom for ACRE2](https://steamcommunity.com/sharedfiles/filedetails/?id=3670774478) (`azm_satcom`). Loaded only with that mod (`skipWhenMissingDependencies`).

## How it works

- The mod's antenna `ACRE_GEN_km_VHF_TNC` is an ACRE2 ground spike antenna: its object (`ACRE_GEN_SatComItem`) uses ACRE2's own connect and disconnect functions (`acre_sys_gsa_*`), which only offer radios listed in the antenna's `compatibleRadios[]`. This addon appends the WRS radios to it, the same patch the radio addons make to ACRE2's ground spike antennas.
- No code: ACRE2 attaches the antenna to the radio's antenna connector and sets the `externalAntennaConnected` radio state, which the radio menu's antenna page shows. See [common's README](../common/README.md#antennas).
- The antenna's range is the mod's: it sets `height = 5000` with the gain of ACRE2's ground spike on its mast.
