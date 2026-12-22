# Phone to city in one continuous take

A performer scrolls on a sofa, taps a button, and a city appears on the phone. The camera travels from the room into the city, levels out over an avenue, and lets a coupe overtake on the left. The performer steps out after the drift. The difficult part is the five seconds between the shoulder and the street. An object a few centimeters across has to become a place large enough to drive through, with one continuous perspective and a legible change in speed.

The final guide ran 408 frames at 24 fps. In this chapter, frame 1 is time zero and times refer to that guide unless a version is named. The production used background Blender. Build-time checks measured the authored tracks, a later readback measured the saved rig curves, and rendered stills showed what reached the image. Those checks answer different questions.

## Which version did what?

| Version | Frames | Camera and reveal | Use |
| --- | ---: | --- | --- |
| v1 | 270 | Shoulder start, buildings grow out of a map, dive, overtake and drift | Tested the premise |
| v2 | 304 | Side orbit, swipes and tap. A picture of the city fills the frame and gives way to its 3D counterpart | Tested a matched plate |
| v3 | 308 | Real buildings appear at full height after contact. The camera continues from those buildings to the street | Approved core and first generation guide |
| v4 | 408 | Adds a frontal opening, driver’s door, exit, pose and final push | Final blocking and guide for five takes |
| First-prompt demonstration | 360 | Frontal opening through the complete street flight, ending before the car story | Reconstructed later from v4 for the director’s two-stage demonstration |

V2’s plate was rendered from the camera pose at frame 118.5 of that version. At the handoff, its mean absolute pixel difference from the corresponding 3D view was 0.0038 on a 0–1 scale. That solved the single-frame alignment. It also tied the illusion to one viewpoint and slowed the camera to about 0.07 m/s. The director wanted to see the buildings standing on the phone before entry. V3 made that distinction by changing the scene itself. By the first visible city frame, forward travel could already reveal parallax.

## Build two scales around one screen

Model the destination city in meters with its avenue along +Y and vertical along +Z. The production used a 186 × 288 m footprint and 38 buildings. The room, phone, person and hand were modeled together at human scale. A single collection instance enlarged them by 3,000. A 64.5 × 98.5 mm screen region then occupied 193.5 × 295.5 m, leaving a narrow margin around the city. The original human-scale collection was excluded from the view layer to avoid a second visible set.

Keep the glass in the world XY plane and tilt the room by −40° around X. The phone then appears to lean toward the viewer in the room, while the street remains square to world up for the vehicle pass. Place room waypoints in local right, forward and up coordinates. Rotate each into the tilted room’s world orientation, then multiply by the instance scale. This preserves useful measures such as “10 cm right of the screen” when world coordinates span kilometers.

Link the room light to a collection containing the instance empty. Linking the excluded source collection failed to light the giant room. Assign city surfaces, props and car to the city sun’s receivers and blockers. Test each light separately. This preserves the hand’s shadow on the device while keeping the giant hand from projecting a shadow across several city blocks.

## Build the spatial path before assigning time

The frontal arc and shoulder move used eight waypoints in room meters. The camera started at approximately (0.10, 1.00, 0.21) relative to the phone, rounded the performer’s right side, then arrived at (0.10, −0.22, 0.27) for the rush. Join neighboring positions with cubic Hermite segments. At an interior waypoint, use the direction from the preceding point to the following point as its tangent. Carry the last tangent into the first handle of the dive.

The dive used a cubic Bézier ending at (1.2, −80, 1.2) in city meters. Put its second handle directly behind the endpoint along the avenue so the arrival tangent is horizontal and forward. A localized height adjustment lifted the approach by up to 10 m about 70 m before landing, clearing roofs without lifting the landing itself. A short first handle had produced a 73.7°/s turn in an earlier pass. The builders scored 81 combinations of launch direction, first-handle length and approach length by peak turn rate. Readback showed a peak of 32.9°/s near frame 168, easing to 24°/s at 200, 10°/s at 210 and about zero as the rig leveled at 220. Check the closest façade in the actual render even when every collision test passes.

Tabulate cumulative distance over dense samples of the finished path. Animate distance along this table independently of the geometric control points. Between the shoulder waypoints, use a Hermite distance curve over time, specifying its slope in distance per frame. The chosen speeds at frames 51, 68, 85, 100 and 128 were 0.42, 0.44, 0.42, 0.30 and 0.26 m/s in room units. Convert to world units before combining them with street speeds.

For the dive, let `D` be remaining world-space path length, `V` the 15 m/s street cruise and `τ` a time constant. Integrate `dD/dt = −g(t) × (D/τ + V)`. Choose the initial gain to match the incoming room speed after scaling. Ease the gain to one over the first 20 frames with a quintic smootherstep. Solve for the time constant so the remaining distance reaches zero at the desired landing frame. Here the approach was about 1,195 m and the solution was 0.784 s. The proportional term makes the far part fast enough to read as a rush, while the constant term carries the camera into the street. Readback gave 15.55 m/s at frame 220, 15.09 at 221 and 15.00 by 230.

| Final frames | Visible beat | What to inspect |
| --- | --- | --- |
| 1–51 | Frontal arc into profile | 30 mm lens. The new opening peaked at 50.1°/s around frame 31. |
| 51–128 | Profile to shoulder, thumb swipes and tap | Aim transfers from upper body to screen. The performer’s head clears the moving lens. |
| 128–220 | Rush, dive and level-out | Height drops through about 222 m at frame 160, 51 m at 180, 7 m at 200 and 1.2 m at 220. |
| 220–299 | Low FPV, overtake and drift onset | Road markings convey 15 m/s cruise. Car draws level on the left around frame 258. |
| 299–358 | Brake, car stops, door opens | The stop marker is 329, when saved car motion still measures about 0.3 m/s. Camera settles to a slow creep around 340. |
| 358–408 | Exit completes, camera eases toward the standing figure | Pose marker 383. The figure and car should both read on the final frame. |

## Author the gaze, horizon and optical changes

Start with the upper torso as aim point. Blend toward the tap zone over frames 64–106. During the dive, blend from that zone to a landmark 30 m ahead of the landing position. Weight this transition by the logarithm of the remaining path length, so attention moves smoothly across the change of apparent scale. On the street, let the car draw level on frame 258 before transferring aim toward it. Car-center weights were keyed at zero on frame 264, 0.85 on 292 and one from 324, before smoothing. The late aim handoff lets the car overtake a forward-looking camera. At the end, ease toward a point beside the standing figure so the car stays in the composition.

Smooth the target track separately from camera position. The production used a Gaussian width of 2.5 frames. To build the viewing basis, normalize the vector from camera to target, blend tilted room up to city up over frames 136–200, and project this up vector into the plane perpendicular to the viewing direction. Apply the intentional bank around the viewing axis. Convert the resulting orientation matrix to Euler angles with the prior frame’s angles as the compatibility reference. This keeps a horizon change from becoming a sudden half-turn.

The dive bank followed a single sine-squared pulse peaking at −20°. Street bank responded to lateral acceleration. Reducing its gain, clamping it to ±8° and increasing smoothing lowered an early roll-rate peak from 99.9 to 26.2°/s. If the street rocks, inspect the derivative of bank as well as the total angle.

| Control | Contents in the final file | Editing use |
| --- | --- | --- |
| Camera rig empty | World position and XYZ orientation. Reduced Bézier tracks with free handles | Change travel, aim and bank here. Keys were fitted from dense samples within 0.02 world units and 0.0012 rad per respective channel. |
| Child camera object | Local rotation with range-limited noise | Fade room motion away before introducing FPV motion. The two sections used different frequencies and roll strengths. |
| Camera data | Lens 30 mm initially, 45 mm at frames 124–142, 16 mm by 194, 20 mm at 408 | The wide lens arrives during the dive. Near clip was keyed every three frames from camera height, clamped within 0.25–120 world units. Recheck clearance when changing scale. |
| City, hand and page | Stepped scale on city root, two thumb rotation axes and a material Mapping channel | Adjust contact, pressed highlight, city visibility and scroll as one event. |
| Car and exit figure | Separate path, yaw, body pitch/roll, steering, wheel spin, door hinge, local exit and rise | The car’s stopping place determines where the door opens and where the camera finds the performer. |

## Coordinate contact and performance

Two seven-frame swipes start at frames 76 and 92. During contact, drive page speed from fingertip speed. After release, decay that speed each frame. The page traveled about 68.5 mm. Place the button where the rotating fingertip lands. Early independent placement made it miss. The thumb taps on frame 118 and clears the camera axis toward screen-right over the next 18 frames.

The final scene uses constant interpolation to switch the city root from negligible scale to full scale at 120.5. The rendered frame at 120 has a blank screen and 121 has the complete city. This is a short reaction after contact. Check consecutive rendered frames with the chosen shutter settings, since a half-frame key alone does not establish what a motion-blurred export will show.

The coupe travels at 25 m/s against a 15 m/s camera, with about 2.5 m between their centers at the pass. The coupe feints 8° away at frame 264, cuts across the advancing camera and slides forward as its body yaws through 45° at 286 and 101° at 302. It overshoots to 122° at 317 and settles near 115° at 331. Steering and wheel spin follow the difference between body heading and travel direction. The 41-frame camera brake was solved backward from its desired position behind the stopped car, with a raised-cosine speed change down to 0.09 m/s. Camera creep allows an uninterrupted ending.

Parent the exit figure to the car. Move its root along a short quadratic path through the seat, doorway and standing mark. Tie its height and seat offset to progress along that path so it unfolds while clearing the door. Aim its final pose toward the final camera position. The first composition put the figure only 2.33 m from the camera. Backing out to about 3.15 m at a height of 0.8 m gave the pose more room and reduced the peak push-in speed from 1.66 to about 1.22 m/s.

## Preserve a core and verify the delivery

The director asked to extend v3 at both ends. V4 added 50 frames before and 50 after its original 308 frames. Its new head inherited the path tangent and travel rate at the old start. Its new tail continued the old creep before easing toward the final pose. Camera, aim, car and thumb arrays matched the original samples exactly at the shifted times. There was still a measured 0.444 to 0.421 m/s speed change across the head join. The new door action also starts 18 frames before the old end. Noise phase was offset with the edit but its continuity was never measured. An unchanged base track is a narrower claim than identical rendered images.

For the separate first-prompt demonstration, the car and exit were removed from the final setup. The camera tracked within 2.6 cm of v4 up through landing, with rotation within 0.02° through frame 200 and within 1.5° over the final 20 frames of that approach. After landing it continued straight down the avenue. The two delivered scenes were reopened and checked against stills from their corresponding 15- and 17-second guide exports.

## What transferred to generation

In the five final takes the tap, city appearance, overtake and broadside stop remained close to the guide. Thirty parked-car boxes also became actual parked cars, despite a cleaned location plate. Two takes had a clean button. Three showed pseudo-text. The city had depth but stayed inside the screen rather than visibly rising above the glass. The director chose T1 for the split-screen. T2 scored better on button and roof fidelity.

A separate v3 discrepancy originated in the written handoff. Its camera starts in profile, but its prompt described a start behind the performer. The generated profile was consistent with the guide. In a later single comparison using the v4 prompt and the same five stills but omitting the motion clip, the orbit ran the other way, a flat aerial image appeared before contact, and the car passed around 8.8–9.0 s instead of 10.9 s. These observations came from paired frame sheets, detailed stills and file inspection. Playback at speed and listening were not part of the original review.

For the full measurements, channel inventory and version history, read the [original phone project record](../production-notes/phone-city-previs-lessons.md).
