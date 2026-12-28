# Cycle9 NPC lane — integrator notes (disjoint prep)

Playbooks: 47 ambient NPC (read first), 42 interaction, 13 dialogue.
Lane files only: `scripts/world/npc_staging.gd`,
`tests/gdscript/test_npc_cycle9_lane.gd`. Main untouched.

## Already live without main edit
`main_3d.gd` already builds `NpcStaging`, whose `_process` now:
- T3 villagers (woman/man/child) walk authored POI loops
  (`NpcStaging.ROUTES`, dwell + plaza-facing at POIs, deterministic
  `route_pose(id, t)`, walk bob, contact disc follows).
- Every body sidesteps Elyra inside 1.25 m (max 0.55 m, smoothed);
  named cast (Alba/Nia/Maren/repairer/trader) never wanders.
- Movers logic-LOD-hold when Elyra is >34 m away.

## Integrator applies `cycle9_npc_lane_main.patch`
Verified `git apply --check` clean against main md5
`f374f2c932a101009c0252ead8a1e820` (2026-12-28). It only stores
`npc_staging` and freezes all bodies during dialogue
(`set_talk_freeze("all", …)` on dialogue start/finish).

## Known misalignment for integrator/registry lane (not fixed here)
- Maren body (-4.2, -4.6) vs `briarford.vendor.maren` prompt
  (-9.5, -7.5): ~6.1 m apart — prompt floats away from her body.
- `briarford.vendor.repairer` (-3.6, -2.6) has no Briarford body;
  the repairer body is staged in Millow (-14, 10).
- `ford_trader` body (20.5, 2.2) has no interactable.
Use `npc_staging.npc_world_pos(id)` if prompts should track bodies.

## Not run
Device/touch/FPS, Neonyne look verdict, dialogue-in-scene freeze
(needs patch applied), bark/overheard lines (13 owns copy).
Candidate staging bodies, not final art; no art QC per Neonyne.
