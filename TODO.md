# TODO

Open work for the first release. Specs and decisions: `docs/research.md`.

## Per radio

For each of AN/PRC-119F (`prc119f`), AN/PRC-150(C) (`prc150`) and PRC-2080+ (`prc2080`):

- [ ] Entity in `assets/entities/` (Blender, conventions in `assets/README.md`): import, real size, origin, front +Y, parts named; textures in `assets/textures/`
- [ ] `tools/build_models.py` entries: texture sets, model, inventory icon, radio window (`gui`) with keys and knobs
- [ ] Addon `addons/<radio>/`: CfgWeapons item, CfgAcreComponents radio and antenna, CfgVehicles ground item, dialog, stringtable, README
- [ ] Docs page `docs/<radio>.md`, nav entry, changelog line

Radio-specific:

- [ ] AN/PRC-119F: function switch as power switch (`wrs_powerSwitch`); volume has no knob on the ASIP (menu only), so it needs a menu page or keys
- [ ] AN/PRC-150(C): function switch as power switch; the Harris logo on the keypad panel stays unless it should be painted out
- [ ] PRC-2080+: split the four keys (one mesh in the download); CHAN up/down change the channel; the real radio has no keys for FREQ/TONE (that's the handset), so decide whether SEC/HOP stand in for menu/enter or the radio keeps channel select only

## Mod

- [ ] Decide whether the manpacks get placeable stations with a rack (Russian Radio Suite's R-107/R-105D have them; `common` still holds the rack and station bases)
- [ ] Promo images: `tools/promo/build_promo.py` items and `shots.json`, `img/`, `docs/icon.png`
- [ ] GitHub repo, branch protection and labels (SETUP.md), Workshop item and ID
