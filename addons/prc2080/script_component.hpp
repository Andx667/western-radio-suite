#define COMPONENT prc2080
#define COMPONENT_BEAUTIFIED PRC-2080+
#include "\z\wrs\addons\main\script_mod.hpp"
#include "\z\wrs\addons\main\script_macros.hpp"
#include "\z\wrs\addons\common\script_radio.hpp"

// The radio item and ACRE2 component. ACRE2 only looks at inventory items whose classname
// starts with "ACRE" (sys_core getGear, sys_server masterIdTracker), so the radio can't use
// the wrs_ prefix.
#define RADIO_CLASS ACRE_WRS_PRC2080
// Its station's rack (an ACRE2 component and vehicle, so ACRE_ like the radio)
#define RACK_CLASS ACRE_WRS_PRC2080_RACK
