# Phone → city → FPV → car: a one-take scale-transition previs

**Original production record.** This is the final retrospective for this shot. Script and media names identify historical artifacts. The commands, project conventions, model settings and recorded costs describe the production environment at the time. For instructions that can be applied to another shot, read the [edited practice chapter](../references/phone-city-previs-lessons.md).

Lessons chapter for a reusable Blender previs skill. Source production: a 17-second greybox blocking in which a camera orbits a girl on a sofa, dives into a 3D city standing on her phone screen, continues as an FPV flight down an avenue, is overtaken by a car that drifts to a stop, and ends on the girl stepping out of the car. The approved blocking was then used as the motion reference for video generation.

## 0. Scope and provenance

Every number below carries one of these tags.

| Tag | Meaning |
|---|---|
| **[M]** | Measured on 2026-12-17 by reading the saved f-curves of `phone_city_fpv_v4.blend` and `phone_city_fpv_p1.blend` in background Blender. Nothing was rendered or saved for this chapter. |
| **[B]** | Printed by the build script's own audit (`REPORT` / `REPORT4` JSON) when the file was built. |
| **[R]** | Seen in rendered frames, contact sheets or take-versus-blocking pair sheets during the session. |
| **[S]** | Read from the build script source (`build_phone_city_v4.py` and its predecessors). |
| **[I]** | Inference made while writing this chapter, not checked at the time. |

Conditions that shaped the method:

- The Higgsfield Blender bridge was **not connected** at any point. Every version was built by background Blender from a Python build script into its own `.blend`; the director's open Blender session was never touched, and nothing was ever checked in a live viewport.
- No manual edits exist in the saved files: all five `.blend` versions are pure script output. The director later mentioned things "fixed by hand"; none are in these files, and every correction in section 2 went through the scripts.
- All frame numbers are 24 fps, frame 1 = 0.00 s, `t = (f − 1) / 24`.
- v3 frame `f` is v4 frame `f + 50`. Frames quoted for v4 unless marked otherwise.
- Skill and references consulted during the build: `blender-blocking` (SKILL.md), `references/gotchas.md`, `cameras-rigs.md`, `materials-render.md`, `worlds-loop-onetake.md`, `one-take-transitions.md`, `v2v-previz-rules.md`, `seedance-handoff.md`, `video-model-handoff.md`, and `scripts/blender_helpers.py` (`set_keys`, `sparse_keys`, `find`, `fcs`, `ids`). Several of those reference files have been edited since the build day, so they are cited here by name only.

## 1. Version map

| Version | File | Length | What it was | Status |
|---|---|---|---|---|
| v1 | `phone_city_fpv.blend` | 270 f, 11.25 s | Over-the-shoulder start, flat map on the screen, buildings **grow** out of it (frames 40–92, `CTRL_city["grow"]`), rush into the screen, FPV, car overtakes and drifts | Experiment. Superseded |
| v2 | `phone_city_fpv_v2.blend` | 304 f, 12.7 s | Side orbit, two thumb swipes, tap, a **flat picture** of the city pops up on the screen and is swapped for the real 3D city at half-frame 118.5 | Experiment. Rejected by the director |
| v3 | `phone_city_fpv_v3.blend` | 308 f, 12.8 s | v2's orbit, swipes and tap; the real 3D city stands on the screen and appears in **one frame** after the tap; smoothed dive; separate lighting per set | Approved as the core. Used for generation take 1 |
| **v4** | `phone_city_fpv_v4.blend` | **408 f, 17.0 s** | v3 untouched, plus 50 frames of frontal opening before it and 50 frames after it (door opens, girl steps out, pose, slow push-in) | **Selected final blocking.** Used for the five final takes |
| P1 | `phone_city_fpv_p1.blend` | 360 f, 15.0 s | v4 with the car and the ending removed, camera flies straight to the end | Illustration of "request 1" for the case write-up. Derived from v4, not built from scratch |

Each version has its own build script (`build_phone_city.py`, `_v2.py`, `_v3.py`, `_v4.py`, `_p1.py`) and its own master and review videos. A newer version never overwrote an older one; fix rounds inside a version rebuilt that version's own file.

## 2. Director's corrections and what they changed

| # | Direction (paraphrased from Russian) | Response |
|---|---|---|
| 1 | "Make a blocking like this reel, but the buildings appear in the phone, we fly inside, it becomes FPV, the camera keeps travelling, a car overtakes it and stops with a drift." | v1. The reel was analysed from contact sheets at 6 fps before any geometry was built. |
| 2 | "The person scrolls with a finger and presses a button and the building appears. Let the building always be like a picture, but when we fly through it turns out to be 3D. At the start fly around a bit from the side, looking at the character." | v2: side orbit, thumb swipes, tap, flat picture with a hidden swap to 3D. |
| 3 | "I like the previous variant where the buildings stand in the frame. Remove the animation of their appearance, the scale-up. Let them already stand in the frame, but appear after the button press." | v3: real 3D city on the screen, hard pop in one frame after the tap, no growth, no picture, no swap. |
| 4 | After generation take 1: "Very cool. Now a frontal shot first, then we turn to the shot from behind, then push in. A person gets out of the car and looks cool at the camera in a pose. About 17 seconds. **Extend, do not change**: add the front shot at the start and the exit at the end. The person who gets out is the same character sheet." | v4: `PRE = 50` and `POST = 50` frames added around v3, with a numeric proof that the old section did not move (section 10). |
| 5 | "Give me prompts that would recreate this project… what I fixed by hand is better obtained through the prompt." Then: "On the first prompt make a blocking; the second prompt will be the final." | P1 blocking, derived from v4. |

Lessons about reading direction:

- "Remove the scale" meant the visible growth, not the object. The fix was a `CONSTANT` key, not a deletion.
- Direction 3 reversed direction 2. Because every version was a separate file and script, going back cost one regeneration instead of an undo hunt.
- "Extend, do not change" is testable. Treat it as a numeric requirement: maximum deviation of the old camera, aim, car and thumb tracks must be 0.

## 3. World architecture: one camera, two scales, no swap

The shot only works as one take if the city is physically on the phone. The selected layout **[S]**:

- **The city is real size.** Metres, Z up, avenue along +Y, map centre at the origin. Footprint 186 × 288 m, 38 box buildings 14–108 m tall with a procedural brick-texture window grid, sidewalks, markings, lamps, trees, traffic lights, 30 parked-car boxes (`PRP_parked_*`), and 1500 irregular asphalt patches that give a low camera something to measure speed against.
- **The phone, hand, girl and room are human size**, built in a collection `SET_PHONE_human_scale` that is excluded from the view layer.
- **One empty `GIANT_phone_set_xK`** instances that collection at scale `K = 3000`. The 64.5 × 98.5 mm card on the phone page becomes a 193.5 × 295.5 m pad under the city.
- **The phone is world-aligned; the room is tilted.** The phone's screen plane is world XY. `ROOM_ROOT.rotation_euler.x = −40°`, so inside the room the phone reads as tilted 40° toward her. The city therefore needs no rotation, and "room up" in world space is `(0, sin 40°, cos 40°)`.
- **One camera, one path** from the room to the street. No scene switch, no second camera, no render-layer trick.

```python
K = 3000.0
THETA = math.radians(40.0)
SIN, COS = math.sin(THETA), math.cos(THETA)

def r2p(r, f, u):
    return Vector((r, f * COS + u * SIN, -f * SIN + u * COS))

GI = empty("GIANT_phone_set_xK", C_INST)
GI.scale = (K, K, K)
GI.instance_type = "COLLECTION"
GI.instance_collection = C_SET
scn.view_layers[0].layer_collection.children[C_SET.name].exclude = True
```

`r2p(right, forward, up)` converts a point given in room terms, relative to the phone centre, into phone-local coordinates; multiplying by `K` gives world coordinates. All room-side waypoints are authored in room metres and converted, which keeps them readable: `(0.10, 1.00, 0.21)` is "10 cm to her right, 1 m in front of the phone, 21 cm above it".

Why the two discarded transitions lost:

- **Growth (v1)** read as an effect layered on the shot; the director asked for it to be removed.
- **Picture-then-swap (v2)** worked numerically (section 11) but pinned the camera to one baked viewpoint, forced the camera almost to a stall at the swap (0.07 m/s **[B]**), and the director preferred real buildings in the frame.

## 4. Camera rig and key owners

Rig: an empty `CAM_rig` carries all baked motion; the camera `CAM_main` is its child at local location (0, 0, 0) **[M]** and carries only procedural shake. Sensor 36 mm, `clip_end` 60000.

Channels in the saved v4 file **[M]**:

| Owner → property | Keys | Interpolation | Role |
|---|---|---|---|
| `CAM_rig` → `location` X / Y / Z | 101 / 111 / 103 | BEZIER, free handles | Whole camera path, world units |
| `CAM_rig` → `rotation_euler` X / Y / Z (XYZ) | 36 / 75 / 46 | BEZIER, free handles | Look direction and roll |
| `CAM_main` (object) → `rotation_euler` X / Y / Z | 1 each, value 0 | plus 4 NOISE modifiers per axis | Handheld and FPV shake |
| `CAM_main` (camera data) → `lens` | 7 | BEZIER | 30 → 45 → 16 → 20 mm |
| `CAM_main` (camera data) → `clip_start` | 137 | LINEAR, every 3 frames | Near clip follows camera height |
| `CITY_ROOT` → `scale` | 2 | CONSTANT | City pop at 120.5 |
| `PH_button_press` → `scale` | 3 | CONSTANT | Pressed-button highlight 117.5–120.5 |
| `HAND_thumb` → `rotation_euler` Z / X | 48 / 34 | BEZIER | Thumb swing and lift |
| material `phone_page` → `nodes["Mapping"].inputs[1].default_value[1]` | 28 | BEZIER | Page scroll |
| `CAR_ctrl` → `location` X / Y, `rotation_euler` Z | 14 / 21 / 22 | BEZIER | Car path and yaw |
| `CAR_ctrl` → `scale` | 2 | CONSTANT | Car hidden until 205.5 |
| `CAR_body` → `rotation_euler` X / Y | 20 / 24 | BEZIER | Pitch and roll of the shell |
| `CAR_steer_FL/FR` → `rotation_euler` Z; `CAR_wheel_*` → `rotation_euler` X | 18; 24–25 | BEZIER | Steering and wheel spin |
| `CAR_door` → `rotation_euler` Z | 17 | BEZIER | Door 0 → −65° over 340–352 |
| `EXIT_root` → `location` X / Y / Z, `rotation_euler` Z | 11 / 8 / 10 / 16 | BEZIER | Figure leaving the car |
| `EXIT_root` → `scale` | 2 | CONSTANT | Figure hidden until 346.5 |
| `EXIT_rise` → `scale` Z | 15 | BEZIER | Figure straightening up |

Timeline markers in v4 **[M]**: `FRONT` 1, `SIDE_orbit` 51, `SCROLL` 76, `OVER_shoulder` 100, `TAP` 118, `CITY_on` 121, `RUSH` 128, `DIVE` 148, `LAND_fpv` 220, `CAR_pass` 258, `DRIFT` 274, `CAR_stop` 329, `CAM_stop` 340, `DOOR_open` 340, `EXIT_car` 347, `OLD_END` 358, `POSE` 383.

Rules that held up:

- **Motion on the rig, shake on the child.** The baked path stays clean and the shake stays editable.
- **Animated camera data lives on the camera data block**, not the object. Look for `lens` and `clip_start` there.
- **Every on/off event is a CONSTANT scale key at a half-frame** (`120.5`, `205.5`, `346.5`). The object exists from frame 1, never changes visibility flags, and cannot be half-visible in a motion-blur sub-frame.
- **Markers are generated from the same variables as the keys**, so the timeline, the report and later the generation prompt cannot disagree.

## 5. Camera path, pose and aim

### 5.1 Segments of the selected version

Speeds before the dive are divided by `K` and given in room metres per second. Values are **[M]** unless tagged.

| Frames | Time | Segment | Position and speed | Lens | Turn rate |
|---|---|---|---|---|---|
| 1–50 | 0.00–2.04 s | Frontal arc: starts 1.37 m in front of her face, sweeps to her right side | 0.375 m/s at frame 2 → peak 1.01 m/s at frame 27 → 0.444 m/s at frame 51 | 30 mm | Peak 50.1°/s at frame 31 |
| 51–100 | 2.08–4.12 s | Side orbit to over her right shoulder | 0.43–0.54 m/s, down to 0.33 m/s at frame 100 | 30 → 41 mm | Peak 45.8°/s at frame 79 |
| 100–128 | 4.12–5.29 s | Push toward the screen from over the shoulder | 0.33–0.35 m/s → 0.27 m/s at frame 128 (slowest room-side point) | 41 → 45 mm | 10–20°/s |
| 128–148 | 5.29–6.12 s | Rush: speed handed over to the approach law | 798 → 876 (frame 141) → 710 world m/s | 45 mm | 20–31°/s |
| 148–220 | 6.12–9.12 s | Dive between the rooftops, level out on the avenue | 710 → 15.6 m/s; 222 m above the pad at frame 160, 51 m at 180, 7 m at 200, 1.2 m at 220 | 45 → 16 mm (keys at 142 and 194) | 30–33°/s to frame 190 (peak 32.9°/s at 168), then 24°/s at 200, 10°/s at 210, 0 at 220 |
| 220–299 | 9.12–12.4 s | FPV cruise, 1.2 m above the asphalt, slightly right of the centre line | 15.0 m/s | 16 mm | Under 3°/s |
| 299–340 | 12.4–14.1 s | Brake behind the stopped car | 15 → 0.38 m/s at frame 340, then creep ≈ 0.1 m/s | 16 mm | 2.9°/s at frame 300, 8.9°/s at 329, 4.4°/s at 340 |
| 358–408 | 14.9–17.0 s | Final push toward the standing figure | Peak 1.21 m/s near frame 383, 0.10 m/s on the last frame | 16 → 20 mm | Peak 10.7°/s at frame 389 |

The camera never reaches zero speed: the minimum over the whole shot is 0.093 m/s at frame 356 **[M]**.

### 5.2 How the path is built **[S]**

- **Room side:** eight waypoints in room metres, joined by cubic Hermite pieces with Catmull-Rom tangents (`tangent_i ∝ P[i+1] − P[i−1]`).
  - Frontal arc: `(0.10, 1.00, 0.21) → (0.616, 0.718, 0.24) → (0.915, 0.24, 0.27)`.
  - Orbit and push: `(0.95, −0.25, 0.30) → (0.80, −0.50, 0.38) → (0.50, −0.62, 0.45) → (0.24, −0.50, 0.46) → (0.10, −0.22, 0.27)` at frames 51, 68, 85, 100, 128.
  - For scale, her head is at `(−0.02, −0.36, 0.30)`.
- **Dive:** one cubic Bézier from the last waypoint to the landing point `LAND = (1.2, −80, 1.2)`.
  - The exit tangent of the last waypoint and the first handle share one direction, `DIVE_DIR = (−320, −500, −600)`, handle length `DIVE_A = 600`.
  - The second handle sits `DIVE_B = 160` m behind `LAND` along the avenue, so the camera arrives already flying straight.
  - A bump `10 · (d/70)² · exp(1 − (d/70)²)` metres is added to the height, where `d` is the remaining distance along Y. It lifts the path by up to 10 m about 70 m before landing so the approach clears the rooftops.
- **Street side:** analytic. `y = LAND.y + distance(f)`, with small keyed offsets in X (1.2 → 1.0 at frame 238 → 1.75 at 262 as the car passes → 0.8 at 293 → −0.9 at the stop) and height (1.2 → 1.05 at frame 303 → 0.80 m at the stop), each Gaussian-smoothed with σ = 4 frames.

### 5.3 Aim and roll **[S]**

The orientation is computed per frame from an aim point and an up vector, never from Track To constraints.

- **Aim point** blends through these targets in turn:
  1. her head and chest, `r2p(−0.02, −0.30, 0.18)`, held through the whole frontal arc;
  2. a point on the screen 3 cm below the city centre, blended in with a smoothstep over frames 64–106;
  3. a point 30 m ahead and 0.6 m below the camera's landing height, blended in by the **logarithm of the remaining path length** (from 95 % of the dive length down to 6 m), so the look-ahead takes over evenly in zoom terms rather than in frames;
  4. the car centre at 0.65 m: weight 0 until frame 264 (the car draws level at 258), 0.85 at 292, 1.0 from 324;
  5. in the ending, a point beside the standing figure at 1.0 m height.
  The blended target is Gaussian-smoothed with σ = 2.5 frames.
- **Up vector** is blended from room-up to world-up with a smoothstep over frames 136–200. This is what carries the horizon from the tilted room to the city without a visible flip.
- **Roll** is added on top: a `−20° · sin²` bank across frames 142–210 for the dive; a bank from lateral acceleration on the street, `0.7 · atan(a_x / g)` clipped to ±8°; and two small bumps (+4° at frame 260, −2° at 269) as the car goes by.
- **Euler continuity:** each frame's matrix is converted with the previous frame's Euler as the compatibility argument, which prevents ±180° flips in the keyed curves.

```python
up_r = np.array([0.0, SIN, COS]); up_z = np.array([0.0, 0.0, 1.0])
eul = np.zeros((N, 3)); prev = None
for i in range(N):
    fw = tgt[i] - cam[i]; fw /= np.linalg.norm(fw)
    uh = (1 - hb[i]) * up_r + hb[i] * up_z
    uh = uh - np.dot(uh, fw) * fw; uh /= np.linalg.norm(uh)
    rt = np.cross(fw, uh)
    up2 = uh * math.cos(roll[i]) + rt * math.sin(roll[i]); rt2 = np.cross(fw, up2)
    m3 = Matrix((rt2, up2, -fw)).transposed()
    e = m3.to_euler("XYZ", prev) if prev is not None else m3.to_euler("XYZ")
    prev = e; eul[i] = (e.x, e.y, e.z)
```

### 5.4 Lens and near clip **[M]**

- Lens keys: 30 mm (frames 1 and 51), 45 mm (124 and 142), 16 mm (194 and 358), 20 mm (408). The widening from 45 to 16 mm happens inside the dive, where the change of scale hides it.
- `clip_start = clamp(0.03 × camera world Z, 0.25, 120)`, keyed every 3 frames with LINEAR interpolation: 137 keys, range 0.25 to 67.15. With a 3000× change of scale a fixed near clip either cuts the hand or destroys depth precision on the street.
- In the frontal arc the camera is below the phone plane in world Z (the room is the tilted one), so the formula clamps to 0.25 there. The frames rendered correctly **[R]**.

## 6. Timing and interpolation

### 6.1 Speed is authored separately from shape

The path is a dense polyline with a cumulative-length table. A second function gives distance travelled per frame; position is looked up by distance. Speed and geometry can then be tuned independently.

- **Room side:** distance is a cubic Hermite in time between the waypoint frames, with the target speed at each waypoint as the slope (`0.42, 0.44, 0.42, 0.30, 0.26` m/s at frames 51, 68, 85, 100, 128). Speeds are specified, not left to handle shapes.
- **Rush and dive:** an exponential approach that lands at exactly cruise speed. With `D` the remaining path length,

  `dD/dt = −g(x) · (D/τ + V_cam)`

  where `g` rises from `g0` to 1 with a quintic smootherstep over 20 frames (128–148), `g0` is chosen so the speed at frame 128 equals the incoming 0.26 m/s, and `τ` is found by bisection so that `D` reaches 0 exactly at frame 220. Built values: `τ = 0.784 s`, dive length 1194.9 m **[B]**.
  - Speed is proportional to remaining distance, so the picture magnifies at a nearly constant rate. Measured `ln(distance)` change per frame: 0.025 at frame 130, 0.054 at 150–160, 0.065 at 190, 0.124 at 210 **[M]**.
  - At `D = 0` the speed is `V_cam` by construction. Measured: 15.55 m/s at frame 220, 15.09 at 221, 15.00 from 230 **[M]**.
- **Brake:** 41 frames of raised-cosine deceleration from 15 m/s down to a creep of 0.09 m/s. The start frame is solved backwards from the car's final position so the camera ends 4.85 m short of it: brake starts at frame 298.9, ends at 339.9 **[B]**.
- **Ending push:** a quintic ease added on top of a continued creep, so the old last frame's velocity carries into the new section.

```python
def sim(tau, n_sub=40):
    g0 = V_W[-1] * K / (D0 / tau + V_CAM)
    dt = 1.0 / (FPS * n_sub); D = D0; out = [D]
    for f in range(F_RUSH, F_LAND):
        for k in range(n_sub):
            x = min(max((f - F_RUSH + k / n_sub) / N_RAMP, 0.0), 1.0)
            D -= (g0 + (1 - g0) * (x * x * x * (x * (6 * x - 15) + 10))) * (D / tau + V_CAM) * dt
        out.append(D)
    return np.array(out)
```

### 6.2 Keys

- Tracks are computed for every frame in numpy, then reduced with `sparse_keys(frames, values, tol)` from the skill helpers: the fewest keys whose Hermite curve stays within the tolerance. Tolerances used: 0.02 world units for camera location, 0.0012 rad for camera rotation, 0.01 m and 0.002 rad for the car.
- Keys are BEZIER with free handles carrying the computed slope. Auto handles were never used, so no curve flattens at a key.
- Gaussian smoothing (σ 0.6 to 5 frames depending on the track) is applied to the dense track before reduction. It replaces hand-tuned easing on every keyed control curve.
- Step events use CONSTANT keys (section 4).

### 6.3 Shake **[M]**

NOISE f-curve modifiers on the child camera's rotation, restricted in range and cross-faded:

| Layer | Scale (frames) | Strength X, Y / Z | Range | Fade |
|---|---|---|---|---|
| Handheld, slow | 34 | 0.035 / 0.02 | −20 to 190 | 40-frame blend out |
| Handheld, fast | 11 | 0.012 / 0.007 | −20 to 190 | 40-frame blend out |
| FPV, slow | 17 | 0.02 / 0.05 | 196 to 428 | 22-frame blend in |
| FPV, fast | 7 | 0.008 / 0.02 | 196 to 428 | 22-frame blend in |

- The ranges start before frame 1 and end after the last frame, so the shake is neither starting nor dying on the first and last frames.
- Every modifier has `offset = 50` in v4. That shifts the noise pattern with the 50 inserted frames so the old section keeps the shake it had in v3. This match was set by construction and was **not** verified numerically.

## 7. Transitions across sets and scale

| Problem | What was done | Evidence |
|---|---|---|
| City must appear after the tap with no growth | `CITY_ROOT` scale 0.0001 → 1.0, CONSTANT, at 120.5 (tap at 118 + 2.5 frames) | Screen empty at 120, full city at 121 **[R]** |
| Camera must not stop anywhere between room and street | Specified speeds at waypoints; exponential approach; creep at the end | Slowest room-side point 0.27 m/s at frame 128; overall minimum 0.093 m/s **[M]** |
| Horizon differs between the tilted room and the city | Up-vector blend over frames 136–200, inside the dive | No flip in the Euler curves; frames 148–220 reviewed **[R]** |
| Lens must go from 45 to 16 mm | Change placed inside the dive (142–194) | — |
| Room light and city sun must not light each other | Light linking: `SUN` → collection `LL_city` (city, props, car); `ROOM_key` → collection `LL_room` that contains the **instancer empty** | Light test renders **[R]**; links confirmed in the saved file **[M]** |
| Thumb must not block the dive | After the tap the thumb swings to −6° by frame 136, clear of the path | Minimum camera-to-thumb clearance 3.3 cm at frame 179 **[B]** |
| Camera must not pass through her head | Clearance audit in the build script | Minimum 8.6 cm at frame 129 **[B]** |
| Car must not be seen before it overtakes | `CAR_ctrl` scale 0.001 until 205.5; audit that the car is never ahead of the camera before the pass | Audit list empty **[B]** |
| Near clip across a 3000× range | Height-driven `clip_start` (section 5.4) | — |

The light-linking detail is the one most likely to be repeated wrongly. Pointing a light's receiver collection at the **source** collection of the instanced set (`SET_PHONE_human_scale`, excluded from the view layer) had no effect on the instance. Putting the **instancer empty** in a new collection and using that as receiver and blocker worked:

```python
LL_ROOM = bpy.data.collections.new("LL_room")
LL_ROOM.objects.link(GI)
KEY.light_linking.receiver_collection = LL_ROOM
KEY.light_linking.blocker_collection = LL_ROOM
```

## 8. Hand, scroll and tap **[S]**

- The thumb is one object rotating about its base: Z is the swing across the screen, X is the lift off the glass.
- Two swipes of 7 frames each start at frames 76 and 92; between them the thumb lifts 8–9° and returns.
- **The page scroll is derived from the thumb**, not keyed by eye: during a swipe the page moves at the thumb tip's speed; after the swipe the speed decays by 0.78 per frame. Total scroll 68.5 mm **[B]**. The page is a generated image on an emission material, scrolled through a Mapping node.
- **The button is placed where the thumb lands**, not the other way round: `BTN_Y = thumb_base_y + thumb_length · cos(tap_angle) − 1 mm`. In v2's first build the button and the thumb tip did not meet; deriving one from the other removed the problem.
- The page image is drawn with rounded rectangles only: no letters, so the blocking cannot teach the video model any text.
- The tap is at frame 118, the pressed-button highlight shows from 117.5 to 120.5, and the city appears at 120.5.

## 9. Car, drift, exit and final pose **[S]** / **[M]**

- **Path:** the car runs 2.5 m to the camera's left (x = −1.3 against 1.2) at 25 m/s against the camera's 15 m/s, draws level at frame 258, then cuts across in front of the lens (x = 0.9 by frame 276). Centre-to-centre distance at the pass is 2.5 m (frame 259) **[M]**.
- **Slide:** from frame 274 the forward travel follows `1 − (1 − u)^2.15` over 55 frames (26.6 m of slide **[I]**, computed from the script constants). Yaw is keyed as a feint of −8° the other way at frame 264, then 45° (frame 286) → 101° (302) → 122° overshoot (317) → 115° (331). Measured: 95° and 12.2 m/s at frame 300, 0.3 m/s at frame 329, final yaw 115°, position (0.20, −12.94) **[M]**.
- **Secondary motion is computed from the path:** slip angle from heading versus travel direction, counter-steer clipped to ±35°, front wheel spin from longitudinal speed, rear wheel spin decaying after the flick, shell roll up to 6.5° and pitch to −2°.
- **Framing the stop:** the camera slides from x = 1.75 to x = −0.9 and drops to 0.80 m while braking. It ends 4.49 m from the car centre in plan **[M]**.
- **Exit:** a box figure parented to the car, hidden until 346.5. It travels a quadratic Bézier in car coordinates, seat (−0.42, −0.30) → doorway (−1.15, −0.22) → standing spot (−1.85, −0.45), with a quintic ease over frames 347–377. Its height scales from 0.58 to 1.0 and it drops 0.30 m of seat offset, so it reads as standing up out of a seat.
- **Pose:** the figure's final yaw is computed from the final camera position, so it faces the lens. Marker `POSE` at 383.
- **Final camera:** offset (−0.95, −3.00) from the standing spot at 0.80 m height, 3.15 m from the figure **[B]**, aim beside her at 1.0 m, lens 16 → 20 mm.

## 10. Extending an approved shot without changing it

The director's "extend, do not change" was implemented as padding, not as a rebuild.

1. Compute every v3 track exactly as before, for the original 308 frames.
2. Compute a new 50-frame head and a new 50-frame tail as separate arrays.
3. Concatenate. Tracks without new content are padded by repeating their first and last values.
4. Add 50 to every frame constant (`F_TAP`, `T_POP`, `F_RUSH`, `F_DIVE`, `F_LAND`, …) and regenerate markers.
5. Audit: `max |new[50:358] − old|` for camera, aim, car and thumb.

Results **[B]**: `old_kept = {cam: 0.0, tgt: 0.0, car: 0.0, thumb: 0.0}`.

Joining rules:

- **Head join (frame 50 → 51):** the new arc ends at v3's first waypoint with v3's first tangent, and its distance-over-time curve is a Hermite ending at v3's starting speed. Speed across the join: 0.444 → 0.421 m/s **[B]**, a 5 % step that was left in.
- **Tail join (frame 358 → 359):** the new move starts from the old last position with the old last velocity (the creep) and eases to the new end pose.
- **One deliberate overlap:** the door starts opening at frame 340, 18 frames before the old end, because the exit did not fit into 50 new frames otherwise. It does not alter any old track.

P1, the "request 1" blocking, is the same script with the car and exit switched off and no tail. Compared with v4 frame by frame when it was built: camera position within 2.6 cm up to frame 220, rotation within 0.02° up to frame 200 and within 1.5° over frames 200–220, then the camera flies straight at 14.9–15.0 m/s to y = 7.5. Because it was derived from v4, it does not show what a fresh session would build from the first prompt alone.

## 11. Failures and fixes

| Version | Symptom | Cause | Fix | Evidence |
|---|---|---|---|---|
| v1 | Opening looked frozen | Initial speed 0.03 m/s | Start the ramp earlier and raise the initial speed fraction; camera moves at 0.085 m/s from frame 1 | **[B]** |
| v1 | Street section rocked | Bank from lateral acceleration too strong: gain 1.3, clip ±12°, roll rate 99.9°/s | Gain 0.7, clip ±8°, smoothing σ 3 → 5 frames; roll rate 26.2°/s | **[B]** |
| v1 | Hero and phone badly framed at the start | Figure too close to the phone; 35 mm too wide | Moved the figure and sofa back 10 cm, start pose adjusted, 45 mm | Check frames **[R]** |
| v1 | Encoded video looked washed out or crushed | JPEG frames are full range; encode was untagged | `scale=in_range=pc:out_range=tv`, `-color_range tv`, bt709 tags | Re-encode **[R]** |
| v1 | Turn rate over the guideline | Peak 51.9°/s at frame 72 against the skill's 45°/s | Left as is and reported | **[B]** |
| v2 | Thumb tip missed the button | Button position authored independently | Button derived from thumb geometry (section 8) | Check frames **[R]** |
| v2 | Camera brushed the head | Clearance 3.3 cm | Waypoints moved; 7.0 cm | **[B]** |
| v2 | Room objects cast no shadows, flat look | All giant objects had shadows disabled | Shadows disabled only for walls, windows and screen planes | Check frames **[R]** |
| v2 | Picture and 3D city had to match at the swap | — | Picture rendered from the camera's own position at frame 118.5; A/B render compared: mean absolute difference 0.0038 on a 0–1 scale, 99th percentile 0.031, maximum 0.098 | **[B]** |
| v2 | Camera nearly stalls at the swap | Speed dropped to 0.07 m/s to keep the picture framed | Not fixed; the whole approach was dropped in v3 | **[B]** |
| v3 | Dive whipped round | Dive aimed at the screen point with a short handle: 73.7°/s at v3 frame 106 | Grid search over dive direction, launch handle and approach length in a numpy copy of the path code; chosen `(−320, −500, −600)`, 600, 160 → 22–33°/s in the dive | **[B]** |
| v3 | Room light had no effect on the giant set | Receiver collection pointed at the source collection of the instance | Link the instancer empty (section 7); key light 2.4 → 1.7, angle 5° → 1.5° | Light test renders **[R]** |
| v3 | Thumb covered the city after the tap | Thumb rested on the button | Thumb swings away to −6° within 18 frames | Check frames **[R]** |
| v4 | Ending too tight on the figure and too fast | Camera 2.33 m from her at 0.95 m height, push peaking at 1.66 m/s | Camera offset (−0.95, −3.00, 0.80): 3.15 m from her, peak 1.22 m/s; aim point moved to (−0.75, 0.55, 1.00) from her spot; lens 16 → 20 at the end; the figure's exit adjusted in the same round (final form: height 0.58 → 1.0, seat drop 0.30 m) | **[B]**, **[R]** |

The dive search is worth copying as a method: the path and timing code was lifted into a standalone numpy module, 81 combinations of dive direction, launch handle and approach length were scored by peak turn rate, and the build script was patched only after a candidate won. The rebuilt file reported 22–33°/s through the dive **[B]**.

## 12. Verification protocol

### 12.1 Numbers the build prints every time **[S]**

| Audit | How | Pass condition used |
|---|---|---|
| Building hits | Camera position against each building's box with a 1 m margin, from the pop frame on | Empty list |
| Head clearance | Distance to the head centre minus head radius | Above about 7 cm room scale |
| Thumb clearance | Distance to the resting thumb's axis minus its radius | Positive; 3.3 cm achieved |
| Camera to car | Plan distance once the car is visible | About 2.5 m at the pass, no contact |
| Car ahead before the pass | Frames where the car is visible and ahead of the camera before the pass | Empty list |
| Slowest room-side speed | Minimum of camera speed ÷ K before the rush | Clearly moving; 0.26 m/s achieved |
| Turn rate | Angle between consecutive look directions × fps, peak and every 10 frames | Guideline 45°/s |
| Roll rate | Derivative of the roll track | About 26°/s achieved |
| Zoom rate | `−Δ ln(distance to landing)` per frame | Smooth, no spike before the last 10 frames |
| Old section kept | Maximum deviation of old tracks after an extension | Exactly 0 |
| Speed across joins | Speed just before and after each splice | Reported; 5 % step accepted |

### 12.2 Reading the saved file back **[M]**

Audits printed during a build describe the arrays, not the file. Before reusing or handing over a `.blend`, evaluate the saved curves:

```python
ns = runpy.run_path(str(skill_directory / "scripts" / "blender_helpers.py"))
fcs = ns["fcs"]
loc = [fc for fc in fcs(rig) if fc.data_path == "location"]
P = {f: Vector([c.evaluate(f) for c in loc]) for f in range(f0, f1 + 1)}
speed = {f: (P[f] - P[f - 1]).length * fps for f in range(f0 + 1, f1 + 1)}
```

`fcurve.evaluate` needs no `frame_set`, so the whole shot is sampled in well under a second and no depsgraph is touched. Read back this way, v4 gave: turn-rate peaks 50.1°/s (frame 31), 45.8°/s (79) and 32.9°/s (168); minimum speed 0.093 m/s (356); pass distance 2.5 m (259). The build audit labels each turn-rate sample with the later frame of the pair, so its frame numbers run one higher than this read-back (the P1 build report gives the same 50.1°/s at frame 32).

### 12.3 Looking at frames **[R]**

- After each build: 12–24 still frames at 50 % around the changed section, tiled into a sheet and inspected.
- After the full render: a contact sheet of the whole shot and full-size checks of the first and last frames.
- Not done at any point: watching a version in motion, or checking in a live viewport.

### 12.4 Commands

```text
Blender -b --factory-startup --python build_phone_city_v4.py -- <absolute path>/phone_city_fpv_v4.blend
Blender -b <file.blend> --python render_review.py -- <out_dir> <percent> <frames: 1 5 10-20 ...>
ffmpeg -framerate 24 -start_number 1 -i rv_f%04d.jpg -vf "scale=in_range=pc:out_range=tv,format=yuv420p" -c:v libx264 -crf 18 -preset slow -color_range tv -x264-params colorprim=bt709:transfer=bt709:colormatrix=bt709 -movflags +faststart master.mp4
```

- The build script loads the skill's `blender_helpers.py` by path; it must be installed.
- Render settings in the file **[M]**: EEVEE, motion blur on, shutter 0.5, 6 motion-blur steps, 16 TAA samples, Standard view transform, 1920 × 1080.
- Deliverables per version: a clean master, a 960 × 540 review copy with burned-in frame numbers, a contact sheet, the `.blend`, and the build script.

## 13. Using the approved blocking for video generation

### 13.1 Settings

| | Take 1 (from v3) | Takes T1–T5 (from v4) | Control without blocking |
|---|---|---|---|
| Model | Happy Wan Prime, mode `generate` | same | same |
| Duration, format | 13 s, 1080p, 16:9, audio on | 17 s, 1080p, 16:9, audio on | 17 s, 1080p, 16:9, audio on |
| Video reference | v3 master (12.83 s), clean, no burn-ins | v4 master (17.0 s), clean | none |
| Image references | girl at home, room, city, car | girl at home, room, city with cars removed, car, same girl as racer | same five |
| Recorded cost for this production | 84.5 credits | 110.5 credits each, 552.5 for five | 110.5 credits |

- The requested duration matches the blocking's length to the second.
- The **clean master** is the reference. The frame-numbered review copy is for people only.
- One quote was reused for all five takes, so settings, prompt and references were identical.

### 13.2 Prompt structure that was used

1. One paragraph of format: photoreal, duration, one continuous unbroken take, no text of any kind in the picture.
2. **Role of the blocking.** "Video 1 is a greybox previz. Take from it only the layout: camera path and speed, framing, positions, timing. Do not copy its look: flat colours, box shapes, the red box car, the green box figure and its stiff poses are placeholders."
3. One paragraph per character sheet, saying which panel carries the face and that the blurred panel is blurred on purpose.
4. **Beats by the second**, taken from the timeline markers with `t = (frame − 1) / 24`.
5. One paragraph per location and prop, each tied to its image number and to a time window ("from 0 to 6 seconds the setting is the room from Image 2").
6. Sound: effects only, no music, no speech.

Beats for v4 and where they came from:

| Prompt beat | Marker and frame |
|---|---|
| 0.0–2.1 s frontal shot, arc to behind her right shoulder | `FRONT` 1 → `SIDE_orbit` 51 |
| 2.1–4.1 s glide over the shoulder, two thumb scrolls | `SCROLL` 76 and 92, `OVER_shoulder` 100 |
| 4.9–5.0 s thumb presses the red button, city appears | `TAP` 118, `CITY_on` 121 |
| 6.2–7.3 s dive into the miniature city | `DIVE` 148 |
| 8.3–9.2 s level out above the asphalt | `LAND_fpv` 220 |
| 10.8–11.7 s coupe overtakes from the left | `CAR_pass` 258 |
| 11.7–13.7 s drift | `DRIFT` 274 → `CAR_stop` 329 |
| 14.1–14.6 s door opens | `DOOR_open` 340, fully open at 352 |
| 14.4–15.9 s she gets out | `EXIT_car` 347 → `POSE` 383 |
| 15.9–17.0 s pose, slow push-in | `POSE` 383 → 408 |

### 13.3 Checking a take against the blocking

- Probe format and frame count; run a scene-cut detector.
- Build a pair sheet: 20–24 matched moments, blocking above, take below.
- Pull close frames for the known risk spots: button, city on the phone, rear of the car, kerbs, ending.
- Measure audio level. Nothing was listened to and no take was watched in motion.

### 13.4 Observed results **[R]**

**Take 1 (v3 blocking).** Layout and timing held: tap 2.83 s in the blocking against about 2.75 s in the take, dive 4.2–6.2 s in both, overtake 8.7 s against 8.6–8.85 s, stop 11.6 s against 11.6–11.8 s. No cuts. The car came out white, so the red placeholder colour did not leak. Defects: pseudo-text on the button, the city lying flat in a card instead of standing on the glass, tapping with the holding hand, pedestrians, a white roof and a plate on the car.

One item reported at the time as a defect, "the opening is from the side, not from behind", was a prompt error **[I]**: the v3 path starts 0.97 m to her right at head height, so the blocking itself opens in profile, while the beat text said "the camera starts behind her". Beat text must be read off the keys.

**Takes T1–T5 (v4 blocking).** All five: 1920 × 1080, 24 fps, 17.04 s, audio present, no cuts, and the same beats as the blocking: tap 4.9 s, city 5.0 s, overtake 10.9 s, stop 13.7 s, door 14.3 s, pose from 15.9 s. The racer outfit matched its sheet with the same face.

| Take | Button | Rear plate | Roof |
|---|---|---|---|
| T1 | pseudo-text | present | dark |
| T2 | clean | unreadable | dark |
| T3 | pseudo-text | present | white |
| T4 | clean | present, blurred | white |
| T5 | pseudo-text | present | white |

T2 was the cleanest by these checks. **The director selected T1**; it is the take on the case canvas and in the split-screen.

Not achieved in any take:

- **Parked cars.** The blocking has 30 parked-car boxes along the kerbs. The model turned them into real cars in the same places, although the city reference image had its cars removed and the prompt said the city was empty.
- **Pedestrians** on the sidewalks in some frames.
- **City above the glass.** The city is volumetric but stays inside the screen; in T3–T5 it also sits in a rounded card.

**Control without the blocking.** Same prompt with the per-second beats, same five images, no video reference, one take. A coherent film, but a different shot: the orbit ran the other way and later, the city was a flat aerial photo that appeared before the tap (about 4.5 s), the entry was a push-in on a picture followed by a descent over the skyline, the overtake came at 8.8–9.0 s instead of 10.9 s, and the car stopped three-quarters front with the door opening at 13.0 s.

### 13.5 What this says about blocking for generation

- **Geometry in the blocking outranks text and image references.** Anything that must not be in the film must not be in the greybox. Dressing props that help judge speed in previs (parked cars) become real objects.
- **Placeholder colour and shape did not leak** when the prompt named them as placeholders and gave a replacement image.
- **Timing transfers to within about 0.2 s** when the duration matches and the beats are listed by the second from the markers.
- **A hard one-frame pop in the blocking transfers as an instant appearance.** With no video reference the model moved the event.
- **Per-second beats alone do not hold camera or timing.** The control drifted by up to 2 s.
- **Text bans are only partly effective.** A letterless UI in the blocking plus an explicit "plain red shape" still gave pseudo-text in 3 of 5 takes. Plan on several takes.

## 14. Remaining flaws and unverified points

In the selected blocking:

- Turn rate in the new frontal arc peaks at 50.1°/s (frame 31) and the orbit at 45.8°/s (frame 79), against a 45°/s guideline **[M]**. Not retuned.
- A 5 % speed step at the head join, 0.444 → 0.421 m/s **[B]**.
- The camera settles 11 frames after the car (car 329, camera 340).
- The dive passes close to one façade around frames 186–190 **[R]**.
- The 30 parked-car boxes are still in the file. A version without them was proposed and never built.
- Figures and hand are primitives; the thumb is a tapered stick; the exit is a slide with a height scale, not a walk.
- The city pops in one frame. This is as directed, not a defect.

Not verified:

- No version was watched in motion or opened in a live viewport; the bridge was never connected.
- Shake continuity across the 50-frame shift in v4 was set by `offset = 50` and not measured.
- Audio of the takes was measured for level only.
- P1 is derived from v4. Whether the first prompt alone reproduces this shot in a fresh session was not tested.
- The written recreation prompts (`blender_prompts.md`) were checked against the script and the saved file but never run.

## 15. Reproduction checklist

1. Break the reference into frames first; write the beats as a frame table.
2. Decide the world: real-size destination set at the origin, human-size origin set in an excluded collection, one collection instance at scale K. Align the small object with the world and tilt its surroundings instead.
3. Author room-side waypoints in room metres through a `room → phone-local` helper; multiply by K.
4. Build the path as Hermite pieces plus one Bézier for the dive whose far handle lies along the arrival direction.
5. Time it by distance: specified speeds at waypoints, exponential approach solved to land at cruise speed, brake solved backwards from the end pose, a creep instead of a stop.
6. Compute orientation from a smoothed aim point and a blended up vector; convert to Euler with the previous frame as reference.
7. Put baked motion on a rig empty and NOISE shake on the child camera. Key lens and near clip on the camera data; drive near clip from camera height.
8. Make every appearance a CONSTANT scale key on a half-frame.
9. Derive dependent things from their drivers: button from thumb, scroll from thumb tip, wheel spin and steering from the car path, final figure yaw from the final camera.
10. Give each set its own light and link lights through the instancer empty.
11. Print the audits on every build; fix by changing parameters and rebuilding, never by editing keys in the output.
12. Render stills around each change, inspect them, then render the shot, encode with TV range and bt709 tags, and make the review copy and contact sheet.
13. Read the saved curves back before hand-off.
14. For an extension, pad the arrays, shift the frame constants, and require zero deviation in the old section.
15. Before generation, strip from the greybox everything that must not appear in the film, write beats from the markers, match the duration, send the clean master as the video reference and one image per look, and compare every take to the blocking on a pair sheet.

## 16. Project files

| File | Content |
|---|---|
| `build_phone_city.py`, `_v2.py`, `_v3.py`, `_v4.py`, `_p1.py` | Build scripts; parameters in the header of each |
| `phone_city_fpv.blend`, `_v2`, `_v3`, `_v4`, `_p1` | Built scenes |
| `phone_city_fpv_*_master_1080p.mp4`, `*_review.mp4` | Clean masters and frame-numbered review copies |
| `phone_city_v4_contact_sheet.jpg`, `phone_city_p1_contact_sheet.jpg` | Contact sheets |
| `render_review.py` | Frame renderer used for checks and full renders |
| `blender_prompts.md` | Detailed recreation prompts with timings (Russian) |
| `phone_city_take1_1080p.mp4`, `phone_city_take1_pair_sheet.jpg`, `take_v4_T1…T5_1080p.mp4`, `pair_v4_T1…T5.jpg`, `takes_v4_checks.jpg`, `parked_cars_blocking_vs_T2.jpg` | Generated takes and comparison sheets |
| `split_v4_T1.mp4`, `split_v4_blocking_vs_T2.mp4` | Split-screen comparisons, blocking against take |
| `take_noblock_1080p.mp4`, `compare_blocking_T1_noblock.mp4`, `pair_v4_noblock.jpg` | Control take without the blocking |
| `previz_blend/` | Copies of the P1 and v4 scenes under descriptive names |
