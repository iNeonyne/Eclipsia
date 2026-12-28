# Cycle 3 Combat/VFX lead pack — Q-3 / Q-9 / Q-5 / ultimate self-damage

**Status: candidate-prep only. Q-3, Q-9, Q-5 all FAIL-final. Nothing
integrated live, nothing final, no self-QC.** Live `~/workspace/Eclipsia`
read-only (anchors re-hashed after work: GreyboxBootstrap `1e01c92c…`,
TelegraphView `a9ce09ea…`, TelegraphVolume `e4e1c221…` — byte-identical
to cycle-2 record, so cycle-2 patches have not drifted). Board activity:
`artifact addactivity` not available to this agent (only `artifact.restore`
loaded) — coordinator to log start/finish on `eclipsia-studio-live`,
actor `Combat/VFX lead`.

Skills: eclipsia_game_dev + game_making_workflow + eclipsia-autonomous-studio.

## Audit (actual state, verified this cycle)

| Queue | State | Evidence re-run by lead |
|---|---|---|
| Q-3 telegraph | PASS-candidate-prep (bootstrap-swap patch, D1 clip-lane fixed), FAIL-final, in-engine NOT RUN. Live still draws ellipse/tier-by-radius; TelegraphView orphaned. **New defect:** standard palette fails grayscale on grass (visual-qa proxy) | visual-qa numbers.json: fill 1.106:1, both edge tones <3:1 for ground lum 0.374–0.439, CVD tritan 2.832, Light edge 0.95px/tone @720p |
| Q-9 Signature | Attack/cue/colour PASS-candidate-prep; sheet was 4 FAIL (bbox width ratio ≥1.25 infeasible on r2/r3/r5/r7 — cell width vs col6 reference). Cycle-3 sheet-fix (option-c robust mass-width ≥1.15 + IoU≤0.60) now passes | `validate_sheet.py` re-run: PASS, robust 1.19–1.52, height 1.241, IoU 0.46–0.56; mutations 6/6 bite + revert passes. Pose still accent-carried (visual-qa defect 4) — QC visual defect NOT cleared by proxy |
| Q-5 VFX | PASS-candidate-prep wiring, FAIL-final. Cycle-3 split+suppress: 6 sheets split ≤2048, SignatureLive add-suppression (closes Q-9 I1 at prep level) | `validate_split.py` 181/181, `test_suppression.py` 27/27 (BFS 12 states, 80k ticks) re-run |
| Ultimate self-damage | Spec/model PASS-candidate-prep, R1–R4 resolved (re-QC2). Ch.8 content, must not jump Ch.1 queue. Canon §3.4 already records Neonyne's rule; numeric model is proposal, not canon | `test_ultimate.py` 88 OK, mutations 52/52 killed, re-run |

## Benchmark (≥3, telegraph/readability/counterplay)

- **CrossCode**: enemies telegraph, dash/guard counterplay, 1–3 attacks
  per enemy so tells are learnable; devs note colour-glow tells clash
  with elemental colour — shape/pose must carry identity, hue supports.
  Eclipsia already: ≤3 simultaneous, tier by pattern/ticks not radius.
- **Hyper Light Drifter**: movement-pose telegraphs, rhythm learning,
  bosses punish panic; small sprites on dark grounds — silhouette and
  timing over ground decals. Eclipsia gap: pose differentiation
  (accent-carried) is exactly this failure mode.
- **Unsighted**: red flash = universal "attack incoming" channel,
  parry/dodge counterplay with generous early/late forgiveness.
  Eclipsia has no parry (canon) — dash + position must be the answer,
  so ground shape accuracy (drawn=strike) matters more, not less.
- **Death's Door / Grindea** (from knowledge, not re-sourced this cycle):
  readable windups, recovery punish windows, arena-safe-zone geometry.
  Signature's 66-tick recovery + step-in/step-out answers match this.
- Lesson applied: redundant channels (pose + shape + colour + sound),
  no channel hue-only; windup scaled to danger (0.45/0.60/0.85/1.05s
  bands already canonical); recovery is the reward for reading.

## Fix implemented this cycle (highest impact: Q-3 palette/edge)

`patch/q3-palette-edge-fix.patch` (3 files, sha256 `79a0f8cf…`, on copy
in `copy/`, apply/reverse-proofed on fresh copy, byte-identical):

- EdgeDark `(0.30,0.04,0.22)` → `(0.14,0.01,0.04)`;
  EdgeBright `(1,0.78,0.55)` → `(1,0.88,0.72)`;
  Fill `(1,0.32,0.28)` → `(1,0.44,0.20)`;
  Light edge 0.045u → 0.055u; self-test pins ratio ≥9 (was ≥4, the
  false-assurance floor) + edge floor 0.055. False live comment
  ("≥3:1 on every ground") corrected.
- Measured (headless proxy, `tests/test_palette_fix.py`, 8/8 PASS;
  same suite vs live = 8/8 FAIL): edge best-tone worst **3.928:1**
  (was 3.029), CVD worst **3.713** (was 2.832), both-fail ground
  interval **0** (was lum-width 0.0471), internal contrast **10.88**
  (was 7.00; ≥9 = no-gap condition), fill worst **1.251** (was 1.106;
  **1.4 area-support target still FAIL — carried honestly**, no
  red-family fill reaches it at alpha cap 0.62 per `palette_search.py`;
  reaching it needs amber fill (identity risk) or two-tone fill mesh —
  coordinator/QC decision, not silently taken), Light edge
  **1.16px/tone @720p** (was 0.95), 1.87px @S96.
- Mutations 5/5 red (`logs/mutations.txt`): revert dark/bright/fill/
  Light-edge, weaken self-test ratio.
- Order note: apply **before or with** Q-3 bootstrap swap; Q-9 patch
  adds Signature palette separately (distinct: magenta fill, double
  edge) — no file conflict expected (different lines), integrator
  re-verifies. Combined rehearsal (cycle2-combat2) order Q-3→Q-9→Q-5
  stands, plus cycle-3 split/suppress + sheet assets + this patch.

## Ultimate self-damage — canon record proposal

See `ULTIMATE-CANON-PROPOSAL.md`: exact insert text for gdd-canon §3.4 /
handoff doc 03, split [Neonyne-confirmed] vs [proposal tuning].
**Writers/coordinator record canon — lead does not.** Numbers
(8%→6.5→5%, 25/75 split, debt cap 12) stay proposal until recorded.

## Acceptance for independent QC (maker ≠ QC)

1. Re-run `tests/test_palette_fix.py` (copy PASS, live FAIL), mutations.
2. Apply patch on fresh copy; grep no other FillColor consumers break.
3. Judge fill hue shift (coral→warm coral-amber) vs Ember/danger
   identity + Signature distinctness, phone-size + grayscale renders.
4. Decide fill 1.4 target: accept edge-as-boundary, amber fill, or
   two-tone fill ticket.
5. Q-9 sheet: visual pose judgement (accent-carried defect) — proxy
   PASS does not clear it. Q-5 split/suppress: spot-check reconstruction.
6. NOT RUN (never PASS): Unity compile, C# self-tests in-engine,
   in-engine captures/readability/occlusion/wall-clip, device
   FPS/thermal/touch, human phone/grayscale/CVD/muted read, uncoached
   playtest, cue listening. FAIL-final stands until those pass.
