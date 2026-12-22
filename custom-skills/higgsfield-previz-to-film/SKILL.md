---
name: higgsfield-previz-to-film
description: Advanced two-pass workflow for Seedance 2.5 on Higgsfield. Mode A (video to previz) writes a prompt that turns the user's own reference video into a grey, untextured 3D-style previz clip with colour-coded mannequins, keeping only the motion, the camera and the cuts. Mode B (previz to film) writes the prompt that renders the finished shot from a previz clip with the user's own character and location (@ tags), keeping the timing and camera of the previz. Use when the user says "previz", "blockout", "animatic", "grey mannequins", "use my video as a motion reference", "copy the camera move from my clip", "I filmed myself, make my character do this", "turn my phone video into a shot", "render my previz", "replace the mannequin with my character", or uploads a rough clip and wants the same movement with their character. The skill writes prompts only; it does not start generations.
---

# Previz to film

A previz is a short clip of a scene made of plain shapes: coloured mannequins for people, grey boxes for
everything else. It is uploaded to the generation as a video and it carries the two things that text
describes badly: the path of the camera and where everyone stands.

This skill has two modes. They are two separate prompts and two separate generations.

- **Mode A — video to previz.** The user has a reference video of a movement or a camera path. You write
  a Seedance 2.5 prompt that rebuilds it as a grey previz and keeps only motion, camera and cuts.
- **Mode B — previz to film.** The user has a previz clip. You write the Seedance 2.5 prompt that renders
  the finished shot from it, with their character and location called by @ tag.

Why two passes: if a video of a real person is used directly as the reference for a new character, the
model keeps pulling back toward the face of the person in the video. Mannequins have no face, so in the
second pass there is no first identity to fight and the character reference takes cleanly.

You write prompts. You do not launch generations and you do not say that you did.

## The source video must be the user's own

The reference video must be footage the user shot or made themselves (a phone recording, their own
rough animation, their own earlier generation), or material they have the rights to use. Say this once
when you start Mode A. If the user wants to use a clip from a film, a series, a game or someone else's
video, do not write the prompt from it. Offer to help them film a quick version of the move themselves:
a phone and a doorway are enough.

## Pick the mode

- The user has a normal video and no previz: Mode A. Tell them Mode B is the next step once the previz
  looks right.
- The user has a grey previz clip (from Mode A, or built by them in a 3D program): Mode B.
- The user wants "my character doing what I do in this video" in one go: explain the two passes in two
  sentences and start with Mode A.

Ask at most three short questions per mode. Each has a default. If the user already answered one in
their message, do not ask it again.

---

## Mode A — video to previz

### Questions

1. **The clip.** "Is this your own footage? How long is it, and does it have cuts?"
   Default: you scan the clip yourself if you can run commands (see below); otherwise the user tells you
   the length and the cut times.
2. **Who and what matters.** "Who in the clip will become your character, and is there an object that
   matters (something carried, a door, a vehicle)?" Default: one hero, coloured orange; no key prop.
3. **Frame.** "Same frame shape as the clip?" Default: yes.

### Step 1 — Scan the clip before writing

Never write a previz prompt from memory of the video. If you can run commands, measure it:

```bash
# size, frame rate, exact length
ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate,duration -of default=nw=1 INPUT.mp4

# hard cuts (start at 0.3; try 0.25 if it finds too few, 0.4 if it fires inside motion blur)
ffprobe -v error -show_entries frame=pts_time -of csv=p=0 -f lavfi "movie=INPUT.mp4,select=gt(scene\,0.3)"

# one frame from the middle of each shot, to look at
ffmpeg -y -v error -ss <t> -i INPUT.mp4 -frames:v 1 -vf scale=720:-1 shot_<t>.jpg
```

Look at the frames. Check that every detected cut is a real hard cut: detectors also fire inside fast
whip moves, flashes and heavy motion blur. List whip moves apart from hard cuts. Round times to two
decimals.

If you cannot run commands, ask the user for the length, the time of each cut, and one sentence per shot
on what the camera does and what the person does. Work only from that.

### Step 2 — Shot map

Before writing, make a small table: shot number / in and out time / what the camera does (size, angle,
move, speed, shake) / where people are and what they do / whose face can be read. For a single take with
no cuts, split it into stretches of 1–3 s. Mark:

- **heroes** (the people who will become characters in Mode B) and background people;
- **key props** that must stay trackable (a bottle, a bag);
- **vehicles, animals, large set pieces**;
- **silhouettes that carry meaning** (a hat, a long coat).

Show the table to the user in two or three lines and go on unless they correct it.

### Step 3 — Design decisions

1. **One flat colour per hero**: BLUE, ORANGE, RED, GREEN. Note the build (adult woman, heavy-set man,
   child). Background people are neutral mid-grey mannequins. Never give two figures the same colour:
   the colours are how Mode B says who is who.
2. **Key props** are plain matte shapes in one flat colour each. WHITE is the usual choice for the main
   prop. No glow, no labels.
3. **Silhouettes that matter become one plain shape that stays on**: a wide hat becomes a grey disc, a
   flying coat becomes a simple flat panel on the mannequin's back. These are stand-ins. Write down what
   each one stands for; Mode B has to name it.
4. **Vehicles** are rounded boxes on cylinder wheels. **Animals and birds** are low-detail shapes on
   their exact paths.
5. **The world** is grey boxes, slabs, flat planes and stepped blocks, at the places and scales of the
   source. No textures, no signs, no decals.
6. **The floor** is a plain grey plane with a thin grid. Do not let the previz keep a realistic-looking
   ground or background: Mode B tends to copy it as it is, and text does not remove it.
7. **No stand-ins for effects.** Dust, debris and small bursts are not drawn in the previz as blocks or
   bumps: the next pass copies them as blocks and bumps. Their look is described in the Mode B text;
   their moment and force can come from a shake of the previz camera.

### Step 4 — Write the prompt

Open `references/template-video-to-previz.txt` and fill it. The order of blocks is fixed:

1. Header and concept: full restyle of @video_1 into a previz; frame shape, length; clear motion matters
   more than a good-looking picture.
2. QUALITY (recap): one paragraph that compresses every rule below.
3. DO NOT BREAK THE SOURCE VIDEO — the first rule: camera paths, staging and edit 1:1, each notable
   camera event and action beat named; from the source take only motion, staging and edit structure.
4. EDIT MAP: the exact cut list, or "one continuous take".
5. RESTYLE: every part of the set mapped to a plain shape.
6. FIGURES: colour-coded heroes with their build; grey background people.
7. KEY PROP (if any).
8. VEHICLES AND ANIMALS (if any).
9. TIMELINE: one anchor line per shot or stretch, with mannequin colours as names.
10. PREVIZ PHYSICS: real weight; rigid shapes stay rigid.
11. LOOK: flat even light, deep focus, very little motion blur, no grade.
12. AUDIO: none.

### Rules for Mode A

- One complete English prompt in one block. The chat around it is in the user's language.
- The only input is the user's own clip. No image references in this pass.
- Cut times in the prompt match the scan exactly. Never add, remove or move a cut.
- Every hero has its own colour; background people are grey.
- State deep focus, flat light and very little motion blur. The previz is for reading motion.
- Say that background people each walk their own way (not cloned, not in step, not sliding) and that
  rigid shapes do not melt or bend.
- State silent audio.
- One generation is up to 30 s. If the clip is longer, split it at a hard cut and write one prompt per
  part.
- Keep in the previz only what Mode B should copy. The model takes body movement from a video very
  strongly and leaves little room to change it in text. If the user plans to change a gesture later,
  tell them to film the clip without it.

### After you give the prompt

Tell the user what to check on the previz, in this order: the number of cuts and their times; the
hardest camera move; where the hero stands and walks. Give them the list of stand-ins (colour = who,
shape = what). Offer Mode B once the previz is right.

---

## Mode B — previz to film

### Questions

1. **Who and where.** "Which character and which location, by @ tag? Which colour in the previz is
   who?" Default: the mapping from Mode A; one character, one location.
2. **What the previz does not show.** "Is there a line, and how is it said? Anything the face should
   do?" Default: no line; calm, attentive face.
3. **Light.** "Time of day and the main light?" Default: as in the location element.

### Inputs

| What | How it is written | Rule |
|---|---|---|
| The previz clip | @video_1 | Drives camera, placement, movement and cuts. Its length counts toward the 30 s of one generation. |
| Character element | its @ tag, e.g. @Mara | Gives identity, clothes, materials. One per coloured mannequin. |
| Location element | its @ tag, e.g. @Diner | Gives the look of the place. |
| Prop element (optional) | its @ tag, e.g. @Thermos | One per coloured prop shape. |

Do not attach the original footage in this pass. It brings back the face of the person in it, which is
the thing the previz was made to remove. If the user adds a still for colour and light, it must show no
readable faces, and the prompt must say that only colour and light are taken from it.

Give the user this table filled in with their files before the prompt.

### What the previz gives and what it does not

- **It gives camera and placement**: where the camera is, how high, how and how fast it travels; where
  each figure is and which way it faces; where each one travels and how fast.
- **Acting is written in text.** The mannequin has no face. Eyes, breath, the line and how it is said
  are written in the shot, at their times.
- **The previz outranks older descriptions.** If the clip differs from what was discussed earlier, write
  the prompt from the clip.
- **You may depart from the previz.** An action, an angle or a timing that the clip does not have is
  written in the stretch of the shot where it is needed. Do not add a sentence about which one wins
  when they disagree.
- **Some things are copied from the clip as they are, and text does not fix them**: a ground or
  background that looks real, and block or bump stand-ins for effects. If the result shows them, the
  previz has to be changed (plain grey floor with a grid, no effect stand-ins), not the prompt.

### Write the prompt

Open `references/template-higgsfield-previz-to-film.txt` and fill it. The order of blocks is fixed:

1. SCENE CONTEXT: camera regime first ("follows the previz @video_1"), where and when, who, what
   happens, number of shots and seconds.
2. PREVIZ: placed before STYLE. First sentence: this is the previz of this exact shot, and how its time
   maps onto the clip (second for second, or stretched evenly). Then one line each for the four things
   taken from it: camera, placement, movement, colour key.
3. STYLE.
4. LIGHTING: one time of day, one direction, one exposure for the whole clip.
5. SPATIAL LAYOUT: in the order the camera meets things; each @ tag introduced where it is first seen;
   then the "First frame" line.
6. SHOT STRUCTURE: length, cuts (the same as the previz), speed, number of lines.
7. SHOT 1, SHOT 2 …: timed events. One event per stretch of time.
8. SOUND.
9. POSITIVE CONSTRAINTS: how many people, who is where, the thing most likely to drift.

### Rules for Mode B

- One complete English prompt in one block.
- **The PREVIZ block holds only what is taken from the clip.** Do not describe the camera again in words
  in the shots. The shots say what happens in the frame and what differs from the previz.
- **Name every stand-in in the colour key**: each colour to its @ tag, each prop shape to its @ tag or a
  plain description, each large box to the real thing it stands for. Shapes and colours are stand-ins;
  only place, path and timing are used. A flat panel on a mannequin's back is a coat, not a cape: say so.
- **The first frame of the film is the first frame of the previz, as a finished picture.** Describe it
  in the "First frame" line with everyone in place and already in action. No reference image supplies
  the framing.
- **Nothing of the grey look survives.** Light and colour are built from the location element and the
  LIGHTING block, not from the previz picture.
- **One time of day for the whole clip**: the same light direction, colour and exposure in every shot. A
  jump in grade between cuts is the most common reason a clip looks generated.
- **Cuts match the previz exactly.**
- **List the time windows where the character's face can be read** and put the identity line there:
  "@Mara, 100% as in this reference".
- **Things on a character reference that must not appear** (a bag, a tool) are excluded by name.
- **Emotion words.** "Glassy eyes", "through tears", "eyes welling" produce crying. If the user did not
  ask for tears, use "calm", "composed", "quiet" and add that the face stays dry.
- **Lens.** If you describe a lens, describe one lens character for the whole clip (for example:
  anamorphic lens, oval bokeh, soft frame edges, sharp centre) and by default no lens flares. Use plain
  properties, not brand names.
- **Bodies keep the weight of the previz**: the same steps, the same shifts of weight. New clothes and
  hair follow that motion. Name the cloth or hair event that matters ("the wet jacket swings once as
  she stops").
- The spoken line is written verbatim, once, with how it is said, at its time.

### After you give the prompt

Give two to four things to check, most likely failure first: the face in its windows; the same light in
every shot; the hardest camera move; body proportions. If one stretch fails, change that one thing in
the prompt and keep everything that worked. Remove any sentence elsewhere in the prompt that now
contradicts the change. Remind the user of the workshop routine: draft at 480p, finish at 1080p.

If the user has `higgsfield-seedance-shot-prompt` or `higgsfield-film-take-check`, they can use them for a plain shot without
a previz, or to review the take. This skill works without them.

---

## Worked example

The user filmed a 10 s phone clip at home. A friend held the phone at chest height inside a room, about
four metres from the door. The user pushed the door open, walked in, stopped, and looked around. They
carried a water bottle in the left hand. It is their own footage. They want the same move with @Mara
entering @Diner.

Shot map (one take, no cuts, 16:9, 10.0 s):

| Time | Camera | Person |
|---|---|---|
| 0.0–1.2 s | handheld, still, chest height, facing the door | door pushed open inward with the right hand |
| 1.2–3.0 s | still | steps in, door swings shut behind |
| 3.0–5.0 s | one slow step forward | three steps toward the lens, stops |
| 5.0–7.0 s | still | head turns left, then right |
| 7.0–10.0 s | creeps forward a little, still moving at the end | faces forward, stands |

Stand-ins: ORANGE mannequin = the person. WHITE cylinder in the left hand = the bottle.

### Mode A prompt (video to previz)

```
Video-to-video full restyle of @video_1 into a clean 3D previz. 16:9 landscape, 10 s. Concept: the exact same clip rebuilt as an untextured 3D animatic — a grey blockout room, one featureless mannequin — while every camera move stays 1:1. This previz will be used as a motion reference for a later generation, so clear motion matters more than a good-looking picture, everywhere.

QUALITY (recap): Motion, staging and edit of the source 100% unchanged — the camera path, its handheld shake and its timing 1:1 with @video_1 ; the world is plain untextured grey blockout with one colour-coded hero (ORANGE = the person who enters) and a plain matte WHITE cylinder in the left hand with no glow; geometry stays rigid and clean. No textures, no photorealism, no lighting mood, no grade, no re-staged action, no changed camera path, no cuts. A crisp, readable 3D previz animatic.

DO NOT BREAK THE SOURCE VIDEO — FIRST RULE (overrides everything): Treat @video_1 as a fully locked base for motion, staging and edit. Keep, frame by frame, 1:1: the camera path and behaviour (the handheld hold at chest height facing the door until 3.0 s, the one slow step forward from 3.0 to 5.0 s, the hold from 5.0 to 7.0 s, the slow creep forward from 7.0 s that is still moving at the last frame) — camera position, shot size, angle, movement, speed, shake and timing; the figure's place, path, gesture and rhythm (the door pushed open inward with the right hand, the step through the doorway, the door swinging shut behind, three steps toward the lens, the stop, the head turn to the left and then to the right, the stand facing forward); and the edit: one continuous take without a cut. No re-staging, no change to the camera path, no added cuts. From the source take ONLY motion, staging and edit structure — no faces, no clothes, no textures, no lighting, no grade. If any new element conflicts with the source motion, the new element is dropped: keeping the source motion always comes first.

EDIT MAP (source, keep exactly): No cuts: one continuous take of 10 s.

RESTYLE — EVERYTHING BECOMES 3D BLOCKOUT: Rebuild the whole world as an untextured previz scene, like the default clay view of a 3D program. The walls are light grey slabs at their exact places in the source; the door is a grey slab that swings inward on its hinge side exactly as in the source and swings shut again; the furniture along the left and right walls is low grey boxes at the source's places and sizes. The floor is one flat grey plane with a thin grid of lines, so the horizon and the speed over the ground can be read. No textures, no signs, no windows with views, no decals — only clean matte shapes with visible hard edges.

FIGURES — PLAIN MANNEQUINS (colour-coded for the next pass): The one person is a smooth featureless artist mannequin — no face, no hair, no clothes, no fingers — that moves with fully human joints and takes the source motion exactly: an ORANGE mannequin, adult woman's build. No other figures.

KEY PROP — PLAIN WHITE MODEL: The bottle is a simple matte WHITE cylinder — no glow, no label; it reads only by its colour against the grey world. It is in the left hand from the first frame to the last, held low at the side, never put down, never changing hands.

TIMELINE (anchors, all as in the source): 0.0–1.2 s — the grey door swings inward, pushed by ORANGE's right hand; ORANGE stands in the doorway. 1.2–3.0 s — ORANGE steps through; the door swings shut behind. 3.0–5.0 s — ORANGE walks three steps toward the lens and stops; the camera takes one slow step forward. 5.0–7.0 s — ORANGE's head turns to the left, then to the right; the body stays facing the lens. 7.0–10.0 s — ORANGE faces forward and stands; the camera creeps forward, still moving at the last frame.

PREVIZ PHYSICS: The mannequin carries real human weight — heel strikes, weight shifting from foot to foot, a small settle of the body on the stop — exactly matching the source. The WHITE cylinder sits steadily in the hand, never floats, never passes through the body. Rigid shapes stay rigid: no melting, no bending geometry, no rubbery limbs, no shape turning into another shape.

LOOK — CLEAN PREVIZ RENDER: Flat even studio light with soft uniform shadows; one neutral light direction for the whole clip; soft contact shadows where the feet and the hand on the door touch a surface. No sun, no atmosphere, no fog, no colour grade, no film grain, no vignette, no lens flares, no depth of field — everything in deep focus. Very little motion blur, so every camera move and body action reads clearly frame by frame. Matte surfaces only. The image is clean, bright and diagnostic — a technical animatic, not a beauty render.

AUDIO: None — a silent clip. No music, no dialogue, no sound effects, no on-screen text.
```

Check on the previz: no cut appeared; the camera holds, steps, holds, creeps at the right times; the
orange figure stops where the person stopped; the floor is plain grey with a grid.

### Mode B prompt (previz to film)

Inputs given to the user: @video_1 = the approved previz; @Mara = character element; @Diner = location
element; @Thermos = prop element. The phone clip is not attached.

```
SCENE CONTEXT
One continuous take on a handheld camera that follows the previz @video_1 . Night, heavy rain. The empty roadside diner @Diner . @Mara , a night courier, pushes the door open, comes in out of the rain, stops in the aisle between the booths and the counter, looks for the person she was sent to meet and finds nobody. One shot, 10 s.

PREVIZ
@video_1 is the previz of this exact shot, in plain grey blocks; the film follows it second for second. Exactly four things come from it.
The camera: its place, height, direction, travel, speed and shake.
The placement: where the figure and every thing is in the frame and which way it faces.
The movement: where the figure travels and how fast.
The colour key: the ORANGE mannequin — @Mara ; the WHITE cylinder in its left hand — @Thermos , built in the film exactly as that reference, at the size of the cylinder; the grey slab that swings — the glass entrance door of the diner; the low grey boxes along the left wall — the row of red booths under the windows; the low grey boxes along the right wall — the long counter with its stools. The grey floor gives the horizon line and its tilt, and the thin lines of its grid give the speed over the ground. Shapes and colours of the previz are stand-ins: only their place, path and timing are used. Nothing of the grey look is kept.

STYLE
STYLE: Live-action photography; real skin with pores. No music, no music effects, only SFX.

LIGHTING
Night, the same in every frame. Warm ceiling lamps over the counter on the right give the main light. Through the rain-streaked windows on the left the neon sign outside throws a soft red glow across the booths and the left side of her face. The doorway behind her is dark and wet. Soft contrast, deep shadows that still hold detail.

SPATIAL LAYOUT
In the order the camera meets them; the places are those of the previz @video_1 .
@Diner — the diner, 100% as in this reference: the glass entrance door in the depth of the frame, in the middle; the row of red booths along the left wall under the windows, rain running down the glass; the long counter along the right wall; the aisle between them runs from the door to the lens. Nobody else is here.
@Mara — Mara, 100% as in this reference: short dark hair, wet from the rain, yellow rain jacket shining with water, the small scar on her chin. @Thermos is in her left hand, held low at her side, from the first frame to the last.
First frame: the camera at chest height in the aisle, four metres from the door; the door is already swinging inward, @Mara in the doorway with her right hand flat on the glass, rain and darkness behind her, the booths on the left and the counter on the right empty.

SHOT STRUCTURE
10 s, one continuous take without a cut, real speed, second for second with the previz @video_1 . One line is spoken, once.

SHOT 1 (0–10 s)
In this shot: @Mara , in the doorway and then in the aisle; @Thermos in her left hand.
CAMERA: as in the previz @video_1 .
0.0–1.2 s — @Mara pushes the door open with her right hand; rain noise comes in with her; water drips from her sleeve.
1.2–3.0 s — She steps inside. The door swings shut behind her and the rain goes quiet. She is breathing hard from running, her mouth a little open.
3.0–5.0 s — She walks three steps up the aisle toward the lens and stops; the wet jacket swings once as she stops. Her eyes are already searching the room.
5.0–7.0 s — She looks to the left, along the empty booths, then to the right, along the empty counter. Her brows draw together a little.
7.0–7.6 s — Her eyes come back to the front, just left of the lens. One breath in.
7.6–10.0 s — @Mara , quietly, out of breath: "I was told someone would be here." After the line her mouth stays a little open; she keeps looking.
Light: warm light from the counter on the right side of her face, the red glow of the neon on the left; the scar on her chin is readable from 5.0 s.

SOUND
Rain on the windows, the door closing, wet footsteps on the floor, the low hum of the diner. Her voice, close and quiet, short of breath.

POSITIVE CONSTRAINTS
Exactly one person in the film: @Mara . The diner is empty: nobody in the booths, nobody behind the counter.
The booths are on the left of the frame, the counter on the right, the door behind her; @Thermos stays in her left hand.
One unbroken take that follows the previz @video_1 second for second.
The face of @Mara is the same in every frame from 3.0 s to the last, 100% as in her reference; her face stays dry apart from the rain in her hair: no tears, no wet eyes.
One line, verbatim, once: "I was told someone would be here."
```

Check on the take: Mara's face from 3.0 s on; the light is the same from the first frame to the last;
the stop at 5.0 s and the head turns land where the previz has them; nothing grey is left in the
picture; the thermos stays in the left hand. Draft at 480p, then finish at 1080p.

## Before you send either prompt

- Is the source the user's own footage? (Mode A)
- Do the cut times and the length match the clip?
- Does every colour and every stand-in shape have a name in the prompt?
- Is the prompt one English block with no real film, person or brand named in it?
- Did you say plainly that you wrote a prompt and did not generate anything?
