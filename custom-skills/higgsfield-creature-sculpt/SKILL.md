---
name: higgsfield-creature-sculpt
description: Designs a creature, monster, alien, mech, vehicle or hero prop as a series of images on Higgsfield, one stage at a time - grey untextured sculpt (form only), real-material texture swatches, a "skin pass" that turns the sculpt into a studio photo of a real thing, then extra views and a scene. Claude writes the image prompt for every stage (generate in Soul Cinema, edit in Seedream at 4K) and says what must be approved before moving on. Use when the user says "design a creature", "make a monster", "I need an alien / robot / mech / vehicle / prop for my film", "my creature looks like a toy / plastic / a render", "grey sculpt", "sculpt first", "texture my creature", "creature sheet", or wants a non-human character that looks photographed, not rendered. Advanced and optional - a scene with only human characters does not need it.
---

# Creature sculpt

Goal: the creature looks like **a real living thing photographed in a studio**. Not a render, not a
figurine, not concept art.

The method: decide the form first in plain grey clay, then put real materials on it, then photograph it.
Each stage fixes one thing. Do not move on until the current stage is approved.

You write prompts. You do not launch generations. The user pastes each prompt into Higgsfield, generates,
and comes back with the result (or a description of it). Then you check it against the stage's approval
list and either pass it or rewrite the prompt.

## Before you start

Ask at most three short questions. Give a default for each so the user can just say "go".

1. **What is it?** One sentence. Default: propose one yourself from the user's film world.
2. **Does it have a human face or human skin?** Default: no. (If yes, stage 3 is needed.)
3. **How big is it, next to a person?** Default: the height of a person.

Then fill the design card (next section) yourself and show it in 6-8 lines before writing any prompt.

**Keep the design original.** Steer away from any design that copies an existing character, creature,
robot or vehicle from a film, game, series, comic or toy line. If the user asks for "something like X",
ask what they like about it (the silhouette? the mood? the material?) and build a different design that
has that quality. If a generation is refused or flagged as too close to a known character, do not send the
same request again: change the design itself - a different silhouette, headgear, tool or job.

## The stages

| # | Stage | Model | What it fixes | Needs |
|---|---|---|---|---|
| 1 | Design card | (text only) | who it is, what it is made of | - |
| 2 | Grey sculpt | Soul Cinema (generate) | silhouette, anatomy, pose | approved card |
| 3 | Human face donor | Soul Cinema (generate) | a real human face and skin | only if it has a human face |
| 4 | Texture swatches | Soul Cinema (generate) | one real material per image | approved sculpt |
| 5 | Skin pass = studio photo | Seedream (edit, 4K) | materials, colour, wear, the "photo" | sculpt + swatches (+ donor) |
| 6 | Extra views | Seedream (edit, 4K) | side, back, close-up of the same thing | approved photo |
| 7 | In the scene | Seedream (edit, 4K) | the creature standing in the location | approved photo |

Stages 6 and 7 are optional. Stages 1, 2, 4 and 5 are the core.

## Stage 1 - Design card

Fill these slots. Each slot is one concrete decision, not a list. Any slot may be left out if the user
wants "just a creature" - do not force a job and a prop on it.

1. **Role** - what it does in the world (ferryman, guard, judge, scavenger). The role gives props and pose.
2. **Donor organisms** - two or three real species. The first gives the head or body plan, the second the
   covering or the weapon, the third one detail. Name the species: not "lizard" but "thorny devil", not
   "bird" but "shoebill".
3. **How the parts join** - pick one:
   - a part is replaced (fists are mantis-shrimp claws)
   - the body is a house (it lives inside a bell, a shell, a suit of armour)
   - something grows out of the body (a wasp nest where the hair would be)
   - the lower half is another species
   - a whole animal in a human job (a fox as a merchant)
   - an object became an organ (a throat pouch used as a drum)
   - a moult or life stage (it is climbing out of its own old skin)
   - a parasite or companion (moss and moths living in the fur)
4. **Trace of history** - one detail from its past: a scar, a trophy, a patch, a debt.
5. **Pose** - still and self-possessed. Never a T-pose, never arms spread. See the pose list in
   `references/design-toolkit.md`.
6. **Palette from nature** - a dominant colour, a secondary colour and ONE bright accent (roughly 60/30/10).
   Take the colours from a real species.
7. **Scale** - height in metres and an ordinary object to compare it with (a stool, a cup, a chair).

Quality rules for the card:

- **Silhouette first.** Filled in solid black, the shape must still read in three seconds. Form matters
  more than detail. Texture comes last.
- **Big, medium, small.** One large mass, two or three medium ones, a scatter of small ones. Asymmetry is
  required.
- **Function.** Every part does a job: big horns need a thick neck, a digger needs heavy front limbs.
  Remove spikes and muscles that have no reason.
- **70/30.** About 70% recognisable (the real anatomy of the species), 30% strange (the one way the parts
  join).
- **Dignity over disgust.** Do not lean on revulsion. Something in an ugly creature should be beautiful or
  sad: a calm face, a careful gesture, a kept object.
- **One focus.** The face and eyes, or one signature object. The bright accent goes there.
- **Three questions.** The picture should answer: what does it work or fight with, what has already
  happened to it, and whose is it (a harness, a brand, a tag, a uniform). If one has no answer, add a
  detail to the sculpt.

For mechs, vehicles and props the same card works: the "donor organisms" become real machines or tools
(a harbour crane, a grain elevator, a diving bell), and the materials later become real industrial
materials with wear.

Open `references/design-toolkit.md` when the user has no idea yet (role / organism / join tables, genre
presets for war beasts, aliens and the undead), or when you need the pose list.

**Approve before moving on:** the user says yes to the card.

## Stage 2 - Grey sculpt

Generate in Soul Cinema, text to image. Default frame: full body, `3:4`. Use `4:3` for wide four-legged
animals. Use a waist-up frame in `16:9` only when the whole point is the face. Keep the same aspect ratio
for every later stage.

Template (full body):

```
Digital clay sculpture render, unpainted matte grey clay statue of a <NAME IN CAPS>: <who it is and the pose>, <face - for a human-faced creature write "clearly visible realistic human face">, <how the parts join, in detail>, <2-3 objects of its role>. Full body, three-quarter front view, strong silhouette, figure fills the frame, realistic life-size proportions. Whole figure one unpainted matte grey clay material, no color, extreme sculpted detail, single figure, one view, no base, no text, no caption, soft key light and rim light, pure black background
```

For a waist-up frame replace the framing sentence with:
`Waist-up bust, front view facing the camera, figure fills the frame.`

Rules:

- **Do not name any colours in the sculpt.** If you do, the model paints the clay.
- `single figure, one view` is required. Without it you can get two figures or a turntable.
- For joins, use strong words: `grows out of`, `fused with`, `instead of`. Otherwise the model does the
  familiar thing (the eagle sits next to the arm instead of growing from it).
- Wings and horns hide faces. Write `clearly visible face`, and for wings `behind, not covering the face`.
- A long or small body (a snake, a salamander) gets lost in the frame: add `large in frame, filling the
  frame`.
- Round, cute shapes drift toward cartoon. Add `realistic not cartoon, realistic animal proportions,
  life-size, not a figurine`.
- If Soul Cinema keeps giving a toy-like or doubled figure, generate the same prompt in Seedream instead.

**Approve before moving on** - all five must be true:

1. The silhouette reads at a glance.
2. The face (or the focus object) is visible.
3. One grey material, no colour, no base, no text.
4. The whole figure is in frame.
5. The join between the parts is really there.

If it fails: **rewrite the description. Do not re-run the same prompt.**

## Stage 3 - Human face donor (only if it has a human face or human skin)

An image model that invents a human face on a creature tends to make it waxy. So the human is made
separately as a photo and used as a reference in stage 5. Skip this stage for pure creatures.

Generate in Soul Cinema, `2:3`:

```
phone flash photo, head and shoulders portrait of <age, 3-4 facial features, hair or beard, clothing>, natural face proportions, standing close against a dark charcoal grey wall, direct on-camera flash, hard shadow on the wall, real skin texture, pores, slight noise
```

- The donor must match the sculpt in age, build, expression and facial hair.
- One donor per creature. Use an invented person, never a real one.
- Look closely before using it: a crooked nose, a strange mouth, extra teeth, or a caricature (huge nose,
  bulging eyes) - discard and generate again.

**Approve before moving on:** a natural face with no errors that matches the sculpt.

## Stage 4 - Texture swatches

A swatch is a macro photo of one real material. It goes into stage 5 as a reference, so the model copies
a real surface instead of inventing a plastic one. **Every skin pass uses at least one swatch, better two.**
If there is no suitable swatch, make it first.

Generate in Soul Cinema, `1:1`:

```
extreme macro photograph of real <material> filling the whole frame edge to edge, <colour, texture>, hard direct flash, sharp focus, real texture, no text
```

- Name the material by species or by exact object: "real pangolin scales", "bronze with green patina",
  not "scales" or "metal".
- Plan three families of surface on one creature: something **hard** (chitin, horn, bronze), something
  **soft** (skin, fur, cloth), something **wet or translucent** (slime, membrane, an eye).
- Invented materials still start from a real one: **a real base + one shift** (the colour of another
  species, a different scale, a different life stage, an infestation). Example: "the structure of yak
  wool, but every strand is wet moss".
- Check the swatch really shows the material. Some come out as something else (a leaf, a cloth). Discard
  those, or drop the swatch and describe the material in words.

Material wording for common surfaces is in `references/design-toolkit.md`.

**Approve before moving on:** each swatch is sharp, fills the frame, and is clearly that material.

## Stage 5 - Skin pass (the studio photo)

Edit in Seedream at 4K. Attach the images in this order and refer to them by number:

- **Image 1** - the approved grey sculpt
- **Image 2** - the human donor (only if stage 3 was done)
- then **one or two swatches**

Keep it to four images in total.

Template:

```
Image 1 is the base: keep pose, proportions, composition and structure exactly. Turn the grey sculpture into a real photo of <who it is, with height: "a 1.7 metre tall ...">. [His/Her face, skin and hair are exactly the real person from image 2: the same face, real skin, pores.] <Part> is the real <material> from image N: <colour, texture, wear>. <Other part>: real <named species or material>, <colour>, <texture>, <wear>. <Clothing and props, old and worn, named materials>. <One accent> is the only bright colour.
<photo block>
```

Rules for the text:

- **Every part gets three things: colour, texture, wear** (wet, dry, muddy, scratched, faded).
- Name materials by species or exact object, as in stage 4.
- **One bright accent**, and say so in words: `is the only bright colour`.
- **Nothing glows.** No neon, no crystals, no "magical energy" - it kills the photo. A part that glows
  in the story (a lure, a lantern organ) is described here as tissue and pigment. The light itself can
  wait for the scene.
- A mixed face: list what is human ("eyes, forehead and skin follow image 2"), what is animal, and add
  `the fur / scales grow naturally out of the skin, with a natural transition`.
- The sculpt has a base or a caption: add `remove the base under the figure` / `remove all text`.
- An undead human-faced creature: right after the image 2 sentence, state the condition of the body
  ("but he drowned long ago: grey-white skin, clouded eyes"). The face stays the donor's face; only its
  condition changes. Write "a real photo", not "a living creature".
- Do the skin pass once on a human-faced creature. Repeated passes lower the quality of the face.

### Photo block - pick one

**A. Dark wall, hard flash (default for a clean design image):**

```
Photo: the subject stands close against a rough dark charcoal grey wall, hard direct on-camera flash, a large sharp-edged black shadow on the wall right behind it, corners of the frame darkened. Looks like a real performer in film creature make-up photographed on set, photoreal, every pore and hair sharp, fine film grain. Whole body sharp from head to toe, deep depth of field, 35 mm lens, no macro, no background blur. No sculpture, clay, plastic, CG, toy, miniature or figurine look, no glow. Do not change pose or composition.
```

For a pure animal drop the "performer in make-up" sentence and write `a real life-size living animal`.

**B. Phone snapshot (when it must be indistinguishable from a real photo):**

```
Photo: casual phone flash snapshot in a dim room, subject standing on a worn concrete floor close against a dark charcoal grey wall, hard frontal flash, sharp black shadow on the wall, fast falloff, slight noise, natural unsaturated colours, not cinematic. Real life-size, pores, stray hairs, dust and small asymmetries visible. No sculpture, clay, plastic, CG, 3D render, toy or illustration look, no glow. Do not change pose or composition.
```

The words doing the work here: `casual snapshot`, `not cinematic`, `slight noise`, `unsaturated`, and
wear and dirt on every material.

**C. Seamless paper (spare):** `studio, hard direct flash, mid-grey seamless paper backdrop, sharp hard
shadows on the floor and the backdrop` in place of the wall sentence.

Changing the block changes only the photo. The sculpt, donor and swatches stay the same.

Soft light and a plain black background with no wall turn the picture back into a CG render. Keep the
wall, the flash and the hard shadow.

**Giants and scale.** Give the height in the first line. Put the creature `in a dim concrete warehouse`
and add one ordinary object: `An ordinary grey plastic chair by the wall shows its huge real size` (or a
steel door, pipes under the ceiling). Add `no miniature, figurine, diorama, no studio backdrop`. This also
cures a "figurine" look on a normal-sized creature.

**Approve before moving on** - the final check:

1. Is it a photo or a render? Wall close behind, flash from the front, a large sharp shadow.
2. A human face is real (pores, asymmetry) and matches the donor.
3. Three surfaces can be told apart: hard, soft, wet.
4. One bright accent. Everything else is the colour of the real species.
5. Pose and composition have not moved from the sculpt.
6. Nothing glows.
7. Scale: it reads as a living thing at full height, not a figurine on a table (no base, no macro blur).
8. You can see what it works or fights with, what happened to it, and whose it is.
9. At least two source animals are visible, and at least one swatch was attached.

If it fails: **rewrite one block of the prompt and run it once more.** Use the table below to find which
block.

## Stage 6 - Extra views (optional)

The approved photo is now the reference. In Seedream at 4K, attach it as image 1 and ask for one new view
per image:

```
Image 1 is the reference: the same creature, the same materials, colours, wear and proportions, nothing redesigned. Show it in <side view facing left / back view / close-up of the head and throat>. <photo block, the same one as in stage 5>
```

One view per prompt. Compare every result with the approved photo side by side: count the legs, check the
accent colour, the trace of history, the props. Keep only the views that match. This stage is less proven
than the ones above, so expect to discard some results.

When the views are approved, save the creature on Higgsfield as an element so it can be called by an @ tag
in later prompts.

## Stage 7 - In the scene (optional)

In Seedream at 4K, attach the approved photo as image 1 and the location image as image 2 (if you have
one):

```
Image 1 is the creature: keep its design, materials, colours and proportions exactly. Place it in the location from image 2: <where it stands, what it is doing - one simple action>. <Scale cue: an ordinary object or a person next to it>. <Light of the location: source, direction, colour>. The creature is lit by the same light as the place, with a contact shadow on the ground. Photoreal, fine film grain, no CG look, no toy or miniature look.
```

- Now the studio wall and the flash go away. Describe the light of the location instead.
- This is the place for a part that gives off light in the story. Describe it as a small practical light:
  what colour, how faint, and what it lights nearby.
- Keep one scale cue in frame.

If you have the higgsfield-film-asset-prompts skill, use it for the location image. If you have the
higgsfield-seedance-shot-prompt skill, use it to write the video prompt once the creature is an element.

## What goes wrong and how to fix it

| Problem | Why | Fix |
|---|---|---|
| Human face looks waxy | the edit model invented the skin | make a donor (stage 3), attach as image 2 |
| Looks like a figurine on a shelf | dark empty background, soft light, no scale | photo block A or B, "real life-size", an ordinary object for scale |
| Looks like a collectible miniature | toy proportions in the sculpt, a base, macro blur | remove the base; state height and deep focus. Chibi-like proportions cannot be fixed with words: redo the sculpt with `realistic animal proportions, life-size, not a figurine, no base` |
| Everything is brown, designs look alike | no palette | colour from a real species + one accent; alternate warm, cold and bright species |
| Surface looks plastic | material named with a general word | exact species + wear + a swatch |
| T-pose, statue with arms out | no pose in the sculpt | put the pose in stage 2 |
| Face hidden by wings, horns, a hood | not stated | `clearly visible face`; move the prop to the chest or the hat |
| The parts did not fuse | the model chose the familiar option | `grows out of / fused with / instead of` in the sculpt; check at stage 2 |
| Two figures or a turntable | missing constraint | `single figure, one view` |
| Cartoon-like sculpt | round, cute shapes | `realistic not cartoon`; in the skin pass add `a real living creature, no toy or cartoon look` |
| Creature small in frame | long body in a wide frame | `large in frame`, use `4:3` |
| Text or a caption in the image | the sculpt was "labelled" | `no text, no caption` in the sculpt; `remove all text` in the skin pass |
| Bones clean like a classroom model | no dirt, no age | an old-bone swatch + `yellowed, porous, cracked, soil-stained` |
| Looks like a rubber mask or stick-on ears | reads as costume | add `no rubber mask, no prosthetic make-up, no costume ears` |
| A harmless creature is blocked as unsafe | bare wet pink skin, no clothing | write `an animal and not a human`, remove "wet" and "slime", give it clothing that `covers the whole torso`, swap a bare-skin swatch for feathers or fur |

## Worked example - the ferry heron

Request: "A tall bird creature for my flooded-city film. It carries people across the rooftops."

**Card**

- Role: ferryman of the flooded rooftops.
- Donors: grey heron (body plan, legs, neck), pangolin (plated covering), frigatebird (throat pouch).
- Join: an object became an organ - the throat pouch is its lantern.
- History: a frayed ferry rope knotted round the left leg, a row of brass fare tokens tied to it.
- Pose: standing on one leg, the other folded up, head lowered, looking at the lens from under the brow.
- Palette: slate grey (dominant), pale bone of the beak and legs (secondary), amber pouch (the one accent).
- Scale: 1.7 m, the height of a person. Scale object: an ordinary grey plastic chair.
- No human face, so stage 3 is skipped.

**Stage 2 - grey sculpt** (Soul Cinema, 3:4)

```
Digital clay sculpture render, unpainted matte grey clay statue of a FERRY HERON: a tall wading bird the height of a person standing on one long leg with the other leg folded up against its body, neck drawn into an S, head lowered, looking straight at the camera from under its brow, clearly visible face with a long heavy dagger beak. Its body is covered in overlapping plated feathers shaped like rigid scales, each plate with a central ridge. A large round lantern-like throat pouch hangs from the front of its neck, fused with the neck, thin-walled, with fine wrinkles. A frayed rope is knotted round the standing leg with a row of small round tokens tied to it. Full body, three-quarter front view, strong silhouette, figure fills the frame, realistic animal proportions, life-size, not a figurine. Whole figure one unpainted matte grey clay material, no color, extreme sculpted detail, single figure, one view, no base, no text, no caption, soft key light and rim light, pure black background
```

Check: silhouette (one leg, S-neck, round pouch) reads; face visible; no colour; whole bird in frame; pouch
is part of the neck, not a bag hanging on it.

**Stage 4 - swatches** (Soul Cinema, 1:1)

```
extreme macro photograph of real grey heron wing feathers filling the whole frame edge to edge, slate grey with darker shafts, slightly greasy, water beads and fine dirt between the barbs, hard direct flash, sharp focus, real texture, no text
```

```
extreme macro photograph of the real bare inflated throat skin of a frigatebird filling the whole frame edge to edge, thin stretched skin, fine wrinkles, small veins, a few sparse bristles, hard direct flash, sharp focus, real texture, no text
```

**Stage 5 - skin pass** (Seedream, 4K; image 1 sculpt, image 2 feathers, image 3 throat skin)

```
Image 1 is the base: keep pose, proportions, composition and structure exactly. Turn the grey sculpture into a real photo of a 1.7 metre tall ferry heron, a real living wading bird, an animal and not a human. The body plates are the real feathers from image 2, but stiff and overlapping like pangolin scales: slate grey, darker at the edges, dull and slightly greasy, with chipped tips and dried salt in the gaps. The throat pouch is the real bare skin from image 3: amber, thin and semi-translucent, finely wrinkled, with small dark veins and a damp sheen. Beak: real heron beak, pale bone yellow, scratched, with a dark worn tip. Legs: real wading-bird legs, pale grey-green scaly skin, dried mud at the joints. Eye: wet, pale yellow iris, small black pupil. The rope on the leg is old frayed hemp, grey and stiff with salt, and the tokens are small dull brass discs gone dark. The amber throat pouch is the only bright colour.
Photo: the subject stands close against a rough dark charcoal grey wall, hard direct on-camera flash, a large sharp-edged black shadow on the wall right behind it, corners of the frame darkened. A real life-size living animal, photoreal, every feather barb sharp, fine film grain. An ordinary grey plastic chair by the wall shows its real size. Whole body sharp from head to toe, deep depth of field, 35 mm lens, no macro, no background blur. No sculpture, clay, plastic, CG, toy, miniature or figurine look, no glow. Do not change pose or composition.
```

Check: hard (beak, plates), soft (rope, leg skin), wet/translucent (pouch, eye) are all there; amber is the
only bright colour; the pouch does not glow; the chair gives the height.

**Stage 6 - one extra view** (Seedream, 4K; image 1 the approved photo)

```
Image 1 is the reference: the same ferry heron, the same materials, colours, wear and proportions, nothing redesigned. Show it in full side view facing left, standing on both legs, neck in the same S shape, the rope and brass tokens on the same leg. Photo: the subject stands close against a rough dark charcoal grey wall, hard direct on-camera flash, a large sharp-edged black shadow on the wall right behind it. A real life-size living animal, photoreal, fine film grain, whole body sharp from head to toe, 35 mm lens. No sculpture, clay, plastic, CG, toy or figurine look, no glow.
```

Then save it on Higgsfield as the element @FerryHeron.

**Stage 7 - in the scene** (Seedream, 4K; image 1 the approved photo, image 2 the rooftop location)

```
Image 1 is the creature: keep its design, materials, colours and proportions exactly. Place it in the location from image 2: a flooded city at night, water up to the roof edges. The ferry heron stands on one leg on the ridge of a wet tiled roof, head lowered, watching the water. A rusted rooftop water tank beside it is slightly shorter than the bird. Light: overcast night sky, cold dim blue ambient light from above, light rain. Its amber throat pouch gives off a faint warm light, like a paper lantern with a small flame inside, and puts a soft amber patch on the wet tiles and on the underside of its beak. The creature is lit by the same cold light as the place, with a contact shadow on the roof. Photoreal, fine film grain, no CG look, no toy or miniature look.
```
