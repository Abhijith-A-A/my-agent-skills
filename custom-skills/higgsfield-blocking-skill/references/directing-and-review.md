# Directing and reviewing a Blender revision

## Start at the frame the director named

Open the actual shot at the requested frame. Check the scene, view layer, active camera, camera-bound timeline marker, render crop and aspect ratio. A camera marker can change the render camera when you scrub. Ask which view showed a problem only if the screenshot or scene leaves that ambiguous.

Read the camera rig, parents, constraints, constraint influences, lens, relevant animation channels and Auto Key state before writing. A director may have moved a camera, changed a handle or placed a pose since your previous pass. Record that pose and its neighboring keys. Treat it as a framing decision. For a camera that passes through the pose, preserve both the composition at that frame and the intended direction of travel through it.

Save a named pre-edit version for a substantial change. With a live bridge, check that you are in the intended file and scene. After a timeout, read back keys, object counts and saved state before retrying. Blender may have completed the edit while the bridge was waiting.

## Find the owner of the motion

Trace the image back to the controls that produce it. Inspect the camera object's parent and constraints for travel, then the camera data for focal length, clipping and focus. A path can carry an animation on its own data. A tracking constraint can have keyed influence. A material or world node tree can own a reveal. Record the owners involved in the edit so the director can find the controls later.

On a slotted Action, look up the animated ID's assigned action slot. Within the action's layers and keyframe strips, access the channel bag for that slot, then select the F-curve by exact data path and array index. Use the legacy F-curve interface for a legacy Action when available. Two IDs can share an Action while owning different channels. Editing every channel in the shared Action can shift the camera path while trying to adjust the lens.

Change the selected keys or control points in place. Preserve neighboring interpolation and handle types. If a window needs a new motion profile, rebuild only the affected channels in that interval and join them to the surrounding motion with matching position and velocity. Preserve independent drivers, NLA tracks, visibility keys and modifiers. A partial rollback can restore one damaged curve or mesh from the pre-edit scene while retaining later work on the others.

## Retime the beat and its dependencies

Write down the old and new frame numbers for the beginning, event and end. Define one time mapping for that interval, including the shift downstream if the edit changes the shot length. Apply it to affected key times and the time coordinates of both Bézier handles. A pure shift adds the same offset to all three. A stretch scales the handle spacing as well as the key spacing. Retain values and check the tangent at each join. Process shared channels once.

Account for the camera and aim, animated optics, constraint weights, character and vehicle controllers, visibility switches, effect contacts, node animation, camera markers and final render range. Check whether a driver reads the scene frame directly or whether an NLA strip remaps action time. A baked simulation can retain the old contact frame even after its emitter keys move. Rebuild the affected cache or verify the baked motion against the new event. Keep independently timed action in its own clock when the revision changes only the camera.

For a longer opening, compare the old middle with the new middle at the calculated offset. For a tail extension, keep the earlier key times and continue from the old end pose with the outgoing velocity. Inspect the last original frame, first new frame and the next several frames for a double hold, a snap in aim or a first-frame flash.

## Measure the complaint

Sample the problem range and at least one untouched frame on each side. For final measurements, evaluate the correct scene at the sample frame and use the evaluated camera and target transforms from the dependency graph. Use analytical curve samples for rapid profiling on large scenes, then check selected frames in the evaluated scene to include constraints, parenting and drivers.

| Director's note | Measurement |
| --- | --- |
| “It stops before the opening.” | Compute distance traveled between consecutive evaluated camera positions times the effective frame rate. Also track the opening's projected width and its change between frames. A camera moving at constant world speed can feel faster or slower as the distance to the opening changes. |
| “It shakes when the car turns.” | Compare camera, aim and vehicle motion at the same times, including parent rotation. Measure the physical angle between adjacent normalized camera quaternions as `2 × acos(clamp(abs(dot(q0, q1)), 0, 1))`. Multiply by frame rate for radians per second. Inspect modifier ranges and duplicate noise if the shake is confined to the camera. |
| “The hero disappears.” | Transform the evaluated bounds to world space and project them through the evaluated camera. Track depth, normalized frame position and visible extent. Check the silhouette in the render wherever bounds touch the near plane or an occluder. |
| “The crossing looks like a cut.” | Step through the last source view, the first view with destination detail and the first frame inside. Compare the aperture's screen position, scale, motion direction, clearance and brightness. Identify the first frame that breaks continuity. |

## Verify what the viewer sees

For a missing subject, render the actual camera, then inspect an external view at the same frame. Check clipping and foreground obstructions first when the subject exists in the external view. For a visibility mismatch, inspect the object's render flag, viewport monitor and per-view-layer eye state, along with collection visibility and view-layer exclusion. Key intended on/off changes at explicit boundaries using constant interpolation. Keep rig targets available for dependency evaluation. A viewport ray cast can locate the geometry nearest the lens, but render visibility, transparency and lighting can change the final image.

Render low-cost control frames at the complaint, the event and both boundaries. Restore the original output configuration after temporary still renders. Compare the revision with the source or approved pass at matched times and framing. Then play the troublesome range at delivery speed. Stills can confirm where an effect sits, while playback establishes whether it travels inward, outward or stalls.

Hand back the editable scene and its matching clean guide. Identify the control and frame range for each revised move, the directorial anchors kept, any deliberate departures and the evidence checked. Distinguish rendered stills, real-time playback and numerical checks in the report. If the generated take diverges, compare it to the exact guide used for that take before modifying the scene.
