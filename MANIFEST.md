# Manifest

What each file is, which revision it holds and what was checked. Prepared December 28, 2026, with the thin pane sizes updated December 31, from version 47 of the Fusion design and the [SolidCraft](https://solidcraft.io) files that match it.

## Printed parts, original design

Each file name exists twice: as `.stl` in `stl/`, and as `.step` in `cad/fusion/step/` (corner posts: `cad/corner-posts/`).

| Part | Revision | File name | Qty | Size (mm) | STL volume (cm³) | STEP volume (cm³) | Where the STEP came from |
| --- | --- | --- | ---: | --- | ---: | ---: | --- |
| Chamber body | v3 | `Photochamber_Chamber_Body_v3` | 1 | 76.5 x 60 x 60 | 45.5 | 45.5 | Fusion export |
| Chamber lid | v3, June 24 | `Photochamber_Chamber_Lid_v3` | 1 | 60 x 60 x 41.5 | 28.6 | 28.7 | Fusion export |
| Clamp collar | v4 | `Photochamber_Clamp_Collar_v4` | 1 | 26 x 26 x 12 | 5.0 | 5.0 | Fusion export |
| Tube plug | not numbered | `Photochamber_NMR_Plug` | 12 | 24 x 9 x 9 | 0.7 | 0.7 | Fusion export |
| Fan cone | v3 | `Photochamber_Top_Adapter_v3_fan_cone` | 1 | 126 x 126 x 43.3 | 75.4 | 75.4 | Fusion export |
| Cage base | v8 | `UVShield_Cage_Base_v8_dowelscrews` | 1 | 190 x 190 x 22 | 240.3 | 240.2 | Taken from the Fusion assembly export |
| Corner dowel | v2 | `UVShield_Dowel_printed_v2_M3insert` | 4 | 213 x 12.5 x 12.5 | 33.2 | 33.2 | Taken from the Fusion assembly export |
| Top bracket | v5 | `UVShield_Top_Bracket_v5` | 1 | 183 x 183 x 17 | 146.0 | 146.0 | Fusion export |
| Vent cap | v2 | `UVShield_Top_Cap_v2_Flamm` | 1 | 190 x 190 x 33 | 139.2 | 139.1 | Fusion export |
| Corner post, front left | v2 | `UVShield_CornerPost_FrontLeft_v2` | 1 | 194 x 25.4 x 25.4 | 34.4 | 34.4 | Written by `corner_posts_v2.py` |
| Corner post, front right | v2 | `UVShield_CornerPost_FrontRight_v2` | 1 | 194 x 25.4 x 25.4 | 34.4 | 34.4 | Written by `corner_posts_v2.py` |
| Corner post, back left | v2 | `UVShield_CornerPost_BackLeft_v2` | 1 | 194 x 25.4 x 25.4 | 35.0 | 35.0 | Written by `corner_posts_v2.py` |
| Corner post, back right | v2 | `UVShield_CornerPost_BackRight_v2` | 1 | 194 x 25.4 x 25.4 | 35.0 | 35.0 | Written by `corner_posts_v2.py` |

**Checked for every part:** the STL is one closed body, the STEP is one valid solid, and the two agree within 0.1 mm in size and 0.5% in volume. The small differences in volume come from the flat facets of the STL.

**Corner post fit:** picked with printed test coupons and a real pane. The 3.85 mm coupon fitted and let the front pane slide out. The front posts' leg along the door is 3.72 mm, a little looser than that coupon. The four full-length posts have since been fitted in the cage together with four thin panes, 164 x 194 mm.

## Fit coupons and other post sizes

| Files | What they hold | Checked |
| --- | --- | --- |
| `UVShield_LPost_Fit_Coupons_v2` in `stl/coupons/`, `3mf/coupons/` and `cad/corner-posts/coupons/` | Five coupons, 3.85 to 4.25 | Printed and used for this build. The STEP was rebuilt by script and matches the STL in size and volume |
| `UVShield_LPost_Fit_Coupons_thin` in the same folders | Three coupons, 3.55 to 3.75 | One closed solid each. Not printed yet |
| `corner-posts-by-size/` in `stl/` and `3mf/`, and `by-size/` in `cad/corner-posts/` | All four posts in 3.55, 3.65, 3.75, 3.85, 3.95 and 4.05 | Each is one valid, closed solid with the right leg thickness, and overlaps nothing in the cage with 164 mm panes. The 3.85 set is the same as the posts above. The other sizes haven't been printed |

The 3MF projects for the other post sizes and for the thin coupons were made from the saved projects by replacing the parts. They haven't been opened in Bambu Studio yet, so look at the plate before you print.

## Cutting files

| File | What it holds | Checked |
| --- | --- | --- |
| `cutlists/panes-thin-1-8in.dxf` | Four panes, all 164 x 194 | Four closed outlines, in mm, read back at the right size. Panes of this size fit the original cage with the four corner posts in place |
| `cutlists/panes-thick-1-4in.dxf` | Four panes: 178, 171, 171 and 164 x 194 | The same. This set hasn't been tried |

## SolidCraft files, the main editable set

`cad/solidcraft/` holds each part four times: `.sc` (editable in [SolidCraft](https://solidcraft.io)), and exports in `step/`, `stl/` and `3mf/`.

| [SolidCraft](https://solidcraft.io) file | Same part as |
| --- | --- |
| `00_Photochamber_Assembly` (`.sc` and STEP only) | The thin acrylic assembly: 33 solids, 190 x 190 x 225 mm |
| `01_Tube_Plug` | `Photochamber_NMR_Plug` |
| `02_Corner_Dowel` | `UVShield_Dowel_printed_v2_M3insert` |
| `03_Clamp_Collar` | `Photochamber_Clamp_Collar_v4` |
| `04_Fan_Cone` | `Photochamber_Top_Adapter_v3_fan_cone` |
| `05_Chamber_Body` | `Photochamber_Chamber_Body_v3` |
| `06_Chamber_Lid` | `Photochamber_Chamber_Lid_v3` |
| `07_Top_Bracket` | `UVShield_Top_Bracket_v5` |
| `08_Top_Cap` | `UVShield_Top_Cap_v2_Flamm` |
| `09_Cage_Base` | `UVShield_Cage_Base_v8_dowelscrews` |
| `10` to `13`, `Corner_Post_...` | `UVShield_CornerPost_..._v2` |

**Checked for every part:** the STEP is one valid solid, the STL is one closed body, and both match the original STEP within 0.1 mm in overall size and 0.3% in volume. [`COMPARISON.md`](cad/solidcraft/COMPARISON.md) compares the surfaces. The scripts in `build_scripts/` write the same command files that are in `build_scripts/parts/`.

**Not checked:** a print. Nothing printed from the SolidCraft files has been tested.

## Other CAD files, original design

| File | What it holds | Checked |
| --- | --- | --- |
| `cad/fusion/step/UV_NMR_Photochamber_Assembly.step` | The thin acrylic build: 32 solids. Printed parts and fan block sit where the Fusion assembly has them. The vent cap comes from its own Fusion export. The 2.88 mm panes and the corner posts were added at their design positions. The back and side panes in this file are 170.76 and 167.88 wide, close to the largest that fit. The build uses 164 for all four, as in the cut list. | All solids valid, 190 x 190 x 225 mm overall, no two parts overlap |
| `cad/fusion/UV_NMR_Photochamber.f3d` | Fusion archive of version 47, with its timeline and some superseded parts | Archive reads in full. Not yet opened in a second copy of Fusion |
| `cad/corner-posts/corner_posts_v2.py` | Script that writes the four posts, in 3.85 or a size you give it | Its output matches the files here |
| `cad/corner-posts/fit_coupons.py` | Script that writes the coupons | Its output matches the files here |

Earlier parts still inside the Fusion archive, not used in this build: corner dowel v1, front baffle v1, a post fit gauge, the post test pieces and a fan riser.

## Print projects

| File | What it holds | Checked |
| --- | --- | --- |
| `3mf/Photochamber_All_Parts_P1S_PCTG.3mf` | Four plates with every part except the corner posts | Quantities and parts match the table above |
| `3mf/CornerPosts_v2_P1S_PCTG.3mf` | One plate with the four posts | Parts match the table above |

Both are the author's saved Bambu Studio projects for this build. Only an account number was removed.

## Pictures

- `images/fusion/`: screenshots of Autodesk Fusion with version 47 open.
- `images/solidcraft/`: 46 screenshots of [SolidCraft](https://solidcraft.io), one per build step, and one sheet with all of them.
- `images/comparison/`: each part in Fusion and SolidCraft, side by side.
- `images/assembly/`: the drawings in the assembly guide, all SVG. The parts are line drawings with hidden lines removed, projected or cut from the STEP files in `cad/fusion/step/` and `cad/corner-posts/`. The screws, nuts and inserts are drawn from the sizes in `BOM.md`. The fan's blades, the tubes' caps, the wiring, the tools and the light source are simplified stand-ins.
- `images/assembly-overview.png` and `images/assembly-exploded.png`: drawn from the assembly STEP in `cad/fusion/step/`.
- `images/parts-overview.png`: drawn from the original print files.
- `images/design-notes/`: five pages of the author's hand sketches, photographed, cropped, straightened and turned to black on white.
- `images/wiring/`: a diagram of the finished fan wiring, drawn from photos of the author's build.
- `images/corner_posts_v2_labels.png`: drawn from the corner post files.
- `images/fit/`: the coupons, drawn from their STL files, and two diagrams for the cut list and the coupon test.
