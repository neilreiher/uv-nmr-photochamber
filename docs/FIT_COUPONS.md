# Fit coupons: find the right corner post size for your printer

The corner posts and the thin panes share a groove that is 7.0 mm wide. The author's printer and 2.88 mm sheet needed posts 3.85 mm thick. Your printer, filament or sheet may need another size. A coupon is a 30 mm piece of the post, so you can find out in under two hours instead of printing full posts first.

![The two coupon sets](../images/fit/coupons.png)

| Set | Sizes | How to tell them apart | Tried? |
| --- | --- | --- | --- |
| v2 | 3.85, 3.95, 4.05, 4.15, 4.25 | 1 to 5 ticks on top of the standing leg | Yes. The author picked 3.85 |
| Thin | 3.55, 3.65, 3.75 | The size is cut into the flat leg | No, not printed yet |

Start with set v2. Print the thin set if even the 3.85 coupon is too tight.

| Set | Bambu Studio project | STL | STEP |
| --- | --- | --- | --- |
| v2 | [`UVShield_LPost_Fit_Coupons_v2_P1S_PCTG.3mf`](../3mf/coupons/UVShield_LPost_Fit_Coupons_v2_P1S_PCTG.3mf) | [`.stl`](../stl/coupons/UVShield_LPost_Fit_Coupons_v2.stl) | [`.step`](../cad/corner-posts/coupons/UVShield_LPost_Fit_Coupons_v2.step) |
| Thin | [`UVShield_LPost_Fit_Coupons_thin_P1S_PCTG.3mf`](../3mf/coupons/UVShield_LPost_Fit_Coupons_thin_P1S_PCTG.3mf) | [`.stl`](../stl/coupons/UVShield_LPost_Fit_Coupons_thin.stl) | [`.step`](../cad/corner-posts/coupons/UVShield_LPost_Fit_Coupons_thin.step) |

## Test the fit

You need the printed cage base and top bracket, and two scraps of the acrylic you'll use.

1. Print the coupons with the same printer, filament and settings as the posts. [`PRINTING.md`](PRINTING.md#corner-posts-and-coupons) lists them. Keep them the way they lie in the file.
2. Stand a scrap of pane in the base's groove, against the inner wall.
3. Slide a coupon in behind it, against the outer wall. Try it three ways: the flat leg, then the standing leg, then the whole coupon in a corner with a scrap on each side.
4. Do the same in the top bracket's groove.
5. Take the **thickest** coupon that goes in without force and still lets the pane slide out by hand.

![A coupon and two scraps of pane in a corner of the groove](../images/fit/coupon-in-groove.svg)

If the flat leg and the standing leg give different answers, use the smaller size.

## Print the posts in that size

| Coupon that fits | Room it leaves for the pane | Project to print | STL files |
| --- | --- | --- | --- |
| 3.55 | 3.45 | [`CornerPosts_v2_3.55`](../3mf/corner-posts-by-size/CornerPosts_v2_3.55_P1S_PCTG.3mf) | [`3.55/`](../stl/corner-posts-by-size/3.55/) |
| 3.65 | 3.35 | [`CornerPosts_v2_3.65`](../3mf/corner-posts-by-size/CornerPosts_v2_3.65_P1S_PCTG.3mf) | [`3.65/`](../stl/corner-posts-by-size/3.65/) |
| 3.75 | 3.25 | [`CornerPosts_v2_3.75`](../3mf/corner-posts-by-size/CornerPosts_v2_3.75_P1S_PCTG.3mf) | [`3.75/`](../stl/corner-posts-by-size/3.75/) |
| **3.85, this build** | 3.15 | [`CornerPosts_v2`](../3mf/CornerPosts_v2_P1S_PCTG.3mf) | [`3.85/`](../stl/corner-posts-by-size/3.85/) |
| 3.95 | 3.05 | [`CornerPosts_v2_3.95`](../3mf/corner-posts-by-size/CornerPosts_v2_3.95_P1S_PCTG.3mf) | [`3.95/`](../stl/corner-posts-by-size/3.95/) |
| 4.05 | 2.95 | [`CornerPosts_v2_4.05`](../3mf/corner-posts-by-size/CornerPosts_v2_4.05_P1S_PCTG.3mf) | [`4.05/`](../stl/corner-posts-by-size/4.05/) |

The room is what the drawing says. A printed part can differ by a tenth or two, which is what the coupons are for. There are no posts for 4.15 and 4.25, because on paper they leave less than the 2.88 pane needs. If one of those is the thickest that fits, your parts come out thin, so check the printer's calibration first.

In every set, the front posts' leg along the door is 0.13 thinner than the coupon size, so that the front pane slides out. In this build that's 3.72.

Only the 3.85 size has been tested, first with a coupon and then with the four full posts in the cage. The other sets were checked in CAD: each post is one valid solid, has the right thickness and overlaps nothing in the cage.

## Need a size in between?

**In [SolidCraft](https://solidcraft.io)** ([what it is and where to get it](MODIFYING.md#solidcraft-the-main-editable-set)):

1. Open `cad/solidcraft/10_Corner_Post_Front_Left.sc` and choose **Parameters**.
2. Set `t_side` to your size, and `t_door` to your size less 0.13. Press **OK**.
3. Export an STL, and do the same in file `11`.
4. In files `12` and `13`, the back posts, set `t_side` and `t_back` to your size.

**With the script** (Python with `cadquery` and `shapely`), from the folder `cad/corner-posts/`:

```
python corner_posts_v2.py 3.80
```

It writes all four posts to a folder named `3.80`. Add `--door 3.60` to choose the front posts' door leg yourself. `python fit_coupons.py 3.80` writes a coupon in that size.

A size that ends in 5, like 3.75, prints exactly with the layers used here. [`PRINTING.md`](PRINTING.md#why-the-post-layers-matter) explains why, and what to change for other sizes.
