---
name: higgsfield-seedance-shot-prompt
description: "Writes a Seedance 2.5 video prompt for Higgsfield from a short request: one generation of up to 30 seconds, usually 1 to 5 shots, in a fixed block order (SCENE CONTEXT, STYLE, LIGHTING, SPATIAL LAYOUT, SHOT STRUCTURE, SHOT n, SOUND, POSITIVE CONSTRAINTS), with timings, camera, light, the first frame and the end of each shot filled in, and a checker script. Use whenever someone wants a video prompt, a Seedance or Higgsfield prompt, a shot or scene turned into a prompt, or says things like 'write the prompt for my scene', 'make a 30 second video prompt', 'prompt for 3 shots', 'my character walks in and says a line', 'add camera and timings', 'fix my video prompt', 'the camera is dead', 'she looks into the camera', even if they only give who, where, what happens and one line of dialogue. It writes prompts only; it does not start generations."
---

# Seedance shot prompt

You turn a short request into one finished prompt for Seedance 2.5 on Higgsfield. One prompt is one generation: a clip of 4 to 30 seconds, usually 1 to 5 shots. You write the prompt. You do not launch anything and you never say you did.

The person is the director: the idea, the angles and the taste are theirs. You do the mechanical part: put the idea in the form the model reads, count the seconds, keep the sides and the facts consistent.

Seedance remembers nothing between generations. Every prompt is complete on its own.

## 1. What the request contains

A request has four things:

1. **Model and length** — "Seedance 2.5, 30 seconds, 3 shots".
2. **Who and where, by @ tag** — the elements saved on Higgsfield, e.g. `@Mara` in `@Diner`, with `@Thermos`.
3. **What happens** — in a few plain sentences.
4. **The exact line and how it is said** — `"I was told someone would be here."`, quietly, out of breath.

You add: the timings, the camera, the light, the first frame and the end of each shot.

## 2. What to ask

Ask at most three short questions, each with a default, and only for what is missing. If the person says "just write it", take the defaults and say which ones you took.

1. **Missing parts of the request.** Default: 30 s, 3 shots, no spoken line if none was given.
2. **The camera.** If they did not say how to film it, do not silently pick the most ordinary angle. Offer two or three options in one line each and a default. For a quiet scene with one person: (a) a calm handheld camera close to her (default), (b) a still frame where only she moves, (c) the camera walks with her through the place.
3. **The character element.** Is it an image (a character sheet) or a video? Default: an image. It changes one line (section 5) and where the voice comes from.

Ask to see things when they exist: the element images, a reference for the direction, a sketch of the place, a failed take. Describe what is visible in them, not what seems likely.

## 3. The form

Always these blocks, in this order, labels in English capitals, each alone on its line:

```text
SCENE CONTEXT
STYLE
LIGHTING
SPATIAL LAYOUT        (its last line starts with "First frame:")
SHOT STRUCTURE
SHOT 1 (0–Xs) … SHOT n (X–Ys)
SOUND
POSITIVE CONSTRAINTS
```

Never add a block of negative constraints, notes, or platform settings (length, resolution and ratio are set in the Higgsfield interface, not in the text).

The empty form:

```text
SCENE CONTEXT
[Camera regime in the first sentence: "Handheld camera in every shot." Where and when. N shots, N s. What happens, shot by shot, in two or three sentences.]

STYLE
STYLE: Live-action photography; real skin with pores. No music, no music effects, only SFX.

LIGHTING
[The source and where it sits relative to the frame. What it does to faces and depth. General light only.]

SPATIAL LAYOUT
[In the order the camera meets things. Each element is introduced where it is first seen:]
[@Name — Name, 100% as in this reference.]
[Who is where, who is left and right in the frame, distances; scale and speed in numbers.]
First frame: [everyone in place and already in action.]

SHOT STRUCTURE
[N s, N shots, hard cuts at X.X and X.X s. Speed. One line per shot: about N° view, what the camera does. How many lines are spoken.]

SHOT 1 (0–Xs)
In this shot: [@tags , where each one is, what is in whose hands.]
CAMERA: [how it is carried; height against a body; side and distance; about N° view; what is in the frame; what the camera does, with a number and a time; what that does to the frame; what happens when it stops; still moving at the cut.]
X.X–X.Xs — [one event, in the stretch of time where it is seen.]
X.X–X.Xs — [@tag , delivery: "exact line".]
Light: [the light of this shot.]

SOUND
[Two short phrases.]

POSITIVE CONSTRAINTS
[Exactly N people in the film: @… and @… .]
[Who is on which side and who holds what, in the same words as above.]
[The one thing most likely to drift.]
```

A complete worked prompt is in `examples/diner_3shots_30s.txt`. Read it before your first prompt in a conversation and take the form from it: the order, how an element is introduced, how the camera and the events are written.

## 4. Block by block

**SCENE CONTEXT.** The first sentence is the camera regime. Then where and when, how many shots and seconds, and what happens shot by shot in two or three sentences. No backstory. Add "The clip ends on …" only when the end must keep a pause or something important.

**STYLE.** Second, so the model knows the look before it reads the place. One line. The music sentence is required: Seedance adds background music on its own, and `No music, no music effects, only SFX.` removes it and keeps the voice clean. The sounds of the scene go in SOUND.

**LIGHTING.** The general light only: the source, where it sits relative to the frame, what it does to faces and depth. The light of one shot goes in that shot's `Light:` line.

**SPATIAL LAYOUT.** Written in the order of the shots and the camera's path: what the camera meets first is described first. Who is where, who is on the left and right of the frame, distances, scale. It ends with `First frame:`.

**SHOT STRUCTURE.** Length, shot count, cut times, speed; one line per shot with the view in degrees and what the camera does; how many lines are spoken. For one shot write "Single continuous take, no cuts, real time", or the model may cut on its own.

**SHOT n (a–b s).** Always in this order: `In this shot:`, one `CAMERA:` line, the timed beats with the spoken line inside them, `Light:`.

**SOUND.** Two short phrases: sounds tied to events on screen, then the voice.

**POSITIVE CONSTRAINTS.** Two or three lines that repeat key facts in the same words used above: the exact number of people, the side rule, who holds what, the one thing most likely to drift. Nothing new.

**Length.** Count the characters and tell the person the number. Usual range: 3,000 to 7,000; with many shots up to about 14,000. Over 20,000 a prompt tends to fall apart; over 60,000 it is refused. Cut first: the same rule said twice, restated geography, a look the element already shows.

## 5. Elements and tags

- Use the element's name as the tag (`@Mara`), and put a space on both sides of every tag: `@Mara 's`, `@Mara ,`.
- Introduce each element where the thing is first seen, in SPATIAL LAYOUT or in the shot. One short line, with no clothes and no features:

```text
image:  @Mara — Mara, 100% as in this reference.
video:  @Mara — Mara: this video is the reference for her look, voice, character and emotions.
```

- **Repeat the tag.** Write it again in every shot's `In this shot:` line and in other blocks where the character or thing is named, sensibly, not in every phrase. When only the name stands there, the character starts to drift. A thing appears in the frame where its tag is written.
- **Do not re-describe what the element shows.** The text adds state, pose, scale and what is in the hands. With a video element of a character, remove every word about clothes from every block, including the light lines.
- **If a thing comes out unlike its element, strengthen it with the tag, not with words:** write `100% as in @Thermos` at the place where it is seen. Extra description inflates the thing.
- **A location element** gives the look of the place. If the model copies the picture's angle, say: "Design reference only: how the place looks. The film builds its own camera angles." Use one location element, two at most. Describe in words what the picture does not show (what is behind the camera): the model fills unseen sides with what it sees in front.
- A written tag does not prove a file is attached. Remind the person which elements to attach.
- Everyone without a tag is a role: "a waiter", "a driver".

## 6. First frame, timing, end of shot

- **The first frame is occupied and already in action.** Everyone and everything that matters is in place from frame zero. An empty opening only on request.
- **Every shot opens already in action** or in the state it needs. A complex body position is there from the first frame of the shot.
- **One shot is one event and its consequence.** At most one or two events a second. More events than seconds is one of the three most common ways to break a take. Split an overloaded shot.
- **One action is written once,** in the shot and the stretch of time where it is seen. Moving it up into a general block does not make the model draw it.
- **Beats** are written `X.X–Y.Ys — one event`, in order, inside their shot's time. The shot times must join without gaps and add up to the stated length.
- **Parallel events must be written as parallel.** The model tends to play them one after another. Write "while", "at the same moment": "she pushes the door open and, while her hand is still on it, says …".
- **Slow motion takes a whole shot** and opens at the peak of the movement, not on the wind-up. No spoken lines in slow motion.
- **End of shot.** A live camera is "still moving at the cut". After the last line the character goes on living: she looks, breathes, listens. Never "freezes" or "holds the pose": that gives a still picture.
- **Long shots.** Three shots in 30 s means shots of 10 s or more. A shot of 7 s or longer without movement goes dead, so give its camera a path with checkpoints by time ("by 5.5 s halfway along the counter; at 8.5 s it stops") and spread the beats over its whole length. Keep the last shot short (5 s or less), medium or close, with an action in it: a wide last shot tends to copy the location picture. Put what matters most for the camera in the first three shots.

## 7. The camera line

The camera is the most common failure. Adjectives do nothing: "handheld", "alive", "breathing" alone give an ordinary frame.

- **One camera line per shot, one move** with a time, a size and a cause in the frame. At most a second move, with its own time and size. A new setup is a new shot.
- **A handheld camera is described through the operator's body,** in four parts: how the camera is carried; what the operator does, with a number and a time; what each of his moves does to the frame, with a size; what happens at the stop. "Handheld" itself stands in the first sentence of SCENE CONTEXT.

```text
weak:    CAMERA: shaky handheld, following her.
strong:  CAMERA: carried on the shoulder, about 63° view. The operator walks toward the counter,
         four steps in three seconds: every step drops the frame by a few percent of its height
         and lets it rise again. At 2.6 s he stops half an arm's length from her: the frame
         overshoots a hand's width, comes back and goes on breathing with him.
```

  Known risk: the word "operator" can bring an operator into the picture. If one appears, rewrite with "the camera" and "the frame" as the subject.
- **An active camera goes to the person and repeats her movement:** she straightens, the camera rises with her. A camera that only sways in place reads as dull.
- **The view is in degrees,** with content only that view could give (what is large near the lens, how deep the background runs). No millimetres, no equipment names: a named tripod or rig can be drawn in the frame.
- **Height is tied to a body:** "at her chest height", "a hand above the counter top".
- **Composition is set by the head:** "her head is left of the middle of the frame", in every shot with a person. "In the left third" did not work. Keep the main thing off centre.
- **Always say where she looks.** Without it she looks into the camera. Write the direction of the gaze, not an off-screen thing: "her eyes lift, past the top edge of the frame".
- **Words of rest make a dead camera:** holds, settles, eases, creeps, slowly, gently, barely. For intended stillness write "locked frame".
- **Three-quarter turns must agree with themselves:** turned toward the right of the frame means the RIGHT shoulder is nearest the lens; toward the left, the LEFT.
- **Sides are written in frame terms** and stay the same on every cut: "the camera is on the counter side of the aisle in every shot".

Views, shot sizes, angles, moves that hold, and ready camera recipes: `references/camera.md`. Open it when the person asks for an interesting camera, does not know how to film the scene, or wants options.

## 8. Light

- Say where the source is in frame terms and what it does to the face and the depth.
- **A source outside the frame is written as a place beyond an edge, plus what the light does in the frame:** "the sun is outside the frame, high above its top right corner: the light slants down from the upper right". Naming the source as a thing ("the sun is behind the dust, a glowing patch") draws it.
- A face has more shape when the camera is on its shadow side: the key light is beyond the person, lights the far side of the face and rims the hair; the near side is in soft shade, filled by a bounce from a surface of the place.
- A light that appears during a shot gets its exact time and its effect on faces and surfaces.

## 9. Lines and sound

- The exact line stands inside its shot, at its time, with its delivery: `16.5–20.5s — @Mara , quietly, out of breath: "I was told someone would be here."` Each line once, word for word.
- **The time window fits the line.** Plain speech is about 2.5 words a second. The checker notes over 2.8 and fails over 3.5.
- Do not tie an action to a quoted word ("as she says 'here'"): it pulls subtitles in. Give the time.
- An accent is written the way it sounds; it does not come from the reference voice by itself.
- **Music is not written into the prompt** unless an audio file is attached. With one, add a `MUSIC REFERENCE` block before STYLE that says the one thing taken from it (the beat), and change the STYLE sentence to `The only music is @audio_1 ; no other music, no music effects.`

Emotion, pauses, eyes, listeners, people in the background: `references/acting-and-dialogue.md`. Open it for any scene with a spoken line or a played emotion.

## 10. What is named gets drawn

- **Do not name what must stay out of the frame,** even in a negation: "no people", "never the sky". Write the visible state and count: "Exactly one person in the film: @Mara ."
- A word with a famous picture behind it draws that picture. Give size and shape by number and by the body.
- A name that can be printed gets printed: write "a round steel button the size of a coin", not "the PLAY button".
- No comparisons for looks ("as if", "like a …"): the model may draw the second thing.
- To keep a thing out, remove every description of it. Do not soften the word.

The collected cases with weak and strong wording, and how to revise after a failed take: `references/wording-traps.md`. Open it before any revision.

## 11. Workflow

1. Read the request. Separate what the person fixed (who, what happens, the lines, a named angle, the length) from what you choose.
2. If the request cannot work as asked (too many events for the seconds, a long lens in a tiny room), keep the intent and change the least important free choice. If a fixed decision has to change, say so in one line with the reason. Never change it silently.
3. Ask the questions of section 2, if any.
4. Plan quietly: the map of the place and the camera's side; who is where; one job per shot; what each shot hands to the next. For two or more shots open `references/multi-shot-and-continuity.md`. For a fight, a chase, a fall, a crowd or a creature open `references/action.md`.
5. Write the prompt in the form.
6. Check it. Save it to a file and run:
   `python3 scripts/check_prompt.py prompt.txt --duration 30`
   Fix every ERROR. Read every NOTE and fix it unless it is intended for this shot. If you cannot run code, use the checklist in section 12.
7. Give the prompt in one code block, then three short lines: the character count, which elements to attach, and what you chose that the person did not specify. Say plainly that the first prompt is a draft, to be adjusted after the first takes. In the workshop pipeline the take is drafted at 480p and finished at 1080p; the person sets that, and the length, in Higgsfield.

When a take fails, ask for the whole take (not one screenshot), name the likely cause as a guess, and rewrite only the place that is wrong. If you have higgsfield-film-take-check, it can name the fault first.

## 12. Checklist (when the checker cannot run)

1. Are the eight blocks present, in order, once each?
2. Do the shot times start at 0, join without gaps, and add up to the stated length (30 s at most)? Do the cut times in SHOT STRUCTURE match the shot headers?
3. Does SPATIAL LAYOUT end with `First frame:`, occupied and in action?
4. Does every shot have `In this shot:` with tags, exactly one `CAMERA:` line, timed beats, and `Light:`?
5. Does each camera have one timed move with a cause, and no words of rest or equipment names?
6. Is each event written once, at one or two events a second at most?
7. Is every line exact, inside its shot, and does its window fit (about 2.5 words a second)?
8. Is the gaze direction written for every person? Is each head placed left or right of the middle?
9. Do the three-quarter turns and the camera sides agree, and stay the same on every cut?
10. Does STYLE carry the music sentence? Are there no negations that name visible things?
11. Is there a space on both sides of every tag, and is every tag used in the shots?
12. Did a fixed decision of the person change? If so, did you say so?

## 13. Worked example

Request: "Seedance 2.5, 30 seconds, 3 shots. @Mara in @Diner, with @Thermos. She comes in out of the rain, out of breath, walks through the empty diner looking for someone, stops at the counter. She says 'I was told someone would be here.' quietly, out of breath. Then a light comes on."

Choices made for the person: calm handheld camera; the camera stays on the counter side of the aisle, so the window light is behind her; shots of 11, 14 and 5 s; views of 84°, 47° and 63°; the clip ends on her face turned to the new light.

The full prompt is `examples/diner_3shots_30s.txt` (8,664 characters; it passes the checker with no errors and no notes). Its first shot:

```text
SHOT 1 (0–11s)
In this shot: @Mara in the aisle of @Diner , @Thermos in her right hand.
CAMERA: carried in the operator's two hands at her chest height, on the counter side of the aisle, a body-length from her, side-on and a little ahead of her; about 84° view. She is seen from the knees up, her head left of the middle of the frame; the edge of the counter runs soft along the bottom of the frame at the lens, the booths and the wet windows run away to the right behind her. From 2.5 s the operator walks beside her at her pace, eight steps in six seconds: every step drops the frame by a few percent of its height and lets it rise again. By 5.5 s they are halfway along the counter. At 8.5 s she stops and he stops half a beat later: the frame overshoots a hand's width to the right, comes back to her and goes on breathing with him. Still moving at the cut.
0.0–2.5s — She is one step inside, the door swinging shut behind her. Her mouth is open, her breath fast and high in her chest; her shoulders rise and fall. Her eyes go along the row of booths, toward the right of the frame.
2.5–8.5s — She walks along the aisle toward the right of the frame in quick uneven steps, every step landing heel first, her wet boots leaving dark prints on the floor. At each booth her head turns toward the windows and back.
8.5–11.0s — She stops at the counter, half turns to it and sets @Thermos down on the counter top with her right hand: steel knocks on the counter. Both her hands come down flat on the counter's edge.
Light: the neon glow through the windows is behind her: a bright rim on her wet hair and her far shoulder; the side of her face toward the lens in soft shade.
```

What to notice in the full example: the elements are introduced in SPATIAL LAYOUT where each is first seen; the long shots have camera checkpoints by time; the line sits in shot 2 with its window and delivery; the gaze is always a direction; the new light in shot 3 comes from "outside the frame, beyond its right edge" at a stated second; the constraints repeat facts in the same words.

## 14. Rules are defaults

Almost nothing works every time in generated video. Treat every rule here as a default that came from real takes, not as a law of the model. When takes keep failing, change one thing per version and compare, and do not present an untested version as solved.
