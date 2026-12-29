# Printing the parts

The original was printed in PCTG on a Bambu Lab P1S with a 0.4 mm nozzle and a textured PEI plate. PCTG was chosen over PLA and PETG for heat tolerance near the light source and for layer strength in the tall, thin-walled chamber.

The projects in [`3mf/`](../3mf/) already have the plates, orientation and settings below. If you use another slicer, start from the files in [`stl/`](../stl/). Some of those need turning over first, as the table shows.

## Settings used

- 0.20 mm layers, 2 walls, 15% infill, no supports, unless the table says otherwise
- Corner posts: 0.10 mm layers with a 0.25 mm first layer, 3 walls, 5 mm outer brim

| Part | Qty | How it sits on the plate | Turn the STL over? | Different settings |
| --- | ---: | --- | --- | --- |
| Chamber body | 1 | Vented floor down, rim up | No | 4 walls, gyroid infill |
| Chamber lid | 1 | Flat disc down, tube sleeves up | Yes | None |
| Clamp collar | 1 | Flat ring down, screw hole sideways | No | 3 walls |
| Tube plug | 12 | Head down | Yes | None |
| Fan cone | 1 | Flange down | No | None |
| Cage base | 1 | Top deck down, feet up | Yes | 3 walls, supports on |
| Corner dowel | 4 | Lying flat | Lay it on its side | 4 walls, 10% cubic infill |
| Top bracket | 1 | Flat top down, grooves up | No | None |
| Vent cap | 1 | Flat deck down, funnel up | Yes | None |
| Corner posts | 1 of each | Lying flat, as exported | No | See above |

No part needs a print pause. The base's M4 nuts go in from underneath after printing.

## Why the post layers matter

A corner post's flat leg gets its thickness from the layers. A first layer of 0.25 followed by 0.10 layers lands on exactly 3.85. With 0.20 layers it would come out at 3.8 or 4.0, which changes how the panes fit.

## Try the fits first

The lid, the plugs and the pane grooves are close fits. If your printer or filament is different, print one plug and a short piece of a post before the long prints.
