# Assembly guide

"Front" is the side with the removable pane. Left and right are as you see them facing the front.

**Tools:** soldering iron with an M3 insert tip, 2.5 mm hex key, screwdriver for the M4 screws, calipers, deburring tool, wire stripper, heat gun, multimeter.

**Before you start:** print the parts ([`PRINTING.md`](PRINTING.md)), and cut and deburr the panes and the liner ([cut list](../cutlists/acrylic-cutlist.md)). If you haven't picked a corner post size yet, start with the [fit coupons](FIT_COUPONS.md).

**How to read the drawings:** blue is the part you're adding, and gray is what's already there. A check mark shows the right way and a cross shows the wrong way. The shapes come from the CAD files. The fan's blades, the wiring, the tools and the light source are simplified, so yours may look different.

## All the steps

![The nine steps in order, from the inserts to a loaded chamber](../images/assembly/overview.svg)

[1. Inserts](#1-set-the-heat-set-inserts) · [2. Cage base](#2-prepare-the-cage-base) · [3. Fan and cone](#3-mount-the-fan-and-the-cone) · [4. Fan wiring](#4-wire-the-fan) · [5. Chamber](#5-build-the-chamber) · [6. Lid and light](#6-fit-the-lid-and-the-light-source) · [7. Fixed panes](#7-install-the-fixed-panes) · [8. Close the cage](#8-close-the-cage) · [9. Load it](#9-load-it) · [Check your build](#check-your-build)

## The parts

![Exploded view of the photochamber with numbered parts](../images/assembly/exploded.svg)

| | | |
| --- | --- | --- |
| **1** Cage base | **6** PTFE liner | **11** Side panes (2) |
| **2** Corner dowels (4) | **7** Lid | **12** Corner posts (4), thin acrylic only |
| **3** Fan, 120 mm | **8** Clamp collar | **13** Top bracket |
| **4** Fan cone | **9** Tube plugs (12) | **14** Front pane, removable |
| **5** Chamber body | **10** Back pane | **15** Vent cap |

*The screws, nuts, inserts, wiring and light source aren't shown. [`BOM.md`](../BOM.md) lists everything.*

## 1. Set the heat-set inserts

![You need: 4 dowels; 1 clamp collar; 5 M3 inserts; soldering iron with insert tip](../images/assembly/1-need.svg)

Keep the inserts straight and flush, and let them cool before you thread anything in.

1. Press one insert into the pocket in the end of each corner dowel. Only one end has a pocket.

   ![Pressing an insert into the end of a corner dowel](../images/assembly/1-1-dowel-insert.svg)

2. Press one insert into the side hole of the clamp collar.

   ![Pressing an insert into the side hole of the clamp collar](../images/assembly/1-2-collar-insert.svg)

![The parts after section 1](../images/assembly/1-done.svg)

## 2. Prepare the cage base

![You need: 1 cage base; 4 dowels; 4 M4 nuts; 4 M3 x 12 screws; 2.5 mm hex key; tape, if a nut is loose](../images/assembly/2-need.svg)

It's easiest to do this now, while the base is empty and can be tipped over.

1. Turn the base upside down and press an M4 nut into each of the four hexagonal pockets around the center opening. The screws pull the nuts tight later. A piece of tape holds a loose one.

   ![Base upside down, with an M4 nut going into each of the four pockets](../images/assembly/2-1-nuts.svg)

2. Turn the base the right way up and stand a dowel in each corner socket with its insert end down.

   ![Four dowels going down into the corner sockets with the insert end down](../images/assembly/2-2-dowels.svg)

3. Drive an M3 x 12 screw up through the base into each dowel until it's snug. If a screw stops before the dowel is tight, use M3 x 10. Skip the screws if you use wooden dowels.

   ![Screws going up through the base into the dowels, and a section of one finished joint](../images/assembly/2-3-screws.svg)

![The build after section 2](../images/assembly/2-done.svg)

## 3. Mount the fan and the cone

![You need: 1 fan, 120 mm; 1 fan cone; 4 M4 x 40 screws; screwdriver](../images/assembly/3-need.svg)

1. Set the fan on the base, blowing upward, and lead its two wires down through the slot at the front of the deck. Many fans have an arrow on the frame that shows which way the air goes.

   ![The fan going onto the base, blowing upward, with its wires through the slot at the front](../images/assembly/3-1-fan.svg)

2. Set the fan cone on the fan with its flange down.

   ![The fan cone going onto the fan with its wide flange down](../images/assembly/3-2-cone.svg)

3. Pass the four M4 x 40 fan screws through the cone, the fan and the base into the nuts. Tighten them a little at a time, in a cross pattern.

   ![Four M4 x 40 screws going down through the cone, the fan and the base into the nuts](../images/assembly/3-3-screws.svg)

![The build after section 3](../images/assembly/3-done.svg)

## 4. Wire the fan

![You need: 1 cable to fit your adapter; 2 narrow sleeves; 1 wide sleeve; 1 adapter, 12 V DC; wire stripper; multimeter; heat gun](../images/assembly/4-need.svg)

The fan runs from a 12 V DC power adapter, through a short cable joined to its two leads. Connectors and adapters differ from one builder to the next. The drawings show this build's cable, which ends in a DC barrel socket. Choose an adapter that meets [the requirements in the parts list](../BOM.md#what-the-power-adapter-must-meet).

The two joints sit under the base, in the space between the fan ring and the outer wall. Do this now, while the base is easy to turn over, and **keep the adapter unplugged except for the test in item 3.**

1. Cut the small 2-pin plug off the fan's leads. Strip about 15 mm from both leads.

   ![The plug cut off the fan's leads, and both leads stripped](../images/assembly/4-1-fan-leads.svg)

2. Trim the cable's outer jacket back, and strip about 15 mm from its two wires.

   ![The cable's outer jacket trimmed back and its two wires stripped](../images/assembly/4-2-cable.svg)

3. Find the cable's positive wire. Connect the adapter to the cable, keep the bare ends apart, and test them with a multimeter set to DC volts. The reading should be about 12 V. A minus sign means that the red probe is on the negative wire. Then **unplug the adapter again**. Cable colors vary, so don't rely on them.

   ![Testing which cable wire is positive with a multimeter](../images/assembly/4-3-test.svg)

4. Slide the heat-shrink sleeves on before you join anything: the wide one over both of the fan's leads, and then a narrow one on each lead.

   ![Sleeves go onto the leads before the wires are joined](../images/assembly/4-4-sleeves.svg)

5. Join the fan's red lead to the cable's positive wire, and the black lead to the negative wire. Cross each pair of bare ends, then wrap each end tightly around the other wire, so the joint stays slim and in line.

   ![Joining two bare ends in line](../images/assembly/4-5-join.svg)

6. Slide a narrow sleeve over each joint and shrink it, so that no bare wire shows. This build has one on each wire, so that the two joints can't short together. Then shrink the wide sleeve over both.

   ![Covering the joints: narrow sleeves first, then the wide one](../images/assembly/4-6-cover.svg)

7. Lead the cable out under one of the arches in the base's outer wall. The drawing shows the base upside down.

   ![The base from below, with the joints between the fan ring and the outer wall and the cable leaving under the front arch](../images/assembly/4-7-route.svg)

This is the finished wiring. In this build the red lead went to the cable's white wire, and the black lead to its black wire.

![The finished wiring](../images/wiring/fan-wiring.svg)

**Check before you connect power:**

- **Voltage:** the fan in the parts list needs 12 V DC. If you use another fan, match the adapter to its label.
- **Polarity:** the fan's red lead goes to the wire that tested positive.
- **Shorts:** with the adapter unplugged, make sure that the two joints can't touch each other.

![The build after section 4](../images/assembly/4-done.svg)

## 5. Build the chamber

![You need: 1 chamber body; 1 PTFE liner, 156 x 73 x 2 mm](../images/assembly/5-need.svg)

The liner can also be two 1 mm layers, as the [cut list](../cutlists/acrylic-cutlist.md) says.

1. Push the chamber body into the ring on top of the cone, vented floor down.

   ![The chamber body going into the ring on top of the fan cone](../images/assembly/5-1-body.svg)

2. Curl the PTFE liner and lower it into the groove in the chamber floor. The seam should close without overlapping. If it overlaps, trim it a little.

   ![The liner, curled into a tube, going down into the groove in the chamber floor](../images/assembly/5-2-liner.svg)

![The build after section 5](../images/assembly/5-done.svg)

## 6. Fit the lid and the light source

![You need: 1 lid; 1 clamp collar; 1 light source; 1 M3 x 12 screw](../images/assembly/6-need.svg)

1. Lower the lid onto the chamber. The small key under the lid drops into the notch in the chamber's rim, and the top edge of the liner enters the groove in the lid.

   ![The lid going onto the chamber, with its key into the notch](../images/assembly/6-1-lid.svg)

2. Put the clamp collar over the center of the lid. Turn it so that its screw hole points between two tube holes.

   ![The clamp collar going over the hole in the middle of the lid](../images/assembly/6-2-collar.svg)

3. Lower the light source through the collar and the center hole until the emitter is level with the samples. The tubes in this drawing only show where the samples will be. They go in later.

   ![The light source lowered through the collar and the lid until its emitter is level with the samples](../images/assembly/6-3-light.svg)

4. Tighten the collar's M3 x 12 screw by hand. Stop as soon as the light source no longer slides.

   ![The collar screw, tightened by hand](../images/assembly/6-4-screw.svg)

![The build after section 6](../images/assembly/6-done.svg)

## 7. Install the fixed panes

![You need: 1 back pane, 164 x 194; 2 side panes, 164 x 194; 4 corner posts, thin panes only](../images/assembly/7-need.svg)

These are the sizes for 1/8 in acrylic. The [cut list](../cutlists/acrylic-cutlist.md) also has the sizes for 1/4 in acrylic, which needs no corner posts.

1. Slide the back pane down into the rear groove.

   ![The back pane sliding down into the groove at the back](../images/assembly/7-1-back.svg)

2. Slide the two side panes into the side grooves.

   ![The two side panes sliding down into the side grooves](../images/assembly/7-2-sides.svg)

3. **Thin acrylic only:** put in the four corner posts, on the outer side of the panes.

   ![The four corner posts going down on the outer side of the panes](../images/assembly/7-3-posts.svg)

   Read each post's label first, because it's hidden once the post is in. This is where each one goes:

   ![Where each corner post goes, seen from above](../images/assembly/7-4-plan.svg)

   The arrow points up, and the thinner leg of a front post, marked by the clipped corners, faces the front pane. These are the views from inside the cage:

   ![Reading a post before it goes in](../images/assembly/7-5-label.svg)

4. **Thin acrylic only:** push both side panes forward until they touch the front posts. That keeps the front pane from shifting sideways.

   ![Pushing both side panes forward until they touch the front posts](../images/assembly/7-6-forward.svg)

![The build after section 7](../images/assembly/7-done.svg)

## 8. Close the cage

![You need: 1 top bracket; 1 front pane, 164 x 194; 1 vent cap](../images/assembly/8-need.svg)

1. Lower the top bracket onto the dowels with its open side at the front. Guide the top edges of the back and side panes into its grooves as it goes down.

   ![The top bracket going down onto the dowels, with its open side at the front](../images/assembly/8-1-bracket.svg)

2. Slide the front pane down through the open side of the bracket into the front groove. It should lift out by hand.

   ![The front pane sliding down through the open side of the bracket](../images/assembly/8-2-front-pane.svg)

3. Set the vent cap on top, with its funnel pointing down into the cage.

   ![The vent cap going on top with its funnel pointing down](../images/assembly/8-3-vent-cap.svg)

![The build after section 8](../images/assembly/8-done.svg)

## 9. Load it

![You need: NMR tubes, 5 mm, up to 12; plugs, one for each empty hole](../images/assembly/9-need.svg)

1. Take off the vent cap first, because its skirt covers the top of the front pane. Then lift out the front pane.

   ![Opening the cage: vent cap off first, then the front pane out](../images/assembly/9-1-open.svg)

2. Put the tubes in through the holes in the lid. Close every empty position with a plug.

   ![Tubes going into the lid, and plugs closing every empty hole](../images/assembly/9-2-tubes.svg)

3. Put back the front pane and the vent cap, start the fan, and then switch on the light source. Full-length tubes stick up through the opening in the vent cap.

   ![Closing the cage and switching on](../images/assembly/9-3-close.svg)

**Switch the light source off before you open the cage again.**

![Before you open the cage again: light off first](../images/assembly/9-4-light-off.svg)

![The build after section 9](../images/assembly/9-done.svg)

## Check your build

- The front pane lifts out by hand and doesn't rattle.

  ![Check: the front pane lifts out by hand and does not rattle](../images/assembly/check-1-front-pane.svg)

- You can't see a gap at any corner when you look at the cage from outside.

  ![Check: no gap at the corners](../images/assembly/check-2-corners.svg)

- The fan turns freely and pushes air up through the chamber.

  ![Check: the fan pushes air up through the chamber](../images/assembly/check-3-air.svg)

- Every tube reaches the same depth.

  ![Check: every tube reaches the same depth](../images/assembly/check-4-depth.svg)
