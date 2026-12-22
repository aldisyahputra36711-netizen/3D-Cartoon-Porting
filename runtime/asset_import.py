"""Put assets YOU downloaded (on the phone) and uploaded into the layout the kit expects, and log file/source/size/licence.

  python runtime/asset_import.py checklist                         # what the Salted Cows sets use
  python runtime/asset_import.py tex  <id> <files or .zip>...      # -> assets/<id>/Diffuse.jpg nor_gl.jpg Rough.jpg ...
  python runtime/asset_import.py hdri <id> <file.hdr>              # -> assets/dl_hdri/
  python runtime/asset_import.py model <id> <model.zip>            # glTF zip -> assets/<id>/
  python runtime/asset_import.py file <dest-rel> <file> --source URL --license "CC0" [--author NAME]   # cow, sfx, music
Options: --assets DIR (default kit/rick-match/assets). Poly Haven items are recorded as CC0 with their page URL."""
import argparse, csv, io, os, re, sys, time, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEX_MAPS = {"diff": "Diffuse", "diffuse": "Diffuse", "col": "Diffuse", "nor_gl": "nor_gl", "rough": "Rough",
            "disp": "Displacement", "ao": "AO", "arm": "arm"}


def log(assets, rel, size, source, licence, author):
    p = os.path.join(assets, "ASSET_LOG.csv"); new = not os.path.exists(p)
    with open(p, "a", newline="") as f:
        w = csv.writer(f)
        if new: w.writerow(["date", "file", "bytes", "source", "licence", "author"])
        w.writerow([time.strftime("%Y-%m-%d"), rel, size, source, licence, author])


def put(assets, rel, data, source, licence, author=""):
    dest = os.path.realpath(os.path.join(assets, rel))
    if not dest.startswith(os.path.realpath(assets) + os.sep): sys.exit("refusing path outside assets: " + rel)
    if os.path.exists(dest): sys.exit("never overwrite: " + dest)
    os.makedirs(os.path.dirname(dest), exist_ok=True); open(dest, "wb").write(data)
    log(assets, rel, len(data), source, licence, author); print("+", rel, len(data))


def members(paths):
    for p in paths:
        if p.lower().endswith(".zip"):
            with zipfile.ZipFile(p) as z:
                for n in z.namelist():
                    if not n.endswith("/"): yield n, z.read(n)
        else: yield os.path.basename(p), open(p, "rb").read()


def tex_map(name):
    m = re.search(r"_(nor_gl|diffuse|diff|col|rough|disp|ao|arm)_\d+k\.(jpg|jpeg|png)$", name, re.I)
    return TEX_MAPS[m[1].lower()] if m else None


def main(argv=None):
    ap = argparse.ArgumentParser(); ap.add_argument("kind", choices=["checklist", "tex", "hdri", "model", "file"])
    ap.add_argument("args", nargs="*"); ap.add_argument("--assets", default=os.path.join(ROOT, "kit", "rick-match", "assets"))
    ap.add_argument("--source"); ap.add_argument("--license", dest="licence"); ap.add_argument("--author", default="")
    a = ap.parse_args(argv); A = a.assets
    if a.kind == "checklist":
        sys.path.insert(0, os.path.join(ROOT, "scripts")); import polyhaven
        for kind, ids in polyhaven.SALTED_COWS.items():
            for i in ids:
                have = os.path.exists(os.path.join(A, i, ".done")) or (kind == "hdri" and any(
                    n.startswith(i) for n in (os.listdir(os.path.join(A, "dl_hdri")) if os.path.isdir(os.path.join(A, "dl_hdri")) else [])))
                print("[%s] %-5s https://polyhaven.com/a/%s" % ("x" if have else " ", kind, i))
        print("[%s] cow   dl_cow/quaternius_cow.glb (Quaternius, CC0, quaternius.com)" % (
            "x" if os.path.exists(os.path.join(A, "dl_cow", "quaternius_cow.glb")) else " "))
        return
    if a.kind == "file":
        if len(a.args) != 2 or not (a.source and a.licence): sys.exit("file needs <dest> <file> --source --license")
        if re.search(r"\b(NC|ND|SA)\b", a.licence, re.I): sys.exit("kit rule: CC0 / CC BY only")
        put(A, a.args[0], open(a.args[1], "rb").read(), a.source, a.licence, a.author); return
    aid, paths = a.args[0], a.args[1:]
    if not re.fullmatch(r"[\w-]+", aid) or not paths: sys.exit("need <id> and files")
    src = "https://polyhaven.com/a/" + aid
    if a.kind == "hdri":
        for n, data in members(paths):
            if n.lower().endswith(".hdr"): put(A, os.path.join("dl_hdri", os.path.basename(n)), data, src, "CC0")
        return
    count = 0
    for n, data in members(paths):
        if a.kind == "tex":
            mp = tex_map(n)
            if mp: put(A, os.path.join(aid, mp + ".jpg"), data, src, "CC0"); count += 1   # flat names, as fetch_assets.py
        else: put(A, os.path.join(aid, n), data, src, "CC0"); count += 1
    ok = count and (os.path.exists(os.path.join(A, aid, "Diffuse.jpg")) if a.kind == "tex" else
                    any(f.endswith(".gltf") for f in os.listdir(os.path.join(A, aid))))
    if not ok: sys.exit("incomplete: no %s found for %s" % ("Diffuse map" if a.kind == "tex" else ".gltf", aid))
    open(os.path.join(A, aid, ".done"), "w").write("ok")


if __name__ == "__main__":
    main()
