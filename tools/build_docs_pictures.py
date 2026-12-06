"""Draw the labelled radio window pictures for the docs (docs/images/<radio>_controls.png).

Run from the repository root after the gui step of build_models.py:

    python tools/build_docs_pictures.py [radio ...]

Each picture is the radio's window as the game shows it: the window picture, its knob pictures
and the display's home screen in Arma's LCD14 font and the dialog's colours, with labels: a blue
heading and a short text at the side, and a thin line from there to the control (straight, or
with one turn). Positions come from the generated gui_layout.hpp, so the lines follow the build.
Each picture is written twice on a transparent background, in the colours of the docs' light and
dark theme (<radio>_controls.png, <radio>_controls_dark.png). Needs Pillow, Arma 3 Tools
(ImageToPAA, BankRev, see build_models.py), the game (ARMA3, for the font) and Windows' Arial.
From M3TR Radio Suite's tool of the same name.
"""

import argparse
import os
import re
import struct
import subprocess
import tempfile

import numpy as np
from PIL import Image, ImageDraw, ImageFont

import build_models as bm

ARMA3 = os.environ.get("ARMA3", r"E:\SteamLibrary\steamapps\common\Arma 3")
BANKREV = os.path.join(bm.A3_TOOLS, "BankRev", "BankRev.exe")
OUT = os.path.join(bm.ROOT, "docs", "images")
FONT, FONT_BOLD = r"C:\Windows\Fonts\arial.ttf", r"C:\Windows\Fonts\arialbd.ttf"
# File suffix -> heading and ink colour: the docs theme's link blues (docs/stylesheets/extra.css)
# with black, and for the dark theme (shown with #only-dark) its lighter blue with light grey
VARIANTS = {"": ((26, 117, 168), (20, 20, 20)), "_dark": ((88, 182, 228), (215, 218, 205))}
# Label column width, line width
COLUMN, LINE = 330, 2

# Per radio: the window picture's scale, the home screen's field values, the knob pictures at
# their default position (region, picture in data/ui/knobs) and the labels. A label: side
# ("left"/"right"), the y of its line (fraction of the window picture, or a target to take it
# from; outside the radio for a label above or below it), heading, text, and what the line points
# at: a region of gui_layout.hpp, "key:<name>" or [x, y] (fractions of the window picture),
# optionally with an offset [dx, dy] in fractions. The line runs from the label to the target's
# x, then straight to it; give labels on one side x turns that don't cross.
RADIOS = {
    "prc119f": {
        "scale": 0.75,
        "values": {"power": "5W", "channel2": "01", "frequency": "36.000", "rxtx": "RX"},
        "knobs": [("volume", "volume_1")],
        "labels": [
            ["left", "display", "Display", "Home screen and menu pages", [0.33, 0.409]],
            ["left", "volume", "Function switch (FCTN)", "Click: on (SQ ON) or off (OFF)", "volume"],
            ["left", 0.79, "MENU CLR", "Menu, next page; delete digit", "key:menu"],
            ["left", 0.92, "Number keys", "Digits on the menu pages", "key:0"],
            ["right", "key:freq", "FREQ", "Frequency page", "key:freq"],
            ["right", 0.79, "ERF OFST, TIME, BATT CALL", "Nothing (not in ACRE2)", "key:batt"],
            ["right", 0.92, "STO", "Confirm input", "key:sto"],
        ],
    },
    "prc150": {
        "scale": 0.85,
        "values": {"power": "10W", "channel2": "01", "frequency": "36.000", "rxtx": "RX"},
        "knobs": [("power", "power_1")],
        "labels": [
            ["left", "display", "Display", "Home screen and menu pages", [0.336, 0.418]],
            ["left", "volume", "Volume rocker", "Left click up, right click down", "volume"],
            ["left", 1.08, "Number keys", "Digits on the menu pages", "key:8"],
            ["right", -0.08, "◄  ►", "► menu, next page; ◄ home", "key:right"],
            ["right", "power", "Function switch", "Click: on (PT) or off (OFF)", "power"],
            ["right", 1.0, "PRESET rocker", "Left click next channel,\nright click previous", "channel"],
            ["right", 1.2, "CLR and ENT", "CLR deletes a digit,\nENT confirms input", "key:ent"],
        ],
    },
    "prc2080": {
        "scale": 1.0,
        "values": {"power": "5W", "channel2": "01", "frequency": "36.000", "rxtx": "RX"},
        "knobs": [("volume", "volume_4")],
        "labels": [
            ["left", 0.02, "Display", "Home screen and menu pages", [0.372, 0.36]],
            ["left", "volume", "Volume knob", "Left click up, right click down;\nall the way down switches off", "volume"],
            ["left", 1.04, "CHAN ▲ / ▼", "Home: next / previous channel;\nmenu: previous / next page", "key:down"],
            ["right", 0.02, "CLR", "Delete the last digit", "key:clr"],
            ["right", "key:6", "Number keys", "Digits on the menu pages", "key:6"],
            ["right", "key:hash", "#", "Confirm input", "key:hash"],
            ["right", "key:volup", "Volume keys", "Up / down, not below the lowest step", "key:volup"],
            ["right", 1.04, "FUNCTION", "Menu, next page", "key:function"],
            ["right", 1.14, "▲ / ▼", "Like CHAN ▲ / ▼", "key:hdown"],
        ],
    },
}


def macros(path):
    text = open(path, encoding="utf-8").read()
    values = {name: float(value) for name, value in re.findall(r"#define (\w+) ([\d.]+)\r?\n", text)}
    keys = re.search(r"#define \w*KEYS (\{.*\})", text)
    parsed = {}
    if keys:
        for name, *box in re.findall(r'\{"(\w+)", ([\d.]+), ([\d.]+), ([\d.]+), ([\d.]+)\}', keys.group(1)):
            parsed[name] = [float(v) for v in box]
    return values, parsed


def to_png(paa, png):
    subprocess.run([bm.IMAGE_TO_PAA, paa, png], check=True, capture_output=True)
    return Image.open(png).convert("RGBA")


def colour(text):
    # Config colour {r, g, b, a} (0-1) -> RGB
    return tuple(round(float(v) * 255) for v in text.split(",")[:3])


class Lcd14:
    # Arma's LCD14 font (lcd46: the largest size), from the game's uifonts_f_data.pbo. The glyph
    # table holds per glyph: index (character - 32), sheet, x, y, width, height, advance.
    CELL = 71

    def __init__(self, tmp):
        subprocess.run([BANKREV, "-f", tmp, os.path.join(ARMA3, "Addons", "uifonts_f_data.pbo")], check=True, capture_output=True)
        folder = os.path.join(tmp, "uifonts_f_data", "fonts", "lcd14")
        raw = open(os.path.join(folder, "lcd46.fxy"), "rb").read()
        records = (struct.unpack_from("<7H", raw, 8 + 14 * i) for i in range((len(raw) - 8) // 14))
        self.glyphs = {r[0] + 32: r[1:] for r in records}
        self.sheets = {}
        self.folder, self.tmp = folder, tmp

    def glyph(self, c):
        if c == " ":
            # No advance in the table; the game leaves a gap about a character wide
            return None, self.glyphs[ord("0")][5]
        sheet, x, y, w, h, advance = self.glyphs[ord(c)]
        if sheet not in self.sheets:
            name = f"lcd46-{sheet:02d}"
            self.sheets[sheet] = to_png(os.path.join(self.folder, name + ".paa"), os.path.join(self.tmp, name + ".png"))
        return self.sheets[sheet].crop((x, y, x + w, y + h)), advance

    def width(self, text, size):
        return sum(self.glyph(c)[1] for c in text) * size / self.CELL

    def draw(self, canvas, text, x, top, size, ink):
        # size: the font size (sizeEx) in px, which the game maps to the glyph cell's height
        k = size / self.CELL
        for c in text:
            glyph, advance = self.glyph(c)
            if glyph is not None:
                glyph = glyph.resize((max(1, round(glyph.width * k)), max(1, round(glyph.height * k))), Image.LANCZOS)
                layer = Image.new("RGBA", glyph.size, ink + (0,))
                layer.putalpha(glyph.getchannel("A"))
                canvas.alpha_composite(layer, (round(x), round(top)))
            x += advance * k


def draw_lcd(canvas, font, dialog, display, values):
    # The lit display (the Screen control's background) and the home screen's controls of the
    # dialog: class X: Base {LCD_POS(x, y, w, h); key = value; ...};
    text = open(dialog, encoding="utf-8").read()
    ink = colour(re.search(r"class GVAR\(LcdText\): EGVAR\(common,LcdText\) \{\s*colorText\[\] = \{([^}]*)\}", text).group(1))
    screen = colour(re.search(r"class Screen: GVAR\(LcdText\) \{\s*colorBackground\[\] = \{([^}]*)\}", text).group(1))
    dx, dy, dw, dh = display
    width, height = canvas.size
    ImageDraw.Draw(canvas).rectangle([dx * width, dy * height, (dx + dw) * width, (dy + dh) * height], fill=screen)
    classes = {}
    for name, base, body in re.findall(r"class (\w+): ([\w(),]+) \{(LCD_POS\([^}]*)\};", text):
        props = dict(classes.get(base, {}))
        props["pos"] = [float(v) for v in re.search(r"LCD_POS\(([^)]*)\)", body).group(1).split(",")]
        props.update({k: v.strip().strip('"') for k, v in re.findall(r"(\w+) = ([^;]+);", body)})
        classes[name] = props
    for props in classes.values():
        if props.get("wrs_page", "home") != "home":
            continue
        fx, fy, fw, fh = props["pos"]
        left, top = (dx + fx * dw) * width, (dy + fy * dh) * height
        w, h = fw * dw * width, fh * dh * height
        value = values.get(props.get("wrs_field", ""))
        # Like renderGui: an empty field shows the control's own text (e.g. PT)
        label = props.get("text", "") if value in (None, "") else props.get("wrs_format", "%1").replace("%1", str(value))
        x = {0: left, 1: left + w - font.width(label, h), 2: left + (w - font.width(label, h)) / 2}[int(props.get("style", 0))]
        font.draw(canvas, label, x, top, h, ink)


def window_picture(name, spec, font, tmp):
    addon = os.path.join(bm.ROOT, "addons", name)
    ui = os.path.join(addon, "data", "ui")
    regions, keys = macros(os.path.join(addon, "gui_layout.hpp"))
    region = {r[4:-2].lower() for r in regions if r.startswith("GUI_") and r.endswith("_X")}
    region = {r: [regions[f"GUI_{r.upper()}_{a}"] for a in "XYWH"] for r in region}
    canvas = to_png(os.path.join(ui, f"wrs_{name}_gui_ca.paa"), os.path.join(tmp, "gui.png"))
    size = canvas.size
    for key, frame in spec["knobs"]:
        x, y, w, h = region[key]
        layer = to_png(os.path.join(ui, "knobs", f"{frame}_ca.paa"), os.path.join(tmp, frame + ".png"))
        layer = layer.resize((round(w * size[0]), round(h * size[1])), Image.LANCZOS)
        canvas.alpha_composite(layer, (round(x * size[0]), round(y * size[1])))
    draw_lcd(canvas, font, os.path.join(addon, "RscRadioDialog.hpp"), region["display"], spec["values"])
    kx, ky, kw, kh = region["keypad"]
    for key, (x, y, w, h) in keys.items():
        region[f"key:{key}"] = [kx + x * kw, ky + y * kh, w * kw, h * kh]
    return canvas, region


def centre(region, target, offset=(0, 0)):
    if isinstance(target, list):
        return target
    x, y, w, h = region[target]
    return [x + w / 2 + offset[0], y + h / 2 + offset[1]]


def build(name):
    spec = RADIOS[name]
    scale = spec["scale"]
    with tempfile.TemporaryDirectory() as tmp:
        font = Lcd14(tmp)
        window, region = window_picture(name, spec, font, tmp)
    # Crop the window picture to the radio
    alpha = np.asarray(window)[:, :, 3] > 8
    ys, xs = np.nonzero(alpha.any(axis=1))[0], np.nonzero(alpha.any(axis=0))[0]
    box = (xs[0], ys[0], xs[-1] + 1, ys[-1] + 1)
    radio = window.crop(box)
    radio = radio.resize((round(radio.width * scale), round(radio.height * scale)), Image.LANCZOS)
    W, H = window.size

    def to_canvas(fx, fy):
        return (fx * W - box[0]) * scale + COLUMN, (fy * H - box[1]) * scale + top

    labels = []
    for side, line_y, heading, text, target, *offset in spec["labels"]:
        tx, ty = centre(region, target, offset[0] if offset else (0, 0))
        if isinstance(line_y, str):
            line_y = centre(region, line_y)[1]
        labels.append((side, line_y, heading, text, tx, ty))
    heading_font, text_font = ImageFont.truetype(FONT_BOLD, 21), ImageFont.truetype(FONT, 17)
    text_height = lambda t: 26 + 21 * (t.count("\n") + 1)  # noqa: E731
    above = max([0] + [text_height(t) - ((ly * H - box[1]) * scale) + 10 for _, ly, _, t, _, _ in labels])
    below = max([0] + [((ly * H - box[1]) * scale) - radio.height + 16 for _, ly, _, _, _, _ in labels])
    top = round(max(above, 20))
    size = (radio.width + 2 * COLUMN, round(top + radio.height + max(below, 20)))
    # Headings and ink (text, lines) as masks, coloured per variant below
    headings, ink = Image.new("L", size), Image.new("L", size)
    draw_headings, draw_ink = ImageDraw.Draw(headings), ImageDraw.Draw(ink)
    for side, line_y, heading, text, tx, ty in labels:
        x, y = to_canvas(tx, ty)
        _, ly = to_canvas(0, line_y)
        edge = 12 if side == "left" else size[0] - 12
        # Heading and text above the line, at the outer edge
        anchor = "ls" if side == "left" else "rs"
        align = "left" if side == "left" else "right"
        lines = text.split("\n") if text else []
        base = ly - 8 - 21 * len(lines)
        draw_headings.text((edge, base), heading, font=heading_font, fill=255, anchor=anchor)
        for i, line in enumerate(lines):
            draw_ink.text((edge, base + 21 * (i + 1)), line, font=text_font, fill=255, anchor=anchor, align=align)
        draw_ink.line([(edge, ly), (x, ly), (x, y)], fill=255, width=LINE)
    os.makedirs(OUT, exist_ok=True)
    for suffix, (heading_color, ink_color) in VARIANTS.items():
        # Transparent, so the picture sits on the docs page's own background
        canvas = Image.new("RGBA", size, (0, 0, 0, 0))
        canvas.alpha_composite(radio, (COLUMN, top))
        for mask, color in ((ink, ink_color), (headings, heading_color)):
            layer = Image.new("RGBA", size, color)
            layer.putalpha(mask)
            canvas.alpha_composite(layer)
        path = os.path.join(OUT, f"{name}_controls{suffix}.png")
        canvas.save(path, optimize=True)
        print(path, canvas.size)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("radios", nargs="*", default=list(RADIOS))
    for name in parser.parse_args().radios:
        build(name)


if __name__ == "__main__":
    main()
