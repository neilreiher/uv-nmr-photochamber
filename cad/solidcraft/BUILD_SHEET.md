# SolidCraft build sheet

Units are mm. X, Y are the plan, Z is up. The removable door is on the +X side.
Dimensions were read from the design files on December 28, 2026, not from printed parts.
Every recipe below was test-built in code (`build_scripts/reference_recipes.py`) and compared with the original print file: see "Proof".

## How the parts are built
- One [SolidCraft](https://solidcraft.io) file per part, plus one assembly file.
- Each part is made of real sketches and features, driven by named parameters.
- Every sketch, feature and body has a plain name.
- The scripts in `build_scripts/` hold the same steps as commands for SolidCraft's command line.

## Shared parameters (same name and value wherever used)
| Name | Value | Meaning |
|---|---|---|
| ring_r | 19 | radius of the 12-tube ring, one tube every 30 deg from 0 |
| key_angle | 15 deg | lid key, body notch and collar screw all sit here |
| chamber_od / chamber_id | 60 / 54 | chamber wall is 3 |
| liner_ri / liner_ro | 23.75 / 25.95 | liner groove, body and lid |
| groove_in / groove_out | 82.5 / 89.5 | pane groove walls from the center, base and bracket |
| dowel_xy | 74 | corner dowel centers, +/- in X and Y |
| dowel_sq / socket_sq | 12.5 / 13 | dowel and its socket |
| fan_xy | 52.5 | M4 fan holes (105 x 105 pattern), +/- in X and Y |

## Parts, simplest first

### 1. Tube plug (print 12)
Drawn at its seated height, z 60 to 84.
1. Revolve one stepped profile: dia 5.15 from z 60 to 72, dia 5.8 to 81.5, dia 9 to 84.

### 2. Corner dowel v2 (print 4)
1. 12.5 square, extrude 213.
2. Chamfer all 8 end edges 0.75.
3. Insert pocket in the bottom end: dia 4 x 8 deep, with a 0.5 chamfer at the mouth. Takes the M3 x 6 heat-set insert.

### 3. Clamp collar v4 (print 1)
Drawn at z 81.5 to 93.5, resting on the lid.
1. Ring, outer dia 26, bore dia 11.514, height 12.
2. Radial hole at z 88: dia 4 from the outside in to radius 7 (6 deep, for the insert), then dia 3.2 through to the bore.
In the assembly the hole points along key_angle.

### 4. Fan cone v3 (print 1)
1. Flange 126 x 126 x 6, corner radius 13.
2. Outer cone, revolve: radius 55.97 at z 6 to 31.05 at z 39.3; then the socket collar, radius 33.05, z 39.3 to 43.3.
3. Inner bore, revolve cut: radius 58.005 at z 0 to 52.97 at z 6, to 25 at z 39.3; then the chamber socket, radius 30.05, z 39.3 to 43.3.
4. At the four fan_xy points: dia 4.5 from z 0 to 3, dia 8.5 from z 3 to 6.

### 5. Chamber body v3 (print 1)
1. Cylinder dia 60 x 76.5. Bore dia 54 from z 3 up. Floor is 3 thick.
2. Liner groove in the floor: ring from radius 23.75 to 25.95, z 0.5 to 3.
3. Vents through the floor: one dia 7 at the center, six dia 7 at radius 9 every 60 deg.
4. Slots through the floor: 1.4 wide, radius 14.5 to 19.5, twelve every 30 deg starting at 15 deg.
5. Tube seats: twelve dia 5.4, z 1.5 to 3 (blind), on ring_r.
6. Key notch at key_angle: 8 wide, right through the wall, z 70.5 to the rim.

### 6. Chamber lid v3, with the June 24 wider tube bores (print 1)
Same coordinates as the body, z 40 to 81.5.
1. Disc dia 60, z 76.5 to 81.5. Tongue dia 53.7, z 72 to 76.5.
2. Lamp sleeve dia 14, z 40 to 72. Twelve tube sleeves dia 7.7, z 40 to 72, on ring_r.
3. Liner groove in the tongue's underside: radius 23.75 to 25.95, z 72 to 74.5.
4. Lamp bore dia 11.6, all the way through.
5. Tube bores: twelve dia 5.8, z 40 to 72, then dia 6 from z 72 to the top.
6. Key at key_angle: a block from radial 27 to 30, 7.6 wide, z 70.5 to 76.5, hanging from the disc.

### 7. Top bracket v5 (print 1)
Drawn as installed, grooves facing down, z 0 to 17.
1. 183 x 183 x 17. Cut a 140 x 140 window through.
2. Open the door side: cut x 70 to the outer edge, y +/-67.5, through.
3. Door slot: cut x 82.5 to 89.5, y +/-82.5, through, so the door lifts out.
4. Pane groove from below: between the 165 and 179 squares, 7.5 deep.
5. Dowel sockets from below: four 13 squares at dowel_xy, 15 deep. They break into the window. That is in the original too.
6. 1 mm chamfer on the top edges at y +/-67.5 of the door opening.

### 8. Top cap v2 (print 1), called the vent cap in the other guides
Drawn at its assembled height, z 192 to 225.
1. Deck and skirt: 190 square, z 208 to 225, hollowed to 184 square below z 222.
2. Funnel, revolve: inner wall is a spline through radius 30, 34, 38.7, 44 and 50 at heights 0, 7.5, 15, 22.5 and 30 above z 192. Outer wall is the same curve plus 3 in radius.
3. Opening through the deck: radius 50.

### 9. Cage base v8 (print 1)
1. 170 x 170 x 22. Hollow the underside to 160 square, z 0 to 14. That leaves an 8 thick plate and a 5 wall.
2. Corner feet: fill four 18 x 18 blocks, 62 to 80 in X and Y, z 0 to 14.
3. Outer arches: cut each wall within +/-55, 5 high at the ends and 12 at the middle, one circular arc (radius 219.57).
4. Fan ring under the plate: 126 square with corner radius 13, less 116 square with corner radius 8, z 0 to 14. Arch each side within +/-42: half an ellipse from height 4 up to 11.5.
5. Flare: from 181 square at z 12, 45 deg out to 190 square at z 16.5, then straight to z 22.
6. Socket blocks: four 15 x 15, 56.5 to 71.5 in X and Y, z 6 to 14.
7. Pane groove from above: between the 165 and 179 squares, z 17.5 to 22.
8. Fan opening dia 116 through the plate.
9. Cable slot on the door side: 6 wide, out to x 70, through the plate and the fan ring.
10. Dowel sockets from above: four 13 squares at dowel_xy, floor at z 7.
11. Dowel screws from below, at dowel_xy: dia 6 x 3 deep, then dia 3.4 through.
12. Fan screws at fan_xy: dia 4.5 through the plate, with hex nut pockets 7.2 across flats, z 14 to 17.5, points along X.

### 10. Corner posts v2 (print 4: front left, front right, back left, back right)
1. L profile, legs 25.4, both 3.85 thick, extrude 194. On front posts the leg along the door is 3.72.
2. Front posts only: clip the free corners of the 3.72 leg by 3, top and bottom.
3. Recessed label, 0.6 deep, inside face of the side-pane leg: up arrow, UP, FRONT or BACK, LEFT or RIGHT.
Full label layout: `cad/corner-posts/corner_posts_v2.py`. Named parameters: leg, t_side, t_door, length.

## Assembly (heights above the table)
| Part | Placed at |
|---|---|
| Cage base | z 0 |
| 120 mm fan, 25 thick (stand-in, not printed) | z 22 |
| Fan cone | z 47 |
| Body, lid, collar, plugs (as drawn) | raise 86.3; turn the collar hole to key_angle |
| Dowels | z 7 at dowel_xy |
| Panes and corner posts (panes not printed) | z 17.5 |
| Top bracket | z 205 |
| Top cap (as drawn) | no move |

Panes in the model, 2.88 thick x 194 high: back 170.76, sides 167.88, door 164.00. These stand-ins are close to the largest that fit. Cut the real panes to the rounded sizes in the [cut list](../../cutlists/acrylic-cutlist.md): 170, 167 and 164. PTFE liner: 156 x 73 x 2 (one sheet).

## Fits to measure after the build
| Fit | Sizes | Gap |
|---|---|---|
| Body in cone socket | 60 in 60.1, 4 deep | 0.05 a side |
| Lid tongue in body | 53.7 in 54 | 0.15 a side |
| Lid key in notch | 7.6 in 8 | 0.2 a side |
| Liner in groove | 2 in 2.2; 73 in 74 high | 0.2; 1 |
| 5 mm tube in seat / lid bore | 5 in 5.4 / 5.8 | 0.2 / 0.4 a side |
| Plug in lid top bore | 5.8 in 6 | 0.1 a side |
| Dowel in sockets | 12.5 in 13 | 0.25 a side; 0 at the top (220 to 220) |
| Pane + post in groove | 2.88 + 3.85 in 7 | 0.27 |
| Door + front post in groove | 2.88 + 3.72 in 7 | 0.40 |
| Cap skirt over bracket | 184 over 183 | 0.5 a side |
| Funnel above collar | 192 over 179.8 | 12.2 |

## Proof: recipes against the original print files
| Part | Volume difference | Largest surface deviation |
|---|---|---|
| Tube plug | +0.06% | 0.001 |
| Corner dowel | 0.00% | 0.007 |
| Clamp collar | +0.01% | 0.002 |
| Fan cone | +0.04% | 0.010 |
| Chamber body | +0.01% | 0.006 |
| Chamber lid | +0.12% | 0.10, a sliver at the key's outer corners |
| Top bracket | 0.00% | 0.000 |
| Top cap | -0.05% | 0.043 |
| Cage base | -0.05% | 0.084, at the ends of the fan-ring arches |

Each recipe gives one closed solid with the original's overall size. Print files are made of flat facets, so tiny differences on round surfaces are expected.
In the assembled positions, 56 neighboring pairs were tested (the parts above, the four posts and the panes) and none overlap.
The corner posts are compared in [`COMPARISON.md`](COMPARISON.md).

## Known differences from the original
- The original chamber body has 12 sliver cuts of about 0.03 mm2 around the floor vents, too small to print. This set leaves them out.
- The fan-ring arch in the original is a spline with hundreds of control points. This set uses a plain half ellipse, which is easy to edit.
- The lid's outer key corners and the free curves (cap funnel, fan ring arches) differ by up to 0.1 mm. [`COMPARISON.md`](COMPARISON.md) has the measurements.

## Sources
The original print files in `stl/`, the Fusion design in `cad/fusion/` and the corner post script in `cad/corner-posts/`.
