"""Tests that need no Blender. Runs on a TEMPORARY COPY of the project; the delivered kit is never modified.

  python tests/test_noblender.py [--assembly]      (--assembly adds the slow full run of assemble_r6.py)

Audio tones and pattern frames below are TEST FIXTURES, not production material."""
import json, math, os, shutil, subprocess, sys, tempfile, time, wave
import numpy as np
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = tempfile.mkdtemp(prefix="csk_test_")
P = os.path.join(T, "proj")
shutil.copytree(ROOT, P, ignore=shutil.ignore_patterns("__pycache__", "results", ".git", "original"))
KIT = os.path.join(P, "kit"); RM = os.path.join(KIT, "rick-match"); ST = os.path.join(RM, "stories", "01-salted-cows")
ENV = dict(os.environ, CARTOON_FONTS=os.path.join(T, "fonts"), PYTHONDONTWRITEBYTECODE="1")
RESULTS = []


def run(*cmd, cwd=None, ok=0, timeout=900):
    r = subprocess.run(list(cmd), cwd=cwd or P, env=ENV, capture_output=True, text=True, timeout=timeout)
    assert ok is None or r.returncode == ok, "rc=%d (wanted %s)\n%s%s" % (r.returncode, ok, r.stdout[-1500:], r.stderr[-2500:])
    return r


ONLY = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else None


def test(name):
    def deco(fn):
        if ONLY and not any(o in name for o in ONLY): return
        t = time.time()
        try: status, info = "PASS", fn() or ""
        except Exception as e: status, info = "FAIL", "%s: %s" % (type(e).__name__, str(e)[-1800:])
        RESULTS.append((name, status, info, round(time.time() - t, 1)))
        print("%-4s %-34s %6.1fs  %s" % (status, name, time.time() - t, info), flush=True)
    return deco


PY = sys.executable


@test("compile all python")
def _():
    n = 0
    for r, _d, fs in os.walk(P):
        for f in fs:
            if f.endswith(".py"):
                compile(open(os.path.join(r, f), encoding="utf-8-sig").read(), os.path.join(r, f), "exec"); n += 1
    return "%d files" % n


@test("set_root on Linux")
def _():
    out = run(PY, "set_root.py", cwd=KIT).stdout.strip()
    bad = []
    for r, _d, fs in os.walk(KIT):
        for f in fs:
            if f.endswith(".py") and f != "set_root.py":
                for line in open(os.path.join(r, f), encoding="utf-8-sig"):
                    if "cartoon-kit" in line or (KIT + "\\") in line or (KIT in line and "\\rick-match" in line): bad.append(f)
    assert not bad, bad
    return out.split(" at ")[0]


@test("font stand-ins")
def _():
    run(PY, "runtime/fonts.py", ENV["CARTOON_FONTS"])
    m = json.load(open(os.path.join(ENV["CARTOON_FONTS"], "FONT_MAP.json"))); assert len(m) == 13
    return "13 names mapped"


@test("sign/texture painters")
def _():
    done = []
    for s in ("tex_paint.py", "tex_paint_r2.py", "tex_paint_r3.py", "tex_paint_r3b.py", "tex_paint_r3c.py",
              "tex_paint_r5_wallst.py", "s2_paint.py", "s2_paint_watch.py"):
        run(PY, s, cwd=ST); done.append(s)
    n = sum(f.endswith(".png") for _r, _d, fs in os.walk(os.path.join(ST, "tex")) for f in fs)
    assert n > 0
    return "%d scripts, %d png" % (len(done), n)


@test("rig parts repaint vs shipped")
def _():
    parts = os.path.join(ST, "rig", "parts"); roles = sorted(os.listdir(parts))
    ref = os.path.join(T, "parts_ref"); shutil.copytree(parts, ref); shutil.rmtree(parts)
    for i in range(0, len(roles), 8): run(PY, "-I", "rig/toonparts.py", "parts", *roles[i:i + 8], cwd=ST)
    files = sorted(os.path.relpath(os.path.join(r, f), ref) for r, _d, fs in os.walk(ref) for f in fs if f.endswith(".png"))
    exact, worst, diffs = 0, 0.0, []
    for rel in files:
        a = np.asarray(Image.open(os.path.join(ref, rel)).convert("RGBA"), float)
        b = np.asarray(Image.open(os.path.join(parts, rel)).convert("RGBA"), float)
        assert a.shape == b.shape, (rel, a.shape, b.shape)
        d = float(np.abs(a - b).mean()); exact += d == 0; worst = max(worst, d)
        if d: diffs.append((round(d, 3), rel))
    os.makedirs(os.path.join(ROOT, "tests", "results"), exist_ok=True)
    json.dump(dict(files=len(files), pixel_identical=exact, worst_mean_abs_diff_0_255=worst, differing=sorted(diffs, reverse=True)),
              open(os.path.join(ROOT, "tests", "results", "rig_parts_parity.json"), "w"), indent=1)
    sheet = Image.new("RGB", (1200, 600), (120, 140, 160))
    for row, base in enumerate((ref, parts)):
        for i, role in enumerate(("he", "buyer", "hand1", "hand2")):
            im = Image.open(os.path.join(base, role, "body.png")).convert("RGBA"); im.thumbnail((300, 300))
            sheet.paste(im, (i * 300, row * 300), im)
    sheet.save(os.path.join(ROOT, "tests", "results", "rig_parts_shipped_vs_linux.png"))
    assert worst < 2.0, diffs[:5]
    return "%d png, %d identical, worst mean diff %.3f/255" % (len(files), exact, worst)


def write_wav(path, seconds, bursts, sr=48000, freq=220):
    t = np.arange(int(seconds * sr)) / sr; y = np.zeros_like(t)
    for a, b in bursts:
        m = (t >= a) & (t < b); y[m] = 0.4 * np.sin(2 * math.pi * freq * t[m]) * (0.6 + 0.4 * np.sin(2 * math.pi * 5 * t[m]))
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((y * 32767).astype(np.int16).tobytes())


@test("lip sync + face painting")
def _():
    aud = os.path.join(T, "fx.wav"); words = os.path.join(T, "words.json")
    ww = [("maybe", 0.1, 0.55), ("five", 0.65, 1.0), ("barrels", 1.1, 1.7)]
    write_wav(aud, 2.0, [(a, b) for _w, a, b in ww]); json.dump([dict(w=w, s=a, e=b) for w, a, b in ww], open(words, "w"))
    out = run(PY, "-I", "rig/lipsync.py", words, aud, "0", "2", cwd=ST).stdout
    frames = len([l for l in out.splitlines() if l.strip()]); assert frames >= 20, out
    sys.path.insert(0, os.path.join(ST, "chars")); sys.path.insert(0, os.path.join(RM, "kit2"))
    import cast
    jobs = [dict(role="he", key="t%d" % i, fp=dict(cast.EXPR[e])) for i, e in enumerate(("smirk", "laugh", "shout", "shock"))]
    jp = os.path.join(T, "jobs.json"); json.dump(jobs, open(jp, "w"))
    run(PY, "-I", "rig/toonparts.py", "faces", jp, "-j", "2", cwd=ST)
    d = os.path.join(ST, "rig", "faces", "he"); assert len(os.listdir(d)) == 4
    sheet = Image.new("RGB", (1280, 320), (245, 240, 235))
    head = Image.open(os.path.join(ST, "rig", "parts", "he", "head.png")).convert("RGBA")
    for i in range(4):
        c = head.copy(); c.alpha_composite(Image.open(os.path.join(d, "t%d.png" % i)).convert("RGBA")); c.thumbnail((320, 320))
        sheet.paste(c, (i * 320, 0), c)
    sheet.save(os.path.join(ROOT, "tests", "results", "faces_painted_on_linux.png"))
    return "%d lip-sync lines, 4 faces painted" % frames


def pattern_frames(d, offsets, size=(270, 480), name="f%04d.png", noise=0.0, seed=1):
    os.makedirs(d, exist_ok=True)
    rng = np.random.default_rng(seed)
    base = Image.fromarray((rng.random((160, 120)) * 255).astype(np.uint8)).resize((960, 1280), Image.BICUBIC)
    for i, dx in enumerate(offsets):
        a = np.asarray(base.transform(size, Image.AFFINE, (1, 0, 200 + dx, 0, 1, 300), Image.BICUBIC), float)
        if noise: a = a + rng.normal(0, noise, a.shape)
        Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(os.path.join(d, name % (i + 1)))


@test("motion_check verdicts")
def _():
    s = lambda t: t * t * t * (t * (6 * t - 15) + 10)
    cases = {"smooth": ([60 * s(i / 59) + i * 0.6 for i in range(60)], 0),
             "hard_stop": ([i * 9.0 for i in range(30)] + [29 * 9.0 + 0.1 * i for i in range(30)], 1),
             "frozen": ([i * 1.0 for i in range(30)] + [29.0] * 30, 1)}
    got = {}
    for k, (off, want) in cases.items():
        d = os.path.join(T, "mc_" + k); pattern_frames(d, off)
        for est in ([], ["--numpy"]):
            r = run(PY, "-I", os.path.join(RM, "tools", "motion_check.py"), d, *est, ok=want)
            assert ("estimator numpy" if est else "estimator opencv") in r.stdout.replace("  ", " "), r.stdout[:300]
        got[k] = "PASS" if r.returncode == 0 else "FIX"
    return str(got) + " with both cv2 and numpy estimators"


@test("shimmer + check_clip")
def _():
    a, b = os.path.join(T, "sh_ok"), os.path.join(T, "sh_boil")
    pattern_frames(a, [i * 0.2 for i in range(20)]); pattern_frames(b, [i * 0.2 for i in range(20)], noise=8)
    for d in (a, b):                                     # flat area for the gate to look at
        for f in os.listdir(d):
            p = os.path.join(d, f); im = np.asarray(Image.open(p), float).copy(); n = np.random.default_rng(int(f[1:5]))
            im[:200] = 128 + (n.normal(0, 8, im[:200].shape) if d == b else 0); Image.fromarray(im.clip(0, 255).astype(np.uint8)).save(p)
    q = os.path.join(RM, "world", "w10_s09", "shimmer.py")
    run(PY, "-I", q, a, ok=0); run(PY, "-I", q, b, ok=1)
    assert "20 frames" in run(PY, os.path.join(RM, "world", "w10_s09", "check_clip.py"), a).stdout
    return "steady=PASS, noisy=FAIL, f%04d names found"


@test("camera gate.py")
def _():
    def fx(path, speeds, zoom):
        json.dump(dict(cuts=[], rows=[dict(t=i / 12, ok=True, lap=100.0, speed=v, zoom=z) for i, (v, z) in enumerate(zip(speeds, zoom))]), open(path, "w"))
    good, bad = os.path.join(T, "g.json"), os.path.join(T, "b.json")
    fx(good, [0.06] * 80 + [0.45] * 20, [-10] * 20 + [10] * 80); fx(bad, [0.2] * 100, [0] * 100)
    g = os.path.join(RM, "study_camera", "gate.py")
    assert "GATE PASS" in run(PY, "-I", g, good).stdout and "GATE FAIL" in run(PY, "-I", g, bad).stdout
    return "in-range=PASS, out-of-range=FAIL"


@test("camera_measure.py + cuts.py")
def _():
    d = os.path.join(T, "cm"); pattern_frames(d, [i * 1.0 for i in range(72)], size=(240, 426))
    mp4, js = os.path.join(T, "cm.mp4"), os.path.join(T, "cm.json")
    run("ffmpeg", "-v", "error", "-framerate", "24", "-i", os.path.join(d, "f%04d.png"), "-pix_fmt", "yuv420p", mp4)
    run(PY, "-I", os.path.join(RM, "study_camera", "camera_measure.py"), mp4, js)
    sp = np.median([r["speed"] for r in json.load(open(js))["rows"] if r["ok"]])
    assert abs(sp - 0.1) < 0.02, sp                     # 1 px/frame * 24 / 240 px = 0.1 fw/s
    return "known pan 0.100 fw/s measured as %.3f" % sp


FAKE = "import sys,os;o,r=sys.argv[1:];a,b=map(int,r.split('-'));os.makedirs(o);[open(os.path.join(o,'f%04d.png'%f),'w').write('x') for f in range(a,b+1)]"


@test("render_queue resume + lock")
def _():
    q = os.path.join(P, "runtime", "render_queue.py"); out = os.path.join(T, "q", "out"); lock = os.path.join(T, "q", "lock")
    args = [PY, q, "--frames", "1-10", "--chunk", "4", "--out", out, "--lock", lock, "--", PY, "-c", FAKE, "{out}", "{frames}"]
    run(*args); assert len(os.listdir(out)) == 10
    os.remove(os.path.join(out, "f0006.png")); shutil.rmtree(out + "_chunks"); before = os.stat(os.path.join(out, "f0001.png")).st_mtime_ns
    r = run(*args); assert "chunk 6-6" in r.stdout and os.stat(os.path.join(out, "f0001.png")).st_mtime_ns == before
    os.mkdir(lock); run(*args, ok=3); os.rmdir(lock)
    return "10/10, re-rendered only the missing frame, held lock refused (fake renderer)"


@test("watchdog on Linux")
def _():
    w = os.path.join(RM, "render", "watchdog.py"); d = os.path.join(T, "wd")
    run(PY, w, "--watch", d, "--", PY, "-c", "print(1)", ok=0)
    r = run(PY, w, "--watch", d, "--stall", "5", "--", PY, "-c", "import time;time.sleep(120)", ok=124, timeout=60)
    assert "stall" in r.stdout
    return "rc 0 passthrough; stalled child killed (124)"


@test("asset_import layout + guards")
def _():
    A = os.path.join(T, "assets"); src = os.path.join(T, "dl"); os.makedirs(src)
    fs = []
    for n in ("sparse_grass_diff_1k.jpg", "sparse_grass_nor_gl_1k.jpg", "sparse_grass_rough_1k.jpg"):
        p = os.path.join(src, n); Image.new("RGB", (8, 8)).save(p); fs.append(p)
    ai = os.path.join(P, "runtime", "asset_import.py")
    run(PY, ai, "tex", "sparse_grass", *fs, "--assets", A)
    assert sorted(os.listdir(os.path.join(A, "sparse_grass"))) == [".done", "Diffuse.jpg", "Rough.jpg", "nor_gl.jpg"]
    run(PY, ai, "tex", "sparse_grass", *fs, "--assets", A, ok=1)                                   # never overwrite
    run(PY, ai, "file", "../x.bin", fs[0], "--source", "u", "--license", "CC0", "--assets", A, ok=1)   # no escape
    run(PY, ai, "file", "sfx/a.mp3", fs[0], "--source", "u", "--license", "CC BY-NC", "--assets", A, ok=1)
    return "flat map names; overwrite, path escape and NC licence refused (dummy files)"


@test("loudness + freezedetect (ffmpeg)")
def _():
    a = os.path.join(T, "tone.wav"); write_wav(a, 8, [(0, 8)]); n = os.path.join(T, "tone_n.wav")
    run("ffmpeg", "-v", "error", "-i", a, "-af", "loudnorm=I=-14:TP=-2:LRA=11", "-ar", "48000", n)
    out = run("ffmpeg", "-nostats", "-i", n, "-af", "ebur128", "-f", "null", "-").stderr
    val = float(out.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0])
    assert -15 <= val <= -13, val
    st = run("ffmpeg", "-f", "lavfi", "-i", "color=c=gray:s=64x64:d=1:r=24", "-vf", "freezedetect=n=0.001:d=0.2", "-f", "null", "-").stderr
    assert "freeze_start" in st
    return "tone normalised to %.1f LUFS; frozen clip detected" % val


if "--assembly" in sys.argv:
    @test("assemble_r6.py end to end")
    def _():
        src = open(os.path.join(ST, "assemble_r6.py"), encoding="utf-8").read()
        ns = {}; exec(src[src.index("SLOTS = ["):src.index("over = dict")], ns)
        exec(src[src.index('FL = "foley/"'):src.index("def loudest")], ns)
        total = 0
        for k, d, n in ns["SLOTS"]:
            fd = os.path.join(ST, d); os.makedirs(fd)
            for f in range(1, n + 1):
                im = Image.new("RGB", (54, 96), ((total * 3) % 255, 90, 120)); x = total % 40
                ImageDraw.Draw(im).rectangle([x, 30, x + 14, 70], fill=(240, 240, 200)); im.save(os.path.join(fd, "f%04d.png" % f)); total += 1
        lib = os.path.join(KIT, "sfx_library")
        tone = os.path.join(T, "fx_foley.mp3"); w = os.path.join(T, "fx_foley.wav"); write_wav(w, 40, [(0, 40)], freq=330)
        run("ffmpeg", "-v", "error", "-i", w, tone)
        for rel in {c[1] for c in ns["FOLEY"]} | {"music/699748_western_theme_by_humanoide9000.mp3"}:
            os.makedirs(os.path.dirname(os.path.join(lib, rel)), exist_ok=True); shutil.copy(tone, os.path.join(lib, rel))
        os.makedirs(os.path.join(ST, "audio")); os.makedirs(os.path.join(ST, "clips"), exist_ok=True)
        run("ffmpeg", "-v", "error", "-i", w, "-t", "77", os.path.join(ST, "audio", "vo.mp3"))
        run(PY, "-I", "assemble_r6.py", "fixture_full", cwd=ST)
        out = os.path.join(ST, "clips", "fixture_full.mp4")
        info = run("ffprobe", "-v", "error", "-count_frames", "-show_entries", "stream=codec_name,width,height,r_frame_rate,nb_read_frames", "-of", "json", out).stdout
        v = json.loads(info)["streams"][0]
        assert (v["width"], v["height"], v["r_frame_rate"], int(v["nb_read_frames"])) == (1080, 1920, "24/1", total), v
        rep = open(os.path.join(ST, "clips", "fixture_full", "_report.txt")).read()
        line = next(l for l in rep.splitlines() if l.startswith("video "))
        shutil.copy(os.path.join(ST, "clips", "fixture_full", "_report.txt"), os.path.join(ROOT, "tests", "results", "assembly_fixture_report.txt"))
        return line + " | 1080x1920 h264 (FIXTURE frames and tones)"

os.makedirs(os.path.join(ROOT, "tests", "results"), exist_ok=True)
json.dump([dict(test=n, status=s, info=i, seconds=t) for n, s, i, t in RESULTS],
          open(os.path.join(ROOT, "tests", "results", "noblender_partial.json" if ONLY else "noblender.json"), "w"), indent=1)
shutil.rmtree(T, ignore_errors=True)
fails = [r for r in RESULTS if r[1] == "FAIL"]
print("\n%d passed, %d failed" % (len(RESULTS) - len(fails), len(fails)))
sys.exit(1 if fails else 0)
