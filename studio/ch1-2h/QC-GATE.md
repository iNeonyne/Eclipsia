# Lane E — Independent QC / final-candidate gate (Ch1 2h HD-2D cycle)

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


> QC, not maker. Audited 2026-12-28 ~07:31–07:35 Asia/Damascus, at cycle
> start (lanes A–D in flight; their new output is NOT audited here and
> must be re-QC'd on landing). Scope written: this file +
> `qc-evidence-sheet.png` (compilation of existing real captures/contact
> sheets, labelled — not a render, not gate evidence by itself).
> Sources read: `studio/CURRENT.md`, `studio/GATE-MAP.md`,
> `studio/07-BEHAVIOUR-TOUCH-MAP.md`, `studio/ch1-2h/PLAN.md`, Playbooks
> via finder: 39 §19 (B-pilot lanes/promotion), 58 (QC, esp. §11/§11A/§13/§16),
> 41 (asset pipeline, §11 gates G0–G7). No publish/spend/device verdict.

## 0. Authority change — applied, with the look gate intact

Old rule (CURRENT, 07 §4, 58 §11A.1, 39 §19): **no independent art-QC
gate** — maker conformance checks + Neonyne look/identity verdict;
QC tests code/proof that loads/places/animates art.
**Latest Neonyne direction (this cycle, PLAN.md): "QC handles
candidate→final."** Latest direction wins (07 precedence). So QC now
owns the *objective* candidate→final-candidate promotion decision
below. What does **not** move: **identity/look verdict is still
Neonyne's** (can reject/reopen any asset QC promotes), and
publish/spend/listening/device/playtest verdicts remain Neonyne gates.
QC promotion ≠ final, ≠ Chapter 1 ready. Gate 1A stays **0/2**
(0/11 G1A-G, 0/7 G1A-P) until GATE-MAP criteria pass on a frozen tree.

## 1. Verdict vocabulary (this gate)

| Verdict | Meaning |
|---|---|
| **FINAL-CANDIDATE** | Every objective criterion F1–F9 PASS on a named/frozen tree with QC-reproduced evidence. Ready to put to Neonyne for look verdict; device/playtest (F10) may still be NOT RUN and must be printed next to the label. |
| **CANDIDATE** | Usable/stageable, honest limits declared, ≥1 objective criterion FAIL or NOT RUN. May be integrated behind the slice; may not be called final/final-candidate. |
| **FAIL** | Fails the promotion gate as a game asset/evidence (missing core requirement, maker-only proof presented as QC, or identity/count breach). Retain only as labelled reference/staging, or fix and re-submit. FAIL is a successful QC outcome (58 §13). |
| **FINAL** (not awarded by QC alone) | FINAL-CANDIDATE + Neonyne look PASS + F10 device/playtest PASS. **Count today: 0.** |

## 2. Objective final-promotion criteria F1–F10

All must PASS for FINAL-CANDIDATE. Evidence must be QC-reproduced or
independently re-run (58 §14/§16 QC2/QC4; 41 §12.2) — maker README
claims alone = NOT RUN. Mock/PIL/concept/editor-only beauty shots
cannot clear any criterion (58 §11.4).

- **F1 Identity conformance (Elyra, checkable items only).** Hood off,
  short white bob, red eyes, *thin* gold halo, gold ear units visible
  at gameplay size, black cloak with purple **scarf/lining only**
  (purple must not dominate cloak tails/exterior), variant C combat gown (high-slit layered skirt, thigh boots, light
  armour, less arm armour), black cloth gloves with gold trim kept
  (replaces skin-hands lock, 2026-12-28 LEDGER D15), android cues
  D16 options 1+2 (full health: subtle seams, gold ear units, ring
  irises, sternum port; hurt: left chassis damage reveal — CAST8-03
  D1 begins / D2 progressed; ceramic doll option 3 NOT chosen),
  no blue outfit, white crystals (never purple). Any item absent/dominant-wrong =
  FAIL; borderline taste = Neonyne look packet, not QC PASS.
  Cast: one style family with Elyra at gameplay size (G1A-P item 3),
  ≥3 primary silhouette differences per named character, reserved
  purple = corruption/scarf family only.
- **F2 Directions.** Elyra **16 authored directions** (latest
  direction; 8-dir is a superseded stepping stone), evenly spaced
  sectors, no mirror labelled as authored, facing sector wired to
  movement with hysteresis/no flicker at sector boundaries.
  Cast/enemies: authored dirs per their locked tier (proposal on
  record: NPC/enemy 4-dir) — S-only = FAIL for final.
- **F3 Rig / clips.** Layered parts with painted-under joints (no
  rectangle-mask slices that gap/smear on bend), named bones/parts,
  clips present and in-engine: idle, walk, run/dash, hurt, death,
  combat per form (Dual/Sword/Scythe basics + 3 skills/form +
  ultimate), form assembly/switch. Limb articulation must read —
  whole-body lean/lunge over a static pose = staging, FAIL for final.
  Timing data in ms, input buffer 200 ms, ultimate self-damage
  floored at 1 HP (canon locks).
- **F4 Crystals 2D, count = 12.** Exactly 12 separately countable
  white 2D shards in every state (orbit/ready/each form/ultimate),
  allocations Dual 6+6, Sword 10+2, Scythe 9+3, never a solid
  weapon/hilt, readable as crystal (faceted, not flat paper planes)
  at gameplay camera. Count proven by construction data + capture,
  not by eyeballing a concept image.
- **F5 In-engine capture at gameplay camera.** Real Blazium renderer,
  main Briarford scene, locked iso pitch/yaw, **production ortho**
  (not a proof-only zoom), phone aspect, light+dark/greyscale/
  silhouette reads, day state (+night if shipped in Ch1), Elyra
  beside cast/enemies/town at true scale. Capture manifest: tree/
  build, camera, renderer, lighting (58 §11A.3, 41 G4).
- **F6 Integration / wiring.** Asset is the in-game body/cast (not a
  capture-only overlay with the real body hidden), movement/facing/
  combat/save/quest hooks live, collision/occlusion/sorting walked
  (41 G5), no placeholder/capsule/nameplate leakage in shipped view,
  CHANGELOG line + touch map honoured (07 §§3–5).
- **F7 Performance (VM counters, bounded claim).** Worst-view culled
  draws ≤180, residency ≤80 MiB hard (≤64 MiB target — over target
  must be declared, not rounded to PASS), measured on the frozen
  tree *with the HD-2D cast/crystals in scene*, log + counters
  archived. Headless/llvmpipe numbers never claim device FPS.
- **F8 Playthrough.** Frozen-tree Autowork green (count named, no
  drift), route walk wake→ford→first fight→sanctuary→Alba meal→
  Second Bowl **without teleports**, headless Ch1 beats PASS, and
  the same route walked with the final-candidate Elyra/cast in
  scene. Fresh-save human/any-order West = G1A-G, still NOT RUN
  until run — do not upgrade programmatic PASS.
- **F9 Provenance / validator.** Manifest with source + sha256,
  spec/palette/cell versions, licence-clean inputs, no duplicates,
  validator re-run by QC from clean state, known-bad fixture still
  FAILs the validator (41 §12.2). Status expires when camera/
  palette/density/renderer locks change (58 §11A.1).
- **F10 Device / playtest / look (blocks FINAL, not FINAL-CANDIDATE).**
  POCO X6 Pro FPS/thermal/touch, listening, fresh-player playtest,
  Neonyne look + playtest verdicts. **All NOT RUN today.** Any
  report omitting this next to a promotion label fails QC.

## 3. Audit — verdict per asset (evidence QC actually inspected)

QC inspected files on disk, opened the captures/contact sheets
(`qc-evidence-sheet.png`), and re-ran the cast validator. Maker
README limits were treated as claims to falsify, not evidence.

| Asset | Verdict | Evidence / why |
|---|---|---|
| `your_files/elyra-2d-mc-v3` (6 files; 925×1503 RGBA + 256×384 cell) | **FAIL** as game asset; reference only | Single pose: F2/F3/F5/F6 absent by its own README. F1 breach visible in preview: purple cloak tails dominate (not lining-only), white dress panel vs black armour dress, baked pale shards not reliably countable as 12 (F4 FAIL). Detailed style may inform Lane A; nothing here promotes. |
| `your_files/elyra-hd2d-8dir` (66 files; 8-dir sheet 4096×1024, 49 part PNGs, 8 Briarford captures + hero 1280×720) | **CANDIDATE** — closest to gate, not final-candidate | Real-renderer Briarford captures exist, 12 2D shards orbiting, pre-lock skin hands (historical candidate description, superseded by 2026-12-28 black-glove lock)/white bob/red eyes present. Blockers: **8 dirs, not 16** (F2); rectangle-masked parts, no painted-under joints (F3); idle/walk only, no combat/hurt/death clips, not wired to movement/facing, proto capsule hidden only for capture (F3/F6); hero proof at **ortho 6.0 m, ~3.05 m sprite** — production 12 m read unproven (F5); purple tails still dominate in S/SE/SW, ear units barely read, shards read as large flat white paper planes in hero shot (F1/F4 borderline→FAIL until fixed/proven at gameplay size); device NOT RUN (F10). |
| 2D crystals (8dir orbit + `hd2d-combat` shard set) | **CANDIDATE** | Count discipline is right: combat data `count:12`, allocations 6+6 / 10+2 / 9+3, no solid weapon/hilt (F4 construction PASS). Readability FAIL-risk: hero capture shards are oversized flat planes; combat frames are dark-background staging. Needs in-engine gameplay-camera count+read proof in all forms (F4/F5). |
| `your_files/hd2d-cast` (143 files, 25 entries, 768×1024 cell, foot y=960, 160-colour palette) | **CANDIDATE** | QC re-ran `tools/validate_hd2d_cast.py`: **PASS all checks**, 25 entries (cell/foot/binary-alpha/palette/hashes/no-duplicates/layer-stack/emissive). Contact sheet: distinct silhouettes, light+dark reads. Blockers: **S direction only** — N/E/W NOT RUN (F2); idle/walk are procedural TEST strips, no authored attack/hurt (F3); **no in-engine Sprite3D capture** at gameplay camera (F5/F6); style-family gap vs detailed Elyra (chunky cast vs fine-detail MC — F1/G1A-P item 3 unproven, needs true-scale line-up); townsfolk purple trousers spend reserved purple on a villager (F1 flag for Neonyne packet). |
| `your_files/hd2d-combat` (218 files, 25 clip dirs, `combat_clips.json`) | **CANDIDATE** (blocking/staging); **FAIL** as final animation | Clip coverage + ms timing table + 200 ms buffer + ult 1 HP floor are the right shape (F3 data). Contact sheet falsifies final: **one front-¾ body + flip** (F2), no independent limb articulation — attacks read from shard motion + grey wedge arcs that are not hitbox-fitted (F3/F6), body is the older MC cutout with same purple-tail identity issue (F1), never imported/proven in engine (F5). Re-key onto Lane A rig; do not ship wedges. |
| Town proof (cycle2 capture + cycle3 `town-ground01`, 3 real-renderer views) | **CANDIDATE** | Ground/plaza/shrine-lane pass is a real improvement; route walk PASS, plaza draws 92→70 in that lane's logs. Remaining defects on the record + visible in plaza capture: shrine white/blue clash, purple capsule enemies in fields, NPC nameplates visible with UI hidden, flat macro ground/void at wide ortho, canopy blobs, bright tufts. F5/F6 not final; independent visual QC was still owed in its own report. |
| Cycle6 claims (Autowork 296/11,124; draws 164/61/30/141 ≤180; residency 74.9 MiB; playthrough 25/25) | **CANDIDATE evidence** — bounded PASS, not Ch1-ready proof | Independent QC at the time (CURRENT/GATE1A audit), so usable as a baseline. Bounded: residency over 64 MiB target, playthrough teleported between beats, tree since moved (HD-2D lanes), suite count drifted. Cannot clear F7/F8 for today's tree. |
| Cycle7 claims (route walk no-teleport; residency 37.15 MiB; Autowork 291/11,054; worst culled 82) | **FAIL as QC evidence** (maker log, not independent QC) | Numbers may be true; promotion cannot rest on them (58 §3/§14, 39 §19 frozen-tree). 296-vs-291 drift unresolved = TRUTH-01. Lane C harness + QC re-run on frozen tree is the only route to PASS. |
| `your_files/elyra-16dir-candidate` (Lane A, in flight) | **FAIL / NOT RUN at audit time** | Directory skeleton only (`poses/parts/clips/crystals/source` empty) when checked. No verdict possible; re-QC on landing against F1–F9. Same for Lane B `Eclipsia-Godot/scripts/hd2d/` and Lane D staging, which appeared during audit — unaudited, not promoted by existence. |

**FINAL-CANDIDATE count: 0. FINAL count: 0.** That is the honest
gate state; it matches CURRENT (strictly-final art 0, Gate 1A 0/2)
and PLAN's own definition of "finish" for this cycle.

## 4. What the integrator must prove (before any promotion)

One frozen tree, one senses packet (39 §19.2), QC re-runs — maker
logs do not close any item:

1. **Frozen identity:** tree/build hash named; no lane edits shared
   surfaces during proof; suite-count drift (296 vs 291) explained.
2. **Elyra 16-dir in Briarford:** real-renderer capture set at
   production ortho + phone aspect, all 16 sectors + walk cycle,
   Elyra true-scale beside cast/enemies/well; light/dark/greyscale/
   silhouette line-up; F1 checklist item-by-item (purple lining-only
   and ear units explicitly).
3. **Crystals:** capture + data proving exactly 12 countable white
   2D shards in orbit/Dual/Sword/Scythe/ultimate, faceted read at
   gameplay size, no solid weapon.
4. **Wiring:** facing sector + hysteresis on real movement, combat
   clips triggered by real inputs (buffer 200 ms, ult floor 1 HP),
   hurt/death→sanctuary, cast billboards staged with sorting/
   occlusion walked, no capsules/nameplates/placeholders in view.
5. **Proof ladder rerun:** import clean, Autowork (named count),
   no-teleport route walk + Ch1 beats with HD-2D cast in scene,
   worst-view draws/residency with cast+crystals counted, log scan.
   PASS/FAIL/NOT RUN per item; NOT RUN never upgraded.
6. **Manifests:** sha256 + spec versions for every promoted asset;
   validators re-run by QC; duplicates/reuse stated.
7. **Neonyne packet (39 §19.4):** pic at gameplay framing, what
   changed, F1 borderline items as look questions, device/playtest
   printed NOT RUN, exact decision needed + "you decide" route.
   No publish/spend/APK/GitHub without explicit go.
8. **Docs sync:** CURRENT/CHANGELOG/GATE-MAP restated honestly;
   Gate 1A remains 0/2 unless GATE-MAP criteria — not this gate —
   pass. Promotion here never re-labels Chapter 1 ready.

## 5. Defect hypotheses QC actively tested (58 §14)

1. "8-dir hero shot proves gameplay read" — falsified: ortho 6.0 m
   proof framing, ~half height at production 12 m (maker README).
2. "Cast pack is integration-ready" — falsified: validator PASS but
   S-only, procedural strips, zero in-engine captures.
3. "Combat clips are final animation" — falsified on contact sheet:
   static body, grey wedges, 1 direction.
4. "Cycle7 numbers close perf/playthrough" — falsified as evidence:
   maker-only, count drift, unfrozen tree.
Strongest remaining risk: identity drift (purple-dominant cloak)
baked into every Elyra derivative — cheapest test is the F1
checklist on Lane A's first 16-dir sheet before rig/clip volume.
