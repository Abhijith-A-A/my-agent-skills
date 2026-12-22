# Look and lens

Open this when writing a location image, an empty plate or a film still.

## 1. The flat log look

A log image is the flat picture a cinema camera records before grading: low contrast, lifted blacks, dull whites, muted colour. Every asset of the scene gets the same flat picture, so the video model sees one consistent look and the grade is done once, at the end.

Put these lines after the intro paragraph of the prompt (in a location prompt they take the place of the colour paragraph). Do not shorten them. Change only the square brackets. The first sentence names what kind of picture it is: "frame" for a location or still, "photograph" for a sheet or prop.

```
LOG PICTURE. This [frame / photograph] is ungraded flat log-encoded footage: grey and dull. Every colour is a muted version of itself and keeps its hue. White balance neutral: grey things stay grey. Pores, hair and the weave of cloth stay fine.

LOG TONES. Black things are a lifted dark grey: [the black things of this image] sit well above black, in light and in shade, with their detail readable. White things are a dull mid grey: [the white things of this image] sit only a little above middle grey and are the lightest things in the frame; glints and out-of-focus highlights stay at that same dull grey. Every tone between them sits close to middle grey, and light and shade on the same thing are one soft step apart.

LOG SKIN. Skin is greyed and keeps its own hue; lit skin is a muted mid tone, and skin in shade is almost the same tone.

LOG COLOUR. Coloured things are greyed as much as the skin: [the coloured things of this image] are dusty, greyed versions of themselves, each in its own hue. Coloured light and glow is a dull dusty tint.

STYLE: Live-action photography, ungraded flat log footage: flat, grey and dull.
```

How to fill the brackets:

- Three to six real things from this image for each list, in words: "the black boots, the dark kitchen hatch, the wet road outside".
- Only things that are visible in this image.
- Drop LOG SKIN when nobody is in the image (locations, props). Add "real skin with pores" to STYLE when somebody is.
- A square bracket left in the finished prompt means the block is not filled.

Once the location and character images exist as elements, later prompts can anchor to them: "the same flat picture as @Diner and @Mara".

How the look lives with the rest of the prompt:

- The location still owns its colours and its light. Log only mutes them.
- Light comes after log and does not change it. Low light means few sources and most of the frame in shade, with blacks still a lifted dark grey and readable.
- Do not write "glistening highlights", "bright points bloom" or "glowing" elsewhere in the prompt. Write "dull grey glints".
- Words that pull away from log: the sun in frame, "golden hour", "cinematic film still". Leave them out.
- The prompt gets close to log. The sure way is to apply a real log conversion in post over the finished frame.
- If the scene is styled as an old video format with a bright broadcast picture, log does not fit: use finished colour.

## 2. The anamorphic lens character

Use on the empty plate and on film stills. Put it after the LOG lines.

```
ANAMORPHIC LENS. Shot on an anamorphic lens: shallow focus with a soft foreground and a soft background; out-of-focus highlights are tall clean ovals, carried by [the small lights and bright points behind the focus]; the background melts sideways; focus falls off a little toward the left and right edges; point lights give a faint short horizontal streak.
```

What the lens does, so you can describe it correctly:

- Out-of-focus highlights behind the focus are tall ovals; toward the frame edges they get longer.
- Backgrounds smear horizontally.
- Focus is shallower than with a spherical lens at the same framing.
- The edges of the frame are softer than the middle; the vignette is oval.
- Flare is a horizontal streak from a point light.

Rules:

- **Name the carriers.** Ovals need something to appear on: small lamps, rain beads on glass, a sign, wet reflections. With nothing named there are no ovals.
- If round ball highlights creep in, add: "highlights stay as clean stretched ovals".
- With the log look the ovals are dull grey, not bright.
- Do not put this paragraph on the master or the reverse (they must be sharp from near to far) or on sheets and props on a grey background.

## 3. Lens for location images

Every location prompt says where the camera stands, how high, which way it looks, and the lens.

| Scene | Lens (full-frame equivalent) | Horizontal view |
|---|---|---|
| interior | 32-35 mm | about 54-59 degrees |
| compact interior | 24-28 mm | about 65-74 degrees |
| subject in an environment | 35 mm | about 54 degrees |
| large exterior | 28-35 mm | |
| distant view | 55 mm | about 36 degrees |

- Default sentence for the master and the reverse: "a refined spherical lens, clean rectilinear rendering, distortion is off."
- Ask for the result of a normal lens instead of forbidding a wide one: "the foreground stays true to scale, depth natural, space straight".
- Describe the camera in plain words. "High angle three-quarter wide shot, camera high above the room looking diagonally down at 45 degrees" works. Jargon such as a security-camera or fisheye view fails.
- A high three-quarter position (upper corner by the ceiling indoors, a high point outdoors) takes in two walls, the floor and the depth. Write depth from near to far.
- Stubborn geometry is fixed by describing it positively: "horizontal stripe pattern, the floor recedes evenly".
- Give depth by zones when the place is deep: NEAREST / IN THE DEPTH / BEYOND.
- A close view from under about 0.7 m with a wide lens enlarges the nose and the centre of the face. Do it only on purpose.

## 4. Texture and sharpness

- A sentence like "every millimetre holds detail" is an order to carve. Always pair detail with softness: "the detail carried gently, never over-sharpened".
- Texture lives on the plane in focus. In a wide shot name that plane: "on the key plane the materials are fully resolved".
- Texture does not mean dirt. A clean place stays tactile: the tooth of concrete, the unevenness of hand-laid tile, the hairline grain of brushed metal, the weave of cloth; "each material answers the light in its own way".
- Against a harsh over-processed image, describe the result: "micro-contrast low, shadows open and breathing, highlights soft and held back".
- One texture register per prompt, in one line. Do not stack several.

## 5. Words that pull the image

| Word or habit | What it pulls in | Write instead |
|---|---|---|
| "raw concrete" | streaks and dirt | the material in a clean state |
| "warm" | tints even the greys | name the warm source and what it lights |
| "cream-white", "pale" | dirty beige | white as white |
| a year, "period-true" | real mass-produced objects of that year; invented design loses | "INVENTED, never existed, no real production model" in the second paragraph; put the era into materials ("steel, chrome, enamel") |
| a style label (a named roof type, a named movement) | a foreign country and era | describe the form |
| "more than any other kind" | the other required variants disappear | list required variants as equals |
| tilt-shift, very shallow focus on a wide view | a miniature | scale through physics: metres, air between the planes, deep focus |
| "flawless", "perfect", "8K" | plastic skin | the skin line from the main rules, once |
| a poetic image ("a bar of light") | the noun appears as an object | the physical fact: what lights what |

## 6. Paired set states

For the same place in two states (clean and wrecked, night and morning): the same camera, the same tonal framework, only the state changes. The anchor objects are present in both images, in different condition.

## 7. What belongs in post

Geometry, layout, the event and the light sources belong in the prompt. Fine depth of field, highlight clean-up and the final grade belong in post. Do not spend prompt words on what a slider fixes.
