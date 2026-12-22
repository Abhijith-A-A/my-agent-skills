# Watch race — full production notes

These production notes document the December 2026 watch project. Scope the file settings, service limits and generation counts below to the scene, models and batches in which they were observed. The evidence labels describe the original session’s inspections. The job was a 45-second smartwatch
commercial filmed as a single continuous take. The camera orbits a driver at a night car meet,
dives onto his watch strap where two miniature cars race, flies through a red coupe's cabin,
follows the miniature cars along the coupe's door and over a bridge, lets a green car pass through
the lens, enters the black miniature car through its rear window, and leaves through the
windshield into the full-size car meet for a closing shot of the hero and the watch.

The take was blocked in Blender 5.1 with primitive shapes (the "previs"). The rendered previs was
then given to a video-to-video model (Seedance 2.5, later Black Falcon) as the reference for
camera path, framing and timing, with a long text prompt saying what each primitive stands for.
A director reviewed every round, both in Blender and in the generated takes, and worked in the
same Blender file in parallel.

Read this chapter before you block a long camera move that a video model has to follow, and again
when generated takes come back with a defect. Sections 2, 8 and 12 are the short version.

## How to read the evidence labels

Every number here carries one of five labels, because they are not equally reliable.

| Label | Meaning |
|---|---|
| **[file]** | Read on 2026-12-17 from the `.blend`, key JSON, script or prompt file, using a background Blender 5.1.2. Nothing was saved, rendered or generated for this chapter. |
| **[audit]** | A number the build script wrote into its audit JSON when it ran, re-read from that JSON on 2026-12-17. |
| **[notes]** | Recorded in the working notes when the work was done. Not re-measured. |
| **[count]** | "N of M" generated takes, counted at the time from contact sheets and zooms. Not recounted, and mostly not judged at playback speed. |
| **[reading]** | My interpretation of what the director meant or why something happened. Not confirmed by them. |

The director’s remarks appear in English translation. Project-relative names identify historical artifacts and code excerpts. The original scenes are separate project files.

Terms used throughout:

- **Take frame**: a frame of the 45 s deliverable, 0 to 1079 at 24 fps.
- **Scene frame**: a frame number inside a Blender scene. The two are different (section 3).
- **Head file**: the separate `.blend` that holds the first 9.1 s of the take.
- **Live file**: the `.blend` the director keeps open and edits by hand.
- **Build copy**: a versioned background copy of the live file that scripts build and render from.
- **Legend**: the part of the prompt that says what each previs placeholder is in the film.
- **Frame width share**: the width of an object as a percentage of the frame width (from its
  bounding box projected to normalised device coordinates).

## 1. The shot and where it stands

Format: 45 s, 1080 frames, 24 fps, previs rendered at 1280x720 with EEVEE, 16 samples, motion blur
on with shutter 0.5 centred on the frame **[file]**.

| Take time | What happens | Frames come from |
|---|---|---|
| 0 to 3.4 s | Night car meet, the camera orbits the hero on curve A | Head file, `CAM_main` |
| 2.9 to 3.6 s | The camera blends from curve A to curve C, toward the wrist | Head file |
| 3.4 to 4.1 s | The hero raises his forearm level across the chest, display up; first line at 3.5 s | Head file |
| 4.2 s | Hand-over from the curve rig to the baked race camera | Head file |
| 5.2 to 9.1 s | Dive onto the strap, then a held chase close behind two box cars (readable from 6.3 s, large from 7 s) | Head file |
| 9.1 s | Seam between the two files | |
| 9.1 to 11.7 s | The push-in continues past the red coupe and in through its right-hand window | Scene frames 1 to 63 |
| 11.7 to 15.8 s | Red coupe cockpit in one arc; the driver speaks to camera from 12.5 to 15 s | Scene frames 64 to 160 |
| 14.8 to 17.5 s | Exit through the driver's window in a single move; the giant-scale set is hidden from the camera from 14.5 s; the bridge appears at 15.1 s | Scene frames 137 to 203 |
| 16 to 31 s | The two miniature cars race along the road and the bridge, bending left; the green car's rear cabin passes through the camera from 20.7 to 24.5 s | Scene frames 166 to 526 |
| 28.5 to 32.1 s | Push-in from far away onto the black car's rear window; the next place is visible only inside the window opening | Scene frames 466 to 552, composited |
| 32.1 s | Hidden world swap at scene frame 552.5 | |
| 32.1 to 36.2 s | Inside the black coupe, now full size and driving at about 28 km/h; wheel-and-watch moment at 34 to 35.2 s; hard brake from 35.7 s | Scene frames 553 to 651 |
| 36.2 to 45 s | Out through the windshield into the car meet, push-in on the hero, forearm raise at 42.8 to 44.1 s with the display up, last line from 43.5 to 44.8 s | Scene frames 652 to 861 |

Times come from the key files and audits (**[file]**, **[audit]**) and from the prompt timeline
(**[notes]**); the 9.1 to 11.7 s row is described from the notes.

**Approved state.** The last previs is v24 (`watch_race_previz_v24_take45.mp4`, 45.00 s, built on
2026-12-06). The director chose generated take 35 with “we take take 35” and
asked for a split-screen of it against the previs, which was delivered with previs v24 on top.
Take 35 came from prompt v31 (`blackfalcon_prompt_v31_red_bridge_window_45s.txt`, 19,749
characters **[file]**). The director never said in so many words that previs v24 itself is
approved; the choice of a take generated from it is the evidence. Section 9 lists the exact files.

## 2. Rules that cost rounds

The following changes responded to problems in this production.

1. Greybox silhouettes and brightness survived generation strongly enough to defeat some written appearance instructions. Update the guide when its geometry encodes the wrong action or shape.
2. Simple black and red car proxies with directional tail lights gave the model more freedom than detailed low-poly cars. Particles were removed from this guide.
3. In the strap chase, the cars read at roughly 12–20 % of frame width for 1.5–2 seconds. The faster, smaller fly-by was lost.
4. The face remained upright on an orbit with bank up to about 28 degrees. A barrel roll caused a visible snap in these takes.
5. A flat transition frame gave the model little to extend. The team gave the eye passage a visible light cue.
6. The director wanted even movement within phases and contrast across them. Forward travel continued through the take.
7. The director’s hand key at frame 145 established a pose to pass through with nonzero velocity.
8. For the rear-window portal, the next location first appeared within the moving aperture.
9. The black car needed to keep driving while the camera lingered on the watch inside it.
10. Camera visibility preserved illumination when the giant set had to disappear from the view.
11. Per-frame bakes used linear interpolation. State switches used constant keys, with world swaps placed between the sampled shutters.
12. State checks protected the director’s live edits while key changes were applied in place.
13. When asked to show five scene ideas, the team delivered five separate clips before incorporating the director’s own alternative.
14. For the final pose, the crew keyed the forearm level and the dial normal up, then checked the result per take.
15. The team used drafts to identify failures before the higher-resolution run when the brief and engine supported it.

## 3. Files, scenes and rigs

### 3.1 Two files, two frame maps

The take is assembled from two `.blend` files. This matters because an edit to the first nine
seconds cannot be shown in the Blender window the director has open.

| Part | File | Scene and camera | Frame map |
|---|---|---|---|
| Take frames 0 to 218 | `watch_race_previz_v34_head_arm.blend` (head file) | `PVZ_watch_race`, range 1 to 480, camera `CAM_main` | head frame = 1 + 157 x take frame / 219 |
| Take frames 219 to 1079 | `watch_race_previz_v26_bridge_watchup.blend` (build copy) and `watch_race_previz_v25_door.blend` (live file) | `PVZ_watch_race`, range 1 to 861, camera `CAM_v12` | scene frame = take frame - 218 |

The head plays 158 scene frames over 219 take frames, so it is rendered on fractional frames
(section 5.19). Keys that were set at take-frame times therefore sit on fractional head frames:
the hand-over keys are at 72.69 and 73.41, which are take frames 100 and 101 **[file]**.

The head file still carries seven camera-bound timeline markers from an older 20-second cut
(`driver_ins2`, `race_after_ins2` and so on) **[file]**. A render script that lets markers switch
the camera will cut to insert cameras in the middle of the take; the take renderer resets them.

The live file was last saved by the director on 2026-12-08 and now also holds two scenes from
another project. Its `PVZ_watch_race` scene matched the build copy on every item compared: frame
range, scene camera, world-swap keys, camera key counts and interpolation, the seven bridge
objects, and the arm keys **[file]**. Always address the scene by name
(`bpy.data.scenes["PVZ_watch_race"]`); the director's window may be on another scene.

`.blend` version numbers (v13 to v36) are not previs numbers (v1 to v24). The previs video names
the previs version; the build copy names the build step.

### 3.2 The take camera and the world swap

`CAM_v12` is the take camera for everything after 9.1 s **[file]**:

- Lens 22 mm, quaternion rotation, parented to the empty `RIG_root`.
- Location and rotation are baked on every frame from 1 to 861, 863 keys per channel, all LINEAR.
  The two extra keys sit at 552.48 and 552.5.
- `clip_start` and `clip_end` are keyed on the camera data with 861 CONSTANT keys each.
  `clip_start` changes 250 times and ranges from 1.18 mm to 0.1 m; `clip_end` takes only the
  values 1500 and 400.

`RIG_root` carries three Copy Transforms constraints, and their influence is what moves the camera
between worlds without touching its own keys **[file]**:

| Constraint | Target | Influence keys |
|---|---|---|
| `follow_car` | `CAR_black` | Always 1 |
| `jump_inside_body` | `BODY_anchor` | One CONSTANT key of 0 (left over from the earlier eye-entry concept) |
| `jump_to_meet` | `FIN_rig_target` | CONSTANT, 0 at frame 1 and 1 at frame 552.5 |

Because the camera's keys are local to `RIG_root`, the whole chase is expressed relative to the
car it follows. Retiming the car does not break the framing, and the swap to the destination world
is a single influence key.

Related objects **[file]**: `CAR_black` has 720 LINEAR keys per channel. `MINI_A`, the miniature
black car, is a copy scaled 0.031 under `MINI_carlocal`. `FINCAR`, the full-size copy that stands
in the destination world, has 404 LINEAR location keys on frames 458 to 861. `MEET_root_scale`,
the root of the human-scale car meet, has a scale of 1500.

### 3.3 The editable curve rig (head file)

The director asked for curves they could animate themselves: “create curves, and I will animate along them through Influence”.
`CAM_main` therefore has this constraint stack, in order **[file]**:

| Order | Constraint | Target | Keys in the head file |
|---|---|---|---|
| 1 | Copy Location `01 path A orbit` | `DOLLY_A_orbit` | Influence 1 |
| 2 | Copy Location `02 path C strap (Influence)` | `DOLLY_C_strap` | BEZIER, 0 at frame 50 and 1 at frame 62 |
| 3 | Track To `03 look at AIM_target` (track -Z, up Y) | `AIM_target` | Influence 1 |
| 4 | Copy Transforms `04 race camera (Influence)` | `CAM_race_onetake` | CONSTANT, 0 at 72.69 and 1 at 73.41 |

The dollies and the aim are empties with Follow Path (`use_fixed_location` on, `use_curve_follow`
off) on three Bezier curves: `CRV_cam_A_orbit` with 8 points, `CRV_cam_C_strap` with 18 and
`CRV_aim` with 20. Their `offset_factor` is keyed. The blend from curve A to curve C is placed
where the two curves coincide, so the influence ramp does not bend the path. Lens (24 to 22 mm and
on) and both clip distances are keyed on the camera data. A text block `CAMERA_RIG_README` inside
the file documents the rig, including the convention "one curve point = one Offset Factor key".

The head set is built at miniature-car scale, which makes the hero about 2.7 km tall. That is why
`clip_start` in the head file starts at 60 and `clip_end` at 300,000 **[file]**.

### 3.4 The one-curve rig with driver tables

The earlier eye-entry branch used one path for the camera and one for the aim, driven by a single 0 to 1
slider. It is still in the file but is not the take camera in v24 **[file]**:

- `CAM_path` is parented to `CAM_rig`. `CAM_rig` has Follow Path on `PATH_camera` (100 points) and
  Track To `CAM_aim`. `CAM_aim` has Follow Path on `PATH_aim` (111 points) and Copy Rotation from
  `UP_world`.
- The custom property `CAM_rig["Influence"]` drives `offset_factor`, roll, `clip_start` and
  `clip_end` through drivers whose F-curves are lookup tables.

The tables exist because arc length is the wrong parameter for such a path: on a 96.8 m path the
macro approach to the eye was the last 0.4 m **[notes]**, so a linear slider would spend almost
all of its travel in the wide shot.

Trap: `fcurve.update()` merges keys that are closer than 0.01 on the X axis. A table of 337 keys
over 0 to 1 collapsed to 85 and put the camera 1.7 m off its path **[notes]**. The fix that is in
the file: store the table over 0 to 1000 (501 keys) and write the driver expression as `v*1000`
**[file]**.

### 3.5 Other cameras in the scene

| Camera | Role |
|---|---|
| `CAM_race_onetake` | Baked camera the curve rig hands over to; 720 LINEAR keys per channel in the build copy **[file]** |
| `CAM_fin_pre_v22` | Equivalent camera in the destination world for the portal pass; 96 LINEAR keys on frames 458 to 553, `clip_start` keyed **[file]** |
| `CAM_driver_ins2/3/4` | Insert cameras from the older cut, not used by the take |

## 4. Interpolation and timing

### 4.1 Which interpolation for which channel

The rule that came out of the project: anything computed is baked per frame and LINEAR, anything
that is a switch is CONSTANT, and BEZIER is kept for the few hand-authored two-key blends.

| Channel | Interpolation | Why |
|---|---|---|
| Baked camera location and rotation, cars, the finale arm | LINEAR, one key per frame **[file]** | The per-frame values are the curve. Bezier handles would add overshoot, and auto-clamped handles flatten speed at every key, which the director reads as "stops at each key". |
| Constraint influence at a camera hand-over | CONSTANT on two neighbouring times **[file]** | A LINEAR ramp between two take frames was sampled by motion blur and smeared one whole frame at 4.2 s. It went unnoticed into a delivered previs **[notes]**. |
| World-swap influence | CONSTANT, on a half frame **[file]** | With a shutter of 0.5 centred on the frame, frame 552 samples 551.75 to 552.25 and frame 553 samples 552.75 to 553.25. A switch at 552.5 is seen by neither. |
| `clip_start`, `clip_end` | CONSTANT on camera data **[file]** | An interpolated clip distance sweeps through geometry. |
| `visible_camera`, `hide_render`, `hide_viewport` | CONSTANT **[file]** | Booleans. |
| Follow Path `offset_factor` in the curve rig | Keyed per point; the first key gets VECTOR handles **[notes]** | With default handles the camera is still at rest on frame 1. |
| Blend between two coincident curves | BEZIER, two keys **[file]** | A smooth ramp is harmless where both paths agree. |
| Lens in the head file | BEZIER, 12 keys **[file]** | Hand-authored. |

At the swap, the camera has a key at 552.48 with its pose in the old parent space and a key at
552.5 with its pose in the new one (the scripts use `EPS = 0.02` **[file]**). Between 552 and
552.48 it interpolates in the old space, and the jump happens inside 0.02 of a frame.

Quaternion keys need two checks. Negate a quaternion whenever its dot product with the previous
frame's is negative, or LINEAR interpolation takes the long way round. And when measuring an
angle, `rotation_difference().angle` reports about 360 degrees for q against -q, so take
`min(a, 2*pi - a)`.

For an intentional hard cut, check the shutter interval on each neighboring frame. The project used a start-position shutter for some cut renders to avoid sampling both sides.

### 4.2 Pace

The director's rule has two halves. Inside one move the speed is even: on a push-in, the 11 to
14 s move "somewhere speeds up, somewhere slows down" and had to be made smooth. Across the take
they want contrast, which they called “a roller coaster”: interiors
stretched, general shots ("slightly boring") sped up, fast, slow, fast, slow, 45 s in total.

Numbers that held:

- The camera never drops to zero. A speed of 0.04 m/s already read as a stop; 0.06 m/s is the
  floor that was used. The last frames creep from 0.25 to 0.016 units per frame, not to zero
  **[notes]**.
- In v18 the black cabin was played at 0.1875 of its original rate and the finale at 1.26 times
  **[audit]**. In v16 the red cockpit was slowed 1.33 times and the turn after the window sped up
  1.37 times **[notes]**.
- An object that fills the frame within 3 frames reads as a flash. Stretch it to about 16 frames
  **[notes]**.
- Plain-colour passages between layers are kept short: they were cut from 1.2 s to 0.7 s
  **[notes]**.
- A smooth surface under a low camera gives no sense of speed. The door got seams and 1500 to
  4500 random specks, denser toward the centre line so that no rectangle shows in the wide shot.
  Regular 4 mm stripes strobed (frame brightness alternating 7 and 25 every four frames), so the
  marks must be irregular **[notes]**.

### 4.3 Time maps

Three time maps were used, all evaluated per take frame into a fractional scene frame:

- A fixed ratio for the head: 157 scene frames per 219 take frames.
- A PCHIP curve through hand-picked pairs of (take seconds, scene frame) for an earlier 16 s take,
  in `make_take_map.py` **[file]**.
- An exponential settle in `build_eye_path.py` that continues the head's rate and then lets it
  decay: `158 + V1F*s + (V0F - V1F)*TAU*(1 - exp(-s/TAU))`, with `V0F = 157/219*24`,
  `V1F = 0.3` and `TAU = 0.42` **[file]**. The old scene nearly freezes while a second rig takes
  over, with no step in rate at the seam.

A clip that contains cuts must be retimed piece by piece and then concatenated, or the cuts smear.

## 5. Mechanisms

### 5.1 Push-in on a small target at an even pace

"Even" was implemented as a constant ratio of speed to remaining distance, so the subject grows by
the same percentage every frame. A floor keeps the camera moving through the surface.

```python
v = math.hypot(k(t) * d, V_MIN)      # V_MIN was 0.024, later 0.06 m/s
```

`k` eases from the incoming value to a constant K. K is found by bisection so that a given
distance is reached at a given time, integrating with a second-order Runge-Kutta step of 1/480 s.
Bisection on the start time did not converge; fix the start and solve for K. In previs v9 the
push started 1.875 s into the path and used K = 1.835 per second, crossing an 8 mm pupil at
5.01 s **[audit]**. The measured ratio went from a range of 1.43 to 2.56 down to 1.76 to 1.93
**[notes]**.

### 5.2 Orbit near the target, bank instead of roll

Tying the orbit angle to the logarithm of distance gave a burst near the target (78 to 49 degrees
in 0.41 s). The spiral table was rebuilt so the orbit is uniform in time, about 37 degrees per
second. Roll became a bell-shaped bank:

```python
roll = RA * smooth(RS, RS + RU, s) * (1 - smooth(RE - RD, RE, s))   # RA = 28 degrees
```

The ramps run for roughly 1.6 to 1.9 s, which brought peak angular acceleration from about 380 to
about 100 degrees per second squared **[notes]**.

### 5.3 One swoop instead of three segments

Orbit, dive and chase were first three segments. Their joins gave a pan burst of 4.5 degrees per
frame and a zoom that stalled. The replacement defines the move relative to the midpoint between
the two cars. The view direction is a spherical interpolation between "toward the orbit dolly" and
"toward the race camera" with a weight that is the normalised integral of
`ss(u/r) * ss((1-u)/r)` with r = 0.28. The logarithm of distance has its own trapezoidal rate that
matches the orbit at the start and the race camera at the end. After the change: zoom at most
8.65 % per frame, turn at most 2.57 degrees per frame, change of turn at most 0.14 degrees per
frame, and no gap at the join **[notes]**.

### 5.4 Held chase behind small objects

The camera rides the cars' own path behind the trailing car. Placed behind the midpoint, one car
left the frame. In `make_base_v8.py` the distance behind grows from 7.8 to 10.2, the height above
the surface (along its normal) drops from 5.5 to 3.8, and the aim sits 2.0 ahead **[file]**. Drive
blend weights by time: driven by distance they produced a burst of 87 degrees per second
**[notes]**. The audit for this move is the frame width share of each car over time.

### 5.5 One arc instead of "down, then back"

The director rejected an axis-by-axis descent: “I don't want a linear, straight down and then back”. Two heading changes with a straight leg
between them still left 10 cm of pure vertical. The fix is a single turn with a trapezoidal
curvature profile, the radius found by bisection (Newton's method diverged). Speed is a sum of
smoothsteps with the cruise value solved so that its integral equals the arc length, and it never
drops below the speed at which the camera crossed the pupil.

### 5.6 Through an opening without "shake": minimum-jerk re-solve of a window

The director named a frame range, “143–188”, and asked for “the very best smooth transition without shake”, because it felt like “unnecessary camera rotations or trajectory”. The move in that
range was a look-around: on leaving the driver's window the camera panned 37 degrees outward and
back with a bank, and its speed went 0.19, 1.14, 0.45 with acceleration steps exactly where three
path segments met.

What replaced it:

- Heading is held. The pan fades out over 14 frames on a smootherstep and never reverses.
- One roll only, starting when the face has left the frame.
- Pitch is a quintic Hermite.
- Position is one minimum-jerk curve between untouched neighbours. Three frames on each side of
  the window stay fixed and the frames between are solved by least squares on third differences:

```python
# fixed: lo-2..lo and hi..hi+2; unknown: lo+1..hi-1   (condensed from build_exit_v19.py)
for r, k in enumerate(range(lo - 2, hi)):
    for off, w in zip(range(4), (-1.0, 3.0, -3.0, 1.0)):
        n = k + off
        if n in idx: A[r, idx[n]] += w
        else:        B[r] -= w * np.array(fixed[n])
sol = np.linalg.lstsq(A, B, rcond=None)[0]
```

Result over scene frames 132 to 211 **[audit]**: peak speed 1.14 to 0.81, peak acceleration 3.05
to 0.86, peak turn rate 103 to 72.1 degrees per second. The edit was wider than the range named
(rotation on 137 to 203, position on 141 to 187) so the joins would be smooth, and the report said
so. Say it whenever you touch frames outside what was asked.

Two related findings. Do not blend in the orientation of an old path while the position still
differs; that produced humps from 44 to 54 degrees per second. Give heading, pitch and roll their
own curves that arrive at the old state with a matching slope, and blend only position. And an aim
fixed on the car's centre is steadier than a floating look-ahead point, which added 45 degrees per
second **[notes]**.

### 5.7 The director's hand key as a via-point

The director set a camera pose by hand at scene frame 145 of the live file (saved as
`user_key_145_v17.json` **[file]**) and dictated the scene around it. The first build locked the
camera on that pose. It was rejected: “it is very abrupt there now, I don't want the camera to actually stop”.

The pose is kept exactly and given a non-zero velocity as a Hermite node, for example
`(FKN, PKEY, (0.022, 0.030, -0.012))`. After the 45-second retime the pose sits at scene frame 280,
which is 20.75 s **[audit]**. If a soft approach means overriding some of their frames before the
key, say how many.

### 5.8 The vehicle keeps driving while the camera is inside

To hold on the watch inside the black coupe, the car had been slowed to 0.6 m/s. The director:
“at second 33 the car is standing still. I would like it to be moving the whole time”.

Method (`v21_core.py`): keep the camera's offset relative to the cabin, define the camera's own
speed profile and integrate it, set the car to that integral plus the offset, then brake with a
Hermite segment. Read the joining speed from the existing curve so that frames before and after
the window are untouched. `compute()` reads state and returns keys; `mutate()` writes them in
place.

Two variants were delivered as a stacked A/B clip **[audit]**:

| | A: slows gently | B: steady, hard brake (applied) |
|---|---|---|
| Car travel | 15.6 m | 30.0 m |
| Car speed | from 14.7 km/h down | about 24 to 29 km/h, then 0.6 km/h by frame 658 |
| Camera speed | 6.04 down to 2.16 m/s | 8.59 down to 6.06 m/s, no dip |
| Peak deceleration | 0.46 g | 1.16 g |
| Windshield crossed at | 36.15 s | 36.23 s |

The first brake in B peaked at 1.55 g; widening the window from frames 642 to 656 out to 638 to
660 gave 1.16 g **[notes]**. For the motion to show in the glass, one mesh along the entrance lane
holds 14 box cars, 20 people and 6 lamp posts. The old prompts had literally said "the pace drops
to a very slow glide" and "the car is rolling slowly forward", and the generations followed that
too.

### 5.9 A car passes through the camera

The director dictated this scene after turning down five offered variants: the overtaking car's
rear cabin passes through the camera, in one rear side window and out the other. While it passes,
the car is slaved to the camera: its axis is parallel to the view direction and the car being
chased stays visible through its windshield. The rear side windows are real openings. Heading is
corrected only after the tail has cleared. The camera is inside for 1.8 to 2.6 s. Take the height
from the window, not from the key: the hand key at 1.34 was above the roof at 1.2, so the camera
was lowered to 0.92 after the key pose **[notes]**. Seedance reproduced the pass in two drafts
**[count]**.

### 5.10 Portal: the new place only inside the opening

First request: “it still appears abruptly there … the environment should come well in advance, not abruptly”. A full-frame
cross-fade, horizon first, was built (v22) and rejected: “No, the location changes only inside. Outside stays as it was … only inside”. My restatement, that the car is a portal, was
confirmed with “Yes, correct”.

Method (v23):

1. Render the same frames a second time in the destination world from an equivalent camera,
   `M_FINCAR * inverse(M_MINI_A) * M_CAM_v12` **[file]**.
2. Render a coverage mask with the same motion blur: black emission on every material, white on
   the objects inside the car, view transform Raw, 8-bit grey PNG. White is whatever is inside, so
   the mask equals the window openings as the camera sees them.
3. Render a third pass with the car's bodywork unlit and its tail light dimmed.
4. Composite per frame with smoothsteps in time (`composite_v23.py`) **[file]**:
   `base = normal*(1-tb) + dark*tb` with `tb` rising over scene frames 480 to 520, and
   `out = base*(1 - M*tp) + destination*M*tp` with `tp` rising over 466 to 478.

```
[3:v]format=gbrp,lutrgb=r=val*tp:g=val*tp:b=val*tp[m];[a][b]blend=all_expr='A*(1-tb)+B*tb'[base];[base][c][m]maskedmerge
```

The composite exists only in the rendered frames. The viewport and the live file do not show it,
and the report must say so.

Limit of the technique: on a push-in from far away the opening covers 0.4 % of the frame 3.5 s
before entry, 2.7 % one second before and 37 % a quarter of a second before **[notes]**. "In
advance" therefore reads only in the last second (in previs v23 the destination is readable from
31.2 s) unless the approach is framed closer.

**The pale band.** In the same note the director pointed at “some kind of harsh glare” at second 32. The coupe's lit rear deck and roof edge were sweeping through the
frame. The bodywork was excluded from the overhead lights with light linking
(`link_state = "EXCLUDE"`) and the tail light dimmed to 1.5 %. Frame brightness across the entry
went 74, 29, 65 with no spike **[notes]**.

### 5.11 The next space shows through at rising opacity

For the earlier eye-entry concept the director asked that the brain already show through the eye
"at the level of opacity" before the camera enters. Pass B is rendered with the world jump forced
on and pasted into pass A inside the pupil disc. The mask is analytic: a ray from the camera
matrix to the pupil plane, `(1 - smoothstep((r/R - 0.80)/0.18)) * alpha`, with `alpha` rising over
the frames. All five drafts reproduced it **[count]**, two of them half a second late.

### 5.12 Hidden world swap in the glass

The mechanism is in section 3.2 and 4.1: Copy Transforms on the rig root, CONSTANT influence on a
half frame, and a camera pose that is continuous in velocity relative to the car on both sides.
In the destination world a full-size copy of the car stands exactly where the miniature was in the
camera's frame of reference. The frame-to-frame change at the swap went from 21.2 to 6.6 against
3.4 to 4.5 on neighbouring frames **[notes]**.

Trap from the first version (v15), which showed the destination in the miniature's windshield as a
baked EXR still: moving the car's start made the still stale and the windshield popped. From v22 the destination came from a second render pass sampled at the corresponding pose. Rerender that pass and its matte after changes to the moving car or cameras.

For a cut hidden by full-frame occlusion, the team matched a card’s projected shape and brightness in both sets and switched during the occlusion. An emission-dominated card reduced the risk of lighting changes. Place the switch outside the shutter interval of the last source frame and first destination frame. Test any blank frame in the generation guide: in the eye passage, darkness obscured the transition.

### 5.13 One world at two scales

The human-scale car meet is built at a scale of 1500 around a watch the size of a car, under one
root empty (`MEET_root_scale`) **[file]**. Lights are not parented into that scale: position is
multiplied by K, energy by K squared and radius by K. Irradiance at giant scale is about
P / (4 pi^2 r^2), on the order of 4e7 W from 600 units **[notes]**.

The opposite case is the miniature: a scaled copy of the whole car under an empty, with every pose
computed through `a2c(f, p) = car_path(f) + R @ (p * K)`, K = 0.031 **[file]**. Replaying the
original approach to the window through that transform gives a seamless scale jump. Remove the
miniature's headlights, or the black car turns pink.

### 5.14 Near clip from clearance

```python
clip_start = min(0.02, max(K * 0.01, 0.25 * d))     # d = distance to the nearest surface
```

Key it CONSTANT on the camera data, one key per frame. Do not switch `clip_end` for convenience:
going from 400 to 60 popped distant objects, while 400 with a near clip of 0.31 mm rendered the
same **[notes]**. After retiming a dive, re-key the clip, because the old clip keys cut the strap
away. Check far objects after any clip change as well.

Clearances are measured against a BVH of the scene: 78 mm inside the cabin, and 30 to 39 mm at the
iris by design **[notes]**.

### 5.15 Hiding a set without changing the light

The giant watch beside the door kept coming back in generations as an analog dial, a planet or a
moon. The director: “super primitive, just the edge of the car and that's all, the big watch gets in the way of the generation”.

`hide_render` also removes shadows and bounce: it produced a 44-level brightness step on a window
frame **[notes]**. The set was instead keyed `visible_camera = False` together with
`hide_viewport = True`. In the file, 400 objects carry the same three CONSTANT keys: visible at
frame 0, invisible to the camera at 131, visible again at 553 **[file]**. The render stayed
pixel-identical up to the frame where the watch used to enter.

Choose the switch frame where the set is outside the view frustum, cover the whole set except its
lights, and confirm with a pixel difference against the old render.

### 5.16 A primitive location along a curved road

First the director wanted the surroundings in the prompt only: “I would like you to build the buildings around the road in the prompt”. After ten takes made that way: “let's do it after all from second 16 … a primitive bridge that bends slightly to the left … because the generation itself came out sloppy”.

`bridge_v24.py` maps road coordinates (along, sideways, up, in "mini metres") to scene space from
the road table and parents everything like the road itself, to `CAR_black`. It builds seven
objects tagged `chase_build = "bridge_v24"`: rails (5832 vertices), lamp posts, lamp heads, two
pylons, cable fans, a water plane and one sun **[file]**. Parapets are extruded with blocks every
5 m, lamps stand every 15 m, the water lies 30 m below **[notes]**. The sun lights only the bridge
through `light_linking.receiver_collection`. The module has `build()` and `remove()`.

The six meshes become visible with a CONSTANT key at scene frame 145 **[file]**. That frame was
picked by ray casting: shown at 150 the lamps popped into view, shown earlier they drifted across
the car window, and an empty gap was found at 143 to 148 **[notes]**.

Why edges matter: a 12 degree drift on a plain with no road edges read only as a lane change, and
a 45 degree bend on a featureless plane was not visible at all. With the bridge the bend was read
in 5 of 5 **[count]**. A road as wide as the whole door does not read as turning either; narrow it
and give it edges.

When a finished choreography has to follow a bend, treat the leading car as the rigid frame and
transform camera and both cars with `p' = C(s) + Rx(-psi) (p - P_old)`. Check the sign of the turn
with a number, not by eye.

### 5.17 A product pose keyed literally

Watch display up means: forearm level across the chest, display normal (0, 0, 1). The old finale
blocking showed the display to the camera. `watch_up_v24.py` rewrites in place only the existing
rotation keys of `FIN_hero_armL_upper` and `FIN_hero_armL_fore` so that the raise ends with the
forearm level; it is idempotent. In the file each has 33 LINEAR keys, per frame from scene frame
810 **[file]**. Section 10 gives the counts: the finale pose held far better after this change,
the opening pose did not hold even though its blocking was right from the start.

### 5.18 Build, key file, apply in place

Every change after v13 followed one pipeline:

1. A background build on a copy writes a new `.blend`, a key JSON and an audit JSON.
2. One `apply_*.py` applies those keys both to the copy and, through the bridge, to the director's
   open file.
3. Guards decide whether to write. The key file stores `guard_old` and `guard_new`: key values on
   a dozen chosen frames (13 in `v20_keys.json`) with a tolerance of 2e-5 **[file]**. They classify
   the file as old, new or unknown. A dry run comes first, writing happens only from "old", and a
   second run changes nothing.

```python
def set_in_place(fc, rows):                 # rows: {frame: value}
    for k in fc.keyframe_points:
        f = round(k.co.x)
        if abs(k.co.x - f) < 1e-4 and f in rows:
            dy = rows[f] - k.co.y
            k.co.y = rows[f]; k.handle_left.y += dy; k.handle_right.y += dy
    fc.update()
```

- New objects carry a tag and the module has a `remove()`. Replaced objects are hidden, not
  deleted.
- A backup copy named for the operation is saved before each apply
  (`..._PRE_SMOOTH_EXIT_20261205.blend` and nine others). The live file itself is saved only when
  the director asks.
- Three frames of the live file are rendered and compared with the previs afterward, and the
  render settings are restored.
- In Blender 5.x keys live in slotted actions: walk `action.layers`, `strips`, `channelbags` and
  filter by the slot handle.

Traps met: a quaternion the director left un-normalised gave a false guard mismatch (0.0108). The
check after writing must compare against cached "before" values. Auto-keying leaves stray keys.
`frame_set` in the live file moves the director's playhead, so audit on the background copy. A
float passed on the command line breaks `range()`.

### 5.19 Rendering and assembly

**Parallel by modulo.** Each process takes the frames whose number modulo N equals its index,
counted from zero.

```python
part, parts = (int(v) for v in argv[4].split("/"))          # "0/6" ... "5/6"
frames = only if only is not None else [f for f in range(scn.frame_start, scn.frame_end + 1) if f % parts == part]
for f in frames:
    scn.frame_set(f)
    scn.render.filepath = os.path.join(out_dir, "pf_%04d.jpg" % f)
    bpy.ops.render.render(write_still=True)
    print("RENDERED", f, scn.camera.name, flush=True)
```

Six processes rendered 501 frames at 1280x720 and 16 samples in about a minute **[notes]**.
Numbering the parts "1/6" to "6/6" silently drops a sixth of the frames. Count the `RENDERED`
lines and the files; a foreground wait hung when one process died. A full disk stopped a render at
431 of 501, so check free space and the JPEG end markers. The first frame after a large jump along
the timeline came out blurred; render a throwaway frame first.

**Only the changed frames.** The render is deterministic, so identical frames compare as equal.
Comparing against the old frames gives the exact changed range, and the take becomes a mosaic of
frame folders by range, assembled through a sequence of symlinks. Prove the untouched ranges with
a difference filter. Keep the assembly recipe as a script file; once it had to be reconstructed
from history.

**Time stretch at render time.** Render the fractional scene frame and scale the shutter:
`scn.frame_set(int(f), subframe=f - int(f))`, shutter = base x the frame step, clamped to 0.01 to
1 (`render_take.py`) **[file]**.

**Encoding.** Frames are full-range JPEG: `scale=in_range=pc:out_range=tv,format=yuv420p`, x264 at
crf 18, bt709 tags. A folder with mixed pixel formats dropped frames (717 frames at 23.93 fps);
write composites as `yuvj420p`. Build contact sheets from a list of frames taken from the
assembled video and delete old sheets; a 5 by 2 sheet covers only the first ten seconds of a
long take.

**Variants as clips.** The five scene variants shared one frame: common lead-in, own camera from
the join, common approach replayed relative to the target car, common tail. Test settings were
640x360, 8 samples, no blur, every Nth frame. An A/B of one passage is a clip with A above B,
labels and timecode.

## 6. The director's corrections

Each row is one correction, what it turned out to mean, and what changed in the scene. Dates are
December 2026.

| When | What they said | What it meant | What changed |
|---|---|---|---|
| 3rd | “give Seedance more freedom so it finishes the job through the prompt” | The model copies shapes literally; low-poly cars and particles "looked like previs" | Cars became a black box and a red box with a tail-light strip; particles removed; a legend added to the prompt |
| 3rd | “the heart transition needs to be more primitive too” | The rule covers every section, not only the two named **[reading]** | Heart became a plain red egg, ribs became bars, skin and fabric became flat fading veils |
| 4th | The push-in "somewhere speeds up, somewhere slows down"; no tunnel behind the pupil; layers on the pull-back (bones, lungs) | Uneven speed inside one move reads as a mistake; a flat colour does not read as a layer | Speed proportional to distance; each layer a recognisable shape with air in front of it |
| 4th | “the composition gets cut off” on the final pull-back | The hero must stay framed to the last frame | Aim locked on the chest; straight back first, then a rise to 16.4 degrees; tilt rate at the exit 44 down to 12.9 degrees per second |
| 4th | “the generation came out sloppy: you can't see the cars driving on the strap, and where we turn the camera it cut on the way into the eye” | Cars were 4 to 12 % of the frame width and reached 0.1 s before leaving; a 360 degree roll at up to 96 degrees per second | Held chase of 1.5 to 2 s at 12 to 20 % width; plain orbit at about 37 degrees per second with a bank of at most 28 degrees. 5 of 5 new drafts showed both beats **[count]** |
| 4th | The brain should show through the eye "at the level of opacity"; no stops; “I don't want a linear, straight down and then back” | Next space visible before entry; one continuous arc | Section 5.11; section 5.5; push-in about 20 % faster |
| 5th | “the moment we enter the cabin, a bit slower; then when we fly out of the window, a bit faster; and before the next transition we need to invent one more intermediate scene” | Pace differs by stretch; every stretch between two transitions needs its own event | First a 1.7 s duel with a red rival car **[reading]**, later replaced |
| 5th | “make 5 variants … give me examples” | Several separate clips to choose from, nothing applied | Five clips of the new scene. None was picked; they dictated their own scene and keyed a pose at frame 145 |
| 5th | “it is very abrupt there now, I don't want the camera to actually stop” | A hand key is not a stop | Section 5.7 |
| 5th | “a roller coaster” | Contrast across the take, 45 s in total | Section 4.2; world swap moved from frame 264.5 to 552.5 and the range from 501 to 861 frames **[file]** |
| 5th | “143–188 … a smooth transition without shake” | A look-around while passing an opening reads as shake | Section 5.6 |
| 5th | “super primitive, just the edge of the car and that's all, the big watch gets in the way of the generation” | Anything not the subject of the stretch is hidden | Section 5.15 |
| 5th | “At 33 seconds our car is standing still.” | A slow interior must not park the vehicle | Section 5.8 |
| 5th | “Let the surroundings appear in advance, gradually … there is some kind of sudden glare.” | New place visible before entry; a lit panel crossing the frame is a glare | Cross-fade (rejected), then section 5.10 |
| 5th | “the location changes only inside … don't change the outside for now” | The car is a portal | Section 5.10 |
| 5th | “fine, we'll describe it in the prompt … the previs is a bit empty there but describe it in the prompt” | An empty stretch is acceptable when the legend says what fills it | Legend for the bare plane; later a clean plate of the location as an image reference |
| 6th | “make the road red … the transition will be easier that way” | Match the previs surface to the place so one becomes the other | The crimson door runs on as a crimson road. Door to road came out in 5 of 5 **[count]** |
| 6th | “A primitive bridge … because the generation went off course.” | Text alone did not hold the place; block it as primitives | Section 5.16 |
| 6th | “state critically in the prompt that at the start our hero holds the watch facing up … for some reason he turns it toward the camera in some batches” | Display up at the start, never toward the lens | A CRITICAL paragraph, two timeline lines and an AVOID entry in every prompt; finale arm re-levelled in the blocking |
| 6th | “in the finale he looks at the watch himself and says the last line” | At 43 to 45 s the display is up and not shown to the lens | Finale wording; last line "Never skipped a beat." chosen by them |

Three shorter readings that saved rounds:

- "Orbit more" does not mean a full circle. The reply to one was “Why? We have a push-in from behind”. Ask where the push-in comes from.
- A frame range in a note means "the unnecessary motion is here". Look at your own moves in that
  window first.
- In this project the director used “five batches” to request five variants of the same prompt.

## 7. Experiments and versions

The table follows three creative phases. The eye section restarts at previs v1, and the miniature-car section continues that sequence from v10. The numbered Blender build files follow a separate sequence.

### 7.1 First series, 2 to 3 December: strap, dial, under the skin, heart

| Previs | What it tried | Outcome |
|---|---|---|
| v1, 20 s | Strap chase, jump into the dial, dial space, green flash, under the skin; built wholly from numbers by one script | Superseded |
| v2, 16.9 s | One smooth orbit around the hero with a dive to the wrist and a jump off the strap; camera on three curves with Influence keys | The curve rig survived into the head file |
| v3, 20 s | "Roller coaster" track under the skin | Superseded |
| v4 | A 5 s pulse-line shot: two cars on the flat ECG line, the spike tosses them | Not carried forward |
| v5 | Particles in the dive (numpy simulation written to PC2, played with Mesh Cache) | Removed entirely for the reference video |
| v6, v7 | Heart shot: artery, beating heart, pull-out through the ribs to the hero; first stepped on the beat, then a match cut plus one pull-out | A pale guide rail with rungs was generated as a ladder; a smooth pale tube as a plastic tunnel (2 of 2 with the legend and AVOID in place) **[count]** |
| v8 to v10, 30 s | Dark flattened vessel with faint rings and a lumpy wall, light cut from 1800 W to 650 W; cars as boxes; heart as an egg | The next draft was clean. Geometry fixed what wording had not |

### 7.2 Second series, 4 December: into the eye (previs v1 to v9)

Orbit, dive onto the strap, red coupe window, the driver's eye, brain, down through the body,
heart, pull-out to the hero. Thirty seconds, generated with Seedance 2.5.

| Previs | What it tried | Outcome |
|---|---|---|
| v1 | First 30 s eye take, continuing the head through an exponential time map | Uneven push-in |
| v2, v3 | Camera on one curve with an Influence slider; then the orbit removed in favour of a push-in from behind, right window, slow spiral into the eye | Driver tables and their trap (section 3.4) |
| v4 to v7 | Brain, descent, heart, car meet; v7 with speed proportional to distance and long roll ramps | "Maximally smooth" asked again after the first drafts |
| v8 | Held chase behind the cars, orbit with a bank instead of the roll | 5 of 5 drafts showed the cars and no cut **[count]** |
| v9 | Faster entry, brain showing in the pupil at rising opacity, one arc down and back | About 2 usable of 5 drafts; of five direct 1080p generations one followed end to end and two lost the finale because the eye macro ran 7 to 9 s **[count]** |

### 7.3 Third series, 4 to 6 December: miniature cars (previs v10 to v24)

| Previs | What it tried | Outcome |
|---|---|---|
| v10 | Right up to the eye; a tiny car drives along the brow; into its window, two loops, out to the hero | Superseded the same day |
| v11 | From 16 s an orbit to the far side of the face; a second car covers the frame before the finale | Superseded |
| v12 | Through the cabin, out of the driver's window, turn back to the door, push in on a tiny car | The door became the road |
| v13 | The tiny car drives on the door; the camera flies into its window to the same driver; cut to the finale | Cut replaced later |
| v14 | The director's own exit through the left window kept up to frame 125; chase, orbit, entry; first version applied into the open file from a key file | Pipeline of section 5.18 |
| v15 | In through the rear glass of the black car, cabin, out through the windshield; hidden world swap | 1 of 5 Seedance drafts followed end to end; a simile in the prompt was drawn literally **[count]** |
| v16 | Cockpit slower, turn faster, a red rival car for a 1.7 s duel | My reading of "intermediate scene"; replaced |
| Five variant clips | Through a green coupe's cabin; under a green coupe; into the green driver's watch; a chase on the giant dial's ring; a green-car wipe | None picked |
| v17, 30 s | The director's scene through their key; hard lock on the key pose | Lock rejected |
| v18, 45 s | Roller-coaster pacing; key pose passed at 20.75 s with speed; road extended with a slab hidden until needed | Named range 143 to 188 called shaky |
| v19 | Minimum-jerk window exit; giant set hidden from the camera; a stray shape above frame 180 removed | Kept |
| v20 | Arm raise at 3.4 s (head file); left arc with both cars drifting; push-in on the hero for the finale | First Black Falcon takes; "the car is standing still" |
| v21 | Car keeps driving in the cabin shot; A and B variants | B kept; entry "still abrupt" |
| v22 | Full-frame cross-fade to the car meet, horizon first, 28.5 to 31.25 s | Rejected |
| v23 | Portal composite; bodywork unlit | Accepted; surroundings moved to the prompt |
| v24 | Primitive bridge from 16 to 32 s; finale forearm level, display up | Takes 11 to 35; take 35 chosen |

## 8. Measured checks

Print these per frame before rendering and look at the peaks, not the averages. The targets are
what held in this project, not general limits.

| Check | How | Target or reference value | Project value |
|---|---|---|---|
| Camera speed and acceleration | Finite differences of world position | No steps at segment joins | Acceleration peak 3.05 to 0.86, speed peak 1.14 to 0.81 **[audit]** |
| Turn rate | Angle between consecutive view directions | At most about 45 degrees per second on ordinary moves | Window exit 103 to 72.1 degrees per second **[audit]** |
| Roll acceleration | Second difference of roll | About 100 degrees per second squared | Was 380 **[notes]** |
| Speed over distance on a push-in | v / d per frame | A narrow band | 1.76 to 1.93, was 1.43 to 2.56 **[notes]** |
| Minimum camera speed | Per frame | Never below 0.06 m/s | 0.04 read as a stop **[notes]** |
| Frame width share of each story object | Bounding box in normalised device coordinates | 12 to 20 % for at least 1.5 s | 9 to 10 % was too little even over 3 s; raised to 14 % **[notes]** |
| Bank on a face | Roll while a face is in frame | At most 28 degrees | 360 degree roll was cut by the model |
| Clearance to geometry | BVH nearest distance | Above the near clip with margin | 78 mm in the cabin **[notes]** |
| Gap at a file or camera seam | Position and angle difference | Zero | 0.002 mm, 0.0 degrees **[notes]** |
| Frame change | Mean absolute difference of 64x36 thumbnails | About 1.0 reads as a stop; 57 to 60 within 3 frames reads as a flash | World swap 21.2 to 6.6 beside 3.4 to 4.5 **[notes]** |
| Quaternion continuity | Minimum dot product of neighbouring keys | Positive | Negate q where negative |
| Brightness across an entry | Mean luma per frame | No spike | 74, 29, 65 **[notes]** |
| Opening size before a portal entry | Mask coverage per frame | Know when it becomes readable | 0.4 %, 2.7 %, 37 % at 3.5 s, 1 s and 0.25 s before **[notes]** |
| Vehicle deceleration | Second difference of position | Plausible for a hard brake | 1.55 g to 1.16 g **[audit]** |
| Visibility switch | Pixel difference against the old render | Identical before the switch frame | `hide_render` gave a 44-level step **[notes]** |
| Render completeness | Count of `RENDERED` lines and files | Equal to the frame count | 431 of 501 on a full disk **[notes]** |

Then render two to four frames of every changed passage and look at them. The checks above find
steps and gaps; they do not tell you that a cabin is black or a wall is in front of the lens.

## 9. Selected delivery

| Item | State |
|---|---|
| Previs video | `watch_race_previz_v24_take45.mp4`, 45.00 s, 15,467,876 bytes, 2026-12-06 **[file]** |
| Take frames 0 to 218 | `watch_race_previz_v34_head_arm.blend`, camera `CAM_main`, hand-over CONSTANT at take frames 100 and 101 **[file]** |
| Take frames 219 to 1079 | `watch_race_previz_v26_bridge_watchup.blend`, scene `PVZ_watch_race`, camera `CAM_v12`, 1179 objects **[file]** |
| Composited range | Scene frames 458 to 552: normal pass, dark-bodywork pass, destination pass and mask, joined by `composite_v23.py` |
| Live file | `watch_race_previz_v25_door.blend`, saved by the director on 2026-12-08; watch scene matches the build copy on the items compared **[file]** |
| Backups before each apply | Ten `watch_race_previz_v25_door_PRE_*.blend` copies, the last `PRE_BRIDGE_20261206` **[file]** |
| Prompt | `blackfalcon_prompt_v31_red_bridge_window_45s.txt`, 19,749 characters **[file]** |
| Chosen take | Take 35 of the Black Falcon series, picked by the director |

What "approved" covers: the director chose take 35 and asked for it against the previs. They did
not sign off the previs in words, and they had earlier declined a paint-out of small marks on a
previously chosen take with “not for now”.

To reproduce the previs you need both `.blend` files and the composite frames. Opening the live
file alone shows neither the first nine seconds nor the portal.

## 10. Unresolved flaws

These were still open when the work stopped. Some were reduced by editing the prompt, some needed a change to the guide, and one was removed from the chosen sound mix.

1. **The watch turns toward the lens at the start.** The blocking had the forearm level and the
   display up from the beginning, and the camera comes down onto it from above. Display-up at the
   start came out in 1 of 5, 2 of 5, 1 of 5 and 4 of 10 takes across four wordings of the CRITICAL
   paragraph **[count]**. The finale, after the forearm was re-levelled in the blocking, came out
   in 4 of 5, 2 of 5, 5 of 5 and 10 of 10. My reading: the opening shows the wrist to a camera in
   front for too long before the camera rises over it; not tested.
2. **A line is voiced on the watch-only shot.** The model treats a frame that shows only the
   product as the tagline moment. "He says nothing." held in 3 of 5, and after the windshield was
   taken out of that shot the line was voiced in 10 of 10 **[count]**. Mute it in the edit.
3. **Marks on surfaces.** White logo-like marks on the suit chest in 13 of 13, emblems on the
   steering hub or the car's rear in about half, pseudo-digit plates on almost all **[count]**.
   Naming the surfaces left 1 clean take of 5. Plan a paint-out and inspect at 1080p for anything
   resembling a real maker's mark; at 480p they are invisible.
4. **Rear-glass jump and windshield scenery.** The last batch report distinguished a one-frame change in camera position at around 31.8 s from a pop in the scenery seen through the front windshield. With prompt v31, the bridge view held through the windshield until after the wheel shot in seven of ten takes. Three had an abrupt scenery change. The brief camera jump at the rear-glass entry remained in all ten, including selected take 35. The guide traversed this boundary in about 0.4 s. Giving the crossing more readable time was suggested and never tested on this batch **[count]**.

5. **The portal reads late.** Section 5.10: the opening is under 3 % of the frame until a second
   before entry.
6. **The product placeholder was a box.** A box seen large came back as a square watch in 2 of 3
   Seedance takes despite "round, never square"; Black Falcon held round in 13 of 13 **[count]**.
   A disc placeholder was proposed. The team did not build or test it. The v24 change was the arm pose.
7. **A small black car on a red surface is drawn red** in 3 of 5 **[count]**. Not solved.
8. **The dusk version drifts to night** on 32 to 45 s in 5 of 5 **[count]**. The dark previs
   finale and a night mood reference are the likely cause **[reading]**.
9. **Dark maroon ribs came back white or grey** in 2 of 2 despite "never white" **[count]**. Only
   a grade in post.
10. **A macro passage can run long.** In the eye concept the macro ran 7 to 9 s and the finale did
    not fit in 2 of 5 direct 1080p generations **[count]**. Filter on drafts.
11. **Yield.** In one five-draft eye experiment, about two takes carried the complex route well enough for further consideration. Other batches had different outcomes.
12. **What was never verified.** Takes and previs were judged from contact sheets, zooms and
    numbers, mostly not at playback speed, and sound was checked by speech recognition and loudness
    measurements, not by ear.

## 11. Generation handoff

### 11.1 Recorded reference limits and cost

These were observed service settings for the runs in December 2026. Check the current engine and quote when planning a new job.

| Model | Reference | Cost and time **[notes]** |
|---|---|---|
| Seedance 2.5, omni reference | 4 to 30 s in one generation. A 45 s take went as two parts with an overlap, 0 to 17 s and 15 to 45 s, joined on a dark frame at 16.0 s. Times in the second prompt are local (take time minus 15 s). | 30 s draft 90 to 112.5 credits depending on the reference count, about 4 minutes; 1080p finalisation 480 credits, about 3 minutes; the recorded final matched its draft frame for frame |
| Black Falcon | 2 to 45 s in one generation at 1080p, with video and image references | 562.5 credits per 45 s take; 33 to 39 minutes; ten parallel renders took about as long as two in that run |

An edit to the previs inside the overlap invalidates both parts. Six separately generated pieces
gave a continuity jump at a join (a prop in the hands, then on the dashboard).

For these runs the team estimated the requested configuration and recorded the model and input settings with each launch. A stored quote reference selected an unexpected model on two launches, so the team checked the resolved model.

### 11.2 Prompt structure

Sections, in order: REFERENCES (the legend for the video), LOOK, the product, CLEAN SURFACES,
CAMERA, SOUND, TIMELINE with seconds taken from the keys, AVOID, SFX.

- **Role of the video.** "the exact blueprint for camera path, framing, order of events and
  timing: follow it beat for beat, but never copy its greybox look or its placeholder shapes".
- **A legend line** says what is seen in the previs, what it is in the film, and "never ...":
  "the plain black box and the plain red box that always move together = placeholders for the two
  miniature racing cars ... never boxes".
- **Deliberate emptiness** gets a line too: "Here @Video1 is nearly empty - a bare red plane under
  black - ... placeholders for the place, light and mood of @Image7". With a clean plate of the
  location as that image the place held in 10 of 10; from text alone pedestrians appeared in 5 of
  5 despite "no people" **[count]**.
- **Primitive location, part by part.** "The low notched walls = concrete parapets ... The thin
  poles with white heads = ... The tall frames with fans of cables = ..." (5 of 5) **[count]**.
- **Readability times** in the legend: "small at 5.8s, clearly readable at 6.3s and large in the
  frame from 7s" (5 of 5).
- **Angles by time** for an orbit: "11.6s right profile; 12.4s three-quarter; 13.2s almost in
  front; 13.6s straight on ... always upright".
- **A role for every image.** "mood only, never a place or an hour", "an empty plate".
- **A CRITICAL paragraph** for a pose that matters, with a matching AVOID line, and a sentence for
  what the lens must not see: "From the front the lens sees only the strap and the side of the
  case, never the display".
- **Speech as a total.** "The hero speaks exactly three times (at 3.5s, from 12.5s to 15s and at
  43.5s); nobody speaks between 15s and 43.4s", and the end of each line: "finished by 44.8s".
- **AVOID mirrors the defects actually seen.** "an empty strap without the two cars", "a tunnel,
  tube or corridor behind the pupil", "the black coupe parked or standing still while the camera
  is inside it", "the windshield view switching at the rear glass". Remove a line once the
  placeholder is fixed in geometry, and re-read AVOID when the design changes: "a red painted
  road" had to go when the road became red.
- **No similes and no trigger words.** "like a planet on the horizon" produced a moon; "a vast
  flat plain to the horizon" produced a desert with mountains; "heart-rate sensor" produced a
  heart icon until it became "plain round lamp of pure light ... no symbol".
- **A dark passage** is led by one visible element. Here the green pulse reflection shrinks to a
  spark, enters the pupil and lights the brain fold by fold.
- **The window entry.** Say the windshield shows the same place until the entry ends and the new
  place appears "for the first time" when the camera turns back to the glass.

### 11.3 Length limit and scripted edits

The Black Falcon route used for the project had a reported 20,000-character limit, and the server count could exceed the local file count (17,831
locally was 18,632 on the server). The longest accepted file was 19,761 characters, and every
prompt from v24 on sits between 19,749 and 19,760 **[file]**. Each insertion needs an equal cut.

The project used checked text replacements to keep long prompt variants in sync. Each source phrase had to occur exactly once, and the project script enforced its own length and ASCII conventions.

```python
for old, new in REPLACE + TRIM:
    n = text.count(old)
    if n != 1:
        problems.append("%d x %r" % (n, old[:70])); continue
    text = text.replace(old, new)
if problems or len(text) > LIMIT or not text.isascii():
    print("NOT WRITTEN"); return 1
```

Keep a copy named `..._LAUNCHED_...` of every prompt that was actually sent and compare its sha256
with what the tool echoed. A second session in the same folder once overwrote a prompt file of the
same name.

### 11.4 Reviewing takes

Per take: a contact sheet of the whole take (6 by 5 with time labels), a sheet of the location
stretch, a sheet of the product at the moments where its pose matters, zooms at the places where
marks recur (chest, car rear, steering hub, final frame), the frames of each entry through an
opening one by one, and the speech word by word with timestamps.

Per batch: a comparison sheet with the same time columns for every take, and a defect table
(opening, product pose, final place, other) with "N of M" totals.

The director may choose a take that is not the cleanest by this table. Name the defects and do not
argue the choice. Say what was not checked.

## 12. The watch project’s handoff checklist

These checks belonged to this particular watch brief, including its upright face, unbroken take and read-time targets. For a different shot, choose a size, bank, shutter and intended first-visibility frame from the new brief.

- [ ] Check each miniature during the short strap chase against the 12–20 % framing and 1.5–2 s hold that worked in this test.
- [ ] No bank above 28 degrees while a face is in frame, and no inverted face.
- [ ] No black or flat-colour frame at any transition.
- [ ] No inserts or cuts inside the one-take; the range rendered is continuous.
- [ ] Nothing in frame that is not the subject of the stretch; hidden sets use `visible_camera`.
- [ ] A placeholder that is seen large has the product's silhouette.
- [ ] A pose that matters is in the blocking, and a review sheet exists to check it per take.
- [ ] A vehicle in an interior shot is driving, with things passing in the windows.
- [ ] The road has edges wherever a bend or a drift has to read.
- [ ] The camera speed never reaches zero; the speed table has no steps at joins.
- [ ] Check discrete camera ownership, world-swap and near-clip keys at the boundary frames and during shutter samples. Inspect the gradual blend between the overlapping A and C paths independently.
- [ ] A new place appears only inside the opening, and the report says the composite is not in the
      viewport.
- [ ] The report names which `.blend` holds the keys for each part of the take.
- [ ] Every placeholder has a legend line with "never"; every defect seen has an AVOID line.
- [ ] Timeline seconds come from the keys; the prompt is under the limit; its sha256 is recorded.
- [ ] Cost and wait are stated, and the director has said yes.

## 13. What was checked for this chapter

Read on 2026-12-17 with a background Blender 5.1.2, without saving, rendering or generating:

- `watch_race_previz_v26_bridge_watchup.blend`: scenes, cameras, constraint stacks, influence
  keys, F-curve interpolation and key counts, driver tables, clip keys, visibility keys, bridge
  objects, light linking, the rig README text block.
- `watch_race_previz_v34_head_arm.blend`: scene range, markers, `CAM_main` constraints and keys,
  lens and clip keys.
- `watch_race_previz_v25_door.blend`: scenes, and the watch scene compared with the build copy.
- Key and audit files: `user_key_145_v17.json`, `fly_v14_keys.json`, `rearfly_v15_keys.json`,
  `race_v16_keys.json`, `drift_v17_keys.json`, `take45_v18_keys.json`, `take45_info_v18.json`,
  `exit_v19_keys.json`, `exit_v19_audit.json` (peaks recomputed), `v20_keys.json`,
  `v21_keys_A.json`, `v21_keys_B.json`, `v22_keys.json`, `eye_path_info_v9.json`.
- Scripts: header constants and docstrings of the build, apply, render and composite scripts in
  `previz/watch_race/`, and which script holds which technique.
- Prompt files: names, dates and character counts.

Not checked: the Blender session that was open held a different project and was left alone; the
generated takes were not re-watched or recounted; the code blocks are condensed from the project
scripts and were not re-run.

The historical watch material also contributed to the earlier Blender Blocking skill. For the working summary in this package, see [Watch previs lessons](../references/watch-previs-lessons.md).
