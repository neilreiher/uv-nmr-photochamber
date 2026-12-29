# Assembly guide

"Front" is the side with the removable pane. Left and right are as you see them facing the front.

**Tools:** soldering iron with an M3 insert tip, 2.5 mm hex key, screwdriver for the M4 screws, calipers, deburring tool, wire stripper, heat gun, multimeter.

**Before you start:** print the parts ([`PRINTING.md`](PRINTING.md)), and cut and deburr the panes and the liner ([cut list](../cutlists/acrylic-cutlist.md)). If you haven't picked a corner post size yet, start with the [fit coupons](FIT_COUPONS.md).

![Exploded view of the photochamber](../images/assembly-exploded.png)

*The hardware, the liner and the light source aren't shown.*

## 1. Set the heat-set inserts

Press one M3 insert into the pocket in the end of each corner dowel, and one into the side hole of the clamp collar. Keep them straight and flush, and let them cool before you thread anything in.

## 2. Prepare the cage base

1. Turn the base upside down and press an M4 nut into each of the four hexagonal pockets around the center opening. The screws pull the nuts tight later. A piece of tape holds a loose one.
2. Stand a dowel in each corner socket with its insert end down.
3. Drive an M3 x 12 screw up through the base into each dowel until it's snug. If a screw stops before the dowel is tight, use M3 x 10.

It's easiest to do this now, while the base is empty and can be tipped over.

Skip the screws if you use wooden dowels.

![Underside of the cage base](../images/fusion/part-06-cage-base-v8-underside.jpg)

*The base from below. One of the four nut pockets shows near the bottom of the picture.*

## 3. Mount the fan and the cone

1. Set the fan on the base, blowing upward, and lead its two wires down through the slot at the front of the deck.
2. Set the fan cone on the fan with its flange down.
3. Pass the four M4 x 40 fan screws through the cone, the fan and the base into the nuts. Tighten them a little at a time, in a cross pattern.

## 4. Wire the fan

The fan runs from a 12 V DC power adapter, through a short cable joined to its two leads. Connectors and adapters differ from one builder to the next. The pictures show this build's cable, which ends in a DC barrel socket. Choose an adapter that meets [the requirements in the parts list](../BOM.md#what-the-power-adapter-must-meet).

The two joints sit under the base, in the space between the fan ring and the outer wall. Do this now, while the base is easy to turn over, and keep the adapter unplugged except for the test in item 3.

1. Cut the small 2-pin plug off the fan's leads. Strip about 15 mm from both leads.
2. Trim the cable's outer jacket back, and strip about 15 mm from its two wires.
3. Find the cable's positive wire. Connect the adapter to the cable, keep the bare ends apart, and test them with a multimeter. The reading should be about 12 V DC. Then unplug the adapter again. Cable colors vary, so don't rely on them.
4. Slide the heat-shrink sleeves on before you join anything: a narrow one on each of the fan's leads, and the wide one over both leads.
5. Join the fan's red lead to the cable's positive wire, and the black lead to the negative wire. Cross each pair of bare ends, then wrap each end tightly around the other wire, so the joint stays slim and in line.
6. Slide a narrow sleeve over each joint and shrink it, so that no bare wire shows. This build has one on each wire, so that the two joints can't short together. Then shrink the wide sleeve over both.
7. Lead the cable out under one of the arches in the base's outer wall.

In this build the red lead went to the cable's white wire, and the black lead to its black wire.

**Check before you connect power:**

- **Voltage:** the fan in the parts list needs 12 V DC. If you use another fan, match the adapter to its label.
- **Polarity:** the fan's red lead goes to the wire that tested positive.
- **Shorts:** with the adapter unplugged, make sure that the two joints can't touch each other.

![Wiring diagram: the fan's red and black leads joined to the cable, with a sleeve on each joint and one over both](../images/wiring/fan-wiring.svg)

| The barrel socket | The cable, stripped |
| --- | --- |
| ![The barrel socket, seen from the end](../images/wiring/fan-1-barrel-socket.jpg) | ![The cable's two wires with the ends stripped](../images/wiring/fan-2-cable-stripped.jpg) |

| A fan lead, stripped | The two joints |
| --- | --- |
| ![A fan lead with its end stripped](../images/wiring/fan-3-lead-stripped.jpg) | ![The two joints under the base, before the sleeves](../images/wiring/fan-4-joint.jpg) |

*The last picture shows the joints from below, before any sleeve covers them.*

## 5. Build the chamber

1. Push the chamber body into the ring on top of the cone, vented floor down.
2. Curl the PTFE liner and lower it into the groove in the chamber floor. The seam should close without overlapping. If it overlaps, trim it a little.

## 6. Fit the lid and the light source

1. Lower the lid onto the chamber. The small key under the lid drops into the notch in the chamber's rim, and the top edge of the liner enters the groove in the lid.
2. Put the clamp collar over the center of the lid.
3. Lower the light source through the collar and the center hole until the emitter is level with the samples.
4. Tighten the collar's M3 x 12 screw by hand. Stop as soon as the light source no longer slides.

![The fan, cone, chamber, lid and collar in place, with the panes hidden](../images/fusion/assembly-2-panes-hidden.jpg)

## 7. Install the fixed panes

1. Slide the back pane down into the rear groove.
2. Slide the two side panes into the side grooves.
3. **Thin acrylic only:** put in the four corner posts, on the outer side of the panes. Read each post's label first, because it's hidden once the post is in. The arrow points up, and the thinner leg of a front post, marked by the clipped corners, faces the front pane.

![Where each corner post goes](../images/corner_posts_v2_labels.png)

## 8. Close the cage

1. Lower the top bracket onto the dowels with its open side at the front. Guide the top edges of the back and side panes into its grooves as it goes down.
2. Slide the front pane down through the open side of the bracket into the front groove. It should lift out by hand.
3. Set the vent cap on top, with its funnel pointing down into the cage.

## 9. Load it

1. Take off the vent cap first, because its skirt covers the top of the front pane. Then lift out the front pane.
2. Put the tubes in through the holes in the lid. Close every empty position with a plug. Full-length tubes stick up through the opening in the vent cap.
3. Put back the front pane and the vent cap, start the fan, and then switch on the light source.

Switch the light source off before you open the cage again.

## Check your build

- The front pane lifts out by hand and doesn't rattle.
- You can't see a gap at any corner when you look at the cage from outside.
- The fan turns freely and pushes air up through the chamber.
- Every tube reaches the same depth.
