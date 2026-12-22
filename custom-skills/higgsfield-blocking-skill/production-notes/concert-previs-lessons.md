# Concert production record: scale changes, camera continuity and a 20-second loop

Case record of one production: a 20 s looped music-film previs built in Blender
through 36 blocking versions and then used as the layout reference for AI video generation.

Film in one line: an artist walks down a night street singing → crash zoom into the pendant on his
chain → the pendant is a stadium → top-down entry and one even arc to the stage → orbit of the
performer → he throws the microphone → the microphone hangs at the top camera → the camera spirals
onto the tiled head → the tiles become city blocks → descent into the street → frame 1 again.

The shot problems documented here include "zoom into an object and there is another world",
seamless join between locations or scales, a loop (the next, unexported frame matches the start), crash zoom, speed ramps,
"the object must not stop", entering a world from straight above, "the transition is abrupt, make it
smoother", an object that turns into the next world, stretching a transition, or handing a greybox
blocking to a video model as a reference.

## 0. Evidence labels and scope

Every number below carries one of these labels. Do not promote a weaker label to a stronger one when
reusing the text.

| Label | Meaning |
|---|---|
| **[M]** | Measured for this chapter from `rap_chain_previz_v36.blend` (and v33 for comparison) by read-only background Blender: f-curves read, 480 frames sampled through the depsgraph. Nothing was saved, rendered or generated. |
| **[A]** | Stored build audit (`qa/vNN/build.json`), written by the build scripts at build time. v33 audits apply to v36 wherever v36 is curve-identical to v33 (see 1.2). |
| **[S]** | Constant or law read from the project's stage scripts (`blender/rc_*.py`, `blender/build_v36.py`). Baked into keys by the build; not re-derived here. |
| **[H]** | Session history: reports and measurements made during the production (PSNR of rendered frames, earlier versions, rejected variants). Not re-measured. |
| **[G]** | Notes on generated takes (`assets/video/*/plan.json`). Judged from still frames and audio waveform correlation only. Nobody in this pipeline watched playback or listened. |

Status words used for techniques: **selected** (in final v36), **superseded** (worked, later
replaced), **rejected** (the director refused it), **observed** (what generation did), **open**
(unresolved).

Project filenames and examples below identify historical evidence. The stage scripts and Blender projects are not bundled with this skill. Model settings, prices, permissions and delivery conventions were specific to this production. The contributor who made the measurements reported the following.

Project facts: Blender 5.1.2, scene `PVZ_rap_chain`, 24 fps, 1920×1080, EEVEE, motion blur on,
shutter 0.5, position `START`, frame range 1–480 **[M]**. Frame ↔ time: `t = (f − 1) / 24`. The last displayed frame starts at 19.958 s and occupies the final 1/24 s of the clip.

## 1. The final film (v36)

### 1.1 Shot map

Active camera is switched by timeline markers bound to cameras. Spans and lens values are **[M]**;
distances in the stadium are in stadium-local metres.

| Frames | Time | Active camera | What the camera does | Measured |
|---|---|---|---|---|
| 1–73 | 0.00–3.00 s | `CAM_A_pushin` | Low wide lead-in: 12 mm, lens 0.83 m above the ground, 1.85 m in front of the hero, creeping in ~4.8 mm/frame while he walks on a treadmill | camera→pendant 1.862 → 1.476 m; turn ≤ 0.05°/frame mean |
| 74–89 | 3.04–3.67 s | `CAM_A_pushin` | Crash zoom along a ray into the pendant; camera rises to chest height and eases square to the pendant axis | camera→pendant 1.365 → 0.074 m in 16 frames; peak step 0.216 m/frame at f75; height 0.91 → 1.52 m; lens 12 → 14 mm (f79–89); turn ≤ 1.95°/frame |
| 90–100 | 3.71–4.13 s | `CAM_B_fpv` | Same picture at full scale: straight down on the stadium, pure push, no rotation | distance to centre 955 → 508 m; closing step 75 → 24 m/frame; elevation 90.0°; turn 0.00°/frame; roll 0.00° |
| 101–177 | 4.17–7.33 s | `CAM_B_fpv` | One even arc from top view to frontal | elevation 90° → 4.2°; plateau 1.28–1.31°/frame from ~f118 to f170, max 1.35; radius 487 → 66 m; closing step falls monotonically 20.9 → 4.1 m/frame; roll 0.00° to f168; stadium centre at NDC (0.5, 0.5) to f171 |
| 178–204 | 7.38–8.46 s | `CAM_B_fpv` | Frontal FPV rush low over the crowd to the stage (untouched since v19) | 66 → 4.1 m; turn up to 4.63°/frame at f197; roll up to 11.1° at f191 |
| 205–290 | 8.50–12.04 s | `CAM_B_fpv` | Orbit of the performer, ends low in front of him | radius 3.2–3.7 m; height 1.2–2.4 m; ~290° of azimuth between f208 and f272; 18 mm; turn mean 3.6, max 5.8°/frame at f255 |
| 291–305 | 12.08–12.67 s | `CAM_B2_back` | **Hard cut** (copied from a reference): behind the performer, the throw; mic leaves the hand at f304 | 26 mm; camera step 21 mm/frame |
| 306–336 | 12.71–13.96 s | `CAM_B3_top` | **Hard cut**: top-down camera rising with the spinning mic, then the mic hangs at the lens in slow motion (from f325) | 24 mm; camera step up to 5.4 m/frame at f321; turn up to 5.3°/frame at f319 |
| 337–409 | 14.00–17.00 s | `CAM_B3_top` | Mic keeps tumbling and never stops; camera creeps, then spirals in and "rides" the head onto one seam; tiles grow walls f384–400 | camera step never zero (min 1.33 mm/frame at f404); turn ≤ 1.04°/frame |
| 410–480 | 17.04–19.96 s | `CAM_L_loop` | Straight down above the tile city, descent between towers, tilt up to the opening framing, lands one step before frame 1 | step 14.1 m/frame at f410 → 5 mm at f479; lens 24 → 12 mm; turn ≤ 3.52°/frame at f452 |

Three joins were designed to read continuously, with distinct evidence for each. At f90 the two camera transforms agree in stadium coordinates through an overlap. At f410 a textured roof surface, a street opening and matched camera motion approximate the projected view of the grille. At the loop seam, f481 matches f1 in position and the ordinary one-frame movement is approximated across f480→f1. Sections 4.3, 4.8 and 4.9 give the errors and image checks. Inside the stadium, f291 and f306 are deliberate editorial cuts from the throw reference.

### 1.2 What v36 changed against its base

v36 is v33 with the stadium entry rebuilt. Compared curve by curve **[M]**:

| Camera | Frames that differ from v33 | Largest difference elsewhere |
|---|---|---|
| `CAM_A_pushin` (keys f1–96) | 74–96 | 0.0 |
| `CAM_B_fpv` (keys f90–293) | 90–183 | 0.0 |
| `CAM_L_loop` (keys f407–483) | none | 0.0 |
| `S_scroll.location.y` | none | 0.0 |

`build_v36.py` also renames two markers (`RC_over_rim` → `RC_top_view_perpendicular`,
`RC_whip` → `RC_swoop_to_frontal_fpv`) and touches nothing else **[S]**. So every v33 audit of frames
outside 74–183 holds for v36.

## 2. Scene architecture and key owners

### 2.1 Worlds, sets and scale links

| World | Root / collection | Where it lives | Link to the previous scale |
|---|---|---|---|
| Street (set S) + hero A | `S_scroll` (empty), hero under `A_hero_root` at the origin | world origin | — |
| Stadium (set B) | everything under `B_root` (static empty at (0, 69.4, 2471.8), scale 1) **[M]**, collection `RC_B_world` | full scale, far from the street | `RC_mini_stadium`: empty, child of `A_hero_pend`, collection instance of `RC_B_world`, scale 1/14000 **[M]**. The pendant (3.66 cm) *is* the stadium |
| Chest around the stadium | `RC_giant_setA`: collection instance of `RC_A_world` at scale 14000 **[M]** | around `B_root` | From inside the stadium the camera still sees the chest, chain and rim it just left |
| Planet inside the mic head | `RC_mini_micworld`: child of `B_mic`, instance of `RC_C_world`, scale 1/560; the planet set itself is built 1:200, so 1 m of mic = 112 km of planet **[M][S]** | inside the mic head | Legacy of the planet-fall versions. In the final it only supplies what shows through the seams between tiles (sea = the blue seams) |
| Tile city | `C_tile_walls` on the mic head; `S_city_roof`, `S_city_attic` in the street set | — | **Not an instance.** Matched geometry: tile edge 13.79 mm × K 5281 = 72.8 m block; seam 1.41–1.76 mm = 7.4–9.2 m street **[A]** |

Rule: **one world, two representations.** The big world exists once at full scale; the small object
carries an instance of it at 1/K. Camera 1 lives in the small space, camera 2 in the big one, and a
marker swaps them on a frame where the two poses map onto each other.

Why not a single-space miniature **[H]**: float32 precision, light power scales with K², depth of
field does not scale, and nobody can hand-edit it.

### 2.2 Who owns the keys

All **[M]** unless marked. "per frame" = one key on every frame of the span.

| Object | Parent | Keyed property | Keys / span | Interpolation |
|---|---|---|---|---|
| `CAM_A_pushin` | none | `location` (+ 3 `NOISE` modifiers = handheld) | 29–35 per channel, f1–96 | sparse BEZIER to f73; per frame LINEAR in the rebuilt window 74–96 |
| | | `rotation_quaternion` | 29–32, f1–96 | same |
| | | `data.lens`, `data.clip_start` | 20 each, f1–96 | BEZIER |
| `CAM_B_fpv` | `B_root` | `location`, `rotation_quaternion` | 118–134, f90–293 | per frame LINEAR f90–184; sparse BEZIER after |
| | | `data.lens`, `data.clip_start` | 15 / 14 | BEZIER |
| `CAM_B2_back` | `B_root` | `location` 2 keys, `rotation_quaternion` 6–9 keys, f291–308 | | BEZIER |
| `CAM_B3_top` | `B_root` | `location`, `rotation_quaternion` | 99–107, f306–413 | BEZIER |
| | | `data.clip_start` (99 keys), `data.dof.aperture_fstop` (5), `data.dof.use_dof` (off at f373/374, CONSTANT) | | |
| `CAM_L_loop` | none | `location`, `rotation_quaternion`, `data.lens`, `data.clip_start` | 77 each = per frame f407–483 | BEZIER |
| `CAM_P_grid` | `B_root` | none | — | Build-time camera that rendered the tile texture for the roof plane |
| `S_scroll` (empty) | none | `location.y` | 163, f1–481 | LINEAR |
| `A_hero_hips`, legs, spine, head | `A_hero_root` (static) | walk channels | 163 each, f1–481 | LINEAR per frame (+1 CONSTANT) |
| `A_hero_shR/elR`, `A_hero_pend` | | 2 keys (f1, f90) | | frozen arms, pendant at rest |
| `B_hero_*` (FK empties) | `B_hero_root` | `rotation_euler` | f90–336 | BEZIER; left arm `B_hero_shL`, `B_hero_elL` mostly LINEAR (held pose) |
| `B_mic` | `B_root` | `location` (155–168), `rotation_quaternion` (167–201) | f90–413 | BEZIER |
| `B_crowd_*` | `B_root` | shape keys `g0`, `g1`, `g2` | 267–274 | BEZIER |
| `C_tile_walls` | `C_grille` | shape key `rise`: 0 at f384 → 1 at f400, smoothstep values | 19, per frame f383–401 | LINEAR |
| | | `hide_render`, `hide_viewport` | hidden until f384 | CONSTANT |
| `C_grille_wire` | `C_root` | shape key `thin` 0 → 1 over f338–362 **[A]** | 78 | BEZIER |
| `C_root` | none | `scale`, 2 keys (f1, f409.75) | | CONSTANT: removes the planet world at the swap |
| `RC_giant_setA` | none | `hide_*`: hidden f1, shown f90, hidden f410 **[A]** | 4 | CONSTANT |
| `S_ground`, `S_sky`, `S_city_roof`, `S_city_attic` | `S_scroll` | `hide_*`; roof plane hidden from f431 **[A]** | 3–4 | CONSTANT |
| Planet materials | — | `RC_road` MixShader factor, f384–396 **[A]** | | fades sea and land to asphalt grey (0.085, 0.087, 0.092) |
| Street materials | — | mix to a flat emission, keys 1:0, 77:0, 86:1, 199:1, 200:0 **[A]** | | the street leaves on the colour the pendant world starts on |

Consequences worth copying:

- Cameras that live in a far-away world are **children of that world's root** (`B_root`), so their
  f-curves hold small, precise local numbers. `B_root` sits at z ≈ 2472 m, where world matrices have
  a float32 quantum of about 0.24 mm **[H]**: do the maths in root-local space from the curves, never
  from `matrix_world`.
- Collections cannot be animated. Visibility is per-object `hide_render` + `hide_viewport` keys with
  CONSTANT interpolation; a whole world is removed by a CONSTANT `scale` key on its root.
- Markers that switch cameras: f1 `CAM_A_pushin`, f90 `CAM_B_fpv`, f291 `CAM_B2_back`, f306
  `CAM_B3_top`, f410 `CAM_L_loop`. The other markers only label beats (f74 push-in, f110 top view,
  f123 swoop, f205 orbit, f304 release, f325 slow-mo, f372 ride starts, f389 seam faces the lens,
  f408 camera rides the seam, f480 loop point).

### 2.3 Leftovers still in the file (open)

- `CAM_E_city`, `CAM_G_arena` with their rigs, the arena debris, the finale effects and 17 markers
  after f480 belong to abandoned long-film endings (v8–v16). No marker inside 1–480 binds them.
- The file also holds an unrelated scene of another project and a character-asset scene. It opens on
  `PVZ_rap_chain`. Size 66 MB, already compressed.
- `CAM_B3_top.data.lens` has 73 keys but evaluates to a constant 24 mm over the film.

## 3. Build method

**Stages, not one script.** The scene is built by stage scripts `rc_NN_<what>.py`. Each stage loads
the shared module, tags what it creates (`ob["rc_build"] = STAGE`), and starts with
`clear_stage(STAGE)`, so a rebuild touches only its own objects. A stage that clears objects forces a
re-run of every stage that reads them; back up before a clearing stage (one edit lost a constant,
the `NameError` came after `clear_stage`, and the scene was left half built **[H]**).

**Parameters are dictionaries overridden from outside:**
`WALK.update(globals().get("WALK_SET", {}))`. Timing constants are read the same way with the old
values as defaults, otherwise older versions stop rebuilding identically.

**A new version is a wrapper, not an edit.** It sets `*_SET`, reads the source of the big stage,
checks that each patch anchor occurs exactly once, inserts an `exec` of its own part, and runs it:

```python
_src = open(_g).read()
for _t in (_pic, _hook):
    if _src.count(_t) != 1:
        raise RuntimeError("patch target not found exactly once: " + _t)
_src = _src.replace(_pic, "grid_view_asphalt_f%d.png").replace(_hook, _run + _hook)
exec(compile(_src, _g, "exec"))
```

File names the stage writes to disk are patched too, or versions overwrite each other's textures.

**Every version is a fresh background build from a copy of the approved base**, never on top of the
previous version and never in the director's open file:

```bash
Blender -b <copy of base>.blend --factory-startup --python build.py -- <out.blend> <build.json> stage_a.py stage_b.py
```

v19 was the base for v21–v33 (v33's audit names `rap_chain_previz_v19.blend` as its source **[A]**);
v33 was the base for v34–v36. After each build the base's checksum is compared: it must not change.
One stage (`rc_16_loop.py`) is not idempotent, which is one more reason to always start from the
base **[H]**.

**Dry run before mutation.** Load the shared module into a namespace, compute the per-frame table
(hero share of frame, camera turn in °/frame, jerk, clearances, speeds) and return it. Dry runs
caught the hero behind the camera, a 20–25°/frame whip and a camera at 3.3 m instead of 1.5 m before
anything was built **[H]**.

**Rebuilding one window between untouched neighbours** (the v36 pattern, `blender/build_v36.py`):

1. Refuse to run unless the open file is the base and the output name is the new version.
2. Read both cameras' curves with modifiers muted (`base()`), and the instance matrix per frame from
   the depsgraph.
3. Express both cameras in one local frame of the destination world (centre at 0, world axis = Z).
4. Compute the new window; write it as per-frame LINEAR keys (`rekey`), and rewrite the neighbours
   with their own old values.
5. Audit: `keep_a`, `keep_b` (largest change on frames that must not change; must be 0), `join_gap`
   in metres, a per-frame table, and the marker list.
6. `save_as_mainfile` to the new name only.

**Keep the builder in the project.** The v34–v36 builders were written in a temporary folder that
was cleaned between sessions; v35 and v36 had to be recovered from the session log **[H]**.

**Per version:** its own `.blend`, three videos (clean blocking, review with timecode and beat
labels, `loop_x3`), a script snapshot, and `build.json`.

## 4. Camera rigs and laws

Each rig: purpose → rig → pose and aim → timing and interpolation → verified numbers → status.

### 4.1 Low wide opening on a treadmill (selected)

**Purpose.** "First shot: only the artist, walking and rapping on a street", framed like a reference
still, while the pendant join downstream must not move.

**Rig.** The hero never leaves the origin. The whole street is parented to the empty `S_scroll`,
whose `location.y` is keyed LINEAR. The camera `CAM_A_pushin` is unparented.

**Pose and aim.** Solved from three measurements of the reference still: head top at 28.5 % of frame
height, feet at 91.7 %, horizon at 61.5 % → 12 mm lens, lens 0.831 m high, 1.851 m from the hero,
tilt up 11.04° **[H]**. Position (0, −1.851, 0.831) → (0, −1.5, 0.831), aim point (0, 0, 1.192)
**[A]**. Orientation is an aim-locked quaternion computed from the noise-free position; handheld is
three `NOISE` f-curve modifiers on `location` at half the usual strength, ended before the join.

**Walk** (compass gait, **[S]**):

```python
STEP_LEN = 2.0 * LEG * math.sin(rad(AMP))
DY = STEP_LEN / STEP

def walk_at(f):
    u = (f - F_START) / STEP + PHASE
    k, t, e = math.floor(u), u - math.floor(u), w_env(f)
    th_st = math.asin(STEP_LEN * (t - 0.5) * e / LEG)
    th_sw = math.asin(STEP_LEN * (0.5 - t * t * (3.0 - 2.0 * t)) * e / LEG)
    thL, thR = (th_st, th_sw) if k % 2 == 0 else (th_sw, th_st)
    c = math.cos(math.pi * u)
    return dict(thL=thL, thR=thR, hips_z=LEG * (math.cos(th_st) - 1.0),
                hips_yaw=-rad(YAW) * c * e, spine_rz=rad(TWIST) * c * e)
```

The stance leg is linear in time (so the foot does not slide on the moving ground), the swing leg is
a smoothstep, and the hips drop by `LEG·(cos θ − 1)`.

**Timing.** One step = 15 frames = one beat at 96 BPM; amplitude 22°, leg 0.92 m, step 0.689 m, 1.103
m/s; hips yaw ±4°, spine twist ±7°, nod ±5°, lean ±2° **[S][A]**. The envelope
`w_env = 1 − smoothstep(74, 84, f)` stops the walk during the crash zoom, and the ground offset is
integrated with the same envelope.

**Verified.** `S_scroll.location.y` advances 0.04595 m/frame from f1, stops by f85, holds 3.584 m at
f89–90 **[M]**. Foot z min/max 0 mm, pendant matrix unchanged after the stop, loop pose difference
0.0 **[A]**. The camera closes ~4.8 mm/frame, so relative to the ground it backs away at 0.987 m/s
**[A]**: the picture reads as "camera retreats in front of a walking man".

**Loop trick.** Between its two keyed spans (f1–89 and f410–481) the LINEAR segment of `S_scroll`
rewinds the street from +3.584 m to −3.263 m while the street is hidden; from f410 it advances at
walking speed again and reaches 0 at f481, which is the frame-1 state **[M]**.

**Gotchas [H].** The giant instance of this set, needed later, swept through the street as a
motion-blurred trapezoid: hide it on f1–89 with visibility keys. A `clip_end` of 30 m set for the old
room cut the street: 400 m. "Primitive model whose arms don't move" = constant keys on every figure
channel in one pose.

**Earlier (superseded).** v14: 24 mm, start 6.5 m away, slow push 0.4 m/s to f73, crash 4.6 → 0.7 m
in 9 frames, in a studio room. Replaced by the street opening in v22–v24.

### 4.2 Crash zoom into an object (selected)

In this shot the main push is camera travel. A small focal-length change from 12 to 14 mm accompanies it. The camera flies along a ray to the join pose and must arrive
with the next camera's speed. The law used from v3 on **[S]**:

```python
def dive_solve(p0, d0, v0, D, T, beta):
    ed = p0.dot(d0)
    U0 = ed + math.sqrt(ed * ed - p0.length_squared + D * D)
    target = U0 * (1 + beta) / (v0 * T)
    lo, hi = 1e-3, 40.0
    for _ in range(80):
        Q = 0.5 * (lo + hi)
        if math.sinh(Q) / Q < target:
            lo = Q
        else:
            hi = Q
    return dict(p0=p0, d0=d0, v0=v0, U0=U0, Q=Q, beta=beta, scale=v0 * T / (Q * (1 + beta)))

def dive_u(x, dv):
    bt = dv["beta"]
    return dv["scale"] * math.sinh(dv["Q"] * ((1 + bt) * x - bt * x * x))
```

`x = 1` at the start, `0` at the join; position `p0 − d0·u`. `beta = 0.96` gives a soft entry, `0.3`
plus a small Gaussian gives a near-constant exponential zoom, `0` stalls in the middle **[H]**.

- Measure zoom as **ln of distance per frame**. It must be continuous through the camera swap. In
  v36 around the swap: ln(1120/1031) = 0.083, ln(1031/955) = 0.077 across the swap, ln(955/880) =
  0.082 **[M]**.
- v36 aim through the crash: the direction from the world centre is slerped from its f73 value to
  the pendant axis with a smoothstep over 16 frames (f73–89), and the leftover rotation of the first
  frame is faded with the same weight. Elevation in the stadium frame goes 60° → 90.0° at f89; turn
  ≤ 1.95°/frame (v33: 4.63) **[M]**.
- Scale-aware near clip: `CAM_A.clip_start` falls from 4.7 mm to 0.4 mm as the lens reaches 7 cm
  from the pendant **[M]**.
- Handheld noise must end before the join. A long blend-out leaked into the join frames and showed
  as a 9.3 jump in the key read-back **[H]**.
- Smaller entry object → the same frames give a zoom three times deeper and harsher. A thick chain
  cuts into the rim of the world inside. The character image kept a big chain; the previz chain was
  made minimal: "we will zoom under it" **[H]**.
- Music: the track fragment is cut so the chorus drop lands on f90, the entry frame **[H]**.

### 4.3 World-inside-object join (selected)

Director: "we are not doing a transition, we get too close to the chain… this *is* the chain in
which the concert is happening." An orb in space and a far arena still read as a transition. Only
one thing worked: the pendant physically is the stadium.

```python
scn.frame_set(F_CUT)
Wp = pend.evaluated_get(dg).matrix_world.copy()
qp = Wp.decompose()[1]
g_hold = Wp @ Vector(PEND_C)
Bc = ROOM + (g_hold - a_ref) * K
root.rotation_quaternion = qp @ RFIX.to_quaternion()
root.location = Bc
big.instance_offset = Bc
small.instance_offset = g_hold

mini = empty("RC_mini_stadium", PEND_C, parent=pend)
mini.rotation_quaternion = qp.inverted()
mini.scale = (1.0 / K,) * 3
mini.instance_type, mini.instance_collection = "COLLECTION", big

giant = empty("RC_giant_setA", Bc)
giant.scale = (K,) * 3
giant.instance_type, giant.instance_collection = "COLLECTION", small
```

- **Overlap keys.** Both cameras carry the join. In v36 `CAM_A` is keyed to f96 and `CAM_B` from f90;
  mapped through the instance matrix, the two poses differ by ≤ 0.002 m at stadium scale and 0.000°
  on every frame 90–96 **[M]**. Near the join keys sit on every frame; far from it sparse Hermite
  keys are enough.
- **Take join positions from the evaluated depsgraph after `frame_set`**, not from analytic FK: a
  1.57 mm disagreement on the pendant was 55 m in the big world **[H]**.
- **Round-trip check of the link:** big-world point → through `mini` → through `giant` → back. Error
  0.0002 m **[H]**.
- **Light.** Shadowless suns in a collection that is not instanced light all worlds alike. Stage
  lamps use `use_custom_distance`. Light linking broke joins and was removed **[H]**.
- **Clip is scale dependent.** A 27 mm `clip_start` at stadium scale was 3 km at planet scale and
  popped near objects at the swap. The opposite error: a `clip_start` curve that had collapsed to
  0.25 mm destroyed depth precision at 47 m and flashed the floor for one frame. Working formula from
  the distance `dd` to the nearest object **[H]**:
  `clip_start = min(0.05, max(2.5e-4, min(dd − 0.072, near) / 4))`. In the final, `CAM_B3_top` clip
  runs 50 mm → 3 mm over f336–409 where the old curve sat at 0.25 mm **[A]**.
- **Entry colour.** Street materials fade to a flat emission of the colour measured in the join frame
  (32-bit EXR probe: 0.00696, 0.00263, 0.00611), so the last frames before the swap stand on the
  same dark as the first frame inside **[A]**.
- **Hidden join without a shared world** (superseded with the long endings): the hero's body covers
  the lens for 2–3 frames, or the camera passes through a surface. The director accepts these; he
  does not accept a hard cut the operator invented.

History of K: 4400 (v3: tiers r = 210 m ≈ 4.8 cm, pendant 11.6 cm) → 14000 (v17: pendant 3.66 cm)
**[H][S]**.

### 4.4 Entering the world from straight above, then one even arc (selected: v36)

**Why.** After a batch of takes the director said the result was "still sloppy" and proposed a top
view first, then frontal FPV. The reason it helps the video model: the camera travels on the
object's axis, the face of the medallion *is* the stadium seen from above, and the same concentric
circles fill the frame before and after the scale flip. An oblique entry over the rim left the model
room to invent its own transition device.

**Frame of work.** Spherical coordinates around the world centre in the world's local frame: radius,
elevation, azimuth are three independent laws; orientation is a fourth.

| Channel | Law (v36) **[S]** | Measured **[M]** |
|---|---|---|
| Radius | Equals the base to f92. Then speed only falls: `r(f) = r(FV0) − cruise·n − (v0 − cruise)·tau·(1 − exp(−n/tau))`, `n = f − 92`; `tau` by bisection so the radius meets the base at the join f177 | closing step 75.2, 57.8, 44.3, 34.1, 26.6, 20.9 … 4.1 m/frame, monotone |
| Elevation | Exactly 90° to f100. Tilt rate ramps up over 20 frames as a half cosine to a constant `omega` (bisection for the total angle); on the last 6 frames the base's tilt rate is blended in | 89.8° at f104, 86.2° f112, 77.1° f120, then −1.29°/frame to 5.2° at f176 |
| Azimuth | Smoothstep from 0 to the base azimuth over f100–160 | 0.0° at f101 → 7.0° at f160 |
| Orientation | Look at the world centre; the "right" vector is horizontal and set explicitly from the azimuth, so the horizon is level. The base's residual rotation is blended in only over f170–184 | roll 0.00° to f168, 3.8° at f176, 4.5° at f178 |
| Alignment on the object | Direction slerp to the axis over 16 frames (f73–89) | turn ≤ 1.95°/frame |

```python
def r_decay(f, tau):
    n = float(f - FV0)
    return rad[FV0] - cruise * n - (v0 - cruise) * tau * (1.0 - math.exp(-n / tau))


def tilt_table(omega):
    table, total = {}, 0.0
    for i in range(int(round((JOIN - FT0) / DT)) + 1):
        x = FT0 + i * DT
        if i and i % int(round(1.0 / DT)) == 0:
            table[int(round(x))] = total
        rate = omega * 0.5 * (1.0 - math.cos(math.pi * min(1.0, (x + 0.5 * DT - FT0) / T_UP)))
        rate += (rate_join - rate) * smooth((x + 0.5 * DT - (JOIN - 6.0)) / 6.0)
        total += rate * DT
    return table


def level(p, phi):
    fwd = (-p).normalized()
    right = Vector((math.cos(phi), -math.sin(phi), 0.0))
    up = right.cross(fwd).normalized()
    m = Matrix.Identity(3)
    m.col[0], m.col[1], m.col[2] = right, up, -fwd
    return m
```

Constants: `FV0 = 92`, `FT0 = 100`, `T_UP = 20`, `JOIN = 177`, `FB = 184`, `DT = 0.05` frame, both
bisections 80 steps **[S]**.

Gotchas:

- At a straight-down view a polar rig degenerates: azimuth becomes frame roll. Set "right" explicitly
  (`level`), not through world Z. The same choice decides what is at the top of the frame.
- Before a slerp from the identity quaternion to a leftover rotation: `if delta.w < 0:
  delta.negate()`, or the correction goes the long way round.
- When baking quaternions frame by frame, keep the sign continuous:
  `if q.dot(prev) < 0: q.negate()`.

**Rejected on the way.**

- **v34** (misreading): "start with a top view" was read as the start of the *film*; a top view was
  put on the street in frame 1 and on the loop seam. The director answered with a screenshot of the
  review at 0:04 and "I mean we fly perpendicularly into the scene, and from the top view there".
- **v35** (first top entry): "the transition is abrupt and the camera rotation is abrupt too, make
  it smoother". Measured at the time **[H]**: speed over the stadium fell five-fold in 5 frames and
  then rose again (the *distance rhythm of the old path* had been carried onto the new trajectory),
  gaze turn up to 2.0°/frame in the arc, roll up to 17°, alignment on the medallion 4.6°/frame over
  10 frames.
- For contrast, the v33 base in the same frames **[M]**: oblique entry at 33° elevation, roll up to
  23.5° (f137), closing step 34.8 → 1.5 m/frame between f98 and f110 and back up to 4.0.

**Remaining flaw.** The level-horizon property holds only on f90–169. The untouched rush after f184
still rolls up to 11.1° (f191) and turns 4.63°/frame (f197) on the way into the orbit **[M]**.

### 4.5 FPV rush, time ramps and the orbit (selected, unchanged since v19)

"Somewhere we speed up, somewhere we slow down on accent shots or transitions" is not keys on every
object. It is **one clock** that both the world and the camera ride **[S]**:

```python
def clock(keys, f):
    f = float(f)
    if f <= keys[0][0]:
        return keys[0][1] * (f - keys[0][0])
    g = 0.0
    for (a, ra), (b, rb) in zip(keys[:-1], keys[1:]):
        if f >= b:
            g += 0.5 * (ra + rb) * (b - a)
            continue
        x = (f - a) / (b - a)
        return g + (b - a) * (ra * x + (rb - ra) * (x ** 3 - 0.5 * x ** 4))
    return g + keys[-1][1] * (f - keys[-1][0])
```

`keys = [(frame, time rate)]`, smoothstep between keys, the function returns the integral. Choreography
and the camera path are written in source time and read through `tau(f)`, so camera and world slow
together; bank and heading are computed in source time too. A hero who stays in real time while the
world freezes gets his own clock.

- Rate keys of the concert **[S]**: 1.0 to f194; 0.55 on arrival at the artist (f203–219); 1.35
  through the orbit (f229–268); 0.4 on the wind-up and throw (f277–296); 1.0 (f299–318); 0.05 for
  the hang from f325.
- Landmarks that must hit exact frames are retimed through a monotone PCHIP (Fritsch–Carlson);
  clamp the argument outside the knots because PCHIP extrapolates.
- If an end event must stay on its frame, solve one of the rates by bisection.
- Path of `CAM_B`: control points with speeds, PCHIP time anchors, look target blended between "the
  stage" and "along the path" by distance (240 m / 700 m), rotation smoothed with a Gaussian of σ =
  1.8 frames **[S]**. Aim is smoothed, not rate-limited.
- Orbit **[M]**: radius 3.18–3.70 m, height 1.23–2.38 m, azimuth −121° (f208) → +171° (f272), then a
  settle low in front (f272–290, height 1.2–1.4 m), 18 mm.
- FPV pass about 0.7 m over heads; the audit required ≥ 0.6 m against a 1.9 m body, checked against
  crowd vertices at peak bounce **[H]**.

Rules that came out of this section **[H]**: never overtake the hero with a small lateral offset (a
140° pitch whip) — go around by polar angle; a frontal low camera at a landing flattens the pose, use
¾; use smoothstep for whips (peak 1.5× the mean; smootherstep gives 1.875×); a 180° whip is a
rotation about the camera's own up axis in that frame, not a pitch over the top.

### 4.6 Reference-copied shots: behind the thrower and the top-down mic (selected)

Director: "exactly the same angle, the same timing, the same slow-mo as in this video" (a ball
reference). Copy structure and timing; change only what he names.

- Extract reference frames at 0.09–0.13 s steps; build a beat table per reference frame: position in
  frame, share of frame width, shot size, cuts.
- Anchor: `k = f − F_T`, with `k` the reference frame number. Here `F_T1 = 291` (cut to the back
  view, 15 frames as in the reference) and `F_T2 = 306` (cut to the top camera) **[S]**.
- `CAM_B2_back`: two positions and two aim points, 26 mm **[S]**.
- `CAM_B3_top` is defined **relative to the mic head**: distance table `d(k)` from 6.3 m at k = 0 to
  0.171 m at k = 66, look-down elevation 90° → 52°, frame yaw, and NDC offsets of the head, all as
  PCHIP tables **[S]**. Distance per `k` for a wanted share of frame width:
  `d = size · lens / (36 · share)`, interpolated in log distance. The head's share copies the
  reference ball: 13 → 21 → 29 → 37 → 44.5 → 49 % of width **[H]**.
- Cuts inside one timeline: put a continuation key 0.02 frame before each cut, or the motion blur
  of the last frame smears into the jump. With shutter 0.5 / `START`, extend holds 2 frames past the
  end of the film **[H]**.
- Keys copied from a reference ease to a stop at a cut. If free motion follows, hand over 4 frames
  early and continue the velocity of the last two frames, blended over 10–14 frames **[H]**.
- Mic spin: about 3 turns before the cut, up to 50°/frame (`MIC_SPIN` added on top of `MIC_PHI`),
  after "spin the mic even more" **[H][S]**.

### 4.7 "The object must not stop": the ride (selected: v28 law)

Director on review timecode 14:14–16:13 (seconds:frames ≈ f351–398): unnatural camera movement and
object rotation; "it should not stop abruptly, maybe slow down, while the camera already starts
moving a little in advance and flies inside with a circular move".

What was wrong in v27 **[H]**: the mic and the zoom fully stopped for 16 frames, an artificial 47°
correcting turn, the push started from zero. Before that (v25/v26) the camera was rigidly locked to
the spinning mic, which made the mic look frozen: motion is only visible relative to the camera.

The accepted profile **[A]**:

| Quantity | Profile |
|---|---|
| Time rate | 1 → 0.217 at the swap, **never 0** (slows from f344) |
| Mic spin | 4.04 → 2.6 (plateau) → 0.83 °/frame, same axis (axis drift 0.0°) |
| Mic travel | 120.6 mm/frame at f336 → 4.9 at f408 |
| Zoom, ln/frame | 0.048 (f336) → 0.0122 creep (f354–374) → 0.026 (f384) → 0.050 (f392) → 0.077 (f400) → 0.103 (f408) → 0.107 at the swap |
| Camera → head | 424.6 mm (f336) → 87.0 mm (f408) |
| Aim | blended onto the head centre over f338–398 |
| Camera roll | −53.1° over f344–408 (the corkscrew) |
| Carried angle | 19.74°, monotone, ride f372 → f408 |

The camera "mounts" the object: it progressively takes over the object's rotation until it travels
with it.

```python
def carried(lk0, f_to):
    return sum(sst((k + 0.5 - lk0) / (LK1 - lk0)) * dTH[k] for k in range(F0, int(f_to)))
```

`dTH[k]` is the object's rotation about its axis in frame k, `sst` a smootherstep, `LK1` the frame
where the camera fully rides. `LK0` is found by bisection so that `carried(LK0, LK1)` equals the
angle the wanted detail still has to turn to face the lens. Camera position:
`Quaternion(axis, carried) @ r` around the object centre, distance from the zoom-rate profile.

**Stretching the transition ("from 1 second to 5")** is a time warp of the source, not new keys.
Source frames `FA..TAU1` are stretched over `FA..FB`; the time rate falls smoothly from 1 to `R_END`
and is never zero **[S]**:

```python
R_END = 2.0 * (TAU1 - FA) / (FB - FA) - 1.0

def tau(f):
    if f <= FA:
        return float(f)
    x = min(1.0, (f - FA) / (FB - FA))
    return FA + (FB - FA) * (x - (1.0 - R_END) * (x ** 3 - 0.5 * x ** 4))
```

`R_END` must lie in (0, 1) or the window is wrong. Project values: source 344..386, `R_END = 0.217`
**[A]**. Rewrite **everything** in the window through the same `tau`: camera, object, `clip_start`,
crowd shape keys (sparse shape keys whose next key is far outside the window extrapolate above 1).

**Use the base's own tail.** Before inventing a continuation, read the keys beyond the frame range.
v19 already had mic keys to f389 and top-camera keys to f387 with a natural deceleration; continuing
from them changed nothing before the join (top-camera join at f336: 0.004 mm, 0.0°) **[A][H]**.

**Did not work [H].** Slerp of the camera toward the target with one weight (swung 11.8° against the
tumble and 21° back). Quintic Hermite zoom (dipped to 0.0038 ln/frame, which reads as a stop).

**Audit rule.** Per frame: object step in mm, spin in °/frame, zoom in ln/frame, carried angle, NDC
of the object centre. Inspect unexpected zeros in travel, spin and enlargement wherever the shot calls for continued motion. An intentional hold in aim or a centered screen coordinate is valid. Re-measured on v36: minimum camera step 1.33
mm/frame (f404) **[M]**.

### 4.8 The object becomes the next world (selected: v26 geometry + v32 walls + v33 asphalt)

First attempt (v25, **rejected**): zoom into one cell of the mic grille, a picture card with an
opening in the cell, a real gate behind it. Director: "it's as if you flew into the roof of a
building, into a mask. Imagine these squares are buildings and the blue lines are roads; push in
onto the blue lines, and the edges will be the edges of the buildings."

Rule: **a detail of the object itself becomes the geometry of the next world. No pictures inside.**

- The camera pushes onto a seam between tiles. Seam 1.41–1.76 mm × K 5281 = a 7.4–9.2 m street (8.5
  m at the centre); tile edge 13.79 mm = a 72.8 m block **[A]**.
- Camera swap at f410, 112 m above the roof plane, looking straight down; zoom rate 0.1067 →
  0.1078 ln/frame across the swap; seam error 0.26 mm, 0.0° **[A]**.
- The roof plane (`S_city_roof`, z = 27.5 m, slot along the seam) is textured with a **render of the
  real mic head** taken at build time from `CAM_P_grid` (4096×2304), to approximate the projected grille pattern with the opening and roof-plane texture at the new scale **[A]**. It is hidden from f431, once the camera is between the
  buildings.
- **Seam colour.** The seams show the planet inside the head, and the first seam landed on land
  (tan). Ray-cast (BVH) the material under each seam and rotate the planet about the mic axis until
  sea lies under the seam facing the lens (165° in the final; the chosen seam faces the lens at
  f389) **[A]**. Side effect to report: seam colours change in every frame.
- **Walls before the swap (v32).** "From this second the mic should already turn into the city, get
  edges." Every tile grows walls with windows down to a sphere just under the planet
  (`floor = 0.99 ×` smallest planet radius): mesh `C_tile_walls`, child of the grille, 4648 quads,
  each quad collapsed onto the tile's top edge in the basis shape; shape key `rise` opens it over
  f384–400; hidden before f384. Wall depth 36.8 m; window pitch 6.0 × 6.8 m, procedural from UVs in
  big-world metres and twice the size of the street windows, or they do not read on a small ball.
  Check: tiles do not move relative to the grille between the rise and the swap (0.0 mm) **[A]**.
- **Asphalt (v33).** "Remove this blue thing on the roads." One `MixShader` (`RC_road`) before the
  output of each planet material, factor keyed f384–396; a shared material is copied before editing
  (`m.users > 1`). The street after the swap starts from the same grey **[A]**.
- **Did not work [H]:** alpha-masked card (reads as a mask, jitters at z ≈ 2500 m), a 17-vertex fan
  (wavy).

### 4.9 Descent and the loop seam (selected)

"Connect the first frame with the last microphone shot" = a perfect loop. The main film is not
touched; a tail is added.

```python
P1, q1 = curve_pq(cam_open, 1.0)
P2, _ = curve_pq(cam_open, 2.0)
vvec = P2 - P1
u_far = F_LEND + 1 - F_LX
aL = (D_FAR - D0 - vvec.length * u_far) / (math.exp(B * u_far) - 1.0 - B * u_far)

def hall_law(f):
    u = float(F_LEND + 1 - f)
    ex = aL * (math.exp(B * u) - 1.0 - B * u) if u > 0 else 0.0
    return P1 - vvec * u - n_far * ex
```

The tail camera flies back along the opening camera's axis with exponential braking and, in the last
frame, is designed to sit **one outgoing step before the opening pose** in the analytic law:
`hall_law(F_LEND) = P1 − vvec`. Aim is the opening camera's aim point; check the quaternion sign.

Final numbers:

- `CAM_L_loop` at f481 equals `CAM_A_pushin` at f1 to 0.00000 m; f480 → f1 is 3.48 mm and 0.035°,
  against an ordinary step f1 → f2 of 3.23 mm; lens 12.00 on both sides **[M]**.
- Descent by phase **[A]**: straight down above the tile city f410–430 (139 m → 26 m, step 14.1 →
  1.5 m/frame), between the buildings f431–457, street level f458–480; tilt −90° → +11.0° over
  f431–474; lens 24 → 12 mm by f448; cruise 0.0637 ln/frame over f424–460; at f480 the camera is
  1.89 m from the hero, 0.83 m high, tilt 11.0°.
- Everything periodic is fitted to the length: walk phase, treadmill offset and crowd sway are chosen
  so that `pose(N + 1) ≡ pose(1)`; audit `seam_pose_diff = 0.0` **[A]**.
- Seam check on rendered frames: PSNR of the pair last → first next to ordinary neighbouring steps
  (29.2 dB against 29.3–29.8 dB: no seam) **[H]**.
- Deliver a `loop_x3` video: a seam only shows on the repeat.

**Lengthening is a ceiling, not a target.** "Make the transition from second 16 better… or lengthen
to 21 seconds." v30 at 21 s: descent 94 frames instead of 46 → "too slow now, make it 20 seconds".
v31 at 20 s: 70 frames (above the roofs f410–430, between the buildings f431–457, settle f458–480),
cruise 0.0637 ln/frame against 0.0437 in v30 **[G][A]**. All added frames go to the named place;
frames 1–409 stayed identical. Report frames per phase "was → now" so "too slow" becomes a number.
With the length also change: the music fragment, the duration in the prompt, the sound bed and the
price estimate. Never offer the rejected length again.

**Earlier (superseded/rejected) [H].** First loop tail (v21) passed through about 5 near-black
frames, which reads as a fade; a mirror-ball interior replaced it and was itself removed later. A 3 s
"ending with meaning" coda (v15) was built without asking whether a loop was wanted and thrown away
in the next version: ask in one line.

## 5. Joins across sets and scale: the common pattern

Use the following tests selectively. The direct instance transfer at f90, screen-space geometry match at f410 and temporal loop at f480 → f1 have different acceptance measurements.

1. **Same geometry on both sides.** Instance (pendant ↔ stadium), matched geometry plus a build-time
   render (tiles ↔ roofs), or the very same set (loop). Never a picture card, never an effect.
2. **Straight-on approach.** The camera is on the object's axis at the swap: pendant face-on, tile
   city straight down. The picture is then scale-invariant concentric or grid structure.
3. **Continuous zoom rate in ln/frame** across the swap (0.08 at f90, 0.107 at f410).
4. **Overlap keys.** The pendant and stadium cameras overlap from f90 through f96, inclusive. At the city transfer the destination camera begins at f407 and the outgoing top camera extends through f413. Test each pair in its own frame of reference.
5. **Positions from the evaluated depsgraph**, maths in the local frame of the far world.
6. **Scale-aware `clip_start`** on both cameras.
7. **Background and colour matched** at the join frame (flat emission of the measured colour; road
   grey).
8. **Visibility by CONSTANT keys**, placed off the shutter. With shutter 0.5 / `START`, frame f
   exposes [f, f + 0.5]; a switch key at f − 0.25 (as `C_root.scale` at 409.75) changes state between
   two exposures.
9. **Marker bound to the incoming camera** on the swap frame.
10. **Verify** numerically (position, rotation, lens, zoom rate) and on rendered frames (section 8).

## 6. Timing and interpolation rules

| Situation | Keying | Why |
|---|---|---|
| A window computed by a law (v36 entry) | One key per frame, `LINEAR` | No Bezier overshoot between frames; motion blur samples sub-frames |
| Long smooth path far from joins | Sparse keys fitted as Hermite, `BEZIER` | Leaves handles for the director |
| Around a camera swap | Per-frame keys on both cameras, overlap of 6 frames | Exact join |
| Treadmill, stance leg, constant-speed pivots | `LINEAR` | Constant velocity, no foot slide |
| Visibility, removing a world, frozen pose | `CONSTANT` | No in-between states |
| Tables before baking (distance, azimuth, lens) | PCHIP (monotone), distance in log | No overshoot, landmarks on exact frames |
| Whips | smoothstep | Peak 1.5× mean (smootherstep 1.875×) |
| Ride / progressive coupling | smootherstep weight | Zero acceleration at both ends |
| Handheld | `NOISE` f-curve modifiers, or a child camera with a sum of sines keyed per frame | Stays scalable by hand; end it before a join |
| Extrapolation | `CONSTANT` on all camera curves **[M]** | Nothing drifts outside the keyed span |

Editing rules that cost time **[H]**:

- **Splicing keys changes the Bezier segment to the left.** Inserting keys from frame N altered
  frames N−2..N (one frame fell to 24 dB). Insert from N+1, make the new keys LINEAR, save and restore
  the left handles of the keys at N.
- **One pose on a window of frames** (v29, the left arm): touch only the named curves, delete the
  keys of the window, hold the value LINEAR, enter the join key with a smoothstep over 15 frames,
  keep the join key's right handle, and fail the build if the curve drifts more than 1e-5 rad after
  the join. Result: `B_hero_shL` held at (4°, −6°, 0°) and `B_hero_elL` at −8° on f90–289 (was −150°
  … −120°, arm raised), eased into the unchanged f304 key; drift after the join 0.0 **[A]**. The arm
  is down from the figure's first frame on stage, not from second 8, so the frame contains no
  "lowering" motion for a video model to copy.
- **Kill an unused tail precisely:** delete keys after a frame and hold `fc.evaluate(f0)`, including
  shape keys and material nodes.
- **Blender 5.x slotted actions:** f-curves are under `action.layers → strips → channelbags`,
  filtered by the slot handle. Read base values with modifiers muted.
- Motion blur settings live on `scn.render` in 5.1 (`use_motion_blur`, `motion_blur_shutter`,
  `motion_blur_position`).

## 7. The director's corrections: what was said, what it meant, what fixed it

Originals were voice-dictated Russian; these are translations. "stop" in a message cancels what came
before it.

| Version | Said | Meant | Fix |
|---|---|---|---|
| v1 → v2 | "We are not doing a transition, we get too close to the chain… this is the chain in which the concert is happening." | No effect, no cut: one push-in | World instance inside the pendant, marker swap |
| v2 → v3 | "Right now we have a transition. I want the chain itself to be the arena." | Orb in space + far arena still read as a transition | Pendant = stadium at K 4400; sky dome, planet and tube removed |
| v5 | "From second 2 to second 7 we push in… let's do 2.5." | Duration of the push | 60 frames |
| v5–v6 | "Even smoother… better orbit… speed up somewhere, slow down on accent shots or transitions." | A metric and a clock | °/frame and jerk targets; `clock()` rates 0.4–0.55 and 1.35–1.9 |
| v7 | "He falls there slowly at great speed, you understand?" | Slow in frame, fast in metres | Huge target, speed ∝ altitude (superseded with the planet ending) |
| v7 | "Just a fall straight down." | The path was already vertical; the camera made it diagonal (46° swing, 60° roll) | Fix the camera, not the trajectory |
| v8 | "Exactly the same angle, timing and slow-mo as in this video." | Copy, don't interpret | Frame-by-frame copy, two hard cuts included |
| v10 → v11 | "…stop. Copy the fall movement and composition exactly, repeat the exact blocking, lens, angle." | The free version is cancelled | Exact copy (superseded with that ending) |
| v12 | "At second 4 we fly into the stadium too much from below, pick a slightly higher frame." | Elevation over the target and height over the rim that hid the frame, not "raise by a metre" | Elevation 20–24° → 30–33°, hover 110 → 155 m |
| v12 | "More primitive effects"; "no clouds, just a ball." | Emission-only shapes | Fire, trails, volumetric clouds removed |
| v12 | "You made a cut at second 19; I want it continuous." | No cuts invented by the operator | One camera through |
| v14 | "Start further back, 24 mm, push in slowly and then a sharp zoom into the chain." | Structure of the opening | Slow push to f73, crash f74–82 |
| v17 | "In the previz make the chain more minimal… we will zoom under it." | The second sentence reversed the first: the image keeps a big chain, the previz gets a small one | Pendant 11.6 → 3.66 cm, K 14000 |
| v18–v19 | "Cut at second 14 so it ends on the microphone." "Spin the microphone more." "v19 is the main blocking." | Base version named in words | v19 = base; v20 not taken |
| v21 | "Connect the first frame with the last microphone shot"; "a very primitive model whose arms don't move." | Loop; frozen box figure | Tail f337+, constant pose keys |
| v22–v24 | "Pick this angle for the first scene"; "only the artist, singing on a street"; "no people, he walks and raps." | New opening from a still | 12 mm low wide, street, treadmill |
| v25 → v26 | "…you flew into a roof, into a mask… the squares are buildings, the blue lines are roads." | A card inside a cell is a mask | Geometry join onto a seam |
| v27 | "Stretch the transition from 1 second to 5… the mic must not freeze… mic and camera naturally continue each other." | Time warp, no lock | 120-frame transition, film 19 s |
| v28 | "14:14–16:13 unnatural… it should not stop abruptly… the camera starts moving in advance and flies in with a circular move." | Nothing may reach zero | Ride law (4.7) |
| generation | "Lip sync must be inside the generation." "Invent natural movement in the prompt, don't copy the arms from the previz: copy sizes and placement." | Previz is layout, not acting | Section 9 |
| generation | "We can generate up to 45 seconds, why are you splitting it?" | Don't split a film for a model limit on your own | Model that takes the film whole |
| v29 | "In the blocking the left arm hangs down from 8 to 12 s, but in the prompt he raps and bops." | The model copied the box's raised arm despite a ban | One-pose edit (section 6) |
| v30 → v31 | "…or lengthen to 21 seconds." → "Too slow now, make it 20." | "Or" names a ceiling | 70-frame descent |
| v32 | "From this second the mic should already turn into the city, get edges." | The change must read on the object before the swap | Walls rise f384–400 |
| v33 | "Remove this blue thing on the roads." | Cancels "blue lines are roads" only for the phase he pointed at | Asphalt fade f384–396; seams stay blue before 16 s |
| prompt | "This is a new location, the macro world… I need us to simply go into the macro world." | The in-between scale is a place, not a transition. The blocking already had it | Prompt rewritten only |
| asset | "Replace only the pendant… geometry as in the blocking." | Asset and blocking must agree in shape | Masked image edit from a clean blocking render |
| v34 → v35 | "Still sloppy; maybe start the previz with a top view and then go to frontal FPV." → "I mean we fly in perpendicularly, and from the top view there." | "Start" = start of the complained-about segment | Top entry at the pendant |
| v35 → v36 | "The transition is abrupt and the camera rotation is abrupt too, smoother." | Speed that falls and rises again; roll; fast alignment | Section 4.4 |
| v36 | "Upload the new blocking as the final blocking." | The director names the final | v36 is the base for takes, sound bed and the board |

Reading rules that follow:

- The place of an edit is where the complaint and the screenshot's timecode point. State the reading
  in the first line before building.
- A correction to a named phase does not silently rewrite other phases. Say which reading was taken.
- Silence is not approval. He often ignores a question and gives the next note; that version is not
  accepted and no batch may start from it.
- Flag every invention of your own (a 6 km planet, a city, a hall layout) in the report.
- "Smoother" is closed only with a metric: turn in °/frame, its change, zoom in ln/frame, "was →
  now".

## 8. Failures, fixes and checks

### 8.1 Blocking failures and their fixes

| Failure | Cause | Fix | Status |
|---|---|---|---|
| Transition read as a transition | World shown as an orb, far away | Object *is* the world (instances) | selected |
| Miniature in a single space | float32, light ∝ K², DOF | Two representations | rejected early |
| Pop of near objects at a swap | `clip_start` from the other scale | Clip from distance to nearest object | selected |
| One-frame floor flash | `clip_start` collapsed to 0.25 mm | Same formula | fixed in v27 |
| Jitter on the object | World root at z ≈ 2500 m | Maths in root-local space | selected |
| Mic looks frozen | Camera locked to the spinning mic | Camera not locked; then the ride | selected |
| Full stop + 47° correcting turn | Separate laws stitched | One rate profile, no zeros | selected (v28) |
| Roof/mask look | Picture card in a cell | Geometry join on a seam | selected (v26) |
| Tan seam instead of blue | Land under the seam | Ray-cast and rotate the planet | selected |
| Black frames on the loop seam | Dark backdrop | Same set both sides | selected |
| Giant instance sweeps the street | Instance visible too early | Visibility keys | selected |
| Join frame shifted by noise | Handheld blend-out too long | End noise before the join | selected |
| Speed falls then rises on the new entry | Old distance rhythm on a new trajectory | Monotone decay law | selected (v36) |
| Frame spins at the straight-down view | Polar rig degenerate at 90° | Explicit "right" vector | selected (v36) |
| Raised arm copied by the video model | Box figure pose | Change the placeholder, keep acting in the prompt | selected (v29) |
| Descent too slow | Took "or 21 s" as the target | 20 s | selected (v31) |
| Half-built scene | Constant lost, failure after `clear_stage` | Copy before a clearing stage | process |
| Lost builders | Scripts in a temp folder | Builders in the project | process |
| Free reinterpretation of a reference | Operator's taste | Copy; change only what is named | process |

### 8.2 Verification that worked

- **A/B of a camera join [H].** Move the marker one frame, render the same frame with both cameras,
  compare with ffmpeg `psnr`/`ssim`. Good joins 57–72 dB; acceptable 41 dB (SSIM 0.9986).
- **No pop [H].** PSNR of consecutive pairs on both sides of the join nearly equal (23.4 / 22.2 /
  21.95).
- **Version regression.** Compare MP4 with MP4 (identical frames ≈ 100 dB, build-to-build noise
  41–45 dB) and list which frames are identical and where the change starts **[H]**. Cheaper and
  exact: compare f-curve values frame by frame between two `.blend` files, as in 1.2 **[M]**.
- **Smoothness.** Turn per frame and its change by section; targets jerk ≲ 0.8, turn ≲ 4.5 °/frame
  **[H]**.
- **Join audit in numbers.** Position (mm at scale), rotation, lens, key read-back, link round trip.
- **Checksum guard.** `shasum` of the base before and after every build.
- **Render completeness [H].** Count PNGs and `grep -c "Saved:"`; a "finished" render with zero
  frames was caught only because the log was old.

### 8.3 Checks that lied [H]

- `rotation_difference` = 360° is q versus −q. Re-measure with `2·acos(|q1·q2|)`.
- PNG against decoded MP4 gives ~30 dB on an identical picture: a false "changed".
- An olive smear on the hero in stills was the motion-blur artefact of the first frame of a batch.
  Render a throwaway frame first.
- A matrix taken by reference after `frame_set` goes stale: `.copy()`.
- A camera speed of 25 km/s was the swing of the pendant it was measured from.
- Thumbnails of a contact sheet ("fist cropped", "fade is abrupt"): look at the full frame and the
  curve.
- A 0.01 m clearance "over heads" was over an empty stage: restrict the check to the right zone.
- A sheet script silently produced nothing when one listed frame was missing.

## 9. Reproduce

### 9.1 Recipe for a new film of this kind

1. **Beats first.** Table of time, action, what is on screen. Fix 24 fps, length, lens per beat.
   Mark which joins are world changes and which are scale changes.
2. **Stages.** One script per set and per rig, a shared module, tags, `clear_stage`, parameter
   dictionaries overridable from a wrapper.
3. **Build each world once at full scale**, each under its own root, the far ones near their own
   local origin with cameras parented to the root.
4. **Link scales** with a 1/K collection instance on the small object and a ×K instance of the small
   set around the big world. Verify the round trip.
5. **Per join:** approach on the axis, dive law to the join pose, overlap keys, scale-aware clip,
   colour match, visibility keys, marker.
6. **One clock** for speed ramps; anchors through PCHIP.
7. **Dry-run table** before mutating; then build in the background from a copy of the base; write
   `build.json`; compare the base checksum.
8. **Render** at 50 % in the background from a copy, encode clean / review / `loop_x3`, look at the
   frames yourself, then report with "was → now" numbers and where the keys live.
9. **Name a base** when the director approves a version; every later version is base + wrapper.
10. **Loop last:** add a tail that lands one step before frame 1; fit every periodic motion to the
    length; check the seam in numbers and on `loop_x3`.

### 9.2 Commands used in this project

Background build of a version (names are checked by the script):

```bash
blender -b rap_chain_previz_v33.blend --python blender/build_v36.py -- "$PWD/rap_chain_previz_v36.blend" "$PWD/qa/v36_build.json"
```

Background render of the blocking at 50 % (EEVEE; 456 frames took about 2 minutes **[H]**):

```bash
blender -b COPY.blend -S PVZ_rap_chain --python qa/render_setup.py -o "$PWD/seq/rc_f####" -s 1 -e 480 -a
```

Encode: x264 crf 16, bt709, `+faststart`; review copy with
`drawtext=text='f%{eif\:n+1\:d}  %{pts\:hms}'` and beat labels; contact sheets with `tile`. Build
ffmpeg calls as argument lists in Python, not as shell strings: in zsh an unmatched glob aborts an
`&&` chain and `$var[...]` is a subscript **[H]**. The production used hundreds of megabytes for intermediate sequences and backups. Retention of these files belongs to the current project.

Read-only inspection used for this chapter (nothing saved): open the file with `-b`, read f-curves
through `layers → strips → channelbags`, `frame_set` 1..480, record the active camera's evaluated
`matrix_world`, lens and clip per frame.

Sample scripts (not standalone; they expect this project's object names): in the project
`blender/build_v36.py`, `blender/rc_19_walk.py`, `blender/rc_16_loop.py`, `blender/rc_25_glide.py`,
`blender/rc_27_edges_part.py`, `blender/rc_28_asphalt_part.py`, `blender/rc_24_armdown.py`.

### 9.3 Acceptance checklist (with this project's values)

| Check | Pass condition | This project |
|---|---|---|
| Untouched frames | Curve difference 0 outside the edited window | 0.0 outside 74–183 **[M]** |
| Join position / rotation | ≤ a few mm at the large scale, 0° | f90: ≤ 0.002 m, 0.000° **[M]**; f410: 0.26 mm, 0.0° **[A]** |
| Zoom rate across a swap | Continuous in ln/frame | 0.083 / 0.077 / 0.082 at f90 **[M]**; 0.1067 / 0.1078 at f410 **[A]** |
| Nothing stops | No zero in step, spin or zoom | min camera step 1.33 mm **[M]**; min zoom 0.0122 ln/frame **[A]** |
| Entry speed | Monotone decreasing | 75.2 → 4.1 m/frame **[M]** |
| Entry rotation | One plateau, no spikes | 1.28–1.31°/frame, max 1.35 **[M]** |
| Horizon | Roll 0 in the rebuilt arc | 0.00° on f90–168 **[M]** |
| Target in frame | NDC of the world centre constant | (0.5, 0.5) on f90–171 **[M]** |
| Loop seam | Last → first ≈ one ordinary step | 3.48 mm vs 3.23 mm; 0.035° **[M]** |
| Periodic motion | `pose(N + 1) ≡ pose(1)` | 0.0 **[A]** |
| Feet | Stance foot z = 0 | min/max 0 mm **[A]** |
| Base file | Checksum unchanged after the build | held for every build **[H]** |
| Look | Operator reads rendered frames before reporting | done per version **[H]** |

## 10. Using the approved blocking for video generation

Mode: the model receives the previz as a **video reference**, plus images of the character and
locations, plus the music, and makes the whole film in one take with lip sync. This is not
video-to-video with a strength value.

### 10.1 What the blocking controls and what the prompt controls

| From the blocking | From the prompt |
|---|---|
| Camera path, lens, shot size, speed, shot changes | Acting: walk, gestures, dance, face |
| Where the hero, stage, crowd and prop are in every frame, and how big | Lip sync and what he sings |
| Timing of beats in seconds | Look: light, materials, costume |

The box figure stays a box. Do not spend blocking versions on natural arms. But **the model returns
the placeholder's shape literally**: a pose that must not appear has to be removed from the
blocking, not only banned in the prompt (the raised arm stayed in 4 of 5 takes on one model and 3 of
3 on another until the box's arm was lowered) **[G]**.

Control take without the blocking (same text, video sentences removed, one take) **[G]**: order of
events and look held, the tile → roof join worked, but timing and camera drifted — street 8 s
instead of 3.7 s, no orbit on stage, throw at 14 s instead of 12 s, broken throw physics. Seconds in
a prompt do not set timing; the video reference does. One take only, so treat it as an indication.

### 10.2 Inputs of the final batch (v36, batch "S")

| Role | What |
|---|---|
| Model | Happy Wan Prime, `generate`, 20 s, 1080p, 16:9, audio generation on; 130 credits per take |
| Video 1 | Clean blocking master `rap_chain_v36_smooth_entry_blocking_20.0s_960x540.mp4`: no timecode, no labels |
| Image 1 | Character sheet (split screen: close-up left, full body right with the face blurred), pendant edited to the blocking's geometry |
| Image 2 | Night street location still |
| Image 3 | Stadium location still |
| Image 4 | Shape reference of the microphone |
| Audio 1 | Music fragment cut to exactly the film length, same cut as under the previz |

References are addressed by position in the prompt (`Video 1`, `Image 1…4`, `Audio 1`); image order
in the call equals the numbers in the prompt.

Model limits seen **[H]**: Happy Wan Prime takes 2–45 s with up to 45 s of video reference; Wan 3.0
caps reference video and audio at 15 s (a 19 s previz failed within seconds); Seedance 2.5
(`omni_reference`) takes 4–30 s with 30 s of references. The director requested a single generation of the entire film. Current limits, options and prices require a fresh check for any new production.

### 10.3 Prompt skeleton (final prompt: 12.9 k characters, English)

1. Genre, length, "one continuous piece", "with lip sync to the reference audio"; the ban on any
   text in the picture comes first.
2. "Video 1 is a greybox previz. Take from it only the layout: the camera path, lens, framing, speed
   and shot changes, how large the performer is in frame, and where he, the stage, the crowd, the
   microphone and the buildings are in every shot, second for second." Then: do not copy its look,
   its colours, or the stiff pose of the box figure.
3. The performer from Image 1 in words, including the prop exactly as the blocking shows it.
4. How he moves.
5. Sound and lip sync: Audio 1 unchanged; sung lines with their seconds, "only sung, never shown as
   text".
6. Beats in second windows, taken from the blocking's keys.
7. One look paragraph per location (street, macro world, stadium) with its own bans.

Beat windows of the final prompt against the blocking (`f ≈ 24·t + 1`):

| Prompt window | Blocking frames | Content |
|---|---|---|
| 0–3 s | 1–73 | Low wide lead-in, he walks at the lens |
| 3–3.7 s | 74–89 | Crash zoom, camera rises to the chest and squares onto the medallion; "the street simply leaves the frame" |
| 3.7–4.6 s | 90–~111 | The macro world: a straight push on the medallion's axis that slows smoothly and never stops |
| 4.6–5 s | ~111–121 | Top view: the rim slides out of frame and the scale flips |
| 5–7 s | 121–169 | One long even arc, horizon level, no bank, roll, whip or jerk |
| 7–8 s | 170–193 | Frontal FPV low over the crowd |
| 8–12 s | 194–289 | Orbit; he raps and bops, left hand low |
| 12–12.6 s | 291–305 | From behind, the throw |
| 12.6–13.9 s | 306–335 | Top view rising with the mic; the mic tumbles past the lens |
| 13.9–15.5 s | 336–373 | Mic slows but never stops, camera creeps closer |
| 15.5–17 s | 373–409 | Spiral onto one seam; from 16 s the head turns into a city |
| 17–17.9 s | 410–430 | Straight above the rooftops, the avenue opens as a canyon |
| 17.9–19 s | 431–457 | Sinking between the towers, tilting up |
| 19–20 s | 458–480 | Low and wide in front of the far, small artist; last frame = first frame |

Wording lessons **[G]**:

- **The in-between scale is a location, not a transition.** Give it its own second window and its
  own look paragraph ("a real macro lens on a real object"), decode the placeholders for that window
  ("the big red surface is his chest, the grey arc is his chain, the small round stadium model is the
  medallion"), and name the scale change in one sentence without any device.
- **Metaphors and transition words are executed literally.** "As in a crystal ball" produced glass
  balls; "the street fades to black" produced black frames. If every take of a batch shows the same
  thing that is not in the previz, look for it in the prompt's words.
- **Write a ban as a description of what is in frame instead, and name the source** ("the red box
  figure", "Image 3").
- **The asset must repeat the blocking's geometry.** The sheet had a smooth ball pendant, the previz
  a round medallion with a stadium on its face; the model reconciled them itself (a ball with a
  stadium inside). Fix: clean render of the prop from the blocking, masked image edit of the sheet,
  paste the edited zones back so everything else stays pixel-identical.
- Everything on a location still ends up in the film (a guitarist, a drum kit and screen lettering
  came from a still, not from the prompt). Clean or replace the still and still write the ban.
- A new prompt version is the previous one with rewritten second windows, not a text from scratch.
  Keep `prompt.txt` and `plan.json` (model, parameters, media by role, job ids, a note per take,
  what was not checked) in one folder per prompt version.

### 10.4 Which blocking versions were actually generated from

| Blocking | Generation | Outcome |
|---|---|---|
| v28 (19 s) | Wan 3.0 in two parts | Split rejected by the director; moved to a model that takes the film whole |
| v28 | Happy Wan Prime batches of 5; Seedance 2.5, 3 takes; 1 control take without blocking | First accepted look; raised arm, lip-sync and crowd-sound findings |
| v29–v32 | Prompts prepared, **not launched** | Changes were stacked until v33 |
| v33 (20 s) | Batch "M": 20 takes with the macro-world prompt | "Still sloppy" → entry rebuilt in the blocking |
| v34, v35 | Drafts, not launched | Misreading; rejected as abrupt |
| **v36 (20 s)** | **Batch "S": 5 takes** | Director continued with take 1 |

### 10.5 Observed results [G]

Batch S on v36, five takes:

| Property | Count |
|---|---|
| Straight push into the medallion, top view, even level arc | 5 of 5 |
| Original song kept (envelope / waveform correlation 0.98 / 0.96) | 3 of 5 (takes 1, 3, 5); re-sung in 2 and 4 (0.47/0.19, 0.28/0.17) |
| Glass dome or lens over the miniature | present in takes 1–3; open tile ring without glass in take 5 |
| Pink and cyan taken from the previz | 2 of 5 (takes 4, 5) |
| Bright blue seam still visible at 17 s | 3 of 5 (takes 1, 2, 4) |
| Last street a narrow canyon instead of the opening avenue | 3 of 5 (takes 1, 4, 5) |
| Letter-like marks (engraved rim, a lit sign) | take 3 |

Batch M on v33, twenty takes: the structure (continuous move onto the chest and into the medallion,
no ball, no black frame) held in all 20; the song survived in 2 of 20; narrow-canyon ending in 5 of
the 15 that were checked for it; in 4 of the first 5 takes buildings grew inside the tiles before
the camera went in.

Operator's pick in batch S was take 3 (song intact, closest loop); the director chose take 1. Here the director supplied the link to take 1 for the requested comparison.

Other observations: Seedance 2.5 held the previz camera by the second noticeably tighter than Happy
Wan Prime, including the push onto the seam, but none of its 3 takes kept the original track and all
3 kept the raised arm. Two of five requests in that comparison were refused within seconds.

### 10.6 Lip sync, sound and review

- **Test track identity and mouth timing separately.** Some takes re-sang the song. The first test identified whether the recorded track matched the original: envelope and
  waveform correlation ≈ 0.95–0.98 with a lag search of ±0.6 s; re-sung takes fall below 0.5
  (`audio_match.py`). The tested wording produced mixed results. The team measured each take already generated. The team did not verify mouth timing in playback. Overlaying the original track on a re-sung take requires a separate visual timing check.
- **Crowd and effects by text did nothing** on Happy Wan Prime when an audio reference was attached
  (noise floor −40…−43 dB, same as clean takes). Every take shown to the director carries a sound
  bed mixed over the take's own audio:
  `amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.9:level=0`.
- **Take event times from the frames of the takes, not from the prompt** (by prompt: stadium at 5.0
  s, throw at 12.0 s, city join at 17.3 s; by frames: 4.5, 12.35, 17.0 s, on the 19 s film). When
  the blocking changes, rebuild the bed from the chosen take's frames.
- **Review material:** split screen with the blocking on top and the take below at original 1080p,
  no text in the picture; a batch sheet with the blocking as the first row and one row per take over
  the window that was changed (3–8 s for the entry); pair sheets with a previz inset at the key
  beats; crops of hands and mouth; the loop pair last → first.
- The historical reports used still frames, waveform correlation and measured levels. They did not claim playback or listening verification.

### 10.7 Workflow used in this production

- The team presented proposed assets, blocking, model settings and estimated cost. The director issued batch instructions during the project. Historical orders and approvals apply only to those runs.
- In this conversation “N batches” referred to N takes. Other briefs can use the same phrase differently.
- The team described a look reference in text when preparing the relevant generation.
- The director identified the final blocking used for the selected generation batch, sound bed and workflow board.

## 11. Version history: experiments and the selected line

Lengths are from the delivered blocking files.

| Versions | Length | What was tried | Status |
|---|---|---|---|
| v1–v2 | — | Push-in on the chain with an orb/starfield transition; then a world instance in the pendant with a far arena | rejected ("this is a transition") |
| v3 | 19 s | Pendant *is* the stadium (K 4400), FPV over the crowd | principle selected |
| v4–v5 | 24 s | Mic throw, chase, zoom into the mic head; 2.5 s push-in; smoothness metric; orbit; one clock for speed ramps | clock and orbit selected |
| v6–v7 | 28 s | Banked city flight (misreading), then a vertical fall onto a 6 km planet | superseded |
| v8–v9 | 32 s | Three references copied: wide speed rush, ball → mic shot with two cuts and slow-mo, hall-of-cars finale | mic shot selected; the rest superseded |
| v10–v12 | 35 s | Free "interesting fall" (discarded after "stop"), exact copy of a canyon fall with a slide; higher stadium entry; continuous fall | superseded |
| v13–v16 | 30–34 s | Kicker finale with lightning; 24 mm slow push + crash zoom; a coda "with meaning" (removed); arena landing and burst | crash-zoom structure selected; endings superseded |
| v17 | 34 s | Minimal chain, pendant 3.66 cm (K 14000) | selected |
| v18–v20 | 14–15 s | Cut to end on the microphone; more spin; a 15 s variant | **v19 named the main blocking** |
| v21–v24 | 15.5 s | Loop tail; frozen primitive hero; low wide opening from a still; street; treadmill walk | selected |
| v25 | 15.5 s | Cell of the mic as a gateway (picture card) | rejected |
| v26 | 15.5 s | Tiles are buildings, seams are roads (geometry) | selected |
| v27 | 19 s | Transition stretched to 5 s by time warp | superseded by v28 |
| v28 | 19 s | Nothing stops; the ride | selected; first generation batches |
| prompt-1 file | 14 s | Frames 1–336 of v28 without the loop, as "the result of the first request" for the workflow board | side deliverable |
| v29 | 19 s | Left arm of the stage figure down on 8–12 s | selected |
| v30 | 21 s | Longer descent | rejected ("too slow") |
| v31 | 20 s | 70-frame descent | selected |
| v32 | 20 s | Tile walls rise from 16 s | selected |
| v33 | 20 s | Roads fade to asphalt | selected; batch M |
| v34 | 20 s | Top view at the opening of the film | misreading |
| v35 | 20 s | Perpendicular top entry at the pendant | rejected ("abrupt") |
| **v36** | **20 s** | **Smooth top entry: speed only falls, one even level arc** | **final blocking; batch S** |

## 12. Remaining flaws and open questions

Blocking (v36):

1. **Roll and a turn spike remain after the rebuilt arc.** f184–204 is unchanged v19 material: roll up
   to 11.1° (f191), turn 4.63°/frame (f197). The director's "no abrupt rotation" note was closed only
   for f74–183 **[M]**.
2. **Two hard cuts** at f291 and f306, inherited from the copied reference. Never discussed.
3. **Blue seams before 16 s** stay (the "remove the blue" note was applied only to the phase he
   pointed at). Offered, unanswered. In generation a bright blue seam survives at 17 s in 3 of 5
   final takes.
4. **Residual base rotation is blended back** over f170–184 (roll 3.8–4.5°) to meet the old path.
5. **Legacy content** in the file: unused cameras, endings, 17 markers after f480, the planet
   instance in the mic head, and two foreign scenes (2.3).
6. **Sample scripts are not standalone**; `build_v36.py` runs only on v33.
7. Rendered-frame evidence (PSNR, contact sheets) is from the production; nothing was re-rendered
   for this chapter.

Generation:

8. **Lip sync has no lever.** The original song survives in a minority of takes (3 of 5 at best, 2 of
   20 at worst); selection by measurement is the method used in these trials.
9. **Dome or glass over the miniature**, letter-like engraving and signs, previz colours leaking in
   some takes, the last street narrower than the first: all still filtered by review, not solved.
10. **Loop closure of generated takes was not measured** (an SSIM check of last → first was planned).
11. **The prop in the hand** still looks like an ordinary microphone; only the airborne head matched
    the shape reference.
12. **Sound in the prompt** (crowd, effects) is unsolved on the main model; three variants were
    prepared and not run. The sound bed is an overlay.
13. Lip sync and sound were never checked by ear or by watching playback.

## 13. Source map

Original production filenames (source inventory, not paths in this package):

- Final blocking: `rap_chain_previz_v36.blend`; base: `rap_chain_previz_v33.blend`; main base of the
  loop line: `rap_chain_previz_v19.blend`; first-request cut: `rap_chain_previz_prompt1_f001-336.blend`.
- Stage scripts and builders: `blender/rc_common.py`, `blender/rc_01…rc_28*.py`,
  `blender/build_v35.py`, `blender/build_v36.py`.
- Build audits: `qa/v17…v33/build.json`; dry runs `qa/dry_v5…v13.py`; encoders `qa/encode_vNN.py`;
  render setup `qa/render_setup.py`.
- Blocking videos per version: `rap_chain_vNN_*_blocking_*.mp4`, `*_review_tc*.mp4`, `*_loop_x3*.mp4`.
- Generation: `assets/video/<prompt version>/prompt.txt` and `plan.json` (final:
  `assets/video/hwp_smooth_entry_v14/`, macro world: `assets/video/hwp_macro_v11/`, control take:
  `assets/video/hwp_noblocking_v1/`).

Installed skill consulted (not modified): `blender-blocking` — `SKILL.md`,
`references/worlds-loop-onetake.md`, `references/video-model-handoff.md`,
`scripts/rap_chain_examples/`.
