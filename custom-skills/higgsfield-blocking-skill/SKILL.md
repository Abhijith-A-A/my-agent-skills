---
name: higgsfield-blocking-skill
description: Build and revise Blender previs for AI video generation, including editable camera rigs, keyframe timing, object-to-world transitions and shot verification. Use when a director wants an editable greybox, animatic, or motion-reference clip to control camera movement, staging, timing, transitions, or a loop in a generated shot.
---

# Higgsfield Blocking Skill

Build a guide that someone can watch once and describe in the right order. A viewer should see where the camera goes, what draws it there, and what changes when it arrives. Give the video model an uncluttered frame and enough geometry to reproduce that experience.

## Choose the working reference

Use this page from brief to handoff. Open the relevant technical chapter when building or diagnosing the shot.

| Task at hand | Technical chapter |
| --- | --- |
| Translate a reference clip into a camera brief, place action around the move and measure landmark timing. | [Reference matching and staging](references/reference-and-staging.md) |
| Set up a rail, orbit, follow rig or baked camera. Shape speed, aim and roll. | [Camera animation](references/camera-animation.md) |
| Pass through a lens, screen, window or pendant. Hide a change of set or close a loop. | [World transitions](references/world-transitions.md) |
| Prepare the approved blocking, write time windows, split a long guide or review generated takes. | [Generation handoff](references/generation-handoff.md) |
| Repair a director’s hand-keyed section, retime a scene, diagnose visibility or compare renders. | [Directing and review](references/directing-and-review.md) |

For an end-to-end example, choose the closest production. Each chapter traces the director’s notes, Blender work, revisions and generation results. Technical values in those chapters belong to their respective shots.

| Production | Read for |
| --- | --- |
| [Watch and car chase](references/watch-previs-lessons.md) | Overlapping paths and influence controls, a hand-placed camera pose, a moving-cabin lock and a windshield reveal. |
| [Phone city transition](references/phone-city-previs-lessons.md) | An over-the-shoulder orbit, a thumb-triggered 3D reveal, a horizontal landing and an overtake. |
| [Intergalactic concert](references/concert-previs-lessons.md) | A stadium worn as a pendant, a controllable overhead descent, a tumbling microphone that becomes a street and a loop. |
| [Multi-story cinematic](references/cinematic-previs-lessons.md) | Matching the timing of a reference, joining several locations, a plunge and a character transformation in one continuous take. |

Each case chapter has a companion production record written in the original Claude conversation. Consult it for the original rig names, version chronology, numerical measurements, and remaining flaws. Filenames and commands in those records describe the historical project. The practical guides above can be used on a new scene without those files.

## 1. Read the reference through the camera

Identify the running time, frame rate, delivery aspect ratio, and whether the director wants a continuous take, a loop, or an edit. Establish what the reference contributes. “Use this move and timing exactly, with our story” calls for a different block from “give me this feeling.” When several references are supplied, assign each to its intended beat or quality.

Scrub the reference. Mark the first and last useful frames, changes of direction or pace, contact, first visibility, full reveal, and cuts. Sample more densely through fast turns and crossings. At each important frame record the horizon, the subject’s center and apparent size, and which edge or foreground object crosses it. Normalized screen coordinates make comparisons possible across resolutions.

Use a short beat sheet while building. Give each interval a **visible action**, a **camera move**, and an **end condition**. “The camera is already looking down the cliff as the roots clear the lip” is a better end condition than “start the dive.” For a story with several locations, identify what leads the eye from one to the next. If exact reference timing conflicts with the requested duration or makes a new action unreadable, identify the affected beat and the smallest timing change that resolves it.

## 2. Block the entire shot before polishing a section

Start from the director’s latest scene and camera when supplied. Inspect the active camera, lens, frame range, markers, linked assets and hand-set poses. Save a version before revising. Set the output framing first. Block the first complete pass from the opening image to the payoff, including rough transitions. This gives the director a whole film to revise.

Build only the geometry the camera needs. Use a recognizable contour for the hero object, a facing cue for moving vehicles, and a few foreground, middle-distance and background shapes to show parallax. Use simple grey values for environments, with enough separation to read openings, steps and ledges. Use a distinct proxy color only when it helps distinguish subjects. A bright proxy can tint the generation even when the prompt specifies another color.

For a chase or corridor move, sketch the route from overhead with the moving subjects, the camera lane and the openings. Walk the route in camera view before dressing it. A corner that looks generous on plan can hide the performer exactly when the camera turns. Place a shoulder, doorway or passing car where it motivates the next view. If the director supplies a live Blender scene, confirm the intended scene by its objects and camera. Multiple projects can reside in the same file.

Separate **what must happen on a frame** from **how it will look**. Key an arm or fingertip when the tap causes the reveal. Key the path, direction and point of contact of an effect when contact wakes a character. Leave gesture, skin, fabric, sparks and surface detail to the approved assets and generation prompt wherever the action can already be read. Stiff mannequin arms can become the performance the model copies.

## 3. Design the move in screen space

- **Push or pull.** Start from the subject size and viewing angle at each end. Place the camera to reach them, then adjust the path until the background parallax reads. For a dolly through a corridor, repeated figures or columns make speed visible. An increase in focal length alone cannot produce the same pass between them.
- **Smooth travel.** Shape translation and aim separately. A camera can descend while its gaze stays level, or travel straight as a character turns underneath it. Carry velocity through a director’s hand-keyed pose if the shot continues. Inspect apparent enlargement and turn rate across the join. Applying ease-in/ease-out to every waypoint produces a series of little stops.
- **Read time.** Keep the camera moving slowly relative to the subject through an important gesture, then accelerate through the connecting space. For an interior in a moving car, travel with the cabin and let poles pass outside the glass. For a product reveal, show the correct face at a readable size before leaving it.
- **Overhead to frontal.** Arc the camera physically around the subject, distributing pitch through the arc. Keep the target inside frame as it sits or stands. Start a sharp pullback on the rise if that is the accent. Check the midpoint for a bank, pitch snap, or momentary reversal that feels like an edit.
- **Object to world.** Choose a shape shared across scales. Align the entrance and destination in screen position, apparent diameter and orientation. Approach along the opening’s normal when it must read face-on. Introduce destination detail while an edge of the source is still recognizable. With separate sets, map the camera pose through matching local anchors and match projected motion across the handoff.
- **Glass, pupil or screen.** Establish when the destination first becomes visible and where it is allowed to appear. For a reveal through glass, confine it to the moving aperture while the surrounding frame stays continuous. Keep a rim, glint, finger edge or incoming landmark visible through the crossing. Watch for an accidental full-frame wipe or collision with the near clip plane.
- **Loop.** Match framing, direction, velocity, actor pose and the phase of repeating movement at the seam. End one frame-step before the opening state. Play two copies back to back to catch a duplicated frame or a visible reset.

## 4. Revise from rendered evidence

Render a lightweight camera pass in the delivery aspect ratio. Watch it at normal speed for rhythm, then step through the frame before, during and after each handoff. Compare matched times with the reference. Inspect the first frame a subject can actually be seen, how long it remains readable, and whether another object hides it. A point inside the camera frustum can still be behind a shoulder.

When the director names a faulty moment, locate the first divergent frame. Fix the cause in the appropriate layer.

| What the viewer sees | What to change |
| --- | --- |
| A key subject disappears during a rush | Increase projected size, contrast or readable time. Track briefly alongside it and check occlusion. |
| A portal looks like a cut | Inspect the lip, camera clearance, first destination detail and relative motion on both sides. Keep one visual cue through the crossing. |
| Energy appears to radiate when the hero should absorb it | Animate strands converging and disappearing on contact. Reserve outward trajectories for the later release. |
| A cliff reads as a square shaft | Break the visible contour with ledges and recesses at several depths. Keep the camera and effect paths clear. |
| The generated image inherits a cone, bright stripe or rigid pose | Remove or simplify the offending guide shape. Re-render the guide before asking the model to reinterpret it. |

Revise from the approved version. If adding an opening shifts the timeline, shift the camera, aim target, actors, visibility switches and effects together. For a longer ending, keep the earlier keys at their original times and carry the pose and velocity through the former endpoint. Compare the first and last frames of the edited range with their neighbors, then compare the preserved section at its new time offset. Keep the first complete pass and final pass distinguishable so either can be reopened or paired with its own prompt.

## 5. Hand the guide to generation

Deliver the editable Blender scene and a clean motion-reference video at the agreed framing, frame rate and duration. Pack required media or include verified dependencies. Reopen the scene, check the active camera and render a representative frame. Check the encoded video’s dimensions, duration and last frame. Put timecodes, proxy names and beat labels on a separate review copy when useful. Supply the clean version to the model.

Give each input a specific job. The blocking video owns camera, framing, object placement, direction and event timing. A character sheet owns identity and wardrobe, a product image owns product geometry and markings, and an empty location plate owns surfaces and lighting. Check that the assets agree on critical shapes and that the location leaves the required approach or exit open. Describe which proxy each asset replaces, including cases such as a red block that represents a white car. State where performance is free and which gestures must land on cue.

Write the generation prompt in visible order. Name the point of view, the subject that motivates each move, the first appearance of the next space, and the final frame. Derive any timing windows from the exported pass. When the director needs reusable creative prompts, give a short paragraph for the whole first blocking, another for the actual revisions, and a third for generation. Keep each paired with the version it describes.

**Example generation handoff**

> Follow the clean blocking clip for the camera path, pace and placement. Use the performer sheet for both appearances of the same person, the white coupe reference for the red vehicle block, and the street plate for the city. Start facing the performer on the sofa and orbit over their shoulder as they scroll. On the thumb tap, the entire street appears at full size inside the phone. Continue through the glass, level out at street height and let the coupe pass on camera left. It drifts broadside and stops. The same performer steps out and poses.

For a previs-only request, finish with the scene and guide. When a generated take is part of the brief, compare it with the **exact guide used for that take** on a shared clock. A stacked comparison with blocking above and generation below works well. Check the path, reveal frame, travel direction, performance, identity and final composition independently. Review motion at speed before claiming that pacing or effect direction matches. Report any check limited to still frames.

## Where the production techniques came from

All four original Claude conversations called **Blender Blocking**. Its author had already combined **Blender Shot Director** (live scene inspection, control ownership, camera repair and render checks) with **Blender Previz Blocking** (scene layout, camera choreography and handoff) and chase-blocking material. The watch and concert chats also invoked **Seedance Prompt Gen** for the generation handoff. The phone chat later used **Smooth 2D Motion** for a presentation screencast. The camera work described here was built in Blender. This skill includes the procedures needed to use them independently.

## Handoff by version

When a director asks for the first prompt and the final prompt, pair each with its actual scene, guide and frame range. If the first-prompt demonstration was reconstructed later, label it as a reconstruction. A change in framing after an iteration can make a perfectly good prompt wrong for a particular export.

| Project example | What to verify on reopening |
| --- | --- |
| Phone | In the 408-frame shot, the child camera has a 30 mm lens at the opening, nearly 45 mm at the screen reveal, 16 mm at street height and 20 mm on the final frame. Scrub the rig and the camera data together. |
| Concert | The 480-frame shot switches active cameras. Check each camera marker, its evaluated view and the neighboring frames. An apparently huge world-space jump can be a scale-matched handoff. |
| Fantasy | One 26 mm camera covers 938 frames at 24 fps. Framing changes come from camera motion and staging. Follow the camera through the set before changing the lens. |
| Watch | The revised watch scene shares a file with a concert scene. Select the watch scene explicitly. The assembled 45-second guide has a separate opening segment, so convert delivery time to local scene frame before changing a key. |
