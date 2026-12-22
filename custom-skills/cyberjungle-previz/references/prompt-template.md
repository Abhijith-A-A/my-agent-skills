# Prompt structures

Every previz prompt has the same seven parts: a role line for the video, a cast map that translates each block into a real subject, scale, one camera line, a timed beat list, look plus audio, and a keep line. The cast map is what makes the method work; without it the model may keep boxes in the shot.

Rules:
- Open with "Generate a new cinematic film". Never open with "edit", "change" or "remake": that turns the job into a restyle of the grey render.
- Name the camera move once, in 6 to 12 words. Do not re-describe the move in detail; repeating it can fight the reference.
- Every block that appears in the render gets a cast-map line. Refer to blocks by cap colour, colour, shape and position.
- Timeline numbers match the keyed whole seconds in the blocks.

## Master template (Seedance 2.5 omni_reference)

```text
Generate a new cinematic film whose camera, framing and motion follow @Video1 exactly.
@Video1 is a coarse blockout. It gives only camera movement, timing and where each subject is.
Ignore its flat colours, grey surfaces and box shapes: nothing in the final shot is a box.

CAST MAP
- Block with the <cap colour>-topped head = <NAME>, exactly as in @Image1. Red faces = the side he is facing.
- <second block> = <NAME 2>, exactly as in @Image2.
- <colour> <shape> at <NAME>'s chest/hand = <prop>, held naturally in both hands.
- <colour> slab/box = <vehicle or object>, as in @Image3.
- Grey boxes = <location>, as in @Image4 and @Image5.

SCALE: <NAME> 1.75 m; car 4.5 m long; street 12 m wide; towers 60 m.

CAMERA: <move name, 6 to 12 words>, following @Video1.

TIMELINE
0.0-2.0 s: <beat>
2.0-4.0 s: <beat, with the hit or impact on a whole second>
4.0-6.0 s: <beat>

LOOK: photorealistic, shot on ARRI Alexa, <time of day, weather>, Arrival-style muted grade, fine film grain.
AUDIO: <recording-true sound: engines, footsteps, rain, impacts>. <Dialogue line, if any, with the speaker>.
KEEP: natural arms and hands, real faces, no visible blocks, no extra cuts, no camera moves beyond @Video1.
```

## Worked example 1: chase crane-down (action, 8 s)

```text
Generate a new cinematic film whose camera, framing and motion follow @Video1 exactly.
@Video1 is a coarse blockout. It gives only camera movement, timing and positions. Ignore its colours and box shapes.

CAST MAP
- The blue box with a cabin = a black 1980s wedge sports car, as in @Image3.
- The red block inside the car = Mira, the driver, exactly as in @Image1.
- Grey boxes in lanes = slow night traffic; tall grey slabs = wet concrete towers, as in @Image4.

SCALE: car 4.4 m; lane 3.5 m; towers 50 m.

CAMERA: high chase view that cranes down and pushes through the windscreen, following @Video1.

TIMELINE
0.0-3.0 s: overhead behind the car weaving between headlights in the rain.
3.0-6.0 s: camera drops to roof height, rain streaking the lens.
6.0-8.0 s: through the windscreen to a close-up of Mira, eyes on the mirror, jaw set.

LOOK: photorealistic, night, heavy rain, sodium and neon light, Arrival-style muted grade, fine grain.
AUDIO: engine growl, tyres hissing on wet asphalt, wipers, distant siren.
KEEP: real hands on the wheel, no visible blocks, no cuts.
```

## Worked example 2: two-person fight with an orbit (action, 6 s)

```text
Generate a new cinematic film whose camera, framing and motion follow @Video1 exactly.
@Video1 is a coarse blockout of a fight: it gives only camera, timing and body positions.

CAST MAP
- Block with the orange-topped head (left at the start) = Cihan, as in @Image1.
- Block with the white-topped head = the masked guard, as in @Image2.
- Magenta bar at the guard's hip = a steel baton.
- Grey boxes = a rooftop with vents and a water tank, as in @Image3.

CAMERA: half orbit around the two fighters, following @Video1.

TIMELINE
0.0-2.0 s: guard swings the baton, Cihan ducks under it.
2.0-3.0 s: Cihan drives a shoulder into the guard's chest; impact at 3.0 s.
3.0-5.0 s: guard stumbles back into the vent, baton clattering away.
5.0-6.0 s: Cihan straightens, breathing hard, city lights behind him.

LOOK: photorealistic, blue hour, wind, Arrival-style grade, fine grain.
AUDIO: whoosh of the baton, body impact, metal clang on the vent, wind.
KEEP: realistic punches and grips, no extra limbs, no visible blocks.
```

## Worked example 3: drama two-shot (dialogue, 10 s)

```text
Generate a new cinematic film whose camera, framing and motion follow @Video1 exactly.
@Video1 is a coarse blockout. Static camera; the only motion is the seated block standing up at 6 s.

CAST MAP
- Large red block seated on the left = Lonny in worn exosuit armour, as in @Image1.
- Black block kneeling on the right (seen from behind) = the pilot, as in @Image2.
- Thin line with a small yellow cube = a cargo winch hook swaying.
- Grey room with a dark open panel = the bay of a dropship, ramp open to a storm, as in @Image3.

CAMERA: static wide two-shot, no movement.

TIMELINE
0.0-6.0 s: Lonny stares at the open ramp. Lonny: "We're not coming back from this one."
6.0-10.0 s: Lonny stands and walks to the pilot; the pilot does not turn.

LOOK: photorealistic, red interior light, haze, Arrival-style grade, fine grain.
AUDIO: engine rumble, hook creaking, wind through the ramp. Lip-sync to @Audio1.
```

## MAGI-2 differences

- Same template, but drop any start image: MAGI-2 refuses a start frame together with references. Put the look in reference images (up to 10).
- Leave enhance_prompt off so the cast map and timings survive word for word.
- Keep each reference video 30 s or shorter; one previz video per generation is cleanest.
