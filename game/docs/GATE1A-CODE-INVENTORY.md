# Gate 1A — code scope + placeholder inventory (code-side, 2026-12-28)

Maker log only; independent QC follows. This file inventories what the
CODE contains. It passes no gate: device, listening, fresh-player and
Neonyne verdicts remain NOT RUN, Gate 1A remains 0/2 until QC says
otherwise. Art status is not decided here (strictly-final art: 0, all
candidate, Neonyne look verdict).

## Combat scope reconciliation (G4 / CF-1)

Direction lock for this lane: **3 forms / 9 skills / ultimate** is the
Gate 1A combat scope. That supersedes the audit's CF-1
"Dual-Blades-only slice" wording; the 3 integrated forms are in scope,
not a scope violation. Story unlock order is a separate axis and is
unchanged: Chapter 1 play reaches Dual Blades, Dawnbrand Arc unlocks
at the sanctuary resonance, Sword is Ch.2, Scythe is Ch.4, ultimates
are Ch.8 (`scripts/shard_forms.gd` unlock gates).

Locked combat invariants and where code enforces them:

| Invariant | Enforcement |
|---|---|
| 12 white shards, separate sprites/rig | `ShardForms.SHARD_COUNT`, `Combat3DFormKit.ALLOCATIONS` (sums 12), HD-2D crystal field |
| 3 forms × 3 skills = 9 skills | `ShardForms.FORMS`, `Combat3DFormKit.SKILLS` |
| Ultimate self-damage floor 1 HP, never lethal | `ShardForms.hp_after_ultimate`, `Combat3DPlayerProto.try_ultimate` (refused at 1 HP) |
| Telegraph floor 0.45 s | archetype data + grant-site clamp in `main_3d._tick_one_enemy`, `TelegraphDirector.MIN_WINDUP`, `Combat3DTelegraphDecal.MIN_DURATION` |
| Max 6 enemies aggro / 3 telegraph tokens (major = 2) | `RegionAuthoring.MAX_AGGRO/MAX_TELEGRAPHS`, `main_3d._telegraph_tokens_used`, arena token budget |
| Boss phases 66% / 33% | `Combat3DRemnantDummy.PHASE_THRESHOLDS`, `TelegraphDirector.phase_for` |
| Input buffer 200 ms | `Combat3DInputBuffer.BUFFER_MSEC`, `Elyra.BUFFER_FRAMES` (12 @ 60 Hz) |
| Sanctuary respawn | `scripts/save_game.gd` `SaveGame.respawn_at_sanctuary` + main teleport; unknown/stale sanctuary ids fall back to a known anchor instead of healing in place |
| Save 3 slots | `SaveGame.MAX_SLOTS = 3`, per-slot `.bak` fallback |

Known naming split (inventoried, not hidden): `Combat3DFormKit` skill
ids (`dual_gap_close`, …) are 3D-prototype working labels;
`ShardForms` ids (`dawnbrand_arc`, `twinfall_cross`, …) are the canon
kit ids, and `dawnbrand_arc` is the save-pinned id
(`SaveGame.PINNED_IDS`). Mechanics per slot do not yet match canon
skill behaviour 1:1 in the 3D proto.

## Placeholder / prototype inventory (code-side)

| ID | Placeholder | Where | Replaced by |
|---|---|---|---|
| PH-CODE-01 | Elyra capsule proto body (backup visual if HD-2D fails to bind) | `scripts/combat3d/player_proto.gd` | HD-2D 256×384 detailed 2D cast (candidate, Neonyne verdict) |
| PH-CODE-02 | Enemy capsule protos + crystal dressing, no character models | `scripts/combat3d/remnant_dummy.gd` | detailed 2D cast sprites (candidate) |
| PH-CODE-03 | Code-drawn placeholder body fallbacks | `scripts/elyra.gd`, `scripts/corrupted_remnant.gd` (`_draw_placeholder_body`) | final sprites; do not delete fallbacks first |
| PH-CODE-04 | Code-drawn fallback shrine | `scripts/sanctuary.gd` (`_draw_fallback_shrine`) | candidate shrine sprite/model |
| PH-CODE-05 | Candidate/spec-stub skill behaviours (shield, mark, pull-in, dash-through, burning ground, phantom blades) | `scripts/shard_forms.gd` status fields, `scripts/combat/combat_kit.gd` | per-skill real behaviour + QC |
| PH-CODE-06 | 3D-proto skill working labels + all forms/skills exposed from spawn in main (story unlocks not yet enforced on the 3D path) | `scripts/combat3d/form_kit.gd`, `scripts/main_3d.gd` combat input | canon ids/behaviour + unlock gating on 3D path |
| PH-CODE-07 | Greybox Briarford geometry replaced/hidden where models land | `scripts/world/greybox_briarford.gd`, `main_3d.GREYBOX_REPLACED_PREFIXES` | iso 3D town candidate set |
| PH-CODE-08 | Dormant streamed west ring town (not a second settlement, PH-01) | `scripts/world/region_authoring.gd` `DORMANT_STREAMED_REGIONS` | stays dormant; Briarford is the Ch1 town |
| PH-CODE-09 | Consumable model undecided — data contract only, no placeholder heal ships | `scripts/systems/balance_tables.gd`, `docs/code-systems.md` | Neonyne decision (charges/items/none) |
| PH-CODE-10 | Ch2 dialogue absent (beats wired, sequence_id null, flagged not invented) | `data/dialogue_index.json` | authorised Ch2 dialogue |

## Still FAIL / NOT RUN (not fixable in code/text alone)

- G1/G2/G3/G8/G9-diary/G10: fresh-save human playthrough, open-region
  marker-off proof, every-prop collision walk, touch layout on device,
  uncoached diary — NOT RUN (human/device).
- G4 phone-size telegraph readability, G11/Q-9 drawn=strike at phone
  size: code shape-truth is tested headlessly; phone readability NOT RUN.
- G5 §8 save/sanctuary suite on device, G6 frozen-tree truth rerun +
  30/60/120 FPS equivalence, G7 APK BUILT + install/smoke — NOT RUN.
- G1A-P all items: placeholder-zero, listening, device proof, Q-10/11/12
  device legs, Q-13 lower-tier (BLOCKED), Neonyne POCO verdict — NOT RUN/BLOCKED.
