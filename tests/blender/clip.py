"""Original toonrig.Toon + flatshade cards, unchanged, in a tiny scene: lighting, real shadows, IK, keyed poses.
python runtime/run_blender.py smoke_rig.py -- STORY_DIR OUTDIR [pct] [samples]"""
import bpy, sys, os, json, time, math
import numpy as np
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

a = sys.argv[sys.argv.index("--") + 1:]
FR = a[a.index("--frames") + 1]; a = a[:a.index("--frames")]
STORY, OUT = os.path.abspath(a[0]), os.path.abspath(a[1]); PCT = int(a[2]) if len(a) > 2 else 50; SPP = int(a[3]) if len(a) > 3 else 32
os.makedirs(OUT, exist_ok=True)
for p in (STORY, os.path.join(STORY, "rig"), os.path.abspath(os.path.join(STORY, "..", "..", "kit2"))): sys.path.insert(0, p)
import sets as S
import toonrig as R

bpy.ops.wm.read_factory_settings(use_empty=True)
S.render_settings(SPP)                                 # the kit's own settings
sc = bpy.context.scene; sc.cycles.device = "CPU"       # only change: no GPU here
sc.render.resolution_percentage = PCT
sc.render.image_settings.color_depth = "8"
NF = 48


def mat(name, rgb):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = rgb + (1,); b.inputs["Roughness"].default_value = 0.85
    return m


bpy.ops.mesh.primitive_plane_add(size=60); gm = mat("ground", (0.42, 0.30, 0.17)); bpy.context.object.data.materials.append(gm)
nt = gm.node_tree; tc = nt.nodes.new("ShaderNodeTexCoord"); nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 3.0; nz.inputs["Detail"].default_value = 3.0
nt.links.new(tc.outputs["Object"], nz.inputs["Vector"]); rp = nt.nodes.new("ShaderNodeValToRGB")
rp.color_ramp.elements[0].position = 0.4; rp.color_ramp.elements[0].color = (0.16, 0.10, 0.05, 1); rp.color_ramp.elements[1].position = 0.6; rp.color_ramp.elements[1].color = (0.55, 0.42, 0.24, 1)
nt.links.new(nz.outputs["Fac"], rp.inputs["Fac"]); nt.links.new(rp.outputs["Color"], nt.nodes["Principled BSDF"].inputs["Base Color"])
crate_at = Vector((1.25, 0.1, 0.5))
bpy.ops.mesh.primitive_cube_add(size=0.5, location=(crate_at.x, crate_at.y, 0.25)); bpy.context.object.data.materials.append(mat("wood", (0.25, 0.11, 0.04)))
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.lens = 50; cam.data.sensor_fit = "AUTO"; cam.data.sensor_width = 36; cam.rotation_mode = "QUATERNION"
cam.location = (0, -7.2, 2.6); cam.rotation_quaternion = (Vector((0, 0, 0.85)) - cam.location).to_track_quat("-Z", "Y")
sun_from = Vector((0.75, -0.35, 0.55)).normalized()
sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN")); sc.collection.objects.link(sun)
sun.data.energy = 4.0; sun.data.angle = math.radians(0.8); sun.data.color = (1.0, 0.9, 0.74)
sun.rotation_euler = (-sun_from).to_track_quat("-Z", "Y").to_euler()
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
bg = w.node_tree.nodes["Background"]; bg.inputs["Color"].default_value = (0.35, 0.52, 0.82, 1); bg.inputs["Strength"].default_value = 0.7
key = bpy.data.objects.new("fire_key", None); sc.collection.objects.link(key); key.location = sun_from * 60
bpy.context.view_layer.update()
S.one_shadow_check()

ra, rb = Vector((-0.65, 0, 0)), Vector((0.55, 0, 0))
A = R.Toon("a", "he", 1.8, key, cam, seed=1, root=lambda f: ra)
B = R.Toon("b", "buyer", 1.75, key, cam, seed=2, root=lambda f: rb)
# keyed acting: A raises an arm and hops; B reaches for the crate (IK onto a world point)
A.key(1, aRx=1.2, aRy=2.2, lean=0, hop=0, mo_open=0.0, mo_smile=0.1)
A.key(24, aRx=2.0, aRy=5.0, lean=8, hop=0.35, mo_open=0.7, mo_smile=0.8)
A.key(48, aRx=1.2, aRy=2.2, lean=0, hop=0, mo_open=0.0, mo_smile=0.3)
grip = Vector((crate_at.x - 0.15, crate_at.y - 0.25, 0.55))
B.grab["R"] = lambda f: grip
B.key(1, gR=0, lean=0); B.key(24, gR=1, lean=14); B.key(48, gR=1, lean=14)
from shotlib import EaseCam
# move, land, hold: hold wide 1-8, push in 8-36, hold 36-48
ec = EaseCam([(1, (0, -7.2, 2.6), (0, 0, 0.85), 50), (8, (0, -7.2, 2.6), (0, 0, 0.85), 50),
              (36, (0.15, -5.9, 2.15), (0.05, 0, 0.95), 50), (48, (0.15, -5.9, 2.15), (0.05, 0, 0.95), 50)])
def set_cam(f):
    loc, at, lens = ec.at(f); cam.location = loc; cam.rotation_quaternion = (at - loc).to_track_quat("-Z", "Y"); cam.data.lens = lens
    bpy.context.view_layer.update()
frames = list(range(1, NF + 1))
A.solve(frames); B.solve(frames)
t = time.time(); faces = R.paint_faces([A, B], frames); face_sec = round(time.time() - t, 1)


def pose(f):
    sc.frame_set(f); set_cam(f)
    for T in (A, B): T.pose(f, faces[(T.name, f)])
    bpy.context.view_layer.update()



sc.render.use_persistent_data = True
lo, hi = (int(x) for x in FR.split("-"))
for f in range(lo, hi + 1):
    pose(f); sc.render.filepath = os.path.join(OUT, "f%04d.png" % f); bpy.ops.render.render(write_still=True)
