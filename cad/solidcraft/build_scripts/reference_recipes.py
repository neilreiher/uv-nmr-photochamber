# SPDX-FileCopyrightText: 2026 Neil Reiher
# SPDX-License-Identifier: BSD-3-Clause-Clear
"""Reference recipes for the NMR photochamber parts, written from the build sheet's dimensions.
They prove the sheet is complete before anything is built in SolidCraft. Units: mm.
Each function follows the sheet's build order. Needs cadquery.
"""
import math, cadquery as cq
XY = lambda z=0: cq.Workplane("XY", origin=(0, 0, z))
cyl = lambda r, z0, z1, x=0, y=0: XY(z0).center(x, y).circle(r).extrude(z1-z0)
box = lambda x0, x1, y0, y1, z0, z1: cq.Workplane("XY").box(x1-x0, y1-y0, z1-z0, centered=False).translate((x0, y0, z0))
sq = lambda h, z0, z1: box(-h, h, -h, h, z0, z1)
SG = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
ring12 = [(19*math.cos(math.radians(30*k)), 19*math.sin(math.radians(30*k))) for k in range(12)]
rot = lambda w, a: w.rotate((0, 0, 0), (0, 0, 1), a)

def chamber_body():
    b = cyl(30, 0, 76.5).cut(cyl(27, 3, 76.5))
    b = b.cut(cyl(25.95, 0.5, 3).cut(cyl(23.75, 0.5, 3)))                      # liner groove
    b = b.cut(cyl(3.5, 0, 3))                                                   # centre vent
    for k in range(6): b = b.cut(rot(cyl(3.5, 0, 3, 9, 0), 60*k))               # 6 vents
    for k in range(12): b = b.cut(rot(box(14.5, 19.5, -.7, .7, 0, 3), 15+30*k)) # 12 slots
    for x, y in ring12: b = b.cut(cyl(2.7, 1.5, 3, x, y))                       # tube seats
    return b.cut(rot(box(26.3, 31.3, -4, 4, 70.5, 77), 15))                     # key notch

def chamber_lid():
    b = cyl(30, 76.5, 81.5).union(cyl(26.85, 72, 76.5))
    b = b.union(cyl(7, 40, 72.5))
    for x, y in ring12: b = b.union(cyl(3.85, 40, 72.5, x, y))
    b = b.cut(cyl(25.95, 72, 74.5).cut(cyl(23.75, 72, 74.5)))                   # liner groove
    b = b.cut(cyl(5.8, 40, 81.5))                                               # lamp bore
    for x, y in ring12: b = b.cut(cyl(2.9, 40, 72, x, y)).cut(cyl(3.0, 72, 81.5, x, y))
    key = rot(box(27, 30, -3.8, 3.8, 70.5, 77).intersect(cyl(30, 76.5, 78).union(box(27, 30, -3.8, 3.8, 70.5, 76.5))), 15)
    return b.union(key)

def clamp_collar():
    b = cyl(13, 81.5, 93.5).cut(cyl(5.757, 81.5, 93.5))
    h = lambda r, y0, y1: cq.Workplane("XZ", origin=(0, y1, 88)).circle(r).extrude(y1-y0)
    return b.cut(h(2.0, 7, 14)).cut(h(1.6, 0, 8))

def nmr_plug():
    return cyl(2.575, 60, 72).union(cyl(2.9, 72, 81.5)).union(cyl(4.5, 81.5, 84))

def fan_cone():
    f = sq(63, 0, 6).edges("|Z").fillet(13)
    f = f.union(cq.Workplane("XZ").polyline([(0, 0), (55.97, 0), (55.97, 6), (31.05, 39.3), (33.05, 39.3), (33.05, 43.3), (0, 43.3)]).close().revolve(360, (0, 0), (0, 1)))
    f = f.cut(cq.Workplane("XZ").polyline([(0, 0), (58.005, 0), (52.97, 6), (25, 39.3), (30.05, 39.3), (30.05, 43.3), (0, 43.3)]).close().revolve(360, (0, 0), (0, 1)))
    for a, b in SG: f = f.cut(cyl(2.25, 0, 3, 52.5*a, 52.5*b)).cut(cyl(4.25, 3, 6, 52.5*a, 52.5*b))
    return f

def cage_base():
    b = sq(85, 0, 22).cut(sq(80, 0, 14))                                         # outer wall + 8 mm plate
    for x, y in SG: b = b.union(box(*sorted((62*x, 80*x)), *sorted((62*y, 80*y)), 0, 14))  # corner feet
    R = (55**2+7**2)/14                                                          # outer arch, 219.571
    arch = cq.Workplane("XZ", origin=(0, 100, 0)).moveTo(-55, 0).lineTo(-55, 5).threePointArc((0, 12), (55, 5)).lineTo(55, 0).close().extrude(200)
    keep = sq(79.9, -1, 13)
    b = b.cut(arch.cut(keep)).cut(rot(arch, 90).cut(keep))
    r = sq(63, 0, 14).edges("|Z").fillet(13).cut(sq(58, 0, 14).edges("|Z").fillet(8))      # fan ring
    pts = [(42*math.cos(math.pi*(1-i/60)), 4+7.5*math.sin(math.pi*(1-i/60))) for i in range(61)]
    el = cq.Workplane("XZ", origin=(0, 100, 0)).polyline([(-42, 0)]+pts+[(42, 0)]).close().extrude(200)
    b = b.union(r.cut(el).cut(rot(el, 90)))
    fl = sq(90.5, 12, 22).union(XY(12).rect(181, 181).workplane(offset=4.5).rect(190, 190).loft()).union(sq(95, 16.5, 22))
    b = b.union(fl.cut(sq(84, 12, 22)))                                          # flare with 45 deg underside
    for x, y in SG: b = b.union(box(*sorted((56.5*x, 71.5*x)), *sorted((56.5*y, 71.5*y)), 6, 22))
    b = b.cut(sq(89.5, 17.5, 22).cut(sq(82.5, 17.5, 22)))                        # pane groove
    b = b.cut(cyl(58, 14, 22))                                                   # fan opening
    b = b.cut(box(50, 70, -3, 3, 0, 22))                                         # cable slot
    for x, y in SG:
        b = b.cut(box(*sorted((67.5*x, 80.5*x)), *sorted((67.5*y, 80.5*y)), 7, 22))  # dowel sockets
        b = b.cut(cyl(1.7, 0, 7, 74*x, 74*y)).cut(cyl(3, 0, 3, 74*x, 74*y))
        b = b.cut(cyl(2.25, 14, 22, 52.5*x, 52.5*y))
        b = b.cut(XY(14).center(52.5*x, 52.5*y).polygon(6, 7.2/math.cos(math.pi/6)).extrude(3.5))
    return b

def top_bracket():
    b = sq(91.5, 0, 17).cut(sq(70, 0, 17)).cut(box(70, 92, -67.5, 67.5, 0, 17))
    b = b.cut(box(82.5, 89.5, -82.5, 82.5, 0, 17))
    b = b.cut(sq(89.5, 0, 7.5).cut(sq(82.5, 0, 7.5)))
    for x, y in SG: b = b.cut(box(*sorted((67.5*x, 80.5*x)), *sorted((67.5*y, 80.5*y)), 0, 15))
    for s in (1, -1):                                                            # 1 mm lead-in at the door opening
        b = b.cut(cq.Workplane("YZ", origin=(70, 0, 0)).polyline([(67.5*s, 16), (68.5*s, 17), (67.5*s, 17)]).close().extrude(21.5))
    return b

CAP = [(30.0, 0), (34.0, 7.5), (38.7, 15), (44.0, 22.5), (50.0, 30)]        # funnel, radius by height
def top_cap(P=CAP):
    b = sq(95, 208, 225).cut(sq(92, 208, 222))
    mk = lambda o, top: (cq.Workplane("XZ").moveTo(0, 192).lineTo(P[0][0]+o, 192).spline([(r+o, 192+h) for r, h in P[1:]], includeCurrent=True)
                         .lineTo(P[-1][0]+o, top).lineTo(0, top).close().revolve(360, (0, 0), (0, 1)))
    return b.union(mk(3, 223)).cut(mk(0, 225))

def dowel():
    b = box(-6.25, 6.25, -6.25, 6.25, 0, 213).faces("<Z or >Z").chamfer(0.75)
    p = cyl(2, 0, 8).union(cq.Workplane("XZ").polyline([(0, 0), (2.5, 0), (2, .5), (0, .5)]).close().revolve(360, (0, 0), (0, 1)))
    return b.cut(p)

PARTS = dict(chamber_body=chamber_body, chamber_lid=chamber_lid, clamp_collar=clamp_collar, nmr_plug=nmr_plug,
             fan_cone=fan_cone, cage_base=cage_base, top_bracket=top_bracket, top_cap=top_cap, corner_dowel=dowel)
