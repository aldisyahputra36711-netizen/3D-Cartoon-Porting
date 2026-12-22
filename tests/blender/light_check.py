"""Card light response: python -I light_check.py DIR  (DIR holds rig_f24.png and rig_f24_keyleft.png from smoke_rig.py, pct 50)"""
import sys, os, numpy as np
from PIL import Image
d = sys.argv[1]
a, b = (np.asarray(Image.open(os.path.join(d, n)).convert("L"), float) for n in ("rig_f24.png", "rig_f24_keyleft.png"))
x = b - a
for name, (x0, x1) in dict(A=(100, 265), B=(315, 470)).items():
    c = (x0 + x1) // 2
    for side, (u, v) in dict(left=(x0, c), right=(c, x1)).items():
        r = x[300:700, u:v]; print(name, side, round(float(r[np.abs(r) > 2].mean()), 2))
