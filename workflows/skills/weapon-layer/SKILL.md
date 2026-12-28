---
name: weapon-layer
description: Produce the separate weapon/shard layer for Ch1 Dual + Dawnbrand; NOT for Sword/Scythe/orbit (paused), form choreography (70), or body sprites (121).
version: 0.1.0
status: candidate
date: 2026-12-28
owner: roles/04 + roles/08 · source playbooks: 123 (121 §5, 70, 31, 15 pointers)
---
# Weapon Layer — separate shard/weapon production

Authority: `../../123-weapon-shard-layer-production.md`. This pack
only sequences it; on conflict 123 wins (70 form/beat, 121
cell/count/layer law, 31 identity, 15 VFX, 41 budgets, 52 cost).
Locks: BOUNDARIES PB-D1–PB-D15; tool status: BOUNDARIES.

## Trigger / inputs
- Trigger: Ch1 weapon layer work is briefed (Dual + Dawnbrand S1
  only, 123 §9) — sheet, anchors, assembly, or handoff.
- **Status gate first (123 §0, read before producing anything):**
  playbooks (12 shards, idle orbit, chest core) vs LEDGER D24–D26
  (idle 0 crystals, spine core, Dual crystal daggers, Sword/Scythe
  paused) is unresolved — 123-Q1. Producible now: separate
  combat-only layer, idle = no floating crystals, nothing baked
  into the body sprite. Route (12-shard vs D26 dagger) must be
  confirmed in the brief; a brief asking orbit/Sword/Scythe art
  while paused is escalated, not executed.
- Inputs: confirmed route + direction set (8) + state matrix
  (§5.3); current body batch (hand anchors §5.4); cleanup route 120.

## Steps (123 §11 intake → handoff)
1. Brief check against §0 status and §9 Ch1 scope; record route.
2. Greybox slots: Ready/Strike markers over body frames; greyscale
   phone-size silhouette/gap/occlusion check (70 §7.1) before any
   crystal drawing is finalised.
3. Sheet: variants + emissive masks + glow per §3 (cell/pivot,
   naming/manifest §3.2), cleanup 120 Track A default, colour
   separation §8 (white crystals; blue is the core, never shard tint).
4. Anchors: manifest per §5 schema; mirrored directions derived by
   script with provenance, never hand-copied; hand anchors read
   from the current body batch. Depth bands per §6, trails/arcs/
   emissive attachment per §7.
5. In-engine assembly (§2/§6) with real-renderer captures:
   8 directions × Ready/Strike, diagonal collapse, bright plaza +
   night, roof-fade interior, worst frame with RED telegraphs.
   Editor-zoom/beauty captures are not proof.
6. Pack one shard atlas + record residency actuals (§10); run
   Checks; assemble evidence + handoff (129 §2).

## Checks
```sh
python3 tools/studio/sprite_validator.py --tier shard --expect-shards 12 <dir>
```
- Cite only checks the validator actually implements: §12 items
  1–6 (manifest count, anchor completeness, mirror provenance,
  geometry, colour separation, sheet/atlas) are `[Proposal]`
  needs, NOT RUN — until they land, evidence = existing validator
  output + scripted manifest checks in the ticket + capture review.
  Idle-0 FAIL (D24) exists; combat keys must not false-FAIL (§12.7).
- Known-bad test: idle crystal file and a blue/purple-tinted shard
  fixture must FAIL; a hand-copied "mirror" must be caught.
- Gates WL1–WL10 (§14) honest PASS/FAIL/NOT RUN; WL2 BLOCKED on
  123-Q1 route, WL9 DEFERRED (paused forms). All NOT RUN 2026-12-28.
- Checklist §15 copied into the ticket, every line answered.

## Evidence
Shard manifest (instance map, anchor keys, mirror provenance),
atlas pitch/occupancy/bytes + measured residency vs 41/113
ceilings, capture set (§11.5), validator output, gate rows,
handoff (129 §2) pinning "ran weapon-layer v0.1.0". Existing baked
per-action shard sheets / prototype code (§0.4) are candidate
material, never cited as conforming layer evidence.

## Failure modes (123 §13 — fix order matters)
- Solid weapon read → widen gaps → narrow trails → cut arc/glow.
- Baked sheet shipped as "layer" → non-conforming; per-shard
  nodes or it is not this layer. Idle crystals → remove from idle,
  keep combat keys. Shard covers face/telegraph → spacing/depth,
  never dim the telegraph. Mirror drift → re-derive by script.
- Stale hand anchors after body redraw → re-issue with body batch.

## Boundaries
Never producible under either §0 side: baked shards/weapons, solid
hilted weapon on the 12-shard route, purple/blue crystals, bigger
body cell for weapon reach, idle orbit presented as conforming.
Art look verdict = Neonyne (PB-D14, no art-QC gate); validator/
director code = independent code QC. No asset push/publish
without explicit Neonyne approval.

## Changelog
- 2026-12-28 — v0.1.0 candidate extracted from 123 (129 §5).
