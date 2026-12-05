# TODO

Open work for the first release. Specs and decisions: `docs/research.md`.

## Per radio

AN/PRC-119F (`prc119f`) and AN/PRC-150(C) (`prc150`) are built; still to do for PRC-2080+ (`prc2080`):

- [ ] Entity in `assets/entities/` (Blender, conventions in `assets/README.md`): import, real size, origin, front +Y, parts named; textures in `assets/textures/`
- [ ] `tools/build_models.py` entries: texture sets, model, inventory icon, radio window (`gui`) with keys and knobs
- [ ] Addon `addons/<radio>/`: CfgWeapons item, CfgAcreComponents radio and antenna, CfgVehicles ground item, dialog, stringtable, README
- [ ] Docs page `docs/<radio>.md`, nav entry, changelog line

Radio-specific:

- [ ] AN/PRC-119F: test in game (radio window, keys, menu, ground spike, dedicated server)
- [ ] AN/PRC-119F: volume stays at ACRE2's default (the ASIP has no volume knob); add a menu page if players miss it
- [ ] AN/PRC-150(C): test in game (wide radio window on several aspect ratios, keys, rockers, menu, ground spike)
- [ ] AN/PRC-150(C): the Harris logo on the keypad panel stays unless it should be painted out
- [ ] PRC-2080+: split the four keys (one mesh in the download); CHAN up/down change the channel; the real radio has no keys for FREQ/TONE (that's the handset), so decide whether SEC/HOP stand in for menu/enter or the radio keeps channel select only

## Mod

- [ ] Decide whether the manpacks get placeable stations with a rack (Russian Radio Suite's R-107/R-105D have them; `common` still holds the rack and station bases)
- [ ] Promo images: `tools/promo/build_promo.py` items and `shots.json`, `img/`, `docs/icon.png`
- [ ] GitHub repo, branch protection and labels (SETUP.md), Workshop item and ID
