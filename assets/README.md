# Source assets

Blender sources for the radios. These files are not packed into the mod; `tools/build_models.py` builds the P3Ds, PAAs and rvmats in `addons/<component>/data/` from them (see the script's docstring and M3TR Radio Suite's `assets/README.md`, whose pipeline this is).

## Credits

All models come from Sketchfab and must be credited wherever the mod is published.

| Model | Original | Author | Licence |
| --- | --- | --- | --- |
| AN/PRC-119F | [RT-1523 Military Radio](https://sketchfab.com/3d-models/rt-1523-military-radio-1e54994c204445448bf5c51d17bab285) | skyline5gtr | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| AN/PRC-150(C) | [Harris Falcon 2 Military Radio](https://sketchfab.com/3d-models/harris-falcon-2-military-radio-b460053272df4bd7803174069680fc24) | Arbuzz747 | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| PRC-2080+ | [radio pcr-2080](https://sketchfab.com/3d-models/radio-pcr-2080-2db2e5a513f74ce2b0f15b278b7543b5) | VFX Stevenz | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| SEM 35 and backpack | [Military/Tactical Radio & Backpack](https://sketchfab.com/3d-models/militarytactical-radio-backpack-8209d4ac220e4ae09cadd9be49a5119f) | Neslihan Çakmak | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| PRC-2080+ twin vehicle dock | [Military Radio](https://sketchfab.com/3d-models/military-radio-61c360bf5747423299849928c5d35dcb) | StudioUp (benadihamza2) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| AN/PRQ-7 | [Aviation CSEL Radio](https://sketchfab.com/3d-models/aviation-csel-radio-ce9896fd926a447c849f3a2d21398ee4) | Joseph Montalvo (JosephMontalvo) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |

## Layout

```text
assets/
  textures/   textures from the downloads, unchanged (glTF baseColor, metallicRoughness,
              normal, emissive; names as in the download, or prefixed with the radio
              where the download's are generic)
  entities/   one .blend per entity; materials link ../textures relatively, nothing is packed
```

Both folders are stored with Git LFS (`git lfs install` before cloning).

## Conventions

- Real-world scale in metres, object scale applied.
- Origin at the bottom centre of the entity, resting on Z = 0.
- Front faces **+Y**, Arma's forward axis with Arma 3 Object Builder.
- Each entity file has one collection named `wrs_<entity>`, holding an empty `wrs_<entity>` that all parts are parented to.

## Entities

| File | What it is | Parts | Faces | Size W×D×H (m) |
| --- | --- | --- | --- | --- |
| `prc119f.blend` | AN/PRC-119F (RT-1523E), no antenna | 21 | 38,128 | 0.135 × 0.258 × 0.083 |
| `prc2080.blend` | PRC-2080+ handheld with battery, no antenna, lying on its back | 10 | 10,726 | 0.094 × 0.248 × 0.054 |
| `prc150.blend` | AN/PRC-150(C) (RF-5800H-MP), no antenna, lying on its back | 88 | 9,540 | 0.405 × 0.359 × 0.090 |
| `prc2080_handset.blend` | PRC-2080+ keypad handset (2080-01-11), standing on its mouthpiece, no cord | 8 | 1,460 | 0.063 × 0.082 × 0.232 |
| `sem35.blend` | SEM 35 standing upright, panel up, with its antenna and handset | 7 | 28,212 | 0.270 × 0.161 × 0.611 |
| `sem35_backpack.blend` | the SEM 35's backpack without the radio, radio side +Y | 1 | 59,060 | 0.365 × 0.430 × 0.497 |
| `prc2080_station.blend` | twin vehicle dock (two amplifier stacks on a shock mount, keypad handset), its two radio bays empty | 2 | 41,069 | 0.544 × 0.280 × 0.398 |
| `prq7.blend` | AN/PRQ-7 (CSEL) with battery and antenna, standing upright | 24 | 3,257 | 0.091 × 0.042 × 0.200 |
| `prc119f_battery.blend` | stand-in BA-5590/U battery for the AN/PRC-119F, made for the mod (boxes, plain colours, no textures) | 2 | 162 | 0.127 × 0.062 × 0.122 |
| `prc150_battery.blend` | stand-in BB-590/U battery for the AN/PRC-150(C), made for the mod (as `prc119f_battery`) | 2 | 162 | 0.127 × 0.062 × 0.122 |
| `sem35_battery.blend` | stand-in battery box for the SEM 35, made for the mod (boxes, plain colours, no textures) | 2 | 108 | 0.270 × 0.160 × 0.078 |

### AN/PRC-119F

Imported through Blender's Sketchfab integration. The download is at real size in centimetres (13.5 × 25.8 × 8.3 cm; the L3Harris datasheet gives 5.3 × 10.15 × 3.4 in), so only the unit changed. Textures written out as PNG with the radio as prefix (`prc119f_main`, the download's `RT-1527`).

| Part | What it is | Faces |
| --- | --- | --- |
| `body` | the case and front panel | 35,977 |
| `display` | the display glass, two faces cut out of the body for the radio window | 2 |
| `knob_fctn` | function switch (FCTN) | 119 |
| `key_01` to `key_16` | the keypad keys | 94 each |
| `battery_cover`, `side_button` | a side plate and a button on the side | 302 / 224 |

Changes from the download: turned 180° so the panel faces +Y, centred on its footprint; FBX hierarchy and empties removed.

### AN/PRC-150(C)

Imported through Blender's Sketchfab integration and scaled to the real radio's size. The radio lies on its back so that its control panel (on the real radio's top end) faces +Y; the width includes the handles. Textures written out as PNG with the radio as prefix: `prc150_main` (with an emissive map, unused) and `prc150_screen`.

| Part | What it is | Faces |
| --- | --- | --- |
| `body` | the case and battery box | 2,484 |
| `display` | the display glass (screen material) | 10 |
| `key_pad` | the 14 keypad keys, one loose part group per key | 1,288 |
| `rocker_volume`, `rocker_preset` | the volume and PRESET rockers either side of the keypad | 108 each |
| `knob_fctn` | function switch | 110 |
| `handles` | the carrying handles (left out of the radio window) | 1,720 |
| `detail_01` to `detail_81` | connectors, screws and other small parts | 3,712 |

### PRC-2080+

Imported through Blender's Sketchfab integration and scaled to the real radio's length with battery (248 mm); the download is a little narrower than the datasheet (94 against about 110 mm). Turned so the top panel faces +Y, the radio lying on its back. The display glass (an untextured plane in front of the display) is left out. Textures written out as PNG with the radio as prefix: `prc2080_body`, `prc2080_panel` and `prc2080_metal` (the download's `Material01`, `Material02` and `MetalMat`).

| Part | What it is | Faces |
| --- | --- | --- |
| `body` | the case, the top panel plate and the frames around display and keys | 3,949 |
| `battery` | the battery | 648 |
| `clip` | the battery latch | 1,822 |
| `display` | the display, two faces | 2 |
| `key_pad` | the four keys (SEC, HOP, CHAN up/down), one loose part per key | 264 |
| `knob_volume` | volume knob | 245 |
| `antenna`, `antenna_base` | the antenna connector and its base | 820 / 320 |
| `connector` | the audio connector | 1,600 |
| `screws` | the panel and battery screws | 1,056 |

### PRC-2080+ keypad handset

Modelled in Blender for this mod, not downloaded: no model of the handset was found under a licence the mod can use. Shape and key layout follow the Barrett PRC-2080+ brochure (photo and dimension drawing: 56 mm wide at the earpiece, 63 mm at the mouthpiece, 44 mm deep, 85 mm at the mouthpiece). It stands upright with the keypad facing +Y; the coiled cord is left out. One material, `prc2080_handset`, with `prc2080_handset_baseColor.png` drawn by `tools/prc2080_handset_texture.py` (key legends, grille holes, plain colours; the small labels of keys 4 and 5 aren't readable in the brochure and are left out).

| Part | What it is | Faces |
| --- | --- | --- |
| `body_ear`, `body_shaft`, `body_foot` | the handset shell, cut in three so the radio window can show the shaft with the keypad alone: earpiece, shaft, mouthpiece foot | 221 / 78 / 178 |
| `keypad_mat` | the rubber mat under the keys | 29 |
| `handset_keys` | the 22 keys (named apart from the radio's `key_pad`, as both are in the radio window), one loose part per key: CLR, SEC, HOP / 1-9 / `*`, 0, `#` / up, LOCK, vol+ / SELCALL / down, FUNCTION, vol- | 902 |
| `grille_ear`, `grille_mouth` | the earpiece and mouthpiece grilles | 1 each |
| `ptt` | the push-to-talk bar on the side (+X, the left seen from the front) | 50 |

### SEM 35 and its backpack

Imported through Blender's Sketchfab integration. The download is the backpack with the radio strapped on, as two meshes with a texture set each: the radio and the backpack (straps, pad and pouch), so they split cleanly. The radio is closed on all sides without the backpack, and its texture has no shadows of the straps. Textures written out as PNG: `sem35_main` (the download's `portable_army_radio`) and `sem35_backpack` (`army_backpack`).

Scaled so the radio is the real radio's width (270 mm, radiomuseum.org). The download's proportions were kept, so the radio's case is thicker and lower than the real one's 270 × 125 × 360 mm (about 270 × 161 × 230 mm without antenna and handles). The radio stands upright, panel up, front (the handset side) +Y; its knobs, readout and antenna are cut out of the download's mesh by their loose parts.

| Part | What it is | Faces |
| --- | --- | --- |
| `body` | case, panel, handles, handset and the other controls | 25,044 |
| `display` | the frequency readout's window | 244 |
| `knob_power` | power switch (AUS / 24V / EB) | 900 |
| `knob_mhz`, `knob_step` | the wing knobs either side of "MHz": whole MHz (left) and the digits after the comma (right) | 494 each |
| `knob_volume` | the bar knob left of it | 366 |
| `antenna` | the whip and its foot | 670 |

`sem35_backpack.blend` holds the backpack alone (`backpack`, 59,060 faces), in the same scale, radio side +Y. The radio sat 0.162 m in front of its centre and 0.183 m up from its bottom; `tools/build_models.py` puts it back there for the worn backpack (`SEM35_WORN_RADIO`).

### PRC-2080+ twin vehicle dock

Imported through MCP for Blender's Sketchfab source (2026-12-09). The download names no real radio, but it is the PRC-2080+'s real 50 W mobile package twice over: two identical stacks (a finned 50 W amplifier, a control box, and a docking station labelled "Barrett PRC-2080+ VHF docking station" with a PRC-2080+ pushed in on its back, top panel out) on a shock-mounted tray, with a keypad handset in a holder on the left. One material, `prc2080_station`, with a 2048² base colour only, written out as PNG unchanged (`prc2080_station_baseColor.png`); the download multiplies it by a 0.59 grey (its glTF base colour factor), which the game texture doesn't, so it looks lighter in game than on Sketchfab.

Changes from the download:

- Turned 180° so the front faces +Y, and 10° more about Z (the download stood at an angle: its long edges ran at 80°); centred on its tray's footprint; glTF empties removed.
- Its two radios cut out: on each stack the loose parts inside the radio's box (77 × 44 mm, 57 mm deep: panel plate, display, knob, keys, connectors, the box's sides), 2,408 faces each. The docking station's bay behind them is closed (walls and a back), so an empty dock shows an empty bay.
- Scaled by 1.17 so the bays (81 × 47 mm in the download) take the mod's PRC-2080+ (82 × 54 mm): they are now 95 × 55 mm. The download was small anyway (its handset about 0.15 m, the real one 232 mm).

| Part | What it is | Faces |
| --- | --- | --- |
| `dock_left` | the left stack seen from the front (+X), with the handset, its holder and three stub antennas; its bay centred at x 0.1354 | 22,717 |
| `dock_right` | the right stack (-X), its bay centred at x -0.0866 | 18,352 |

`tools/build_models.py` puts a PRC-2080+ in each bay (`prc2080_station`): on its back, top panel to the front where the download's panel was, without battery and latch, which would reach out of the dock's back.

### AN/PRQ-7

Imported through MCP for Blender's Sketchfab source (2026-12-12). The download names only "CSEL"; its size, controls and lettering are the Boeing AN/PRQ-7's. It came as three meshes (radio, battery, antenna) with one material; at 200 mm overall height it has the real radio's size (198 × 81 × 41 mm). Textures written out as PNG unchanged: `prq7_main` (the download's `Mat_CSEL`).

| Part | What it is | Faces |
| --- | --- | --- |
| `body` | the case, with the display's bezel | 788 |
| `display` | the LCD, a copy of the case's faces there, 0.05 mm in front of them, for the radio window | 10 |
| `key_help`, `key_up`, `key_main`, `key_left`, `key_down`, `key_right`, `key_back`, `key_enter`, `key_pwr`, `key_imm` | the front keys, their lettering on the texture | 36 each |
| `volume_panel` | the VOL + / VOL - keys on the right side | 366 |
| `key_volup`, `key_voldown` | copies of the panel's faces over the two keys, 0.05 mm in front of them, for the radio window | 16 / 11 |
| `speaker`, `zeroize_flap`, `side_panel`, `screws` | speaker cover, ZEROIZE flap, a plate on the left side, screws | 140 / 40 / 122 / 432 |
| `audio_connectors`, `antenna_connector` | the two audio jacks (right) and the antenna connector (left) | 178 / 214 |
| `battery`, `battery_clip` | the battery and the clip holding the antenna's end | 260 / 40 |
| `antenna` | the flexible strap antenna, folded round the battery into the clip | 280 |

Changes from the download: turned 180° so the front faces +Y, origin at the bottom centre; split into its loose parts; the second UV map and the empties removed.

What the other downloads hold (checked in Blender on 2026-12-05):

| Download | Triangles | Parts | Textures |
| --- | --- | --- | --- |
| Falcon II | 9,540 | 86: body, handles (a curve), every key, knobs, connectors, display | one set, 4096²: base colour, metallic/roughness, normal, emissive; display 2048×1024 |
| PRC-2080 | 10,728 | 19: body, the four keys as one mesh, knob, screws, display glass | three sets, 4096²: base colour, metallic/roughness, normal; the glass untextured |

Notes:

- Falcon II: the display texture is a blurred blue patch up close (the dialog draws its own LCD). The Harris logo is on the keypad panel.
- PRC-2080: the four keys (SEC, HOP, CHAN up/down) are one mesh; the radio window finds them by loose parts.

## Promo images

`python tools/promo/build_promo.py [shot ...]` renders the Workshop preview and gallery, the README banner (`img/*.jpg`), the launcher picture (`img/picture_co.paa`) and the logo (`img/icon_ca.paa`, also `docs/icon.png` for the docs site) with Cycles, from the same entities as the models: the five radios standing on a dark table, the larger ones panels up: the AN/PRC-150(C) behind with the SEM 35 to its right, the AN/PRC-119F, AN/PRQ-7 and PRC-2080+ in front, the PRC-2080+'s keypad handset lying next to it (the overview, `gallery_1_overview`, has its own `place` list with the SEM 35 on the left), the SEM 35 in its backpack on its own (`gallery_5_sem35`), the AN/PRQ-7 on its own (`gallery_6_prq7`), close-ups of each panel from behind the radio so the lettering reads the right way up, and the PRC-2080+ alone for the logo. `tools/promo/shots.json` holds the scene layout, lights and one camera per shot; shots with a `title` get the mod name drawn on (Bahnschrift). `scene.py` is M3TR Radio Suite's, unchanged. The images are renders, not in-game footage, and the Workshop description says so. Re-run it after model changes that show in the shots.

## Docs pictures

`python tools/build_docs_pictures.py [radio ...]` draws the labelled radio windows for the docs into `docs/images/<radio>_controls.png` and `<radio>_controls_dark.png` (transparent, in the colours of the docs' light and dark theme from `docs/stylesheets/extra.css`; the pages show one each with `#only-light` / `#only-dark`): the window picture with its knob picture at rest and the display's home screen in Arma's `LCD14` font and the dialog's colours (the font is unpacked from the game's `uifonts_f_data.pbo`; set `ARMA3` to the game folder), with a blue heading and a short text at the side and a thin line to each control. Controls in another font (the SEM 35's readout in Purista) are drawn in Windows' Bahnschrift, a DIN font like Purista, with their own colours and cell backgrounds. The lines' ends come from the generated `gui_layout.hpp`; the labels and where their lines turn are set by hand in the script's `RADIOS`. Re-run it after the `gui` step of `build_models.py`. The script is M3TR Radio Suite's, adapted to this mod's dialogs.

## Candidates not used

- **Military Radio** (curichenkow): Simon Fuchs' tutorial model ("Military Radio – Modeling & Texturing Complete Edition"), republished; its labels are made up and the tutorial's redistribution terms are unclear.
- **Leopard Military Radio** (kristineteksle and others): an invented radio from a college assignment, 78k triangles, handset and cables attached.
