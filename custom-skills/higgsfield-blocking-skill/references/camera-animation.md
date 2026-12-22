# Animating the previs camera in Blender

Choose the rig by the next note the director is likely to give. “Take the same path, only faster” calls for an editable path and a timing control. “Hold this composition while the car drifts under us” calls for separate position and heading controls. Set the render aspect, effective frame rate and lens before solving distances. Do the first pass with camera shake disabled so you can read the path.

## Give each move a control

| Intended change | Where to put the keys | What to watch in camera view |
| --- | --- | --- |
| Dolly through a corridor | Distance along an editable rail | Doorframes pass the lens and figures in successive rows overtake each other. |
| Orbit a moving subject | Rotation of a pivot that follows the subject’s position | The subject can turn within the frame while the camera completes its own arc. |
| Ride with a vehicle | Camera rig in vehicle or cabin space | The interior keeps a stable scale while the view through the windows moves. |
| Follow a runner around a corner | Camera and runner progress on a shared route, plus an independent aim target | The runner remains visible through the change of direction. |
| Change focal length on a cue | Lens on the camera data block | The framing tightens on the intended event, with the chosen camera position preserved. |
| Transfer from a centimetre-scale prop to a full-size world | A camera in each coordinate system, aligned at the handoff | The prop rim stays in place and incoming detail expands at the same rate. |

For a new rig, name the route, travel control, aim target and render camera by role. Keep the child camera free for local framing offsets. In an existing file, first look for animated parents, constraints, drivers, camera-marker bindings and focal-length keys. A camera with no location keys can still travel the length of the set.

## Build an editable rail

1. Draw the Bézier curve through the required approach, crossing and exit. Leave enough straight travel at an opening for the lens to clear the rim. Test a few camera positions before adding speed changes.
2. Add a Follow Path constraint to a travel Empty. Enable Fixed Position and animate Offset Factor. For the usual forward-facing rig, leave Follow Curve off and give aim to a separate control. Start with the Empty’s local location at zero. Its location acts as an offset from the constrained path. Writing a world position into that field can send the camera far outside the set.
3. Parent the camera to the travel Empty and track an aim Empty, using camera forward −Z and local up Y. Put the aim point farther along the path for a rail that looks ahead, or animate it between landmarks for a reveal. Finish with a distinct aim point past the end of the rail if camera and look-ahead would otherwise coincide.
4. Change travel on the constraint’s Offset Factor curve and framing on the aim or child camera. For a physical push-in, move the camera. For an optical punch timed to a glance or impact, key the camera data’s Lens field. When combining the two, inspect the background as well as the subject.

A linear Offset Factor is a convenient first pass. If screen speed surges between control points, sample positions at successive parameter values, accumulate the distances between them, then invert that table to find the parameter for a desired distance along the route. This decouples the route’s shape from its timing. For a rail attached to a moving vehicle, evaluate distance in vehicle space when the requested speed is relative to the cabin.

## Orbit, chase and overhead views

**Orbit.** Put an Empty at the subject’s center and offset its child camera by the desired radius and height. Aim at the face, chest or product feature that should retain screen position. Rotate the Empty around its vertical axis. For a full turn, key a continuous Euler angle such as 0° to 360° with linear interpolation for uniform angular speed. A start and end quaternion representing the same orientation does not specify a turn. For a moving car, Copy Location on the pivot follows the chassis without inheriting its steering yaw.

**Chase.** Sample the subject’s evaluated track. Build a trailing position from a smoothed direction of travel and aim a little ahead. Give heading its own response time. A camera rigidly attached ten metres behind a fast-turning car swings sideways when the car yaws. When following two cars, place the camera behind the trailing car, then frame the leading one as well. For a runner doubling back past the camera, blend the aim toward a point down the corridor before the close pass. Tracking the runner through the moment they pass the lens can turn a small sidestep into a whip.

**Ride and POV.** Parent a cabin camera to the body when it should inherit body pitch and roll. Give a head turn or glance its own local pivot. To slow the interior beat, ease the camera’s motion relative to the cabin and let roadside detail continue crossing the glass. For a directly overhead follow, fix an explicit screen-right or screen-up direction. Looking straight down leaves heading ambiguous if the orientation is built only from view direction and world up.

## Shape time across the move

Plot distance traveled against frame. The slope is speed. Closely spaced keys can produce a pause if their handles flatten, while widely spaced linear segments can change velocity abruptly at the join. Use a few meaningful keys and shape the handles. At an interior pass-through key, a useful starting slope for each position channel is the difference between the neighboring values divided by the time between those neighbors. Align the incoming and outgoing handles to that slope, then check clearance and framing.

Treat a pose keyed by the director as a waypoint. Read the actual frame, transform and lens. Pass through that pose at the intended velocity. To repair a short window, also record the positions and orientations one or two frames outside each boundary. Match position and incoming and outgoing velocity at the joins. Preserve the boundary handles facing the approved footage. Compare the rendered frames just outside the edit after baking because a new Bézier key can change the preceding segment.

For a speed ramp that affects a whole event, define one positive playback-rate curve and integrate it to obtain source time. Sample the camera, performer, thrown prop and visibility events from that clock. If the music requires impact on a particular frame, tune the integral to reach the source impact at that frame. Give a performer a separate clock only when the brief calls for movement independent of the slowed world.

## Carry a macro approach through a change of scale

A constant world speed can feel like violent acceleration close to a small target. On an axial approach at fixed focal length, approximate apparent expansion by **closing speed divided by remaining distance**. For a point moving from four metres away to two, and then from two to one, apparent size roughly doubles on each interval. Give those intervals similar durations for a steady visual push. Measure projected width directly when the target rotates or the focal length changes.

For a pendant that opens into a stadium, use the same arena geometry for the miniature and full-size view. Approach along the pendant’s face normal so its rings already read as seating. At the switch, take the outgoing camera relative to the animated source anchor and apply that relative pose to the matching destination anchor. Apply the scale change to translation and preserve a normalized rotation. Match lens, aspect, optical center and the apparent growth of a landmark across adjacent frames. Set clip planes for each local scale, then inspect the actual crossing for missing surfaces or depth flicker.

To leave the overhead view in one arc, control **radius, elevation and azimuth** independently around the arena center. Carry the incoming radial speed into one deceleration toward the established fly-through speed. Hold overhead until the rings read. Ramp the tilt rate gradually and spread the turn over the descent. Near vertical, choose screen-right from the arena layout and construct the up direction perpendicular to it and the viewing axis. On an existing Track To rig, bake the evaluated orientation onto a separate rotation control across the pole, then transfer aim ownership with matching orientations and turn rates at both ends. Use a consistent quaternion hemisphere across samples, or unwrap successive Euler angles. Check the subframes at any constraint switch. Rejoin the old path with matching velocity and aim rate. In the concert shot, this corrected a fivefold drop in speed over five frames and removed a 17° bank. Those measurements describe that revision.

## Add texture and leave the rig editable

Check a clean playback first. If handheld is requested, add slow drift on a separate control and a smaller, faster layer where the operator would react. Reduce translation on close-ups, vary the phase by axis and taper noise before precision handoffs. If the camera shakes unexpectedly, inspect its parent and aim target and count the active noise modifiers. Rebuilding a rig can accidentally add the same layer twice.

For the handoff, identify which control owns travel, look direction, orbit, lens and any baked window. When accessing layered actions in newer Blender versions, select the action slot for the intended owner, then its data path and array index. A retime can move the object while leaving the lens, constraint influence or a camera marker at its old cue. Reopen the scene and scrub from the render camera across the hardest join.
