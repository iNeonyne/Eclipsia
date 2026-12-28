# Elyra VRoid integrated — CANDIDATE (not final, QC FAIL on budgets)

> **Historical candidate description — superseded Elyra look (2026-12-28, LEDGER D15):** fighting outfit variant C direction — combat gown, high-slit layered skirt, thigh boots, light armour, less arm armour; white crystals (never purple); **black cloth gloves with gold trim KEPT** (replaces the skin-hands lock). Candidate reference only, not integrated/final; earlier pixel sprite candidate rejected. Wording below (incl. any skin-hands mention) describes this older candidate, not the current lock.

Merged by `integrate_elyra.py` (Blender 5.2.4 headless, deterministic re-run):
rig (31 bones, idle_loop/walk_loop/dash kept) + clothing + hair + props
(rotated 180° to front −Z glTF) + lane textures. Base outfit/hairback/skin-feet
faces stripped from Body; clothing weight-transferred from nearest body vertex
(bone-set restricted per part: cloak torso, scarf neck, boots legs, armguards arms);
hair/halo/ear units rigid Head; 12 white shards unskinned `shard_00..11`.
Materials renamed `mat_elyra_<zone>` (17). Bones renamed UpperArm.L/Forearm.L/
Thigh.L/Shin.L etc. Canon held: white shards, purple scarf/lining only,
red eyes/gems, skin hands, gold halo/ears/trim.

Quality-first pass (per direction, no decimation): hero parts (cloak, scarf,
dress, pauldrons, hair) SIMPLE-subdivided ×1 + smooth shading; cloak A-line
flare, bulkier scarf, dress scaled out over torso, hair enlarged + back-mass
added (cap shell left bald dome), slight hair emissive lift.

## Numbers (validator, qc_report.txt)
- Total 99,712 tris (body 99,424 vs 12,000 budget = 8.3× OVER; shards 288/2,000 PASS)
- 76 meshes / 72 body surfaces (budget ≤4 FAIL), 17 materials (budget ≤4 FAIL)
- 31 bones PASS, core bones PASS, animations PASS, height 1.744 m PASS
- Overall QC: **FAIL** (20 PASS / 3 WARN / 3 FAIL / 2 NOT RUN) — budgets only;
  optimize/retopo later, never auto-decimate Elyra.
- Pre-subdivision integration was 30,564 tris (still 2.5× body budget).

## Limits / NOT RUN
- T-pose previews only (Cycles ortho front/iso pitch−35.264 yaw45/back);
  deformation/clipping in walk/dash, weight normalisation stress, Blazium
  import, device/FPS, independent QC: NOT RUN.
- Armour filigree reads large/repetitive (lane UVs, repeat baked ×2 in UV);
  cloak blue-grey lighter than concept void-black; hair back-mass smooth ball
  hides back clumps; ear units cross-like; boots blocky; face alpha-BLEND WARN;
  shard meshes not shared (WARN). Candidate blockout-plus, not sculpted final.
