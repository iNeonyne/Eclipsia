---
name: weapon-layer
description: Produce the separate Dual dagger weapon layer for Ch1 Dual + Dawnbrand; NOT for Sword/Scythe/orbit (paused), form choreography (70), or body sprites (121).
version: 0.1.1
status: candidate
date: 2026-12-28
owner: roles/04 + roles/08 · source playbooks: 123 (121 §5, 70, 31, 15 pointers)
---
# Weapon Layer — separate Dual-dagger weapon production

Authority: `../../123-weapon-shard-layer-production.md`. This pack
only sequences it; on conflict 123 wins (70 form/beat, 121
cell/count/layer law, 31 identity, 15 VFX, 41 budgets, 52 cost).
Locks: BOUNDARIES PB-D1–PB-D15; tool status: BOUNDARIES.

## Trigger / inputs
- Trigger: Ch1 weapon layer work is briefed (Dual + Dawnbrand S1
  only, 123 §9) — sheet, anchors, assembly, or handoff.
- **Status gate first (123 §0, read before producing anything):**
  LEDGER D24–D26 / BOUNDARIES PB-D2–D5: idle 0 crystals, no ear/
  chest core, blue spine core back-only (D25), purple scarf kept,
  black cloth gloves/gold trim at the grip, Dual crystal daggers
  white/pale-ice never purple/blue, Sword/Scythe + 12-shard orbit
  paused/spec-ready. Producible:
  separate combat-only dagger layer, nothing baked into body.
  A brief asking orbit/Sword/Scythe art while paused is
  escalated, not executed.
- Inputs: confirmed route + direction set (8) + state matrix
  (§5.3); current body batch (hand anchors §5.4); cleanup route 120.

## Steps (123 §11 intake → handoff)
1. Brief check against §0 status and §9 Ch1 scope; record route.
2. Greybox slots: Ready/Strike markers over body frames; greyscale
   phone-size silhouette/gap/occlusion check (70 §7.1) before any
   crystal drawing is finalised.
3. Sheet: variants + emissive masks + glow per §3 (cell/pivot,
   naming/manifest §3.2), cleanup 120 Track A default, colour
   separation §8 (white/pale-ice crystals, never purple; blue is
   the back spine core, never dagger tint).
4. Anchors: manifest per §5 schema; mirrored directions derived by
   script with provenance, never hand-copied; hand anchors read
   from the current body batch. Depth bands per §6, trails/arcs/
   emissive attachment per §7.
5. In-engine assembly (§2/§6) with real-renderer captures:
   8 directions × Ready/Strike, diagonal collapse, bright plaza +
   night, roof-fade interior, worst frame with RED telegraphs.
   Editor-zoom/beauty captures are not proof.
6. Pack one dagger atlas + record residency actuals (§10); run
   Checks; assemble evidence + handoff (129 §2).

## Checks
```sh
# idle crystal/shard files FAIL by default (D24 idle-0); never --expect-shards 12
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
  WL9 DEFERRED (paused forms). All NOT RUN 2026-12-28.
- Checklist §15 copied into the ticket, every line answered.

## Evidence
Dagger manifest (instance map, anchor keys, mirror provenance),
atlas pitch/occupancy/bytes + measured residency vs D27 guides
(no hard RAM cap; ~512 MiB sprite guide, WARN over guide), capture set
(§11.5), validator output, gate rows,
handoff (129 §2) pinning "ran weapon-layer v0.1.1". Existing baked
per-action shard sheets / prototype code (§0.4) are candidate
material, never cited as conforming layer evidence. 100%-done rule (132 §9):
a candidate is never listed/shown as a finished asset; only 100% finished +
checked + Neonyne look verdict on that exact version counts, and any later
change removes it until re-verdicted. Strictly-final art: 0 (CURRENT cycle
20); Elyra direction approval ≠ candidate verdict, cycle-20 Elyra
look/integration NOT RUN.

## Failure modes (123 §13 — fix order matters)
- Solid weapon read → widen gaps → narrow trails → cut arc/glow.
- Baked sheet shipped as "layer" → non-conforming; per-dagger
  nodes or it is not this layer. Idle crystals → remove from idle,
  keep combat keys. Dagger covers face/telegraph → spacing/depth,
  never dim the telegraph. Mirror drift → re-derive by script.
- Stale hand anchors after body redraw → re-issue with body batch.

## Boundaries
Never producible: baked weapons, solid hilted weapon / paused
12-shard orbit, purple/blue crystals, bigger
body cell for weapon reach, idle orbit presented as conforming.
Art look verdict = Neonyne (PB-D14, no art-QC gate); validator/
director code = independent code QC. No asset push/publish
without explicit Neonyne approval. Pixel Snapper banned (PB-D13).

## Changelog
- 2026-12-28 — v0.1.0 candidate extracted from 123 (129 §5).
- 2026-12-28 — v0.1.1 stale-sync vs BOUNDARIES PB-D1–D15 +
  CURRENT cycle 20 (MC locks, 100%-done rule 132 §9); candidate.
