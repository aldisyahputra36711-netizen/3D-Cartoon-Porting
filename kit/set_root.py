"""Run once from your project folder if it is not C:\\cartoon-kit:  python set_root.py
Points the kit's scripts at this folder."""
import os, re, pathlib
here = pathlib.Path(__file__).resolve().parent
n = 0
for p in here.rglob("*.py"):
    if p == pathlib.Path(__file__).resolve(): continue
    s = p.read_bytes().decode("utf8")
    if os.sep == "/": s0 = re.sub(r"C:\\" + r"cartoon-kit((?:\\[\w.-]+)*)", lambda m: str(here) + m[1].replace("\\", "/"), s)
    else: s0 = s
    t = s0.replace("C:\\" + "cartoon-kit", str(here)).replace("C:/" + "cartoon-kit", here.as_posix())
    if t != s: p.write_bytes(t.encode("utf8")); n += 1
print("pointed", n, "files at", here)
