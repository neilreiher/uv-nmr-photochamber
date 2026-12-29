# SPDX-FileCopyrightText: 2026 Neil Reiher
# SPDX-License-Identifier: BSD-3-Clause-Clear
"""Fit coupons for the UV shield corner posts, NMR photochamber. Units: mm.
Short pieces of the post's L profile, to try in the cage groove beside a piece of the real pane.

  python fit_coupons.py            writes both sets beside this file (needs cadquery and shapely)
  python fit_coupons.py 3.45 3.50  writes your own sizes as one set, marked with their numbers

Set v2:    3.85 to 4.25, marked by 1 to 5 ticks on the standing leg. The set used in this build.
Set thin:  3.55 to 3.75, marked by the size cut into the flat leg.
"""
import os, sys
import cadquery as cq
from shapely.geometry import LineString
from shapely.ops import unary_union

LEG, LENGTH, PITCH = 25.4, 30.0, 32.0
V2, THIN = [3.85, 3.95, 4.05, 4.15, 4.25], [3.55, 3.65, 3.75]
CAP, WIDTH, STROKE, SPACE, DEPTH = 7.0, 3.6, 0.9, 1.0, 0.6     # recessed numbers
S7 = {  # which of the seven strokes each digit uses: top, upper left, upper right, middle, lower left, lower right, bottom
 "0": "1110111", "1": "0010010", "2": "1011101", "3": "1011011", "4": "0111010",
 "5": "1101011", "6": "1101111", "7": "1010010", "8": "1111111", "9": "1111011"}
SEG = [((0,1),(1,1)), ((0,.5),(0,1)), ((1,.5),(1,1)), ((0,.5),(1,.5)), ((0,0),(0,.5)), ((1,0),(1,.5)), ((0,0),(1,0))]

def number(s):
    """Shapely shape of a number, centered on 0, 0."""
    adv = [STROKE if ch == "." else WIDTH for ch in s]
    u = -(sum(adv) + SPACE*(len(s)-1))/2
    parts = []
    for ch, w in zip(s, adv):
        if ch == ".":
            segs = [((0,0),(0,.001))]
        else:
            segs = [SEG[i] for i, on in enumerate(S7[ch]) if on == "1"]
        for ln in segs:
            pts = [(u + STROKE/2 + x*(w-STROKE), -CAP/2 + STROKE/2 + y*(CAP-STROKE)) for x, y in ln]
            parts.append(LineString(pts).buffer(STROKE/2, cap_style=3, join_style=2))
        u += w + SPACE
    return unary_union(parts)

def coupon(t, ticks=0):
    p = (cq.Workplane("YZ").polyline([(0,0),(LEG,0),(LEG,t),(t,t),(t,LEG),(0,LEG)]).close().extrude(LENGTH))
    for i in range(ticks):
        p = p.union(cq.Workplane("XY").box(1.2, 2.4, 0.6, centered=False).translate((4+2.4*i, 0.8, LEG)))
    if not ticks:
        s = number("%.2f" % t)
        pl = cq.Plane(origin=(LENGTH/2, (t+LEG)/2, t), xDir=(-1,0,0), normal=(0,0,1))   # reads with the standing leg behind
        for g in (s.geoms if hasattr(s, "geoms") else [s]):
            w = cq.Workplane(pl).polyline(list(g.exterior.coords)[:-1]).close()
            for h in g.interiors:
                w = w.polyline(list(h.coords)[:-1]).close()
            p = p.cut(w.extrude(-DEPTH))
    return p

def write(sizes, name, ticks):
    parts = [coupon(t, i+1 if ticks else 0).translate((0, PITCH*i, 0)) for i, t in enumerate(sizes)]
    comp = cq.Compound.makeCompound([p.val() for p in parts])
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), name)
    cq.exporters.export(cq.Workplane(obj=comp), f + ".step")
    cq.exporters.export(cq.Workplane(obj=comp), f + ".stl", tolerance=0.01, angularTolerance=0.1)
    for t, p in zip(sizes, parts):
        print("%.2f" % t, "volume %.1f" % p.val().Volume(), "solids", p.solids().size(), "valid", p.val().isValid())

if __name__ == "__main__":
    own = [float(x) for x in sys.argv[1:]]
    if own:
        write(own, "UVShield_LPost_Fit_Coupons_own", False)
    else:
        write(V2, "UVShield_LPost_Fit_Coupons_v2", True)
        write(THIN, "UVShield_LPost_Fit_Coupons_thin", False)
