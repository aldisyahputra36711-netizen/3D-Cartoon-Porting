"""Stand-ins for the Windows fonts the kit's painters ask for. The look of painted signs DIFFERS from the original.

  python runtime/fonts.py <out_dir> [--user DIR]     then:  export CARTOON_FONTS=<out_dir>

Files in --user (your own copies with the Windows file names, uploaded by you) win over stand-ins.
Writes <out_dir>/FONT_MAP.json saying exactly which file stands for which."""
import json, os, shutil, subprocess, sys

WANT = {  # windows file name: candidate (family, style), best first; DejaVu is the last resort
    "ROCK.TTF": [("Zilla Slab", "Regular"), ("Bitter", "Regular")], "ROCKB.TTF": [("Zilla Slab", "Bold"), ("Bitter", "Bold")],
    "ROCKEB.TTF": [("Alfa Slab One", "Regular"), ("Bitter", "Bold")], "GARA.TTF": [("EB Garamond", "Regular"), ("Cardo", "Regular")],
    "GARABD.TTF": [("EB Garamond", "Bold"), ("Cardo", "Bold")], "PLAYBILL.TTF": [("Rye", "Regular"), ("Anton", "Regular")],
    "SHOWG.TTF": [("Bangers", "Regular"), ("Anton", "Regular")], "georgiai.ttf": [("Gelasio", "Italic")],
    "arial.ttf": [("Liberation Sans", "Regular")], "arialbd.ttf": [("Liberation Sans", "Bold")],
    "ariblk.ttf": [("Archivo Black", "Regular"), ("Liberation Sans", "Bold")],
    "consola.ttf": [("Liberation Mono", "Regular")], "consolab.ttf": [("Liberation Mono", "Bold")],
}


def match(family, style):
    r = subprocess.run(["fc-match", "-f", "%{family}|%{file}", "%s:style=%s" % (family, style)], capture_output=True, text=True)
    fam, _, path = r.stdout.partition("|")
    return path if family in fam.split(",") else None       # fc-match always answers something; accept the real family only


def build(out, user=None):
    os.makedirs(out, exist_ok=True); used = {}
    for win, cands in WANT.items():
        src = os.path.join(user, win) if user and os.path.isfile(os.path.join(user, win)) else None
        src = src or next(filter(None, (match(*c) for c in cands + [("DejaVu Sans", "Bold")])), None)
        if not src: raise SystemExit("no stand-in found for " + win)
        shutil.copyfile(src, os.path.join(out, win)); used[win] = src
    json.dump(used, open(os.path.join(out, "FONT_MAP.json"), "w"), indent=1)
    return used


if __name__ == "__main__":
    user = sys.argv[sys.argv.index("--user") + 1] if "--user" in sys.argv else None
    for k, v in build(sys.argv[1], user).items(): print(k, "<-", v)
