# Acrylic and liner cut list

All sizes are in mm. Measure your sheet with calipers first: the sheet for the original build was sold as 1/8 in and measured 2.88.

The cage grooves are 7.0 wide. A pane may be up to 0.5 under size. It can't be over size.

## Thin acrylic (1/8 in, 2.88 measured), with corner posts

| Pane | Qty | Width x height |
| --- | ---: | --- |
| Back | 1 | 170.76 x 194 |
| Side | 2 | 167.88 x 194 |
| Front, removable | 1 | 164.00 x 194 |

This build needs the four printed corner posts, which fill the rest of the groove.

If your sheet measures something other than 2.88, call its thickness `t`:

- **Back:** 2 x (82.5 + t)
- **Side:** 165.0 + t
- **Front:** 164.0
- **Corner posts:** change `PANE` in `cad/corner-posts/corner_posts_v2.py` and run it again. It resizes the front posts' thinner leg. The other legs stay at `T`, which was picked with a printed test piece for 2.88 sheet, so print a new test piece.

## Thick acrylic (1/4 in, 6.35), no corner posts

| Pane | Qty | Width x height |
| --- | ---: | --- |
| Back | 1 | 178.5 x 194 |
| Side | 2 | 172.0 x 194 |
| Front, removable | 1 | 164.0 x 194 |

These are the design sizes. The original was built with thin sheet, so this set hasn't been tried in the current cage.

## Material and cutting

- Amber cast acrylic, #2422. All four panes fit a 2 x 2 layout of about 342 x 388 (thin) or 351 x 388 (thick), plus saw cuts. An 18 x 24 in sheet is enough for either.
- Ask your supplier for its cutting tolerance. A tolerance of 1/8 in, which is common for cut-to-size sheet, is too loose for these panes.
- Deburr every edge so the panes slide freely.

## PTFE liner

White virgin PTFE, skived sheet.

| Build | Cut length x height | Qty |
| --- | --- | ---: |
| One 2 mm sheet | 156 x 73 | 1 |
| Two 1 mm layers, inner | 153 x 73 | 1 |
| Two 1 mm layers, outer | 159 x 73 | 1 |

The ends meet in a butt seam. For the 2 mm sheet, anything from 155.5 to 156.8 fits, so cut it slightly long and trim it until the seam closes.
