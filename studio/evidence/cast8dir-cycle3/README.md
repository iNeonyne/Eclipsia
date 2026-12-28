# Cast/enemy 8-direction wiring audit — cycle3 (read-only)

Date: 2026-12-28. HEAD `123a049`, cycle-2/Playbook wave uncommitted in
working tree. This lane made **no code/asset/workflow edits and no git
operations**; this file is the only output. Contract read read-only:
`workflows/121-hd2d-sprite-cast-contract.md` (214 lines, staged in index,
gates SC1–SC3 all NOT RUN in its §10) + staged
`tools/studio/sprite_validator.py`. Direction lock applied as given:
HD-2D, 256×384 detailed 2D cast, 8-dir guaranteed / 16 stretch, 12 shards
separate layer, skin hands → robotic damage, navy violation, Pixel
Snapper banned / Unfaker allowed, mobile-only Android, Blazium/GDScript.
No visual/device/playtest verdict is claimed anywhere below.

## Headline

Art is ahead of wiring. Elyra is genuinely wired 8-dir. The 6 detailed
background NPCs are wired sector-8 idle only. Named NPCs still flip a
single front set despite 8-dir sets sitting in `game/assets`. **Enemies
have no sprite wiring at all** — they are 3D capsules rotated
continuously — despite substantial 8-dir enemy atlases in the tree.
Damage-state variants (Elyra D1/D2, enemy ≤50/≤25%, boss phases as
sprites) have **zero runtime selection code** for any tier.

## Inventory (measured this lane: .tres anim names/regions, PNG headers)

Runtime sets in `game/assets/` (all cast cells 256×384 regions unless noted):

| Character / tier | Set(s) in tree | Dirs × states (frames/dir) | Wired? |
|---|---|---|---|
| Elyra | `characters/elyra_ch1/elyra_body_spriteframes.tres` + `elyra_shards_spriteframes.tres` (96 anims each) | 8 × idle4 walk4 run4 dash3 hurt3 talk4 attack_dual4 attack_sword4 attack_scythe4 ultimate6 kneel3 death4 | **Yes** (body+shard layers) |
| Elyra 16-dir legacy | `characters/elyra/elyra_pixellab_spriteframes.tres` (+shards, +plain) 96 anims | 16 names × idle/walk/run/dash/attack/hurt (comment in `elyra.gd:85`: 8-dir art mapped to 16 names) | Only legacy 2D `elyra.gd`, unreferenced by main |
| Elyra 16-dir combat odd | `characters/elyra_hd2d_16dir/combat_cycle5/*_odd_*.tres` 40 anims | 8 odd-sector dirs × attack×3/hurt/ultimate | No (pose logic only, see below) |
| Alba / Nia / Maren (named NPC) | `cast_ch1/<id>_spriteframes.tres` (idle4, talk6, no dirs); `<id>_idle8dir_…` (idle 8×4); `<id>_cast8dir_…` (idle 8×4, talk 8×6; 80 regions) | 8-dir idle+talk exists; **no walk/work/hurt** | **No — flip mode on the no-dir set** |
| 6 detailed NPCs (shrine_keeper, guard_captain, innkeeper, scout_cartographer, smith, messenger_boy) | `npc_detailed_ch1/spriteframes_y368/npc_<id>_spriteframes.tres` (25 anims); `sprites_y368/` 198 PNG = 192×(256×384) + 6×(1024×768 atlases) | idle 8 dirs (single-frame dir PNGs + idle/talk loops), talk front only, **walk only s/se/e/ne/n (5 dirs)**, portrait/portrait_talk | Idle sector8 + talk only; walk never played |
| 5 staged NPCs (millow_repairer, ford_trader, villager_woman/man/child) | none (`path: ""`) | — | Kit 3D body fallback |
| banner_warden, grave_mite, husk_runner, remnant_soldier (enemy) | `cast_ch1/<id>_core8dir_…` 40 anims / 192 regions | **8 × idle4 walk6 attack7 hurt2 death5 = full standard set** | **No** |
| battlefield_brute, pool_acolyte, standard_remnant (enemy) | `cast_ch1/<id>_core8dir_…` 16 anims / 80 regions | 8 × idle4 walk6 only; attack/hurt/death exist only in no-dir `<id>_spriteframes.tres` | **No** |
| corrupted_remnant_boss | core8dir 16 anims (idle/walk 8-dir); `…_phases_spriteframes.tres` 10 anims | phase p2/p3 idle/walk/attack/hurt/death **single-direction only** | **No** |
| Shards | `elyra_ch1/shards/` 12 per-action shard atlases + `crystal_shard_2d.png` 44×88; `elyra_shard_forms.json` 376 frame entries × exactly 12 shards (sampled) | 8-dir baked sheet per action; per-crystal metadata exists | Sheet yes; per-crystal nodes no |

`art/` source inventory (counts only, 41 cast/elyra/enemy/npc/shard dirs,
3,325 PNG): `cast-enemy-ch1` 1,676 PNG (frames 1,614 + atlases 34 +
telegraphs 25; filename census exactly 168 per each of 8 dirs; states
walk444 idle415 attack310 run222 death210 talk162 hurt84),
`npc-detailed-ch1` 432 PNG, `hd2d-elyra-8dir` 206 (incl. `shards/` 12),
`elyra-16dir-candidate` 168 (all 16 dir tokens present, idle/walk only),
`hd2d-cast` 137, `elyra-ch1-final` 115, `elyra-8dir`/`elyra-hd2d-8dir`
58/61 (7 per dir), `elyra-human-damage` 0 PNG (docs only — no D1/D2 art
found there). Source art is not runtime-wired until a `.tres` + code path
references it; most of `art/` has neither.

Validator spot-check (staged `tools/studio/sprite_validator.py`,
read-only): `npc_smith_s/n`, `npc_guard_captain_s` all **FAIL
semi-transparent share >5%** (121 §9.2 / 120 M8) at correct 256×384 cell;
`crystal_shard_2d.png` FAIL cell 44×88 ≠ 64×96 shard tier + no alpha
channel. Full-batch validation NOT RUN.

## Wiring map (file:line, working tree)

### Elyra — the one complete path
- `game/scripts/main_3d.gd:62,297-343` loads controller, sets
  `display_height_m=2.07` (provisional, `:71`), `bind_player`, rejects to
  3D fallback unless `crystal_count()==12`; `attack_pulse` at `:355-357`.
- `game/scripts/hd2d/facing16.gd:18-24,39-97` 16 sectors, screen-space
  projection at yaw 45°, hysteresis 6° (contract §2 wants +5°/8-dir,
  +3°/16 — close, not exact); `name8():103-105` rounds sector/2 to the
  nearest 8-dir row; odd sectors get lean (`:116-123`) + controller
  squash 0.965 (`elyra_hd2d_controller.gd:385-388`).
- `elyra_hd2d_controller.gd:28-41` body+shard `.tres`, 12 actions;
  `:125-155` both layers `BILLBOARD_FIXED_Y`, alpha-scissor discard,
  `sorting_use_aabb_center=false`, feet pivot (128,368) via offset
  176 px, body casts shadow / shards don't; `:292-309` tick derives
  idle/walk/run/dash from speed (run >4.5 m/s), facing from player;
  `:398-421` anim = `<action>_<dir8>`, own clock, phase preserved,
  shard frame clamped to body frame.
- Shard layering vs contract §5: **one coplanar baked sheet** for all 12
  shards + `sorting_offset` tie-break (`:139-144`,
  `env_fit.gd:63` 0.03 m). No behind-body/front-shard split, no
  per-direction anchor table at runtime. `hd2d/shard_metadata.gd`
  (schema/validator, depth_band field `:46`) and
  `hd2d/crystal_field_2d.gd` (per-crystal, `:19` 44×88 texture) exist
  but the controller does not use them (`:6-8` header admits this).
- Pose helpers `hd2d/combat_pose.gd`, `run_dash_pose.gd`,
  `characters/elyra_facing.gd` (duplicate facing logic, art=8/logic=16)
  are pure logic; no evidence main/controller feeds their output.
- Legacy `game/scripts/elyra.gd:80-86,226,360-377` 2D 16-dir
  AnimatedSprite2D path is unreferenced by `main_3d`/scenes (grep: no
  preload) — dead/parallel implementation, same for
  `corrupted_remnant.gd` 2D boss.

### NPCs
- `game/scripts/world/npc_sprite_layer.gd:62-63` SECTOR_DIRS +
  7.5° hysteresis; `:182-204` `sector_for()` screen-relative;
  `:80-102` Alba/Nia/Maren `facing_mode:"flip"` on no-dir sets,
  5 staged ids `path:""`; `:109-145` 6 detailed ids `sector8`, enabled,
  ground_y=368; `:246-279` FIXED_Y billboard, alpha-scissor,
  feet-origin position, contact blob, desynced idle; `:354-390`
  validation requires idle+talk (+all 8 `idle_<dir>` for sector8) and
  256×384 (320-wide exception tolerated) — a partial set falls back
  whole to kit; `:403-419` `_refresh_anim` plays only `idle_<dir>` or
  front-arc (s/se/sw) `talk`; `:465-502` face player ≤6 m else home.
  **Walk anims in the detailed `.tres` are never selected**, and
  `npc_staging.gd` T3 ambient walkers (`:378-408,657`) move kit bodies,
  not sprites — sprite NPCs are stationary.
- Flip mode (`:448-456`) mirrors single front art by screen side —
  directly against contract §2/§3 (missing direction = missing content,
  not fallback) and flips any asymmetry (scarf/parting/weapon hand).

### Enemies / boss
- `game/scripts/combat3d/remnant_dummy.gd:3,124-140` capsule
  MeshInstance3D + crystal-spike dressing (`:144-250`), archetypes
  frontline/rusher/caster/bruiser/boss (`:28-57`, scale 0.9–1.9 of a
  1.8 m capsule, not 256×384 cells / boss 384×512). Facing =
  continuous `rotation.y=atan2(-to.x,-to.z)` (`:558,570`;
  `main_3d.gd:2476,2572`). States IDLE/CHASE/WINDUP/ACTIVE/RECOVERY/
  STAGGERED/DEAD (`:17-18`) change AI/telegraph only — **no sprite,
  no direction selection, no attack/hurt/death anim**; hurt = albedo
  flash (`:393-396`), death/phase = signals (`:14,419-426`, boss
  66/33% thresholds correct) with no visual variant swap.
- No code anywhere references `cast8dir`/`core8dir`/`idle8dir`/
  `_phases_spriteframes` (grep over `game/scripts|scenes|tests`: zero
  hits) — every enemy 8-dir set and the named-NPC 8-dir sets are
  orphaned assets. Archetype↔sprite-id mapping (frontline→? rusher→
  husk_runner? caster→pool_acolyte?) does not exist in code.

### Sorting / anchoring / telegraphs / roofs
- Anchoring: Elyra + NPCs share cell 256×384, feet (128,368),
  `pixel_size = 2.07/384` (`main_3d.gd:88-95`, `npc_sprite_layer.gd:
  166-180` parametric ground_y + re-anchor formula). Contract §1 wants
  cell = 3.0 m at 128 px/m; runtime uses provisional 2.07 m — an open
  A/B, explicitly not locked (`main_3d.gd:94`). Cast_ch1 enemy/named
  atlases are 256×384 regions but their feet baseline is unverified
  (no spec/ground_y exists for them; validator full run NOT RUN).
- Sorting: scissor bodies priority 0 + `sorting_use_aabb_center=false`
  (Elyra/NPC), contact blob −5 (`env_fit.gd:56-59`). But
  `PRIORITY_TELEGRAPH=-10` is **defined and never used**;
  `combat3d/telegraph_decal.gd:42-45` sets transparency +
  `no_depth_test=false` and no render_priority, so the contract §6
  order (ground → shadow → RED telegraph → cast) is emergent from
  depth test, not enforced by band. Enemy capsule/HP bar: HP bar
  `no_depth_test=true` billboard (`remnant_dummy.gd:267-268`) draws
  through roofs/walls.
- Roofs/occlusion: `world/occlusion_fade.gd` exists (group fade,
  `set_occlusion_alpha` hook `:149-159`) but grep shows its only
  caller is `world_systems_selftest.gd:192-213` — **not wired into
  main/town**, so contract §6 roof behaviour is unimplemented at
  runtime. Town geometry occludes cast only by real depth today.

### Damage-state variants
- Elyra D1/D2 (skin hands → robotic): **no art set in runtime tree, no
  selection code** (grep `robotic|damage_variant|set_damage` in
  `game/scripts`: zero). `elyra.gd` crystal integrity (`:72,102,476`)
  is legacy 2D and purely numeric. Hurt = hurt anim + tint flash only.
- Enemies ≤50/≤25% cracked/corruption overlay: none. Boss p2/p3 art
  exists single-dir (above) but unwired; phase signal exists.
- Named/background NPC hurt/flee: no states in any wired set.

## Verdict per tier (honest)

| Tier | 8-dir wiring | States vs 121 §3 | Damage variants | Verdict |
|---|---|---|---|---|
| Elyra | PASS (16-sector logic → 8 rows, hysteresis, phase preserved) | PASS+ (12 actions ≥ contract; walk/run 4f vs 6f proposal) | FAIL (no D1/D2) | **PARTIAL PASS**; 16-dir stretch FAIL (fallback lean/squash only), per-crystal shard depth FAIL, look/sorting capture NOT RUN (SC1) |
| Named NPC (Alba/Nia/Maren) | FAIL (flip, no-dir set; 8-dir set orphaned) | FAIL (idle/talk only, no walk) | n/a–FAIL | **FAIL** |
| Background NPC (6 detailed) | PASS idle sector8 | FAIL (1-frame dir idles vs idle2/walk4; walk 5-dir + unplayed; validator semi-transparency FAIL) | n/a | **PARTIAL / FAIL vs contract** |
| Background NPC (5 staged) | FAIL (no art, kit) | FAIL | n/a | **FAIL** |
| Standard/small enemy | FAIL (capsule, continuous rotation) | Art: 4 ids full, 3 ids idle/walk only; grave_mite cell 256×384 ≠ 192×288 small tier | FAIL | **FAIL** (art PARTIAL) |
| Elite | FAIL (no elite sprite/modifier tell; bruiser = scaled capsule) | FAIL | FAIL | **FAIL** |
| Boss | FAIL (scaled capsule; phase art single-dir orphaned) | FAIL (no 384×512 set, no attack A/B/C) | FAIL (signal only) | **FAIL** |
| Shards (12, separate) | PASS count/separate sheet; FAIL per-crystal anchors/depth bands | — | FAIL (no D2 halo-flicker layer) | **PARTIAL** |
| Sorting/telegraph/roof (§6) | Blob/scissor PASS by construction; telegraph band + roof fade FAIL unwired | — | — | **PARTIAL / FAIL**, capture NOT RUN (SC2/SC3) |

## Gaps, prioritized

1. **P0 Enemy sprite layer does not exist.** Full 8-dir sets for 4 ids
   are orphaned while combat shows capsules. Biggest contract breach;
   also blocks telegraph-pose readability (attack anim held in windup).
2. **P0 Named NPC flip mode** contradicts §2/§3 and wastes landed
   cast8dir sets; walk state missing entirely for named tier.
3. **P0 Damage variants absent end-to-end** (art + selection) for
   Elyra D1/D2 and enemy/boss thresholds — locked canon, zero code.
4. **P1 Detailed-NPC walk**: 5/8 dirs in `.tres`, never played; T3
   ambient movement is kit-only. Semi-transparent edge FAIL vs M8.
5. **P1 Shard depth**: coplanar sheet cannot put shards behind body in
   `n` or clip attack reach per §5; metadata (376×12) ready, unused.
6. **P1 Sorting enforcement**: `PRIORITY_TELEGRAPH` unused; roof fade
   unwired; enemy HP bar no-depth-test. Needs capture proof, not just
   constants.
7. **P2 Scale lock**: 2.07 m provisional vs contract 3.0 m cell;
   cast_ch1 baselines unverified; boss/small cell sizes not honoured
   by existing atlases (all 256×384).
8. **P2 Duplication/dead paths**: `elyra_facing.gd` vs `facing16.gd`,
   legacy 2D `elyra.gd`/`corrupted_remnant.gd`, unused pose helpers,
   hysteresis constants 6°/7.5° vs contract 5°/3°.
9. **P2 16-dir stretch**: candidate art idle/walk only; contract
   forbids partial-16 — correctly not wired, keep gated behind SC1.

## Exact next code tickets (no code written this lane)

- **CAST8-01 (P0) EnemySpriteLayer**: new `game/scripts/combat3d/
  enemy_sprite_layer.gd` mirroring NpcSpriteLayer validation (256×384,
  all 8 dirs per state or whole-fallback to capsule); archetype→id map
  table (frontline/rusher/caster/bruiser/boss → cast_ch1 ids, decision
  recorded); sector8 selection from movement/target facing with 5°
  hysteresis; state→anim idle/walk(chase)/attack(held through
  WINDUP)/hurt/death; hide capsule+dressing on bind; contact blob;
  feet (128,368) shared pixel_size. Acceptance: headless test asserting
  anim name per sector/state for one full-set id (husk_runner) +
  fallback for one partial id (standard_remnant attack missing).
- **CAST8-02 (P0) Named NPC sector8**: point Alba/Nia/Maren SPECS at
  `*_cast8dir_spriteframes.tres`, `facing_mode:"sector8"`, extend
  `_validate_frames`/`_refresh_anim` for `talk_<dir>` (front arc or
  full 8 as art allows); delete flip path or gate it behind explicit
  waiver. Acceptance: sector test + no `flip_h` writes for named ids.
- **CAST8-03 (P0) Damage-state selection**: `set_damage_state(0|1|2)`
  on Elyra controller (anim suffix/layer swap, shard count invariant
  12, driven by HP/integrity thresholds from main) + enemy
  `set_damage_tier` at ≤50/≤25% and boss phase→`_phases` set swap in
  EnemySpriteLayer; art tickets split out (D1/D2 idle/walk/hurt 8-dir;
  enemy overlay sets; boss phases 8-dir). Acceptance: threshold-crossing
  unit test, no anim restart on tier change.
- **CAST8-04 (P1) NPC walk**: complete walk to 8 dirs in detailed
  `.tres` (art) + `play walk_<dir>` while T3 staging moves the sprite
  node (position from `npc_staging` ambient pose), idle on dwell.
  Acceptance: capture/test of one villager loop, feet planted.
- **CAST8-05 (P1) Per-crystal shards**: 12 Sprite3D nodes from
  `shard_metadata.frame_specs()` with depth_band sorting offsets
  (behind/body/front), retire coplanar sheet + `SHARD_SORTING_OFFSET_M`
  tie-break; keep baked sheet as fallback flag. Acceptance: `n`-dir
  capture, 12 countable, metadata validator green on shipped JSON.
- **CAST8-06 (P1) Sorting bands**: apply `PRIORITY_TELEGRAPH` in
  `telegraph_decal.gd`, wire `OcclusionFade` into main/town roof
  groups, depth-test enemy HP bar (or prompt-band priority).
  Acceptance: Briarford capture set (behind house / under roof edge /
  on telegraph) — SC1/SC2 evidence, checker ≠ maker.
- **CAST8-07 (P2) Validator gate in CI/tests**: run staged
  `sprite_validator.py` over cast_ch1 + npc_detailed runtime sets,
  record waivers (semi-transparency, 44×88 shard, boss/small cell);
  fix or waive before CAST8-01 binds those sets.
- **CAST8-08 (P2) Cleanup**: single facing implementation, hysteresis
  constants to contract values, remove/quarantine legacy 2D paths,
  wire or delete pose helpers.

NOT RUN: engine capture, device, playtest, listening, full validator
batch, atlas/overdraw profiling (SC1–SC3 remain NOT RUN).
