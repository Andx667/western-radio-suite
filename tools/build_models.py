"""Build the in-game models from the Blender sources in assets/.

Run from the repository root:

    python tools/build_models.py [--only textures,model,icon] [model ...]

For each model it writes into addons/<component>/data/:
- <set>_co/_nohq/_smdi/_as.paa and <set>.rvmat for each texture set the component owns,
  from the PBR textures in assets/textures ("textures")
- wrs_<model>.p3d (MLOD, built by tools/build_models_blender.py inside Blender) ("model")
- ui/wrs_<model>_ca.paa, the inventory picture rendered in Blender ("icon")
- ui/wrs_<model>_gui_ca.paa and ../gui_layout.hpp, the radio GUI background and its click
  regions, for models with a "gui" entry ("gui")

Needs Pillow and numpy, Arma 3 Tools (ImageToPAA) and Blender with the
"Arma 3 Object Builder" extension enabled. Set A3_TOOLS or BLENDER if they
are not in their default locations.
"""

import argparse
import itertools
import json
import os
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "assets")
A3_TOOLS = os.environ.get("A3_TOOLS", r"E:\SteamLibrary\steamapps\common\Arma 3 Tools")
IMAGE_TO_PAA = os.path.join(A3_TOOLS, "ImageToPAA", "ImageToPAA.exe")
BLENDER = os.environ.get("BLENDER", r"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe")

# Texture set name -> (owning component, source texture prefix in assets/textures[, size]).
# A set is built with its owning component; other models can still use it. size lowers the
# texture size for sets that cover a small part. The source can instead be a procedural colour
# ("#(argb,...)"), for source materials without textures: no PAA, the colour is the face texture.
TEXTURE_SETS = {
    "wrs_prc119f": ("prc119f", "prc119f_main"),
    "wrs_prc150": ("prc150", "prc150_main"),
    "wrs_prc150_screen": ("prc150", "prc150_screen", 1024),
    "wrs_prc2080_body": ("prc2080", "prc2080_body"),
    "wrs_prc2080_panel": ("prc2080", "prc2080_panel"),
    "wrs_prc2080_metal": ("prc2080", "prc2080_metal", 1024),
    "wrs_prc2080_station": ("prc2080", "prc2080_station"),
    "wrs_prq7": ("prq7", "prq7_main"),
    "wrs_sem35": ("sem35", "sem35_main"),
    "wrs_sem35_backpack": ("sem35", "sem35_backpack"),
    # Stand-in battery packs (assets/entities/<radio>_battery.blend), plain colours
    "wrs_prc119f_battery": ("prc119f", "#(argb,8,8,3)color(0.16,0.18,0.1,1,CO)"),
    "wrs_prc150_battery": ("prc150", "#(argb,8,8,3)color(0.16,0.18,0.1,1,CO)"),
    "wrs_sem35_battery": ("sem35", "#(argb,8,8,3)color(0.1,0.12,0.09,1,CO)"),
    "wrs_battery_contacts": ("prc119f", "#(argb,8,8,3)color(0.12,0.12,0.12,1,CO)"),
}
# Textures are at most this size (the 4096 sources would make the mod much bigger for detail
# nobody sees on a radio)
MAX_TEXTURE_SIZE = 2048
# Stand-ins for maps a source doesn't have: a flat normal map, no ambient shadow and a plain,
# fairly matte specular (Sketchfab downloads often have only a base colour)
FLAT_NOHQ = "#(argb,8,8,3)color(0.5,0.5,1,1,NOHQ)"
PLAIN_AS = "#(argb,8,8,3)color(1,1,1,1,AS)"
PLAIN_SMDI = "#(argb,8,8,3)color(1,0.15,0.4,1,SMDI)"

# parts: [entity, offset xyz, rotation, objects]. Offsets are in metres, Blender axes (front +Y,
# up +Z), applied after the rotation. Rotation is degrees about Z, or [x, y, z] degrees.
# objects optionally limits the part to source objects whose names start with one of the
# given prefixes. The offsets were measured from the source entities because the split put
# every entity's origin at its own bottom centre.
# materials: source material name -> texture set.
# Boxes for shadow, geometry and fire geometry are [min xyz, max xyz]; without "hull" one box
# around the whole model is used. The antenna box is only used for the shadow.
# cylinders: source objects (name prefixes) that the low LODs draw as a simple cylinder, for
# thin antennas that decimation would otherwise make vanish.
# recenter: move the model so it rests on Z = 0 with its footprint centred (item models).
# lods: [[resolution, decimate ratio], ...] instead of the default visual LODs (VISUAL_LODS in
# build_models_blender.py), for models too big for the default lowest LOD to cast a shadow.
# bone: for worn models (backpacks), the bone of the soldier's skeleton every vertex of the visual
# and shadow LODs moves with; the parts are then placed in the soldier's model space (origin about
# at his hips, his back towards +Y) and the model.cfg class uses OFP2_ManSkeleton.
# icon_view: direction from the model to the camera for the inventory picture; icon_roll
# turns the picture by that many degrees. icon: False for models without one (props).
# selections: named selection -> indices into parts; those parts' faces get the selection in every
# visual LOD, for model.cfg animations (the station's radios, hidden while their rack is empty).
# shadow_box: False leaves out the shadow box, for thin props whose box would cast a solid
# rectangle; they cast their shadow from the lowest visual LOD.
# gui: radio GUI background: the parts to show, the camera direction and the knobs. Optional:
# size [width, height] for a wide picture (default 1024 square), layout (header file name,
# default gui_layout.hpp), prefix (macro prefix, default GUI) and knob_dir (default knobs),
# so one addon can hold several radio windows; light [x, y, z], the direction from the model to
# the sun, for views the default sun (from above) barely reaches.
# keys: clickable keys, source object name prefix -> rows of key names (top to bottom, left to
# right on screen) or "dpad" for a four-way pad; or another model's name to reuse its keys.
# buttons: other clickable parts, region name -> source object name prefixes. They stay in the
# picture; gui_layout.hpp gets their region (e.g. the M3TR's battery quick change button).
# gui_only: the entry only builds a radio window (no textures, model or icon). Each knob
# is its source objects (name prefixes) and one angle per position, in degrees about the
# knob's vertical axis, anticlockwise seen from above, relative to the modelled position. The
# index of a position is the state the radio window shows it for (common renderGui):
# channel = channel index, volume = volume / 0.2, power = 0 off / 1 on. The display region is
# found in the render (the lit LCD).
# A moving part (the MR3000P battery) has "offsets" instead of "angles": one [x, y, z] move in
# metres per frame of its animation, with "hidden" to leave it out of the background (the
# dialog shows or fades its picture instead) and "frame_size" for frames larger than 128 px.
# Its region may reach past the picture; gui_layout.hpp also gets its frame count and, for a
# hidden part, <part>_visible: where it shows at its first position (the dialog's click area).
# A hidden part with "frame": False doesn't count for the picture's framing (an overlay that
# reaches far out, like a whip seen from above), and with "clip": True its region is cut to the
# picture, so it runs out of the window (the MR3000P's antenna). A window whose knobs name
# another model takes only its turning knobs, not its hidden parts.

# Volume knob without a scale (MR3000P): six positions 30 degrees apart, turning clockwise to
# go up. Modelled at position 4, ACRE2's default volume (0.8).
VOLUME_ANGLES = [(4 - i) * 30 for i in range(6)]

# One entry per model, filled in as the radios' assets are imported. The comments above describe
# the keys; Russian Radio Suite's build_models.py has complete examples (a handheld with a keypad
# window, manpacks with knob windows and stations), M3TR Radio Suite's a battery and an antenna.
# AN/PRC-119F (RT-1523E): the function switch (FCTN) is the power switch (wrs_powerSwitch),
# frame 0 at Z/OFF and 1-5 at SQ ON; the download has it near REM. The 16 keys are one object each.
PRC119F_OBJECTS = ("body", "display", "knob_fctn", "key_", "battery_cover", "side_button")

# AN/PRC-150(C) (RF-5800H-MP): the function switch is a power switch of its own ("power" knob,
# frame 0 at OFF, 1 at PT, as modelled); the two rockers either side of the keypad are the volume
# (left) and channel (right, PRESET) buttons; the other 14 keys are one object, one key per group
# of loose parts. The handles are left out of the radio window, which would be twice as wide.
PRC150_PANEL = ["body", "display", "key_pad", "knob_fctn", "rocker_volume", "rocker_preset", "detail_"]

# PRC-2080+: the volume knob is also the power switch (wrs_volumeIsPower), frame 0 off; the four
# keys are one object, one key per loose part. The radio window shows the top panel only;
# "antenna" (antenna connector and its base) and "connector" (audio) are fixed.
PRC2080_PANEL = ["body", "display", "key_pad", "knob_volume", "antenna", "connector", "screws"]
# The keypad handset (modelled for the mod, radio window only): its keypad section stands right of
# the top panel, keys facing the camera like the panel, centred on the panel's height. The whole
# handset (232 mm) would shrink the panel to a quarter of the window.
PRC2080_HANDSET = ["prc2080_handset", [-0.0805, 0.11, -0.103], 0, ["body_shaft", "keypad_mat", "handset_keys", "ptt"]]
# PRC-2080+ station: the download's twin vehicle dock, its own radios cut out, with a PRC-2080+ in
# each of the two bays they left (measured in the entity: left bay centred at x 0.1354, right at
# -0.0866, floor at z 0.0418), top panel to the front where the download's panel was. Without battery
# and latch: the radio with them (248 mm) would reach out of the dock's back.
DOCK_BAYS = (0.1354, -0.0866)

# AN/PRQ-7 (CSEL): each key is an object of its own. The radio window shows the radio without the
# strap antenna folded round it (no controls). The battery under the radio is a hidden part that
# slides off when it is swapped (common's changeBattery); it shrinks the radio in the window by a
# third, the price of a battery that shows.
PRQ7_RADIO = ["body", "display", "key_", "volume_panel", "side_panel", "speaker", "zeroize_flap", "screws",
              "audio_connectors", "antenna_connector"]

# SEM 35: the panel is the top face, front (handset side) +Y. The power switch (AUS / 24V / EB) is
# modelled between AUS and 24V: frame 0 turned to AUS, 1 to 24V; EB isn't used. The two wing knobs
# either side of "MHz" tune the frequency (common's frequency knobs): the left one the whole MHz
# (a frame per last digit, ten positions a full turn), the right one the 250 kHz steps after the
# comma (four positions, 45 degrees apart). The bar knob left of them is the volume (modelled at its
# lowest position). The radio window shows the panel from above without the antenna.
SEM35_PANEL = ["body", "display", "knob_power", "knob_mhz", "knob_step", "knob_volume"]
# The backpack worn: the soldier's back faces +Y in his model space, whose origin is about at his
# hips (checked in game), so the backpack keeps its own orientation (radio outermost, +Y), its pad
# against his back and its top at about shoulder height. The radio sits in it as in the download
# (0.162 m in front of the backpack's centre and 0.183 m up in the backpack entity).
SEM35_WORN = [0, 0.10, 0.10]
SEM35_WORN_RADIO = [0, SEM35_WORN[1] + 0.162, SEM35_WORN[2] + 0.183]

MODELS = {
    # 3.5 kg with its built-in battery (L3Harris RT-1523 datasheet)
    "prc119f": {
        "component": "prc119f",
        "materials": {"prc119f_main": "wrs_prc119f"},
        "mass": 3.5,
        "parts": [["prc119f", [0, 0, 0], 0, list(PRC119F_OBJECTS)]],
        "gui": {
            "parts": [["prc119f", [0, 0, 0], 0, list(PRC119F_OBJECTS)]],
            # Straight at the front panel; the switch turns about the panel's normal (+Y)
            "view": [0, 1, 0.05],
            "knob_axis": [0, 1, 0],
            "light": [0.2, 1, 0.5],
            "knobs": {
                "volume": {"objects": ["knob_fctn"], "angles": [-49] + [110] * 5},
            },
            # Rows as on the panel: CMSC 1, RCU 2, SYNC 3, FREQ / DATA 4, GPS 5, SA 6, ERF OFST /
            # CHG 7, CID 8, LOUT 9, TIME / MENU CLR, LOAD 0, STO, BATT CALL
            "keys": {
                "key_": [["1", "2", "3", "freq"], ["4", "5", "6", "erf"], ["7", "8", "9", "time"],
                         ["menu", "0", "sto", "batt"]],
            },
            "buttons": {"display": ["display"]},
        },
    },
    # The AN/PRC-119F station: the radio standing upright, front panel up, no inventory picture
    "prc119f_station": {
        "component": "prc119f",
        "materials": {"prc119f_main": "wrs_prc119f"},
        "mass": 3.5,
        "parts": [["prc119f", [0, 0, 0], [90, 0, 0], list(PRC119F_OBJECTS)]],
        "recenter": True,
        "icon": False,
    },
    # Stand-in BA-5590/U (12.7 x 6.2 x 11.2 cm, about 1 kg): the radio's battery box isn't a part
    # of its model
    "prc119f_battery": {
        "component": "prc119f",
        "materials": {"prc119f_battery": "wrs_prc119f_battery", "prc119f_battery_contacts": "wrs_battery_contacts"},
        "mass": 1.0,
        "parts": [["prc119f_battery", [0, 0, 0], 0]],
        "recenter": True,
        "icon_view": [0.6, 1, 0.8],
    },
    # 4.7 kg without batteries (PRC-150 operation manual)
    "prc150": {
        "component": "prc150",
        "materials": {"prc150_main": "wrs_prc150", "prc150_screen": "wrs_prc150_screen"},
        "mass": 4.7,
        "parts": [["prc150", [0, 0, 0], 0, [*PRC150_PANEL, "handles"]]],
        "gui": {
            "parts": [["prc150", [0, 0, 0], 0, PRC150_PANEL]],
            "size": [2048, 512],
            "view": [0, 1, 0.05],
            "knob_axis": [0, 1, 0],
            "light": [0.2, 1, 0.5],
            "knobs": {
                "power": {"objects": ["knob_fctn"], "angles": [50, 0]},
            },
            # Rows as on the keypad: 0, 1 CALL, 2 LT, 3 MODE, left, right / 4 SQ, 5 ZERO, 6 up, CLR /
            # 7 OPT, 8, 9 down, ENT
            "keys": {
                "key_pad": [["0", "1", "2", "3", "left", "right"], ["4", "5", "6", "clr"], ["7", "8", "9", "ent"]],
            },
            "buttons": {"display": ["display"], "volume": ["rocker_volume"], "channel": ["rocker_preset"]},
        },
    },
    # The AN/PRC-150(C) station: the radio standing upright, control panel up, no inventory picture
    "prc150_station": {
        "component": "prc150",
        "materials": {"prc150_main": "wrs_prc150", "prc150_screen": "wrs_prc150_screen"},
        "mass": 4.7,
        "parts": [["prc150", [0, 0, 0], [90, 0, 0], [*PRC150_PANEL, "handles"]]],
        "recenter": True,
        "icon": False,
    },
    # Stand-in BB-590/U (the size of a BA-5590/U, about 1.5 kg): the battery box on the radio's back
    # isn't a part of its model
    "prc150_battery": {
        "component": "prc150",
        "materials": {"prc150_battery": "wrs_prc150_battery", "prc150_battery_contacts": "wrs_battery_contacts"},
        "mass": 1.5,
        "parts": [["prc150_battery", [0, 0, 0], 0]],
        "recenter": True,
        "icon_view": [0.6, 1, 0.8],
    },
    # 1.3 kg with battery (Barrett PRC-2080+ datasheet)
    "prc2080": {
        "component": "prc2080",
        "materials": {"prc2080_body": "wrs_prc2080_body", "prc2080_panel": "wrs_prc2080_panel",
                      "prc2080_metal": "wrs_prc2080_metal"},
        "mass": 1.3,
        "parts": [["prc2080", [0, 0, 0], 0, [*PRC2080_PANEL, "battery", "clip"]]],
        "gui": {
            "parts": [["prc2080", [0, 0, 0], 0, PRC2080_PANEL], PRC2080_HANDSET],
            "size": [1024, 512],
            "view": [0, 1, 0.05],
            "knob_axis": [0, 1, 0],
            "light": [0.2, 1, 0.5],
            "knobs": {
                "volume": {"objects": ["knob_volume"], "angles": VOLUME_ANGLES},
            },
            # Rows as on the panel: SEC, CHAN up / HOP, CHAN down. The handset's keys as on its
            # keypad, named apart from the panel's where they share a label
            "keys": {
                "key_pad": [["sec", "up"], ["hop", "down"]],
                "handset_keys": [["clr", "hsec", "hhop"], ["1", "2", "3"], ["4", "5", "6"], ["7", "8", "9"],
                                 ["star", "0", "hash"], ["hup", "lock", "volup"], ["selcall"],
                                 ["hdown", "function", "voldown"]],
            },
            "buttons": {"display": ["display"]},
        },
    },
    # The PRC-2080+ station: the twin vehicle dock with a radio in each bay. The radios are
    # selections radio_1 (left seen from the front, +X) and radio_2, hidden while their rack is empty
    # (model.cfg), which leaves the empty bay. The boxes cover the dock up to its control boxes.
    "prc2080_station": {
        "component": "prc2080",
        "materials": {"prc2080_station": "wrs_prc2080_station", "prc2080_body": "wrs_prc2080_body",
                      "prc2080_panel": "wrs_prc2080_panel"},
        # Two 50 W amplifiers with their docks on the mount; no published weight
        "mass": 12,
        "parts": [
            ["prc2080_station", [0, 0, 0], 0],
            *[["prc2080", [x, -0.091, 0.0421], 0, PRC2080_PANEL] for x in DOCK_BAYS],
        ],
        "selections": {"radio_1": [1], "radio_2": [2]},
        "hull": [[[-0.27, -0.139, 0.0], [0.27, 0.141, 0.298]]],
        "icon": False,
    },
    # The PRC-2080+'s battery, a separate part of the model
    "prc2080_battery": {
        "component": "prc2080",
        "materials": {"prc2080_body": "wrs_prc2080_body", "prc2080_panel": "wrs_prc2080_panel",
                      "prc2080_metal": "wrs_prc2080_metal"},
        "mass": 0.4,
        "parts": [["prc2080", [0, 0, 0], 0, ["battery"]]],
        "recenter": True,
    },
    # 31.8 oz with battery (Navy training plan)
    "prq7": {
        "component": "prq7",
        "materials": {"prq7_main": "wrs_prq7"},
        "mass": 0.9,
        "parts": [["prq7", [0, 0, 0], 0]],
        # The source has 3.3k faces: LOD 1 is the full mesh
        "lods": [[1, 1.0], [2, 0.5], [4, 0.25], [8, 0.12]],
        "hull": [[[-0.0385, -0.019, 0.005], [0.0385, 0.023, 0.2]]],
        "gui": {
            "parts": [["prq7", [0, 0, 0], 0, [*PRQ7_RADIO, "battery"]]],
            # Turned a little, so the volume keys on the right side show
            "view": [-0.45, 1, 0],
            "light": [-0.1, 1, 0.6],
            "knobs": {
                # The battery slides down off the radio when it is swapped (common's changeBattery)
                "battery": {"objects": ["battery"], "hidden": True,
                            "offsets": [[0, 0, -0.03 * i / 11] for i in range(12)], "frame_size": [512, 512]},
            },
            "keys": {f"key_{key}": [[key]] for key in
                     ("help", "up", "main", "left", "down", "right", "back", "enter", "imm", "volup", "voldown")},
            "buttons": {"display": ["display"], "power": ["key_pwr"]},
        },
    },
    # The AN/PRQ-7's battery with its clip, a separate part of the model
    "prq7_battery": {
        "component": "prq7",
        "materials": {"prq7_main": "wrs_prq7"},
        "mass": 0.25,
        "parts": [["prq7", [0, 0, 0], 0, ["battery"]]],
        "recenter": True,
    },
    # 8.5 kg (radiomuseum.org)
    "sem35": {
        "component": "sem35",
        "materials": {"sem35_main": "wrs_sem35"},
        "mass": 8.5,
        "parts": [["sem35", [0, 0, 0], 0, [*SEM35_PANEL, "antenna"]]],
        "cylinders": ["antenna"],
        "hull": [[[-0.135, -0.081, 0.0], [0.135, 0.081, 0.29]]],
        "antenna": [[-0.097, -0.068, 0.26], [-0.062, -0.03, 0.611]],
        "gui": {
            "parts": [["sem35", [0, 0, 0], 0, SEM35_PANEL]],
            "size": [1024, 512],
            # From above, a little in front, so the panel's lettering reads the right way up and the
            # handset hanging on the front stays out of the picture
            "view": [0, 0.08, 1],
            "knobs": {
                "frequencyMHz": {"objects": ["knob_mhz"], "angles": [-36 * i for i in range(10)]},
                "frequencyStep": {"objects": ["knob_step"], "angles": [-45 * i for i in range(4)]},
                "volume": {"objects": ["knob_volume"], "angles": [-30 * i for i in range(6)]},
                "power": {"objects": ["knob_power"], "angles": [28, -22]},
            },
            "buttons": {"display": ["display"]},
        },
    },
    # Stand-in battery box for twelve D cells, as wide and deep as the radio: not a part of its model
    "sem35_battery": {
        "component": "sem35",
        "materials": {"sem35_battery": "wrs_sem35_battery", "sem35_battery_contacts": "wrs_battery_contacts"},
        "mass": 2.0,
        "parts": [["sem35_battery", [0, 0, 0], 0]],
        "recenter": True,
        "icon_view": [0.6, 1, 0.8],
    },
    # The SEM 35 backpack, worn, with the radio in it; the backpack alone weighs about 1.5 kg
    "sem35_backpack": {
        "component": "sem35",
        "materials": {"sem35_main": "wrs_sem35", "sem35_backpack": "wrs_sem35_backpack"},
        "mass": 10,
        "parts": [["sem35_backpack", SEM35_WORN, 0], ["sem35", SEM35_WORN_RADIO, 0, [*SEM35_PANEL, "antenna"]]],
        "cylinders": ["antenna"],
        "bone": "spine3",
        # Worn by many soldiers at once: the 87k faces of the download decimated from the first LOD
        "lods": [[1, 0.3], [2, 0.12], [4, 0.04], [8, 0.015]],
        # Its box shadow showed as a solid block behind the soldier: the shadow comes from the lowest
        # visual LOD instead (389 faces)
        "shadow_box": False,
    },
}

STEPS =("textures", "model", "icon", "gui")

# Lit display: emissive pixels brighter than this (0-255) show the reading over the base colour;
# the lit rvmat's emmisive[] strength
DISPLAY_LIT_THRESHOLD = 30
DISPLAY_GLOW = 5

STAGE = """class Stage{n} {{
    texture = "{tex}";
    uvSource = "tex";
    class uvTransform {{
        aside[] = {{1, 0, 0}};
        up[] = {{0, 1, 0}};
        dir[] = {{0, 0, 1}};
        pos[] = {{0, 0, 0}};
    }};
}};
"""


def pbo_path(component, *parts):
    return "\\".join(["z", "wrs", "addons", component, *parts])


def to_paa(src, dst):
    subprocess.run([IMAGE_TO_PAA, src, dst], check=True, capture_output=True, timeout=300)
    if not os.path.isfile(dst) or os.path.getsize(dst) < 100:
        raise RuntimeError(f"PAA conversion failed: {src}")
    print(os.path.relpath(dst, ROOT), round(os.path.getsize(dst) / 1e6, 2), "MB")


def load_rgb(name):
    path = os.path.join(ASSETS, "textures", name)
    return np.asarray(Image.open(path).convert("RGB"), np.uint8) if os.path.isfile(path) else None


def is_color(texture_set):
    return TEXTURE_SETS[texture_set][1].startswith("#")


def face_texture(texture_set):
    # The texture the model's faces use: the set's _co PAA, or its procedural colour
    component, source = TEXTURE_SETS[texture_set][:2]
    return source if is_color(texture_set) else pbo_path(component, "data", f"{texture_set}_co.paa")


def build_textures(name, src, max_size, data, tmp):
    # Builds the maps the source has; returns their kinds. normal and metallicRoughness are
    # optional (build_rvmat uses stand-ins).
    co, nor, mr = (load_rgb(f"{src}_{kind}.png") for kind in ("baseColor", "normal", "metallicRoughness"))
    images = {"co": co}
    if nor is not None:
        images["nohq"] = nor
    if co.shape[0] > max_size:
        size = (max_size, max_size)
        images = {kind: np.asarray(Image.fromarray(i, "RGB").resize(size, Image.LANCZOS)) for kind, i in images.items()}
    if mr is not None:
        # glTF metallicRoughness packs AO in R, roughness in G and metalness in B.
        side = min(1024, max_size)
        small = np.asarray(Image.fromarray(mr, "RGB").resize((side, side), Image.LANCZOS), float) / 255
        gloss, metal, ao = 1 - small[:, :, 1], small[:, :, 2], (small[:, :, 0] * 255).astype(np.uint8)
        spec_level = np.clip((0.08 + 0.35 * metal) * (0.35 + 0.65 * gloss), 0, 1)
        white = np.full(gloss.shape, 255, np.uint8)
        images["smdi"] = np.dstack((white, (spec_level * 255).astype(np.uint8), (gloss * 255).astype(np.uint8)))
        images["as"] = np.dstack((white, ao, white))
    for kind, pixels in images.items():
        png = os.path.join(tmp, f"{name}_{kind}.png")
        Image.fromarray(pixels, "RGB").save(png)
        to_paa(png, os.path.join(data, f"{name}_{kind}.paa"))
    return set(images)


def build_rvmat(name, component, data, kinds=("nohq", "as", "smdi")):
    base = pbo_path(component, "data", name)
    stages = [
        f"{base}_nohq.paa" if "nohq" in kinds else FLAT_NOHQ,
        "#(argb,8,8,3)color(0.5,0.5,0.5,1,DT)",
        "#(argb,8,8,3)color(0,0,0,0,MC)",
        f"{base}_as.paa" if "as" in kinds else PLAIN_AS,
        f"{base}_smdi.paa" if "smdi" in kinds else PLAIN_SMDI,
        "#(ai,32,128,1)fresnel(1.3,0.7)",
        "#(argb,8,8,3)color(0,0,0,1,CO)",
    ]
    text = (
        "ambient[] = {1, 1, 1, 1};\ndiffuse[] = {1, 1, 1, 1};\nforcedDiffuse[] = {0, 0, 0, 0};\n"
        "emmisive[] = {0, 0, 0, 1};\nspecular[] = {1, 1, 1, 1};\n"
        'specularPower = 60;\nPixelShaderID = "Super";\nVertexShaderID = "Super";\n'
    )
    text += "".join(STAGE.format(n=i + 1, tex=t) for i, t in enumerate(stages))
    with open(os.path.join(data, f"{name}.rvmat"), "w", newline="\n") as f:
        f.write(text)


def build_display(name, spec, component, data, tmp):
    # A model's lit display (spec "display"): its part of the source texture ("box", pixels from
    # the top left) cut out at "size", unlit from the base colour and lit with the emissive
    # texture's reading on top, plus a plain and a glowing rvmat. The model's display faces are
    # mapped onto the whole of this small texture (build_models_blender.split_display).
    display = spec["display"]
    images = {}
    for kind in ("baseColor", "emissive"):
        image = Image.open(os.path.join(ASSETS, "textures", f"{display['source']}_{kind}.png")).convert("RGB")
        images[kind] = np.asarray(image.crop(display["box"]).resize(display["size"], Image.LANCZOS), np.uint8)
    lit = np.where(images["emissive"].max(axis=2, keepdims=True) > DISPLAY_LIT_THRESHOLD, images["emissive"], images["baseColor"])
    for suffix, pixels in (("", images["baseColor"]), ("_lit", lit)):
        texture = f"{name}_display{suffix}"
        png = os.path.join(tmp, f"{texture}_co.png")
        Image.fromarray(pixels, "RGB").save(png)
        to_paa(png, os.path.join(data, f"{texture}_co.paa"))
        glow = DISPLAY_GLOW if suffix else 0
        text = (
            "ambient[] = {1, 1, 1, 1};\ndiffuse[] = {1, 1, 1, 1};\nforcedDiffuse[] = {0, 0, 0, 0};\n"
            f"emmisive[] = {{{glow}, {glow}, {glow}, 1}};\nspecular[] = {{0.2, 0.2, 0.2, 1}};\n"
            'specularPower = 40;\nPixelShaderID = "Normal";\nVertexShaderID = "Basic";\n'
        )
        with open(os.path.join(data, f"{texture}.rvmat"), "w", newline="\n") as f:
            f.write(text)


def display_job(name, spec):
    # The display's source material, its box in Blender UVs (origin bottom left) and its
    # unlit texture/rvmat pair, for build_models_blender.py
    display = spec["display"]
    x0, y0, x1, y1 = display["box"]
    width, height = Image.open(os.path.join(ASSETS, "textures", f"{display['source']}_baseColor.png")).size
    component = spec["component"]
    return {
        "material": display["material"],
        "selection": display["selection"],
        "uv_box": [x0 / width, 1 - y1 / height, x1 / width, 1 - y0 / height],
        "pair": [
            pbo_path(component, "data", f"{name}_display_co.paa"),
            pbo_path(component, "data", f"{name}_display.rvmat"),
        ],
    }


def run_blender(name, spec, data, steps, tmp):
    job = dict(spec)
    job["entities"] = os.path.join(ASSETS, "entities")
    job["output"] = os.path.join(data, f"{name}.p3d") if "model" in steps else ""
    job["icon"] = os.path.join(tmp, f"{name}_icon.png") if "icon" in steps and spec.get("icon", True) else ""
    # The radio window is built by run_gui; the spec's "gui" entry isn't a path for Blender here
    job["gui"] = ""
    if "display" in spec:
        job["display"] = display_job(name, spec)
    job["materials"] = {}
    for source, texture_set in spec["materials"].items():
        component = TEXTURE_SETS[texture_set][0]
        job["materials"][source] = [
            face_texture(texture_set),
            pbo_path(component, "data", f"{texture_set}.rvmat"),
        ]
    script = os.path.join(ROOT, "tools", "build_models_blender.py")
    result = subprocess.run(
        [BLENDER, "--background", "--python-exit-code", "1", "--python", script, "--", json.dumps(job)],
        capture_output=True, text=True, timeout=600,
    )
    log = [line for line in result.stdout.splitlines() if line.startswith("WRS ")]
    print("\n".join(log))
    expected = [path for path in (job["output"], job["icon"]) if path]
    if result.returncode != 0 or not all(os.path.isfile(path) for path in expected):
        print(result.stdout[-4000:], result.stderr[-4000:])
        raise RuntimeError(f"Blender step failed: {name}")
    if job["icon"]:
        build_icon(name, job["icon"], data, tmp)


def run_gui(name, spec, data, tmp):
    gui = spec["gui"]
    knobs = gui["knobs"]
    if isinstance(knobs, str):
        # Another model's knobs (same radio in a different view)
        knobs = {k: v for k, v in MODELS[knobs]["gui"]["knobs"].items() if not v.get("hidden")}
    keys = gui.get("keys", {})
    if isinstance(keys, str):
        keys = MODELS[keys]["gui"]["keys"]
    job = dict(spec, parts=gui["parts"], gui_view=gui["view"], gui_knobs=knobs, gui_keys=keys, gui_size=gui.get("size", 1024),
               gui_knob_axis=gui.get("knob_axis", [0, 0, 1]), gui_light=gui.get("light"),
               gui_regions={**{knob: knob_spec["objects"] for knob, knob_spec in knobs.items()}, **gui.get("buttons", {})})
    job["entities"] = os.path.join(ASSETS, "entities")
    job["output"] = job["icon"] = ""
    job["gui"] = os.path.join(tmp, f"{name}_gui.png")
    job["materials"] = {}
    script = os.path.join(ROOT, "tools", "build_models_blender.py")
    result = subprocess.run(
        [BLENDER, "--background", "--python-exit-code", "1", "--python", script, "--", json.dumps(job)],
        capture_output=True, text=True, timeout=600,
    )
    if result.returncode != 0 or not os.path.isfile(job["gui"]):
        print(result.stdout[-4000:], result.stderr[-4000:])
        raise RuntimeError(f"Blender GUI render failed: {name}")
    with open(os.path.join(tmp, f"{name}_gui.json")) as f:
        regions = json.load(f)
    with open(os.path.join(tmp, f"{name}_gui_shifts.json")) as f:
        shifts = json.load(f)
    image = Image.open(job["gui"]).convert("RGBA")
    # A "display" button region (the display object) wins over the search for the lit LCD
    if "display" not in regions:
        regions["display"] = find_display(image)
    blank_display(image, regions["display"])
    image.save(job["gui"])
    ui = os.path.join(data, "ui")
    os.makedirs(ui, exist_ok=True)
    to_paa(job["gui"], os.path.join(ui, f"{name}_gui_ca.paa"))
    prefix = gui.get("prefix", "GUI")
    # Knob pictures: each frame cut to the knob's region, which is where the dialog draws it.
    # Overlapping regions would let one knob's picture cover another knob.
    for a, b in itertools.combinations(knobs, 2):
        (ax, ay, aw, ah), (bx, by, bw, bh) = regions[a], regions[b]
        if ax < bx + bw and bx < ax + aw and ay < by + bh and by < ay + ah:
            raise RuntimeError(f"Knob regions overlap: {a}, {b}")
    knob_dir = os.path.join(ui, gui.get("knob_dir", "knobs"))
    os.makedirs(knob_dir, exist_ok=True)
    for knob, knob_spec in knobs.items():
        x, y, w, h = regions[knob]
        # Frames of a region reaching past the picture were rendered shifted by that much
        dx, dy = shifts[knob]
        box = (round((x - dx) * image.width), round((y - dy) * image.height), round((x - dx + w) * image.width), round((y - dy + h) * image.height))
        for index in range(len(knob_spec.get("angles") or knob_spec["offsets"])):
            frame = Image.open(os.path.join(tmp, f"{name}_gui_{knob}_{index}.png")).convert("RGBA")
            png = os.path.join(tmp, f"{knob}_{index}_ca.png")
            frame.crop(box).resize(tuple(knob_spec.get("frame_size", (128, 128))), Image.LANCZOS).save(png)
            to_paa(png, os.path.join(knob_dir, f"{knob}_{index}_ca.paa"))
        if knob_spec.get("hidden"):
            regions[f"{knob}_visible"] = visible_region(knob, regions[knob], shifts[knob], name, tmp)
    lines = [
        "// Generated by tools/build_models.py (gui step) from the GUI render. Don't edit by hand.",
        "// Regions are fractions of the GUI image width (X, W) and height (Y, H); X, Y is the top left.",
    ]
    keys = {region[4:]: values for region, values in regions.items() if region.startswith("key_")}
    for region, values in sorted(regions.items()):
        if region.startswith("key_"):
            continue
        for axis, value in zip("XYWH", values):
            lines.append(f"#define {prefix}_{region.upper()}_{axis} {value}")
        if "offsets" in knobs.get(region, {}):
            lines.append(f"#define {prefix}_{region.upper()}_FRAMES {len(knobs[region]['offsets'])}")
    if keys:
        # The dialog's key area covers only the keypad (around all keys), so it never lies over
        # a knob's button; the keys are fractions of that area.
        x0 = min(v[0] for v in keys.values())
        y0 = min(v[1] for v in keys.values())
        x1 = max(v[0] + v[2] for v in keys.values())
        y1 = max(v[1] + v[3] for v in keys.values())
        for axis, value in zip("XYWH", (x0, y0, x1 - x0, y1 - y0)):
            lines.append(f"#define {prefix}_KEYPAD_{axis} {round(value, 4)}")
        lines.append("// Keys: {name, X, Y, W, H}, fractions of the keypad region")
        relative = {key: [round((x - x0) / (x1 - x0), 4), round((y - y0) / (y1 - y0), 4), round(w / (x1 - x0), 4), round(h / (y1 - y0), 4)]
                    for key, (x, y, w, h) in keys.items()}
        lines.append(f"#define {prefix}_KEYS {{" + ", ".join(
            "{" + ", ".join([f'"{key}"'] + [str(v) for v in values]) + "}" for key, values in sorted(relative.items())) + "}")
    with open(os.path.join(os.path.dirname(data), gui.get("layout", "gui_layout.hpp")), "w", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    print("gui regions", regions)


def visible_region(knob, region, shift, name, tmp):
    # Where a hidden part shows at its first position, from its mask render (the rest of the
    # radio as holdout), for the dialog's click area. Only rows mostly covered count, then the
    # columns mostly covered within them, so a thin protruding bit (the MR3000P battery's side clip) doesn't stretch the area
    # over the keys.
    x, y, w, h = region
    dx, dy = shift
    mask = Image.open(os.path.join(tmp, f"{name}_gui_{knob}_mask.png")).convert("RGBA")
    box = (round((x - dx) * mask.width), round((y - dy) * mask.height), round((x - dx + w) * mask.width), round((y - dy + h) * mask.height))
    alpha = np.asarray(mask.crop(box), float)[:, :, 3] > 128
    rows = alpha.sum(axis=1)
    ys = np.nonzero(rows > rows.max() / 2)[0]
    cols = alpha[ys[0]:ys[-1] + 1].sum(axis=0)
    xs = np.nonzero(cols > cols.max() / 2)[0]
    height, width = alpha.shape
    return [float(round(x + xs[0] / width * w, 4)), float(round(y + ys[0] / height * h, 4)),
            float(round((xs[-1] + 1 - xs[0]) / width * w, 4)), float(round((ys[-1] + 1 - ys[0]) / height * h, 4))]


def blank_display(image, region):
    # Takes the fixed reading baked into the texture off the LCD, so the dialog can draw its own:
    # a morphological closing on brightness (max, then min filter) removes the dark strokes and
    # keeps the light background with its shading. Inside the display region everything is
    # replaced. The MR3000P's top line sits half in the bezel's shadow, just outside the region:
    # there only the text's blue-violet pixels are replaced, so the olive bezel stays sharp.
    size = max(3, round(min(image.size) / 1024 * 25) | 1)
    pad = size // 2
    x, y, w, h = region
    inner = (round(x * image.width), round(y * image.height), round((x + w) * image.width), round((y + h) * image.height))
    box = (inner[0] - pad, inner[1] - pad, inner[2] + pad, inner[3] + pad)
    margin = (box[0] - size, box[1] - size, box[2] + size, box[3] + size)
    closed = image.crop(margin).convert("RGB")
    # Light text on a dark display (the R-187P1's colour screen) needs the opening instead (min,
    # then max filter), which removes the light strokes
    first, second = ImageFilter.MaxFilter(size), ImageFilter.MinFilter(size)
    if np.asarray(image.crop(inner).convert("L"), float).mean() < 128:
        first, second = second, first
    closed = closed.filter(first).filter(second).filter(ImageFilter.GaussianBlur(2))
    closed = np.asarray(closed, float)[size:-size, size:-size]
    pixels = np.asarray(image, float).copy()
    area = pixels[box[1]:box[3], box[0]:box[2]]
    mask = area[:, :, 2] - area[:, :, 0] > 8
    mask[pad:-pad, pad:-pad] = True
    area[:, :, :3][mask] = closed[mask]
    image.paste(Image.fromarray(pixels.astype(np.uint8), "RGBA"))


def find_display(image):
    # The LCD is the largest bright, low-saturation patch of the render that fills its bounding
    # box like a rectangle (thin bright edges and rims don't). Searched on a copy at most 512 px
    # wide; the result is in fractions, so the size doesn't matter.
    if image.width > 512:
        image = image.resize((512, round(image.height * 512 / image.width)), Image.LANCZOS)
    pixels = np.asarray(image, float)
    rgb, alpha = pixels[:, :, :3], pixels[:, :, 3]
    lit = (alpha > 0) & (rgb.min(axis=2) > 120) & (rgb.max(axis=2) - rgb.min(axis=2) < 60)
    height, width = lit.shape
    seen = np.zeros_like(lit)
    best, best_area = None, 0
    for y0, x0 in zip(*np.nonzero(lit)):
        if seen[y0, x0]:
            continue
        # Flood fill one connected patch
        stack, cells = [(y0, x0)], []
        seen[y0, x0] = True
        while stack:
            y, x = stack.pop()
            cells.append((y, x))
            for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                if 0 <= ny < height and 0 <= nx < width and lit[ny, nx] and not seen[ny, nx]:
                    seen[ny, nx] = True
                    stack.append((ny, nx))
        ys, xs = zip(*cells)
        box = (min(xs), min(ys), max(xs) + 1, max(ys) + 1)
        fill = len(cells) / ((box[2] - box[0]) * (box[3] - box[1]))
        if fill > 0.4 and len(cells) > best_area:
            best, best_area = box, len(cells)
    left, top, right, bottom = best
    return [float(round(left / width, 4)), float(round(top / height, 4)), float(round((right - left) / width, 4)), float(round((bottom - top) / height, 4))]


def build_icon(name, render, data, tmp):
    # Crop to the rendered object, pad to a square and scale to the inventory picture size.
    image = Image.open(render).convert("RGBA")
    image = image.crop(image.getchannel("A").getbbox())
    side = max(image.size)
    square = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    square.paste(image, ((side - image.width) // 2, (side - image.height) // 2))
    png = os.path.join(tmp, f"{name}_ca.png")
    square.resize((256, 256), Image.LANCZOS).save(png)
    ui = os.path.join(data, "ui")
    os.makedirs(ui, exist_ok=True)
    to_paa(png, os.path.join(ui, f"{name}_ca.paa"))


def main(names, steps):
    for name in names or MODELS:
        spec = MODELS[name]
        component = spec["component"]
        data = os.path.join(ROOT, "addons", component, "data")
        os.makedirs(data, exist_ok=True)
        if spec.get("gui_only"):
            if "gui" in steps:
                with tempfile.TemporaryDirectory() as tmp:
                    run_gui(f"wrs_{name}", spec, data, tmp)
            continue
        owned = sorted({s for s in spec["materials"].values() if TEXTURE_SETS[s][0] == component})
        with tempfile.TemporaryDirectory() as tmp:
            if "textures" in steps:
                for texture_set in owned:
                    if is_color(texture_set):
                        build_rvmat(texture_set, component, data, kinds=())
                        continue
                    _, source, *size = TEXTURE_SETS[texture_set]
                    kinds = build_textures(texture_set, source, size[0] if size else MAX_TEXTURE_SIZE, data, tmp)
                    build_rvmat(texture_set, component, data, kinds)
                if "display" in spec:
                    build_display(f"wrs_{name}", spec, component, data, tmp)
            if "model" in steps or "icon" in steps:
                run_blender(f"wrs_{name}", spec, data, steps, tmp)
            if "gui" in steps and "gui" in spec:
                run_gui(f"wrs_{name}", spec, data, tmp)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Build the in-game models from assets/.")
    parser.add_argument("models", nargs="*", help="models to build (default: all): " + ", ".join(MODELS))
    parser.add_argument("--only", default=",".join(STEPS), help="comma-separated steps: " + ", ".join(STEPS))
    args = parser.parse_args()
    steps = args.only.split(",")
    if not set(steps) <= set(STEPS):
        parser.error(f"unknown step in --only: {args.only}")
    if not set(args.models) <= set(MODELS):
        parser.error(f"unknown model, choose from: {', '.join(MODELS)}")
    main(args.models, steps)
