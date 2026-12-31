# Printing the parts

The original was printed in PCTG on a Bambu Lab P1S with a 0.4 mm nozzle and a textured PEI plate. PCTG was chosen over PLA and PETG for heat tolerance near the light source and for layer strength in the tall, thin-walled chamber.

The projects in [`3mf/`](../3mf/) already have the plates, orientation and settings below. If you use another slicer, start from the files in [`stl/`](../stl/). Some of those need turning over first, as the table shows.

## Settings used

These come from the saved Bambu Studio projects. The names are general, so they should be easy to find in another slicer.

### Every plate

| Setting | Value |
| --- | --- |
| Nozzle | 0.4 mm |
| Build plate | Textured PEI |
| Filament | PCTG, with Bambu Studio's Generic PCTG profile |
| Nozzle temperature | 255 °C, first layer too |
| Bed temperature | 70 °C, first layer too |
| Flow ratio | 0.95 |
| Flow limit | 6 mm³/s |
| Part cooling fan | 10 to 40%, off for the first 3 layers, 90% on overhangs |
| Shortest layer time | 12 s. The printer slows down to keep it |
| Line width | 0.42 mm |
| Infill density | 15%, unless the table of parts says otherwise |
| Elephant foot compensation | 0.15 mm |
| First layer speed | 50 mm/s for walls, 105 mm/s for infill |

### By plate

| Setting | All other parts (4 plates) | Corner posts | Coupons |
| --- | --- | --- | --- |
| Project | `Photochamber_All_Parts` | `CornerPosts_v2` | `UVShield_LPost_Fit_Coupons_v2` |
| Layer height | 0.20 mm | 0.10 mm | 0.10 mm |
| First layer height | 0.20 mm | 0.25 mm | 0.25 mm |
| Walls | 2, or as in the table of parts | 3 | 3 |
| Top / bottom layers | 5 / 3 | 5 / 5 | 5 / 5 |
| Infill pattern | Grid, or as in the table of parts | Gyroid | Gyroid |
| Supports | Only the cage base: tree, 30° threshold | None | None |
| Brim | Automatic, 5 mm wide where the slicer adds one | Outer, 5 mm wide, 0.1 mm gap | Automatic. The slicer added none |
| Outer / inner wall speed | 200 / 300 mm/s | 60 / 150 mm/s | 60 / 150 mm/s |
| Infill speed | 270 mm/s | 180 mm/s | 180 mm/s |
| Top surface speed | 200 mm/s | 150 mm/s | 150 mm/s |
| Printing time | Not recorded | 6 h 54 min, 113 g | 1 h 48 min, 23 g |

The speeds are upper limits. With PCTG, the 6 mm³/s flow limit keeps the 0.20 mm layers at roughly 70 to 80 mm/s, whatever the speed setting says. Set the same limit in your slicer, or lower the speeds.

**What was printed:** the coupons of set v2 were printed with exactly these settings, and they decided the post size. The posts' project uses the same settings plus the brim. The full posts have since been fitted in the cage with the thin panes. The other four plates hold the parts of the original build with the settings as saved. There's no print log that ties each part to this exact project.

### By part

| Part | Qty | How it sits on the plate | Turn the STL over? | Different settings |
| --- | ---: | --- | --- | --- |
| Chamber body | 1 | Vented floor down, rim up | No | 4 walls, gyroid infill |
| Chamber lid | 1 | Flat disc down, tube sleeves up | Yes | None |
| Clamp collar | 1 | Flat ring down, screw hole sideways | No | 3 walls |
| Tube plug | 12 | Head down | Yes | None |
| Fan cone | 1 | Flange down | No | None |
| Cage base | 1 | Top deck down, feet up | Yes | 3 walls, adaptive cubic infill, supports on |
| Corner dowel | 4 | Lying flat | Lay it on its side | 4 walls, 10% cubic infill |
| Top bracket | 1 | Flat top down, grooves up | No | None |
| Vent cap | 1 | Flat deck down, funnel up | Yes | None |
| Corner posts | 1 of each | Lying flat, as exported | No | See the plate table |

No part needs a print pause. The base's M4 nuts go in from underneath after printing.

## Corner posts and coupons

Print the coupons first if your printer, filament or acrylic differs from this build. [`FIT_COUPONS.md`](FIT_COUPONS.md) shows how to read them and which posts to print.

- Print both the way they lie in the files: one leg flat on the plate, the other standing up.
- Use the same settings for both, apart from the brim. The brim keeps the ends of the 194 mm posts from lifting. Trim it off completely, because a leftover edge can keep the post from sitting flat in the groove.
- Ready projects are in [`3mf/coupons/`](../3mf/coupons/), [`3mf/`](../3mf/) and [`3mf/corner-posts-by-size/`](../3mf/corner-posts-by-size/).

## Why the post layers matter

A post's flat leg gets its thickness from the layers, not from the slicer's walls. A first layer of 0.25 followed by 0.10 layers can end at 3.55, 3.65, 3.75, 3.85 and so on, so those sizes print exactly. A size like 3.80 gets rounded to the nearest layer. For 3.80, use a first layer of 0.20 with the same 0.10 layers.

With 0.20 layers throughout, the 3.85 leg would come out at 3.8 or 4.0, which changes how the panes fit.

The standing leg gets its thickness from the walls, so flow and the elephant foot setting matter more there. That's why the coupon test tries both legs.

## Try the fits first

The lid, the plugs and the pane grooves are close fits. If your printer or filament is different, print one plug and the [fit coupons](FIT_COUPONS.md) before the long prints.
