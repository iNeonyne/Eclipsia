# NPC proximity lazy-bind — cycle4 (maker lane)

Date: 2026-12-28. Source: `studio/evidence/residency-cycle3/README.md`
§5(a)3 (NPC proximity lazy-bind, ~−43 MiB est), built on CAST8-02
(`studio/evidence/cast8-02-cycle3/README.md`, sector8 named cast).
**Maker only — independent QC owed; no self-QC verdict claimed.**
No git add/commit/push, no `workflows/`, no asset/`.import` changes.

## What changed (1 code file + 2 test files + this evidence)

### `game/scripts/world/npc_sprite_layer.gd`
- New spec field `residency`: `"always"` (default) or `"lazy"`.
  The 6 detailed/background ids (shrine_keeper, guard_captain,
  innkeeper, scout_cartographer, smith, messenger_boy) are
  `"lazy"`. **Alba/Nia/Maren stay always-resident** (story-critical,
  per task; nothing in residency/cast8 evidence says otherwise) and
  `_unbind_one()` refuses non-lazy ids, so a proximity bug cannot
  drop the named cast. No-set flip ids unchanged.
- Radii: `LAZY_BIND_RADIUS_M = 16.0`, `LAZY_UNBIND_RADIUS_M = 20.0`
  (flat distance, focus → staged ground). 16 m clears the locked
  iso view (ortho 9, 16×9 m screen): the farthest ground point any
  part of a ~1.7 m sprite can show from is ~12.9 m (view corner +
  head over the near edge), so loads happen off-screen; the 4 m
  band is hysteresis (no boundary thrash).
- `bind(staging, h, focus = null)`: always-resident ids bind now;
  lazy ids load only if focus is within bind radius, else report
  `lazy:unbound` with **no pages loaded**. Null focus falls back to
  the existing ElyraProto-sibling seam `_process` uses, so
  `main_3d.gd` needs no change (not touched; other lanes' WIP).
  Integrator may pass spawn pos explicitly to bind near sets at
  boot instead of on the first `_process` tick.
- `update_proximity(focus)` (called by `tick(Vector3)` before
  facing): binds lazy ids within 16 m via the existing atomic
  `_bind_one` (load + validate + kit fallback), releases ids beyond
  20 m: sprite + contact blob freed immediately (not queue_free),
  `sprite_frames` nulled first so frames/page refs drop now, kit
  body and nameplate restored. `_hidden_kits` is now per-id.
  `tick(null)` never changes lazy state (capture/no-player safe).
  A failed lazy bind is session-terminal (recorded, no per-tick
  retry/warning spam); `unbind_all()` resets it and now releases
  through the same path. `_process` no longer early-outs on an
  empty sprite set, so re-approach always rebinds.
- Sector8 untouched: `sector_for`/`anim_for`/`_validate_frames`/
  flip fallback unchanged; rebind goes through the same
  `anim_for` initial play + `_face_home`, and a talking id rebinds
  into its talk anim.
- `residency_report()`: unique underlying pages (AtlasTexture
  counts its atlas once) + decoded RGBA MiB (w·h·4 audit model,
  mip overhead excluded) of the currently bound set.

## Measured page delta (headless, maker-run)

Units as residency-cycle3. **§5(a)3's numbers are stale post-CAST8-02:**
named sets are now one 2048×3840 cast8dir atlas each = 30.00 MiB ×3
= **90.00 MiB always-resident** (was 3.75 each / 11.25 total), and
they are deliberately not lazy. Detailed sets: 34 pages / 13.125 MiB
each, 204 pages / 78.75 MiB total — that whole set is now releasable.

| Focus | Detailed bound | Bound pages | Bound MiB | Released vs all-bound |
|---|---:|---:|---:|---:|
| Far / outside town | 0 | 3 | 90.00 | **−78.75 MiB / −204 pages** |
| Millow repairer post (−14,10) | 2 | 71 | 116.25 | −52.50 |
| Ford trader post (20.5,2.2) | 3 | 105 | 129.38 | −39.38 |
| Alba post (1.8,−6.8) | 5 | 173 | 155.63 | −13.12 |
| Plaza (0,0,2) | 6 | 207 | 168.75 | 0 |

Test-measured line (`logs/01-targeted-autowork.log`):
`LAZYBIND measured: far 90.000 MiB/3 pages -> plaza 168.750 MiB/207
pages (delta +78.750 MiB/+204 pages)`, and back to 3/90.00 after
leaving. Weakref asserts prove the smith SpriteFrames and a frame
page are actually freed on unbind (resource cache is weak —
probe-verified before implementing), not merely unparented.

Honest scope vs the ~−43 estimate: Briarford is compact (all 6
detailed posts within 12.3 m of the plaza), so at any pop-in-safe
radius **in-town residency is unchanged**; the saving is
boot-before-first-approach and everywhere outside town (regions,
later chapters, town edges), where up to the full 78.75 MiB
releases. The estimate's "≤3 detailed co-resident in town" would
need a ~10 m bind radius inside the visible ground extent —
pop-in risk, not taken. Named-cast residency (90 MiB) now dwarfs
the detailed set; making named lazy or splitting their atlases is a
separate decision (story-critical + single-atlas granularity),
flagged for QC/integrator, not done here. Synchronous `load()` on
approach can hitch (34 pages, off-screen by ≥3 m ≈ 0.6 s at
5.2 m/s); threaded load is a follow-up if device profiling shows it.
Device VRAM/FPS/pop-in look: **NOT RUN**.

## Tests

- New `game/tests/gdscript/test_npc_lazybind_cycle4.gd` (4 tests):
  residency specs + radii vs view extent; bind-far defers detailed
  while named bind, `tick(null)` inert; plaza bind-all → hysteresis
  band holds smith/shrine_keeper, releases innkeeper → far releases
  all detailed, named survive, page/MiB delta fully returned,
  weakrefs dead; rebind ×2 anims resolve (`idle_s`, plain `talk`
  front-arc, `flip_h` never set), Alba sector idle intact.
- `test_cast8_02_named_npc.gd`: one expectation updated for the new
  contract — smith is `lazy:unbound` after focus-less `bind()`,
  binds on approach with `idle_s`; all named/sector8 asserts
  unchanged.
- Targeted run (copies of the 2 test files in a temp `--aw-dir`,
  removed after; log `logs/01-targeted-autowork.log`):
  **10 tests, 303 passing asserts, 0 failing, exit 0.** Log head
  shows other lanes' in-flight `EnemySpriteLayer` reload errors
  (remnant_dummy/main_3d WIP) before the run; the 10 tests still
  executed and passed. 34 orphaned objects reported (cast8 test
  queue_frees; not investigated by this lane).
- Full suite (`bash game/tools/run_blazium.sh autowork`):
  **NOT RUN to completion** — hit the runner's 300 s timeout
  (exit 124) stuck in another lane's `test_combat01_telegraph`
  arena error spam (~425 MB log, deleted); it never reached the
  NPC tests. Reported as observed-in-tree, not proven pre-existing.

## Open items for QC / integrator

- Independent code QC owed (maker ≠ checker).
- Integrator: optionally pass spawn focus to `bind()` in main;
  confirm ElyraProto exists at bind time or accept first-tick bind
  of near detailed sets (one frame, off-screen radius).
- Named 90 MiB always-resident is now the NPC residency elephant;
  atlas split / lazy-named needs a story/look decision, not this lane.
- New test file has no `.uid` sidecar (ran without one).
- NOT RUN: device, playtest, listening, visual pop-in capture,
  threaded-load hitch measurement.
