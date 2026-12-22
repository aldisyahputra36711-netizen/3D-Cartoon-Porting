"""Report what THIS session can really do. Run it first in every new session: nothing is assumed to persist.

  python runtime/detect.py            # facts only, no rendering
  python runtime/detect.py --probe    # also render a real test frame (needed before claiming level A or B)

Blender levels   A  blender executable renders a real frame      B  `bpy` module renders a real frame
                 C  bpy/blender present but no frame proven      D  no Blender at all
Operating profile: A = FULL BLENDER (level A), B = PYTHON/BPY (level B), C = SOURCE AND EXPORT (C or D)."""
import importlib.metadata as md
import importlib.util
import json, os, platform, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PACKAGES = {"bpy": "bpy", "numpy": "numpy", "PIL": "pillow", "scipy": "scipy", "cv2": "opencv-python-headless",
            "faster_whisper": "faster-whisper", "soundfile": "soundfile", "matplotlib": "matplotlib", "requests": "requests"}


def blender_exe():
    for c in (os.environ.get("BLENDER"), shutil.which("blender"),
              r"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe",
              r"C:\Program Files\Blender Foundation\Blender 5.2\blender.exe"):
        if c and os.path.isfile(c): return c
    return None


def package(mod):
    if importlib.util.find_spec(mod) is None: return None
    try: return md.version(PACKAGES[mod])
    except md.PackageNotFoundError: return "installed"


def mem_gb():
    try:
        kv = dict(l.split(":", 1) for l in open("/proc/meminfo"))
        total, free = int(kv["MemTotal"].split()[0]), int(kv["MemAvailable"].split()[0])
    except OSError: return None
    out = {"total": round(total / 1048576, 2), "available": round(free / 1048576, 2)}
    try:
        lim = open("/sys/fs/cgroup/memory.max").read().strip()
        if lim != "max": out["cgroup_limit"] = round(int(lim) / 2**30, 2)
    except OSError: pass
    return out


PROBE = '''import bpy, sys, os
out = sys.argv[sys.argv.index("--") + 1]
sc = bpy.context.scene
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = 4
sc.render.resolution_x = sc.render.resolution_y = 64
sc.render.filepath = out; bpy.ops.render.render(write_still=True)
print("BLENDER_VERSION", bpy.app.version_string)
'''


def probe():
    """render the factory cube; only a real, non-flat PNG counts"""
    with tempfile.TemporaryDirectory() as d:
        script, png = os.path.join(d, "probe_scene.py"), os.path.join(d, "probe.png")
        open(script, "w").write(PROBE)
        try:
            r = subprocess.run([sys.executable, os.path.join(HERE, "run_blender.py"), script, "--", png],
                               capture_output=True, text=True, timeout=300)
        except subprocess.TimeoutExpired: return {"ok": False, "error": "timeout 300 s"}
        if r.returncode or not os.path.exists(png): return {"ok": False, "error": (r.stderr or r.stdout)[-800:]}
        from PIL import Image
        lo, hi = Image.open(png).convert("L").getextrema()
        ver = next((l.split(" ", 1)[1] for l in r.stdout.splitlines() if l.startswith("BLENDER_VERSION")), "?")
        return {"ok": hi - lo > 10, "version": ver, "pixel_range": [lo, hi]}


def report(do_probe=False):
    exe = blender_exe(); bpy_v = package("bpy")
    rep = {"os": platform.platform(), "arch": platform.machine(), "python": platform.python_version(),
           "cpus": len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else os.cpu_count(),
           "ram_gb": mem_gb(), "disk_free_gb": round(shutil.disk_usage(os.getcwd()).free / 2**30, 1),
           "blender_exe": exe, "packages": {m: package(m) for m in PACKAGES},
           "ffmpeg": shutil.which("ffmpeg"), "ffprobe": shutil.which("ffprobe"),
           "gpu_nvidia": bool(shutil.which("nvidia-smi")), "gpu_dri": os.path.exists("/dev/dri"),
           "render_probe": probe() if do_probe and (exe or bpy_v) else None}
    proven = bool(rep["render_probe"] and rep["render_probe"]["ok"])
    level = "A" if proven and exe else "B" if proven else "C" if (exe or bpy_v) else "D"
    rep["blender_level"] = level
    rep["profile"] = {"A": "A (FULL BLENDER)", "B": "B (PYTHON/BPY)"}.get(level, "C (SOURCE AND EXPORT)")
    rep["eevee"] = "not probed (needs a GPU context)" if (rep["gpu_dri"] or rep["gpu_nvidia"]) else "unavailable: no GPU device"
    return rep


if __name__ == "__main__":
    print(json.dumps(report("--probe" in sys.argv), indent=1))
