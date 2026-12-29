# Fusion and SolidCraft compared

December 28, 2026. Fusion design version 47 (the STEP files exported that day) against the [SolidCraft](https://solidcraft.io) 0.76.0 files.

**Result:** all 9 printed parts and the 4 corner posts in SolidCraft are within 0.1 mm of the originals, apart from hairline slivers in the Fusion chamber body that were left out on purpose. The assembly has 33 pieces (27 printed, 6 stand-ins for bought parts) and no overlaps. The top cap is called the vent cap in the other guides.

Pictures: [side by side](../../images/comparison/side_by_side.jpg) and [every build step](../../images/solidcraft/all_build_steps.jpg).

## Size and shape
Every overall size matches to 0.01 mm. "Largest difference" is the farthest any surface sits from the original.

| Part | Overall size, mm | Fusion volume, mm3 | [SolidCraft](https://solidcraft.io) volume, mm3 | Largest difference | Where |
|---|---|---|---|---|---|
| Tube plug | 9 x 9 x 24 | 660.0 | 660.0 | none | |
| Corner dowel v2 | 12.5 x 12.5 x 213 | 33,152.0 | 33,152.0 | none | |
| Clamp collar v4 | 26 x 26 x 12 | 5,036.4 | 5,036.3 | none | |
| Fan cone v3 | 126 x 126 x 43.3 | 75,445.9 | 75,463.0 | 0.01 mm | Fusion has a 0.01 mm step inside the duct |
| Chamber body v3 | 60 x 60 x 76.5 | 45,490.8 | 45,491.8 | under 0.01 mm | plus 12 hairline slivers in Fusion, see below |
| Chamber lid v3 | 60 x 60 x 41.5 | 28,659.8 | 28,659.8 | 0.10 mm | outer corners of the lid key |
| Top bracket v5 | 183 x 183 x 17 | 145,963.5 | 145,963.5 | none | |
| Top cap v2 | 190 x 190 x 33 | 139,106.7 | 139,127.9 | 0.08 mm | the funnel's curve between its 5 set points |
| Cage base v8 | 190 x 190 x 22 | 240,166.2 | 240,148.4 | 0.09 mm | ends of the arches in the fan ring |
| Corner posts v2 (4) | 25.4 x 25.4 x 194 | same | same | none | compared with the v2 post files, since the posts were never in Fusion |

## Fits in the assembled model
Gaps from the model's dimensions. The overlap check in [SolidCraft](https://solidcraft.io) covered all 33 pieces and found none.

| Fit | Gap |
|---|---|
| Chamber body in the cone's socket | 0.05 a side |
| Lid in the chamber body | 0.15 a side |
| Lid key in its notch | 0.2 a side |
| Plug in the lid | 0.1 a side |
| Dowel in its sockets | 0.25 a side, and no gap at the top: the dowel touches the bracket |
| Acrylic pane plus post in the groove | 0.27 |
| Door plus front post in the groove | 0.40 |
| Top cap over the bracket | 0.5 a side |

## How easy each one is to change

| | Fusion | [SolidCraft](https://solidcraft.io) |
|---|---|---|
| Chamber body, lid, plug, collar, fan cone | Has a history, and the file holds 83 named sizes for this group | 7 to 21 named sizes per part |
| Cage base v8, top bracket v5 | Finished shapes with no history, so a size can't be typed in and rebuilt | 36 and 11 named sizes, full history |
| Dowel and top cap | No named sizes found for them in the file | 6 and 12 named sizes, full history |
| Corner posts | Not in the design (made by a script) | 6 or 7 named sizes each, with the label as an editable sketch |
| Files | One design with everything, older versions included | One small file per part plus an assembly that links to them |
| Who can open it | Needs a Fusion account | Free and open source, on Mac, Windows and Linux |

Sizes were changed in 11 of the SolidCraft parts as a test, for example the socket in the cone, and all of them rebuilt with no errors.

It hasn't been checked which of Fusion's 83 named sizes still drive the current versions.

## Notes on the shapes
1. **The fan cone is thin where the socket meets the cone.** They join over a ring only 1 mm wide, in the original as well.
2. **The Fusion chamber body has 12 hairline cuts** at the inner ends of the vent slots, about 0.03 mm2 each. They are too small to print, so the [SolidCraft](https://solidcraft.io) part leaves them out.
3. **The top cap's funnel and the base's fan ring arches use free curves.** SolidCraft's curve through the same points differs by under 0.1 mm.
4. **SolidCraft doesn't keep the print face setting when a file is opened** unless "Keep print faces" is switched on in its preferences. The 3MF files already sit the right way up for printing.

## Limits of this comparison
- Nothing printed from the [SolidCraft](https://solidcraft.io) files has been tested.
- The panes, fan and PTFE liner in the assembly are simple stand-ins.
