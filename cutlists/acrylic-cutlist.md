# Acrylic and liner cut list

All sizes are in mm unless they say inches. Measure your sheet with calipers first, because sheet sold as 1/8 in or 1/4 in is often thinner. The sheet for the original build was sold as 1/8 in and measured 2.88.

The sizes below are whole millimeters, so you can mark them with a steel ruler. They were checked against the CAD files of the cage base, the top bracket, the dowels and the corner posts.

## Thin acrylic (1/8 in), with corner posts

Cut four panes, all the same size.

| Pane | Qty | Cut width x height | Widths that work |
| --- | ---: | --- | --- |
| Back, two sides and the removable front | 4 | 164 x 194 | 163 to 164.5 |

Four panes of this size, cut from 1/8 in sheet, fit the original cage with the four corner posts in place. A stray light check isn't recorded here yet, so look for light at the corners before you rely on the cage.

Any height from 193 to 194.5 works. The grooves are 195 apart.

This build needs the four printed corner posts. They fill the rest of the 7.0 groove and stand behind every corner, where the panes don't quite meet. In the CAD, each post covers about 14 of the pane's edge, wherever the panes sit in the groove.

- **Sheet up to about 3.0 thick** fits beside this build's 3.85 posts. The most they leave is 3.15.
- **Thicker sheet, or a printer that prints differently,** needs another post size. [Print the fit coupons](../docs/FIT_COUPONS.md) to find it. The pane size stays the same.
- **Side panes:** push them forward until they touch the front posts. The front pane then can't shift sideways.
- **Panes from the v1.0.0 cut list,** with a 170 back and 167 sides, also fit in the CAD.

## Thick acrylic (1/4 in), no corner posts

| Pane | Qty | Cut width x height | Widths that work |
| --- | ---: | --- | --- |
| Back | 1 | 178 x 194 | 177 to 178.5 |
| Side | 2 | 171 x 194 | 170 to 171.5 |
| Front, removable | 1 | 164 x 194 | 163 to 164.5 |

This set hasn't been tried. The original was built with thin sheet.

- **Thickness:** the sheet has to slide in a 7.0 groove. Sheet sold as 1/4 in can measure anywhere from about 5.6 to 6.35.
- **Stray light:** no post stands behind the front pane in this version, so a narrow gap runs straight through beside it. Check it before you rely on the cage.

## What to buy

Amber cast acrylic, #2422. An 18 x 24 in sheet is enough for either set. Ask for the actual thickness and the cutting tolerance. A tolerance of 1/32 in (0.8) is fine for these sizes. A tolerance of 1/8 in (3.2) is too loose.

## Cutting 1/8 in sheet by hand

You score the sheet and snap it, much like window glass.

**Tools:** steel ruler longer than the cut, two ratchet bar clamps, box cutter with new blades or a plastic scoring knife, square, fine marker, sandpaper, gloves and eye protection.

![Cutting layout for the four panes](../images/fit/cut-layout.svg)

1. Leave the protective film on. Practice on a spare piece first.
2. Mark the cuts in the order shown: two strips 194 tall across the 18 in side, then two panes, each 164 wide, from each strip. Every cut then runs from edge to edge. Mark the second pane from the edge you just cut.
3. Lay the steel ruler on the line and clamp it to the table with the ratchet bar clamps. Put scrap under the jaws, and stop when the ruler can't move. Too much pressure can crack the sheet.
4. Draw the blade along the ruler with light, even pressure, and run every pass right off the edge of the sheet. Repeat until the groove is about a third of the way through. Expect 7 or more passes. Keep your other hand behind the blade.
5. Move the sheet so that the groove faces up, directly over the table's edge. Clamp a straight board on top, just behind the groove.
6. Hold the overhanging part along its whole length and push it down in one quick motion. It breaks along the groove.
7. Scrape or sand the edges flat, and deburr them so that the panes slide freely.
8. Measure each pane against the table above.

The two 18 in cuts are the hard ones, because long breaks can wander. If you'd rather not risk them, ask your supplier for two strips 194 tall and cut only the widths yourself.

Don't score and snap 1/4 in sheet. Have it cut.

## Having the panes laser cut

This is the easier route for thin sheet and the one to use for thick sheet. Send the file for your build:

- [`panes-thin-1-8in.dxf`](panes-thin-1-8in.dxf): the four thin panes
- [`panes-thick-1-4in.dxf`](panes-thick-1-4in.dxf): the four thick panes

Each file holds four closed outlines in millimeters, at finished size, on one layer named `CUT`.

Ask the shop:

- **Material:** can they cut transparent amber #2422 cast acrylic, in the thickness you need? Many shops stock only a few colors. Some will cut a sheet that you send them.
- **Kerf:** the outlines don't allow for the width of the laser's cut. Ask whether the shop corrects for it or expects you to. It's usually about 0.2 to 0.25, so these panes fit either way.
- **Tolerance:** 0.8 or better.

Two examples, as listed in December 2026: Canal Plastics lists #2422 in both thicknesses and offers laser cutting. Pololu's laser cutting service takes sheet that customers supply, after a quote. Neither was used for this build.

## PTFE liner

White virgin PTFE, skived sheet.

| Build | Cut length x height | Qty |
| --- | --- | ---: |
| One 2 mm sheet | 156 x 73 | 1 |
| Two 1 mm layers, inner | 153 x 73 | 1 |
| Two 1 mm layers, outer | 159 x 73 | 1 |

The ends meet in a butt seam. For the 2 mm sheet, anything from 155.5 to 156.8 fits, so cut it slightly long and trim it until the seam closes.
