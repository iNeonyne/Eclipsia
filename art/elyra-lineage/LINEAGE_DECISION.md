# Elyra single lineage — decision + candidate (audit order 2, 2026-12-28)

> **Historical candidate description — superseded Elyra look (2026-12-28, LEDGER D15):** fighting outfit variant C direction — combat gown, high-slit layered skirt, thigh boots, light armour, less arm armour; white crystals (never purple); **black cloth gloves with gold trim KEPT** (replaces the skin-hands lock). Candidate reference only, not integrated/final; earlier pixel sprite candidate rejected. Wording below (incl. any skin-hands mention) describes this older candidate, not the current lock.

Candidate, NOT final. No game code/scene integration (perf lane), no Playbook edits, no export/publish.
Concept goal: `~/workspace/user/files/1000536271_2_pbko.png` — white bob, red eyes, thin gold
halo/ear units, black cloak with purple scarf/lining only, skin hands at full health, 12 white
shards separate. Playbooks consulted via finder/grep: 02, 05, 12, 41, 52.

## Decision: ONE lineage
**VRoid v9 shape/texture geometry (`vroid-elyra-base/elyra_v9_textured.blend`) as the body,
re-rigged to the parallel lane's rig design, with slick hair v8 and halo-team ribbon halo.**

Rationale:
- v9 is the only shape-first iterated body (v5–v8 shape cycles: fitted waist/slit, detached
  sleeves, asymmetric scarf, folded cloak/lining, slim boots) with textures after shape, at the
  ~100k dialogue density Neonyne directed. Its defects were rig (149 joints, UUID hair bones)
  and unlanded hair/halo lanes — fixable without touching shape.
- Parallel integrated (99,712 tris) has the right rig *design* (31 core bones, renamed,
  idle/walk/dash, 12 shards) but a weaker body: Base-Female proportions, subdivided blockout
  clothing, hair back-mass ball, 76 meshes/17 materials, QC FAIL budgets. Adopting its mesh
  would discard v9 shape work; adopting its rig design (core names, finger simplification,
  secondary-chain plan, socket discipline) costs nothing. So: parallel rig design, not mesh.
- Slick hair v8 was built on this exact body (same armature/coordinates) — appends cleanly,
  replaces 19.6k-tri VRoid hair with a slick bob. Its material was near-black; recoloured
  white/silver to canon (strands texture dropped — repaint owed).
- Halo-team ribbon halo (broken arcs, flat band, rune insets) was built on the v5 body in the
  same coordinates — appends cleanly, replaces v9 wire/segment halo. Merged into gold zone
  (rune-glow distinction lost — emissive strip owed).

## Frozen as reference (labelled, NOT deleted — unique source kept)
- `elyra-vroid-parallel/` (rig/clothing/hair/props/integrated/qc/textures): reference for rig
  design, bone map, QC validator, texture lane. Do not build on its mesh.
- `vroid-elyra-base/` v1–v8, v10, gameplay/dialogue exports, hair v1–v7: reference/history.
  v10 (texture pass after v9) exists but was outside this order's recommended lineage; if its
  textures are wanted, re-apply onto this lineage, do not fork.
- `elyra-halo-team/`: reference; halo geometry now lives in this lineage.
- In-game old decimated Elyra (29,839 tris, shard bars): superseded, replacement is perf lane.
- Uploaded-improved / HQ / other Elyra folders: reference only.

## What was built (`build_lineage.py`, deterministic re-run)
- Dialogue `elyra_lineage_dialogue.glb/.blend` + gameplay `elyra_lineage_gameplay.glb/.blend`.
- Rig 149 → 64 joints (target 58–66, hard cap 72): 23 core (Root…Head, eyes, arms/legs,
  Godot humanoid names) + 6 simplified fingers (Thumb/Index/FingerGroup per hand) + 22 secondary
  (cloak/tasset/skirtfront chains from skirt springs, sleeve chains) + 6 hair secondary +
  5 sockets (socket_halo, socket_shard_orbit, socket_back, socket_hand_l/r).
  Weights merged to kept ancestors, ≤4 influences, normalised. Sockets identical in both densities.
- Materials 23+ → 8 zones: skin, face, hair, black, purple, gold, crystal, red.
  Meshes joined by zone; face detail kept separate (shape keys/morphs preserved both densities);
  12 shards separate unskinned nodes `shard_00..11`, shared crystal material.
- Alpha face strips (eyeline/lash/brow/extra/highlight) removed — they cannot merge into opaque
  zones; lash/brow repaint on face texture is owed. Iris texture kept as red zone (red eyes).
- Clips: idle_loop/walk_loop/dash preserved (channels pruned/renamed); new candidate key-pose
  clips run_loop, hurt, death, talk_loop, dualblades_contact. See ANIMATION_SET.md.

## Proof / limits
- GLB parse validation: see README numbers (validate_glb.py). Contact + pose sheets rendered
  Cycles CPU ortho (iso/front/back/face; clip poses).
- PASS: single lineage built, joints in cap, 8 material zones, 12 separate shards, both densities,
  clips present. FAIL/owed: face lash/brow repaint, hair strand texture, halo rune emissive,
  deformation/clipping review in motion, weight stress poses.
- NOT RUN: Blazium import, in-engine capture, device/FPS/touch, Neonyne look verdict.
  (Headless import not run in this lane; perf lane owns integration.)
- Licence: VRoid CC0 sample base — keep vroid-elyra-base README licence log; re-verify before
  commercial release.
