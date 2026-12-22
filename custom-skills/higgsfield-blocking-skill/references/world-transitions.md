# Building a continuous move between worlds

Mark three frames on the shot timeline before building the transition. On the first, the viewer can identify the source. On the second, the destination first becomes legible. On the third, the lens has crossed into it. Name a feature the viewer can track between those frames. A car-window pillar can sweep left, stadium rings can expand around the lens, or a grille tile can become a roofline. Give it a position and a direction of travel in the picture.

## Carry the camera through a change of scale

Use the same landmark in both sets as an anchor. Put each anchor's origin on the entrance, point corresponding axes along the approach, and use uniform scale for the miniature. At each handoff frame, evaluate the camera and both anchors **after** Blender has evaluated parenting, constraints and animation. For the two moving cars in the watch film, the team mapped the camera pose into the destination set using the evaluated transforms.

`destination anchor × inverse(source anchor) × source camera`

The mapped origin gives the camera location. Extract the rotation for camera orientation. The uniform scale ratio acts on offsets and travel distances. Match the lens field of view, sensor fit, shift and render framing. Choose clipping and focus distances for the geometry in each set. A near plane that allows the lens to pass a watch strap can cost depth precision across a distant street.

Render both views at the **same** time as a calibration. Overlay them and compare the entrance center, its projected width and one asymmetric landmark. A circular pendant can match perfectly while an unnoticed roll puts the audience entrance on the opposite side. Then compare the rendered motion **across** the join. Sample at least the frame before, at and after it. Match projected growth, the direction in which the landmark slides, and the rate at which the horizon tilts. Recompute the mapped pose on moving anchors across that short interval so the second camera inherits their movement as well.

## Choose how the destination becomes visible

**Through glass.** In the watch film, an early pass dissolved the entire horizon into the night car meet. The director wanted the existing exterior to remain visible around the car. Render the current view and the destination view from equivalent cameras. Render a third pass that is white where the new scene can be seen through the windows and black where the pillars, body or original exterior occlude it. Match resolution, shutter and subframe sampling. Use a linear coverage mask. Multiply it by any requested reveal ramp, then composite the destination with that weight. Scrub the window pillar and roof edge to catch fringes or a bright sill that reads as a flash.

Check the opening's **screen area** before promising an early reveal. The watch window covered about 2.7% of the picture one second before entry and 37% a quarter-second before entry. Increasing the compositing weight cannot make distant scenery legible through a few pixels. Frame the approach closer, prolong the view through the opening, or give the destination a landmark large enough to recognize.

**At a tap.** In the phone shot, the tap makes the complete street visible at full size. Keep the miniature street three-dimensional during the approach so that buildings shift against one another as the camera moves. Time the visibility change to fingertip contact. Clear the finger from the lens path and continue through the screen to street height. Inspect the frames on both sides of the tap and crossing independently. A correctly timed tap can still lead into a flat photograph.

**When the object becomes the world.** For the concert, the pendant's concentric tiers were the stadium itself. Enter along its face normal to preserve the ring shapes. Begin the descent overhead and bend into the crowd over the following arc. In the microphone reveal, the director wanted the square grille tiles to become buildings and the gaps to become streets. Keep the head turning as the first walls rise. Aim into one gap while adjoining tiles remain visible. In that scene a 1.88 mm gap represented an 8.5 m street. Choosing that correspondence supplied the scale for the second set and gave the camera a real corridor to enter. A flat city card behind a hole cannot show the walls rising past the lens.

When evaluating speed through a set change, first express neighboring camera poses in one anchor space with consistent units. World coordinates in a tabletop miniature and a street-sized set can differ by thousands of units on the same visual frame. Use the projected motion of a shared edge as a second check.

## Join renders and close loops

For a take assembled from multiple scenes or timelines, keep a map of each output frame to its source scene, camera and fractional frame. Sample both sides of a handoff with the final shutter. A camera constraint animated linearly between two remote sets smeared a watch frame even though the integer-frame poses looked correct. Match the two poses and their local velocities, then make the ownership switch discrete. Inspect neighboring frames with blur enabled. Rebuild a baked windshield image if the camera or car has moved since it was rendered.

For a moving loop, treat the hypothetical frame **after** the last as the opening frame. With nearly constant starting velocity, the last position is approximately the opening position minus its first frame-step. Match orientation and angular velocity too. Align the walk cycle, crowd sway and any moving foreground prop to that same seam. Play three repetitions and compare last-to-first displacement with the steps on either side. The scene can match in every detail and still hitch for one frame if the end duplicates the start.

## Decide which layer needs the repair

Line up the clean guide and the selected generation on one clock. Start with the first frame at which their motion diverges. If both lurch, inspect position, angle, clipping, visibility and exposure in the guide. If an approach looks smooth but the destination appears instantly, inspect its first readable frame and the aperture area leading up to it. In the concert dive, the camera lost speed fivefold in five frames before accelerating again. A single deceleration and gradual pitch change removed the apparent stop.

If only the generation jumps, identify the visual evidence available to the model. State which exterior stays visible, through which opening the new scene may first appear, and what the camera should see immediately after crossing. In the final watch batch, seven of ten takes delayed the location change as intended, while all ten retained a one-frame jump near rear-window entry. The guide devoted about 0.4 seconds to the crossing. A longer, more legible crossing is the next blocking experiment. The director's selection of take 35 confirms the chosen delivery. That proposed repair remains untested.
