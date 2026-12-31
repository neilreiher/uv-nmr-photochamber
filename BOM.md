# Bill of materials

Sizes are in mm. "Thin acrylic" means 1/8 in sheet, 2.88 mm as measured. "Thick acrylic" means 1/4 in sheet, 6.35 mm nominal.

## Printed parts (PCTG)

| Part | File in `stl/` | Qty |
| --- | --- | ---: |
| Chamber body v3 | `Photochamber_Chamber_Body_v3.stl` | 1 |
| Chamber lid v3 | `Photochamber_Chamber_Lid_v3.stl` | 1 |
| Clamp collar v4 | `Photochamber_Clamp_Collar_v4.stl` | 1 |
| Tube plug | `Photochamber_NMR_Plug.stl` | 12 |
| Fan cone v3 | `Photochamber_Top_Adapter_v3_fan_cone.stl` | 1 |
| Cage base v8 | `UVShield_Cage_Base_v8_dowelscrews.stl` | 1 |
| Corner dowel v2 | `UVShield_Dowel_printed_v2_M3insert.stl` | 4 |
| Top bracket v5 | `UVShield_Top_Bracket_v5.stl` | 1 |
| Vent cap v2 | `UVShield_Top_Cap_v2_Flamm.stl` | 1 |
| Corner posts v2, thin acrylic only | `UVShield_CornerPost_FrontLeft_v2.stl`, `..._FrontRight_v2.stl`, `..._BackLeft_v2.stl`, `..._BackRight_v2.stl` | 1 each |

## Fasteners

| Item | Qty | Where it goes |
| --- | ---: | --- |
| M3 brass heat-set insert, 6 long, about 4.6 outside | 5 | One in each corner dowel, one in the clamp collar |
| M3 x 12 hex-socket screw, knurled head, 2.5 hex drive | 5 | Four hold the dowels to the base, one locks the light source |
| M4 x 40 pan-head screw | 4 | Fan screws: through the fan cone, the fan and the base |
| M4 hex nut | 4 | Fan nuts: pockets on the underside of the base |

- Plan to buy the four M4 x 40 screws and nuts separately from the fan. The fan's listing shows four screws and nuts but gives no size, so measure any that come with yours. They have to be M4 x 40 to hold the cone, the fan and the base together.
- The M3 x 12 reaches the full 8.0 depth of the dowel's pocket. If it bottoms out before it clamps, use M3 x 10, which still passes through the whole insert.
- The dowels can also be 1/2 in square hardwood cut to 213. Wooden dowels take no insert or screw.

## Sheet goods

| Item | Qty | Size |
| --- | ---: | --- |
| Amber cast acrylic, #2422 | 4 panes from one 18 x 24 in sheet. In 1/8 in sheet, all four are 164 x 194 | See [`cutlists/acrylic-cutlist.md`](cutlists/acrylic-cutlist.md), which also covers cutting by hand and laser cutting |
| White virgin PTFE sheet, skived | 1 liner | 156 x 73 from one 2 mm sheet, or two 1 mm layers |

## Fan and wiring

| Item | Qty | Notes |
| --- | ---: | --- |
| Wathai DC fan, 120 x 120 x 25, 12 V, 0.45 A, two wires | 1 | 105 x 105 mounting holes, 4.3 across. The listing gives no model number |
| Two-wire cable with a connector that fits your power adapter | 1 | Your choice. This build used a 2 x 18 AWG cable with a female DC barrel socket for a 5.5 outside plug |
| Heat-shrink sleeve, narrow | 2 | One on each wire, over its joint, so that the two joints can't short together |
| Heat-shrink sleeve, wide | 1 | Over both joints together |
| Power adapter, 12 V DC | 1 | Your choice, as long as it meets the requirements below |

### What the power adapter must meet

Connectors and adapters differ from one builder to the next, so no model is named here. Any adapter for this fan has to meet all of these:

| Requirement | Value | Why |
| --- | --- | --- |
| Output voltage | 12 V, regulated | A higher voltage can damage the fan. An unregulated adapter can put out more than its label says when the load is small |
| Output type | DC, not AC | The fan is a DC fan. Some wall adapters put out AC |
| Current rating | 0.45 A or more. 1 A leaves some room | A higher rating is fine, because the fan draws only what it needs. An adapter with a lower rating can overheat |
| Polarity | Positive to the fan's red lead, negative to its black lead | Reversed wires can damage the fan. Check with a multimeter, not by the cable's colors |
| Plug | Fits your connector | Barrel plugs that are 5.5 outside come with a 2.1 or a 2.5 center hole, and they look alike |
| Safety mark | Listed by a recognized test lab, such as UL or ETL in the US | It plugs into mains power |

If you use another fan, take the voltage and the minimum current from its label.

### The fan's figures

The seller's listing gives these figures for the fan. They weren't measured for this project:

| Speed | Airflow | Static pressure | Noise | Bearing | Leads |
| --- | --- | --- | --- | --- | --- |
| 3000 rpm | 92 CFM | 0.27 inH2O | 37 dBA | Sleeve | 20 cm, red positive and black negative, with a 2-pin XH2.54 plug |

The listing also shows a wire finger guard. It isn't in the design files and isn't used in this build.

The four M4 x 40 fan screws and their nuts are under [Fasteners](#fasteners). The [assembly guide](docs/ASSEMBLY.md#4-wire-the-fan) shows the wiring.

## Other

| Item | Qty | Notes |
| --- | ---: | --- |
| UV light source | 1 | Wavelength, maker and model to be added |
| NMR tubes, 5 outside, 7 in (178) long | up to 12 | Plug the positions you don't use |
| PCTG filament | about 1 kg | |
