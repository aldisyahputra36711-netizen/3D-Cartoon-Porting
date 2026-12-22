"""Drop-in for  `blender -b -y --factory-startup -P script.py -- args`.

  python runtime/run_blender.py script.py -- args...

Uses a Blender executable when one exists (env BLENDER or PATH), otherwise the `bpy` module in this interpreter.
The script sees the same sys.argv shape ("--" then its own args), so the kit's anim/bake/render scripts run unchanged."""
import os, runpy, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    script = os.path.abspath(sys.argv[1])
    rest = sys.argv[2:]
    if rest[:1] == ["--"]: rest = rest[1:]
    from detect import blender_exe
    exe = blender_exe()
    if exe:
        argv = [exe, "-b", "-y", "--factory-startup", "--python-exit-code", "1", "-P", script, "--", *rest]
        os.execv(exe, argv)
    try: import bpy
    except ImportError: sys.exit("No Blender here (no executable, no bpy). Profile C: sources can be prepared, not rendered.")
    bpy.ops.wm.read_factory_settings()                     # --factory-startup
    sys.argv = ["blender", "-b", "--factory-startup", "-P", script, "--", *rest]
    sys.path.insert(0, os.path.dirname(script))
    runpy.run_path(script, run_name="__main__")


if __name__ == "__main__":
    main()
