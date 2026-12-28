# Town cycle2 — LEVEL/TOWN + PROP/ENVIRONMENT (2026-12-28)

HEAD `123a049` + this lane's edits + concurrent parallel-lane edits
(tree not frozen; before/after perf deltas outside plaza are not
attributable to this lane). Roles 03 + 06; Playbooks 06, 43, 53,
60, 04 EF6 via `workflows/find_playbook.py "level design town
collision"`. Scope: `game/scripts/world/` (npc_sprite_layer /
occlusion_fade read-only, untouched), `game/scenes/world/` text,
tests, this dir. No `.github`/`workflows/`/`.import` staging, no
asset edits, no commit/push/APK. 3D Elyra stopped (not touched).

## Verdicts

| Gate | Result |
|---|---|
| G3 every-prop collision (Briarford 136 placements) | PASS headless — capsule cast blocked before centre for 135 solid props; 2 gates pass centre by design with both posts blocking; crater (h=0.68) is the one walkable-low depression |
| G3 authored dressing solids | PASS after fix — was FAIL (0 collision); 42 solid placements now boxed |
| G3 region props/buildings no-COL | PASS after fix — fallback guard added (was Briarford-only) |
| Route walk Ch1 no-teleport after dressing collision | PASS headless scripted — `max_step_m=0.397`, PLAYTHROUGH PASS (same caveats as ch1-route evidence: scripted dialogue/boss) |
| EF6 door scale code-side | PASS greybox constants; model-town GLB doors FAIL/pending asset approval (below) |
| Navy reserved colour | PASS in new/changed work — ordinary-cloth navy removed; heraldic banner navy+red cross retained (canon) |
| Occlusion registration + fade restore | PASS after shadow-restore bug fix; 90 occluders |
| Town draw contribution (static, excl. UI) | PASS design tier — plaza total_est=75 ≤120; worst spot 82 |
| Renderer/device FPS, visual look, user verdict | NOT RUN |
| Frozen-tree rerun | NOT RUN (parallel lanes editing) |

## Fixes

1. **AuthoredDressing walk-through props** (`authored_dressing.gd`):
   lamps/banners/crates/markers/signposts/haystacks were visual-only.
   `SOLID_IDS` now adds one shrunk-box `StaticBody3D` per placement
   (pole ids 0.24–0.40 m footprint, bulk ids 0.8×AABB; 42 bodies,
   0 draws). Bush/reeds/grass/flowers/wheat/herb markers stay soft.
2. **RegionModels missing fallback** (`region_models.gd`): tall
   building/prop placements whose GLB ships no COL now get the same
   shrunk-AABB guard Briarford had; ground/veg excluded.
   `fallback_collision` counter added.
3. **Occlusion shadow never restored** (`briarford_models.gd`
   `_set_visuals`): `shadow_off.has(gi)` never matched `[gi, cast]`
   pairs, so repeated fades appended pairs capturing already-OFF
   state and alpha-1 restore left shadows off. Now tracked once.
4. **EF6 constants** (`greybox_briarford.gd`): `FIGURE_H=1.88`,
   `DOOR_H=2.35` (1.25H, was 1.7=0.90H), `AWNING_Y=2.45` (1.30H,
   was 2.0 below head height), `COUNTER_H=0.8` (0.43H, was 0.53H).
5. **Navy violation**: greybox stall awning navy → muted sage
   `C_AWNING`; S market row `var_stall_canopy-navy` → crimson
   variant (placed count unchanged 136; merged groups 295→289
   from duplicate folding). Plaza banner navy field + red cross
   is heraldry canon and stays.

## Audit notes (no code change, with reasons)

- `tools/audit_town_clipping.gd` (out of scope to edit) counts
  ChunkStatic/ChunkShadow merges as placements: its 14
  "no_collision_tall" are chunk meshes, not props — the per-
  placement test above is the G3 proof. Its 18 "sunk" are cottage
  foundations below grade (miny −0.73 at 0.65 scale) and 2 tree
  root flares; 46 overlaps are mostly tree-canopy↔canopy/roof
  AABB interpenetration (orchard rows) + chunk duplicates.
  Canopy clipping is visual-only; moving orchard trees is a
  layout/art call for the user look verdict, not done here.
- Vista fallback box (19×29 m AABB ×0.8 at 58,−20) is a large
  invisible wall east of town; intended walk-through guard for a
  backdrop with no COL, off all routes. Flagged, unchanged.
- Tall dressing poles (lamp 3.13 m, banner 3.94 m) are not
  occlusion-fade registered; thin poles, brief sprite overlap.
  Registering them needs per-instance identity dressing lacks.
- South-edge masses are low in greybox plan; model town relies on
  occlusion fade (90 occluders, h≥2.0) — visual check NOT RUN.

## Draw / residency (town contribution)

Static culled audit (`perf_worst_view`, headless, excl. UI):
plaza main=48 shadow_est=27 total_est=75, tris 79,296 — identical
before/after this lane. Plaza decomposition: BriarfordModels
21 main + 21 shadow, AuthoredDressing 14 main, rest NPC/enemy/
streaming. Worst spot spawn total_est=82 (design ≤120, review
>150, ship-block >300). Renderer leg NOT RUN (headless dummy).
Residency: town/registry textures are small (briarford 4.19 MiB
per perf-2026-12-28 evidence); residency FAIL is character pages,
not town. This lane added 0 draws, 42+ static bodies.

## Pending user approval (asset rescale, EF6)

No asset edited. Model-town doors/awnings/counters are baked in
GLBs placed at 0.65–1.0 scale; code cannot rescale doors alone.
Needed: cottage/inn/alba/shrine + stall GLB door height to
2.16–2.54 m at H=1.88 (1.15–1.35H), awning clearance >2.16 m,
counter 0.75–0.85 m — or lock a lower H first and re-derive.
Also pending: orchard canopy clipping call, vista fallback wall
call, dressing-pole occlusion identity.

## Tests / logs

- New `game/tests/gdscript/test_town_cycle2_lane.gd`: 6 tests /
  25 asserts PASS (`logs/03`). No `.uid` yet (generated on import).
- Regressions PASS: `test_world_models` 5/2450,
  `test_hd2d_envfit_lane` 11/154 (door pin updated to 2.35 m),
  `test_cycle5_integrator` 5/44, `test_authored_placement_lane_b`
  3/37 (`logs/04-*`).
- Route `logs/05`, perf before/after `logs/02`/`06`, clipping
  audit before/after `logs/01`/`07` (logs gitignored, on disk).
- Maker ≠ QC: independent code QC still owed.
