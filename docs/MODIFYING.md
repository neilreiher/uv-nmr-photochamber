# Changing the design

| You want to | Open |
| --- | --- |
| Change a part by typing new sizes | The part's `.sc` file in `cad/solidcraft/`, with [SolidCraft](https://solidcraft.io). [What it is and how to use it](#solidcraft-the-main-editable-set) |
| See or change how the parts sit together | `cad/solidcraft/00_Photochamber_Assembly.sc` |
| Edit a part in another CAD program (FreeCAD, SolidWorks, Onshape and others) | The part's file in `cad/solidcraft/step/` or `cad/fusion/step/` |
| Work in Fusion with the original components | `cad/fusion/UV_NMR_Photochamber.f3d` |
| Change the corner posts with a script | `cad/corner-posts/corner_posts_v2.py` |

STEP files hold exact solids with real faces and edges, in millimeters. They don't hold sketches or a feature list. The STL files are meshes for printing and are a poor starting point for edits.

## SolidCraft, the main editable set

### What it is

[SolidCraft](https://solidcraft.io) is a free, open-source program for designing parts in 3D, made by Tangency Labs. It works the way Fusion and SolidWorks do: a part is built from sketches and steps, and you can go back and change any of them. In these files the main sizes have names, so most changes come down to typing a new number.

- **Get it:** the [download page](https://solidcraft.io/download) has it for Windows, macOS (Apple silicon and Intel) and Linux. The [install notes](https://docs.solidcraft.io/guide/getting-started.html) cover each one.
- **Try it without installing:** there is a [browser version](https://app.solidcraft.io/) too. It can open a single part from your computer. For the assembly, use the desktop program, because the assembly reads the part files beside it.
- **Cost and license:** free. The [source code](https://github.com/tangency-labs/solidcraft) is under the MIT or Apache 2.0 license, whichever you prefer. That covers the program, not this design, which has [its own license](../README.md#license).
- **Version:** these files were made with [0.76.0](https://github.com/tangency-labs/solidcraft/releases/tag/v0.76.0), the newest version on December 29, 2026. SolidCraft updates older files when it opens them, so a later version should work too.

### Which file to open

All of them are in [`cad/solidcraft/`](../cad/solidcraft/). These are the sizes you're most likely to change. Each file has more, with a comment on what each one does.

| Part | File | Sizes to look for |
| --- | --- | --- |
| Whole assembly | `00_Photochamber_Assembly.sc` | `pane_t`, the acrylic thickness it shows |
| Tube plug | `01_Tube_Plug.sc` | `stem_d` and `tip_d`, the two stems |
| Corner dowel | `02_Corner_Dowel.sc` | `insert_d`, the hole for the heat-set insert |
| Clamp collar | `03_Clamp_Collar.sc` | `lamp_bore`, the hole for the light source |
| Fan cone | `04_Fan_Cone.sc` | `socket_d`, the socket the chamber sits in |
| Chamber body | `05_Chamber_Body.sc` | `seat_d`, the tube seats |
| Chamber lid | `06_Chamber_Lid.sc` | `tube_bore` and `lamp_bore` |
| Top bracket | `07_Top_Bracket.sc` | `socket_sq`, the dowel sockets |
| Vent cap | `08_Top_Cap.sc` | `cap_w`, the outside width |
| Cage base | `09_Cage_Base.sc` | `socket_sq`, the dowel sockets |
| Front corner posts | `10_Corner_Post_Front_Left.sc` and `11_Corner_Post_Front_Right.sc` | `t_side` and `t_door`, the leg thicknesses |
| Back corner posts | `12_Corner_Post_Back_Left.sc` and `13_Corner_Post_Back_Right.sc` | `t_side` and `t_back`, the leg thicknesses |

### Change a size

As an example, these steps loosen the socket in the fan cone, for a chamber that fits too tightly.

1. Download the file that ends in `editable-cad.zip` from the [release page](https://github.com/neilreiher/uv-nmr-photochamber/releases/latest) and unzip it. Keep the files in `cad/solidcraft/` together and keep their names, because the assembly finds the parts by name.
2. In SolidCraft, open `04_Fan_Cone.sc`.
3. On the **Model** tab, choose **Parameters**. The list shows each size with its name, value and comment.
4. Find `socket_d` and change it from `60.1 mm` to `60.3 mm`. Press **OK**, and the part rebuilds.
5. Save the file. The assembly picks up the change the next time you open it.
6. If another part shares the size you changed, change it there too. [Dimensions that have to agree](#dimensions-that-have-to-agree) and the [build sheet](../cad/solidcraft/BUILD_SHEET.md) list the shared ones.

SolidCraft's own guide has more on [parameters](https://docs.solidcraft.io/guide/parameters.html) and on [assemblies](https://docs.solidcraft.io/guide/assemblies.html).

![Named sizes of the chamber body in SolidCraft](../images/solidcraft/05_Chamber_Body_4_named_parameters.png)

*The Parameters list, here for the chamber body.*

### Export it for printing

1. Choose **File > Export 3MF** or **File > Export STL**, and open the saved file in your slicer. **File > Send to Slicer** does both at once.
2. Turn the part the way it prints. The export keeps the position the part has in the design, and the [printing guide](PRINTING.md#by-part) shows which way up each one goes.
3. Print a short test piece of any fit you changed before you print the whole part.

To use the part in another CAD program, export a STEP file instead. SolidCraft's guide covers [every export format](https://docs.solidcraft.io/guide/files.html).

### How well the files match

The SolidCraft parts match the original within 0.1 mm. [`COMPARISON.md`](../cad/solidcraft/COMPARISON.md) has the measurements. Nothing printed from them has been tested yet.

### If you don't want to use SolidCraft

- **Another CAD program:** open the STEP files in [`cad/solidcraft/step/`](../cad/solidcraft/step/) or [`cad/fusion/step/`](../cad/fusion/step/). You can cut, add and move faces, but there are no named sizes to type into.
- **Fusion:** open the original design, described next.
- **Only the corner posts:** use the ready sizes or the script, under [Changing the corner post size](#changing-the-corner-post-size).

## Fusion, the original

The Fusion archive holds the design as it was built, with its timeline.

- **With sketches and features to edit:** chamber body, lid, clamp collar, tube plug, fan cone, corner dowel and vent cap.
- **Without them:** the cage base and the top bracket. They are finished solids in Fusion, so change them there with direct edits such as Press Pull, or use their [SolidCraft](https://solidcraft.io) files, which have a full history.
- **Not in the archive:** the corner posts, which come from the script, and the thin acrylic panes. The panes you see there are the 1/4 in ones.
- **Older versions:** the archive also keeps some earlier parts that aren't used any more. [`MANIFEST.md`](../MANIFEST.md) lists the current ones.

`cad/fusion/step/UV_NMR_Photochamber_Assembly.step` shows the build with thin acrylic: every printed part, the four panes, the four corner posts and a plain block with holes in place of the fan. It has no screws, inserts, liner or light source. Its back and side panes, like those in the SolidCraft assembly, are a few millimeters wider than the 164 in the [cut list](../cutlists/acrylic-cutlist.md).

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

For another size, [the same page](FIT_COUPONS.md#need-a-size-in-between) has the steps for [SolidCraft](https://solidcraft.io) and for the script. The script needs Python with `cadquery` and `shapely`. These are its main values:

- `T` is the leg thickness, 3.85 in this build. You can give another size on the command line: `python corner_posts_v2.py 3.75`.
- `DOOR_LESS` is how much thinner the front posts' leg along the door is, 0.13. It follows `T`, so the front pane keeps the same extra room in every size.
