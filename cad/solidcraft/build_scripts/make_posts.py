# SPDX-FileCopyrightText: 2026 Neil Reiher
# SPDX-License-Identifier: BSD-3-Clause-Clear
"""SolidCraft command scripts for the four labeled corner posts, modeled where they stand in the cage.
Label outlines come from corner_posts_v2.py (the file that made the printed posts), so the letters are the same."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, sys.argv[2])
import corner_posts_v2 as V
from make_parts import Part, write
N = {"FrontLeft": "10_Corner_Post_Front_Left", "FrontRight": "11_Corner_Post_Front_Right", "BackLeft": "12_Corner_Post_Back_Left", "BackRight": "13_Corner_Post_Back_Right"}
def post(c):
    sx, sy = V.CORNERS[c]; front = sx > 0; mx = "" if sx > 0 else "-"; my = "" if sy > 0 else "-"
    p = Part("Corner post"); t = "t_door" if front else "t_back"
    p.par(leg=("25.4 mm", "outer length of both legs"), t_side=("3.85 mm", "leg along the side pane, picked in the fit test"))
    p.par(**({"t_door": ("3.72 mm", "leg along the door, thinner so the door slides")} if front else {"t_back": ("3.85 mm", "leg along the back pane")}))
    p.par(post_len=("194 mm", "length, same as the panes"), groove_out=("89.5 mm", "pane groove, outer wall from center"), label_depth=("0.6 mm", "depth of the recessed label"))
    if front: p.par(clip=("3 mm", "clipped corners that mark the door leg"))
    P = lambda a, b: [f"{mx}(groove_out - {a})", f"{my}(groove_out - {b})"]
    p.sk("L profile").poly([P("0 mm", "0 mm"), P("0 mm", "leg"), P(t, "leg"), P(t, "t_side"), P("leg", "t_side"), P("leg", "0 mm")]).ext("Post", "post_len", "new").mark("Base shape")
    if front:
        a, b = f"{my}(groove_out - leg)", f"{my}(groove_out - leg + clip)"
        p.sk("Clipped corners sketch", "YZ", "groove_out - t_door").poly([[a, 0], [b, 0], [a, "clip"]]).poly([[a, "post_len"], [b, "post_len"], [a, "post_len - clip"]]).ext("Clipped corners", "t_door")
    s = V.label("FRONT" if front else "BACK", "RIGHT" if sy > 0 else "LEFT")
    p.do("sketch.create", name="Label sketch", plane=dict(origin=[f"{mx}(groove_out - (leg + {t})/2)", f"{my}(groove_out - t_side)", "post_len/2"], x_dir=[sy, 0, 0], y_dir=[0, 0, 1])); p.cur = "Label sketch"
    n = 0
    for g in s.geoms:
        for ring in [g.exterior, *g.interiors]:
            q = [[round(x, 4), round(y, 4)] for x, y in list(ring.simplify(1e-6).coords)[:-1]]; n += len(q); p.poly(q)
    p.ext("Recessed label", "label_depth", direction="negative").mark("Finished post")
    return p, n
for c, n in N.items():
    p, k = post(c); write(p, n, sys.argv[1]); print(n, k, "label points")
