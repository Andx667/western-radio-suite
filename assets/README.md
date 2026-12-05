# Source assets

Blender sources for the radios. These files are not packed into the mod; `tools/build_models.py` builds the P3Ds, PAAs and rvmats in `addons/<component>/data/` from them (see the script's docstring and M3TR Radio Suite's `assets/README.md`, whose pipeline this is).

## Credits

All models come from Sketchfab and must be credited wherever the mod is published.

| Model | Original | Author | Licence |
| --- | --- | --- | --- |
| AN/PRC-119F | [RT-1523 Military Radio](https://sketchfab.com/3d-models/rt-1523-military-radio-1e54994c204445448bf5c51d17bab285) | skyline5gtr | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| AN/PRC-150(C) | [Harris Falcon 2 Military Radio](https://sketchfab.com/3d-models/harris-falcon-2-military-radio-b460053272df4bd7803174069680fc24) | Arbuzz747 | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| PRC-2080+ | [radio pcr-2080](https://sketchfab.com/3d-models/radio-pcr-2080-2db2e5a513f74ce2b0f15b278b7543b5) | VFX Stevenz | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |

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

None built yet; each radio gets a section here (parts, faces, changes from the download) when its entity is made. See Russian Radio Suite's `assets/README.md` for examples.

What the downloads hold (checked in Blender on 2026-12-05; all three scaled at import, so the sizes still have to be set from the real radios):

| Download | Triangles | Parts | Textures |
| --- | --- | --- | --- |
| RT-1523 | 38,128 (35,979 in the body) | 20: body, function knob, 17 keys, a side plate | one set, 4096²: base colour, metallic/roughness, normal |
| Falcon II | 9,540 | 86: body, handles (a curve), every key, knobs, connectors, display | one set, 4096²: base colour, metallic/roughness, normal, emissive; display 2048×1024 |
| PRC-2080 | 10,728 | 19: body, the four keys as one mesh, knob, screws, display glass | three sets, 4096²: base colour, metallic/roughness, normal; the glass untextured |

Notes:

- RT-1523: the ASIP receiver-transmitter (RT-1523E/F), whose battery sits inside, so there is no battery box to add; `Battery001` is a plate on the side. The material and body are named "RT-1527" in the download.
- Falcon II: the display texture is a blurred blue patch up close (the dialog draws its own LCD). The Harris logo is on the keypad panel.
- PRC-2080: the four keys (SEC, HOP, CHAN up/down) are one mesh and need splitting by loose parts for the radio window.

## Promo images

`python tools/promo/build_promo.py [shot ...]` renders the Workshop preview and gallery, the README banner (`img/*.jpg`), the launcher picture (`img/picture_co.paa`) and the logo (`img/icon_ca.paa`, also `docs/icon.png` for the docs site) with Cycles, from the same entities as the models: the radios on a dark table (shots to be set up for this mod's radios). `tools/promo/shots.json` holds the scene layout, lights and one camera per shot; shots with a `title` get the mod name drawn on (Bahnschrift). `scene.py` is M3TR Radio Suite's, unchanged. The images are renders, not in-game footage, and the Workshop description says so. Re-run it after model changes that show in the shots.

## Candidates not used

- **Military Radio** (curichenkow): Simon Fuchs' tutorial model ("Military Radio – Modeling & Texturing Complete Edition"), republished; its labels are made up and the tutorial's redistribution terms are unclear.
- **Leopard Military Radio** (kristineteksle and others): an invented radio from a college assignment, 78k triangles, handset and cables attached.
