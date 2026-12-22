# Cinematic previs lessons: a 39-second fantasy one-take, from reference clips to generated video

A skill chapter written from one finished production: a greybox Blender previs of a single unbroken
camera move through three stacked sets (castle exterior, underground hall, rock chasm with a ritual
disc), built from measured reference clips, corrected by a director over 18 versions, approved, and
used as the video reference for seven final-guide takes. An earlier guide supplied the first six
39-second 1080p takes.

Written 2026-12-17. Blender 5.1.2, 24 fps, 1920x1080, EEVEE, lens 26 mm on a 36 mm sensor.

## 0. How to read this chapter

Every number carries one of these evidence tags. Do not promote a weaker tag to a stronger one.

| Tag | Meaning |
|---|---|
| **[blend]** | Read from the saved `.blend` on 2026-12-17 in background Blender, read-only (file hashes equal before and after). |
| **[builder]** | Read from the builder source that produces the file. |
| **[log]** | Printed by the builder's own audit at build time (`drakony_vstal/build.log`). |
| **[plan]** | Recorded in a hand-off `plan.json` at the time of the launch or review. |
| **[session]** | Measured or said earlier in the session and not re-measured for this chapter. |
| **[takes]** | Seen on contact sheets of generated takes or in a word-level transcription. No take was watched in motion or listened to by ear. |

Director quotes are translated from Russian. Beat labels in the files are Russian; they are
translated here.

Terms: **film clock** = seconds from the first frame of the final 39.08 s film;
`frame = round(t * 24) + 1`. **Old clock** = the builder's story time `t`, which starts 7.0 s later
(`film = t + T0`, `T0 = 7.0`). All times below are film clock unless marked "old clock".

What this production did **not** use, so this chapter cannot teach it: the live Blender bridge
(`bl_execute`; the bridge was only pinged once, every build ran as `Blender -b --python`), hand-set
keys in an open file, camera constraints, lens animation, depth of field, hard cuts in the final,
and any change of scale or world swap. See section 7 for what "transition" meant here.

## 1. The production at a glance

- **Selected version:** `drakony_vstal` — 938 frames, 39.08 s, one camera `CAM_onetake`, 0 cuts,
  23 timeline markers, 1519 objects, 0 linked libraries, 0 images **[blend]**. The director's words:
  "that's it, we approve the final blocking".
- **Builder chain:** `dragons_vstal.py` → `dragons_vtyanul.py` → `dragons_razlet.py` →
  `dragons_lestnica.py` (each wrapper `exec`s the previous builder and adds only its differences)
  **[builder]**.
- **Story (the director's own events):** castle on a rock → fall along the cliff → rush down a hall
  over a bowing crowd → a healer turns and casts → living roots pour over a cliff edge and race down
  a chasm → they touch a grey sleeping hero on a ritual disc → he wakes, sits up, springs to his
  feet, the camera circles him, he draws energy in and releases it.
- **Camera source:** five reference clips of third-party game-cinematic footage were *measured*
  (cuts, whips, landmark heights, rhythm). Nothing of their look was copied and none of them was
  uploaded to a generator.
- **Use:** the first six takes used the clean `drakony_lestnica` guide. The next six and the final
  trial used the approved `drakony_vstal` guide. The handoff included six image references and a
  timeline prompt (section 11).

### Beat table of the selected version

Frames and label times from `beats_drakony_vstal.json`; speeds and angles **[blend]**.

| Film s | Frames | Set | Camera | Story beat |
|---|---|---|---|---|
| 0.00–2.80 | 1–67 | castle | pulls back at 2.10 m/s, gaze 38.6° → 26.2° | sky and the castle spire |
| 2.80–5.20 | 68–125 | castle | same pull-back, 26.2° → 15.8° | two pillars enter at the frame edges |
| 5.20–7.00 | 126–168 | castle | 15.8° → 10.8° | wide: castle and the staircase to the gate |
| 7.00–9.00 | 169–216 | cliff | drops from z 39.9 m to 6.2 m, up to 28.7 m/s | fall along the cliff to the arch |
| 9.00–9.90 | 217–238 | hall | 29–45 m/s, looking down −30° → −36° | into the corridor above the crowd |
| 9.90–11.65 | 239–280 | hall | gaze lifts to −20.6°, 45.8 → 18.7 m/s | the healer comes into view |
| 11.65–12.30 | 281–295 | hall | 17.8 → 10.8 m/s | healer turns to the abyss and casts |
| 12.30–13.90 | 296–334 | hall edge | 7.4–10.7 m/s over his back | roots run and pour over the lip |
| 13.90–15.00 | 335–360 | lip | tilt −8.5° → −83.9°, peak 106°/s at f344 | camera crosses the edge |
| 15.00–15.50 | 361–372 | chasm | looks down, 4.5 → 22 m/s | roots on the wall |
| 15.50–18.50 | 373–444 | chasm | fall, peak 67.2 m/s at f399, pitch −89° | roots fly around the camera |
| 18.50–19.20 | 445–461 | disc | top shot, 0.5–1.8 m/s | hero lies in the circle, roots converge |
| 19.20–21.90 | 462–526 | disc | top shot sinking, yaw 2° → 10.5° | roots touch him |
| 21.90–25.85 | 527–620 | disc | no cut: sinks on an arc, −89° → −27.5° | he sits up |
| 25.85–27.70 | 621–665 | disc | arrives frontal, −27.5° → −4.5°, 0.26–0.75 m/s | he sits and leans forward |
| 27.70–28.50 | 666–684 | disc | snap pull-back 2.7 → 5.5 m, peak 10.2 m/s | he springs up |
| 28.50–30.50 | 685–732 | disc | wide frontal, creeping 0.14 m/s | burst of energy |
| 30.50–31.75 | 733–762 | disc | rush to the face: 5.95 m → 0.70 m in 12 frames, peak 24.8 m/s | close-up |
| 31.75–32.50 | 763–780 | disc | rips around to his back, yaw 0° → −163°, peak 289°/s | |
| 32.50–34.20 | 781–821 | disc | slow behind the back, −163° → −216° | he looks over his shoulders |
| 34.20–35.80 | 822–859 | disc | comes round to the face, −216° → −359° | he turns to the camera |
| 35.80–36.60 | 860–878 | disc | low angle, pitch +27°, 0.09–0.2 m/s | he draws the energy in |
| 36.60–39.08 | 879–938 | disc | pull-back to wide, peak 16.8 m/s | cocoon opens, rays burst at 38.00 s (f913) |

Whole-take numbers **[blend]**: speed max 67.2 m/s (f399), speed min 0.068 m/s (f760) — the camera
never stops; pitch range −89.0°…+38.6°; yaw stays at 0° until 18.5 s, rises to +10.5° on the disc, returns to 0° and continues toward −360°; roll 0.000° on every
frame; pitch-rate max 106°/s (f344); yaw-rate max 289°/s (f772). Acceleration peaks sit on the three
deliberate snaps: the start of the fall (f373–381, up to +148 m/s²), its end (f435, −97 m/s²) and the
rush to the face (f733–739, +166 / −175 m/s²).

## 2. Development history: experiments, the selected version, and why each step happened

Each version is its own builder script and its own output folder. Nothing was overwritten.

| # | Folder | Length, cuts | What it was | What triggered the next step |
|---|---|---|---|---|
| 0 | `glubina`, `klinok`, `masterskaya` | 30.0 s | Three invented settings over one shared 30 s camera skeleton (`onetake_previz.py`) | The director took none and dictated his own story |
| 1 | `drakony` | 30.0 s, 720 f | His story, camera "in the spirit of" reference 1 | "From the reference we repeat the camera moves and timings point by point, but the events are ours" → rebuilt from zero |
| 2 | `drakony_ref` | 34.6 s, 830 f | Reference-exact camera; 32 of 34 landmark checks within 0.05 of frame height **[session]** | "From second 2 we have a push-in… toward our healer" |
| 3 | `drakony_naezd` | 34.6 s | Push-in on the healer from second 2 | Second reference clip (a fall and an awakening) |
| 4 | `drakony_korni` | 27.6 s, 3 cuts | Montage copied from reference 2 | **Rejected** after about 85 minutes of work: the reading of the brief was wrong and had not been sent first |
| 5 | `drakony_raby` | 30.0 s, 2 cuts | Long push-in between bowing slaves; a man is thrown off the cliff | "Very long corridor and a push-in at high speed"; "he should fall really far" |
| 6 | `drakony_parit` | 35.1 s, 2 cuts | 112 m hall, 160 m drop | "The push-in I mean is cinematic" + a 6 s style clip |
| 7 | `drakony_razvorot` | 35.1 s, 2 cuts | Low rush looking down, then the gaze lifts; two whip turns where the reference has them | A fourth clip: "the camera circles around him in this style" |
| 8 | `drakony_oblet` | 37.1 s, 2 cuts | One 360° orbit instead of two whips (+2.0 s, all inside the orbit) | "Tentacles go out of the sorcerer, stream down the rock… and the character comes out of it" |
| 9 | `drakony_shupalca` | 37.1 s, 890 f, 2 cuts at f477 and f595 **[blend]** | Roots crawl flat down a flat wall. **Later shown on the showcase board as "blocking after the first prompt"** | "At second 8 the camera has already passed and looks down… they fly chaotically, fast, and the camera falls fast too" |
| 10 | `drakony_vihr` | 32.1 s, 2 cuts | 5.0 s removed; three root behaviours; fast fall | "Before second 5 it is very abrupt, I need a very smooth camera move"; "the well is flat… walls must not be flat" |
| 11 | `drakony_skaly` | 32.1 s, 2 cuts | One smooth swoop; rough chasm | "No need for an edit: from the top shot we glide very smoothly to the frontal shot" |
| 12 | `drakony_spusk` | 32.1 s, **0 cuts** | Top shot → frontal without a cut | A fifth clip for a new opening |
| 13 | `drakony_citadel` | 39.1 s | 7 s slow reveal prepended; opening set copied the reference's dark look | "Without colour and primitive… remove the wolf faces, make the castle a bit different" |
| 14 | `drakony_lestnica` | 39.1 s, 938 f | Grey primitive castle with a staircase. **Video batch v1 (6 takes) was generated from this** | Notes on the takes |
| 15 | `drakony_razlet` | same | Hero's arms hidden; rays burst in all directions | "Let the yellow pull toward him and vanish, he drew the energy in" |
| 16 | `drakony_vtyanul` | same | 70 separate pieces fly inward | "Why did he lie back down, it's strange, he was getting up" |
| 17 | `drakony_vstal` | 39.08 s, 938 f, 0 cuts | He stays sitting. **Approved final blocking; video batches v5 (6 takes) and v6 (1 take)** | — |

Lengths and cut counts **[builder]** (`DUR`, `CUT_I`); rows 14–17 **[plan]**.

Two things the table makes visible:

1. The first two rounds were wasted on the wrong contract. "Like this clip, but other actions and
   another setting" means: **the reference owns the camera and the timing; the director owns the
   events and the place.** Measure the clip before building anything.
2. The version shown as "after the first prompt" (row 9) is a full-length but rough film with flat
   walls and two cuts; the final differs from it in sets, staging and continuity. The director's
   definition: "in the first prompt we make a general request, complete but a bit sloppy; then we
   fix it and get the final blocking."

## 3. The camera rig that worked

### 3.1 Architecture: sparse rows → monotone spline → light smoothing → one key per frame

No constraints, no parent, no path object. The camera is a plain object whose transform is computed
in Python for every frame and baked **[builder]**. This abbreviated excerpt assumes the builder’s
helpers, arrays and segment bounds. In the full builder, `r` is the current segment’s row array
and `bake_camera` unpacks the arrays returned by `cam_path`.

```python
# control rows, one list per uncut segment: (t, x, y, z, pitch_deg, yaw_deg)
def cam_path(segs):
    for rows, i0, i1 in zip(segs, bounds[:-1], bounds[1:]):          # bounds = [0, *CUT_I, NF]
        tq = np.arange(i0, i1) / FPS - T0
        pos[i0:i1] = smooth(np.stack([pchip(r[:, 0], r[:, k])(tq) for k in (1, 2, 3)], 1), 2)
        pt[i0:i1]  = smooth(pchip(r[:, 0], np.radians(r[:, 4]))(tq), 3)
        yw[i0:i1]  = smooth(pchip(r[:, 0], np.radians(r[:, 5]))(tq), 3)

def bake_camera(cam, path):
    cam.rotation_mode = "XYZ"
    for i in range(NF):
        cam.location = pos[i]
        cam.rotation_euler = (math.pi / 2 + pt[i], 0.0, -yw[i])       # roll is always 0
        cam.keyframe_insert("location", frame=i + 1)
        cam.keyframe_insert("rotation_euler", frame=i + 1)
    for fc in fcs(cam):
        for k in fc.keyframe_points:
            k.interpolation = "LINEAR"
```

- **PCHIP** (shape-preserving piecewise cubic Hermite interpolation) preserves monotonicity
  between samples of each scalar channel. A falling height stays monotone. Check camera-to-face
  distance on the reconstructed 3D path, especially for the 0.70 m close-up.
- **Triangular smoothing** of ±2 frames on position and ±3 frames on angles rounds changes near
  each row. The marker times stay fixed. Verify the final landmark positions after smoothing.
- **Cuts** are segment boundaries (`CUT_I`): each segment is interpolated on its own, so a cut never
  bleeds into its neighbours. The final has `CUT_I = ()` and one segment of 245 rows
  (`beats_drakony_vstal.json`).
- Yaw is never wrapped: after the orbit every row is written as `yaw − 360`, so the per-frame keys
  run 0° → −360° and stay there. A wrap to 0° would spin the camera back through a full turn.
- Straight down is −89°, not −90°: yaw stays defined, and a slow yaw of 0° → 10.5° on the top shot
  reads as a gentle rotation of the picture.

### 3.2 Key owners

**[blend]** unless marked.

| Owner | Property | Keys, interpolation | What it carries |
|---|---|---|---|
| `CAM_onetake` (object, collection `CAM`) | `location[0..2]`, `rotation_euler[0..2]` | 938 each, LINEAR | The whole camera move. Parent none, constraints 0 |
| camera data `CAM` | — | none | Lens 26.0 mm, sensor 36 mm, clip 0.08–3000 m, no DOF; all constant |
| `man` (empty, hero root) | `location` 17 keys, `rotation_euler` 16 keys | LINEAR | Lies on his back (X = 90°), jolt at the touch, stands up, hovers |
| `man_hip` (empty, child of `man`) | `rotation_euler` 19 keys | BEZIER, auto-clamped | Sit-up, forward lean, torso twists in the orbit |
| `man_head` | `rotation_euler` 10 keys | BEZIER | Looks over each shoulder during the orbit |
| `man_armL`, `man_armR` | `rotation_euler` 42 keys each | BEZIER | Still keyed but hidden in the final: the arm acting moved to the prompt |
| `man_veins_*`, `man_back_*`, `man_heart`, `man_eyes*`, `man_cocoon`, `man_orb` | `hide_render`, `hide_viewport` (+ `scale` on the orb) | CONSTANT | Effects that switch on and off on beats |
| `ray_pull_NN_K` (70, children of `man_hip`) | `location`, `scale`, hide pair | LINEAR / CONSTANT | Energy pieces flying into him, 35.10–37.07 s |
| `ray_fly_NN` (14) | `location`, `scale`, hide pair | LINEAR / CONSTANT | Rays bursting out at 38.00 s |
| `healer` root | `rotation_euler` Z | LINEAR | Turn −180° → −360° at 11.65–12.10 s **[builder]** |
| `healer_hip`, arms | `rotation_euler` | BEZIER | Stirring, then the bow and the cast |
| `slave_*`, `slave_row_*` (224 animated objects) | `rotation_euler`, 5 keys each | BEZIER | The bow wave |
| collection `TENT` (850 objects) | `location`, `scale` 4 keys each, hide pair | LINEAR / CONSTANT | Root segments that grow and retract, plus 14 heads |
| 43 objects in `ARCH` | hide pair | CONSTANT | The swap of the upper set (section 7) |

Rule that follows: **the camera has exactly one owner and exactly two animated properties.** When a
shot looks wrong, there is one place to look. Blender 5.x stores keys in slotted actions, so read
them through `action.layers[*].strips[*].channelbag(slot).fcurves`, not `action.fcurves`.

The 938 linear keys per channel are editable in the Graph Editor. Reshaping a beat by hand
requires coordinating many adjacent keys. The director used builder revisions for this shot.
For a hand-edited delivery, keep sparse controls and verify their evaluated path against the bake.

### 3.3 Pose and aim: five ways the rows were produced

All are small functions that return rows `(t, x, y, z, pitch, yaw)` **[builder]**.

1. **Aim solved from a tracked landmark (slow reveal, 0–7 s).** The reference's spire tip was
   tracked; its height in the picture over time is `tip_v(t)`. The camera pulls back at a constant
   speed and its pitch is solved so that the previs spire tip sits at the same height:
   `pitch = atan2(tip.z − z, tip.y − y) − atan((0.5 − tip_v) * REF_H / F_PX)` with
   `F_PX = 26 / 36 * 1920` and `REF_H = 800` (the height of the reference's 2.39:1 picture inside a
   1080-line frame). Result: tip height 0.68 / 0.42 / 0.17 / 0.04 at 0 / 2 / 4 / 5 s against
   0.68 / 0.41 / 0.155 / 0.035 in the reference **[session]**; speed a flat 2.10 m/s **[blend]**.
2. **One swoop instead of three moves (7.0–12.2 s).** `swoop(t)` is a single position law built
   from quintic polynomials (`ease5(u) = u³(6u² − 15u + 10)`), with the fall height tied to the
   forward travel (`fall_z(t, y)`), followed by a constant-deceleration glide (`t_glide`) over the
   healer. It replaced a drop, a whip tilt and a hard brake.
3. **Look-direction rows (`look`)** for the dive over the lip and the fall: position rows with an
   explicit pitch, yaw 0.
4. **Target-relative rows (`mont`)** for everything on the disc: `(t, dx, dy, z, pitch, yaw)`
   relative to the ritual point, so moving the set moves the camera with it.
5. **Orbit by `swing(t0, t1, view_a, view_b, n, bulge, dip, lin)`**: interpolates two *views*
   (target x y z, distance, pitch, yaw) and converts each sample to a camera position on the sphere
   around the moving target. `lin` blends linear and smoothstep timing, `bulge` pushes the camera
   out mid-way so it does not cut through the figure. Three calls make the orbit: front → back in
   0.75 s (`lin` default 0.3), a slow drift behind the back (`lin=1.0`, constant rate), and back →
   low front (`lin=0.5`).

The descent from the top shot (`sink`) is the same idea with a closed form: pitch
`−89° + 84° * e`, `e = 0.3u + 0.7 * smoothstep(u)`; yaw unwinds 10.5° → 0° in the first 40 %; the
distance to the target shrinks 4.29 m → 2.9 m by a power law; the target point rises 0.16 m →
0.85 m as he sits up.

### 3.4 Framing that the rows produce

**[blend]**, hero figure height as a share of frame height and camera-to-head distance:

| Frame | Film s | Shot | Distance | Figure height |
|---|---|---|---|---|
| 445 | 18.50 | top shot | 9.77 m | 24 % |
| 527 | 21.92 | start of the descent | 4.22 m | 56 % |
| 601 | 25.00 | arriving frontal | 2.57 m | 71 % |
| 673 | 28.00 | after the snap pull-back | 5.50 m | 43 % |
| 733 | 30.50 | wide frontal, before the rush | 5.95 m | 40 % |
| 745 | 31.00 | close-up | 0.70 m | head only (figure 339 %) |
| 793 | 33.00 | behind the back | 2.09 m | 134 % |
| 865 | 36.00 | low angle on the face | 1.33 m | 390 % |
| 937 | 39.00 | final wide | 9.35 m | 25 % |

## 4. Timing

### 4.1 Three clocks, and how time was inserted without re-keying

**[builder]**

```python
FPS, DUR, T0 = 24, 32.1, 7.0          # T0: 7 s prepended before old second 0
def fr(t): return (t + T0) * FPS + 1.0
DT = 60 / FPS                          # 2.5 s: an earlier insertion carried as a constant
INS, T_INS = 2.0, 24.3                 # 2 s inserted at old second 24.3 (the orbit)
def K(t): return t + INS if t >= T_INS - 1e-6 else t
```

- **Prepending 7 seconds** changed one constant. Every key in the scene goes through `fr(t)`, so
  the old film moved 168 frames later; only its first seconds were rebuilt to meet the new
  opening, and from film 9.8 s on it stayed identical frame for frame **[session]**.
- **Inserting 2 seconds in the middle** went through `K(t)`: everything after the insertion point
  shifts, everything before does not, and the new time is spent in one named place.
- Cost: the builder now mixes `t`, `t + DT`, `K(t) + DT` and film time. It works, but it is the
  hardest part of the file to read (section 12).

Rule: **change a clock, not the keys.** Shifting hundreds of keys by hand is where drift comes from.

### 4.2 Beats are data

The builder holds one list of `(t0, t1, label)`. From it come the timeline markers (truncated to 60
characters), `beats_<version>.json`, the burned-in labels of the review copy (`encode.py`), the
per-beat audit table, and later the time windows of the generation prompt. When a wrapper changes
a pose it renames the label and the marker in the same script.

### 4.3 Timings taken from the reference, and where they gave way

- Length of the first reference-exact version = the reference picture without its black tail,
  34.6 s, not rounded **[session]**.
- A section taken from a second clip is placed with one offset (`previs time = clip time + 16.5 s`
  at that stage) **[session]**.
- The reference's orbit rhythm was kept: 163° in 0.75 s, then 53° in 1.7 s, then 144° in 1.6 s
  (**[blend]**: yaw 0° → −163° over f763–780, → −216° by f822, → −359° by f860).
- The director's later orders override the copy on the stretch he names. After "before second 5 it
  is very abrupt" the swoop moved off the reference marks; the final log still shows it: the arch
  landmarks sit at 0.47 and 0.32 of frame height where the reference had them at the frame edge,
  while the top-shot disc centre still matches exactly at 0.50, 0.52 on all four checks **[log]**.

## 5. Interpolation

| What | Interpolation | Why |
|---|---|---|
| Camera | One LINEAR key per frame | The curve is already computed; Blender must not add easing of its own |
| Body poses (`kf(...)` default) | BEZIER with `AUTO_CLAMPED` handles | Organic, and clamped handles cannot overshoot a held pose |
| Mechanical moves: healer's turn, hero's root, effect pieces, root segments | LINEAR | Constant speed reads as flight or as a mechanism; automatic handles can flatten at extrema |
| Visibility (`hide_render` + `hide_viewport`, always as a pair) | CONSTANT | A switch has no in-between |

`kf()` sets the interpolation on every key of the channel after inserting, so a channel never
mixes modes by accident. `vis(objs, on=t, off=t)` writes both hide properties on rounded frames.

Camera smoothness is achieved in the *path*, not by key handles: quintic eases have zero velocity
and zero acceleration at both ends, and a move that must not stall is joined to the next one at
matched speed (the glide after the swoop starts at the swoop's exit speed of 10.9 m/s
**[builder]**).

## 6. Measuring a reference before building

The production used small NumPy scripts including `cuts.py`, `ref_track2.py` and `cmp_ref2.py`.
Script names and commands in this record refer to the original production workspace.

1. **Contact sheets with timecode:** 4 frames per second for the whole clip, 8 / 12 / 30 on the
   transitions. A whip pan and a hard cut look the same on a sparse sheet.
2. **Cuts by frame difference:** mean absolute difference of neighbouring frames at 160x90; a cut is
   a peak above 14 that is also above 2.2 times the local median. On the 18.8 s clip this found two
   cuts, at 3.303 s and 8.242 s **[session]**. A scene-score listing from ffmpeg had parsed as zeros.
3. **Landmarks as fractions of the frame:** the height of a named point (spire tip, wall top, door)
   at named seconds, measured inside the reference's letterboxed picture and converted to the full
   16:9 frame. These become constraints the builder prints against (`REF_MATCH`).
4. **Slow moves by tracking:** normalised cross-correlation of a template; correlation stayed at
   0.92–1.0 for 5.2 s where a threshold tracker had failed **[session]**.
5. **Name the clip's handwriting in one sentence.** Here: one heading for the whole take, only
   vertical moves and push-ins. That sentence mattered more than any single number.
6. **Map each reference beat to one of the director's events** at the same place in the frame, and
   list every substitution you invented.
7. **Show a side-by-side** (reference left, previs right, common timecode) so the director judges
   the copy, not your description of it.

## 7. Transitions across sets (and what "scale" meant here)

There is no scale trick, portal or world swap in this film. The three places are one world at true
size, stacked on one line, and every transition is a physical camera move the story motivates.

- **Layout:** the camera looks along +Y for the first 18.5 s. It flies at z ≈ +40 m in front of
  the castle, at z ≈ +3 m through the hall and at z ≈ −159 m above the ritual disc, and travels
  144 m in Y and 201 m in Z **[blend]**. The hall is 115 m long and 15.6 m wide; the ritual point
  is 160 m below the hall floor **[builder]**.
- **Castle → hall (7.0–9.9 s, f169–238):** a fall along the cliff face that turns into a forward
  rush through a pointed arch; height and forward travel are one function, so there is no corner.
- **Hall → chasm (13.9–18.5 s, f335–444):** the camera rides over the healer's back, crosses the
  lip while tilting to −84° in 1.1 s, then falls. The roots make the same journey and arrive with
  the camera, which is what ties the two sets together.
- **Top shot → frontal (21.9–27.7 s, f527–665):** the reference had two cuts here. They were
  replaced by one arc in front of the hero (section 8, fix 7).
- **Set swap by visibility, out of frame:** the upper set hangs under one empty (`UPPER_root`).
  At film 9.3 s, when the camera is inside the hall, the castle meshes (`cit_*`) switch off and
  the far mountains seen later through the hall's gateway (`far_mountain_*` cones with
  `far_snowcap_*` tops) switch on, with CONSTANT hide keys on 43 objects **[builder] [blend]**.
  Nothing changes inside the frame.
- **Contrast of speed is the transition's punctuation:** 2.1 m/s reveal → 45.8 m/s corridor →
  7–11 m/s over the healer → 67.2 m/s fall → under 1 m/s on the top shot **[blend]**.

If a production needs a change of scale (flying into an object that holds another world), this
project gives no evidence for it; use a chapter written from a production that did it.

## 8. Failures and fixes

Each row: what was seen, the cause, the fix, and the number that closed it.

| # | Symptom | Cause | Fix | Check |
|---|---|---|---|---|
| 1 | Whole 30 s version discarded | Camera invented "in the spirit of" the clip | Rebuilt from measurements (section 6) | 32 of 34 landmark checks within 0.05 of frame height **[session]** |
| 2 | Three "cuts" built where the clip has whip turns; a back view read as a tilt | Reference read on a sparse sheet | Dense sheets; two whip turns at the measured times | Director had caught it: "from second 12 to 14, from 14 to 15 we have turns" |
| 3 | Version rejected after ~85 minutes | Interpretation of the brief was not sent before building | From then on the reading and an ETA go in the first message | Next build: 30–40 min announced, 26 actual **[session]** |
| 4 | "Push-in" missed twice (9.5 m creep; then 120 m in 3.5 s) | The word means different shots | Asked for and received a style clip | Final: low flight looking down 45° at up to 50 m/s, gaze −44° → −14°, subject enters from the top of the frame **[session]** |
| 5 | "Before second 5 it is very abrupt" | Copied drop + whip tilt + hard brake | One swoop (3.3 item 2) | Old clock 0–5.3 s: accel 122.6 → 37.8 m/s², braking −65.8 → −26.0, pitch rate 105.8 → 21.8°/s, pitch accel 490 → 26°/s², frames where speed drops before its peak 23 → 0 **[session]**. Cost stated: reference marks moved |
| 6 | Orbit felt like two jerks | Two whip turns of 2.05 s | One 360° circle, +2.0 s inserted with `K(t)` | Rates in 4.3; camera at chest height ≈1.2 m looking up 10–12° **[session]** |
| 7 | Director wanted no edit between top shot and frontal | Two cuts inherited from the clip | `sink` arc (3.3), frontal hold at 2.9 m, pull-back starts 0.13 s before his jump, then the camera keeps creeping backwards at 0.15–0.23 m/s so the direction never reverses **[session]** | `CUT_I = ()`; gaze rate ≤ 20°/s on the arc **[blend]** |
| 8 | Roots barely moved in frame during the fall | Heads only slightly faster than the camera, sitting at the bottom edge | Heads clearly faster, entering from the top; three behaviours (6 on the wall, 4 leaping, 4 overtaking late); fanned out | At 15.0 s all 14 heads in frame; each strand makes 0.6–2.3 turns and stays ≥ 1.70 m from the fall line; all touch him at 18.87–19.12 s **[log]** |
| 9 | Empty floor between crowd groups when looking down | 472 figures in separated cohorts | 728 figures, one cohort inside the entrance, entrance widened 5.2 → 15.6 m | Bow starts 0.85 s before the camera passes each row **[builder]** |
| 10 | "The well is flat… walls must not be flat" | Shaft was a box | 1018 tilted blocks, 1174 belts, spires, boulders; lean ±14°, roll ±12°, yaw ±45°; 23 blocks rejected near the fall line **[log]** | Relief only inwards under the lip where the roots crawl |
| 11 | Opening rejected | Set copied the reference's colour and creatures | Grey primitives separated by tone; mood goes to layout and prompt | "Without colour and primitive" |
| 12 | Yellow rays read as a still fan | Solid bars with both ends outside the frame show no direction | Burst: 14 bars defined in the *camera's* basis of the last frame (toward lens / right / up) so some pass the lens. Pull-in: 70 short pieces in 10 directions at 8.5 m/s that shorten and vanish at his back | Pieces in render: 38 at 36.40 s, 0 at 37.10 s; cocoon at 37.38 s **[log]** |
| 13 | "Why did he lie back down" | A beat copied from the clip contradicted his story; it had been flagged only at the end of a report, got no answer and went into six takes | Two existing hip keys edited in place, three added (section 9, pattern 2) | Head top above the figure’s foot reference at 27.0–27.6 s: 0.00 m → 0.93 m **[log]** |
| 14 | "Unchanged" frames differed by 0.4–1.9 % of pixels | New effect bars cast shadows on sets far below | `visible_shadow = False` on effect geometry | 0.0 % changed pixels outside the edited window **[session]** |
| 15 | Removing a set shifted everything built after it | One shared random stream | Burn the same number of random draws where the set used to be | Later geometry identical |
| 16 | Local commands stopped during take review | Six 1080p takes filled the disk | Review, overlays and transcription moved to the platform's cloud sandbox; only ≤ 30 MB copies come down | — |

## 9. Reproduce

These commands were used with the original builders and assets in the production folder.
They ran in background Blender.

```bash
Blender -b --python dragons_vstal.py -- drakony_vstal "$output_directory"
```

Builds the whole chain and prints the audits; the last lines are `SAVED_RAZLET`, `SAVED_VTYANUL`,
`SAVED_VSTAL`. Output: `previz_drakony_vstal.blend` and `beats_drakony_vstal.json`.

```bash
./render_var.sh drakony_vstal 8 938
```

Renders 1280x720 JPEG frames in 8 background processes on contiguous frame ranges (938 frames took
32–36 s **[session]**). It deletes `<version>/frames` first.

```bash
python3 encode.py drakony_vstal
```

Makes the clean master (bt709, no timecode — this is what goes to the video model), the review
copy with frame number, timecode and beat labels, and a contact sheet.

```bash
Blender -b drakony_vstal/previz_drakony_vstal.blend --python cam_profile.py -- 7.0 12.3
```

Prints the smoothness profile of a time window.

### Patterns worth copying

1. **Version = wrapper.** A small change is a script that `exec`s the previous builder into its own
   globals and then edits the scene. `dragons_vstal.py` is 56 lines.
2. **Edit an existing key, do not re-key.** Find the key nearest to the expected frame and fail
   loudly if it is not there:

   ```python
   fx = [fc for fc in fcs(man_hip) if fc.data_path == "rotation_euler" and fc.array_index == 0][0]
   for t, deg in ((17.3, -96.0), (17.5, -100.0)):
       f = fr(K(t) + DT)
       k = min(fx.keyframe_points, key=lambda p: abs(p.co.x - f))
       if abs(k.co.x - f) > 0.01:
           raise SystemExit("no hip key at frame %.2f" % f)
       k.co.y = math.radians(deg)
   fx.update()
   ```
3. **A pose can have two owners on purpose.** The sitting hero is `man` still lying at X = 90° plus
   `man_hip` bent to −83°…−100°. Standing up is the root rotating 90° → 0° while the hip unbends
   (27.83–28.17 s). Know which object owns which part before you touch a pose.
4. **Print a before/after table from the same sampler** (`sample()` before the edit and after it).
5. **A large change is a patched full copy** of the builder: `(old, new)` text pairs, each `old`
   must occur exactly once, otherwise the patch stops.
6. **Tag everything:** `ob["previz_build"] = <group>` and one collection per group, so audits and
   rebuilds address groups, not names.
7. **Effects that show direction are separate pieces with their own keys,** never one long bar.

## 10. Verify

Run by the builder on every build, or by a separate read-only script. Values are those of the
selected version; treat them as what this film measured, not as universal limits.

| Check | How | Selected version |
|---|---|---|
| Camera has one owner, two properties, no stray keys | list f-curves of the scene camera | 6 curves x 938 LINEAR keys **[blend]** |
| No cuts, or cuts exactly where intended | per-frame jumps of pitch and yaw | none; early version jumped 2016°/s and 2826°/s at f476 **[blend]** |
| Camera never stops | min speed over all frames | 0.068 m/s at f760; three slow stretches under 0.25 m/s (f683–729, f742–761, f861–876) **[blend]** |
| Roll | max of `rotation_euler[1]` | 0.000° **[blend]** |
| Per-beat speed, gaze and rates | table between markers | section 1 |
| Smoothness of a named window | `cam_profile.py` | fix 5 in section 8 |
| Reference landmarks | `REF_MATCH` table | disc centre 4 of 4 exact; arch marks moved on purpose **[log]** |
| Subject size | `SIZE` table | disc width 11.7 / 12.8 / 17.4 / 23.9 % of frame width against 11.5 / 12.5 / 17 / 23 in the reference **[log]** |
| Story objects are in frame when they matter | NDC of tagged points over time (`HEADS`, `WINDOW`) | 14 of 14 root heads at 15.0–15.5 s **[log]** |
| An effect is finished before the next beat | count of visible pieces over time | 0 at 37.10 s **[log]** |
| The rest did not change | per-frame difference of two renders, SAME / DIFF runs, threshold 0.2 % of pixels | fix 14 |
| The base is untouched | hash of the previous version's files after the build | equal **[plan]** |
| The file travels | open the copy in background Blender; libraries 0, images 0 | **[blend]** |

Then render 2–4 stills of the changed moment and **look at them** before reporting. Half of the
false "done" reports in this kind of work come from reporting numbers without opening a picture.

## 11. How the earlier and approved guides were used for video generation

### 11.1 Inputs

- **Model:** Happy Wan Prime, one pass, duration 39 s, 1080p, 16:9, audio on. 253.5 credits per
  take (6.5 per second); a take rendered in 25–30 minutes, six at once in the same time **[plan]
  [session]**.
- **Video 1:** the clean previs master, 1280x720, no timecode, no labels.
- **Images 1–3:** the three locations in order of appearance. Each was generated from the previs:
  render the named frame without people, describe the *shape* of the space from the builder's
  dimensions, test 2 pictures against the previs frame, then run the batch.
- **Images 4–5:** character sheets (face close-up left, full figure right, a thin line between).
  The face of the full figure is blurred by code; the prompt says so and says to take the face
  only from the close-up. Faces in the takes were sharp, the blur did not leak (13 of 13 on
  sheets) **[takes]**.
- **Image 6:** one crowd member (added by the assistant, flagged as such).
- Reference game footage was never attached to any generation and no voice was cloned from it.

### 11.2 Prompt skeleton (v5: 17,659 characters; v6: 21,584; both accepted by the model)

1. One sentence of form: length, one unbroken camera move, no cuts, no text on screen.
2. What Video 1 is: "Take from it only the layout: the camera path, the lens, the shot sizes, the
   camera speed, where every thing stands…"
3. **Legend, "What the shapes of Video 1 stand for"**: one line per placeholder, with seconds when
   a shape is seen briefly, and with "never purple, never boxes" where a placeholder colour or form
   must not come through.
4. One paragraph per character sheet and for the crowd.
5. "How they move", the magic, the sound.
6. **Timeline with exactly the previs beat windows** (23 windows, the same boundaries as the
   markers: `0-2.8 s`, `2.8-5.2 s`, … `36.6-39.1 s`).
7. One paragraph of look per location, tied to its image.

A new prompt version is a patch script over the previous one (`make_vN.py`, each `old` must match
once), with a `plan.json` beside it: director's notes, changes, what the assistant invented, what
was not checked, the launch. After patching, confirm the list of time windows is identical to the
previous version.

### 11.3 The split between previs and prompt

The director's corrections after the first takes settled this rule: **the previs says where, when
and which way; the prompt says who, in what state and what they feel.**

| Director's note | Previs | Prompt |
|---|---|---|
| "Let him be grey like the ground until the roots touch him, then he gets his natural look… this edit goes in the prompt" | untouched | state written three times: legend, the "before" window, the transformation window with its end second |
| "Remove the arms from the previs and describe the arm movement in the prompt" | arms hidden | "The box figure of the hero has no arms: this is on purpose and is never copied…" + arms in every window |
| "Let the yellow pull toward him and vanish" | 70 separate inward pieces | "Nothing radiates out of him here; every streak moves only toward him." |
| "Why did he lie back down" | hip keys edited | "he stays sitting upright and never lies back down" |
| "More emotion, he says 'finally' and starts laughing… more different effects… the hills behind crack" | untouched | two quoted English lines with seconds, an emotion arc across windows, a concrete list of spells, a legend line that the grey blocks behind him crack in the film |

A named game character given as "a type like X" contributed only the principle (each gesture a
different spell, several alive at once). No name and no look of that character is in the prompt.

### 11.4 Batches and what was observed

| Batch | Previs | Takes | Observed |
|---|---|---|---|
| v1 (13.6k chars) | `drakony_lestnica` | 6 | Castle matches Image 1 in 5 of 6; crowd and dark hall 6 of 6; hero fire and water, back veins, cocoon, hover 6 of 6. Healer turns to the cliff in only 3 of 6; one take doubled the healer; **previs purple on the roots in 3 of 6; the previs's white-topped cone on the horizon in 2 of 6** **[plan]** |
| v2–v4 | — | 0 | Prepared, never launched (no order) |
| v5 (17.7k) | `drakony_vstal` | 6 | Arms and gestures present with the armless previs, he never lies back, rays burst in all directions: 7 of 7 counting the v6 take. Purple still leaked in 4 of 6 (one faint), the cone in 2 of 6. The director picked take 2; in it the hero stays grey until about 23 s where 21.9 s was asked **[takes]** |
| v6 (21.6k) | `drakony_vstal` | 1 trial | "Finally" at 30.5 s (asked 30.6), "My power has returned" at 33.7–35.9 s (asked 34.4), laughter between and after; cracked glowing hills, a column of fire; roots wooden with turquoise tips, no purple. Flaws: crowd in beige cloaks with pink marks; camera reaches the healer later than the blocking (still far at 11.5 s); at 35–37 s fire and lightning rather than golden streaks **[takes]** |

Checks on a take without watching it: paired contact sheets (take frame with the previs frame of
the same moment inset, 24 beats), duration and frame count, audio levels, and a word-level
transcription for spoken lines. Transcribe the tail with the lines as a separate piece: a pass over
the whole file also "heard" a low-probability "Finally" at 25–28 s in music and effects.

### 11.5 After the take

- **Narration is a separate layer**, never an input to the video model. About 60–65 words fit a
  slow trailer voice in 39 s. A generated read is fitted locally: trim, `atempo` up to about 1.10,
  0.25 s lead-in, pad to 39.08 s; the take's own audio ducks under it with `sidechaincompress`.
- **Split-screen for review and showcase:** blocking on top (the 1280x720 master scaled to
  1920x1080), take below, 1920x2160; a 1280x1440 copy of about 22 MB for chat.
- **Showcase board:** the workflow is shown as prompts and pictures: PROMPT 1 (the whole film,
  roughly) with the early full-length blocking (row 9 of section 2), PROMPT 2 (the list of fixes)
  with the final blocking, then the assets, a take and the split-screen. Clips are not placed on
  the board; they go to the project folder.

## 12. Remaining flaws

Previs:

- The purple root strips and the white-topped cone were never recoloured or removed, although both
  leaked into takes in two batches. Text did not fix it; geometry would. The cone is most likely
  one of the `far_mountain_*` / `far_snowcap_*` objects (not confirmed by hiding them and
  re-rendering); the strips are the `TENT` material `tentacle`.
- At 13.5–13.75 s no root head is in frame (0 of 14 on two samples) **[log]**; the gap was reduced,
  not closed.
- The orbit is one circle; the reference clip had about two and a half. The question "one or two
  circles?" was asked once and never answered.
- Acceleration at the rush to the face reaches +166 / −175 m/s². It is a deliberate snap, but it is
  the harshest move of the take and no take was checked for how the model handles it in motion.
- The builder carries two clocks plus two inserted offsets, dead code from the earlier dragon
  story (`CAM_ROWS`, `cam_keys`, `q_head`), three excluded collections of that story (`HERO`,
  `EXTRA`, `QUEEN`, 47 objects) and 1309 actions. One early builder still has a stale header that
  names another file.
- The baked camera has 938 keys on each of six editable channels. A local hand revision is laborious (3.2).
- The file was opened only in Blender 5.1.2.

Generation:

- No take was watched in motion or listened to; lip sync with the two lines is unverified.
- The direction of the energy at 35–37 s cannot be judged from stills.
- Colour of crowd cloaks, the late arrival at the healer and the grey-to-natural timing drifted
  from the prompt in the trial take.
- The hero's lines and the narration share 30–35 s; the narration has not been re-timed.
- Which narration voice is final was not decided.

## 13. Director's phrases and what they turned out to mean

| He says | Do this |
|---|---|
| "Like this clip, but other actions and another setting" | Copy the clip's camera and timing from measurements; events and place are his; copy none of its look |
| "Without colour and primitive" | Grey primitives separated by tone; mood into layout and prompt |
| "At second N" + a screenshot | Old or new clock? Confirm against the screenshot's timecode; it is the truth |
| "Push-in", twice missed | Ask for a style clip before building a third guess |
| "Very abrupt, I need very smooth" on a copied stretch | His smoothness beats the copy there; profile, replace with one move, state what moved off the reference |
| "No edit, glide from the top shot to the frontal" | Remove the reference's cuts with one arc; the fast move rides on the subject's own motion |
| "They fly chaotically, fast, and the camera falls fast too" | Objects clearly faster than the camera, entering from the top of the frame, two or three behaviours, fanned out |
| "Walls must not be flat" | Blocks with scattered lean, roll and yaw; keep the camera's line clear |
| "Remove X from the previs, describe it in the prompt" | Hide the placeholder part; say in the prompt that its absence is on purpose; write the acting per window |
| "Let it pull toward him and vanish" | Direction as separate moving pieces plus one prompt sentence |
| "Why did he …, it's strange" | A copied beat contradicts his story: fix the pose, and next time ask about such a beat *before* building, in the first line |
| "Send the blocking after the first prompt and the final one" | The early rough full-length version and the approved one |
| "N batches" | N takes; total = N x a fresh quote, stated first |
| "Yes" to a question that offered two options | Take the smaller option and say so in the first line |
| A status question ("what's up", "ETA?") | Answer in two lines; it is not an order |

## 14. Checklist for the next production

1. Measure the reference: cuts, whips, landmark heights, rhythm, one-sentence handwriting.
2. Send your reading of the brief and an ETA before the first build.
3. Lay the sets out in one world along the camera's line; decide each transition as a physical move.
4. Camera = sparse rows → PCHIP → light smoothing → baked linear keys on one object; no roll; yaw
   never wrapped.
5. One clock function for every key; insert time by changing the clock.
6. Beats as data: markers, JSON, review labels, prompt windows from one list.
7. Greybox only: grey primitives, neutral placeholder colours, effects as separate pieces.
8. Print the audits; render stills; look at them.
9. Every director change is a new wrapper version; print before/after; prove the rest is unchanged.
10. Flag every invention and every reference beat that may contradict his story — at the top.
11. Hand-off: clean master + images in order of appearance + legend + timeline on the beat windows;
    acting, states and effects in the prompt.
12. Review takes on paired sheets and by transcription; say what was not watched or heard.
