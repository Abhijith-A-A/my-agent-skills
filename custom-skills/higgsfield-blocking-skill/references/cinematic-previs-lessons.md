# A continuous camera through several stories

The final fantasy blocking runs 938 frames at 24 fps, just over 39 seconds. A single 26 mm camera travels from a castle spire into a hall, follows the caster’s roots down a cliff, then moves around the figure they awaken. Each change of location is motivated by something already moving in the frame. Use this construction when a director wants a continuous take with distinct changes of subject, scale and pace.

## Work out what the reference contributes

The first brief was to tell several stories in about half a minute, with new actions and a new setting. Three initial variants shared a camera structure. The director then specified their own chain of events and asked for the reference camera and timing to be matched precisely. Later they changed specific beats again. The early dragon flight and dragon queen belong to that development history. The final story follows the roots to a person already lying below.

Keep separate time columns for the reference clip, the working blocking and the finished timeline. The project acquired a seven-second opening. A note about what happened at eight seconds in one revision could refer to the fifteen-second mark in a later export. Write the visual event next to the timestamp and verify it in the version the director actually saw.

Start with a contact sheet for the whole reference. The production sampled four frames per second across each clip and up to 30 per second at transitions. When a turn is disputed, inspect the source frames across both shoulders. In this project, widely spaced samples made a view from behind look like a simple change in tilt. Closer sampling revealed the camera's orbit. Measure normalized landmarks after accounting for any letterbox. The spire, arch, caster's hood, ring at the bottom and final face each constrain a different part of the move. Check apparent size as well as position. A head placed correctly behind a hood can still be invisible.

## Lay out the approved camera

These intervals come from the final blocking’s beat list. They indicate what the viewer should be able to follow.

| Final time | Movement and visual event |
| --- | --- |
| 0.0–7.0 s | Start high on the spire. Lower the gaze and pull back until two pillars bracket the staircase. |
| 7.0–11.65 s | Drop along the cliff, enter the arch, look briefly down the hall and lift the gaze onto the caster as the approach slows. |
| 11.65–15.0 s | The caster turns toward the cliff. Continue the camera over him, cross the lip and tip down with the roots. |
| 15.0–21.9 s | Fall among the separate strands. The circular floor appears. The figure is already lying there when the roots converge and touch him. |
| 21.9–27.7 s | Sink from overhead toward a frontal position as the figure sits. He leans forward from seated. |
| 27.7–31.75 s | Pull back as he springs up, establish the wide view, then rush in to the face. |
| 31.75–35.8 s | Sweep behind one shoulder, let the rear view register, then continue around the other shoulder to the face. |
| 35.8 s–end | Hold the low view as energy draws inward. Open the cocoon and release the final burst, with some rays passing the lens. |

The three sets share one coordinate system. The plateau sits about 40 m above the hall floor, the hall extends 115 m and the ritual disc sits 160 m below the hall. The camera builder sampled position, pitch and unwrapped heading from time-stamped poses. It used shape-preserving cubic interpolation and short, separate smoothing windows for position and orientation. It then wrote location and Euler rotation keys on the camera for every frame, using linear interpolation between the baked samples. Smoothness was designed in the source path before the bake. For a new revision of that rig, change the source poses or time law and regenerate the affected span. Smoothing hundreds of baked keys by hand makes it difficult to retain the approved joins.

On the opening, track the tip of the spire through the reference. Hold the lens constant while solving the pullback and gaze angle. Use the apparent spread of the two pillars as a second constraint. For the hall, the director repeatedly described a push that looks down, then rises. Build the low forward path first. Lower the gaze toward the floor, then raise it to the caster while translation continues. Let the caster turn and lean under the moving lens. In an earlier version a sideways camera detour and pan gave the audience an entirely different action.

## Shape the acceleration before decorating the set

An early version matched several reference positions but felt harsh during the first drop. Measure translation, its change in velocity, the pitch rate and the change of the path tangent. Identify *where* the first unwanted brake occurs. This version was accelerating, braking, then accelerating again through what should feel like one dive. Across the opening swoop (7.0–12.3 s on the final clock), the measured peak pitch rate fell from about 106 to 22 degrees per second. The count of frames that lost speed before the peak fell from 23 to zero. The cliff-lip tilt at frame 344 is a separate 106-degree-per-second accent. After the opening revision, two arch landmarks sat at 47% and 32% of frame height when the reference put them at the bottom edge. The revision prioritized the director’s explicit note on smoothness at that moment.

For the long hall, stagger the bowing rows ahead of the camera. The production triggered each row’s bow 0.85 seconds before the lens passed it. The original camera dipped far enough to expose an empty floor stripe. Place a group at the entrance and check the two frames near the lowest gaze angle before adding more figures along the whole corridor.

At the cliff lip, solve the apparent motion of roots **relative to the camera**. At first they stayed near the bottom of the frame or merged into a single wedge. Six heads followed the wall, four leapt away and four overtook the lens late. At 15.0 seconds all 14 projected inside the frame. At 13.50 and 13.75 seconds the audit counted zero. Render those two earlier samples to judge whether the audience can still follow the strands. Keep the lip irregular while checking that a ridge does not hide every strand at once. The cliff needs protrusions and recesses that give parallax, especially through the fastest drop. Place high relief outside the camera’s clearance corridor. Recesses can break up a wall close to the lens without pushing geometry into its route.

## Tie character and effect animation to physical events

Start the overhead-to-frontal move at the lying figure. Define the camera as a distance and direction from a gradually rising target. Blend the look angle from almost straight down to nearly level through a descending arc. Here the look target rose from 0.16 to 0.85 m as the target distance shortened from 4.29 to 2.9 m. Preserve readable forward motion through the middle. As he stands, increase camera distance sharply and lift the gaze with him. In the project this replaced two cuts. Scrub the actor independently of the camera. A fall back to the ground copied from a second reference contradicted the director’s final sitting-to-standing action and had to be removed at the source.

Separate absorption from release. For absorption, a succession of short segments travels toward the body, shortens and vanishes on contact. Reversing the growth of a single static beam can make it look as if the hero is still emitting light. For the later burst, distribute trajectories around the figure and in the final camera's coordinate frame. Include a few with a component toward the lens. Check direction by moving through adjacent frames. A single still of a bright line touching a chest cannot distinguish arrival from departure.

Use neutral grey scenery and value separation for the stairs, open passage and rock silhouettes. Give each location reference the shape and openings needed by the camera. Distinct character sheets supply the appearance of the caster and awakened figure. In this shot the user chose to leave detailed arm performance to generation. Contact, waking, sitting, standing and energy direction still needed unambiguous proxies and timing.

## Review the blocking and the generated take separately

The first-prompt delivery in this project is a complete earlier 890-frame blocking with color and a flat-walled shaft. The final 938-frame version has a different opening, rough rock, a continuous descent into the frontal shot and the revised energy motion. Use each scene’s matching prompt and video. For a focused revision, compare the old and new renders at aligned frames on each side of the edit. Shadows cast by newly added effect geometry can change an apparently untouched part of the image.

The first batch of six used an earlier grey castle guide. The approved blocking drove six further takes and one final trial. The director chose take 2 from the six made with the approved blocking for the split-screen presentation. The final trial added dialogue, laughter and effects. On its contact sheet the healer was still distant at 11.5 s and the crowd wore beige cloaks with pink marks. The review used sampled images and a transcript, so energy direction and lip sync remained unverified. The camera blocking and a selected video take answer different review questions. Check the reach of the camera, the actor’s state at contact, the direction of the strands, wardrobe and performance independently. When narration belongs in the edit, align it to the selected take on its own audio layer.

For the full version history, measured curves and production evidence, read the [detailed cinematic production notes](../production-notes/cinematic-previs-lessons.md).
