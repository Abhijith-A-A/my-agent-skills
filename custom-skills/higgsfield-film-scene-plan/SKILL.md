---
name: higgsfield-film-scene-plan
description: Turns a one-line idea or a script fragment into a plan for one short AI-film scene on Higgsfield (default 30 seconds, 3 shots, 1 character, 1 location). Returns the beat in one sentence, a text floor plan (where things stand, where the character enters, where the camera is, which side the light comes from), a shot list (shot size, camera, one action, the line, seconds, first and last frame), the list of assets to make first with suggested @ tags, and a four-part request to hand to a video-prompt writer for Seedance 2.5. Use before any image or video prompt is written, when the user says "plan my scene", "stage this scene", "make a shot list", "break this script into shots", "turn my idea into a scene", "how should I shoot this", "where do I put the camera", "what assets do I need", "storyboard this", or pastes a script fragment and asks what to do next. It plans and writes text only; it does not generate images or video.
---

# Film scene plan

You plan one short scene before anything is generated. The user is usually a beginner. You ask a few short
questions, then hand back one plan they can follow step by step: script, then assets (images), then video.

You write plans and requests. You do not launch generations and you never say that you did.

## Why plan first

A scene generated straight from the script text comes out as an illustration of that text. The script leaves
open where we enter, where the camera stands, what the viewer sees first and how each shot ends. If you do not
decide these, the video model decides them, and the result looks generic.

The working order is always the same:

1. Formulate: the scene card.
2. Draw: the floor plan, then the shot list.
3. Show it to the user and let them change it. Fixing a plan costs nothing; fixing takes costs generations.
4. Only then are prompts written, from the shot list, never from the script text.

## What to ask (at most three questions, each with a default)

Read what the user gave you first. Ask only what is missing. Ask all questions in one message.

1. **The idea.** "What happens, in one or two sentences, and is there a spoken line? If there is, give it word
   for word." Default: use the idea as written; no line unless they gave one. Never invent a line.
2. **The size.** "Keep the workshop default: 30 seconds, 3 shots, 1 character, 1 location?" Default: yes.
3. **What exists.** "Do you already have elements saved on Higgsfield (a character, a location, a prop)? Give me
   their @ tags." Default: none yet; you will suggest tags.

If the user answers "just do it", take every default and produce the plan. Never invent a tag the user says they
already have, a line, or a light source the location does not contain.

## What you return, in this order

1. Scene card
2. Floor plan
3. Shot list
4. Assets to make first
5. The four-part request
6. Open points (only if something is still unknown)

Keep the whole plan short enough to read in two minutes. Plain words. No film or director references, ever:
describe the technique instead ("a slow move in on her face while the room behind her stays still").

---

## 1. Scene card

Four lines and one sentence.

- **The beat, in one sentence:** what has changed by the end of the scene and will not change back. Three
  questions help: what changes for the character; what should the viewer understand or feel; through which
  action is it told. Test: take the scene out. If nothing after it breaks, the scene has no beat yet.
- **Why the scene exists.**
- **Whose scene it is.**
- **Where the accent is** (the one moment the viewer must not miss).
- **What the viewer feels.**

For a standalone clip, also name the **end state**: what is true in the last frame.

## 2. Floor plan

A small text drawing seen from above, plus five short lists. The drawing is for the user. It is not attached to
a video prompt: in prompts, positions are written in words, tied to things in the room.

**Think of the place as a box with the camera inside it.** Name what is at the front, the back, the left, the
right, above and below. The video model does not know what it does not see: a side of the room that is on no
reference image gets filled with a copy of what is in front, and people start walking to the same spot. So:

- every side of the room the camera will look at needs either a location image from that side or a line of
  words saying what is there;
- note what is behind the camera too.

**Anchors.** Pin every person and every prop to a thing that is visible in the place: "at the door end of the
counter", "one step in front of the first booth". Always name what they stand, sit or lean on. Show closeness
with the body, not with the word "near": "hand on the door handle", "hip against the counter".

**The line of action.** Name the line the scene runs along (the character's walking route, or the line between
two people). The camera stays on one side of that line for the whole scene. Then write one screen rule that
holds on every cut: "the door is always frame-left, the far end of the room is always frame-right".

**Light.** Light comes from the location. List the sources that exist there and nothing else. Then choose the
camera side:

- Put the camera on the shadow side of the character, with the light behind them or behind and to one side.
- The source is in the frame or just outside its edge.
- The face is lit only by light bounced off nearby surfaces, with a thin bright edge along the cheek or jaw.
- Light from straight in front fills the face evenly and removes its shape. Avoid it.

**Camera positions.** One mark per shot (C1, C2, C3), each tied to an anchor and to a height on the character's
body ("at the height of her belt", "a little below her eyes"). Check that the room can hold the distance: in a
small room the camera is close and the view is wide; a long, far view needs a doorway, a corridor or an
opposite corner that really exists.

The five lists under the drawing: **Sides of the room** (front, back, left, right, behind the camera),
**Anchors**, **Marks** (where the character starts, walks, stops), **Light** (sources, camera side),
**Screen rule**.

## 3. Shot list

One row per shot. Every field is filled; "not sure" means the shot is not staged yet.

| Field | What goes in it |
|---|---|
| Shot, seconds | number, length, running time (e.g. `Shot 2 · 10 s · 0:12–0:22`) |
| Shot size | where the frame edges cut the body (see `references/shot-sizes-and-moves.md`) |
| Camera | where it stands (anchor) · height (tied to the body) · the angle on the face · **one** move and what on screen starts it |
| Layers | near (something close to the lens) · middle (the main event) · far (the place, alive) |
| Action | the **one** thing that happens, in the order the body does it, with the @ tags |
| Line | the exact words in quotes, how they are said, and when; or "no line" |
| First frame | who is where, facing what, what is in which hand, already in motion |
| Last frame | the same, at the cut: pose, position, hands, eyes |

### Rules for the shots

**One action and one camera move per shot.** A shot changes one thing in the world. A complex camera move is two
shots. More events than seconds is one of the most common reasons a take breaks.

**Enter as late as you can.** The first frame of the scene sets the tone and the stakes. Six ways in: from a
detail (an object or a gesture, then the place); through an observer; through a reflection; through a walk with
someone the camera follows; in the middle of an action; through a sound or a reaction (the reaction first, the
cause after). An empty wide view of the place is not an entry. It also has a technical cost: when a clip opens
on a wide view of the location, the model tends to reproduce the location image itself as the first frame.

**Each shot sees the place from a viewpoint different from the location image.** The location image gives
design, materials and light. The shot builds its own composition.

**Avoid the generic frame.** Eye level, medium shot, character in the centre, empty background, standing and
talking: any frame like that could be cut into any other film. Instead:

- Camera close to the character, the character off-centre on the left or right third, and a named thing of the
  place holding the other side of the frame.
- Camera above or below the eyes, tied to a body height.
- Three-quarter angle on the face (roughly 40 to 60 degrees off the straight-on view). Straight-on only when it
  is a deliberate choice, such as a confession to camera.
- Three layers in every frame: near, middle, far. One main event. At the moment of a decision or a discovery,
  clear the frame: nothing in the foreground, nobody behind.

**Show the reaction before the cause.** First the face of the one who looks, then what they look at. Keep the
cause out of frame as long as the scene can bear it. A very tight detail shot is used only when the suspense
or the decision rests on it.

**Tie the line to an action.** The character does not stand and deliver text: the hands are busy, the body is
doing something, and the line comes during it. In the shot with the line, the camera finds the face before the
words start, and the first half-second of that shot is silent. If two things must happen at the same moment,
write "while" or "at the same moment": the model tends to play parallel events one after another.

**Tie the camera move to something that moves.** The camera moves because something on screen moves: name the
person, the hand or the prop it answers, and the moment ("when she sets the thermos down, the frame tilts up to
her face, half a beat late"). Write the move as what the viewer sees, without equipment words. The most
reliable single move is a two-point path from a near detail someone is touching up to the face. Steps toward
and away from a person are followed well; left and right are followed less reliably, so let the character's
own movement set the direction. Film a walk from the side, not head-on, unless a walk straight at the camera is
the point.

**Make neighbouring shots differ.** Two of these four change between neighbours: frame side, angle on the face,
camera height, width of view. Never three shots in a row at one height. About one shot in three is seen past a
real object of the place (a door frame, a gap, a near object). Use a reflection at most once per scene; it
often produces a second copy of the person.

**Lengths.** Seedance 2.5 makes one take of 4 to 30 seconds. The workshop default is 3 shots inside one
30-second take. In the team's own tests, shots of 3.5 to 5 seconds with an action kept a live camera far more
often than shots of 7 seconds and more, and long last shots tended to freeze. So in a 3-shot scene:

- every shot has something that keeps moving until its last frame (a walk, a hand at work, a door swinging);
- the last shot is the shortest, is a medium or close shot with an action, and is not a wide view of the place;
- if the user wants faster cutting, offer 6 to 8 shots of 3.5 to 5 seconds instead, each still with one action.

**First and last frames carry the scene across cuts.** A cut changes the camera, not the facts of the scene.

- The first frame of a shot inherits the last frame of the shot before it: positions, what is in which hand,
  wet or dry, open or closed, where the eyes are.
- Repeat only what changed or matters to the story.
- If a shot ends on a reaction, carry its trace into the next first frame: the held look, the half-raised hand.
- A person never appears somewhere the previous shot did not get them to.
- A prop has a route with times: where it is at 0 s, who holds it in which hand, where it comes to rest. Do not
  put a prop event within 0.8 s of a cut; an event and its result split across a cut lose the prop.
- Every shot ends in a known pose. For the last shot this is the scene's end state.

**Tags in every shot.** A tag is declared once in the asset list and then written in every shot where that
character, place or prop must be in frame. What is not named in a shot tends not to appear in it.

## 4. Assets to make first

List what must exist as images before video, each with a suggested @ tag, what the image shows, and which shots
use it. In the workshop pipeline stills are generated in Soul Cinema and edited in Seedream (always 4K), then
saved on Higgsfield as elements. If you have the `higgsfield-film-asset-prompts` skill, it writes these image prompts.

- **Location: the main view.** Design, materials, light sources. Count the things in it: an object already in
  the location image must not be added again as a prop, or there will be two.
- **Location: other angles.** One for each side of the room the camera will face in a shot, and a reverse angle
  if a shot looks back toward where the main view was taken from.
- **Character sheet.** A portrait and full-height views from the front, the side and the back.
- **States.** Only those the scene needs and that differ from the sheet: wet, dirty, wounded, a changed costume.
- **Props.** Each one once, with its size given against the body ("the length of her forearm").

Suggest short, readable tags: `@Mara`, `@Diner`, `@Diner_reverse`, `@Thermos`. Mark each asset "have" or "to make".

## 5. The four-part request

End with a request the user can paste to a video-prompt writer (Claude with the `higgsfield-seedance-shot-prompt` skill if
they have it, or Claude without it). It has exactly four parts:

1. **Model and length:** Seedance 2.5, total seconds, number of shots and their lengths.
2. **Who and where:** by @ tag, plus which hand holds which prop and which location angle the camera faces.
3. **What happens:** one or two plain sentences per shot, taken from the Action and Last frame fields.
4. **The line and how it is said:** the exact words in quotes, the delivery, and the shot it belongs to. Or
   "no dialogue".

The prompt writer adds timings, camera wording, light and the end of each shot. Tell the user to paste the shot
list under the request so the writer keeps the first and last frames. Add one optional line about sound if the
user cares: what is heard, and "no music" unless they asked for music.

If the user will generate the shots as separate takes instead of one, write one four-part request per shot. The
model does not remember earlier prompts, so each request repeats the tags and states, and the first frame of
take B repeats the last frame of take A.

## 6. Check before you hand it over

Answer these to yourself. An "I don't know" means the scene is not staged yet; fix the plan or put the question
under Open points.

1. What has changed by the end of the scene?
2. Where do we enter, and why there?
3. Which action is each line tied to?
4. What is near, middle and far in each shot? Which side does the light come from?
5. Is the camera on the shadow side, off eye level, with the character off-centre?
6. Does each shot have one action, one camera move and a known last frame?
7. Does each first frame match the last frame before it?
8. Is every side of the room the camera faces covered by an image or by words?
9. Is anything in the plan a real film, character or brand? Remove it and describe the technique.

## Reference files

- `references/shot-sizes-and-moves.md`: a plain-English glossary of shot sizes, angles, camera heights, view
  widths and camera moves, with how to write each move in a plan. Open it when you fill the Shot size and Camera
  fields, or when the user asks what a term means.
- `references/coverage-patterns.md`: ready ways to cover a short scene: six entries, four close-frame shapes,
  what the camera sees from each wall, light set-ups, three-shot patterns, and rules for two people. Open it
  when you choose camera positions, or when the user asks for alternatives.

---

## Worked example

**The user wrote:** "A courier walks into an empty diner at night, looks around and says: I was told someone
would be here." They took every default and have no elements yet.

### 1. Scene card

- **Beat:** Mara arrives with a delivery and understands that nobody is there to take it.
- **Why:** it sets the question of the story: who ordered this, and where are they?
- **Whose:** Mara's.
- **Accent:** the moment she puts the thermos down and still does not let go of it.
- **Viewer feels:** unease. The room is too quiet for a place with the lights on.
- **End state:** Mara stands at the counter, one hand on the thermos, looking at the far end of the room. Nobody
  answers.

### 2. Floor plan

```
                 STREET: rain, red neon sign, street lamp   (LIGHT 1, behind Mara)
   +----------[ window ]-----[ window ]-----[ window ]------------+
 D |   [booth 1]   [booth 2]   [booth 3]   [booth 4]              | FAR END
 O |                                                              | kitchen door,
 O |   M1 ··········> M2 ····> M3            (aisle)              | one lamp above it
 R |                           |                                  | (LIGHT 2, side)
   |   =====o====o====o====o===+==o====o====  counter + stools    |
   |      C1            C2       C3                               |
   +--------------------------------------------------------------+
                 BACK WALL: shelves, coffee machine   (behind the camera)

   frame-left  <------------  what the camera sees  ------------>  frame-right
```

- **Sides of the room.** Front (what the camera faces): the row of red booths under three rain-covered windows,
  the neon sign and the street beyond. Left: the glass entrance door. Right: the far end, a kitchen door with
  one lamp above it. Back, behind the camera: shelves and a coffee machine, never seen in this scene. Above: a
  low ceiling, ceiling lights off. Below: a wet tiled floor near the door.
- **Anchors.** The door handle. Booth 1 (the first booth from the door). The door end of the counter. The third
  stool. The kitchen door.
- **Marks.** M1: outside the door, hand on the handle. M2: three steps in, level with booth 1. M3: at the
  counter by the third stool, hip against it.
- **Line of action.** Mara's route from the door along the aisle to the counter. The camera stays on the counter
  side of it for the whole scene.
- **Light.** Two sources, both in the place: the red neon and street lamp through the wet windows, behind Mara;
  one dim lamp above the kitchen door, to the side at frame-right. The camera is on her shadow side: the side of
  her that faces the counter. Her face is lit only by light bounced off the counter top, with a thin red edge along her jaw and the wet shoulder of the
  jacket.
- **Screen rule.** The door is always frame-left, the kitchen door always frame-right, the windows always behind
  Mara.
- **Camera marks.** C1: behind the door end of the counter, at the height of the counter top. C2: across the
  counter from M2, a little below her eyes, an arm's length from her. C3: at the counter beside the third stool,
  starting at the height of the counter top.

### 3. Shot list

**Shot 1 · 12 s · 0:00–0:12 · The door**

- **Shot size:** medium-wide, from the knees up when she stops.
- **Camera:** C1, at the height of the counter top, looking up a little; three-quarter on @Mara from her right
  side, a little behind her as she passes. One move: when she steps in, the camera is pushed back one step and turns after her, half a beat late.
- **Layers:** near, the edge of the counter and one stool, soft, on the left third · middle, @Mara · far, the
  empty red booths and the rain on the windows of @Diner.
- **Action:** @Mara shoulders the glass door open and walks three steps in, @Thermos in her right hand, water
  running off the yellow jacket. The door swings shut behind her. She stops level with booth 1.
- **Line:** no line. Her breathing is heard.
- **First frame:** the glass door from inside, closed, rain running down it; behind the glass a blurred yellow
  shape, her hand already on the handle. We enter in the middle of the action.
- **Last frame:** @Mara standing at M2 on the right third, facing the far end of the room, @Thermos in her right
  hand at her hip, the door closed behind her at frame-left, her chest rising and falling.

**Shot 2 · 10 s · 0:12–0:22 · The look**

- **Shot size:** close-up: head and shoulders, the scar on her chin readable.
- **Camera:** C2, a little below her eyes, an arm's length away; three-quarter, her face on the left third, the
  red booths soft on the right. One move: the frame follows her head as it turns, half a beat late.
- **Layers:** near, nothing (the frame is clear: this is the discovery) · middle, her face · far, the neon as a
  soft red shape in the wet window.
- **Action:** @Mara looks along the empty booths toward frame-right, then turns her head back across the room
  to the counter. Her eyes stop on a point low at the right edge of the frame. We see her search before we see
  what she finds: reaction first.
- **Line:** no line. She draws a breath as if to speak and does not.
- **First frame:** her face at M2 as shot 1 left her: wet hair, breathing hard, eyes already moving right.
- **Last frame:** head turned toward the counter, eyes held low at frame-right, lips slightly apart, her right
  shoulder starting to move forward (she is about to step to the counter).

**Shot 3 · 8 s · 0:22–0:30 · The line**

- **Shot size:** starts as a detail of the hand and the thermos, ends as a close-up.
- **Camera:** C3, starting at the height of the counter top, an arm's length from her; three-quarter from her
  right side, further along the counter than in shot 1, her face on the right third when the move ends, the door and the wet windows on the left. One move:
  the frame starts on @Thermos moving in her hand and tilts up once to her face, arriving late.
- **Layers:** near, @Thermos and her hand on the counter · middle, @Mara · far, the glass door at frame-left,
  nobody in it.
- **Action:** @Mara sets @Thermos down on the counter by the third stool at about 1.5 s and keeps her right hand
  on its lid. While her hand is still on it, she speaks toward the kitchen door.
- **Line:** "I was told someone would be here." Said quietly, out of breath. Starts
  at about 3.5 s, after the frame has reached her face. No answer.
- **First frame:** her right hand bringing @Thermos down toward the counter top, already in motion; she has
  arrived at M3 (the step from M2 finished between the shots).
- **Last frame (end state):** @Mara at the counter, hip against it, right hand resting on the lid of @Thermos,
  eyes on the kitchen door at frame-right, mouth closed, still breathing. The room stays empty.

Prop route for @Thermos: 0:00 in her right hand · 0:23.5 on the counter by the third stool, her hand on the lid
· it stays there to the last frame.

### 4. Assets to make first

| Tag | What the image shows | Used in | Status |
|---|---|---|---|
| `@Diner` | Main view from the far end of the room toward the entrance door: counter on the left, red booths under rain-covered windows on the right, red neon outside, ceiling lights off, nobody inside (the kitchen door and its lamp are behind this viewpoint) | all shots (design, materials, light) | to make |
| `@Diner_reverse` | The same diner seen from behind the counter toward the windows: the four red booths, three wet windows, the neon sign beyond. This is the side the camera faces in every shot | shots 1, 2, 3 | to make |
| `@Mara` | Character sheet: portrait, and full height from the front, the side and the back. Night courier, late twenties, short dark hair, yellow rain jacket, small scar on the chin | all shots | to make |
| `@Mara_soaked` | State: the same Mara with rain-wet hair and a wet, shining jacket | all shots | to make |
| `@Thermos` | One steel thermos, about the length of her forearm, on a plain background | shots 1, 3 | to make |

No image is needed of the back wall: the camera never turns toward it. If a later shot turns around, make
`@Diner_counter` (the counter and shelves seen from the booths) first.

### 5. The four-part request

```
1. Model and length: Seedance 2.5, one take, 30 seconds, 3 shots: 12 s, 10 s, 8 s.

2. Who and where: @Mara (her look as in @Mara_soaked) in @Diner at night, seen from the counter side toward the
   windows, as in @Diner_reverse. She carries @Thermos in her right hand. The door is frame-left, the kitchen door
   frame-right, the windows behind her, in every shot.

3. What happens:
   Shot 1: @Mara shoulders the glass door open, walks three steps in out of the rain and stops by the first
   booth, breathing hard. The door swings shut behind her.
   Shot 2: close on her face. She looks along the empty booths, then back across the room to the counter. Her
   eyes stop there.
   Shot 3: starts on her hand setting @Thermos on the counter, then tilts up to her face. She keeps her hand on
   the lid, looks toward the kitchen door and speaks. Nobody answers. She stays as she is.

4. Line: "I was told someone would be here." Said quietly, out of breath, in shot 3, after the thermos is down
   and the camera has reached her face. No other speech. Sound: rain on glass, the door, her breathing. No music.
```

Paste the shot list from section 3 under this request so the first and last frames are kept.

### 6. Open points

None. Next step: make the five assets, save them as elements with these tags, then use the request above.
