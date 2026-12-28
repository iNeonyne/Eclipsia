# P0-CAM-01 — Camera pitch bake-off: −30° vs −35.264° (yaw 45°, ortho)

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


Lead: Level/Town (role `workflows/roles/03-level-town-design.md`; brief's
`03-level-town.md` path does not exist). Playbooks: 01 §2, 50 §2/§5/§7/§10,
29 §2–3, 43 §5/§8. Ticket: `studio/tickets/P0-P1-TICKETS.md` P0-CAM-01,
**with correction**: the ticket's "−26.57° pitch" is geometrically wrong —
26.565° is the screen ground-line slope of a −30° camera, not a pitch
(Playbook 50 §2). Compared instead: **−30°/45° (2:1 dimetric)** vs
**−35.264°/45° (true isometric)**, orthographic, size 12 m.

**Recommendation (coordinator locks): lock pitch −35.264°, yaw 45°, ortho,
size 12 m default.** Gameplay readability (telegraphs, occlusion, foot
placement, north-movement anisotropy, shard height ambiguity) outweighs the
~6% character/façade height that −30° buys, and Elyra stays inside the
10–14% screen-height band at size 12. Detail and counter-case below.
Maker ≠ QC: independent QC (roles 04 telegraph read + 11 Test/QC) still owed;
this report is evidence + recommendation, not a self-pass.

Internal captures only — nothing sent to Neonyne. No shared project touched;
isolated greybox in `project/` beside this report. No publish/spend.

## Method (real renderer, reproducible)

- Engine: Blazium **0.9.149** (`tools/blazium/blazium`, verified
  `0.9.149.release (4.8.dev.blazium)`), Xvfb + Mesa llvmpipe OpenGL,
  Compatibility renderer. Pitch geometry is renderer-independent; Mobile-
  renderer look is P0-REN-01's question, NOT RUN here.
- Greybox (code-built, `project/main.gd`, 1 unit = 1 m): street band + plaza,
  3 far-side houses (heights 2.7 / 3.6 / 3.1 m, pitched roofs, two-tone
  façades, windows, 1.2×2.2 m door with gold frame on centre house), banner
  pole (navy banner, red cross), trees, low camera-side fence, Elyra proxy
  1.6 m capsule + white head + blob shadow at origin, enemy capsule inside a
  **r = 2.5 m ground telegraph disc** with solid rim. Occlusion variant adds
  a camera-side house (4 m wall + 1.4 m roof) with cyan ground discs every
  0.75 m behind it (2.5–12.25 m from its centre) and an orange 1.6 m capsule
  9.0 m behind its centre, near the ridge-emergence boundary.
- Camera rig: pivot rotation (−pitch, 45°, 0), Camera3D child at local z 32,
  `PROJECTION_ORTHOGONAL`, `size = 12`, near 0.1 / far 120. Anchor offset so
  Elyra's feet sit at ~63% screen height and far houses fit (anchor itself is
  a P1-MOV decision, see Findings).
- Captures: 2 pitches × 2 variants × 2 aspects (1920×1080 = 16:9,
  2340×1080 = 19.5:9) = **8 real-renderer PNGs** in `captures/`, plus
  `contact_sheet_16x9.png` (downscaled composite of the 16:9 captures),
  per-run logs with engine `unproject_position` measurements, and
  `captures/measurements.json` (pixel segmentation of the captures).
- Reproduce one:
  `xvfb-run -a -s "-screen 0 2560x1440x24" (historical, outside repo) tools/blazium (machine-local)/blazium --path project --resolution 1920x1080 --rendering-driver opengl3 --audio-driver Dummy -- --pitch=35.264 --variant=street --out=$PWD/captures/pitch35264_street_16x9.png`

Benchmarks (Playbook 50 §4 teardown, ≥3): Hades (arena legibility, reserved
colour — adopt), Diablo lineage (iso overview + town reset — adopt, reject
click-to-move/density on touch), Death's Door / Tunic (verticality, occlusion
secrets — adopt shortcuts, reject unfair combat hiding). The pitch question
is exactly where these split: character/façade presence (−30°) vs ground/
telegraph truth (−35.264°).

## Measured results (size 12, both aspects identical vertically)

Engine unproject + pixel counts agree with analytic geometry to <1 px,
confirming the rig does what the contract says (zoom = `size`, KEEP_HEIGHT
behaviour: vertical metrics identical at 16:9 and 19.5:9; only horizontal
metres grow, 21.3 m → 26.0 m).

| Metric | −30° (2:1 dimetric) | −35.264° (true iso) | Δ |
|---|---:|---:|---|
| Elyra 1.6 m height | **124.7 px = 11.55%** screen h | 117.6 px = 10.89% | −30° +6.1% |
| Door 2.2 m height / 1.2 m width | **171.5 px (15.9%)** / 85.4 px | 161.7 px (15.0%) / 88.2 px | −30° taller, −35° wider |
| Banner 1.5 m height | **116.9 px** | 110.2 px | −30° +6.1% |
| Telegraph r2.5 ellipse | 450×225 px, ratio 2.000, h = 20.8% screen | 450×**259.8** px, ratio 1.732, h = **24.1%** | −35° +15.5% height |
| Telegraph width, % screen width | 23.4% (16:9) / 19.2% (19.5:9) | same | aspect only |
| Ground depth visible (12/sin p) | **24.0 m** | 20.8 m | −30° +15% N–S metres |
| Occlusion strip behind h: h·cot p (h=4 / h=6) | 6.93 / 10.39 m | **5.66 / 8.49 m** | −35° −18% |
| Ridge strip, occluder roof top h=5.4 | 9.35 m | **7.64 m** | −35° −18% |
| Orange capsule 9 m behind SE house | ~60% visible (4,282 px, top only) | **~full** (7,165 px, feet visible) | −35° wins |
| Cyan ground discs visible behind SE house | 80 px (one sliver) | **591 px** | −35° wins |
| Screen speed moving away vs sideways | 0.500 v | **0.577 v** | −35° less anisotropy |
| Height ambiguity: 1 m up ≡ ground offset | 1.73 m | **1.41 m** | −35° truer shards/leaps |
| Roof navy / south-wall cream, % screen (street 16:9) | 13.85 / 7.22 | 14.43 / 7.55 | roofs dominate both* |

\* Roofs crop at the top edge in both pitches at size 12 with this anchor, so
roof/wall pixel share is a lower bound, not a clean façade-vs-roof ratio.
Façade read itself is clear in both captures (door, windows, banner all
legible); the difference is the measured ~6% vertical, not legibility failure.

Visual read (contact sheet): at −30° Elyra and façades are slightly more
heroic and the street feels flatter/wider; at −35.264° the telegraph ellipse
is visibly rounder, feet/ground contact and the plaza disc read truer, roofs
gain presence, and the behind-house capsule/discs emerge. Neither looks
broken; the choice is which readability Eclipsia spends on.

## Findings beyond the pitch

1. **Pitched roofs, not wall tops, govern occlusion.** First occlusion build
   placed discs/capsule using the wall-top strip and *nothing* emerged at
   either pitch: the ridge (h 5.4 m, set back from the front face) hides
   ground to 9.35 m (−30°) / 7.64 m (−35.264°) behind the front corner
   plane. Level rule for P0-LVL-01: occlusion-shadow overlay must project
   the **ridge line**, and camera-side pitched roofs are near-total blockers
   for a full street width — design-it-away + fade (43 §5) is mandatory,
   pitch choice only shrinks the strip 18%.
2. **Size 12 + anchor tension.** Elyra 10.9–11.6% is in the 10–14% band
   (50 §10), but fitting far-side roofs forced feet to ~63% screen height,
   pushing the foreground telegraph near edge to 76–80% — thumb territory
   (29 §2). Real rig must choose: feet higher (roofs crop at top, normal in
   iso games) or authored town zoom-out (size 13–14 drops Elyra to
   10.0–10.7% at −35.264°, still in band). Decide in P1-MOV with HUD present;
   do not silently inherit this greybox anchor.
3. **Aspect is safe.** 19.5:9 loses nothing vertically and gains horizontal
   metres; balance encounters for 16:9 (narrowest), wider is bonus awareness
   (50 §5). 20:9 not captured (task scope) — interpolates horizontally only,
   but mark NOT RUN, not assumed.
4. **Façade loss is art-recoverable, geometry loss is not.** The −35.264°
   door/banner/Elyra are 6% shorter; kit can compensate (door 2.2→2.35 m,
   banner/trim scale, Elyra silhouette/shard halo). Telegraph flatness,
   occlusion strip and height ambiguity at −30° cannot be textured away.
   This asymmetry is the core of the recommendation.
5. Counter-case for −30°, honestly: story-town identity, outfit/face read,
   +15% north–south visible metres (reaction distance), familiar 2:1 diamond
   if any billboard/diamond ground art ever depends on it (none planned in
   3D). If coordinator weights Briarford-as-stage over combat ground-truth,
   −30° is defensible — but then occlusion fade and telegraph rim contrast
   become even more load-bearing, and northward movement will feel slowest.

## Proposed lock (for coordinator to record)

```
projection: orthographic   yaw: 45°   pitch: -35.264° (true isometric)
size: 12 m default (combat/explore); authored zoom states may vary size only
aspect: KEEP_HEIGHT; balance 16:9, verify 19.5:9/20:9
zoom = Camera3D.size (never camera distance); no pitch/yaw change in play
input: camera-relative (screen-up = away from camera on ground plane)
```

## PASS / FAIL / NOT RUN (ticket acceptance)

- Side-by-side real-renderer captures, both pitches, phone aspects: **PASS**
  (8 PNGs, 16:9 + 19.5:9, street + occlusion; contact sheet).
- Elyra silhouette / telegraph / door-face / roof-occlusion measured:
  **PASS** (table above; engine unproject + pixel segmentation).
- Written lock recommendation: **PASS** (this report; coordinator locks).
- Zoom = size rule verified in rig: **PASS** (ortho size 12; measured px match
  analytic 1.6·cos p / 12 at both pitches/aspects).
- Camera-relative input verified: **NOT RUN** — no movement in this greybox;
  transform specified above, proof belongs to P1-MOV-01.
- 20:9 aspect: **NOT RUN** (out of task scope; horizontal-only interpolation
  expected, unverified).
- On-device phone read / motion feel / thumb occlusion with HUD: **NOT RUN**
  (device verdict is Neonyne's gate; llvmpipe captures are geometry proof,
  not feel proof).
- Pixel-texture look, night lighting, Mobile renderer: **NOT RUN**
  (P0-TEX-01 / P0-REN-01).
- Independent QC (roles 04 + 11): **NOT RUN** — maker does not self-QC.
- Chapter 1 ready / Gate 1A: unchanged, **not ready / 0/2**. This ticket
  only removes the camera-angle unknown blocking P0-ELY-01 / P0-LVL-01.

## Files (all under `studio/p0/P0-CAM-01/`)

- `report.md` — this report
- `project/` — isolated greybox (`project.godot`, `main.tscn`, `main.gd`)
- `captures/pitch30_{street,occlusion}_{16x9,195x9}.png` — −30° captures
- `captures/pitch35264_{street,occlusion}_{16x9,195x9}.png` — −35.264° captures
- `captures/contact_sheet_16x9.png`, `captures/measurements.json`,
  `captures/*.log` (engine version, SAVE + MEASURE_JSON per run)
