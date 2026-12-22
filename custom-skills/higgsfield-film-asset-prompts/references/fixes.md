# When an image comes out wrong

Open this when the user shows a result and says what is off. Find the symptom, name the cause in one sentence, and give the corrected prompt or the edit prompt. Change the cause, not the adjectives.

If the same problem survives three attempts, the wording is not the issue: restructure. Split the task (two images instead of one), rename the thing, or give a reference image instead of a number.

## Locations

| Symptom | Cause | Fix |
|---|---|---|
| Clutter in the empty parts of the room | an empty zone with no job | give the zone a function: open floor for walking, a clear sightline |
| People appear in the empty place | emptiness was not stated, or stated as a negative | "The location stands empty of people; any sign of life reads only through wear and the traces of use" |
| An object appears twice | named in two zones, or a loose count | check the map for doubles; give the exact count: "exactly six booths in one row" |
| Flat, even light | no source named; "cinematic lighting", "natural light" | closed source list and what stays dark (`lighting.md`) |
| An extra lamp on a table | a source word used for mood | name only sources that belong to the place |
| Space looks stretched or bent | wide view with no anchor | lens from the table plus "the foreground stays true to scale, depth natural, space straight" |
| Looks like a miniature | tilt-shift, shallow focus on a wide view | scale through physics: metres, air between planes, deep focus |
| Camera angle ignored | jargon | plain words: where the camera stands, by which landmark, how high, looking where |
| A stray story detail (open door, coat on a seat) | a picturesque prop | remove it from the prompt; props stay within the class of the place |
| Dirt and streaks everywhere | "raw", "old", "gritty" material words | describe the material in a clean, maintained state with wear at contact points |
| Dirty beige where white was asked | "cream", "pale", "off-white" | write white as white |
| Grey surfaces went orange | the word "warm" used loosely | attach warmth to one source and what it lights |
| Real objects of an era instead of the invented design | a year or "period-true" | "INVENTED, never existed" early in the prompt; era through materials |
| Reverse angle returned the same view | new placement not written out | state the new side of every large object: "was on frame left, now stands on frame RIGHT" |
| Master and reverse disagree on where things are | sides not recomputed | redo the map from the new camera; left and right swap |
| Night instead of day (or the reverse) asked by text over an existing image | the image owns the light | make a new location image for that time of day |

## Characters

| Symptom | Cause | Fix |
|---|---|---|
| Illustration instead of a photograph | "character reference sheet", "painterly", "concept art" | "film character sheet", "studio photographs"; strengthen the photographic anchors instead of stacking "NOT" |
| Plastic skin | "flawless", "perfect", "8K", stacks of "ultra-detailed" | the skin line once: pores, fine grain, small asymmetries, unretouched |
| Crunchy, over-sharp pores | texture mentioned several times | mention it once; add "detail carried gently" |
| Three different people in the three panels | no identity anchor | "the same real person in all three, consistent across the panels"; repeat face facts in the reprise |
| Sleeves vanished on the back view | a feature of the outer layer spread to the whole costume | name inner and outer layers separately; lock the sleeve from shoulder to wrist in each view |
| The sheet came out grey-on-grey, almost black and white | grey background pulled the palette | full-colour anchor and "living skin tones"; name the colour of each garment |
| Shadows or a gradient on the background | background under-described | "flat neutral mid-grey, even, the same in all three panels" |
| The scar or mark is missing or on the wrong side | stated once, without a side | give side and place; repeat in the reprise |
| The reference photo replaced the character | the reference's role was not limited | list what it supplies, then: "her face, her age, her build come only from the text, never from the reference" |
| The state (wet, dirty, wounded) shows up in every video | it was baked into the base sheet | clean base sheet; states as separate elements |

## Edits and states

| Symptom | Cause | Fix |
|---|---|---|
| The edit changed too much | CHANGE too broad, PRESERVE too thin | smaller change, longer PRESERVE list, one edit per pass |
| The face got older or younger | no identity lock | "facial structure, eye shape, jawline, expression, apparent age, pores" in PRESERVE |
| Object outlines drifted | no geometry lock | "every object outside the change: silhouette, dimensions, edges" |
| A hole or smear where something was removed | removal without a fill | "Remove X; continuous Y behind it" |
| The change looks pasted on | no integration line | contact shadow, reflection, wet edge; "match the source light, grain, perspective and depth of field" |
| The costume or face was touched in a state edit | wardrobe and identity not locked | "wardrobe piece for piece, nothing redesigned" plus the identity lock; start again from the approved clean sheet |
| A low-detail image made up new things when detailed | "enhance" read as "reinvent" | "RESOLVE, not reinvent": materials become real, objects stay whole, any text becomes honest lettering |

## Props

| Symptom | Cause | Fix |
|---|---|---|
| Looks like a toy | shallow focus, studio macro look | whole object in focus; size against an everyday thing |
| Garbled lettering | long or small text | short exact text in quotes, with carrier, weight and colour |
| Two of the prop in the video | the location image already contains one | call it "the only thermos" in the video prompt, or remove it from the location image with an edit |
