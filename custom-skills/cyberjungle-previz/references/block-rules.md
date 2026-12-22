# Block-out rules

Build every character as two boxes with face-coded colours, every prop as one primitive, and every set as grey boxes at metre scale.

## Characters (two blocks, no arms)

| Part | Adult (m) | Kid (m) | Colours |
| --- | --- | --- | --- |
| Body block | 0.45 W x 0.28 D x 1.45 H | 0.38 x 0.24 x 0.95 | Front red, sides green, back black |
| Head block | 0.22 x 0.24 x 0.26, sat on the body | 0.24 x 0.25 x 0.27 | Front green, sides red, back black; top cap orange (hair) or white (helmet) |
| Seated or crouched | Squash the body to 0.9-1.0 H and push it forward | Same | Same coding |

- Facing the camera reads red, profile reads green, walking away reads black.
- Head-to-body ratio sets the age: a large head on a short body is a kid; a small head on a tall body is a soldier or a big adult.
- Pivot at the feet, so a block can be keyed walking, turning, sitting or ducking with only location, rotation and scale.
- Two characters in one shot keep the same colour code. Tell them apart by cap colour and by position ("the block on the left", "the taller block").
- Animals: a low horizontal body block with a head block at one end, same face coding.
- Fights: animate bodies only (lunge, recoil, fall, spin). Never add arm or leg sticks. Describe punches and grabs in the prompt, timed to the block contact.

## Props and vehicles (one primitive each)

- Hand-held objects: one box or cylinder where the hands would be (case at hip height, parcel in front of the chest), parented to the body so it moves with the character.
- Each prop gets its own loud flat colour so it reads as a separate object and can be named by colour: yellow for cases, tan for parcels, white for phones or paper, magenta for weapons (thin bar).
- Vehicles: a body box plus a cabin box, four black cylinders for wheels if they turn, red squares for tail-lights and a yellow strip for headlights. The lights tell the model which end is the front.
- Interiors seen from inside (car, cockpit): a hollow box frame with window openings, occupants as blocks seen from behind (black).
- Effects (explosions, sparks, glass, dust) are never modelled. Mark the moment with a timed beat in the prompt.

## Sets

- Grey boxes for buildings, walls and furniture; mid-grey ground plane; key floor markings (lanes, parking lines) as thin yellow strips.
- Model only what the camera passes or the characters touch. Background towers can be single slabs; dunes and waves are tilted slabs.
- Keep everything at real scale. The model reads distance and speed from size relations between blocks.

## Animation

- Key every hit, fall, impact and camera whip on a whole second. The prompt repeats the same numbers so sound and effects land on the contact.
- Real-world speed: a runner about 5 m/s, a chase car 15-20 m/s. A block that moves too fast comes back as a warped, smeared person.
- One camera idea per shot. Three or four beats per 15 seconds.
- No camera shake in the previz unless it is wanted in the result; ask for handheld in the prompt instead.
- The first frame should show every key element where possible.

## Render

- Workbench engine, Studio lighting, colour from Material, Shadow and Cavity on, no textures, light grey world background.
- Delivery aspect ratio (16:9 at 1280x720 or 1920x1080, or 9:16), 24 fps, exact shot length (2 to 30 s).
- One H.264 MP4 per shot, not an image sequence. No path lines, axes, camera frustums or overlays in the render.
