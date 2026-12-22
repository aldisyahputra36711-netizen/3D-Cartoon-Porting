"""Original toonrig.Toon + flatshade cards, unchanged, in a tiny scene: lighting, real shadows, IK, keyed poses.
python runtime/run_blender.py smoke_rig.py -- STORY_DIR OUTDIR [pct] [samples]"""
import bpy, sys, os, json, time, math
import numpy as np
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

a = sys.argv[sys.argv.index("--") + 1:]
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


bpy.ops.mesh.primitive_plane_add(size=60); bpy.context.object.data.materials.append(mat("ground", (0.42, 0.30, 0.17)))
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
frames = list(range(1, NF + 1))
A.solve(frames); B.solve(frames)
t = time.time(); faces = R.paint_faces([A, B], frames); face_sec = round(time.time() - t, 1)


def pose(f):
    sc.frame_set(f); bpy.context.view_layer.update()
    for T in (A, B): T.pose(f, faces[(T.name, f)])
    bpy.context.view_layer.update()


def render(f, name):
    pose(f); sc.render.filepath = os.path.join(OUT, name); t = time.time(); bpy.ops.render.render(write_still=True)
    return round(time.time() - t, 2)


def px(name):
    im = bpy.data.images.load(os.path.join(OUT, name)); im.colorspace_settings.name = "Non-Color"; im.reload()
    x = np.array(im.pixels[:], np.float32).reshape(im.size[1], im.size[0], 4)[..., :3]; bpy.data.images.remove(im); return x


def scr(p):
    v = world_to_camera_view(sc, cam, p); return Vector((v.x * sc.render.resolution_x * PCT / 100, v.y * sc.render.resolution_y * PCT / 100))


res = dict(pct=PCT, samples=SPP, face_paint_sec=face_sec, sec_per_frame={})
for f in (1, 12, 24, 48):
    res["sec_per_frame"][f] = render(f, "rig_f%02d.png" % f)

# ---- measurements (frame 24)
pose(24)
hand = B.hands["R"].matrix_world.translation.copy()
res["ik_hand_to_target_px"] = round((scr(hand) - scr(grip)).length, 2)
res["card_vs_camera_angle_deg"] = round(math.degrees((A.o_body.matrix_world.to_quaternion() @ Vector((0, 0, 1))).angle(cam.matrix_world.to_quaternion() @ Vector((0, 0, 1)))), 3)
base = px("rig_f24.png")
# real shadows: the same frame with the card shadow twins off
for T in (A, B):
    for part, sh in T._shadow: sh.visible_shadow = False
sc.render.filepath = os.path.join(OUT, "rig_f24_noshadow.png"); bpy.ops.render.render(write_still=True)
d = px("rig_f24_noshadow.png").mean(2) - base.mean(2)
res["card_shadow_pixels"] = int((d > 0.06).sum())
for T in (A, B):
    for part, sh in T._shadow: sh.visible_shadow = True
# live light on the card: move fire_key to the other side, compare the card's right half vs left half
# live light: move fire_key to the other side and save the frame; light_check.py compares the two
key.location = Vector((-sun_from.x, sun_from.y, sun_from.z)) * 60; bpy.context.view_layer.update()
sc.render.filepath = os.path.join(OUT, "rig_f24_keyleft.png"); bpy.ops.render.render(write_still=True)
print("RESULT " + json.dumps(res)); json.dump(res, open(os.path.join(OUT, "rig.json"), "w"), indent=1)
