"""Draw the PRC-2080+ keypad handset's texture: key legends, grilles and plain colours.

The handset is modelled in assets/entities/prc2080_handset.blend, not downloaded, so its
texture is drawn here. Run from the repository root, then rebuild the models:

    python tools/prc2080_handset_texture.py

Writes assets/textures/prc2080_handset_baseColor.png. The handset's UVs map each key top to its
cell (KEYS order, CELL_COLUMNS per row) and the other faces into the plain areas (PLAIN), so a
change to the layout here needs the UVs redone in the .blend.
"""

import os

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "textures", "prc2080_handset_baseColor.png")
SIZE = 1024
FONT = r"C:\Windows\Fonts\bahnschrift.ttf"

WHITE = (225, 225, 220)
RED = (205, 45, 40)
KEY = (30, 30, 30)

# Keys as on the handset (Barrett PRC-2080+ brochure), top to bottom, left to right:
# name, size in mm (w, h), small red label above, main legend, main legend colour.
# The small labels of 4 and 5 are not readable in the brochure and are left out.
KEYS = [
    ("clr", (13, 6.5), None, "CLR", RED), ("sec", (13, 6.5), None, "SEC", RED), ("hop", (13, 6.5), None, "HOP", RED),
    ("1", (13, 6.5), "PWR", "1", WHITE), ("2", (13, 6.5), "FCS", "2", WHITE), ("3", (13, 6.5), "SCL", "3", WHITE),
    ("4", (13, 6.5), None, "4", WHITE), ("5", (13, 6.5), None, "5", WHITE), ("6", (13, 6.5), "ANT", "6", WHITE),
    ("7", (13, 6.5), None, "7", WHITE), ("8", (13, 6.5), None, "8", WHITE), ("9", (13, 6.5), None, "9", WHITE),
    ("star", (13, 6.5), None, "*", WHITE), ("0", (13, 6.5), None, "0", WHITE), ("hash", (13, 6.5), None, "#", WHITE),
    ("up", (12, 8), None, "up", WHITE), ("lock", (9, 4.5), None, "LOCK", RED), ("volup", (12, 8), None, "vol+", WHITE),
    ("selcall", (15, 5.5), None, "SELCALL", WHITE),
    ("down", (12, 8), None, "down", WHITE), ("function", (13, 5.5), None, "FUNCTION", RED), ("voldown", (12, 8), None, "vol-", WHITE),
]
CELL = (160, 80)
CELL_COLUMNS = 6
CELL_ORIGIN = (32, 32)
# Plain areas, pixel boxes [x0, y0, x1, y1] (y down) and colour; "grille" gets holes.
PLAIN = {
    "grille": ([0, 768, 256, 1024], (22, 22, 22)),
    "body": ([256, 768, 512, 1024], (38, 38, 37)),
    "key": ([512, 768, 768, 1024], KEY),
    "mat": ([768, 768, 1024, 1024], (44, 45, 43)),
}


def cell_box(index):
    col, row = index % CELL_COLUMNS, index // CELL_COLUMNS
    x0, y0 = CELL_ORIGIN[0] + col * CELL[0], CELL_ORIGIN[1] + row * CELL[1]
    return [x0, y0, x0 + CELL[0], y0 + CELL[1]]


def legend(size, small, main, colour):
    # Drawn at the key's own aspect (40 px per mm) and squeezed into the cell afterwards
    w, h = int(size[0] * 40), int(size[1] * 40)
    img = Image.new("RGB", (w, h), KEY)
    draw = ImageDraw.Draw(img)
    cx, cy = w / 2, h / 2
    if main in ("up", "down"):
        s = h * 0.28
        tip = -s if main == "up" else s
        draw.polygon([(cx - s, cy - tip * 0.7), (cx + s, cy - tip * 0.7), (cx, cy + tip * 0.9)], fill=colour)
    elif main in ("vol+", "vol-"):
        s = h * 0.16
        x = cx - s * 2.2
        draw.rectangle([x - s * 0.6, cy - s * 0.6, x, cy + s * 0.6], fill=colour)
        draw.polygon([(x, cy - s * 0.6), (x + s * 1.2, cy - s * 1.5), (x + s * 1.2, cy + s * 1.5), (x, cy + s * 0.6)], fill=colour)
        t = s * 0.35
        px = x + s * 3.2
        draw.rectangle([px - s, cy - t, px + s, cy + t], fill=colour)
        if main == "vol+":
            draw.rectangle([px - t, cy - s, px + t, cy + s], fill=colour)
    else:
        main_h = h * (0.42 if small else 0.5)
        if len(main) > 4:
            main_h = min(main_h, w * 1.6 / len(main))
        font = ImageFont.truetype(FONT, int(main_h))
        y = cy + (h * 0.14 if small else 0)
        draw.text((cx, y), main, font=font, fill=colour, anchor="mm")
        if small:
            draw.text((cx, h * 0.24), small, font=ImageFont.truetype(FONT, int(h * 0.24)), fill=RED, anchor="mm")
    return img


def main():
    img = Image.new("RGB", (SIZE, SIZE), KEY)
    draw = ImageDraw.Draw(img)
    for box, colour in PLAIN.values():
        draw.rectangle(box, fill=colour)
    # Grille: rows of round holes in the grille area
    x0, y0, x1, y1 = PLAIN["grille"][0]
    for row, y in enumerate(range(y0 + 12, y1 - 6, 16)):
        for x in range(x0 + 12 + (row % 2) * 8, x1 - 6, 16):
            draw.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(6, 6, 6))
    for index, (_, size, small, main_text, colour) in enumerate(KEYS):
        box = cell_box(index)
        img.paste(legend(size, small, main_text, colour).resize(CELL, Image.LANCZOS), box[:2])
    img.save(OUT)
    print(OUT)


if __name__ == "__main__":
    main()
