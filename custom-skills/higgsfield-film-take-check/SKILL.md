---
name: higgsfield-film-take-check
description: Diagnose a generated image or video take that came out wrong and give the smallest fix. Use when someone describes a bad take, pastes the prompt that made it, or attaches a frame, and says things like "why does this look like AI slop", "the face changed", "extra arm", "plastic skin", "the camera didn't move", "she looks at the camera", "there's music I didn't ask for", "subtitles appeared", "the line is cut off", "lips are off", "it's too fast", "things happen in the wrong order", "should I re-roll or rewrite?", "check my prompt before I generate", "what's wrong with this take". Names the problem from a fixed list of symptoms, points to the likely cause in the prompt or the references, and returns the rewritten prompt line or says to re-roll, change a reference, shorten or split the shot. Also has a pre-flight checklist to run on a Seedance 2.5, Soul Cinema or Seedream prompt before spending credits on Higgsfield, and a rule for when to stop re-rolling.
---

# Film take check

The viewer has a take that looks wrong. You name what is wrong, say what in the prompt or the references likely caused it, and give the smallest change that should fix it. You can also check a prompt before it is generated.

You write diagnoses and prompt lines. You do not launch generations, and you cannot watch a video unless the viewer gives you frames or a description. Say so if it matters.

The workshop pipeline this skill assumes: stills are generated in Soul Cinema and edited in Seedream at 4K; video is Seedance 2.5, one take up to 30 s, drafted at 480p and finished at 1080p. Characters, places and props are saved on Higgsfield as elements and called in the prompt by an @ tag, for example `@Mara`.

## 1. How to run the check

### What you need

Three things, in this order of usefulness:

1. The exact prompt that was sent.
2. What is wrong, with the second it happens ("at about 9 s her face changes").
3. Which elements were attached (which @ tags, any video or audio).

If something is missing, ask at most three short questions, each with a default:

- "Paste the exact prompt you sent. If you can't, describe the shot and I will work from the symptom alone."
- "What do you see, and at which second? Default: I will treat the whole take as affected."
- "Did this exact prompt give a good take before, or did the problem start after an edit? Default: first attempt."

If the viewer gave a frame, describe what is visible in it before you diagnose. One screenshot shows one moment: ask what happens across the take before you name a cause for a motion or timing problem.

### Steps

1. **Name the symptom** in the words of the tables: what is on screen, in which shot or second. Keep the symptom apart from the cause.
2. **Find the trigger in the text or the references.** Read the prompt for the kinds of trigger listed in section 2. Open the table that fits:
   - a video take: `references/video-symptoms.md`
   - a still, a character sheet or an edit: `references/image-symptoms.md`
   - a video problem that may come from a still (place looks small, one composition repeats): the last table in `references/image-symptoms.md`
3. **Choose the fix type** with section 3: re-roll, delete, rewrite a line, change a reference, shorten, or split.
4. **Write the fix.** Quote the old line, then give the new line in full, ready to paste. Patch only the lines the fix touches.
5. **Sweep the rest of the prompt** for phrases that now contradict the fix, and list them for removal. An old phrase in another block can cancel the new line.
6. **Say it is a hypothesis.** The cause you name is your best reading of the text. Only the next take confirms it. Ask the viewer to tell you what the next take did.

### Output format

For each problem, at most five lines:

```text
SYMPTOM: what is on screen, where
LIKELY CAUSE: the word, line or reference (quoted)
FIX TYPE: re-roll / delete / rewrite / change reference / shorten / split
OLD: the line as it is
NEW: the line to paste
```

Then one closing line: what to generate next (for example "draft again at 480p with these three lines changed").

If the viewer asked only for the fixed prompt, give the patched lines and nothing else. If there are several problems, order them by how much of the take they spoil, and change the fewest lines that cover them.

## 2. How fixes go wrong, and the rules that prevent it

The usual mistake: the writer sees the error and adds a stack of "no" and "never" around the word for it. The model reads the word and draws it more. A good patch is usually smaller than the line it replaces.

- **What is named gets drawn.** A ban that names the thing brings the thing. Replace it with the visible state you want: "eyes bare, nothing on her face" for "no glasses"; "exposure stays constant to the final frame" for "no fade to black".
- **Delete before adding.** First remove the phrase that invited the error. Common triggers:
  - an object named inside a ban;
  - a simile or metaphor ("as if", "like a"): the second object may be drawn;
  - a name for a piece of equipment (tripod, rig, crane, operator): it may appear in frame;
  - a word of rest in the camera line (holds, settles, eases, creeps, slowly, gently);
  - a word with a famous picture attached, when you meant a plain shape or size;
  - a name that can be printed on a thing ("PLAY button");
  - a reference with no stated role;
  - a person or object from another shot named in this one;
  - light described in the air and not on surfaces;
  - body direction and gaze merged in one phrase;
  - a word repeated many times (it becomes a tic: "blink", "still").
- **A fix is a rewrite.** The new line holds only the result you want, with no trace of the old version. Write "Three-quarter view, her LEFT shoulder nearest the lens", not "no longer frontal, now three-quarter".
- **One fact, one place.** An action is written once, in the shot and time range where it is seen. A detail that belongs to one shot stays out of the shared blocks, or it spreads to every shot.
- **If the problem was not there before, do not add words.** Compare with the version that worked and remove what was added since. Adding 600 characters to fight a new defect makes the prompt heavier and leaves the trigger in.
- **One fix per defect, one new idea per version.** Separate defects with separate triggers can be patched together. When you are trying a new tactic for one stubborn defect, change only that, or you cannot tell what worked.
- **Do not rewrite the whole prompt for one defect.** Patch the place.
- **Stronger by tag, not by words.** When a thing does not match its element, write "100% as in `@Thermos`" where it is visible. Piling on description inflates the thing.

## 3. Re-roll, rewrite, change the reference, shorten or split

Choose in this order.

1. **Re-roll as is** when you can find no trigger in the text or the references and the prompt passes the pre-flight in section 4. Also when only the exact placement of background people is off: that varies from take to take and wording does not pin it down. Re-roll at 480p. This is the skill's working rule; if the same defect comes back, treat it as a cause in the text.
2. **Delete** when a trigger word is present. Nothing is added.
3. **Rewrite one line** when a fact is missing or self-contradictory: no gaze direction, no camera move, a time window too short, a count left open.
4. **Change the reference** when the take copies an image's composition, pose, light or texture, when the place has the wrong size, or when a thing should barely be visible and comes out large. Words do not outvote an attached image.
5. **Shorten** when the shot has more than one or two events per second, or the dialogue runs into the last fifth of the clip.
6. **Split** when one shot carries two events, or a move needs a pose change in the middle.

Do not suggest extending a finished clip as a way to break up a long shot; the team found it lowers quality. Seedance 2.5 makes a take up to 30 s, so a long shot does not need two prompts for length alone.

## 4. Pre-flight checklist

Run this on a video prompt before the viewer spends credits. Report only the items that fail, each with the line to change. If the viewer has a prompt checker script from another skill, run that first and use this list for what a script cannot judge.

**Who and what**
- [ ] Every character, place and prop that must appear has its @ tag in each shot where it is visible, with a space on both sides of the tag.
- [ ] No person or object from another shot is named in this one.
- [ ] The cast is counted positively where extras would hurt: "Exactly one person is in this clip".
- [ ] Every handled object has a count, an owner and a hand.
- [ ] No clothing words in the text when the character has a reference.

**First frame and end**
- [ ] The first frame is described and is already in action.
- [ ] The first-frame line describes shot 1, not a later shot.
- [ ] The last important event starts at least 2.5 s before the end of the clip.
- [ ] After a line or an action, the person goes on living (looks, breathes). No "freezes", no "holds the pose".

**Shots and timing**
- [ ] Shot times start at 0, run in order with no gaps or overlaps, and end at the clip length.
- [ ] One event and its result per shot. At most one or two events per second.
- [ ] Things that must happen together are joined with "while" or "at the same moment".
- [ ] Each shot starts from the state the previous shot ended in, written in the shot itself. No "same as before".

**Camera**
- [ ] Each shot has one camera move with a time, a cause in frame and a size, or says plainly that the frame is fixed.
- [ ] The camera line has no words of rest and no equipment names. CAMERA or "the frame" is the subject.
- [ ] Each shot with a person says where the head is in the frame and where the eyes look.
- [ ] Sides are written in frame terms ("left of the frame") and agree in every shot.

**Speech and sound**
- [ ] Every line is exact, in double quotes, inside its shot, with a start and end time.
- [ ] The window fits the words: about 2.5 words per second for plain speech, about 1.8 for slow speech, plus 0.6 to 0.8 s per full stop inside the line.
- [ ] Dialogue ends by about 0.8 of the clip length. The last line is spoken facing the camera.
- [ ] Double quotes are used only for spoken words. No action is tied to a quoted word.
- [ ] The style line ends with "No music, no music effects, only SFX." and the word "music" appears nowhere else, unless the viewer wants music.
- [ ] The sound line lists the sounds that exist.

**Words**
- [ ] No ban names the thing it bans. No block of negative rules.
- [ ] No "as if" or "like a". No quality words ("flawless", "8K", "ultra-detailed").
- [ ] No emotion adjectives as direction; each emotion is one or two small physical signs.
- [ ] "Blink" appears at most twice; stillness words at most once.
- [ ] No leftover square brackets from a template. Prompt text is in English; spoken lines may be in any language.
- [ ] Nothing important sits only at the very end of a long prompt. The team's default length is 3,000 to 7,000 characters; the tail of a dense prompt is what gets lost first.

**References**
- [ ] Each attached element has one role. The location image is a design reference, not a frame to copy.
- [ ] One location image, at most two. A reverse-angle image if a shot looks the other way.
- [ ] No finished take attached as a video reference.
- [ ] The time of day in the text matches the location image.

For an image prompt, the short version: no quality words, no bans that name things, no contradictions, one role per reference, colour placed on objects, a clean base sheet with states as separate variants, one change per edit.

## 5. The most common symptoms

Use this for a first answer. The full tables are in `references/`.

| Symptom | First thing to check | First fix |
|---|---|---|
| Face drifts or changes between shots | Is the @ tag in that shot, or only a name? | Put the tag in every shot the character is in. |
| Extra person or a double | A ban that names people; no count. | "Exactly N people in this clip: …" |
| Extra arm, warped limb | Body partly out of frame in a fast move. | Whole body in frame; "limbs keep constant length". |
| Plastic skin | "Flawless", "8K", "ultra-detailed". | Delete; "real skin with pores" once. |
| Camera does not move | Adjectives only; words of rest. | One timed move with a cause. |
| Looks into the lens | Gaze not written. | Eye direction in frame terms. |
| Frontal and centred | No angle; "centre"; "left third". | "Her head is left of the middle of the frame" plus the shoulder nearest the lens. |
| Copies the location image | Reference has no role. | "Design reference only … every shot sees the place from its own viewpoint." |
| Music | No music phrase in the style line. | "No music, no music effects, only SFX." |
| Subtitles | An action tied to a quoted word. | Tie it to a second. |
| Line rattled or cut | Words per second; line too late. | Wider window; end by 0.8 of the clip. |
| Wrong order | Parallel events not marked; "then". | "At the same moment"; times. |
| Ending missing | Event in the last second. | 2.5 s buffer. |
| Too many pauses, late beats | Too many events in the shot. | Split. |
| Overacting or a dead face | Emotion adjectives. | One or two small physical signs. |

## 6. When to stop re-rolling

Re-rolling costs credits and teaches nothing if the cause is in the text.

- **The same defect returns after a re-roll:** stop. Treat it as a cause in the prompt or the references and go to section 1.
- **A fix fails twice the same way:** stop adding words. Redesign the shot: another angle, another shot size, another blocking.
- **Three failures of the same kind:** the problem is in the plan. Try, in this order:
  1. split the shot;
  2. rename the thing (the word itself may be the trigger);
  3. give a second anchor: an image of exactly what you want;
  4. replace a number with a comparison to a body or a fraction of the frame;
  5. replace a stack of bans with one strong positive statement;
  6. change the channel: a voice problem goes to the character's reference, a look problem to the still, a complex body position to a previz video (the higgsfield-previz-to-film skill, if you have it).
- **A device that will not render:** choose another device. See the last row of the camera table in `references/video-symptoms.md`.
- **Draft at 480p until the take is right.** Move to 1080p only for the take you would keep.

A clean checklist is not a result. Only a generated take confirms a fix.

## 7. Worked example

The viewer made a 16 s clip of `@Mara` entering `@Diner` and sent the prompt with this note: "It looks like AI. There's piano music. The camera just sits there. A guy is sitting in a booth. Her skin is like wax. In the second shot she stares at me, and her face looks different by the end. The line is so fast the last word is cut."

The prompt as sent (line labels added):

```text
A  SCENE CONTEXT: Handheld. @Mara , a night courier, comes into the empty @Diner out of the rain to meet someone who is not there.
B  STYLE: Live-action photography, flawless skin, ultra-detailed, 8K.
C  SPATIAL LAYOUT: @Diner : red booths along the windows on the left, the long counter on the right. No other customers, no staff. First frame: the door is opening.
D  SHOT 1 (0–6s) CAMERA: shaky handheld, slowly follows her, then settles.
E  0–6s — @Mara pushes the door open with her shoulder, @Thermos in her left hand, rain running off her yellow jacket.
F  SHOT 2 (6–12s) CAMERA: handheld medium shot.
G  6–12s — Mara walks to the counter and looks for the person she was supposed to meet.
H  SHOT 3 (12–16s) CAMERA: handheld close-up.
I  14.5–16.0s — she says quietly, out of breath: "I was told someone would be here."
J  SOUND: rain, quiet diner ambience.
```

Diagnosis, worst first:

| Symptom | Likely cause (quoted) | Fix type |
|---|---|---|
| A man sits in a booth | Line C: "No other customers, no staff" names customers and staff. | Rewrite |
| Piano music | Line B has no music phrase. Line J leaves "ambience" open. | Rewrite |
| Camera sits still | Line D: adjectives only, plus "slowly" and "settles". Lines F and H have no move. | Rewrite |
| Line too fast, last word cut | Line I: 7 words in 1.5 s is 4.7 words per second, and the window ends on the last frame. | Shorten shots 1 and 2, rewrite |
| Stares into the lens in shot 2 | Line G: "looks for the person" gives no direction, and names a person who is not in the scene. | Rewrite |
| Face differs by shot 3 | Lines G and I say "Mara" and "she" with no tag. | Rewrite |
| Wax skin | Line B: "flawless", "ultra-detailed", "8K". | Delete |

Rewritten lines (A and E stay as they are):

```text
B  STYLE: Live-action photography; real skin with pores. No music, no music effects, only SFX.
C  SPATIAL LAYOUT: @Diner : red booths along the windows on the left of the frame, the long counter on the right. Exactly one person is in this clip: @Mara . Every booth seat and every counter stool is bare red vinyl. First frame: the door is already swinging in, @Mara 's shoulder against it.
D  SHOT 1 (0–4s) CAMERA: carried on the shoulder. As the door swings in at 0.8 s, the camera takes two steps back along the counter, each step dipping the frame; at 3.0 s it stops, the frame overshoots a hand's width and comes back.
F  SHOT 2 (4–8s) CAMERA: walks at @Mara 's side at her pace, a body-length out, each footstep dipping the frame. Her head is left of the middle of the frame.
G  4–8s — @Mara walks along the counter toward the left of the frame. Her eyes go along the row of booths, toward the left edge of the frame, booth by booth. At 7.0 s she stops and sets @Thermos on the counter with her left hand.
H  SHOT 3 (8–16s) CAMERA: close on @Mara 's face, her head right of the middle of the frame. At 8.5 s, as she turns from the booths, the camera takes one step in toward her, the step jolting the frame.
I  9.5–13.0s @Mara says: "I was told someone would be here." — voice, not spoken: quiet, out of breath. Only her lips move; the mouth closes cleanly on the last word. 13.0–16.0s — she breathes hard through the nose, her eyes go once more toward the left edge of the frame and come back.
J  SOUND: rain on the windows, the door closing, her breath, the hum of the neon sign outside.
```

What changed and why:

- C closes the cast with a count and describes the seats as they should look. The word "customers" is gone.
- B carries the music phrase. "Ambience" in J became a list of real sounds.
- D, F and H each have one camera move with a time and a cause. "Slowly" and "settles" are gone.
- Shots 1 and 2 are shorter so the line gets room. The window is 3.5 s for 7 words (2 words per second), it ends at 13.0 s, about 0.8 of the clip, and 3 s remain after it.
- G gives the eyes a direction in the frame and no longer names an absent person.
- The tag is back in shots 2 and 3.
- The opening first frame is already in action.

Sweep: the phrase "to meet someone who is not there" in line A names an absent person. If a stranger still appears in the next take, shorten A to "comes into the empty `@Diner` out of the rain." Leave it for now, so the next take tests the lines above.

Next step for the viewer: draft again at 480p with these lines, then report what the take did.
