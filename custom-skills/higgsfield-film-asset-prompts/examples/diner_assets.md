# Worked example: assets for one scene in the diner

The request: "I need the images for a 30-second scene. Mara, a night courier, comes into an empty roadside diner out of the rain. Night."

Look chosen: anamorphic lens, flat log image (the default).

The geography used in every prompt below, so that all views agree:

- The room is a long rectangle. The kitchen is at one end, the glass entrance door at the other.
- Seen from the kitchen end: the window wall with one row of six red booths is on the left, the long counter with stools is on the right, the aisle runs down the middle to the door.
- The neon sign hangs outside the window wall.
- Two light sources: the warm pendant lamps over the counter, and the red neon outside.

Order to generate: 1 master, 2 reverse, 3 plate, 4 sheet, 5 state, 6 prop. Approve each before the next; later prompts attach earlier images.

---

## 1. Location master - save as `@Diner`

Soul Cinema · generate · nothing attached · aspect ratio the same as your video · highest resolution

```
Create a film still of an empty roadside diner at night, a general three-quarter establishing view with every key object present.

The room is ONE HONEST RECTANGLE, about 6 by 16 metres: the kitchen end is behind the camera, the glass entrance door is at the far end.

On frame left: in the foreground the high back of the nearest red booth and the edge of its table; in the middle ground one row of six red vinyl booths along the window wall, a chrome napkin holder on each table, tall windows above them with rain running down the outside; deep in the background the last booth and the corner where the window wall meets the door wall. Across the centre: in the foreground clean grey linoleum floor; in the middle ground the open aisle between the booths and the counter; deep in the background the glass entrance door onto a dark wet road; this zone serves as open floor for walking. On frame right: in the foreground the near end of a long counter with a white top; in the middle ground a row of fixed chrome stools with red seats along the counter, and behind it the back bar with a steel coffee machine and stacked white cups; deep in the background the far end of the counter beside the door.

The camera stands in the upper corner at the kitchen end, on the counter side, just under the ceiling, looking diagonally down at 45 degrees toward the entrance door. Two walls and the floor in frame, depth written near to far; a 28mm full-frame-equivalent lens, about 65 degrees horizontal field of view; a refined spherical lens, clean rectilinear rendering, distortion is off; the foreground stays true to scale, depth natural, space straight. Everything is in focus from the nearest booth to the door.

Every lumen comes from EXACTLY TWO SOURCES: a row of five small pendant lamps above the counter, warm and soft; one red neon sign outside the window wall. The pendants lay separate pools on the counter top, the stool seats and the first strip of floor, and fade before they reach the booths. The neon is seen from inside only as a red glow through the wet glass; it lies on the booth tables, the window-side seats and the beads of rain. The ceiling, both corners at the kitchen end and the road outside stay dark. Shadow stays shadow.

LOG PICTURE. This frame is ungraded flat log-encoded footage: grey and dull. Every colour is a muted version of itself and keeps its hue. White balance neutral: grey things stay grey. The weave of the vinyl and the grain of the floor stay fine.

LOG TONES. Black things are a lifted dark grey: the dark road outside, the shadowed ceiling and the black rubber feet of the stools sit well above black, in light and in shade, with their detail readable. White things are a dull mid grey: the white counter top, the stacked cups and the napkins sit only a little above middle grey and are the lightest things in the frame; glints on the chrome and on the wet glass stay at that same dull grey. Every tone between them sits close to middle grey, and light and shade on the same thing are one soft step apart.

LOG COLOUR. Coloured things are greyed: the red booths, the red stool seats and the lamp pools on the counter are dusty, greyed versions of themselves, each in its own hue. The neon glow on the glass is a dull dusty red tint.

Red vinyl booth seats, maintained, worn paler at the seat edges. White laminate counter top, wiped clean, rubbed matte where elbows rest. Chrome stool columns with hairline scratches. Grey linoleum floor, clean, with a low even sheen. Window glass with rain in beads and runs on the outside.

The location stands empty of people; any sign of life reads only through wear and the traces of use. The counter top and every table are cleared and wiped. Exactly six booths stand in one row along the window wall.

Focus and textures stay soft and filmic, the detail carried gently, never over-sharpened.

STYLE: Live-action photography, ungraded flat log footage: flat, grey and dull.

Before anything else this frame reads: an empty night diner seen from a high corner at the kitchen end, six red booths on the left, the long counter on the right, the glass door at the far end.
```

Decisions: overview from the kitchen-end corner, 28 mm, two light sources (pendants and neon), sharp from near to far.

---

## 2. Reverse angle - save as `@Diner_reverse`

Seedream · edit · attach the approved master as image 1 · same aspect ratio · 4K

```
@image1: take the design, materials, light and flat grey picture of this exact diner; this new frame sees the same room from the opposite end.

Create the reverse view of the same empty diner at night. The camera now stands in the upper corner at the entrance-door end, on the window side, just under the ceiling, looking diagonally down at 45 degrees toward the kitchen end. Everything is in focus from near to far.

Left and right have swapped. The row of six red booths along the window wall was on frame left; in this view it stands on frame RIGHT. The long counter with its chrome stools and the back bar was on frame right; in this view it stands on frame LEFT. The aisle still runs down the centre, now away from the camera toward the kitchen.

The far wall, never seen before, is the kitchen end: in its middle a steel swing door with one round window, dark behind the glass; to the counter side of it a wide serving hatch, dark inside, with a steel shelf; to the window side a coat rack with empty hooks and a round wall clock.

The light is the same two sources: the five warm pendant lamps above the counter, now on frame left; the red neon outside the window wall, now a dull red glow through the wet glass on frame right. The ceiling and the kitchen behind the hatch stay dark. The diner stands empty of people.

Before anything else this frame reads: the same diner from the door end, counter on the left, booths on the right, the kitchen door at the far end.
```

Decisions: the kitchen wall is new information, so it is described in words (swing door, hatch, coat rack, clock). If the result has to be rebuilt from nothing, write it as a full location prompt in Soul Cinema with the master attached.

---

## 3. Empty plate - save as `@Diner_plate`

Soul Cinema · generate · attach the approved master as image 1 · aspect ratio the same as your video · highest resolution

```
@image1: take the design, materials and light of this exact diner; never its camera position.

Create a film still inside the same empty roadside diner at night, at eye level, looking down the aisle toward the glass entrance door.

On frame left: in the foreground the rounded red back of a booth, close to the camera and soft; in the middle ground the row of red booths under the wet windows; deep in the background the last booth by the door. Across the centre: in the foreground the grey linoleum of the aisle; in the middle ground the open aisle, clear for someone to walk in; deep in the background the glass entrance door, the dark wet road beyond it. On frame right: in the foreground the white counter edge and one chrome stool; in the middle ground the line of stools; deep in the background the far end of the counter.

The camera stands in the aisle at the kitchen end, level with the first booth, at the eye height of a standing adult, looking straight along the aisle at the door. A 35mm full-frame-equivalent view, about 54 degrees; the foreground true to scale.

Every lumen comes from EXACTLY TWO SOURCES: the five warm pendant lamps above the counter on frame right; the red neon sign outside the window wall on frame left. The pendants light the counter top and the stools; the neon lies on the booth tables and the window-side seats. The ceiling and the road outside stay dark. Shadow stays shadow.

LOG PICTURE. This frame is ungraded flat log-encoded footage: grey and dull. Every colour is a muted version of itself and keeps its hue. White balance neutral: grey things stay grey.

LOG TONES. Black things are a lifted dark grey: the road outside, the shadowed ceiling and the dark door frame sit well above black with their detail readable. White things are a dull mid grey: the counter top and the napkins sit only a little above middle grey and are the lightest things in the frame; glints and out-of-focus highlights stay at that same dull grey. Light and shade on the same thing are one soft step apart.

LOG COLOUR. The red booths, the red stool seats and the lamp pools are dusty, greyed versions of themselves. The neon glow is a dull dusty red tint.

ANAMORPHIC LENS. Shot on an anamorphic lens: the focus sits on the third booth table and the stools beside it; the foreground booth back is soft and the door is soft; out-of-focus highlights are tall clean ovals, carried by the two farthest pendant lamps and the rain beads on the door glass; the background melts sideways; focus falls off a little toward the left and right edges; the pendant lamps give a faint short horizontal streak.

The location stands empty of people. The aisle, the tables and the counter top are clear.

STYLE: Live-action photography, ungraded flat log footage: flat, grey and dull.

Before anything else this frame reads: the empty diner at eye level, aisle in the centre, booths left, counter right, the glass door ahead.
```

Decisions: camera in the aisle looking at the door, because that is where Mara comes in; focus on the middle of the room; ovals carried by the far lamps and the rain on the door.

---

## 4. Character sheet - save as `@Mara`

Soul Cinema · generate · nothing attached · wide landscape frame · highest resolution

```
Three studio photographs side by side, a film character sheet of one and the same person: full-body front on the left, full-body back in the middle, close-up portrait on the right; the same real person in all three, consistent across the panels.

She is a night courier in her late twenties, average height, lean and wiry. Short dark hair, cut above the ears, dry and a little uneven on top. Dark brown eyes, straight dark brows. A small pale scar on the chin, just right of centre as we look at her.

Her clothes, layer by layer. Inner layer: a charcoal long-sleeved thermal top with a round neck. Outer layer: a yellow waterproof rain jacket with a hood lying flat on the back, zipped to the chest, hip length, long sleeves with elastic cuffs. Black cargo trousers. Black waterproof ankle boots with thick soles. Everything is dry and clean, worn at the cuffs and the knees.

Left panel: she stands straight facing the camera, arms relaxed at her sides, feet a little apart, head level, eyes into the lens, the whole body in frame from the top of the hair to the soles. The yellow sleeves run unbroken from shoulder to wrist.

Middle panel: the same stance seen from directly behind, the whole body in frame. The hood lies flat between the shoulder blades. The yellow sleeves run unbroken from shoulder to wrist.

Right panel: head and shoulders, three-quarter angle, both eyes back into the lens, the expression quiet and composed, features at rest. The scar on the chin is visible. Visible pores, fine skin grain, the small asymmetries of a living face, unretouched.

The background is a flat neutral mid-grey, even, the same in all three panels. The light on her is one large soft key from the front left, a little fill from the right and a thin back light on hair and shoulders.

LOG PICTURE. Each photograph is ungraded flat log-encoded footage: grey and dull. Every colour is a muted version of itself and keeps its hue. White balance neutral: the grey background stays grey. Pores, hair and the weave of cloth stay fine.

LOG TONES. Black things are a lifted dark grey: the black trousers, the black boots and her dark hair sit well above black with their detail readable. The lightest things in the frame are the lit side of the yellow jacket and the lit skin, and they sit only a little above middle grey. Light and shade on the same thing are one soft step apart.

LOG SKIN. Skin is greyed and keeps its own living hue; lit skin is a muted mid tone, and skin in shade is almost the same tone.

LOG COLOUR. The yellow jacket is a dusty, greyed yellow, still clearly yellow. The charcoal top stays a neutral dark grey.

STYLE: Live-action studio photography, ungraded flat log footage: flat, grey and dull; real skin with pores.

Before anything else this sheet reads: one woman in her late twenties, short dark hair, yellow rain jacket over a charcoal top, a small scar on the chin, dry and clean.
```

Decisions: clean dry base; the hood is down so the hair and neck are readable; the scar has a fixed side.

---

## 5. State: soaked from rain - save as `@Mara_soaked`

Seedream · edit · attach the approved @Mara sheet · same aspect ratio · 4K

```
Edit the image: the same woman, soaked from heavy rain.
TARGET: her hair, skin and clothes in all three panels.
CHANGE: She is soaked through. The short dark hair lies flat and dark against the skull, a few wet strands stuck to the forehead. Drops of water sit on the forehead, cheeks and chin. The yellow rain jacket is wet all over: darker in the folds, beads and thin runs of water on the shoulders, sleeves and hood. The black trousers are darker and heavier below the knee. The boots are wet with a dull sheen.
PRESERVE EXACTLY: the same person: facial structure, eye shape, jawline, expression, apparent age, pores, the small scar on the chin; the wardrobe piece for piece, nothing redesigned; the three panels and their layout; each pose; the flat mid-grey background; the composition, camera angle, light, shadows, grain and the flat grey picture.
INTEGRATION: match the source light, grain, perspective and depth of field; the wet surfaces carry the same soft key as dull grey glints; the background and the floor under her stay dry and even.
ONLY CHANGE: She is soaked through: wet flat hair, water drops on the skin, a wet darkened jacket, wet trousers and boots. 100% identical otherwise.
```

Decisions: one state only (wet); "out of breath" is acting and belongs in the video prompt, not in the sheet.

---

## 6. Prop - save as `@Thermos`

Soul Cinema · generate · nothing attached · square frame · highest resolution

```
A studio photograph of one steel thermos flask, standing upright in the centre of the frame and filling about two thirds of its height, the whole object in focus.

It is a plain cylinder about as tall as a forearm, brushed steel with a fine hairline grain, a dark green band around the middle, and a steel screw cup on top that doubles as the lid. Small dents near the base and a rubbed patch on the band where a hand holds it. It carries no lettering.

The background is a flat neutral mid-grey, even. One large soft key from the front left, a little fill from the right. A soft contact shadow under the base.

LOG PICTURE. This photograph is ungraded flat log-encoded footage: grey and dull. Every colour is a muted version of itself and keeps its hue. White balance neutral: the grey background stays grey.

LOG TONES. The lightest thing in the frame is the lit side of the steel, only a little above middle grey; glints on the steel stay at that same dull grey. The shadow side sits close to it, one soft step apart.

LOG COLOUR. The green band is a dusty, greyed green.

STYLE: Live-action studio photography, ungraded flat log footage: flat, grey and dull.

Before anything else this frame reads: one brushed-steel thermos with a green band and a steel cup lid, on plain grey.
```

---

## 7. Edit - replaces `@Diner`

The master came back with a plate and a coffee cup left on the counter.

Seedream · edit · attach the generated master · same aspect ratio · 4K

```
Edit the image: clear the counter top.
TARGET: the white plate and the coffee cup standing on the counter near its middle, frame right.
CHANGE: Remove the plate and the cup; continuous white counter top where they stood, the same wiped matte surface and the same pool of lamp light.
PRESERVE EXACTLY: the row of six red booths; the stools; the back bar and the coffee machine; the windows and the rain on them; the red glow on the booth tables; every object outside the change: silhouette, dimensions, edges; the composition, camera angle, light, shadows, grain and the flat grey picture.
INTEGRATION: match the source light, grain, perspective and depth of field; the counter top carries the lamp reflection straight through the cleared spot.
ONLY CHANGE: Remove the plate and the cup; continuous white counter top where they stood. 100% identical otherwise.
```

---

## After generating

Save each approved image on Higgsfield as an element under the tag in its heading: `@Diner`, `@Diner_reverse`, `@Diner_plate`, `@Mara`, `@Mara_soaked`, `@Thermos`. A video prompt can then say: "@Mara_soaked comes in through the door of @Diner", with `@Diner_reverse` attached for any shot that looks back toward the kitchen.
