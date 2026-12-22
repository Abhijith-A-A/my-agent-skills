# Images: symptom, likely cause, smallest fix

Open this file when the problem is in a still: a location image, a character sheet, a state variant, a reverse angle, or an edit. In the workshop pipeline stills are generated in Soul Cinema and edited in Seedream, always at 4K.

The cause column is a hypothesis. Check the prompt for the trigger word before you rewrite.

## Generated images

| What you see | Likely cause | Smallest fix |
|---|---|---|
| Plastic skin, a 3D-render look | Quality words: "flawless", "perfect", "8K", a stack of "ultra-detailed". | **Delete** them. Mention texture once in plain terms (pores, fine lines, uneven tone). Describe light, how the material answers it, and small camera flaws in place of quality adjectives. |
| Over-sharp, carved detail everywhere | "Every millimetre holds detail" and similar, with nothing soft. | **Rewrite**: say where the focus is and let the rest fall soft. |
| An illustration in place of a photo | "Character reference sheet", "painterly". | **Rewrite**: "film character sheet, live-action photography", with photographic anchors (real light, real materials). |
| It looks like a miniature or a toy | Tilt-shift blur, very shallow depth of field, or a studio product shot used as the reference. | **Rewrite**: deep focus, scale shown by things of known size next to it. **Reference**: a real-scale image. Do not write "not miniature": it names it. |
| Real mass-produced objects appear in an invented world | A year or era word. | **Rewrite**: say the objects are invented, and express the period through materials. Remove date words, including in grain and texture notes: one date word pulls the whole frame to that era. |
| Buildings or dress from the wrong country | A style-label word. | **Rewrite**: describe structure and materials, not the label. |
| The reference overwrote the character | The reference's role was not limited. | **Rewrite**: one role per reference, stated in its first line: what is taken from it and nothing else. |
| Variants you asked for are missing | One phrase dominates the prompt. | **Rewrite**: list the variants on equal footing, same length each. |
| White comes out as dirty beige | Half-tone words around the white. | **Rewrite**: "white" as white. |
| A warm tint in neutral grey | The word "warm" anywhere near it. | **Delete** warmth words. |
| Dirt and streaks on clean surfaces | "Raw concrete" and similar material words that carry dirt. | **Rewrite**: the material in a clean state. |
| Clutter fills an empty area | The area has no stated purpose. | **Rewrite**: say what the area is for ("a clear aisle between the booths and the counter"). |
| A named thing was banned and still appears | The ban names it. | **Rewrite** as the visible state: "bare tabletops", not "no cups". |
| Two instructions fight and the image is a muddle | Contradictions: "empty" and "crowd", "everything sharp" and "bokeh". | **Delete** one side. Shorten the prompt and read it once for conflicts. |
| A tint over the whole picture in place of a coloured thing | Colour is asked for with nothing to carry it. | **Rewrite**: put the colour on objects and light sources (red vinyl, a red neon tube). |

## Character sheets and states

| What you see | Likely cause | Smallest fix |
|---|---|---|
| A wound, dirt or wet hair shows up in every later generation | The state was baked into the base sheet. | **Reference**: a clean base sheet. Make states (soaked, tired, injured) as separate variants. |
| Sleeves or a layer vanish in the back view | A trait of the outer layer was applied to the whole costume. | **Rewrite**: name each layer separately and state arm coverage in every view. |
| The sheet's standing pose appears in every video shot | The sheet is a full-height standing figure. | Keep the sheet. In the video prompt add "only the look, not the standing pose" and write the pose per shot. |

## Edits

| What you see | Likely cause | Smallest fix |
|---|---|---|
| The edit aged or changed the face | Nothing says the face is to be kept. | **Rewrite** the edit in four parts: TARGET (what to change), CHANGE (to what), PRESERVE (face, silhouette, everything else, listed), INTEGRATION (light and shadow match the scene). |
| The edit changed too much | Several changes in one pass. | **Split**: one edit per pass. More items under PRESERVE, fewer under CHANGE. |
| The location changed size, or a lamp appeared, after a time-of-day edit | The text repainted the atmosphere and named a source. | **Rewrite**: keep the geometry under PRESERVE; describe what the light does to surfaces, not a new lamp. Or generate a new location image for that time of day. |

## Images that cause video problems

A still can look fine and still break the video. Check these before blaming the video prompt.

| Video problem | The image behind it | Fix |
|---|---|---|
| The place looks small | The location image is a medium view. | A wide or high view that carries the size. |
| Every shot copies one composition | The location image has a strong, finished composition. | Add the "design reference only" line in the video prompt; add a reverse-angle image. |
| The reverse view is wrong | No image shows what is behind the camera. | A reverse-angle image, or one sentence in the shot. |
| One texture covers everything | A texture close-up was attached. | One image of the thing whole. |
| Night scene comes out as day | The location image is a day image. | A location image at the right time of day. |
| Fewer characters than expected | Too many separate references for a group. | Fewer references (three different ones worked better than six in the team's notes). |
