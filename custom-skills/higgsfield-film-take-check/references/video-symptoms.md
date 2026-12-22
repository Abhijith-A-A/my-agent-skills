# Video takes: symptom, likely cause, smallest fix

Open this file when the viewer describes or shows a video take that went wrong. Find the row that matches what is on screen. The cause column is a hypothesis about the prompt or the references: say so to the viewer, then check the prompt for the trigger before you rewrite anything.

Fix types used below:

- **Rewrite**: change the named line of the prompt. Give the new line in full.
- **Delete**: remove words. Nothing is added.
- **Reference**: change, remove or re-scope an attached element.
- **Split / Shorten**: fewer events in the shot, or a second shot.
- **Re-roll**: generate again with the same prompt.

Tags such as `@Mara` stand for the viewer's own elements.

## 1. Who is in the frame

| What you see | Likely cause | Smallest fix |
|---|---|---|
| The face drifts inside a shot or changes between shots | The shot calls the character by name or "she" only. Without the tag the character drifts. | **Rewrite**: put the tag in every shot where the character is visible, at the first mention: `@Mara pushes the door`. Not in every sentence. A tag needs a space on both sides. |
| The costume changes | Costume is described in words only, or clothing words in the text fight the reference. | **Reference**: use a character sheet for costume; in the team's notes a sheet held costume far better than words. **Delete** every clothing word from every block, including the light lines, when the character has a reference. |
| A stranger or a second copy of the character appears | A ban that names the thing ("no other customers"), or an open cast with no count. | **Rewrite** as a closed, positive count: "Exactly one person is in this clip: `@Mara` . Every booth seat is bare red vinyl." Repeat the count once in the closing constraint lines, in the same words. |
| A person who should be in the background vanishes or is weak | They are listed inside a long sentence about someone else, or called "a shape", "small". | **Rewrite**: one sentence per person, in the time range where they are visible: place, pose, side of the frame. Presence is stated from the first frame of each shot they are in. |
| Background people stand like statues | Their activity is written as a state. | **Rewrite** as a task with a route and a result. Do not expect exact background placement from wording alone: it varies take to take. **Re-roll** if only the placement is off. |
| Two similar characters or objects swap | Names alone, or the two share descriptive words. | **Rewrite**: label each at first mention in every shot with one distinguishing feature; give each object a count, a grip and a silhouette; the two descriptions share no words. Use a pronoun only when one person of that gender is in the sentence. |
| A barely visible thing comes out large and detailed | It has a reference attached and a full description. | **Reference**: remove its reference and its name. Describe only what reads at that size: "tiny dark specks move along the far wall". |
| The character stands in the pose from the character sheet | A full-height standing sheet is read as the pose. | **Rewrite** the reference line: "only the look, not the standing pose", and write the pose in each shot. |

## 2. Bodies, hands, skin

| What you see | Likely cause | Smallest fix |
|---|---|---|
| An extra arm, or a limb that grows or shrinks | The body is partly out of frame during a fast move, or speed changes in mid-air. For a body that differs from the norm, nothing in the shot states it. | **Rewrite**: keep the whole body in frame for the move; play airborne moments at real speed; add one line: "limbs keep constant length, joints bend only as real joints do". For an unusual body, give the limb count in every shot and name the owner in every clause. |
| Hands hold the wrong thing, an object doubles, a hand is both full and free | The object has no count, owner or hand. "Hands empty" and "holding" both appear. | **Rewrite**: count, who holds it, which hand, which hand is free, and the moment it changes hands. One route per object for the whole clip. |
| A body passes through a table, a door or another person | Contact is not written. | **Rewrite** the path: what the body goes around, and the contact ("her hip stops against the counter edge"). |
| Plastic, waxy skin | Beauty or quality words: "flawless", "perfect", "ultra-detailed", "8K". | **Delete** them. Keep one plain texture mention, for example in the style line: "Live-action photography; real skin with pores." For shine: "matte, dry". |
| Feet slide, the walk has no weight | Movement is written with no ground contact. Or the camera word is "glide", "creep", "crawl". | **Rewrite** the walk once: "every step lands heel first, the weight transfers through the hips, the toes push off". For a run: "real ground contact on every stride, strides uneven". |
| Hair smears during a fast head shake | At real speed the model cannot finish long hair in a hard shake. | **Rewrite**: the head nods with the body. Keep flying hair for a slow-motion shot. |
| The body morphs in a jump, a flip or a fall | The move is named by an athletic word, or its phases are listed with pauses. | **Rewrite** as "one continuous movement" with the phases in order and the direction of travel. Count phases with a number ("in exactly two short jumps"). If it fails twice, simplify the move. |
| A clumsy fall turns into gymnastics | The word chosen has an athletic meaning. | **Rewrite**: "a clumsy tip-over in constant contact with the floor". |
| Wounds, blood, sweat drops or water beads appear that nobody asked for | A ban named them ("no blood"), or a detail sits in a shared block and spreads to all shots. | **Rewrite** the ban as a visible state: "the skin whole, smooth and dry". Move a one-shot detail into that shot only. |

## 3. Camera

| What you see | Likely cause | Smallest fix |
|---|---|---|
| The camera is dead although the prompt says "handheld" | Adjectives only ("shaky", "breathing"), or words of rest in the camera line: holds, settles, eases, creeps, slowly, gently, barely. | **Rewrite** the camera line: one timed move of the camera body per shot, with a cause in frame and a size. "As the door swings in at 0.8 s the camera takes two steps back, each step dipping the frame." **Delete** the rest words. |
| A smooth floating glide in place of a carried camera | "Creep", "crawl", "glide", or "slow zoom-in" in every shot. | **Rewrite**: "takes three steps at a walking pace"; state the start and end shot size if you want a zoom. |
| A long fast push becomes a weightless flight | One long move with no checkpoints. | **Rewrite** with checkpoints by time, or shorten the approach to a few steps. |
| A tripod, a rig, a camera operator or a flying camera platform appears in the picture | The equipment or the operator is named: tripod, dolly, crane, rig, gimbal, helicopter, "the operator walks". | **Rewrite** with CAMERA or "the frame" as the subject. For a still frame write the result: "the frame keeps its four edges fixed". |
| Everything is frontal and centred | No angle in the shot; "head-on", "centre", "symmetrical" are in the text; or "in the left third" was used. | **Rewrite** in each shot: the angle, and head position in plain words: "her head is left of the middle of the frame". For a three-quarter view: "turned toward the left of the frame, her LEFT shoulder nearest the lens". |
| An "almost frontal" shot comes out fully frontal | The word you are moving away from is still in the prompt. | **Rewrite** with a number and what it shows: "turned about 20° from the lens: the near edge of the counter is larger than the far one". |
| The character turns the wrong way | Body travel, torso facing and gaze are merged in one phrase, or the three-quarter wording contradicts itself. | **Rewrite** as three separate facts: where the body goes, where the torso faces, where the eyes look. |
| The character looks into the lens | The gaze is not written. Or the target is named but is out of frame. | **Rewrite**: a direction in frame terms: "her eyes go along the row of booths, toward the right edge of the frame". |
| A wide lens does not read as wide, a long lens does not read as long | Only the word or the number is given. | **Rewrite** through content: a near object large at the lens for wide; layers, something between camera and subject, compressed depth for long. |
| The camera instructions are followed in shots 1 to 3 and ignored after | In the team's tests, camera and composition written late in a long prompt were often lost. | **Shorten** the prompt, or move a one-line list of every shot's camera near the top. Fewer shots per clip. |
| A specific device never appears | In the team's tests these seldom rendered whatever the wording: a held tilted horizon, a view straight down from above, a face at the frame edge with no space in front of it, a shot over 7 s with no movement at all. | **Change the plan**: choose another device. These did render: a rise from an object to a face, coming out from behind a shoulder, a frame inside a doorway, a focus pull from an object to a face, over the shoulder. |

## 4. Place and references

| What you see | Likely cause | Smallest fix |
|---|---|---|
| The take copies the location image as its frame | The location reference is read as a composition. A wide opening or closing shot invites it. | **Rewrite** the reference line as a positive: "Design reference only: how the place looks. Every shot sees the place from its own viewpoint, different from this image." Open on a tight action, not a wide master. |
| Two looks of the place are glued together | Several location references. | **Reference**: one, at most two. |
| The place looks smaller than it should | The location image is a medium view. Size was given in metres. | **Reference**: a wide or high view. **Rewrite** size against a person: "the counter runs twelve stools long". |
| Left and right flip between shots | Sides are written relative to bodies ("to her left"), or two shots disagree. | **Rewrite** one sentence for the whole clip in frame terms and repeat it in the same words: "`@Mara` stays on the left of the frame, the counter on the right; the camera stays on this side of her." |
| Everyone walks to the same spot, or the reverse view is invented wrongly | The model only knows what the location image shows. | **Reference**: add a reverse-angle image of the place, or **Rewrite**: say in words what is behind the camera in any shot that looks that way. |
| The take repeats the faces and motion of an attached video | A finished take was attached as a reference. Video references are copied closely. | **Reference**: remove it. Use a video reference only on purpose, with its role stated. |
| A close-up texture image takes over every shot | A texture close-up was attached. | **Reference**: one image that shows the thing whole. Describe texture in text. |
| A thing looks different from its image | It is being pushed with more and more description, which inflates it. | **Rewrite** short: "100% as in `@Thermos`" at the place where it is visible. Before describing a small thing, zoom into the reference and check what is really there. |
| Time of day or light is a mix of the image and the text | The text repaints the atmosphere of a locked reference; a named lamp appears. | **Reference**: a new location image at the needed time of day. Light comes from the location image. |

## 5. Timing and order

| What you see | Likely cause | Smallest fix |
|---|---|---|
| Things that should happen together happen one after another | The model lines up parallel events in sequence unless told. | **Rewrite**: "while", "at the same moment": "she pushes the door open and speaks at the same moment, her hand still on the handle". |
| Actions happen in the wrong order | Order depends on "then" inside one long sentence. | **Rewrite** with times, or for one continuous action: "The action, in order: — … — …". Give the wind-up its own earlier time. |
| Pauses, a late line, a swallowed ending | Too many beats in the shot. | **Split**: one or two events per second at most. A shot is one event and its result. |
| The last action does not appear | It is written in the final second. | **Rewrite** its time: the payoff starts at least 2.5 s before the end and the last frame holds it. |
| An event near a cut is skipped | It sits too close to the cut. | **Rewrite**: move it about 1.5 s from the cut (a team working rule, not a law). |
| The action is too fast, rushed | More written than fits the seconds. | **Shorten** the list or lengthen the shot. |
| The action drags, a multi-step move stretches out | Steps are listed as stages with no count. | **Rewrite** with a number: "in exactly two steps". Remove words of rest. |
| Unwanted slow motion, or slow motion that does not hold | "Ramps", "gradually", or a slow-motion label with nothing slow to see. | **Rewrite**: slow motion takes a whole shot and opens at the peak of the move; or one sentence: "snaps to real speed at 6 s". Otherwise state: "every move at its full real speed". |
| A pause appears in the middle of a move | The pose has to change mid-move. | **Rewrite**: start the shot already in the final pose; the body keeps the same speed. |
| The clip opens on people standing still | The first frame is not described as already in action. | **Rewrite** the first-frame line: everyone is mid-action at 0 s. |
| A shot that was written is missing, or extra cuts appear | The first-frame line describes a different shot. Too many events in one shot. The count of shots in the prompt does not match the shot blocks. | **Rewrite** the first frame to match shot 1; one event per shot; make the counts agree. |
| A person "freezes" after a line | "Holds the pose", "freezes". | **Rewrite** the pause as life: she looks, breathes, nods. |
| The character keeps walking out of the scene | No limit on the move. | **Rewrite**: "two steps and stops at the counter". |

## 6. Speech, lips, sound, text

| What you see or hear | Likely cause | Smallest fix |
|---|---|---|
| The line is rattled off | The time window is shorter than the words need. | **Rewrite** the window: plain speech is about 2.5 words per second, slow or weighted speech about 1.8. Add 0.6 to 0.8 s for each full stop inside the line. |
| The last line is missing or cut | It starts too late, or the speaker is off-screen or has their back to the camera. | **Rewrite**: dialogue ends by about 0.8 of the clip length; the last line is spoken facing the camera, close. |
| A line is changed, or the model adds a line | No count of lines. The line sits in a separate block far from its action. | **Rewrite**: the exact line in double quotes inside its shot at its time; state "exactly one spoken line in this clip". |
| The delivery note is spoken aloud | The note runs on after the closing quote. | **Rewrite**: quote first, then the note marked as unspoken: `9.5–13.0s @Mara says: "…" — voice, not spoken: quiet, out of breath`. Double quotes only around spoken words. |
| Lips move on the wrong person, or the listener mouths | Nothing says whose mouth works. | **Rewrite**: "only `@Mara` 's lips move"; for a listener: "mouth closed". Add: "the mouth closes cleanly on the last word". |
| Lips and voice fall apart in slow motion | Speech inside a slow-motion shot. | **Rewrite**: the line at real speed in its own shot. |
| The mouth morphs during laughter | Speech written through laughter, or a bare "she laughs". | **Rewrite**: the line first, the laugh after, in separate time ranges. |
| A silent thought is mouthed | The thought is written like a line. | **Rewrite**: "silent thought, lips closed". No double quotes. |
| The accent is wrong | A nationality or city word pulls its own accent; or the accent was expected to come from the reference voice. | **Rewrite** the accent by its features, or spell the line the way it should sound. |
| The voice is the wrong pitch, age or roughness | Timbre is not controlled by text. | **Reference**: the voice comes from the character's reference. Text holds the words, the windows, the accent and stresses. |
| A flat robot voice | A stack of evenness words: "level", "no spikes", "even". | **Rewrite** as restrained movement: one stress on a named word, one audible breath. |
| Background music nobody asked for | The model adds music by itself. | **Rewrite** the style line to end with: "No music, no music effects, only SFX." Then make sure the word "music" appears nowhere else. Describe the scene sounds in the sound line. |
| A sound that was banned is heard | The ban names the sound ("no gunshot"). | **Rewrite** as a closed list of the sounds that exist: "Sound: rain on glass, the door bell, her breath, the hum of the neon." |
| Subtitles or captions are burned in | An action is tied to a quoted word ("on the word 'here' she looks up"). | **Rewrite**: tie the action to a time: "at 12.4 s her eyes lift". Quotes only around the spoken line. |
| A word is printed on an object | The object is called by a name that can be printed ("the OPEN sign", "PLAY button"). | **Rewrite** by size, material, place: "a red neon tube shape in the window, upper left". |

## 7. Acting and faces

| What you see | Likely cause | Smallest fix |
|---|---|---|
| Overplayed, cartoon emotion; or a dead face | Emotion adjectives ("angrily", "sad", "terrified") in place of what the person is doing. | **Rewrite** as what she wants plus one or two small physical signs: "the chin puckers once and steadies; one swallow". The closer the shot, the smaller the movement. |
| An emotion too big for the moment | The degree was described, not the situation. | **Rewrite** the situation: "a short shout with a smile, head back". |
| Constant blinking | The word "blink" appears many times, or the prompt asks for "a micro-movement every second". | **Delete**: keep the word at most twice in the whole prompt; name one blink at one time if you need it. |
| People sit like logs | Many stillness words: still, frozen, motionless, nobody moves. | **Delete**: at most one stillness word in the prompt. Write what the body is doing. |
| Heads fixed like statues | Nothing is written for the head. | **Rewrite**: "heads ride the breath; turns arrive eyes first". |
| Eyes closed or lowered through a whole line | A relaxed look was written through the lids: "lids soften", "eyes rest". | **Rewrite**: "both eyes open and level, looking past the left edge of the frame; the brow smooths". |
| The gaze is parked on the floor | "Eyes down the whole scene" plus a list of low targets. | **Rewrite**: base state is eyes on the partner or on a target; a drop is a rare event with a time. |
| A listener repeats one tic in every shot | The same reaction is written in two or more shots. | **Rewrite**: each device once; a different reaction per shot. |
| Tiny face acting is lost | Micro-acting was asked of a small figure in a wide shot. | **Rewrite**: in a wide shot the reaction is in the body (a weight shift, a step back). Or make it a closer shot. |
| A metaphor shows up as an object | A simile or metaphor: "as if", "like a", "kings of the night". | **Delete** the comparison; write the plain visible thing. |
| A verb for a body gets acted by the person | A body verb was used for a thing next to a person ("rain spitting off her jacket"). | **Rewrite** with a verb for things: "rain runs off her jacket". |

## 8. Light and look

| What you see | Likely cause | Smallest fix |
|---|---|---|
| Flat, even light everywhere; faces brightened | Light has no source and no dark areas are named. | **Rewrite** a light line per shot: where the source is in frame terms and what it does to the face; name what stays dark. |
| A lamp or the sun appears in the frame | The source was named as a thing inside the picture. | **Rewrite**: place it past a frame edge and say what the light does: "the neon is outside the frame, past its upper left corner; red light falls across the counter from the left". |
| A light effect turns into particles or a glowing stripe | A light metaphor. | **Rewrite** in plain terms: reflections, which surface, which side. |
| Fog, dust or rays that nobody asked for | Atmosphere words scattered through the prompt. | **Delete**: air effects appear once, tied to a source, only if the scene needs them. |
| Stutter, strobing | "No blur", speed lines, chaotic camera. | **Delete** them; ask for natural motion blur with readable poses. |
| A colour comes out as the usual colour | A ban on the usual colour ("not red"). | **Rewrite** the fact itself and remove every word that pulls the usual colour. |

## 9. Between shots

| What you see | Likely cause | Smallest fix |
|---|---|---|
| The action restarts or repeats after a cut | Two shots describe the same phase. | **Rewrite** as a chain: shot 1 ends at state A; shot 2 starts at A and reaches B. |
| An object, a wet jacket or a wound resets after a cut | The changed state is not carried over. | **Rewrite** the next shot's first line with only what changed: "the thermos already stands on the counter by her left hand". |
| "Same as the previous shot" does nothing | The model has no memory of an earlier prompt. | **Rewrite**: every prompt states its own facts in full. |
| A person is suddenly somewhere else | The previous shot did not take them there. | **Rewrite**: start mark, path, stop mark; or say in the first frame that the move is already done. |
