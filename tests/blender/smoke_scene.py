"""Smoke test: cube + camera + sun + material on a ground plane, Cycles CPU, PNG. Also proves the shadow and determinism.
python runtime/run_blender.py smoke_scene.py -- OUTDIR"""
import bpy, sys, os, json, time, math
import numpy as np
from mathutils import Vector

OUT = sys.argv[sys.argv.index("--") + 1]; os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = 32; sc.cycles.seed = 0
sc.cycles.use_adaptive_sampling = False; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1080, 1920, 50


def mat(name, rgb):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = rgb + (1,); b.inputs["Roughness"].default_value = 0.8
    return m


bpy.ops.mesh.primitive_plane_add(size=40); bpy.context.object.data.materials.append(mat("ground", (0.35, 0.30, 0.22)))
bpy.ops.mesh.primitive_cube_add(size=1.2, location=(0, 0, 0.6)); cube = bpy.context.object
cube.rotation_euler.z = math.radians(30); cube.data.materials.append(mat("red", (0.6, 0.08, 0.05)))
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
cam.location = (0, -7, 4); cam.data.lens = 50
cam.rotation_euler = (Vector((0, 0, 0.6)) - cam.location).to_track_quat("-Z", "Y").to_euler()
sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN")); sc.collection.objects.link(sun)
sun.data.energy = 4; sun.data.angle = math.radians(1)
sun.rotation_euler = Vector((-0.7, 0.4, -0.6)).to_track_quat("-Z", "Y").to_euler()
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
bg = w.node_tree.nodes["Background"]; bg.inputs["Color"].default_value = (0.3, 0.45, 0.7, 1); bg.inputs["Strength"].default_value = 0.6


def render(name):
    sc.render.filepath = os.path.join(OUT, name); t = time.time(); bpy.ops.render.render(write_still=True)
    return round(time.time() - t, 2)


def px(name):
    im = bpy.data.images.load(os.path.join(OUT, name)); a = np.array(im.pixels[:], np.float32).reshape(im.size[1], im.size[0], 4)[..., :3]
    bpy.data.images.remove(im); return a


res = dict(sec_first=render("cube.png"), sec_repeat=render("cube_again.png"))
res["deterministic_max_diff"] = float(np.abs(px("cube.png") - px("cube_again.png")).max())
sun.data.use_shadow = False; render("cube_noshadow.png")
d = px("cube_noshadow.png").mean(2) - px("cube.png").mean(2)
res["shadow_pixels"] = int((d > 0.08).sum()); res["total_pixels"] = int(d.size)
print("RESULT " + json.dumps(res)); json.dump(res, open(os.path.join(OUT, "scene.json"), "w"), indent=1)
