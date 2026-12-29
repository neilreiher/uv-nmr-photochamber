# SPDX-FileCopyrightText: 2026 Neil Reiher
# SPDX-License-Identifier: BSD-3-Clause-Clear
"""Writes the SolidCraft command script for the photochamber assembly: the 13 part designs in their
places (4 dowels, 12 plugs), plus plain stand-ins for the bought parts (fan, acrylic panes, liner).
Usage: run next to the part .sc files:  python make_assembly.py > assembly.json
then:  solidcraft-cli run assembly.json --save 00_Photochamber_Assembly.sc
"""
import json, math
C = []
def do(c, **p): C.append({"command": c, "params": p})
WHITE, AMBER = "#e9e7e1", "#e08a1e"
def put(f, name, at=(0, 0, 0), turn=0, reuse=False):
    "at can hold parameter names; turn is in degrees about the vertical axis"
    c, n = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    p = dict(path=f, name=name, matrix=[c, -n, 0, at[0], n, c, 0, at[1], 0, 0, 1, at[2]])
    if reuse: p["reuse"] = True
    do("component.insert_design", **p)
do("parameters.add", name="chamber_z", expression="86.3 mm", comment="height of the chamber floor in the cage")
do("parameters.add", name="cone_z", expression="47 mm", comment="top of the fan, where the cone sits")
do("parameters.add", name="pane_z", expression="17.5 mm", comment="bottom of the pane groove")
do("parameters.add", name="pane_t", expression="2.88 mm", comment="acrylic thickness, measured")
do("parameters.add", name="bracket_z", expression="205 mm", comment="underside of the top bracket")
put("09_Cage_Base.sc", "Cage base")
put("04_Fan_Cone.sc", "Fan cone", (0, 0, "cone_z"))
put("05_Chamber_Body.sc", "Chamber body", (0, 0, "chamber_z"))
put("06_Chamber_Lid.sc", "Chamber lid", (0, 0, "chamber_z"))
put("03_Clamp_Collar.sc", "Clamp collar", (0, 0, "chamber_z"), -75)
put("07_Top_Bracket.sc", "Top bracket", (0, 0, "bracket_z"))
put("08_Top_Cap.sc", "Top cap")
for i, (x, y) in enumerate([(74, 74), (74, -74), (-74, 74), (-74, -74)]): put("02_Corner_Dowel.sc", "Corner dowel", (x, y, 7), reuse=i > 0)
for i in range(12):
    a = math.radians(30*i); put("01_Tube_Plug.sc", "Tube plug", (19*math.cos(a), 19*math.sin(a), "chamber_z"), reuse=i > 0)
for f, n in (("10_Corner_Post_Front_Left", "Corner post front left"), ("11_Corner_Post_Front_Right", "Corner post front right"), ("12_Corner_Post_Back_Left", "Corner post back left"), ("13_Corner_Post_Back_Right", "Corner post back right")):
    put(f+".sc", n, (0, 0, "pane_z"))
def box(name, x0, x1, y0, y1, z, h):
    do("component.create", name=name)
    do("sketch.create", plane="XY", offset=z, name=name+" outline"); do("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1]); do("sketch.finish")
    do("solid.extrude", sketch=name+" outline", distance=h, operation="new", name=name, body_name=name); do("component.activate", component=0)
box("Pane back (stand-in)", "-82.5 mm - pane_t", "-82.5 mm", "-85.38 mm", "85.38 mm", "pane_z", "194 mm")
box("Pane left (stand-in)", "-82.5 mm", "85.38 mm", "-82.5 mm - pane_t", "-82.5 mm", "pane_z", "194 mm")
box("Pane right (stand-in)", "-82.5 mm", "85.38 mm", "82.5 mm", "82.5 mm + pane_t", "pane_z", "194 mm")
box("Door (stand-in)", "82.5 mm", "82.5 mm + pane_t", "-82 mm", "82 mm", "pane_z", "194 mm")
do("component.create", name="Fan 120 (stand-in)")
do("sketch.create", plane="XY", offset="22 mm", name="Fan outline"); do("sketch.rectangle.two_point", p0=[-60, -60], p1=[60, 60]); do("sketch.circle.center", center=[0, 0], diameter=112); do("sketch.finish")
do("solid.extrude", sketch="Fan outline", distance="25 mm", operation="new", name="Fan 120 (stand-in)", body_name="Fan 120 (stand-in)"); do("component.activate", component=0)
do("component.create", name="PTFE liner (stand-in)")
do("sketch.create", plane="XY", offset="chamber_z + 0.5 mm", name="Liner outline"); do("sketch.circle.center", center=[0, 0], diameter=2*25.85); do("sketch.circle.center", center=[0, 0], diameter=2*23.85); do("sketch.finish")
do("solid.extrude", sketch="Liner outline", distance="73 mm", operation="new", name="PTFE liner (stand-in)", body_name="PTFE liner (stand-in)"); do("component.activate", component=0)
for n in ("Pane back", "Pane left", "Pane right", "Door"): do("appearance.assign", bodies=[n+" (stand-in)"], color=AMBER, opacity=0.35, name="Amber acrylic")
do("appearance.assign", bodies=["Fan 120 (stand-in)"], color="#3a3d42", name="Fan"); do("appearance.assign", bodies=["PTFE liner (stand-in)"], color="#ffffff", name="PTFE")
print(json.dumps({"commands": C}, indent=1))
