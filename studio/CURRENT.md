# Eclipsia Studio — CURRENT (1 page, overwritten each cycle)

> Updated 2026-12-28 (env-docs sync lane; supersedes lane-5 counts/cell). This page is the only current-state
> summary; history lives in `CHANGELOG.md`, gate mapping in
> `GATE-MAP.md`, metrics/decisions in `LEDGER.md`. PASS/FAIL/NOT RUN/
> BLOCKED only — internal checks are never "Chapter 1 ready".

## Headline
- **Chapter 1: NOT READY. Gate 1A: 0/2 (0/11 G1A-G, 0/7 G1A-P PASS).**
- Direction (Neonyne): **HD-2D** — isometric 3D environments with rich
  pixel-art presentation and traditional detailed 2D pixel-art characters;
  mobile-only Android (no desktop), Blazium 0.9.149/GDScript, open world,
  Briarford Chapter 1 first. Full decision record:
  `CREATIVE-DIRECTION-VISUAL-AUDIO-NARRATIVE.md`. Canon/story:
  `story/gdd-canon.md`; roadmap: doc06 + mirror.
- **Strictly-final art: 0.** All art candidate. **No art-QC gate**
  (Neonyne 2026-12-27): maker conformance checks + Neonyne look/identity
  verdict. Code makers never self-QC.
- Library: **120 Playbook topics + 18 roles + 31 tool files, 120 finder
  routes** (`~/workspace/workflows/`; dedicated environment-fit route
  added 2026-12-28). B-pilot (39 §19) running, VB1–VB5 NOT RUN;
  keep/tune/drop with Neonyne after one cycle.

## Studio workflow overhaul

- **Workflow contract:** [OPERATING-CONTRACT.md](OPERATING-CONTRACT.md) is now the operational authority for precedence, studio cycles, tickets, research, independent QA, evidence and approvals.
- **New agent skill:** `.agents/skills/eclipsia-studio/SKILL.md`.
- **New tooling:** `tools/studio/validate_studio.py` (contract + finder-target integrity) and `tools/studio/new_ticket.py` (safe ticket scaffolding).
- **Validation state:** PASS for the workflow tooling on commit `a58c59b8d1cd794ef58b7a9a749af9b75b79d6f1`: Python compilation, 120 finder routes / 0 missing targets, inventory 120 topics + 18 roles + 31 tool references, and ticket-scaffold unit tests. This is documentation/tooling validation only; game/engine/device gates are unchanged.
- **Playbook recovery:** restored missing `workflows/80-secrets-collectibles-discovery.md`; its README, BOUNDARIES, ROUTER and finder references already existed. Inventory is now 120 topics / 120 routes.
- **Legacy cleanup:** no playbooks or historical reports deleted. Older conflicting instructions are explicitly superseded by the contract; candidates for future physical consolidation require reference and ownership audits.

## Where the build actually is
- P0 re-baseline done; P1 skeleton/greybox built but **P1 exit gate not
  passed** (fresh-tester touch + Android smoke NOT RUN); **P2 slice
  partial** (no fresh-player finish, device perf, or measured unit
  costs); P3 partial candidate content; P4–P6 not started.
- Latest independent QC (cycle6, 2026-12-28): Autowork PASS 296 tests/
  11,124 asserts; culled draws plaza 164/spawn 61/ford 30/alba 141 vs
  180 PASS; residency 74.9 MiB vs 80 hard PASS, over 64 target;
  headless Ch1 playthrough 25/25 beats (teleports between beats).
- Cycle7 maker log (not yet independent QC): route walk no-teleport
  PASS, residency 37.15 MiB, Autowork 291/11,054, worst culled 82 draws.
- HD-2D research 2026-12-28 (Playbook 01 §11, gates HD1–HD5 NOT RUN):
  the **HD-2D creative target is approved**; in-engine implementation,
  character/environment fit, animation method, lighting and Android budgets
  remain to be proven. 2D pixel-art character sprites in 3D environments are
  the target; sprite/rig-assisted animation and shard rendering are technical
  candidates, not alternate art-direction decisions. 3D MC character-model
  work remains stopped by Neonyne. No visual, device or readiness gate passed.
- HD-2D tools installed 2026-12-28: COA Tools 2 (Blender authoring),
  Pixelorama, LibreSprite + Laigter revived (Laigter hero-exception
  normals only), Importality (not integrated), rectpack,
  free-tex-packer-core, colorgram.py — licence-checked, smoke PASS,
  Playbooks 22/05 §16D; BOUNDARIES rule 7 reconciled cycle2.
  Still deleted: Tiled/pixfix/spritefusion-normals/SpriteTerrain/
  spright/pngquant; Unfaker/Pixel-Snapper clones BLOCKED. Rust
  toolchain present on disk unrecorded — not a route, decision owed.
- Environment fit 2026-12-28 (Playbook 04, gates EF1–EF9 + lighting
  maps SL1–SL8, all NOT RUN): Neonyne likes detailed art, iso kept,
  gameplay Elyra **256×384 cell**, crystals 2D, "she looks very flat"
  in Briarford. Proposal: deform town toward sprite — 128 px/m painted
  town, cast:env density 1.25–1.75:1, value/saturation/selout/H-scale/
  grounding/shared-light bands, per-map presets. This **supersedes**
  the 128×160 hero cell on the 64px/m grid. No density/style lock
  until EF9 A/B in real renderer + Neonyne verdict (+ POCO device leg).
  EF→phase/Gate-1A mapping: `GATE-MAP.md`. Scout5 same day: Playbook
  120 AI sprite cleanup, 01 §12 sorting, 41 §17 atlas/memory, 31 §6A
  damage-state — all gates NOT RUN.
- 2D character design 2026-12-28 (Playbook 31 §7.12, gates G31-9–13
  NOT RUN): bigger HD-2D cast system — Elyra size A/B 14–17% vs
  18–22% screen, head-count bands, 8-dir model sheet, anti-clone
  matrix (≥3 primary differences), mirroring/tiers, design-for-rig.
  Proposal only; no size/style lock until A/B + Neonyne verdict.
- 2D animation research 2026-12-28 (Playbook 05 §16E, gates A2D1–A2D6
  NOT RUN): the character presentation remains traditional 2D pixel art;
  animation construction may combine authored redraws, rig-assisted motion
  and redrawn extremes if the result preserves frame-by-frame pixel craft.
  Existing frame-count comparisons are implementation research, not a
  rejection of the approved 2D character direction. No clip set built yet.
- Elyra: 2D detailed candidate direction (256×384 cell, above); 3D MC
  model work stopped by Neonyne, no candidate integrated as in-game
  body, look verdict pending. Town captures exist, candidate only;
  town surfaces at 64 px/m are superseded input until EF9 ranks.
- **NOT RUN:** device/FPS/touch/thermal, APK BUILT on current tree,
  listening, fresh-player playtest, Neonyne visual/playtest verdicts.
  **BLOCKED:** Q-13 lower-tier (claim stays POCO-class-only, itself
  NOT RUN).

## Next (ranked, from GATE1A audit)
1. GATE-MAP-01 — done 2026-12-28 (`GATE-MAP.md` + doc06 reconcile).
2. TRUTH-01 frozen-tree rerun (resolve 296-vs-291 suite drift, leaks).
3. EF9 A/B ranking (04: density/outline/grounding/palette/scale arms,
   real renderer) before P3 mass repaint/rescale; then SLICE-01 P2
   completion pack (Elyra pick = Neonyne gate, placeholder inventory,
   Q-8 border register/heatmap, telegraph measurement).
4. BUILT-01 Android export + read-back (no send/publish without go).
5. PLAY-01 fresh-tester + uncoached probe on touch.

## Gates needing Neonyne's explicit go
Publish/send/spend, canon/identity look, listening/device verdicts,
resume-after-stop, every GitHub push/PR/merge/release/APK. Decision
queue with defaults/blockers: `LEDGER.md` §2.