# TODO

Open work for the first release. Specs and decisions: `docs/research.md`.

## Per radio

All three radios are built (`prc119f`, `prc150`, `prc2080`).

- [ ] AN/PRC-119F: test in game (radio window, keys, menu, ground spike, dedicated server)
- [ ] AN/PRC-119F: volume stays at ACRE2's default (the ASIP has no volume knob); add a menu page if players miss it
- [ ] AN/PRC-150(C): test in game (wide radio window on several aspect ratios, keys, rockers, menu, ground spike)
- [ ] AN/PRC-150(C): the Harris logo on the keypad panel stays unless it should be painted out
- [ ] PRC-2080+: test in game (radio window, volume knob, keys, menu, ground spike)
- [ ] PRC-2080+: SEC and HOP stand in for menu and enter; nothing can be typed (no handset), so the menu has only AUDIO, ANTENNA and LINK. Revisit if players want to set frequencies on it

## Mod

- [ ] Decide whether the manpacks get placeable stations with a rack (Russian Radio Suite's R-107/R-105D have them; `common` still holds the rack and station bases)
- [ ] Promo images: `tools/promo/build_promo.py` items and `shots.json`, `img/`, `docs/icon.png`
- [ ] GitHub repo, branch protection and labels (SETUP.md), Workshop item and ID
