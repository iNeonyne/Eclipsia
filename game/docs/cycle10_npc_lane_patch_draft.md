# Cycle10 NPC lane — prompt alignment prep (disjoint)

Playbooks: 47 ambient NPC, 42 interaction (one target, talk
enter 2.4 m / drop 2.9 m hysteresis). Lane files only:
`scripts/world/npc_staging.gd`,
`tests/gdscript/test_npc_cycle10_lane.gd`, this doc + patch.
Main/registry untouched by this lane.

## Patch state (validated 2026-12-28)
- Cycle9 patch is now **already applied** by the integrator:
  `git apply --reverse --check docs/cycle9_npc_lane_main.patch`
  passes exactly against main md5
  `2cbe3ff8a097a9a5ad1ad26758d7f133` (talk-freeze live).
  Do not re-apply it.
- `docs/cycle10_npc_lane_main.patch` is therefore only the
  remaining delta: move `briarford.vendor.maren` prompt from
  (-9.5, -7.5) to Maren's staged body (-4.2, -4.6).
  `git apply --check` passes against registry md5
  `30330abead82c07fd790c5d1953d49cf`. Integrator applies it;
  cycle10 test stays green after (Maren is the only allowed
  misalignment, zero is fine).

## Alignment audit (real positions, graded in test)
`NpcStaging.PROMPT_LINKS` pairs each named body with its
authored prompt; `prompt_alignment(positions)` grades flat gap
(aligned ≤0.75 m, reachable ≤2.6 m prompt radius, else
misaligned) from positions the caller reads from the owning
source — no position copies in the NPC lane.

| Body | Prompt | Gap | Status |
|---|---|---|---|
| Alba (1.8,-6.8) | briarford.door.well_house | 0.0 m | aligned |
| Nia (-3.0,-4.0) | — (meet zone, no talk prompt) | — | no_prompt |
| Maren (-4.2,-4.6) | briarford.vendor.maren (-9.5,-7.5) | 6.0 m | **misaligned → patch** |
| Millow Repairer (-14,10) | sq_second_bowl_millow | 0.0 m | aligned |
| Ford Trader (20.5,2.2) | sq_second_bowl_ford | 0.0 m | aligned |
| 3 villagers | — ambient T3, 42 band 0 | — | no prompt by design |

Correction to cycle9 notes: ford_trader/millow_repairer do have
prompts (main story points, 2.6 m); they lack *registry*
interactables only.

## Prep API for integrator (not wired here)
- `prompt_anchor_pos(id)` — marker point above nameplate,
  live/sidestep aware; ZERO for unknown id (never render).
- `prompt_candidate(focus, positions, current_id)` /
  `prompt_candidate_at(focus, current_id)` — one-target talk
  pick, named cast only, enter/drop hysteresis + 0.3 m
  persistence so Nia/Maren proximity cannot flicker (42 §1/§5).
  Use only if a Talk prompt is added; quest/vendor prompts
  keep their existing owners and gates.

## Open decisions for integrator/level (not fixed here)
- Nia has a body + nameplate but no talk prompt; add one via
  `prompt_candidate_at` + dialogue owner, or keep zone-only.
- Orphan service prompts with no body: `briarford.vendor.
  repairer` (-3.6,-2.6, ~1.5 m from Nia — can read as her
  prompt), `briarford.vendor.market` (3.4,-1.6),
  `briarford.vendor.inn` (4.0,2.8, overlaps villager route
  homes). Stall prompts may be intended; bodies are a level/
  cast decision, none invented here.

## Proof
- `test_npc_cycle10_lane.gd`: 5 tests / 55 asserts PASS
  (links cover named only, real-position audit, status tiers,
  hysteresis/persistence, anchor + live candidate).
- `test_npc_cycle9_lane.gd` regression: 6 tests / 1017
  asserts PASS.
- NOT RUN: device/touch/FPS, Neonyne look verdict, prompt
  in-scene after patch (integrator), bark copy (13 owns).
  Candidate staging bodies, not final art; no art QC.
