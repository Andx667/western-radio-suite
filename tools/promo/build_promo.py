"""Render the promo images (Workshop preview and gallery, README banner) into img/.

Run from the repository root:

    python tools/promo/build_promo.py [shot ...]

Builds the tabletop scene in Blender (scene.py) from the same source entities and parts as
tools/build_models.py, so the images follow model changes. Shots and the scene layout are in
shots.json; shots with a "title" get the mod name drawn on, shots with a "paa" are written as that PAA
for mod.cpp (logo and picture; the transparent logo also as docs/icon.png for the docs site). Needs Blender (see
build_models.py) and Pillow; the title font is Windows' Bahnschrift.
"""

import argparse
import json
import os
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import build_models as bm  # noqa: E402

IMG = os.path.join(bm.ROOT, "img")
FONT = r"C:\Windows\Fonts\bahnschrift.ttf"
TITLE, SUBTITLE = "WESTERN RADIO SUITE", "SINCGARS, Falcon II, PRC-2080+, SEM 35 and CSEL for ACRE2"

# Scene items -> parts, taken from the model specs
ITEMS = {
    "prc119f": bm.MODELS["prc119f"]["parts"],
    "prc150": bm.MODELS["prc150"]["parts"],
    "prc2080": bm.MODELS["prc2080"]["parts"],
    "prc2080_handset": [["prc2080_handset", [0, 0, 0], 0]],
    "prq7": bm.MODELS["prq7"]["parts"],
    # The SEM 35 on the table without its antenna, like the others; its backpack with the radio in
    # it as worn (the antenna standing up)
    "sem35": [["sem35", [0, 0, 0], 0, bm.SEM35_PANEL]],
    "sem35_backpack": bm.MODELS["sem35_backpack"]["parts"],
}


def render(name, scene, shot, tmp):
    job = dict(scene, **shot, entities=os.path.join(bm.ASSETS, "entities"), items=ITEMS,
               out=os.path.join(tmp, f"{name}.png"))
    path = os.path.join(tmp, f"{name}.json")
    with open(path, "w") as f:
        json.dump(job, f)
    result = subprocess.run(
        [bm.BLENDER, "--background", "--python-exit-code", "1", "--python", os.path.join(HERE, "scene.py"), "--", path],
        capture_output=True, text=True, timeout=3000,
    )
    if result.returncode != 0 or not os.path.isfile(job["out"]):
        print(result.stdout[-4000:], result.stderr[-4000:])
        raise RuntimeError(f"Blender render failed: {name}")
    return Image.open(job["out"]).convert("RGBA")


def font(size, weight):
    f = ImageFont.truetype(FONT, size)
    f.set_variation_by_name(weight)
    return f


def fade(image, side, length, strength):
    # Darken towards one edge so the title stays readable
    width, height = image.size
    mask = Image.new("L", image.size, 0)
    draw = ImageDraw.Draw(mask)
    steps = int((height if side == "bottom" else width) * length)
    for i in range(steps):
        alpha = int(255 * strength * (1 - i / steps) ** 1.6)
        line = [(0, height - 1 - i), (width, height - 1 - i)] if side == "bottom" else [(i, 0), (i, height)]
        draw.line(line, fill=alpha)
    black = Image.new("RGBA", image.size, (0, 0, 0, 255))
    black.putalpha(mask)
    image.alpha_composite(black)


def title(image, spec):
    fade(image, spec["fade"], spec["fade_length"], spec["fade_strength"])
    x, y, size, anchor = spec["x"], spec["y"], spec["size"], spec["anchor"]
    layer = Image.new("RGBA", image.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    draw.text((x, y), TITLE, font=font(size, "Bold"), fill=(232, 226, 205, 255), anchor=anchor)
    draw.text((x, y + int(size * 1.05)), SUBTITLE, font=font(int(size * 0.36), "SemiLight"),
              fill=(170, 182, 120, 255), anchor=anchor)
    shadow = Image.new("RGBA", image.size, (0, 0, 0, 0))
    shadow.putalpha(layer.getchannel("A").filter(ImageFilter.GaussianBlur(size / 10)))
    image.alpha_composite(shadow)
    image.alpha_composite(layer)


def main(names):
    with open(os.path.join(HERE, "shots.json")) as f:
        spec = json.load(f)
    os.makedirs(IMG, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        for name in names or spec["shots"]:
            shot = dict(spec["shots"][name])
            title_spec = shot.pop("title", None)
            paa = shot.pop("paa", None)
            image = render(name, spec["scene"], shot, tmp)
            if title_spec:
                title(image, title_spec)
            if paa:
                # For the game (mod.cpp): PAA, cropped to the radio and padded square if transparent
                if shot.get("transparent"):
                    image = image.crop(image.getchannel("A").getbbox())
                    side = max(image.size)
                    square = Image.new("RGBA", (side, side), (0, 0, 0, 0))
                    square.paste(image, ((side - image.width) // 2, (side - image.height) // 2))
                    image = square.resize((512, 512), Image.LANCZOS)
                    image.save(os.path.join(bm.ROOT, "docs", "icon.png"))
                png = os.path.join(tmp, f"{name}_paa.png")
                image.save(png)
                bm.to_paa(png, os.path.join(IMG, paa))
                continue
            path = os.path.join(IMG, f"{name}.jpg")
            # The Workshop takes preview images up to 1 MB
            image.convert("RGB").save(path, quality=90)
            print(os.path.relpath(path, bm.ROOT), round(os.path.getsize(path) / 1e6, 2), "MB")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Render the promo images into img/.")
    parser.add_argument("shots", nargs="*", help="shots to render (default: all, see shots.json)")
    main(parser.parse_args().shots)
