# TODO

Open work for the first release. Specs and decisions: `docs/research.md`.

## Per radio

All three radios are built (`prc119f`, `prc150`, `prc2080`).

- [ ] AN/PRC-119F: test in game (radio window, keys, menu, ground spike, dedicated server)
- [ ] AN/PRC-150(C): test in game (wide radio window on several aspect ratios, keys, rockers, menu, ground spike)
- [x] AN/PRC-150(C): the Harris logo on the keypad panel stays
- [ ] PRC-2080+: test in game (radio window, volume knob, keys, menu, ground spike)
- [ ] PRC-2080+: SEC and HOP stand in for menu and enter; nothing can be typed (no handset), so the menu has only AUDIO, ANTENNA and LINK. Revisit if players want to set frequencies on it

## Mod

- [ ] Decide whether the manpacks get placeable stations with a rack (Russian Radio Suite's R-107/R-105D have them; `common` still holds the rack and station bases)
- [x] GitHub repo, branch protection, labels and topics (SETUP.md)
- [ ] Make the repo public and enable GitHub Pages for the docs
- [ ] Set the `DISCORD_WEBHOOK_URL` secret for the release notice
- [ ] Workshop item: upload, then add its ID and link to the README and docs
