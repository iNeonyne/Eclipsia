# Elyra VRoid build — independent QC checklist + integration gates

> **Historical candidate/spec description — superseded Elyra look (2026-12-28, LEDGER D15):** fighting outfit variant C direction — combat gown, high-slit layered skirt, thigh boots, light armour, less arm armour; white crystals (never purple); **black cloth gloves with gold trim KEPT** (replaces the skin-hands lock). Candidate reference only, not integrated/final; earlier pixel sprite candidate rejected. Elyra appearance wording below (incl. mechanical gloves/armour dress) is not the current lock.

Lane: **QC/VALIDATOR (independent — maker never self-QC)**. This lane owns only
`elyra-vroid-parallel/qc/`. It does not edit the model, rig, hair, textures or
props; it inspects a frozen candidate and issues a bounded verdict.

Sources: `workflows/41-asset-pipeline-import-validation.md` (Layer B GLB audit
§8.2, budgets §5.1, naming §3, Elyra §9.3, rig/animation §16.6, gates §11),
`workflows/58-qc-quality-control.md` (QC1–QC8 §16, maker–checker §3, art
evidence §11A), `workflows/02-blender-character.md` (identity, budgets,
HM1–HM7).

## Verdict vocabulary (41 §11 / 58 §13)

- **PASS** — check ran on the current frozen file, evidence recorded (report
  path, counts, capture). An old PASS on an old file is NOT RUN.
- **FAIL** — check ran and breached. Asset does not enter integration until
  fixed or waived in writing by the coordinator (waiver recorded; identity /
  publish / spend waivers are Neonyne gates, never QC's to grant).
- **WARN** — breach of a proposal-level rule; needs a recorded waiver with
  owner + expiry, or a fix. `--strict` makes WARN exit nonzero.
- **NOT RUN** — not executed. First-class result, never omitted, never
  upgraded by optimism. Headless PASS ≠ rendered PASS ≠ device PASS.
- **BLOCKED** — cannot run; state blocker + owner + what unblocks.

## How to run (independent checker, clean state)

```bash
cd ~/workspace/your_files/elyra-vroid-parallel/qc
python3 validate_elyra_glb.py --self-test          # prove the gate can fail
python3 validate_elyra_glb.py <candidate.glb> --json <candidate>.report.json
# exit 0 = no FAIL, 1 = FAIL, 2 = parse error. Candidate is opened read-only.
sha256sum <candidate.glb>                          # freeze identity of subject
```

Stdlib only. Parses the GLB JSON chunk; the only BIN bytes read are embedded
PNG IHDR headers (texture dimensions). It therefore **cannot** pass weight
normalisation, deformation, clipping, sampled colour, import or device gates —
those stay NOT RUN below until their own evidence exists.

## Automated checks (validator IDs → contract)

| ID | Check | Threshold | Source |
|---|---|---|---|
| EXT_BANNED / EXT_REQUIRED | No Draco/meshopt/quantization/basisu/webp; no `extensionsRequired` | FAIL if present | 41 B02 |
| NO_CAMERA_LIGHT | No cameras, camera nodes, or `KHR_lights_punctual` lights | FAIL if any | brief |
| BODY_TRIS | Body tris excl. shards, instanced | 8,000–12,000 (FAIL above, WARN below) | 41 §5.1/§9.3, 02 |
| SHARD_TRIS | Shard tris total | ≤2,000 | 41 §5.1 |
| MESHES_DRAW | Unique meshes / mesh nodes / instanced surfaces = draw-call proxy | body surfaces ≤4 | 41 §16.5 |
| MATERIAL_COUNT / DUPES | Materials, unique names | ≤4 (1–3 body + 1 shared shard) | 41 §5.1 |
| ALPHA_MODE / DOUBLE_SIDED | BLEND materials; double-sided whitelist | WARN, list names | 41 §4.4/B06 |
| SHARD_COUNT | Shard/crystal mesh nodes | exactly 12, separate from body | brief, 02 |
| SHARD_NAMING | `shard_00`…`shard_11` (or `elyra_shard_*`), indices 0–11 or 1–12 | FAIL otherwise | 41 §3.1 |
| SHARD_SHARED | Unique shard meshes / materials | ≤3 meshes, 1 material, else WARN | 41 §9.3, 02 |
| MATERIAL_NAMING | `mat_elyra_<zone>` lowercase snake_case | FAIL otherwise | 41 §3.1 |
| COLOUR_LAW_NAMES | Reserved-colour name tokens only in their zone: purple→scarf/lining, red→gem/eye/iris, gold→halo/ear/trim, white→hair/crystal/shard/sclera; blue/navy/corruption forbidden | FAIL on violation (names only) | 02 identity, 41 §4.4 |
| TEXTURES / TEXTURE_UNUSED | Embedded images PNG, power-of-two, ≤2048, all referenced | FAIL/WARN | 41 §4.4/B05, 02 |
| RIG_SKIN | Skin present, joint count | 1–64 joints | 41 §16.6 |
| RIG_CORE_BONES | Hips/spine/chest/neck/head + upper/forearm/hand + thigh/shin/foot, L/R (VRoid `J_Bip_*`, Rigify and plain names normalised) | FAIL if missing | 02/05 via 41 |
| RIG_INFLUENCES | No `JOINTS_1` (≤4 influences, JSON level) | FAIL if present | 41 §16.6 |
| RIG_UNSKINNED_BODY | Body mesh nodes without skin must be declared rigid parts | WARN, list names | 41 RIG-09 |
| RIG_WEIGHTS | Weight normalisation, zero-weight verts | **NOT RUN** (needs BIN decode + HM2) | 41 RIG-01 |
| ANIMATIONS | Clips present, duration >0, channels >0, idle+walk present | FAIL otherwise | 41 §8.3 |
| ANIM_LOOP_NAMING | idle/walk/run carry `_loop` suffix (Godot loop flag) | WARN otherwise | 41 §3.1 |
| HEIGHT_ORIGIN | Bind-pose body AABB (shards excluded): height, feet minY, XZ centre | PASS 1.60–1.75 m, \|minY\|≤0.02; FAIL outside 1.40–1.95 m | 41 §3.2 (~1.7 m capsule) |
| ROOT_SCALE | Root scale 1,1,1 (1 unit = 1 m) | FAIL otherwise | 41 §3.2 |
| NODE_NAMING | No Blender `.001` suffixes / spaces | FAIL if present | 41 A01 |
| VISUAL_GATES | HM1/HM2/HM3/HM7, colour sampling, import, device | **NOT RUN** in this script | 02, 41 §8.4 |

Known limits, stated plainly: AABB is bind-pose from accessor min/max corners
(skinned deformation can exceed it); colour law is checked on material
*names*, not sampled pixels; draw calls are a surface-count proxy, not an
engine counter. Relaxing a threshold to make a candidate pass is a coordinator
decision recorded as a waiver — never a quiet validator edit by the maker.

## Integration gates (all must be filled; NOT RUN is an answer)

| Gate | Content | Owner / checker | Status for VRoid candidate |
|---|---|---|---|
| QC1 Entry (58) | Frozen subject + sha256, criteria (this file), references (identity lock C), maker limitations declared | Coordinator freezes; QC verifies | NOT RUN |
| G0 Brief (41) | Class, budget row, pivot, density tier, collision/LOD plan, palette | Maker writes; coordinator accepts | NOT RUN |
| G1 Source audit (41 Layer A) | Blender/VRoid source: names, scale, pivot, UV, ≤4 influences | Maker runs; independent rerun | NOT RUN |
| G2 GLB audit (41 Layer B) | `validate_elyra_glb.py` + self-test, report archived | **Independent QC (this lane)** | see test verdict below |
| G3 Import (41 Layer C) | Headless Blazium import clean, structure/scale/facing in-engine, `.import` preset | Independent | NOT RUN |
| G4 Capture/look (41) | Real-renderer capture: day/night, gameplay zoom, phone aspect, beside reference, greyscale + 25% shrink | Maker captures; Neonyne look verdict on identity/appeal | NOT RUN |
| G5 Collision/nav walk (41) | Capsule walk, doorway, stairs, occlusion | Maker + independent spot-check | NOT RUN |
| G6 Scene budget (41 §5.2) | Worst-view draw calls / primitives / VRAM in test scene (≤150 draw calls design target) | Performance; QC verifies claim | NOT RUN |
| G7 Device proof (41) | Android on POCO X6 Pro (+ weaker device when available): FPS, thermals, touch | Performance; Neonyne device verdict gate | NOT RUN |
| QC4 Inspection (58) | Non-maker checker, falsification brief, evidence generated by checker | Independent QC | NOT RUN |
| QC6 Defects (58) | Severity/owner/target on every defect; zero open S1 | Coordinator + QC | NOT RUN |
| QC8 Bounded verdict (58) | PASS/FAIL/NOT RUN/BLOCKED + NOT RUN list + waiver/debt register | Independent QC | NOT RUN |

### Human-model gates HM1–HM7 (02) — all NOT RUN until evidenced

- [ ] **HM1** proportion/silhouette at gameplay camera (cast side-by-side)
- [ ] **HM2** acceptance-pose deformation (shoulder/hip/elbow/knee/twist)
- [ ] **HM3** outfit clipping matrix (slots × extreme animations)
- [ ] **HM4** cast anti-clone recipe audit (no two named NPCs same silhouette)
- [ ] **HM5** image-to-3D intake (licence logged, retopo/UV/repaint, no raw ship) — VRoid/VRM provenance + licence must be logged here
- [ ] **HM6** prompt-sheet consistency (identity/asymmetry/proportions across views)
- [ ] **HM7** reference-study originality + iso value-mass test (greyscale gameplay capture; Elyra differentiators read)

Identity reminder for every gate: short white bob, red eyes/gems, thin gold
halo + gold ear units, tattered black cloak, purple scarf/lining only, black
armour dress, mechanical gloves/boots, 12 separate white crystal shards, no
blue outfit. Identity changes are a Neonyne gate; QC never "fixes" identity.

## Test verdict — existing uploaded file (read-only, 2026-12-28)

Subject: `~/workspace/your_files/elyra-uploaded-improved/elyra_uploaded_improved_rigged.glb`
(2,330,528 bytes, sha256 `575f18b8…ceb221`, unchanged after the run;
generator Khronos glTF Blender I/O v5.2.41).
Evidence: `test-elyra_uploaded_improved_rigged.report.txt` / `.report.json`
in this folder. Validator self-test: **PASS** (good fixture PASS, seeded-bad
fixture FAILs camera/blue/3-shards/3 m).

**Overall: FAIL — 16 PASS / 4 WARN / 6 FAIL / 2 NOT RUN. Do not integrate as-is.**

FAILs (blockers, in fix order):
1. `BODY_TRIS` 44,254 body tris vs 12,000 budget (~3.7× over; total 44,398).
2. `MESHES_DRAW` 29 meshes / 30 instanced surfaces, body surfaces 18 vs ≤4.
3. `MATERIAL_COUNT` 18 materials vs ≤4 — merge/atlas or coordinator waiver.
4. `SHARD_NAMING` `Crystal_00`…`Crystal_11` → rename `shard_00`…`shard_11`
   (count is correct: exactly 12, 144 shard tris, PASS).
5. `MATERIAL_NAMING` `M_*` names → `mat_elyra_<zone>` lowercase.
6. `COLOUR_LAW_NAMES` `M_Purple` — purple outside scarf/lining zone naming
   (rename to its actual zone, e.g. `mat_elyra_lining_purple`, if that is
   what it is; sampled colour still NOT RUN).

WARNs (waiver or fix): all 18 materials double-sided; 12 unique shard meshes
(share 1 mesh/material, pooled); `idle`/`walk` lack `_loop` suffix; height
1.810 m with feet minY −0.097 m (something — cloak/skirt hem? — hangs below
ground; top at 1.713 m is plausible, origin needs fixing/declaring).

PASS highlights: no cameras/lights, no banned/required extensions, 10 PNG
512² POT textures all referenced, 18-joint skin with full humanoid core,
≤4 influences (JSON level), all body meshes skinned, clips
idle 2.50 s / walk 2.50 s / dash 1.00 s, root scale 1, no `.001` names.

NOT RUN: `RIG_WEIGHTS`, `VISUAL_GATES` — plus every G3–G7 / QC / HM gate
above. This FAIL is about pipeline budgets and naming, not a look verdict;
whether she *looks* like Elyra is HM1/HM7 + Neonyne's call on captures that
do not exist yet.

## Bounded verdict template (copy per candidate)

```text
Candidate: <file>  sha256: <hash>  date: <date>  checker: <independent lane>
Validator: PASS/FAIL (n PASS / n WARN / n FAIL / n NOT RUN), report: <path>
Gates: G0..G7, QC1..QC8, HM1..HM7 each PASS/FAIL/NOT RUN/BLOCKED + evidence
Defects: <id, severity S1/S2/S3, owner, target>   Waivers: <rule, owner, expiry>
Verdict: INTEGRATE / DO NOT INTEGRATE / BLOCKED — bounded to the evidence above.
```
