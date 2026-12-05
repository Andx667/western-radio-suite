"""Blender half of tools/promo/build_promo.py. Not meant to be run directly.

Loads the scene items from the source entities, places them on a table and renders one shot.
Takes one JSON file after "--": items (name -> parts, as in build_models.py), place
([item, location, rotation in degrees]; items rest on the table, location z lifts them),
lights ([name, location, target, watts, size, colour]), camera (loc, target, lens, fstop,
focus), size, samples, world, exposure, transparent (no table or background) and out.
"""
import json
import math
import os
import sys

import bpy
from mathutils import Euler, Matrix, Vector

job = json.load(open(sys.argv[sys.argv.index("--") + 1]))


def placement(offset, rotation):
    if not isinstance(rotation, list):
        rotation = [0, 0, rotation]
    return Matrix.Translation(offset) @ Euler([math.radians(a) for a in rotation], "XYZ").to_matrix().to_4x4()



def load_item(name):
    # The item's mesh objects, with its footprint centred on the origin and resting on Z = 0
    objs = []
    for entity, offset, *extra in job["items"][name]:
        m = placement(offset, extra[0] if extra else 0)
        keep = extra[1] if len(extra) > 1 else None
        with bpy.data.libraries.load(os.path.join(job["entities"], f"{entity}.blend"), link=False) as (src, dst):
            dst.objects = list(src.objects)
        for obj in dst.objects:
            bpy.context.scene.collection.objects.link(obj)
        bpy.context.view_layer.update()
        for obj in dst.objects:
            if obj.type != "MESH" or (keep and not obj.name.startswith(tuple(keep))):
                bpy.data.objects.remove(obj)
                continue
            mw = m @ obj.matrix_world
            obj.parent = None
            obj.data = obj.data.copy()
            obj.data.transform(mw)
            obj.matrix_world.identity()
            objs.append(obj)
    pts = [v.co for o in objs for v in o.data.vertices]
    lo = [min(p[i] for p in pts) for i in range(3)]
    hi = [max(p[i] for p in pts) for i in range(3)]
    shift = Matrix.Translation(((lo[0] + hi[0]) / -2, (lo[1] + hi[1]) / -2, -lo[2]))
    for o in objs:
        o.data.transform(shift)
    return objs


# Clean default scene
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o)

for item, loc, rot in job["place"]:
    objs = load_item(item)
    empty = bpy.data.objects.new(item, None)
    bpy.context.scene.collection.objects.link(empty)
    for o in objs:
        o.parent = empty
    empty.location = loc
    empty.rotation_euler = Euler([math.radians(a) for a in rot], "XYZ")
    bpy.context.view_layer.update()
    # Rest on the table (loc z is then an extra lift)
    low = min((o.matrix_world @ v.co).z for o in objs for v in o.data.vertices)
    empty.location.z -= low

scene = bpy.context.scene

# Table: dark worn wood from procedural noise
bpy.ops.mesh.primitive_plane_add(size=6, location=(0, 0, 0))
table = bpy.context.active_object
mat = bpy.data.materials.new("table")
mat.use_nodes = True
nt = mat.node_tree
bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
tc = nt.nodes.new("ShaderNodeTexCoord")
mapping = nt.nodes.new("ShaderNodeMapping")
mapping.inputs["Scale"].default_value = (1.0, 18.0, 1.0)
wave = nt.nodes.new("ShaderNodeTexNoise")
wave.inputs["Scale"].default_value = 6.0
wave.inputs["Detail"].default_value = 12.0
ramp = nt.nodes.new("ShaderNodeValToRGB")
ramp.color_ramp.elements[0].color = tuple(job.get("wood0", (0.012, 0.007, 0.004))) + (1,)
ramp.color_ramp.elements[1].color = tuple(job.get("wood1", (0.05, 0.025, 0.012))) + (1,)
nt.links.new(tc.outputs["Object"], mapping.inputs["Vector"])
nt.links.new(mapping.outputs["Vector"], wave.inputs["Vector"])
nt.links.new(wave.outputs["Fac"], ramp.inputs["Fac"])
nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
bsdf.inputs["Roughness"].default_value = 0.45
table.data.materials.append(mat)
# Transparent shots (the mod logo): no table, no background
if job.get("transparent"):
    table.hide_render = True
    scene.render.film_transparent = True

# World: near black
world = bpy.data.worlds.new("promo")
world.use_nodes = True
bg = next(n for n in world.node_tree.nodes if n.type == "BACKGROUND")
bg.inputs[0].default_value = (0.01, 0.012, 0.015, 1)
bg.inputs[1].default_value = job.get("world", 1.0)
scene.world = world


def area(name, loc, target, energy, size, color):
    light = bpy.data.lights.new(name, "AREA")
    light.energy = energy
    light.size = size
    light.color = color
    obj = bpy.data.objects.new(name, light)
    obj.location = loc
    obj.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    scene.collection.objects.link(obj)


for name, loc, target, energy, size, color in job["lights"]:
    area(name, loc, target, energy, size, color)

cam_spec = job["camera"]
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
scene.collection.objects.link(cam)
cam.location = cam_spec["loc"]
cam.rotation_euler = (Vector(cam_spec["target"]) - Vector(cam_spec["loc"])).to_track_quat("-Z", "Y").to_euler()
cam.data.lens = cam_spec.get("lens", 50)
if cam_spec.get("fstop"):
    cam.data.dof.use_dof = True
    cam.data.dof.focus_distance = (Vector(cam_spec.get("focus", cam_spec["target"])) - Vector(cam_spec["loc"])).length
    cam.data.dof.aperture_fstop = cam_spec["fstop"]
scene.camera = cam

try:
    scene.render.engine = "CYCLES"
except TypeError:
    pass
scene.cycles.samples = job.get("samples", 128)
scene.cycles.use_denoising = True
try:
    prefs = bpy.context.preferences.addons["cycles"].preferences
    for backend in ("OPTIX", "CUDA", "HIP", "ONEAPI"):
        try:
            prefs.compute_device_type = backend
            prefs.get_devices()
            if any(d.type == backend for d in prefs.devices):
                for d in prefs.devices:
                    d.use = True
                scene.cycles.device = "GPU"
                print("PROMO device", backend)
                break
        except TypeError:
            continue
except Exception as e:
    print("PROMO gpu fail", e)
w, h = job["size"]
scene.render.resolution_x, scene.render.resolution_y = w, h
scene.render.resolution_percentage = job.get("percent", 100)
try:
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = job.get("look", "AgX - Medium High Contrast")
except TypeError:
    pass
scene.view_settings.exposure = job.get("exposure", 0)
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGBA"
scene.render.filepath = job["out"]
bpy.ops.render.render(write_still=True)
print("PROMO done", job["out"])
