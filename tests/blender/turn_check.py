"""EaseTurn from camlib.py: the view direction must sweep evenly through a 140 deg pan and stop at both keys."""
import sys, math, json
from mathutils import Vector
sys.path.insert(0, sys.argv[sys.argv.index("--") + 1])
from camlib import EaseTurn
a = math.radians(140)
t = EaseTurn([(1, (0, 0, 1), (0, 5, 1), 35), (49, (0, 0, 1), (5 * math.sin(a), 5 * math.cos(a), 1), 50)])
d = [(t.at(f)[1] - t.at(f)[0]).normalized() for f in range(1, 50)]
w = [math.degrees(x.angle(y)) for x, y in zip(d, d[1:])]
print("RESULT " + json.dumps(dict(total_deg=round(sum(w), 3), first_step=round(w[0], 4), last_step=round(w[-1], 4), peak=round(max(w), 3),
      asymmetry=round(max(abs(x - y) for x, y in zip(w, w[::-1])), 5), lens=[t.at(1)[2], t.at(49)[2]])))
