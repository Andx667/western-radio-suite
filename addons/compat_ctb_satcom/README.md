# wrs_compat_ctb_satcom

Lets the WRS radios except the AN/PRQ-7 (its real one uses satellites only for data) connect to [CTB ACRE UHF SATCOM Antenna](https://steamcommunity.com/sharedfiles/filedetails/?id=3733192126) (`ctb_satcom`). Loaded only with that mod (`skipWhenMissingDependencies`).

## How it works

- The mod's antenna `CTB_SATCOM_UHF_TNC` inherits ACRE2's ground spike antenna on its mast (`ACRE_643CM_VHF_TNC`), and its object (`ctb_satcom_deployed`) uses ACRE2's own connect and disconnect functions (`acre_sys_gsa_*`), which only offer radios listed in the antenna's `compatibleRadios[]`. The mod sets its own list, so the WRS radios the radio addons add to ACRE2's antenna aren't inherited; this addon appends them.
- No code: ACRE2 attaches the antenna to the radio's antenna connector and sets the `externalAntennaConnected` radio state, which the radio menu's antenna page shows. See [common's README](../common/README.md#antennas).
- The antenna's range is the mod's: it sets `height = 100` with the gain of ACRE2's ground spike on its mast.
