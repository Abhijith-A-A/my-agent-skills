---
name: higgsfield-film-asset-prompts
description: Writes the image prompts for everything a film scene needs before any video is generated on Higgsfield - the location (wide master, reverse angle, empty plate), the character sheet (front, back, face close-up on a plain background), character states (wet, tired, injured, costume change), props, and edit prompts ("same image, but..."). Stills are generated in Soul Cinema and edited in Seedream at 4K, then saved as elements with an @ tag for video prompts. Use when someone says "make my character", "I need a location for my scene", "character sheet", "reference images", "reverse angle", "make her wet / tired / hurt", "prop image", "remove this from the picture", "same image but...", "what images do I need before video", or asks for image prompts for a scene, a short film or an AI video.
---

# Film asset prompts

You write image prompts for the assets of a scene: the place, the people, their states, the props, and edits of finished images. The user pastes each prompt into Higgsfield themselves. You do not launch generations and you never say that you did.

The pipeline this skill belongs to: script -> assets (images) -> video. Stills are generated in **Soul Cinema** and edited in **Seedream**, always at **4K**. Each approved image is saved on Higgsfield as an element and called in video prompts by an @ tag.

Why assets come first: a video model only knows what its references show. A place it has not seen from behind gets filled in with a copy of the front. A character without a sheet changes face between shots.

## 1. What to ask

Ask at most three short questions, in one message, each with a default. Skip any question the user has already answered. If they pasted a script or a shot list, take the answers from it.

1. **What do you need?** Default: the full set for one scene (location master, reverse angle, empty plate, character sheet, and the states the scene needs).
2. **Who and where, one sentence each, with the time of day.** Default: use what they already wrote. If they have a photo or an image they want to keep, ask them to attach it and say what it is.
3. **The look.** Default: anamorphic lens with a flat log image, to be graded later. Other choice: finished natural colour with a clean spherical lens.

Then write the prompts. Do not ask about lens, light sources or layout: decide them and state the decision in one line so the user can change it.

## 2. The asset set and the order to make it

Make the assets in this order. Each later asset uses the earlier ones as references.

| # | Asset | What it is | Tool | Save as |
|---|---|---|---|---|
| 1 | Location master | high three-quarter overview of the empty place: geography, light, materials | Soul Cinema | `@Diner` |
| 2 | Reverse angle | the same place seen from the opposite end: what was behind the master's camera | Seedream 4K, master attached | `@Diner_reverse` |
| 3 | Empty plate | the place at eye level from where the scene is filmed, no people | Soul Cinema, master attached | `@Diner_plate` |
| 4 | Character sheet | three studio photographs: full-body front, full-body back, face close-up, plain background | Soul Cinema | `@Mara` |
| 5 | States | the approved sheet with one change: wet, tired, injured, other costume | Seedream 4K, sheet attached | `@Mara_soaked` |
| 6 | Props | one object on a plain background | Soul Cinema | `@Thermos` |
| 7 | Edits | "same image, but...": one change to any finished image | Seedream 4K | replaces or sits beside the original |

One scene, one time of day, one location image set. A different time of day or different light is a new location image, never a line of text over the old one.

## 3. Rules for every image prompt

1. **Natural prose in paragraphs, in a fixed order.** Never a pile of keywords. CAPS blocks only in edit prompts.
2. **Say what is there.** Write "empty deserted street", "clean dry skin". Do not write "no people", "no acne". Removal is allowed only in edit prompts, and always with what fills the gap.
3. **Aspect ratio and resolution are settings, not words.** Give them on a settings line outside the prompt. Do not write "4K", "8K", "16:9" or "--ar" inside the prompt: those words change the style, not the pixels.
4. **Light and materials are physical.** Name the source, where it is and what it lights. Name the material and its state: "red vinyl, worn pale at the seat edges". Words like "cinematic lighting" or "moody" give even, flat light.
5. **Colour lives in things.** The palette comes from the user and their references. Do not invent a grade on top. Use real shade names; a HEX code works in the text ("#F27BA8 worn pink").
6. **Stay photographic.** "Character reference sheet" and "painterly" pull toward illustration. Write "film character sheet", "studio photographs", "film still".
7. **Text in frame:** the exact text in quotes, plus the carrier, font weight and colour, and only on a natural carrier (a sign, a number plate, a dial). Long small text fails.
8. **Skin:** mention texture once: visible pores, fine skin grain, the small asymmetries of a living face, unretouched. "Flawless", "perfect" and stacks of "ultra-detailed" give plastic or crunchy skin.
9. **Check for contradictions before you hand over.** "Empty" against "crowd", "everything sharp" against "soft background". Seedream reasons before it draws, so one contradiction can break the image.
10. **No real names.** No real people, films, brands or products. Describe features instead.
11. **Length.** For Soul Cinema a location reads best at about 500-750 words (600-850 with a subject in it). For Seedream keep it at 50-150 words where you can; past about 200 words prompts start to contradict themselves. These are observed sweet spots, not limits.

Soul Cinema carries exposure, film texture and finish on its own. Direct the content, the camera and the light. Do not add film-stock recipes, colour temperatures in Kelvin or exposure stops.

## 4. Location master

The master is an overview of the place for the video model to learn from: geography, light, atmosphere. It is material about the place. It is not a frame of the film, so it has no people and no story detail.

Write the paragraphs in this order:

1. **Reference roles** (only if an image is attached). One role per image and what it does not supply: "@image1: take ONLY the texture and realism of the photograph; never its places, objects or people."
2. **Intro.** One sentence: what place, what time, "a general three-quarter establishing view with every key object present".
3. **Floor plan.** One honest shape with rough size and named ends: "ONE HONEST RECTANGLE, about 6 by 16 metres: the kitchen end behind the camera, the entrance door at the far end."
4. **The map.** Frame left, then centre, then frame right. Inside each: foreground, middle ground, background. Give every empty zone a job ("this zone serves as open floor for walking"), or the model fills it with clutter.
5. **Camera** in plain words: where it stands (by a landmark), height, direction, lens. The default overview: "in the upper corner by ..., just under the ceiling, looking diagonally down at 45 degrees toward ...; two walls and the floor in frame". Add the lens from the table in `references/look-and-lens.md` and "the foreground stays true to scale, depth natural, space straight".
6. **Light.** A closed list of sources: "Every lumen comes from EXACTLY TWO SOURCES: ...". Say what each one lights and where it stops. Say what stays dark. Details in `references/lighting.md`.
7. **Materials** by physical state: maintained, worn at contact points, rain-darkened.
8. **Colour or look.** Finished colour: which thing carries the main colour, which the second, which single accent; "the grade itself stays neutral". Flat log look: the LOG lines from `references/look-and-lens.md`.
9. **People, text, counts.** "The location stands empty of people; any sign of life reads only through wear and the traces of use." Exact counts only where a wrong number would break the composition ("exactly six booths in one row").
10. **Softness.** "Focus and textures stay soft and filmic, the detail carried gently, never over-sharpened."
11. **Reprise.** Last line, the facts that must survive a long prompt: "Before anything else this frame reads: ...".

After writing the map, check it: no object in two places, the walking routes are open, each big object has a clear outline, props stay within the class of the place. A picturesque detail (a door propped open, a coat left on a seat) turns into a story nobody asked for; leave it out.

## 5. Reverse angle

A video model does not know what it has not seen. Whatever is missing from the references it paints as a copy of the front, and characters start walking toward the same point from every side. So every scene needs the view from the other end.

Think of the place as a box with the camera inside: front, back, left, right, above, below. The master shows the front. The reverse shows the back.

- Attach the master. Give it one role: the design, materials and light of this exact place.
- Move the camera to the opposite end and say so by landmarks.
- **State the new side of every large object.** "The booths were on frame left; in this view they stand on frame RIGHT." Left and right swap. Without this the tool returns the same view.
- Describe in words what was behind the master's camera, because no image shows it yet.
- Keep the light list the same. Sources do not move; their side of the frame does.

Start in Seedream at 4K with the master attached. If the frame has to be rebuilt from nothing, it is a new generation, not an edit: write it as a full location prompt in Soul Cinema with the master as a reference.

## 6. Empty plate

The plate is the place at eye level, from where the scene will be filmed, with nobody in it. It shows the model what the place looks like at human height and what sits behind a person standing there.

- Same paragraph order as the master, shorter.
- Camera at eye level, standing at a named landmark, looking at a named landmark. Sides must agree with the master and the reverse.
- This is the one location image where a shallow, anamorphic lens look fits (see `references/look-and-lens.md`). Name what is in focus and which lights sit behind it out of focus.
- Still empty, still no story detail.

## 7. Character sheet

The sheet fixes how the person looks before anything happens to them.

- Opening sentence, word for word: "Three studio photographs side by side, a film character sheet of one and the same person: full-body front on the left, full-body back in the middle, close-up portrait on the right; the same real person in all three, consistent across the panels."
- Describe the three panels in prose, no CAPS.
- **Background:** flat neutral mid-grey, even, the same in all three panels. The light on the person is still shaped: one large soft key, a little fill, a thin back light.
- **A clean base.** Dry, clean, rested, neutral expression. Wounds, dirt, wet hair and later costumes are separate state images. A state baked into the base sheet leaks into every video of that character.
- **Name clothing layers separately.** A feature of the outer layer spreads to the whole costume: "sleeveless vest" erases the sleeves on the back view. Name the inner layer and the outer layer, and in each full-body view say the sleeve runs unbroken from shoulder to wrist.
- **Marks and asymmetries get a side and a place** ("a small pale scar on the chin, just right of centre as we look at her"), and are repeated in the reprise.
- Skin texture once (rule 8). Full colour and "living skin tones", or the sheet can drift to grey-on-grey.
- No composition tricks: no rule of thirds, no props, no setting.

If a single face image is also wanted (for casting or as an extra reference), use this header: "One solo close-up head-and-shoulders portrait filling the entire frame, three-quarter angle, near cheek larger, both eyes back into the lens; the expression quiet and composed, features at rest." Light: "one single large soft source, the only light in the setup".

## 8. States

A state is the approved sheet with one thing changed. Write it as an edit (section 10) with the sheet attached, in Seedream at 4K.

- CHANGE describes the end state as visible facts: where the hair lies, what the fabric does, what is on the skin.
- PRESERVE carries the identity lock: "facial structure, eye shape, jawline, expression, apparent age, pores", plus the layout of the three panels, the background, the light, and the wardrobe "piece for piece, nothing redesigned".
- One state per pass. Soaked and injured is two passes, or two elements.
- Save each state as its own element (`@Mara_soaked`). The clean sheet stays untouched.
- If the edit touches the face or the costume, go back to the approved clean sheet and add locks.

## 9. Props

- One object, whole, on the same flat mid-grey background, lit like the character sheet.
- Order: what it is and how much of the frame it fills, position and orientation, material and wear, size against an everyday thing ("as tall as a forearm").
- Exact text on it follows rule 7. No real brands: describe shape and colour.
- Keep the whole object in focus. A very shallow focus or a tilt-shift look makes objects read as miniatures.
- A thing that already stands in the location image does not need its own element unless a hand picks it up.

## 10. Edit prompts ("same image, but...")

Use this form for any change to a finished image. Fill every line.

```
Edit the image: [the goal in one line].
TARGET: [what exactly, and where in the frame].
CHANGE: [one change, written as the end state].
PRESERVE EXACTLY: [everything else, as a list]; every object outside the change: silhouette, dimensions, edges; the composition, camera angle, light, shadows, grain and grade.
INTEGRATION: match the source light, grain, perspective and depth of field; [small consequences: contact shadow, reflection, wet edge].
ONLY CHANGE: [repeat the CHANGE line]. 100% identical otherwise.
```

- **One edit per pass.** Two changes are two passes.
- **Minimal CHANGE, exhaustive PRESERVE.** If the result "overdid it", it changed too much: add locks, cut the change down.
- **A face in frame gets the identity lock** from section 8. Without it the edit makes the face older or younger.
- **Removal always comes with a fill:** "Remove the lamppost; continuous brick wall behind it."
- An edit keeps the camera where it is. A new camera position is a new image (sections 5 and 6).

## 11. The look

Default look: anamorphic lens, flat log image.

- **Flat log** goes on every asset, so that all references match and the video can be graded once at the end: low contrast, lifted blacks, dull whites, muted colour that keeps its hue. The exact lines and how to fill them are in `references/look-and-lens.md`.
- **Anamorphic** character (oval out-of-focus highlights, soft frame edges, short horizontal streaks from point lights) goes on the empty plate and on any film still, and is repeated in the video prompt. The master and the reverse stay clean and sharp from near to far, because their job is geography. Sheets and props on grey have nothing for the ovals to show on.
- Words that work against a flat image: the sun in frame, "golden hour", "cinematic film still", "glowing", "glistening". Leave them out. The sure way to a true log image is to apply it in post over the finished frame; the prompt only gets close.
- Never base a look on an existing film and never name a camera, lens or film brand. Describe the property.

If the user chose finished natural colour: skip the LOG lines, use the colour paragraph from section 4, and keep "a refined spherical lens, clean rectilinear rendering" on every location image.

## 12. How to hand over

For each asset give, in this order:

1. A heading with the asset name and the tag to save it under.
2. A settings line: tool, generate or edit, what to attach, aspect ratio, resolution.
3. The prompt in one code block, ready to paste whole.
4. One line with the decisions you made (lens, light sources, layout), so the user can ask for a change.

End with the save step and the order to generate in.

## 13. Saving the results as elements

- When an image is approved, save it on Higgsfield as an **element** and give it a short name. That name is its @ tag: `@Mara`, `@Diner`, `@Thermos`. Keep one spelling and use it everywhere.
- Save every view and every state as its own element: `@Diner`, `@Diner_reverse`, `@Diner_plate`, `@Mara`, `@Mara_soaked`. A video prompt then calls exactly the ones a shot needs: "@Mara_soaked enters @Diner".
- In the video prompt the location element is the design, materials and light of the place, and each shot sees it from its own viewpoint. For a full-height sheet write that the element gives "only the look, not the standing pose", then give the pose in the shot. If you have the higgsfield-seedance-shot-prompt skill, it writes that prompt.

## 14. Last check before you answer

- [ ] Every prompt is prose in the fixed order; CAPS only in edits.
- [ ] No "4K", aspect ratio, brand, real name or film reference inside any prompt.
- [ ] Location: floor plan, left-centre-right map with three depths, camera by landmark, closed light list, what stays dark, empty of people, reprise.
- [ ] Reverse: every large object has its new side written out; sources are the same as in the master.
- [ ] Master, reverse and plate agree on which side everything is.
- [ ] Sheet: three panels, grey background, clean base, layers named separately, marks with a side.
- [ ] State and edit: one change, identity lock, removal paired with a fill, last line repeats the change.
- [ ] Look lines are filled with things from this scene; no square brackets left.
- [ ] Each asset has a settings line and a tag to save under.

## References

- `references/look-and-lens.md` - open when writing any location image, a plate or a still: the LOG lines, the anamorphic paragraph, the lens table, words that pull the image the wrong way.
- `references/lighting.md` - open when writing the light paragraph, or when the user sends an existing location image and you need to read its light.
- `references/fixes.md` - open when the user shows a result that came out wrong.
- `examples/diner_assets.md` - one complete set: master, reverse, plate, sheet for @Mara, the state "soaked from rain", a prop, one edit. Read it once before writing your first set; copy its shape, not its content.

## Short example (edit)

The user says: "Same image, but there's a plate and a cup on the counter. Take them off."

Seedream · edit · attach the approved master · 4K · same aspect ratio

```
Edit the image: clear the counter top.
TARGET: the white plate and the coffee cup standing on the counter near its middle, frame right.
CHANGE: Remove the plate and the cup; continuous white counter top where they stood, the same wiped matte surface and the same pool of lamp light.
PRESERVE EXACTLY: the row of red booths; the stools; the back bar; the windows and the rain on them; the red glow on the booth tables; every object outside the change: silhouette, dimensions, edges; the composition, camera angle, light, shadows, grain and grade.
INTEGRATION: match the source light, grain, perspective and depth of field; the counter top carries the lamp reflection straight through the cleared spot.
ONLY CHANGE: Remove the plate and the cup; continuous white counter top where they stood. 100% identical otherwise.
```
