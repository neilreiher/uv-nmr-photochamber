# Changing the design

| You want to | Open |
| --- | --- |
| Change a part by typing new sizes | The part's `.sc` file in `cad/solidcraft/`, with SolidCraft |
| See or change how the parts sit together | `cad/solidcraft/00_Photochamber_Assembly.sc` |
| Edit a part in another CAD program (FreeCAD, SolidWorks, Onshape and others) | The part's file in `cad/solidcraft/step/` or `cad/fusion/step/` |
| Work in Fusion with the original components | `cad/fusion/UV_NMR_Photochamber.f3d` |
| Change the corner posts with a script | `cad/corner-posts/corner_posts_v2.py` |

STEP files hold exact solids with real faces and edges, in millimeters. They don't hold sketches or a feature list. The STL files are meshes for printing and are a poor starting point for edits.

## SolidCraft, the main editable set

SolidCraft is free and runs on Mac, Windows and Linux. These files were made with version 0.76.0.

1. Download the whole `cad/solidcraft/` folder. The assembly links to the 13 part files beside it.
2. Open a part and choose **Parameters**.
3. Type the new size and press **OK**. The part rebuilds.
4. If another part shares that size, change it there too. The table below and the [build sheet](../cad/solidcraft/BUILD_SHEET.md) list the shared ones.
5. Export an STL or 3MF, and print a short test piece of any fit you changed.

The SolidCraft parts match the original within 0.1 mm. [`COMPARISON.md`](../cad/solidcraft/COMPARISON.md) has the measurements. Nothing printed from them has been tested yet.

![Named sizes of the chamber body in SolidCraft](../images/solidcraft/05_Chamber_Body_4_named_parameters.png)

## Fusion, the original

The Fusion archive holds the design as it was built, with its timeline.

- **With sketches and features to edit:** chamber body, lid, clamp collar, tube plug, fan cone, corner dowel and vent cap.
- **Without them:** the cage base and the top bracket. They are finished solids in Fusion, so change them there with direct edits such as Press Pull, or use their SolidCraft files, which have a full history.
- **Not in the archive:** the corner posts, which come from the script, and the thin acrylic panes. The panes you see there are the 1/4 in ones.
- **Older versions:** the archive also keeps some earlier parts that aren't used any more. [`MANIFEST.md`](../MANIFEST.md) lists the current ones.

`cad/fusion/step/UV_NMR_Photochamber_Assembly.step` shows the build with thin acrylic: every printed part, the four panes, the four corner posts and a plain block with holes in place of the fan. It has no screws, inserts, liner or light source.

## Dimensions that have to agree

Change one of these and the matching part has to follow.

| Feature | Size | Shared by |
| --- | --- | --- |
| Pane groove walls | 82.5 and 89.5 from the center | Cage base, top bracket, corner posts, panes |
| Corner dowel | 12.5 square, 74 from the center both ways, in a 13 socket | Cage base, top bracket, dowels |
| Fan holes | 105 x 105, 4.5 across | Cage base, fan cone, fan |
| Chamber in the fan cone | 60 across the chamber, socket 4 deep | Chamber body, fan cone |
| Tube ring | 12 positions on a 38 circle, 5.8 holes | Lid, plugs, tubes |
| Liner groove | 47.5 to 51.9 across | Chamber body, lid, liner |
| Height between groove floors | 195 | Cage base, dowels, top bracket, panes, corner posts |

## Changing the corner post size

Print the [fit coupons](FIT_COUPONS.md) first. If one of the ready sizes from 3.55 to 4.05 fits, the posts are already in [`stl/corner-posts-by-size/`](../stl/corner-posts-by-size/) and you don't need any software.

For another size, [the same page](FIT_COUPONS.md#need-a-size-in-between) has the steps for SolidCraft and for the script. The script needs Python with `cadquery` and `shapely`. These are its main values:

- `T` is the leg thickness, 3.85 in this build. You can give another size on the command line: `python corner_posts_v2.py 3.75`.
- `DOOR_LESS` is how much thinner the front posts' leg along the door is, 0.13. It follows `T`, so the front pane keeps the same extra room in every size.
