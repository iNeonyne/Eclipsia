# CAST8-01 fix cycle5 — QC F1/F2 + lazybind weakref fragility (maker)

Date: 2026-12-28. Maker lane only; independent QC owed (makers
never self-QC). Source findings: `studio/evidence/qc-cast8-01/`
F1/F2. No git add/commit/push, no `workflows/` or asset edits.
Multi-lane dirty tree: only the files below were touched by
this lane.

## F1 — contact blob iso-aligned (was facing-rotated)

`game/scripts/combat3d/enemy_sprite_layer.gd`: blob rides under
the rotating dummy, so `_align_blob()` counter-rotates it
(`BLOB_YAW_RAD - parent_yaw`, parent yaw from `global_rotation.y`
in-tree, dummy local yaw pre-tree) on `bind()` and every
`update_visual()` (incl. frozen windup/dead states). World yaw
stays the EF7 iso 45 deg like Elyra/NPC blobs; ancestor scale
is uniform (archetype x counter-scale) so radii still grow by
archetype scale. Test `test_contact_blob_iso_aligned_at_every_
facing`: rusher (0.9) + boss (1.9) in the real tree (off-tree
global transforms do not propagate — measured), all 8 sectors:
world yaw error ~0, world basis radii = EnvFit radii x
archetype scale, iso through windup.

## F2 — stationary in-range enemy tracks circling player

`game/scripts/main_3d.gd` `_tick_one_enemy`: when aggroed and
`enemy.can_windup()` (IDLE/CHASE only), face the player every
tick — not only while closing — before the move/grant branches.
New seam `Combat3DRemnantDummy.face_toward()` sets `rotation.y`
+ refreshes sprite sector/blob same tick (main rotates after
`enemy.tick()`, so a bare write lags a frame); near-zero dir
keeps facing. Telegraph snapshot semantics untouched: snapshot
`dir`/`origin` still taken at grant from `to_player`, and
WINDUP/ACTIVE/RECOVERY/STAGGERED never re-face, so facing,
sector and strike freeze on the snapshot (recovery punish
window preserved). Closing movement unchanged.
Test `test_main_stationary_enemy_tracks_circling_player`
(off-tree Main3D tick logic, frontline at 2 m inside
preferred/range, cooldown blocking grant): closing still
moves+faces; stationary sector+facing track all 8 circling
steps with zero movement/no grant; grant sector `attack_w`
agrees with snapshot dir; windup and recovery freeze
facing/sector/strike while the player circles on.

## Lazybind smith weakref order-fragility

`game/tests/gdscript/test_npc_lazybind_cycle4.gd` only (no
production change): `load()` shares the cached smith
SpriteFrames, so bare weakref-null asserts failed whenever
another test/scene still held them (full-suite 2 fails).
Now the test (a) flushes `queue_free`'d holders via two
`process_frame` awaits before binding and before the free
check (test node is off-tree: `Engine.get_main_loop()`), (b)
proves release by exact refcount delta across unbind
(`frames_refs_bound - 1`, measured synchronously, whoever else
holds a ref), and (c) when sole holder remains, still asserts
the weakrefs actually free (frames, then page after its
>=1 ref drop — shared AtlasTexture slots). Production claim
unchanged and still checked whenever checkable; the
held-by-others path prints instead of failing on other
tests' refs.

## Runs (maker-run, headless)

- Targeted `test_cast8_01_enemy_sprite`: exit 0, 15 tests
  (13 + F1 + F2), 457 passing asserts, 0 failing.
- Targeted `test_npc_lazybind_cycle4`: exit 0, 4 tests, 73
  passing, 0 failing; sole-holder weakref-free branch ran.
- Full suite `game/tools/run_blazium.sh autotest`: exit 1,
  560 tests, 39,241 passing, **1 failing** — the 2 lazybind
  smith weakref fails are gone (sole-holder branch ran there
  too; no held-by-others print). The 1 fail is in-flight
  other-lane `test_cast8_04_npc_walk` (untracked test +
  modified `npc_sprite_layer.gd`, untouched here):
  `slow drift faces sector, idles (Expected: idle_e, Got:
  idle_sw)`, reproduced targeted alone (5 tests, 276 passing,
  same 1 fail), so not caused by this lane.

## NOT RUN / owed

Independent QC owed. Look/device/playtest/listening/capture
NOT RUN; no visual PASS claimed. F3–F6 from qc-cast8-01 were
out of scope for this lane and remain open.
