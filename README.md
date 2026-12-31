# UV NMR Photochamber

A 3D-printed benchtop chamber that holds twelve standard 5 mm NMR tubes at the same distance from one central UV light source. A fan cools it from below, and an amber acrylic cage surrounds it.

![The photochamber assembly](images/assembly-overview.png)

*The cage with thin acrylic panes and the four corner posts (blue). The light source, the tubes and the hardware aren't shown.*

The design is meant to be changed. The [SolidCraft](https://solidcraft.io) files in [`cad/solidcraft/`](cad/solidcraft/) are the main editable set: every part has its full history and named sizes, and SolidCraft is a free program for Mac, Windows and Linux. [New to SolidCraft?](docs/MODIFYING.md#solidcraft-the-main-editable-set) The original Autodesk Fusion design and STEP files for any other CAD program are here too. [How to modify the design](docs/MODIFYING.md) says which file to open.

## What's in this repository

| Folder | What it holds | Use it to |
| --- | --- | --- |
| [`cad/solidcraft/`](cad/solidcraft/) | Editable [SolidCraft](https://solidcraft.io) files for every printed part and the assembly, with STEP, STL and 3MF exports | Change the design |
| [`cad/fusion/`](cad/fusion/) | The original Fusion design and its STEP files | Work from the original |
| [`cad/corner-posts/`](cad/corner-posts/) | The script that made the corner posts, and its STEP files | Change the posts with a script |
| [`stl/`](stl/) | One print-ready mesh per part, from the original design, plus test coupons and corner posts in other sizes | Print without changes |
| [`3mf/`](3mf/) | The author's Bambu Studio projects with plates, orientation and settings, plus projects for the coupons and other post sizes | Print without setting up the slicer |
| [`cutlists/`](cutlists/) | Acrylic pane and PTFE liner sizes, cutting steps and laser cutting files | Cut the sheet or have it cut |
| [`docs/`](docs/) | [Assembly guide](docs/ASSEMBLY.md), [print guide](docs/PRINTING.md), [fit coupons](docs/FIT_COUPONS.md), [how to modify the design](docs/MODIFYING.md), [design history](docs/DESIGN_HISTORY.md) | Build it, and see how the design started |
| [`images/`](images/) | Views of the parts and the assembly | See how it fits together |

[`BOM.md`](BOM.md) lists every part to print or buy. [`MANIFEST.md`](MANIFEST.md) gives the revision of each file and what was checked.

## Build it in five steps

1. Read [Safety](#safety) and [Still open](#still-open) below.
2. Buy the hardware in [`BOM.md`](BOM.md), and measure your acrylic with calipers before you cut it.
3. Print the parts with [`docs/PRINTING.md`](docs/PRINTING.md). Before the corner posts, print the [fit coupons](docs/FIT_COUPONS.md) to find the right size for your printer.
4. Cut the panes and the liner with [`cutlists/acrylic-cutlist.md`](cutlists/acrylic-cutlist.md).
5. Put it together with [`docs/ASSEMBLY.md`](docs/ASSEMBLY.md).

## At a glance

| | |
| --- | --- |
| Capacity | 12 NMR tubes, 5 mm outside diameter, 7 in (178 mm) long |
| Tube ring | 38 mm across, centered on the light source |
| Footprint | 190 x 190 mm, 225 mm tall with the vent cap. Full-length tubes stick up about 41 mm through the opening in the cap |
| Cooling | One 120 mm, 12 V DC fan under the chamber, run from a 12 V DC power adapter |
| Printer used | Bambu Lab P1S, 0.4 mm nozzle, PCTG |
| Largest parts | 190 x 190 mm (cage base and vent cap) and 213 mm long (corner dowels, which can lie diagonally) |

## The parts

These are the original parts in Autodesk Fusion. The assembly views show the design's 1/4 in panes, which need no corner posts. [Every build step](images/solidcraft/all_build_steps.jpg) in [SolidCraft](https://solidcraft.io) and a [side by side of the two](images/comparison/side_by_side.jpg) are in `images/`.

| Chamber body v3 | Chamber lid v3 | Clamp collar v4 |
| --- | --- | --- |
| ![Chamber body v3](images/fusion/part-01-chamber-body-v3.jpg) | ![Chamber lid v3](images/fusion/part-02-chamber-lid-v3.jpg) | ![Clamp collar v4](images/fusion/part-03-clamp-collar-v4.jpg) |

| Tube plug | Fan cone v3 | Cage base v8, top |
| --- | --- | --- |
| ![Tube plug](images/fusion/part-04-tube-plug.jpg) | ![Fan cone v3](images/fusion/part-05-fan-cone-v3.jpg) | ![Cage base v8, top](images/fusion/part-06-cage-base-v8-top.jpg) |

| Cage base v8, underside | Corner dowel v2 | Top bracket v5 |
| --- | --- | --- |
| ![Cage base v8, underside](images/fusion/part-06-cage-base-v8-underside.jpg) | ![Corner dowel v2](images/fusion/part-07-corner-dowel-v2.jpg) | ![Top bracket v5](images/fusion/part-08-top-bracket-v5.jpg) |

| Vent cap v2 | Assembly, vent cap off | Assembly, panes hidden |
| --- | --- | --- |
| ![Vent cap v2](images/fusion/part-09-vent-cap-v2.jpg) | ![Assembly, vent cap off](images/fusion/assembly-1-without-vent-cap.jpg) | ![Assembly, panes hidden](images/fusion/assembly-2-panes-hidden.jpg) |

The four corner posts:

![Where each corner post goes](images/corner_posts_v2_labels.png)

## Safety

- UV light can injure eyes and skin quickly, and you may not notice at the time. Switch the light source off before you open the cage or lift the lid.
- Don't rely on the amber cage as your only protection until you have checked it against your own lamp. Ask the sheet's maker for a transmission curve that covers the lamp's wavelength, or measure it.
- The vent cap has an open center, so it doesn't block all the light. Never look down into it while the light is on, and shield the opening if people work above or beside it.
- Close every unused tube position with a plug, and keep the vent cap on while the light is running.
- Run the fan whenever the light is on.
- Follow your lab's rules for UV sources, for mains wiring and for running reactions unattended.

## Still open

These points aren't settled, so check them before you build or publish a result that rests on them.

- **Light source:** the wavelength, maker and model still need to be added.
- **Amber acrylic:** the 530 nm cutoff for #2422 comes from the project's notes, with no datasheet behind it yet.
- **Liner:** one 2 mm sheet or two 1 mm layers. Sizes for both are in the cut list.
- **[SolidCraft](https://solidcraft.io) files:** they match the original within 0.1 mm, but nothing printed from them has been tested. The STL files in `stl/` come from the original design.
- **Pane and post fit:** the post size was picked with printed test coupons and a real pane. The four thin panes, all cut to 164 x 194 mm, have since been fitted in the cage. A stray light check isn't recorded here yet, and neither is a check of the full-length posts in the assembled cage. The 1/4 in pane set hasn't been tried.

## Author

Neil Reiher

## Design tools and AI use

The design began with the author's hand sketches, shown in the [design history](docs/DESIGN_HISTORY.md). The original parts were modeled in Autodesk Fusion and rebuilt in [SolidCraft](https://solidcraft.io). Claude (Anthropic) was used as a tool to model the parts in that software, write the scripts in `cad/`, prepare images of the design and draft this documentation, under the author's direction. The author made the design decisions, printed the parts, tested their fit and is responsible for the content.

## Acknowledgments

Thanks to the Pitts group in the Department of Chemistry at UC Davis for the original concept and measurements, and for testing a prototype in the lab.

## License

You can use, change, share and sell what's here, as long as you give credit.

| What | License |
| --- | --- |
| Designs, CAD files, print files, cutting files, guides and pictures | [Creative Commons Attribution 4.0 International](LICENSE) (CC BY 4.0) |
| Python scripts (`.py`) in `cad/` | [BSD 3-Clause Clear](cad/LICENSE-SCRIPTS) |

To give credit, copy this line and say whether you changed anything:

> UV NMR Photochamber by Neil Reiher, https://github.com/neilreiher/uv-nmr-photochamber, licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/)

- **Patents and trademarks:** neither license gives you rights under any patent or trademark.
- **No warranty:** the files come as they are. Check the design yourself before you build or use it.
- **Other people's names and software:** product names, the software interfaces in the screenshots, and the settings and material data that Fusion and Bambu Studio store in their own files belong to their owners. These licenses don't cover them.
- **Earlier commits:** the first commits, from August 2026, contain other license files. This section replaces them.
