"""UV shield corner posts v2 (labeled), NMR photochamber, thin 2.88 mm acrylic. Units: mm.
Change a value below and re-run:  python corner_posts_v2.py   (needs cadquery and shapely)
Same posts as v1, now four separate files, each with a recessed corner name and up arrow.

Cage frame: +X is the front (removable door), Z is up. Seen by someone facing the door,
their right hand is +Y. The label sits on the inside face of the leg along the side pane.
"""
import os
import cadquery as cq
from shapely.geometry import LineString, Polygon
from shapely.ops import unary_union

LEG      = 25.4    # outer leg length, both legs (coupon 1)
T        = 3.85    # leg thickness (coupon 1, one tick)
LENGTH   = 194.0   # 195.0 groove floor to groove ceiling, less 1.0 (same as the panes)
WALL     = 89.5    # outer groove wall, from the cage center
GROOVE   = 7.0     # groove width, walls at 82.5 and 89.5
PANE     = 2.88    # measured acrylic thickness
DOOR_GAP = 0.40    # front pane clearance called for in the replication guide
T_FRONT  = round(GROOVE - PANE - DOOR_GAP, 3)   # front posts, leg along the door = 3.72
CLIP     = 3.0     # clipped corners at both ends mark the relieved leg

CAP      = 7.0     # letter height
LETTER_W = 3.2     # letter width
STROKE   = 0.9     # stroke width (two 0.4 mm nozzle lines and a bit)
SPACE    = 0.8     # gap between letters
LINE_GAP = 3.0     # gap between lines
DEPTH    = 0.6     # recess depth
MID_Z    = 97.0    # label group is centered on the post's length

CORNERS = {"FrontLeft": (1, -1), "FrontRight": (1, 1), "BackLeft": (-1, -1), "BackRight": (-1, 1)}

# block letters as center lines on a 0..1 x 0..1 cell; c = clipped-corner size
c, d = 0.30, 0.14
G = {
 "F": [[(1,1),(0,1),(0,0)], [(0,.52),(.85,.52)]],
 "R": [[(0,0),(0,1),(1-c,1),(1,1-d),(1,.5+d),(1-c,.5),(0,.5)], [(.45,.5),(1,0)]],
 "O": [[(c,0),(1-c,0),(1,d),(1,1-d),(1-c,1),(c,1),(0,1-d),(0,d),(c,0)]],
 "N": [[(0,0),(0,1),(1,0),(1,1)]],
 "T": [[(0,1),(1,1)], [(.5,1),(.5,0)]],
 "B": [[(0,.52),(0,1),(1-c,1),(1,1-d),(1,.52+d),(1-c,.52),(0,.52)], [(0,.52),(0,0),(1-c,0),(1,d),(1,.52-d),(1-c,.52),(0,.52)]],
 "A": [[(0,0),(0,1-d),(c,1),(1-c,1),(1,1-d),(1,0)], [(0,.42),(1,.42)]],
 "C": [[(1,.78),(1,1-d),(1-c,1),(c,1),(0,1-d),(0,d),(c,0),(1-c,0),(1,d),(1,.22)]],
 "K": [[(0,0),(0,1)], [(1,1),(0,.45)], [(.3,.6),(1,0)]],
 "L": [[(0,1),(0,0),(1,0)]],
 "E": [[(1,1),(0,1),(0,0),(1,0)], [(0,.52),(.85,.52)]],
 "I": [[(0,0),(0,1)]],
 "G": [[(1,.78),(1,1-d),(1-c,1),(c,1),(0,1-d),(0,d),(c,0),(1-c,0),(1,d),(1,.48),(.6,.48)]],
 "H": [[(0,0),(0,1)], [(1,0),(1,1)], [(0,.52),(1,.52)]],
 "U": [[(0,1),(0,d),(c,0),(1-c,0),(1,d),(1,1)]],
 "P": [[(0,0),(0,1),(1-c,1),(1,1-d),(1,.45+d),(1-c,.45),(0,.45)]],
}

def word(s, y0):
    """Shapely shape of a word, centered on u = 0, sitting on v = y0."""
    adv = [(STROKE if ch == "I" else LETTER_W) for ch in s]
    u = -(sum(adv) + SPACE*(len(s)-1))/2
    parts = []
    for ch, w in zip(s, adv):
        for ln in G[ch]:
            pts = [(u + STROKE/2 + x*(w-STROKE), y0 + STROKE/2 + y*(CAP-STROKE)) for x, y in ln]
            parts.append(LineString(pts).buffer(STROKE/2, cap_style=3, join_style=2, mitre_limit=1.6))
        u += w + SPACE
    cell = Polygon([(-50,y0),(50,y0),(50,y0+CAP),(-50,y0+CAP)])
    return unary_union(parts).intersection(cell)

def label(row, side):
    """Up arrow, UP, then the two words of the corner name. v = 0 is the group's center."""
    ARROW = 11.0
    total = ARROW + 3*(CAP + LINE_GAP)
    v = total/2
    a = Polygon([(0,v),(5,v-5.5),(1.4,v-5.5),(1.4,v-ARROW),(-1.4,v-ARROW),(-1.4,v-5.5),(-5,v-5.5)])
    out, v = [a], v - ARROW
    for w in ("UP", row, side):
        v -= LINE_GAP + CAP
        out.append(word(w, v))
    return unary_union(out)

def make(name):
    sx, sy = CORNERS[name]
    front = sx > 0
    tx = T_FRONT if front else T                       # leg along the front or back pane
    P = lambda a, b: (sx*(WALL-a), sy*(WALL-b))        # a, b measured in from the outer corner
    p = (cq.Workplane("XY").polyline([P(0,0), P(0,LEG), P(tx,LEG), P(tx,T), P(LEG,T), P(LEG,0)])
         .close().extrude(LENGTH))
    if front:
        for z, s in ((0, 1), (LENGTH, -1)):
            tri = [(sy*(WALL-LEG), z), (sy*(WALL-LEG+CLIP), z), (sy*(WALL-LEG), z+s*CLIP)]
            p = p.cut(cq.Workplane("YZ").polyline(tri).close().extrude(tx+1).translate((WALL-tx-0.5,0,0)))
    # label plane: inside face of the side leg, y = sy*(WALL-T), facing the cage center.
    # For a reader facing it with the post standing, text runs toward sy*X.
    row, side = ("FRONT" if front else "BACK"), ("RIGHT" if sy > 0 else "LEFT")
    cx = sx*(WALL - (LEG + tx)/2)
    pl = cq.Plane(origin=(cx, sy*(WALL-T), MID_Z), xDir=(sy,0,0), normal=(0,-sy,0))
    shp = label(row, side)
    for g in (shp.geoms if hasattr(shp, "geoms") else [shp]):
        w = cq.Workplane(pl).polyline(list(g.exterior.coords)[:-1]).close()
        for h in g.interiors:
            w = w.polyline(list(h.coords)[:-1]).close()
        p = p.cut(w.extrude(-DEPTH))
    return p

def lay(p, name):
    """Print pose, as v1: the 3.85 leg flat on the bed, length along X, label facing up."""
    sy = CORNERS[name][1]
    q = p.rotate((0,0,0),(1,0,0),-90*sy).rotate((0,0,0),(0,0,1),90)
    b = q.val().BoundingBox()
    return q.translate((-b.xmin,-b.ymin,-b.zmin))

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    for n in CORNERS:
        p = make(n); f = os.path.join(here, "UVShield_CornerPost_%s_v2" % n)
        cq.exporters.export(p.translate((0,0,0)), f + ".step")
        q = lay(p, n)
        cq.exporters.export(q, f + ".stl", tolerance=0.01, angularTolerance=0.1)
        bb = q.val().BoundingBox()
        print(n, "bbox %.2f x %.2f x %.2f" % (bb.xlen, bb.ylen, bb.zlen), "volume %.1f" % p.val().Volume(),
              "solids", p.solids().size(), "valid", p.val().isValid())
    print("relieved leg", T_FRONT)
