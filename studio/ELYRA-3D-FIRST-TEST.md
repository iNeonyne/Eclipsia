# Elyra 3D-first test — FAIL 68/64, ease/variant PASS (2026-12-31)

Docs-only record. Candidate only, below bar, no pictures/GLB/binary art
in repo; art/scripts stay local in `~/workspace/your_files/elyra-3d-first-test/`
(README / QC / EASE-RESEARCH are the sources for this record).
Base SHA for this record: `c65f1b63dbffc18b2eb484ef4cab2c39a6a1e4d0`.
Chapter 1 NOT READY · Slice Proof NOT PASSED · strictly-final art 0 ·
POCO/fresh-player NOT RUN — unchanged by this test.

## Result

- **Independent QC: FAIL 68 visual / 64 style** vs current bar
  **85 + 85** to lock/show owner. Maker never self-QC; reviewer was
  not the maker. Front idle alone 72/68, side walk x4 63/60,
  back-diag 66/62, attack 70/66 — all FAIL.
- **Anchor floors (each >=80): all FAIL** — face **64**, halo **66**,
  silhouette **69**, palette **71**.
- Jump vs prior 3D route cited at 52/44 in
  `studio/CONCEPT-CHARACTER-FINETUNE.md` (+16/+20), identity never
  drifts, but it reads as a clean primitive-built chibi doll with
  rainbow ribbon cape, not finished JRPG sprite art. Mechanical
  PASS never = art PASS.

## What was tested

7-frame experiment from `studio/CONCEPT-CHARACTER-FINETUNE.md`, 3D
route: front idle, side walk x4, back-diag, front attack, + 1
palette variant (all 7 alt frames rendered).

- Parametric Blender script, primitives only (ellipsoids, tapered
  capsules, cones, tori, arc-segment halo); no external GLB/base,
  so no licence surface. Canon by construction: lavender bob,
  crimson eyes, broken segmented gold halo (3 arcs, real gaps,
  air gap, 22° tilt), purple scarf + gold clasp, black-plum
  bodysuit, flame cape split into two side panels so the back
  open-V + exactly 3 blue spine cores stay exposed, crystal blade
  in character's right hand every frame, no idle floating crystals.
- Poses = joint-coordinate dicts + whole-body yaw per frame; no
  rig, no weight paint. Orthographic render 640x640 (4x cell),
  Cycles CPU 16 samples (EEVEE unavailable headless), then
  pixelize: box downscale to 160 cell, fixed palette (<=36
  entries, inside 64-colour standard), binary alpha, 1px dark
  outline.
- Measured: cell 160x160, binary alpha PASS, baseline 142–145
  PASS, height 128–129px idle/walk/back (attack 136px, raised
  blade, baseline holds), head ~30px, ~3.9 heads hair-to-feet.
  Colours FAIL: back-diag 36 > 34 gate, variant 35 in 6/7 frames.
  Cores back-only PASS on count/exclusivity (61 core-blue px back,
  0 elsewhere).

## Ease / variant: PASS (strongest part)

- **Variant = PARAMS palette-dict edit only** (hair/scarf/cape
  colours), same command re-run; zero geometry/pose/manual touch.
  QC verified variant alpha pixel-identical to base in all 7
  frames, identical bboxes.
- **~75s per 7-frame set** render + <5s pixelize/sheets/measures.
  New direction = 1 yaw number (~11s/frame); new pose = 1 joint
  dict (~6 numbers); zero drift by construction — halo/scarf/
  blade-hand cannot change between views/frames.
- Caveats: initial build was 1 script (~230 lines) over 3 render
  rounds, not free; Cycles CPU workaround; outfit-variant and
  2nd-character reuse are claimed mechanisms, NOT yet proven by an
  actual outfit swap or second character. Zero per-frame manual
  touch PASS on evidence (build not re-run by QC).

## Research call: adopt-conditional

From EASE-RESEARCH (research lane, no art made; money excluded,
no hand-drawn):

- **ADOPT (conditional): 3D-first render→pixel as production
  backbone** — only route where 8 dirs, 320 frames, palette/outfit
  variants and true normal maps are re-renders, not re-authoring.
  Ease is a marginal-cost advantage: it only pays after one
  model+rig+shader passes the front gate. Ease alone does not
  justify locking it.
- **ADAPT: 3D + scripted 2D anchor/mask layer** (Dead Cells /
  Hades lesson). Pure render loses face/halo/trim at 128px; fix
  with geometry exaggeration first, then deterministic script
  passes (material-ID mask, outline from ID/depth edge, face/halo
  anchor stamps placed from bone projection) — never per-frame
  manual touch, or the ease advantage dies.
- **REJECT pure 2D concept→pixel conversion for the full set**
  (320 stochastic generations, 8x identity drift, outfit variant
  = 320 redo) and **REJECT 2D puppet as runtime system** (breaks
  pixel grid/binary alpha; ~112 part sprites for 8 dirs); puppet
  kept only as fallback if 3D front fails gate.
- Precedents checked: Dead Cells (2D sheet → crude 3D → renderer
  + normal map; side view/1 dir/~50px, no face — hard part does
  not transfer), Hades (portrait authority, line layer controlled,
  base-model reuse), classic pre-rendered 3D sprites (Diablo etc.,
  direction/variant economics), current Blender sprite tooling
  (commodity; own headless script preferred, no vendor lock).
  Blender output is creator's property; published `bpy` scripts
  must be GPL-compliant — fine for GitHub centre, recorded here.

## Defects → fixes (priority, from independent QC)

1. **Cape (biggest style killer):** hard horizontal rainbow bands;
   orange 842px + magenta 417px dominate front idle. Rebuild 5–7
   large irregular tongues >=10–12px wide, per-tongue gradient
   offsets so bands never line up; dark purple base ~60% of cape,
   magenta narrow <15%, orange tips only <25%; hem above ankles;
   side view cape offset behind torso with 2–3px lag.
2. **Face/hair (64):** eyes tall vertical ovals ~5x7px vs rule
   4–5x3, no lash/brow separation, flat helmet fringe, blank
   profile with eye at face edge. Shorten eyes ~4–5x3–4px, 2px
   lash/brow line, scallop fringe, taper side locks, 2px
   nose/chin step + inset profile eye, back-hair bob point.
3. **Halo profile (66):** front/back gaps/tilt readable, side
   collapses to detached diagonal gold stick, breaks invisible in
   all 4 walk frames. Cheat per-view: minimum ellipse height in
   side view (billboard halo yaw partly toward camera) so segment
   gaps >=3px survive in profile; >=3px air gap every view.
4. **Silhouette/body (69):** dark-rectangle torso, arms merge into
   torso/cape, straight parallel tube legs, black-blob feet,
   passing frames collapse 79→51px wide. Taper waist/hips,
   separate arms by rim/value/trim, bend elbows/knees, shape
   boots, solid >=6px clasp, scarf fold steps.
5. **Walk:** stiff straight scissors, minimal knee bend, rigid
   cape/hair/halo, blade arm flails while body marches. Cut
   stride, knee lift on passing frames, damp blade-arm swing to
   half, torso lean + consistent 2px bob, cape/hair lag, foot
   roll, separate passing-frame legs by value.
6. **Back/palette (71):** widen open-V, enlarge/space 3 cores
   clear of belt; merge shade steps to <=34 colours everywhere;
   desaturate/shrink orange; keep scarf value-separated from cape
   in every palette (variant teal-on-teal merge).

## Next step + kill rule

- **One fix round only**, aimed at cape + face/halo-profile +
  walk stiffness (fixes 1–3, 5), then **retest front + walk
  only** with independent QC.
- **Kill rule: if anchors still <80 after that round**, primitive
  3D tops out as consistency/blockout/variant base and needs a
  hybrid finish (dedicated face/halo/cape parts via the
  anchor/mask layer) or an owner design-density-vs-standard
  decision — not more primitive tweaking/churn.
- Ease/variant/consistency: proven. Art at 85+85: **FAIL**, all
  anchor floors FAIL. Nothing here is final or shown as done.
