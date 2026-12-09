"""Blender half of tools/build_models.py. Not meant to be run directly.

Assembles the source entities into one model, renders its inventory icon,
adds the LODs and exports an MLOD P3D with the Arma 3 Object Builder
extension. Takes one JSON argument after "--" (see run_blender in
build_models.py).
"""

import itertools
import json
import math
import os
import re
import sys

import addon_utils
import bmesh
import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Euler, Matrix, Quaternion, Vector

job = json.loads(sys.argv[sys.argv.index("--") + 1])

# GUI click regions: region name -> world-space points of the source objects it covers
region_points = {}
# GUI knobs: knob name -> its source objects, kept out of the joined mesh so they can turn
knob_objects = {}
# GUI keys: key object name prefix -> world-space points of each loose part of that object
key_islands = {}

A3OB = "bl_ext.user_default.Arma3ObjectBuilder"

# Visual LOD resolution -> decimate ratio. Decimated LODs below MIN_LOD_FACES are left out.
# Arma casts shadows from the lowest visual LOD and refuses one with too many faces ("Too
# detailed shadow lod ... shadows disabled": refused at 2018 faces, fine at 1014); resolution 8
# keeps the lowest LOD of the larger models well below that.
VISUAL_LODS = ((1, 1.0), (2, 0.4), (4, 0.12), (8, 0.04))
MIN_LOD_FACES = 300
# Decimated parts keep at least this many faces (small parts like a battery fall apart below it)
PART_MIN_FACES = 100
# From this ratio down, the job's "cylinders" objects become simple cylinders with this many sides.
# Includes resolution 2: decimating the R-187P1's stubby antenna to 0.4 collapsed its neck and
# left it floating above the radio.
CYLINDER_RATIO = 0.4
CYLINDER_SIDES = 8
# Face attribute with the index of the source part (job "parts") each face came from
PART_ATTRIBUTE = "wrs_part"
LOD_VISUAL, LOD_SHADOW, LOD_GEOMETRY, LOD_PHYSX, LOD_FIRE = "0", "4", "6", "8", "15"


def log(*args):
    print("WRS", *args)


def make_lod(obj, lod, resolution=0, props=()):
    a3 = obj.a3ob_properties_object
    a3.is_a3_lod = True
    a3.lod = lod
    a3.resolution = resolution
    for key, value in props:
        prop = a3.properties.add()
        prop.name, prop.value = key, value
    return obj


def link(name, mesh):
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(obj)
    return obj


def boxes(name, extents, mass=0.0):
    bm = bmesh.new()
    for lo, hi in extents:
        verts = [bm.verts.new((x, y, z)) for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])]
        for face in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)):
            bm.faces.new([verts[i] for i in face])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bmesh.ops.triangulate(bm, faces=bm.faces)
    if mass:
        layer = bm.verts.layers.float.new("a3ob_mass")
        for vert in bm.verts:
            vert[layer] = mass / len(bm.verts)
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    return link(name, mesh)


def placement(offset, rotation):
    # rotation is degrees about Z, or [x, y, z] degrees applied in that order
    if not isinstance(rotation, list):
        rotation = [0, 0, rotation]
    return Matrix.Translation(offset) @ Euler([math.radians(a) for a in rotation], "XYZ").to_matrix().to_4x4()


def islands(mesh):
    # Vertex positions of each loose part of a mesh
    bm = bmesh.new()
    bm.from_mesh(mesh)
    seen, parts = set(), []
    for vert in bm.verts:
        if vert.index in seen:
            continue
        stack, points = [vert], []
        seen.add(vert.index)
        while stack:
            current = stack.pop()
            points.append(current.co.copy())
            for edge in current.link_edges:
                other = edge.other_vert(current)
                if other.index not in seen:
                    seen.add(other.index)
                    stack.append(other)
        parts.append(points)
    bm.free()
    return parts


def key_regions(project):
    # Click regions of the keys, "key_<name>": [x, y, w, h]. A key object's loose parts that
    # overlap on screen are one key (e.g. key body and face); the keys are sorted into rows
    # top to bottom, each left to right, and named from the job's grid. "dpad" splits one part
    # into up, down, left and right thirds.
    regions = {}
    for prefix, grid in job.get("gui_keys", {}).items():
        boxes = []
        for points in key_islands.get(prefix, []):
            xs, ys = zip(*(project(p) for p in points))
            boxes.append([min(xs), min(ys), max(xs), max(ys)])
        # Merge overlapping boxes until none overlap: a box grown by one merge can reach a part
        # seen earlier (the R-187P1's keys have two nubs each, which only overlap the key)
        merged = True
        while merged:
            merged = False
            for a, b in itertools.combinations(range(len(boxes)), 2):
                box, other = boxes[a], boxes[b]
                if box[0] < other[2] and other[0] < box[2] and box[1] < other[3] and other[1] < box[3]:
                    boxes[a] = [min(box[0], other[0]), min(box[1], other[1]), max(box[2], other[2]), max(box[3], other[3])]
                    del boxes[b]
                    merged = True
                    break
        if grid == "dpad":
            if len(boxes) != 1:
                raise RuntimeError(f"Expected one D-pad part in {prefix}, found {len(boxes)}")
            x0, y0, x1, y1 = boxes[0]
            w, h = (x1 - x0) / 3, (y1 - y0) / 3
            named = {"up": [x0 + w, y0, x0 + 2 * w, y0 + h], "down": [x0 + w, y1 - h, x0 + 2 * w, y1],
                     "left": [x0, y0 + h, x0 + w, y0 + 2 * h], "right": [x1 - w, y0 + h, x1, y0 + 2 * h]}
        else:
            boxes.sort(key=lambda b: (b[1] + b[3]) / 2)
            rows = []
            for box in boxes:
                if rows and (box[1] + box[3]) / 2 - (rows[-1][0][1] + rows[-1][0][3]) / 2 < (box[3] - box[1]) / 2:
                    rows[-1].append(box)
                else:
                    rows.append([box])
            shape = [len(row) for row in rows]
            if shape != [len(row) for row in grid]:
                raise RuntimeError(f"Keys of {prefix} form rows {shape}, the grid expects {[len(r) for r in grid]}")
            named = {}
            for row, names in zip(rows, grid):
                for box, name in zip(sorted(row, key=lambda b: b[0]), names):
                    named[name] = box
        for name, (x0, y0, x1, y1) in named.items():
            regions[f"key_{name}"] = [round(x0, 4), round(y0, 4), round(x1 - x0, 4), round(y1 - y0, 4)]
    return regions


def assemble():
    parts = []
    for part_index, (entity, offset, *extra) in enumerate(job["parts"]):
        matrix_part = placement(offset, extra[0] if extra else 0)
        keep = extra[1] if len(extra) > 1 else None
        path = os.path.join(job["entities"], f"{entity}.blend")
        with bpy.data.libraries.load(path, link=False) as (src, dst):
            dst.objects = list(src.objects)
        loaded = list(dst.objects)
        for obj in loaded:
            bpy.context.scene.collection.objects.link(obj)
        bpy.context.view_layer.update()
        used = []
        for obj in loaded:
            # keep: optional list of source object name prefixes to use from this entity
            if obj.type != "MESH" or (keep and not obj.name.startswith(tuple(keep))):
                continue
            matrix = matrix_part @ obj.matrix_world
            obj.parent = None
            obj.data = obj.data.copy()
            obj.data.transform(matrix)
            obj.matrix_world.identity()
            for region, prefixes in job.get("gui_regions", {}).items():
                if obj.name.startswith(tuple(prefixes)):
                    region_points.setdefault(region, []).extend(v.co.copy() for v in obj.data.vertices)
            for prefix in job.get("gui_keys", {}):
                if obj.name.startswith(prefix):
                    key_islands.setdefault(prefix, []).extend(islands(obj.data))
            knob = next((k for k, spec in job.get("gui_knobs", {}).items() if obj.name.startswith(tuple(spec["objects"]))), None)
            if knob:
                knob_objects.setdefault(knob, []).append(obj)
            else:
                used.append(obj)
                # Tag the faces with the part's index, so lower LODs can be decimated per part
                tag = obj.data.attributes.new(PART_ATTRIBUTE, "INT", "FACE")
                cylinder = obj.name.startswith(tuple(job.get("cylinders", [])))
                # Cylinder objects get their own negative tag; everything else its part's index
                value = -1 - len(parts) - len(used) if cylinder else part_index
                tag.data.foreach_set("value", [value] * len(obj.data.polygons))
        kept = [o for objects in knob_objects.values() for o in objects]
        for obj in loaded:
            if obj not in used and obj not in kept:
                bpy.data.objects.remove(obj)
        parts += used

    with bpy.context.temp_override(active_object=parts[0], selected_editable_objects=parts):
        bpy.ops.object.join()
    obj = parts[0]
    obj.name = "visual"

    if job.get("recenter"):
        # Item models rest on the ground with their footprint centred on the origin.
        lo, hi = bounds(obj)
        shift = Matrix.Translation(((lo[0] + hi[0]) / -2, (lo[1] + hi[1]) / -2, -lo[2]))
        obj.data.transform(shift)
        for points in region_points.values():
            points[:] = [shift @ p for p in points]
    return obj


def make_cylinder(bm):
    # Replaces a thin part with a simple closed cylinder along its longest side, the same length,
    # material and colour (all corners take the UV of one of its corners). Centre and radius are
    # medians, so a wider base or foot doesn't make the whole rod thicker.
    points = [v.co.copy() for v in bm.verts]
    lo = Vector([min(p[i] for p in points) for i in range(3)])
    hi = Vector([max(p[i] for p in points) for i in range(3)])
    size = hi - lo
    axis = max(range(3), key=lambda i: size[i])
    across = [i for i in range(3) if i != axis]
    centre = (lo + hi) / 2
    for i in across:
        centre[i] = sorted(p[i] for p in points)[len(points) // 2]
    radius = sorted(math.hypot(p[across[0]] - centre[across[0]], p[across[1]] - centre[across[1]]) for p in points)[len(points) // 2]
    first = next(iter(bm.faces))
    material = first.material_index
    uv_layer = bm.loops.layers.uv.active
    uv = first.loops[0][uv_layer].uv.copy() if uv_layer else None
    bmesh.ops.delete(bm, geom=list(bm.verts), context="VERTS")
    rings = []
    for end in (lo[axis], hi[axis]):
        ring = []
        for k in range(CYLINDER_SIDES):
            angle = 2 * math.pi * k / CYLINDER_SIDES
            co = Vector(centre)
            co[axis] = end
            co[across[0]] += radius * math.cos(angle)
            co[across[1]] += radius * math.sin(angle)
            ring.append(bm.verts.new(co))
        rings.append(ring)
    for k in range(CYLINDER_SIDES):
        n = (k + 1) % CYLINDER_SIDES
        bm.faces.new((rings[0][k], rings[0][n], rings[1][n], rings[1][k]))
    bm.faces.new(list(reversed(rings[0])))
    bm.faces.new(rings[1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])
    for face in bm.faces:
        face.material_index = material
        face.smooth = True
        if uv is not None:
            for loop in face.loops:
                loop[uv_layer].uv = uv


def decimate(obj, ratio):
    # Decimate each source part (e.g. radio, battery, antenna) on its own: on the joined mesh,
    # slender parts like the antenna collapse first and vanish from the low LODs. Done here
    # instead of by the exporter so the result can be checked: collapsing can leave corners with
    # a zero custom normal, which Arma reports when loading the model ("very small normal
    # -0,-0,-0"); those corners get their face's normal.
    mesh = obj.data
    tags = [0] * len(mesh.polygons)
    mesh.attributes[PART_ATTRIBUTE].data.foreach_get("value", tags)
    pieces = []
    for part in sorted(set(tags)):
        piece = link(f"{obj.name}_part{part}", mesh.copy())
        bm = bmesh.new()
        bm.from_mesh(piece.data)
        layer = bm.faces.layers.int[PART_ATTRIBUTE]
        bmesh.ops.delete(bm, geom=[f for f in bm.faces if f[layer] != part], context="FACES")
        if part < 0 and ratio <= CYLINDER_RATIO:
            make_cylinder(bm)
            bm.to_mesh(piece.data)
            bm.free()
        else:
            faces = len(bm.faces)
            bm.to_mesh(piece.data)
            bm.free()
            piece.modifiers.new("decimate", "DECIMATE").ratio = min(1, max(ratio, PART_MIN_FACES / max(faces, 1)))
            with bpy.context.temp_override(object=piece, active_object=piece, selected_objects=[piece]):
                bpy.ops.object.modifier_apply(modifier="decimate")
        pieces.append(piece)
    with bpy.context.temp_override(active_object=pieces[0], selected_editable_objects=pieces):
        bpy.ops.object.join()
    old = obj.data
    obj.data = pieces[0].data
    bpy.data.objects.remove(pieces[0])
    bpy.data.meshes.remove(old)

    mesh = obj.data
    normals = [corner.vector.copy() for corner in mesh.corner_normals]
    fixed = 0
    for polygon in mesh.polygons:
        for index in polygon.loop_indices:
            if normals[index].length < 0.5:
                normals[index] = polygon.normal.copy()
                fixed += 1
    if fixed:
        mesh.normals_split_custom_set(normals)
    log(obj.name, "faces", len(mesh.polygons), "zero normals fixed", fixed)


def bounds(obj):
    points = [v.co for v in obj.data.vertices]
    return [min(p[i] for p in points) for i in range(3)], [max(p[i] for p in points) for i in range(3)]


def render(obj, path, view, roll=0, size=512, extra=(), light=None):
    # size: one number for a square picture, or [width, height]; extra: more objects to frame;
    # light: direction from the model to the sun, for views the default sun (from above) barely
    # reaches
    # Orthographic render with the source PBR materials on a transparent background, framed
    # to the model. Returns a function mapping world points to image coordinates (0-1, origin
    # top left) while the camera still exists.
    scene = bpy.context.scene
    for engine in ("BLENDER_EEVEE", "BLENDER_EEVEE_NEXT"):
        try:
            scene.render.engine = engine
            break
        except TypeError:
            continue
    scene.render.film_transparent = True
    width, height = size if isinstance(size, list) else (size, size)
    scene.render.resolution_x, scene.render.resolution_y = width, height
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"
    try:
        scene.view_settings.view_transform = "Standard"
    except TypeError:
        pass
    world = bpy.data.worlds.new("icon")
    world.use_nodes = True
    background = next(n for n in world.node_tree.nodes if n.type == "BACKGROUND")
    background.inputs[0].default_value = (1, 1, 1, 1)
    # Weak white fill: a stronger one flattens the shading and washes the colours out against
    # the in-game model
    background.inputs[1].default_value = 0.3
    scene.world = world
    sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN"))
    sun.data.energy = 3
    sun.rotation_euler = Euler((math.radians(40), math.radians(-25), math.radians(20)))
    if light:
        sun.rotation_euler = (-Vector(light).normalized()).to_track_quat("-Z", "Y").to_euler()
    scene.collection.objects.link(sun)

    view = Vector(view).normalized()
    camera = bpy.data.objects.new("camera", bpy.data.cameras.new("camera"))
    camera.data.type = "ORTHO"
    camera.rotation_euler = ((-view).to_track_quat("-Z", "Y") @ Quaternion((0, 0, 1), math.radians(roll))).to_euler()
    scene.collection.objects.link(camera)
    scene.camera = camera
    lo, hi = bounds(obj)
    for other in extra:
        olo, ohi = bounds(other)
        lo, hi = [min(a, b) for a, b in zip(lo, olo)], [max(a, b) for a, b in zip(hi, ohi)]
    centre = (Vector(lo) + Vector(hi)) / 2
    camera.location = centre + view * 10
    camera.data.clip_end = 20
    bpy.context.view_layer.update()
    inverse = camera.matrix_world.inverted()
    corners = [inverse @ Vector((x, y, z)) for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])]
    # ortho_scale is the picture's wider side; fit both extents into the picture's aspect
    extent = [max(c[i] for c in corners) - min(c[i] for c in corners) for i in (0, 1)]
    aspect = max(width, height) / min(width, height)
    if width >= height:
        camera.data.ortho_scale = 1.05 * max(extent[0], extent[1] * aspect)
    else:
        camera.data.ortho_scale = 1.05 * max(extent[0] * aspect, extent[1])
    scene.render.filepath = path
    bpy.ops.render.render(write_still=True)
    log("render", path)

    def project(point):
        x, y, _ = world_to_camera_view(scene, camera, point)
        return x, 1 - y
    return project


def knob_turn(objects, angle):
    # Turning a knob about its own axis through its centre. gui_knob_axis is the axis in world
    # space (default up); the angle is anticlockwise looking down that axis.
    points = [v.co for obj in objects for v in obj.data.vertices]
    centre = Vector([(min(p[i] for p in points) + max(p[i] for p in points)) / 2 for i in range(3)])
    axis = Vector(job.get("gui_knob_axis", (0, 0, 1)))
    return Matrix.Translation(centre) @ Matrix.Rotation(math.radians(angle), 4, axis) @ Matrix.Translation(-centre)


def knob_poses(knob):
    # One matrix per position: turned by "angles", or moved by "offsets" (metres, e.g. a battery
    # sliding off)
    spec = job["gui_knobs"][knob]
    if "offsets" in spec:
        return [Matrix.Translation(offset) for offset in spec["offsets"]]
    return [knob_turn(knob_objects[knob], angle) for angle in spec["angles"]]


def render_gui(obj, path):
    # Radio GUI background, plus the click regions as fractions of the image: [x, y, w, h].
    # Knobs get one frame per position: the whole radio with that knob turned. The dialog
    # draws the knob's region of the frame over the background; that rectangle matches the
    # background everywhere except the knob, so panel, shadows and odd-shaped pointer knobs
    # all look right. Knob regions must not overlap. Knobs cast no shadow: a turned knob's
    # shadow would change beyond its region and leave a seam at the region's edge.
    # A "hidden" knob (the MR3000P battery) is left out of the background but still framed, so
    # the dialog can hide or fade its picture to show the radio without it.
    hidden = [part for knob, spec in job.get("gui_knobs", {}).items() if spec.get("hidden") for part in knob_objects[knob]]
    for objects in knob_objects.values():
        for part in objects:
            part.visible_shadow = False
    for part in hidden:
        part.hide_render = True
    framed = [part for knob, spec in job.get("gui_knobs", {}).items() if spec.get("hidden") and spec.get("frame", True)
              for part in knob_objects[knob]]
    project = render(obj, path, job.get("gui_view", (0, 1, 0.5)), size=job.get("gui_size", 1024), extra=framed,
                     light=job.get("gui_light"))
    for part in hidden:
        part.hide_render = False
    # A knob's region covers every position it can turn to
    for knob in job.get("gui_knobs", {}):
        points = list(region_points.get(knob, []))
        region_points[knob] = [pose @ p for pose in knob_poses(knob) for p in points]
    regions = {}
    for name, points in region_points.items():
        xs, ys = zip(*(project(p) for p in points))
        regions[name] = [round(min(xs), 4), round(min(ys), 4), round(max(xs) - min(xs), 4), round(max(ys) - min(ys), 4)]
    regions.update(key_regions(project))
    # A "clip" part's region is cut to the picture: it runs out of the window instead of being
    # drawn past it (the MR3000P's antenna)
    for knob, spec in job.get("gui_knobs", {}).items():
        if spec.get("clip"):
            x, y, w, h = regions[knob]
            x0, y0, x1, y1 = max(0, x), max(0, y), min(1, x + w), min(1, y + h)
            regions[knob] = [round(x0, 4), round(y0, 4), round(x1 - x0, 4), round(y1 - y0, 4)]
    with open(os.path.splitext(path)[0] + ".json", "w") as f:
        json.dump(regions, f)
    log("regions", regions)

    scene = bpy.context.scene
    camera = scene.camera.data
    shifts = {}
    for knob in job.get("gui_knobs", {}):
        # A region reaching past the picture (a battery sliding off) is rendered with the camera
        # shifted so it fits; run_gui crops the frames by the shift (fractions of the picture)
        x, y, w, h = regions[knob]
        dx = min(0, x) or max(0, x + w - 1)
        dy = min(0, y) or max(0, y + h - 1)
        scale = max(scene.render.resolution_x, scene.render.resolution_y)
        camera.shift_x = dx * scene.render.resolution_x / scale
        camera.shift_y = -dy * scene.render.resolution_y / scale
        shifts[knob] = [dx, dy]
        poses = knob_poses(knob)
        for index, pose in enumerate(poses):
            for part in knob_objects[knob]:
                part.matrix_world = pose
            scene.render.filepath = f"{os.path.splitext(path)[0]}_{knob}_{index}.png"
            bpy.ops.render.render(write_still=True)
        for part in knob_objects[knob]:
            part.matrix_world.identity()
        if job["gui_knobs"][knob].get("hidden"):
            # Mask of where the part shows: the rest of the radio as holdout, which cuts it out
            # where it covers the part (run_gui turns this into the click area)
            others = [obj] + [o for k, objects in knob_objects.items() if k != knob for o in objects]
            for other in others:
                other.is_holdout = True
            scene.render.filepath = f"{os.path.splitext(path)[0]}_{knob}_mask.png"
            bpy.ops.render.render(write_still=True)
            for other in others:
                other.is_holdout = False
    camera.shift_x = camera.shift_y = 0
    with open(os.path.splitext(path)[0] + "_shifts.json", "w") as f:
        json.dump(shifts, f)
    log("knob frames", {k: len(knob_poses(k)) for k in job.get("gui_knobs", {})})


def apply_arma_materials(obj):
    # Replace the source materials with one Arma material per texture/rvmat pair. Several
    # source materials can share a pair (e.g. Radio_2 and Radio_2_ON), so faces are remapped
    # to avoid splitting them into separate sections.
    targets = []
    remap = []
    for slot in obj.material_slots:
        # Appending from several files renames repeated materials to "<name>.001".
        source = re.sub(r"\.\d{3}$", "", slot.material.name) if slot.material else ""
        pair = job["materials"].get(source)
        if pair is None:
            raise RuntimeError(f"No texture set for source material {slot.material}")
        if pair not in targets:
            targets.append(pair)
        remap.append(targets.index(pair))
    indices = [0] * len(obj.data.polygons)
    obj.data.polygons.foreach_get("material_index", indices)
    sources = [re.sub(r"\.\d{3}$", "", slot.material.name) if slot.material else "" for slot in obj.material_slots]
    display = split_display(obj, [sources[i] for i in indices]) if job.get("display") else []
    if display:
        targets.append(tuple(job["display"]["pair"]))
    # clear() resets every face's material index, so the remapped indices are set afterwards.
    obj.data.materials.clear()
    for texture, rvmat in targets:
        material = bpy.data.materials.new(rvmat)
        a3 = material.a3ob_properties_material
        a3.texture_type = "CUSTOM"
        a3.color_raw = texture
        a3.material_path = rvmat
        obj.data.materials.append(material)
    # split_display's edge split keeps the faces and their order, so the indices still match
    indices = [remap[i] for i in indices]
    for index in display:
        indices[index] = len(targets) - 1
    obj.data.polygons.foreach_set("material_index", indices)
    log("materials", [(rvmat, indices.count(i)) for i, (_, rvmat) in enumerate(targets)])
    return obj


def split_display(obj, face_sources):
    # The lit display (job "display"): the faces of its source material whose UVs lie on the
    # display's part of the texture. They get their own material and UVs (the box stretched to
    # the whole of the display's small texture), their own part tag so decimation leaves them
    # whole, and are cut loose from the rest so the "display" selection holds exactly them.
    spec = job["display"]
    u0, v0, u1, v1 = spec["uv_box"]
    mesh = obj.data
    uv = mesh.uv_layers.active.data
    faces = []
    for polygon in mesh.polygons:
        if face_sources[polygon.index] != spec["material"]:
            continue
        us = [uv[i].uv[0] for i in polygon.loop_indices]
        vs = [uv[i].uv[1] for i in polygon.loop_indices]
        if u0 <= sum(us) / len(us) <= u1 and v0 <= sum(vs) / len(vs) <= v1:
            faces.append(polygon.index)
    if not faces:
        raise RuntimeError("No display faces found in the display's box")
    for index in faces:
        for i in mesh.polygons[index].loop_indices:
            u, v = uv[i].uv
            uv[i].uv = ((u - u0) / (u1 - u0), (v - v0) / (v1 - v0))
    tags = [0] * len(mesh.polygons)
    mesh.attributes[PART_ATTRIBUTE].data.foreach_get("value", tags)
    tag = max(tags) + 1
    for index in faces:
        tags[index] = tag
    mesh.attributes[PART_ATTRIBUTE].data.foreach_set("value", tags)
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bm.faces.ensure_lookup_table()
    chosen = {bm.faces[i] for i in faces}
    edges = [e for e in bm.edges if len({f in chosen for f in e.link_faces}) > 1]
    bmesh.ops.split_edges(bm, edges=edges)
    bm.to_mesh(mesh)
    bm.free()
    log("display faces", len(faces))
    return faces


def add_display_selection(obj):
    # Named selection "display" (a vertex group) on the display's faces: the model's hidden
    # selection, whose texture and material the game swaps while the radio is on
    rvmat = job["display"]["pair"][1]
    material = next(i for i, m in enumerate(obj.data.materials) if m.a3ob_properties_material.material_path == rvmat)
    verts = {v for p in obj.data.polygons if p.material_index == material for v in p.vertices}
    obj.vertex_groups.new(name=job["display"]["selection"]).add(list(verts), 1.0, "REPLACE")


def add_part_selections(obj):
    # Named selections (vertex groups) on the faces of whole source parts (job "selections": name ->
    # part indices), read from the part tags, which decimation keeps
    tags = [0] * len(obj.data.polygons)
    obj.data.attributes[PART_ATTRIBUTE].data.foreach_get("value", tags)
    for name, indices in job["selections"].items():
        verts = {v for p in obj.data.polygons if tags[p.index] in indices for v in p.vertices}
        if not verts:
            raise RuntimeError(f"Selection {name} has no faces in {obj.name}")
        obj.vertex_groups.new(name=name).add(list(verts), 1.0, "REPLACE")


def main():
    bpy.ops.wm.read_homefile(use_empty=True)
    # Background mode doesn't load user extensions. The extension reads its own preferences
    # while registering, so it has to be added to the (unsaved) preferences too.
    addon_utils.enable(A3OB, default_set=True)
    if not hasattr(bpy.types.Material, "a3ob_properties_material"):
        raise RuntimeError(f"Blender extension {A3OB} (Arma 3 Object Builder) is not installed")

    visual = assemble()
    if job.get("icon"):
        # icon_roll turns the picture, e.g. to lay long antennas diagonally across it
        render(visual, job["icon"], job.get("icon_view", (-0.5, 1, 0.45)), job.get("icon_roll", 0))
    if job.get("gui"):
        render_gui(visual, job["gui"])
    if not job.get("output"):
        return
    apply_arma_materials(visual)
    faces = len(visual.data.polygons)
    for resolution, ratio in job.get("lods") or VISUAL_LODS:
        if ratio < 1 and faces * ratio < MIN_LOD_FACES:
            continue
        obj = visual if resolution == 1 else link(f"visual_{resolution}", visual.data.copy())
        if ratio < 1:
            decimate(obj, ratio)
        if job.get("display"):
            add_display_selection(obj)
        make_lod(obj, LOD_VISUAL, resolution)
    # Once every LOD exists: the lower ones are copies of the first one's mesh, which would bring
    # groups added to it before along, exported again as "<name>.001"
    if job.get("selections"):
        for obj in bpy.context.scene.objects:
            if obj.type == "MESH" and obj.a3ob_properties_object.is_a3_lod and obj.a3ob_properties_object.lod == LOD_VISUAL:
                add_part_selections(obj)

    hull = job.get("hull") or [bounds(visual)]
    # Thin props (cords, a stand) get no shadow box: it would cast a solid rectangle the size of
    # their footprint. Their shadow comes from the lowest visual LOD.
    if job.get("shadow_box", True):
        make_lod(boxes("shadow", hull + ([job["antenna"]] if job.get("antenna") else [])), LOD_SHADOW, 0)
    make_lod(boxes("geometry", hull, job["mass"]), LOD_GEOMETRY, props=(("autocenter", "0"),))
    make_lod(boxes("physx", hull), LOD_PHYSX)
    make_lod(boxes("fire", hull), LOD_FIRE)

    # Worn models (backpacks): the visual and shadow LODs follow the soldier's bone through a named
    # selection of that name (model.cfg skeleton OFP2_ManSkeleton)
    if job.get("bone"):
        for obj in bpy.context.scene.objects:
            if obj.type == "MESH" and obj.a3ob_properties_object.is_a3_lod and obj.a3ob_properties_object.lod in (LOD_VISUAL, LOD_SHADOW):
                obj.vertex_groups.new(name=job["bone"]).add(range(len(obj.data.vertices)), 1.0, "REPLACE")

    for obj in bpy.context.scene.objects:
        if obj.type == "MESH" and PART_ATTRIBUTE in obj.data.attributes:
            obj.data.attributes.remove(obj.data.attributes[PART_ATTRIBUTE])

    # Meshes only: the icon render, in the same run, leaves its sun and camera in the scene
    for obj in bpy.context.scene.objects:
        if obj.type != "MESH":
            continue
        log(obj.name, "lod", obj.a3ob_properties_object.lod, "res", obj.a3ob_properties_object.resolution,
            "faces", len(obj.data.polygons))

    # The exporter switches modes while generating components, which needs an active object.
    bpy.context.view_layer.objects.active = visual
    os.makedirs(os.path.dirname(job["output"]), exist_ok=True)
    result = bpy.ops.a3ob.export_p3d(filepath=job["output"], relative_paths=False, validate_lods=False)
    log("export", result, job["output"])


main()
