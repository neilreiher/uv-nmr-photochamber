# SPDX-FileCopyrightText: 2026 Neil Reiher
# SPDX-License-Identifier: BSD-3-Clause-Clear
"""Writes one SolidCraft command script per photochamber part (JSON), from the build sheet.
Every dimension is a named parameter; every sketch, feature and body has a plain name.
Usage: python make_parts.py OUTDIR     then: solidcraft-cli run PART.json --save PART.sc --out PART.step
"""
import json, os, sys, math
SG = [("", ""), ("", "-"), ("-", ""), ("-", "-")]

class Part:
    def __init__(s, body): s.c = []; s.body = body; s.first = True; s.marks = []
    def do(s, cmd, **p): s.c.append({"command": cmd, "params": p} if p else {"command": cmd}); return s
    def par(s, **kw):
        for n, v in kw.items():
            e, com = v[0], v[1]; q = dict(name=n, expression=e, comment=com)
            if len(v) > 2: q["unit"] = v[2]
            s.do("parameters.add", **q)
        return s
    def sk(s, name, plane="XY", offset=None):
        q = dict(plane=plane, name=name)
        if offset is not None: q["offset"] = offset
        s.cur = name; return s.do("sketch.create", **q)
    def circ(s, d, x=0, y=0): return s.do("sketch.circle.center", center=[x, y], diameter=d)
    def rect(s, x0, y0, x1, y1): return s.do("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1])
    def square(s, w): return s.rect(f"-{w}/2", f"-{w}/2", f"{w}/2", f"{w}/2")
    def rsquare(s, w, r): return s.do("sketch.rectangle.rounded", p0=[f"-{w}/2", f"-{w}/2"], p1=[f"{w}/2", f"{w}/2"], radius=r)
    def poly(s, pts): return s.do("sketch.line", points=pts, closed=True, infer=False)
    def end(s): return s.do("sketch.finish")
    def _op(s, name, op):
        q = dict(sketch=s.cur, name=name, operation=op)
        if op == "new": q["body_name"] = s.body
        return q
    def ext(s, name, dist, op="cut", **k): s.end(); return s.do("solid.extrude", distance=dist, **s._op(name, op), **k)
    def rev(s, name, op="cut"): s.end(); return s.do("solid.revolve", axis="Z", **s._op(name, op))
    def ring(s, name, feats, n): return s.do("solid.pattern.circular", features=feats, axis="Z", count=n, name=name)
    def mark(s, label): s.marks.append((len(s.c), label)); return s

def plug():
    p = Part("Tube plug")
    p.par(tip_d=("5.15 mm", "lower stem, sits in the tube sleeve"), stem_d=("5.8 mm", "upper stem, sits in the lid's top bore"), head_d=("9 mm", "head"),
          z_tip=("60 mm", "bottom of the plug, in chamber height"), z_step=("72 mm", "step between the stems"), z_lid=("81.5 mm", "top of the lid"), head_t=("2.5 mm", "head thickness"))
    p.sk("Plug profile", "XZ").poly([[0, "-z_tip"], ["tip_d/2", "-z_tip"], ["tip_d/2", "-z_step"], ["stem_d/2", "-z_step"], ["stem_d/2", "-z_lid"], ["head_d/2", "-z_lid"], ["head_d/2", "-(z_lid+head_t)"], [0, "-(z_lid+head_t)"]])
    return p.rev("Plug", "new").mark("Finished plug")

def dowel():
    p = Part("Corner dowel")
    p.par(dowel_sq=("12.5 mm", "width of the square dowel"), dowel_len=("213 mm", "length"), end_chamfer=("0.75 mm", "chamfer on both ends"),
          insert_d=("4 mm", "pocket for the M3 x 6 heat-set insert"), insert_depth=("8 mm", "pocket depth"), mouth_chamfer=("0.5 mm", "lead-in for the insert"))
    p.sk("Dowel section").square("dowel_sq").ext("Dowel", "dowel_len", "new").mark("Base shape")
    h = 6.25; e = [[x, 0, z] for x in (h, -h) for z in (0, 213)]+[[0, y, z] for y in (h, -h) for z in (0, 213)]
    p.do("solid.chamfer", edges=e, distance="end_chamfer", name="End chamfers")
    p.sk("Insert pocket sketch").circ("insert_d").ext("Insert pocket", "insert_depth")
    return p.do("solid.chamfer", edges=[[2, 0, 0]], distance="mouth_chamfer", name="Pocket lead-in").mark("Insert pocket")

def collar():
    p = Part("Clamp collar")
    p.par(collar_od=("26 mm", "outside"), lamp_bore=("11.514 mm", "slip fit on the 11.3 lamp flange"), collar_h=("12 mm", "height"), z_lid=("81.5 mm", "top of the lid, where the collar rests"),
          insert_d=("4 mm", "pocket for the M3 x 6 heat-set insert"), insert_depth=("6 mm", "pocket depth"), screw_d=("3.2 mm", "clearance for the screw tip"), z_screw=("88 mm", "height of the lock screw"))
    p.sk("Collar ring", "XY", "z_lid").circ("collar_od").circ("lamp_bore").ext("Collar", "collar_h", "new").mark("Base shape")
    p.sk("Insert pocket sketch", "XZ", "collar_od/2").circ("insert_d", 0, "-z_screw").ext("Insert pocket", "insert_depth", direction="negative")
    p.sk("Screw tip sketch", "XZ", "collar_od/2 - insert_depth").circ("screw_d", 0, "-z_screw").ext("Screw tip hole", "collar_od/2 - insert_depth", direction="negative")
    return p.mark("Lock screw hole")

def cone():
    p = Part("Fan cone")
    p.par(flange_w=("126 mm", "square flange"), flange_t=("6 mm", "flange thickness"), flange_r=("13 mm", "flange corner radius"),
          cone_r0=("55.97 mm", "outer cone radius at the flange"), z_seat=("39.3 mm", "where the chamber sits"), z_top=("43.3 mm", "top of the socket"),
          socket_d=("60.1 mm", "socket for the 60 mm chamber"), cone_r1=("socket_d/2 + 1 mm", "outer cone radius at the top, 1 mm under the socket wall"), socket_wall=("3 mm", "wall around the socket"), duct_r0=("58.005 mm", "duct radius at the fan"), duct_r1=("52.97 mm", "duct radius above the flange"), duct_r2=("25 mm", "duct radius at the chamber"),
          fan_xy=("52.5 mm", "fan screw position"), screw_d=("4.5 mm", "M4 clearance"), head_d=("8.5 mm", "screw head recess"), head_z=("3 mm", "floor of the head recess"))
    p.sk("Flange outline").rsquare("flange_w", "flange_r").ext("Flange", "flange_t", "new").mark("Base shape")
    p.sk("Cone profile", "XZ").poly([[0, 0], ["cone_r0", 0], ["cone_r0", "-flange_t"], ["cone_r1", "-z_seat"], ["socket_d/2+socket_wall", "-z_seat"], ["socket_d/2+socket_wall", "-z_top"], [0, "-z_top"]]).rev("Cone and socket wall", "join")
    p.sk("Duct profile", "XZ").poly([[0, 0], ["duct_r0", 0], ["duct_r1", "-flange_t"], ["duct_r2", "-z_seat"], ["socket_d/2", "-z_seat"], ["socket_d/2", "-z_top"], [0, "-z_top"]]).rev("Air duct and chamber socket").mark("Cone and duct")
    p.sk("Fan screw holes sketch")
    for a, b in SG: p.circ("screw_d", a+"fan_xy", b+"fan_xy")
    p.ext("Fan screw holes", "flange_t").sk("Screw head recesses sketch", "XY", "head_z")
    for a, b in SG: p.circ("head_d", a+"fan_xy", b+"fan_xy")
    return p.ext("Screw head recesses", "flange_t - head_z").mark("Finished cone")

def turned(r0, r1, w, ang="key_angle"):
    f = lambda r, t: [f"({r})*cos({ang}) - ({t})*sin({ang})", f"({r})*sin({ang}) + ({t})*cos({ang})"]
    return [f(r0, f"-({w})/2"), f(r1, f"-({w})/2"), f(r1, f"({w})/2"), f(r0, f"({w})/2")]

SHARED = dict(chamber_od=("60 mm", "chamber outside"), n_tubes=("12", "number of NMR tubes", ""), ring_r=("19 mm", "radius of the tube ring"), key_angle=("15 deg", "where the lid key sits", "deg"),
              liner_ri=("23.75 mm", "liner groove, inner radius"), liner_ro=("25.95 mm", "liner groove, outer radius"))

def body():
    p = Part("Chamber body"); p.par(**SHARED)
    p.par(chamber_id=("54 mm", "chamber inside"), body_h=("76.5 mm", "height"), floor_t=("3 mm", "floor thickness"), liner_z=("0.5 mm", "bottom of the liner groove"), vent_d=("7 mm", "round floor vents"), vent_r=("9 mm", "radius of the vent ring"),
          slot_w=("1.4 mm", "slot vents, width"), slot_r0=("14.5 mm", "slot vents, inner end"), slot_r1=("19.5 mm", "slot vents, outer end"), seat_d=("5.4 mm", "seat for a 5 mm NMR tube"), seat_z=("1.5 mm", "bottom of the tube seats"),
          notch_w=("8 mm", "key notch width"), notch_z=("70.5 mm", "bottom of the key notch"))
    p.sk("Body outline").circ("chamber_od").ext("Body", "body_h", "new").sk("Bore sketch", "XY", "floor_t").circ("chamber_id").ext("Chamber bore", "body_h - floor_t").mark("Base shape")
    p.sk("Liner groove sketch", "XY", "liner_z").circ("2*liner_ro").circ("2*liner_ri").ext("Liner groove", "floor_t - liner_z")
    p.sk("Center vent sketch").circ("vent_d").ext("Center vent", "floor_t")
    p.sk("Ring vent sketch").circ("vent_d", "vent_r", 0).ext("Ring vent", "floor_t").ring("Ring vents", ["Ring vent"], 6)
    p.sk("Slot vent sketch").poly(turned("slot_r0", "slot_r1", "slot_w", "180 deg / n_tubes")).ext("Slot vent", "floor_t").ring("Slot vents", ["Slot vent"], "n_tubes")
    p.sk("Tube seat sketch", "XY", "seat_z").circ("seat_d", "ring_r", 0).ext("Tube seat", "floor_t - seat_z").ring("Tube seats", ["Tube seat"], "n_tubes").mark("Vents and tube seats")
    p.sk("Key notch sketch", "XY", "notch_z").poly(turned("chamber_id/2 - 1 mm", "chamber_od/2 + 1 mm", "notch_w")).ext("Key notch", "body_h - notch_z")
    return p.mark("Finished body")

def lid():
    p = Part("Chamber lid"); p.par(**SHARED)
    p.par(z_sleeve=("40 mm", "bottom of the sleeves"), z_tongue=("72 mm", "bottom of the tongue"), z_disc=("76.5 mm", "underside of the disc"), z_lid=("81.5 mm", "top of the lid"), tongue_d=("53.7 mm", "tongue, fits the 54 bore"),
          lamp_sleeve_d=("14 mm", "lamp sleeve outside"), lamp_bore=("11.6 mm", "lamp bore"), sleeve_d=("7.7 mm", "tube sleeve outside"), tube_bore=("5.8 mm", "tube bore, widened June 24"), top_bore=("6 mm", "wider bore at the top, takes the plug"),
          liner_z=("74.5 mm", "top of the liner groove"), key_w=("7.6 mm", "key width"), key_r0=("27 mm", "key, inner face"), key_r1=("30 mm", "key, outer face"), key_z=("70.5 mm", "bottom of the key"))
    p.sk("Disc outline", "XY", "z_disc").circ("chamber_od").ext("Disc", "z_lid - z_disc", "new")
    p.sk("Tongue outline", "XY", "z_tongue").circ("tongue_d").ext("Tongue", "z_disc - z_tongue", "join").mark("Base shape")
    p.sk("Lamp sleeve sketch", "XY", "z_sleeve").circ("lamp_sleeve_d").ext("Lamp sleeve", "z_tongue - z_sleeve", "join")
    p.sk("Tube sleeve sketch", "XY", "z_sleeve").circ("sleeve_d", "ring_r", 0).ext("Tube sleeve", "z_tongue - z_sleeve", "join").ring("Tube sleeves", ["Tube sleeve"], "n_tubes").mark("Sleeves")
    p.sk("Liner groove sketch", "XY", "z_tongue").circ("2*liner_ro").circ("2*liner_ri").ext("Liner groove", "liner_z - z_tongue")
    p.sk("Lamp bore sketch", "XY", "z_sleeve").circ("lamp_bore").ext("Lamp bore", "z_lid - z_sleeve")
    p.sk("Tube bore sketch", "XY", "z_sleeve").circ("tube_bore", "ring_r", 0).ext("Tube bore", "z_tongue - z_sleeve")
    p.sk("Top bore sketch", "XY", "z_tongue").circ("top_bore", "ring_r", 0).ext("Top bore", "z_lid - z_tongue").ring("Tube bores", ["Tube bore", "Top bore"], "n_tubes")
    p.sk("Key sketch", "XY", "key_z").poly(turned("key_r0", "key_r1", "key_w")).ext("Lid key", "z_disc - key_z", "join")
    return p.mark("Finished lid")

CAGE = dict(groove_in=("82.5 mm", "pane groove, inner wall from center"), groove_out=("89.5 mm", "pane groove, outer wall from center"), dowel_xy=("74 mm", "corner dowel position"), socket_sq=("13 mm", "socket for the 12.5 dowel"))
def corners(p, c, w):
    for a, b in SG: p.rect(f"{a}{c} - {w}/2", f"{b}{c} - {w}/2", f"{a}{c} + {w}/2", f"{b}{c} + {w}/2")
    return p

def bracket():
    p = Part("Top bracket"); p.par(**CAGE)
    p.par(bracket_w=("183 mm", "outside"), bracket_t=("17 mm", "height"), window_w=("140 mm", "window"), door_y=("67.5 mm", "half width of the door opening"), groove_depth=("7.5 mm", "pane groove"), socket_depth=("15 mm", "dowel sockets"), door_chamfer=("1 mm", "lead-in at the door opening"))
    p.sk("Frame outline").square("bracket_w").square("window_w").ext("Frame", "bracket_t", "new").mark("Base shape")
    p.sk("Door opening sketch").rect("window_w/2 - 1 mm", "-door_y", "bracket_w/2 + 1 mm", "door_y").ext("Door opening", "bracket_t")
    p.sk("Door slot sketch").rect("groove_in", "-groove_in", "groove_out", "groove_in").ext("Door slot", "bracket_t").mark("Door side")
    p.sk("Pane groove sketch").square("(2*groove_out)").square("(2*groove_in)").ext("Pane groove", "groove_depth")
    corners(p.sk("Dowel sockets sketch"), "dowel_xy", "socket_sq").ext("Dowel sockets", "socket_depth")
    return p.do("solid.chamfer", edges=[[x, y, 17] for x in (76, 90.5) for y in (67.5, -67.5)], distance="door_chamfer", name="Door lead-in").mark("Finished bracket")

def cap():
    p = Part("Top cap")
    p.par(cap_w=("190 mm", "outside"), skirt_t=("3 mm", "skirt wall"), z_skirt=("208 mm", "bottom of the skirt"), z_deck=("222 mm", "underside of the deck"), z_cap=("225 mm", "top"), z_throat=("192 mm", "bottom of the funnel"),
          funnel_t=("3 mm", "funnel wall"), funnel_r0=("30 mm", "funnel radius at the throat"), funnel_r1=("34 mm", "at 1/4 height"), funnel_r2=("38.7 mm", "at 1/2 height"), funnel_r3=("44 mm", "at 3/4 height"), funnel_r4=("50 mm", "at the deck"))
    p.sk("Cap outline", "XY", "z_skirt").square("cap_w").ext("Cap block", "z_cap - z_skirt", "new")
    p.sk("Hollow sketch", "XY", "z_skirt").square("(cap_w - 2*skirt_t)").ext("Hollow", "z_deck - z_skirt").mark("Base shape")
    H = "(z_deck - z_throat)"
    z = [f"-(z_throat + {H}*{q}/4)" for q in range(5)]
    def prof(o, top):
        P = [[f"funnel_r{i}{o}", z[i]] for i in range(5)]
        p.do("sketch.spline.fit_point", points=P)
        p.do("sketch.line", points=[P[4], [P[4][0], top], [0, top], [0, z[0]], P[0]], infer=False)
    p.sk("Funnel outside", "XZ"); prof(" + funnel_t", "-(z_deck + 1 mm)"); p.rev("Funnel body", "join").mark("Funnel body")
    p.sk("Funnel inside", "XZ"); prof("", "-z_cap"); p.rev("Funnel opening")
    return p.mark("Finished cap")

def base():
    p = Part("Cage base"); p.par(**CAGE)
    p.par(foot_w=("170 mm", "footprint on the table"), base_w=("190 mm", "width at the top"), base_h=("22 mm", "height"), wall=("5 mm", "outer wall"), z_plate=("14 mm", "underside of the plate"), foot_in=("62 mm", "corner feet, inner face"),
          arch_w=("110 mm", "outer arch width"), arch_z0=("5 mm", "outer arch, height at the ends"), arch_z1=("12 mm", "outer arch, height in the middle"),
          fan_ring_w=("126 mm", "fan ring, outside"), fan_ring_r=("13 mm", "fan ring corner radius"), fan_ring_t=("5 mm", "fan ring wall"), vent_w=("84 mm", "fan ring arch width"), vent_z0=("4 mm", "fan ring arch, height at the ends"), vent_h=("7.5 mm", "fan ring arch, rise"),
          z_flare=("12 mm", "bottom of the flare"), flare_chamfer=("4.5 mm", "45 degree underside of the flare"), block_c=("64 mm", "socket block position"), block_w=("15 mm", "socket block width"), z_block=("6 mm", "bottom of the socket blocks"),
          z_groove=("17.5 mm", "floor of the pane groove"), z_socket=("7 mm", "floor of the dowel sockets"), fan_d=("116 mm", "fan opening"), cable_w=("6 mm", "cable slot width"), cable_x=("70 mm", "end of the cable slot"),
          m3_d=("3.4 mm", "M3 clearance"), m3_head_d=("6 mm", "M3 head recess"), m3_head_h=("3 mm", "M3 head recess depth"), fan_xy=("52.5 mm", "fan screw position"), m4_d=("4.5 mm", "M4 clearance"), nut_af=("7.2 mm", "M4 nut pocket across flats"), nut_h=("3.5 mm", "M4 nut pocket depth"))
    p.sk("Footprint").square("foot_w").ext("Block", "base_h", "new").sk("Underside sketch").square("(foot_w - 2*wall)").ext("Hollow underside", "z_plate").mark("Base shape")
    p.sk("Corner feet sketch")
    for a, b in SG: p.rect(a+"foot_in", b+"foot_in", f"{a}(foot_w/2 - wall + 1 mm)", f"{b}(foot_w/2 - wall + 1 mm)")
    p.ext("Corner feet", "z_plate", "join")
    p.sk("Outer arch sketch", "XZ", "foot_w/2")
    p.do("sketch.line", points=[["arch_w/2", "-arch_z0"], ["arch_w/2", "1 mm"], ["-arch_w/2", "1 mm"], ["-arch_w/2", "-arch_z0"]], infer=False)
    p.do("sketch.arc.three_point", start=["-arch_w/2", "-arch_z0"], end=["arch_w/2", "-arch_z0"], through=[0, "-arch_z1"]).ext("Outer arch", "wall", direction="negative").ring("Outer arches", ["Outer arch"], 4)
    p.sk("Fan ring sketch").rsquare("fan_ring_w", "fan_ring_r").rsquare("(fan_ring_w - 2*fan_ring_t)", "fan_ring_r - fan_ring_t").ext("Fan ring", "z_plate", "join")
    p.sk("Fan ring arch, lower", "XZ", "fan_ring_w/2").rect("-vent_w/2", "0", "vent_w/2", "-vent_z0").ext("Vent, lower part", "fan_ring_t", direction="negative")
    p.sk("Fan ring arch, upper", "XZ", "fan_ring_w/2").do("sketch.ellipse", center=[0, "-vent_z0"], major=["vent_w/2", "-vent_z0"], minor_radius="vent_h", axes=False).ext("Vent, upper part", "fan_ring_t", direction="negative")
    p.ring("Fan ring vents", ["Vent, lower part", "Vent, upper part"], 4).mark("Feet, arches and fan ring")
    p.sk("Flare sketch", "XY", "z_flare").square("base_w").square("(foot_w - 2 mm)").ext("Flare", "base_h - z_flare", "join")
    p.do("solid.chamfer", edges=[[95, 0, 12], [-95, 0, 12], [0, 95, 12], [0, -95, 12]], distance="flare_chamfer", name="Flare underside")
    corners(p.sk("Socket blocks sketch", "XY", "z_block"), "block_c", "block_w").ext("Socket blocks", "z_plate - z_block", "join")
    p.sk("Pane groove sketch", "XY", "z_groove").square("(2*groove_out)").square("(2*groove_in)").ext("Pane groove", "base_h - z_groove")
    p.sk("Fan opening sketch", "XY", "z_plate").circ("fan_d").ext("Fan opening", "base_h - z_plate").mark("Flare, groove and fan opening")
    p.sk("Cable slot sketch").rect("fan_d/2 - 8 mm", "-cable_w/2", "cable_x", "cable_w/2").ext("Cable slot", "base_h")
    corners(p.sk("Dowel sockets sketch", "XY", "z_socket"), "dowel_xy", "socket_sq").ext("Dowel sockets", "base_h - z_socket")
    p.sk("Dowel screw sketch")
    for a, b in SG: p.circ("m3_d", a+"dowel_xy", b+"dowel_xy")
    p.ext("Dowel screw holes", "z_socket").sk("Screw head sketch")
    for a, b in SG: p.circ("m3_head_d", a+"dowel_xy", b+"dowel_xy")
    p.ext("Screw head recesses", "m3_head_h").sk("Fan screw sketch", "XY", "z_plate")
    for a, b in SG: p.circ("m4_d", a+"fan_xy", b+"fan_xy")
    p.ext("Fan screw holes", "base_h - z_plate").sk("Nut pocket sketch", "XY", "z_plate")
    v = "nut_af/sqrt(3)"
    for a, b in SG:
        X, Y = a+"fan_xy", b+"fan_xy"
        p.poly([[f"{X} + {v}", Y], [f"{X} + {v}/2", f"{Y} + nut_af/2"], [f"{X} - {v}/2", f"{Y} + nut_af/2"], [f"{X} - {v}", Y], [f"{X} - {v}/2", f"{Y} - nut_af/2"], [f"{X} + {v}/2", f"{Y} - nut_af/2"]])
    return p.ext("Nut pockets", "nut_h").mark("Finished base")

PARTS = {"01_Tube_Plug": plug, "02_Corner_Dowel": dowel, "03_Clamp_Collar": collar, "04_Fan_Cone": cone, "05_Chamber_Body": body, "06_Chamber_Lid": lid, "07_Top_Bracket": bracket, "08_Top_Cap": cap, "09_Cage_Base": base}
BED = {"01": [0, 0, 84], "02": [0, -6.25, 100], "03": [9, 0, 81.5], "04": [60, 0, 0], "05": [28, 0, 0], "06": [12, 0, 81.5], "07": [-80, 0, 17], "08": [-80, 0, 225], "09": [-92, 0, 22],
       "10": [75, -89.5, 97], "11": [75, 89.5, 97], "12": [-75, -89.5, 97], "13": [-75, 89.5, 97]}   # a point on the face that goes on the print bed
COLOR = {"01": "#e2b72c", "02": "#8a5f3a", "03": "#b8403a", "04": "#6a3f94", "05": "#2f8f4e", "06": "#2fa58a", "07": "#cfcfcb", "08": "#cfcfcb", "09": "#cfcfcb", "10": "#d9d6cc", "11": "#d9d6cc", "12": "#d9d6cc", "13": "#d9d6cc"}   # same colors as the Fusion design
def write(p, name, out):
    p.do("appearance.assign", bodies=[p.body], color=COLOR[name[:2]], name="Photochamber "+p.body.lower())
    p.do("body.print_face", body=p.body, point=BED[name[:2]])
    json.dump({"commands": p.c}, open(os.path.join(out, name+".json"), "w"), indent=1)
    json.dump([{"steps": n, "stage": l} for n, l in p.marks], open(os.path.join(out, name+".stages.json"), "w"), indent=1)
if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for n, f in PARTS.items(): write(f(), n, out)
