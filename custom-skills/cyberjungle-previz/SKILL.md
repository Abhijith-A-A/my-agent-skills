---
name: cyberjungle-previz
description: "Blender block previz for AI video: plan a shot with simple coloured boxes (two-block characters, no arms, face-coded red/green/black bodies, single-primitive props, grey-box sets), lock the camera on free renders, then feed the block video to Seedance 2.5 or MAGI-2 on Higgsfield as a reference video with a cast-map prompt, test on 480p drafts and finalise once. Use whenever the user says previz, block-out, blockout, grey-box, 3D previz, Blender previz, \"cyberjungle previz\", or wants a dynamic camera move (dive, orbit, crane, chase follow, whip pan, dolly zoom, continuous take), an action, fight, chase or vehicle shot, or any shot that keeps failing on rerolls and wastes credits. Also use to write a previz prompt for an existing block render, to fix a previz result (boxes surviving, camera ignored, wrong facing), or to pick between Seedance 2.5 draft and MAGI-2."
---

# CyberJungle Previz (v1.0.0, shareable)

Plan the shot in 3D with boxes, let the video model paint it. The block render locks camera path, timing, blocking and scale before any credits are spent. A block render is free to redo; a failed 1080p clip is not.

- The previz decides: where the camera starts and ends, lens, speed curve, who is where, who moves when, the rough size of every object.
- The model decides: faces, wardrobe, materials, light, texture, physics detail, sound. Those come from reference sheets and the prompt, never from the blocks.

Claude drives the whole loop. The user never opens Blender; they review at two gates.

## When to use it, when to skip it

Use it for dynamic camera (orbits, crane-downs, dives, chase follow, whip pans, dolly zooms, continuous takes that look around), multi-character action and fights, vehicle work, and any shot that already took more than two rerolls.

Skip it for static talking shots, close-up dialogue and simple handheld one-takes. The prompt alone is cheaper there; write a normal video prompt instead.

## The loop

1. Shot list. From the script or idea, write one line per shot: one camera idea, length in whole seconds, who and what is in it, and the beats with every hit on a whole second. Aim for three or four beats per 15 seconds.
2. Block the scene. Build it with Python (bpy) following `references/block-rules.md`. Start from `scripts/blockout.py`, which has the character, prop, vehicle and render helpers.
3. Flat render. Workbench MP4 at the delivery aspect ratio, 24 fps, exact shot length. Also render a contact sheet (one frame per second) and look at it yourself before showing it.
4. Gate 1, camera (free). Show the user the block render. Take notes in plain language ("start higher", "keep the SUV in frame", "hit at 3 seconds"), re-key, re-render. Loop here as often as needed; it costs nothing.
5. Reference sheets. Character, prop, vehicle and location sheets (one sheet per character, prop, vehicle and location). The blocks have no faces, so identity lives here.
6. Prompt. Write the cast-map prompt from `references/prompt-template.md`. Every block named in the scene gets a line in the cast map.
7. Draft. Upload the block MP4 to Higgsfield as media, then generate with it as a video reference plus the sheets as image references. Seedance 2.5 draft first; MAGI-2 as a second take for hard action. See `references/model-inputs.md`. Get a cost estimate before each batch and state it.
8. Gate 2, shot (cheap). Show block render above, draft below, in sync if possible. Check three things only: does the camera match, are the characters right, do the hits land on time. Fix the prompt or sheets and re-draft; go back to step 2 only if the camera itself is wrong.
9. Finalise once. Finalise the approved Seedance draft at 1080p (draft_job_id), or keep the MAGI-2 take, which is already 1080p.
10. Finish. Cinematic grade plus fine film grain on every final, then join.

Tutorial value: when this is made for a tutorial, keep one visible feedback round on a block render and one on the weakest draft, with the feedback line shown in chat.

## Where Blender runs

Ask once which route, unless the user already said.

- Higgsfield 3D Jutsu (hosted, default): free to build and render, nothing to install. Load `get_preset_instructions` with `/3d-jutsu` first and follow its revision loop. Runs Blender 5.2 headless, about five minutes per operation, so keep renders at 1280x720 and split long shots. Publish the MP4 through `artifacts`.
- Blender on your own computer: free. Write the script to a folder and run Blender headless (blender -b -P script.py), or let Claude Code run it. Best for long shots and for keeping .blend files.
- Higgsfield Blender Studio: GPU billed per second. Rarely needed for blocks.

The 3D Jutsu video tool uses a still render as a start frame. For this method the block MP4 must go in as a reference video instead: get the MP4 artifact, upload it with `media_upload`, and pass it with role video reference to `generate_video`.

## The rules that matter most

Full detail is in `references/block-rules.md`. Never break these five:

1. A character is two boxes, a body and a smaller head. No arms, no legs, ever. The model copies stiff limbs if they exist.
2. The body is colour-coded by face: front red, sides green, back black. This tells the model which way each character faces on every frame. The head carries a coloured top cap (orange reads as hair, white as a helmet) to tell characters apart.
3. Every prop is one primitive in its own loud flat colour, parented to the body where the hands would be. The model invents the arms and grip.
4. Sets are grey boxes at real-world scale. Build only what the camera passes or the characters touch. Crowds, signs, weather and effects come from the prompt.
5. Flat render: no textures, no fancy lighting. One camera idea per shot.

## Reference files

- `references/block-rules.md`: sizes, colours, props, vehicles, sets, animation and render settings. Read before building.
- `references/camera-recipes.md`: fourteen camera moves with Blender setup, lens, timing and the prompt words. Read before keying a camera.
- `references/prompt-template.md`: the seven-part cast-map prompt, three worked examples, MAGI-2 differences. Read before writing any prompt.
- `references/model-inputs.md`: Seedance 2.5 and MAGI-2 limits, prices checked on 2 December 2026, which to use, what the models follow and ignore.
- `references/pitfalls.md`: seven failure modes with cause and fix, and the pre-generation checklist. Read when a result is wrong.
- `scripts/blockout.py`: bpy helpers. Not yet run end to end in production as of v1.0.0; inspect the first render carefully.

## Reporting

Lead with the result and what it cost. State the estimate before spending and the actual credits after. Say plainly when a step is untested or a result does not match the blocks.
