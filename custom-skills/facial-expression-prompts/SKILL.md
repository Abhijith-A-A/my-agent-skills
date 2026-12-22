---
name: facial-expression-prompts
description: Write precise, anatomically-grounded facial expression descriptions for AI video generation, based on the Facial Action Coding System (FACS). Use this skill whenever the user wants a character, person, or face in an AI-generated video to show a specific emotion or expression — joy, sadness, anger, fear, surprise, disgust, contempt, or any nuanced/blended feeling (smug, nervous, relieved, holding back tears, etc.). Trigger it whenever a video prompt needs a face to "look happy," "seem worried," "react with shock," "smile genuinely," "smirk," or any phrasing about how a face should feel or emote, even if the user never says "FACS," "expression," or "Action Units." Also use it to fix flat, fake, or generic expressions in existing video prompts. Works for any video generator (Veo, Sora, Seedance, Kling, Runway, etc.) — output is plain descriptive English, never raw AU codes.
---

# Facial Expression Prompts (FACS-based)

## What this does
Most AI video prompts get faces wrong because they say "happy" and hope. This skill translates an emotion into the exact, visible facial-muscle movements that *produce* that emotion on a real face — using the Facial Action Coding System (FACS) — and writes them as clean descriptive English a video generator can actually render.

The key insight from FACS: every human expression is built from ~40 isolated muscle movements called Action Units (AUs). "Happiness" isn't a vibe — it's specifically the cheeks pushing up *and* the mouth corners pulling back, with the warmth showing in the eyes. Name the right movements and the generator nails the feeling. Name the wrong ones (or none) and you get the dead-eyed plastic smile everyone recognizes as AI.

## Hard rule: never output the codes
AU numbers (AU6, AU12…) are your internal reasoning scaffold. Video generators do not understand them. **Every final description must be plain English describing what a camera sees** — "the cheeks lift and the eyes narrow into crescents," never "AU6 + AU12." If a code appears in your output, you've failed.

## Workflow

### 1. Identify the target emotion(s)
Pull the emotion from the user's request — explicit ("make her look disgusted") or implied ("he just got dumped" → sadness, maybe shock first). If genuinely ambiguous, make a sensible choice and state it in one line rather than stalling. If they want a *transition* between feelings, note both.

### 2. Look up the recipe
Read `references/emotions.md` for the AU combination behind the emotion (and blends like smug, nervous, pained). For any AU you need to render precisely, read `references/action-units.md` for the exact camera-visible translation. **Always consult these files** — don't reconstruct the anatomy from memory, the precise muscle movements are the whole value here.

### 3. Decide intensity and authenticity
- **Intensity**: subtle reads as more human; extreme for peak dramatic beats. Translate to degree words ("a faint…", "clearly…", "strongly…"), never letter grades.
- **Genuine vs. fake**: this is the highest-leverage choice. A real smile engages the eyes (cheeks up, crow's-feet, eyes narrowing); a social/forced smile is mouth-only with flat eyes. Decide which the scene needs and build it in deliberately — the eye involvement is usually what separates believable from uncanny.

### 4. Describe the arc, not just the pose (for realism)
A frozen peak expression looks fake. Real faces *move through* an emotion. When the user wants realism or the video is more than a couple seconds, describe the progression:
> "Her neutral expression breaks the instant she reads the message — eyebrows shooting up as her eyes widen, then a beat later the inner brows knot together and the corners of her mouth pull down as it sinks in."

A micro-expression (a half-second leak of the true feeling before a social mask) is a powerful realism tool when the scene calls for concealment.

### 5. Write the description
Top-down, head to mouth: brows/forehead → eyes/lids → nose → cheeks → mouth/lips → (head & gaze if relevant). Flow it as natural prose, not a checklist. Anchor each movement to its visible result. Keep it tight — a dense, specific 2-4 sentences beats a sprawling paragraph.

### 6. Default output format
Give the user, by default:

**The expression block** — the core deliverable, a plain-English description of the face that they can drop into any video prompt.

**A drop-in example** — the same description folded into a minimal complete shot (subject + framing + expression), so they see it working in context. A close or medium shot is almost always right, since the whole point is the face.

**One tuning note** — the single most useful lever for this specific expression (e.g., "dial the eye-narrowing down for a more guarded smile," or "add a half-second of fear before the anger for a more layered reaction").

Don't dump the AU theory on them unless they ask — they want the result. Offer to adjust intensity, make it a transition, or fit it to a specific generator/shot.

## Example

**User:** "I need a prompt where a woman gets surprising good news on the phone and is overjoyed."

**Output:**

*Expression:*
> She freezes mid-sentence as the news lands — eyebrows flying up into high arches, eyes going wide for a held beat. Then it breaks into pure joy: the cheeks push up hard, the eyes crinkle into narrow crescents with crow's-feet at the corners, and a wide open smile pulls the mouth corners up and back. The delight clearly reaches her eyes, not just her mouth. Her free hand drifts up toward her face.

*Drop-in shot:*
> Medium close-up of a woman in her thirties on a phone call by a sunlit window. She freezes as the news lands — eyebrows flying up, eyes wide for a beat — then it breaks into pure joy: cheeks pushing up, eyes crinkling into crescents, a wide genuine smile spreading as her free hand lifts toward her face. Soft natural light, shallow depth of field.

*Tuning note:* The eye-crinkle is what sells it as real joy rather than a posed smile — if you want it even more overwhelming, add a quick glassy shine to the eyes as if she's about to happy-cry.

## Files
- `references/emotions.md` — emotion → AU recipes (7 core emotions + blends like smug, nervous, pained, relief, awe). Start here.
- `references/action-units.md` — the full AU dictionary, each muscle movement translated to camera-visible plain English, plus the intensity scale. Use for precise wording of any individual movement.
