# Lane 4 — Code carry-over audit (Eclipsia)

Date: 2026-12-30. Method: **static, read-only** inspection of `~/workspace/Eclipsia`
(HEAD `bfa99fc9`, one pre-existing local modification in
`.github/workflows/studio-workflow.yml`, untouched). No code/tests/engine run,
nothing in the repo edited/deleted, no commit/push. Source brief:
`~/workspace/your_files/workflow-rewrite-brief.md` (external static review).
Every claim below is labelled **VERIFIED** (seen in code), **REFUTED/PARTIAL**,
or **UNVERIFIED** (needs a run/device/CI history we did not do).

Context note: the rebuild direction changed during this audit (3D-pixel studio,
old iso locks revoked, story kept). So the carry-over rule used here is:
**port the proven logic + its tests into the one new slice project; do not
spend Slice Proof time fixing dormant legacy in place.** Fixes below are
written as port requirements where the code is carried, and as in-place fixes
only if `game/` remains the slice base.

## Bottom line

The reviewer's core verdict holds up: save/dialogue validation and updater
hash-checking are genuinely strong, and the bottleneck is integration, not
more candidates. But three playtest-blocking bugs are real and precisely
locatable (touch skills, session reset, slot edges), the updater can brick
itself into a broken-patch loop, Android lifecycle is unhandled in gameplay,
and **none of the 759 game tests run in CI**. The repo is two half-games:
`game/` (66,821 GDScript lines, main scene silently skips 3 missing town
scenes and falls back to a proto ground) and `arena-blazium/` (10,755 lines,
of which only `main.gd` + `updater.gd` — 710 lines — are reachable from its
main scene). Total tracked: 335 `.gd` files / 81,567 lines, 1,262 Markdown.

## Verified vs unverified, claim by claim

### 1. Save validation — VERIFIED strong, with slot-edge holes (see §5)
`game/scripts/save_game.gd` (1,313 lines): strict schema version (newer
refused byte-identical, `:195-212`, `:683-686`), SHA-256 payload checksum over
canonical encoding (`:141-186`), type-strict sanitising with clamps and
breadth/depth caps (`:195-422`), one-step migrations (`:623-628`), atomic
write via `.tmp` + read-back verify + `.bak` rotation only if the old primary
validates (`:671-713`), load primary → backup → default with source reported
(`:716-748`), disjoint manual/autosave files per slot (`:750-864`), corrupt
slot classified `corrupt`, never `empty` (`:866-895`). This is the single most
carry-worthy module in the repo. Caveat: checksum is integrity, not
authenticity (anyone can recompute it) — fine for saves, not a security claim.
Rename-over-existing behaviour on Android is **UNVERIFIED** (device NOT RUN).

### 2. Dialogue validation — VERIFIED strong, but never enforced at boot
`game/scripts/dialogue.gd:366-526` `validate_data()`: duplicate/empty IDs,
missing choice/next/start targets, empty text, speaker ledger, choice-set
grammar, fake-choice lint, objective contracts, reachability + cycle checks
(`:527-664`). Loader rejects duplicate sequence/line IDs without overwriting
(`:289-332`) and bad index entries (`:164-189`). **Hole:** `validate_data()`
has no production caller (tests only) and `_ready()` ignores `load_data()`'s
return (`:127-142`), so bad dialogue data degrades silently to
`push_warning("unknown sequence")` at play time (`:692-728`). Carry the
validator; wire it as a CI gate + debug-boot assert, not a release crash.

### 3. Touch skills denied after first use — VERIFIED, root cause found
Exact mechanism, all in `game/`:
- `game/scripts/main_3d.gd:1619-1638` `_refresh_cooldown_hud()` sets each
  skill's HUD state to `locked = cooldown_left > 0 or not unlocked`, with
  `cooldown_ready_fraction < 1` while cooling.
- `game/scripts/ui/mobile_touch_cluster.gd:313-319` denies any press where
  `locked` **or** `cooldown < 1.0` — i.e. a merely-cooling skill reads as
  locked.
- `_refresh_cooldown_hud()` is only called on skill use
  (`main_3d.gd:1855`), form change, flask and load — **never per-frame**
  (`_physics_process` at `:3379` does not call it; `main_3d.gd` has no
  `_process`). So after the first cast the frozen `locked=true, fraction<1`
  state is never refreshed when the cooldown expires: touch skill buttons
  deny forever until some unrelated refresh event. Keyboard bypasses the
  cluster and checks cooldown directly (`:3444-3452`), so keyboard works —
  matching the reviewer's "touch only" symptom.
Fix is small (see P0-2). Note the same frozen-state pattern applies to
ultimate (`:1635-1638`) and flask (`:1614-1616`).

### 4. New Game / Load session reset — VERIFIED incomplete
- Load (`main_3d.gd:1241-1268`) never calls `_reset_systems()`;
  `_apply_loaded_state()` (`:1395-1455`) only `from_dict`s systems **if** the
  save contains them, imports interactable deltas **only if present**
  (`import_deltas` also merges per-id, never clears absent ids —
  `game/scripts/world/interactable_registry.gd:264-275`), and seeds the ledger
  only in the else-branch. Loading an older/partial save over a progressed
  session leaks the previous slot's inventory/progression/doors.
- New Game (`:1271-1296`) resets systems + ledger, but not interactables,
  player cooldowns/buffer/ult state (`game/scripts/combat3d/player_proto.gd:65-73`
  — no reset function exists), enemy/telegraph state, or an active dialogue.
- `_on_front_delete` (`:1299-1310`) deletes files but leaves `current_slot`,
  in-memory `save.state` and `autosave_pending_combat` untouched — a pending
  deferred autosave (`:1038-1042`, flushed in `_physics_process`) can
  resurrect progress into a just-deleted/re-claimed slot.
Already fixed and verified good: damaged-slot load refusal (`:1249-1265`),
no-slot persist writes nothing (`:1025-1028`), autosave never clobbers manual
(`:977-1035`), boss state re-derived from flags on slot switch (`:770-851`).

### 5. Save-slot destroy/resurrect edges — VERIFIED, three residual holes
The S-10 separation itself is sound (disjoint files, newer-valid-wins,
corrupt ≠ empty, overwrite/delete confirm in
`game/scripts/ui/front_end_flow.gd:303-378`). Residual:
1. **Autosave-only corrupt slot reads as Empty.**
   `save_game.gd:879-895` `slot_summary()` derives status from manual
   primary/.bak existence only; if only the autosave file exists and is
   corrupt, status = `empty`, so New Game overwrites it with no confirm.
2. **New Game destroys the autosave before the claim lands.**
   `main_3d.gd:1284-1294` calls `clear_autosave(slot)` *before*
   `_persist(true)`; if the claim write fails, the old manual remains but the
   (possibly newer) autosave is already gone.
3. **Same-second tie + clock trust.** `load_slot_with_autosave`
   (`save_game.gd:850-864`) picks by `saved_at_unix` (1-second granularity,
   tie = autosave). The comment argues same-second = same live state; that
   breaks if the device clock moves backwards between manual and autosave.
   Low severity; a monotonic per-slot sequence number removes the class.

### 6. Updater manifest signing / rollback / hash — VERIFIED: hash yes, signing no, rollback no
Two near-identical 321-line copies: `game/scripts/update/updater.gd` and
`arena-blazium/updater.gd` (diff = class name, base version, manifest URL,
prompt units — and one real divergence: arena pins the download URL to the
GitHub release path at `:133`, `game/` accepts **any** `https://` URL).
Verified good: SHA-256 + size verified at download *and* re-verified every
boot before mount (`:77-86`, `:149-159`, `:215-226`), base-version pinning,
path-traversal rejection on file name, `should_update` is strictly-greater
(no downgrade via manifest, `:145-146`).
Verified bad:
- **No manifest signature.** The hash lives inside the same unsigned
  manifest fetched from the same release; whoever can replace the release
  assets replaces both. Hash = corruption check only.
- **No rollback / boot-proof.** `_on_pack_completed` writes state and
  `_prune_old_packs` deletes every other `.pck` (`:232-254`) *before* the new
  pack has ever booted. If the pack mounts but breaks the main scene, every
  subsequent boot re-mounts it (`:82-86` sets `current_patch_version` before
  the scene loads) with the previous pack already pruned — a self-bricking
  loop whose only exit is a newer patch or reinstall. Reviewer's "brick
  risk" is accurate, though base APK itself is never touched.
- **Non-atomic state:** `write_state` truncates `state.json` in place
  (`:102-109`); a crash mid-write = corrupt state = patch silently ignored
  (safe direction, but no `.bak`).
- **No size cap** (`size > 0` only, `:129`), sha checked for length 64, not
  hex; `int()` coercion accepts float/string versions.
- **Stuck-check:** if `HTTPRequest.request()` returns an error in
  `check_for_update`/`download_pending`, the `_http` node is never freed, so
  the `is_instance_valid(_http)` guard (`:165`) blocks all future checks for
  the session — the reviewer's "Checking… stuck" is plausible by code read;
  exact UI symptom **UNVERIFIED** (no run).
Release scripts (`game/tools/build_update.sh`,
`arena-blazium/tools/build_arena_update.sh`,
`game/tools/build_update_manifest.py`): baseline `base-pack` overwrites the
delta baseline with no refusal; patch number `N` is unvalidated in shell
(used in paths before the Python int check); no APK signing verification
(`apksigner verify`) anywhere; no publish script exists, so
"manifest published last" is manual process — **UNVERIFIED** in practice.

### 7. Android back / pause autosave — VERIFIED absent in gameplay
No `NOTIFICATION_WM_GO_BACK_REQUEST`, `NOTIFICATION_APPLICATION_PAUSED` or
`auto_accept_quit` handling anywhere in `game/` or `arena-blazium/`
production code. Back/`ui_cancel` is handled only inside screens that are
already open (front-end, pause, map, service —
`game/scripts/ui/front_end_flow.gd:193-232` etc.); in gameplay, Android Back
falls through to the engine default (quit) with no autosave, and
pause/focus-out only releases touch buttons
(`mobile_touch_cluster.gd:278-284`). Also verified: `permissions/vibrate=false`
in both export presets while `main_3d.gd:1578-1580` calls
`Input.vibrate_handheld` (haptics silently dead), and
`package/show_as_launcher_app=false` in both presets. Version string is
duplicated in ≥4 places per project (`project.godot`, `export_presets.cfg`,
updater `BASE_VERSION`, build script filenames/flags) — drift = updater
rejects its own patches. Fall recovery: **UNVERIFIED** (no code found either
way in main; not chased further).

### 8. Performance / sync loads — PARTIAL
Verified: 78 `load(`/`preload(` sites in `game/scripts` (non-test) vs 16
threaded-load mentions; first-use synchronous loads for audio cues
(`game/scripts/audio/audio_wiring.gd:661-683`, cached after) and dialogue
portraits (`dialogue.gd:272-288`, cached after); `game/` main loads world
scenes synchronously in `_ready` (`main_3d.gd:512-605`). Arena has 59 sync
load sites and zero threaded. **Refuted as stated:** "per-frame layout" —
the touch cluster layouts on resize/joystick events, not per frame, and has
no `_process`. **UNVERIFIED:** ">600 s cold import", frame times, GLB load
cost on POCO — no run/device data in this audit; do not quote the 600 s
figure until measured. Five overlapping streaming layers verified:
`streaming_coordinator.gd`, `world/chunk_streaming.gd`,
`world/model_streaming.gd`, `world/resource_streaming.gd`,
`world/cast_residency.gd` (+adapter) ≈ 2,018 lines.

### 9. Dormant legacy code — VERIFIED, worse in arena than claimed
Static reachability BFS from each project's main scene + autoload, following
`res://` paths and `class_name` references (dynamic string-built paths can
hide edges, so treat as ±, not exact):
- `game/`: 101 production `.gd` / 40,725 lines; reachable 83 / 36,035;
  **dormant 18 files / 4,690 lines** (largest: `combat/combat_vfx.gd` 1,042,
  `ui/dialogue_trigger_registry.gd` 473, `vfx/cainos_crystal_vfx_2d.gd` 426,
  `ui/cainos_hud_candidate.gd` 353). Reviewer's "~9.5k dormant in game/" is
  **not reproduced** by reachability — but "reachable" includes Ch2–12
  greybox, HD-2D controller and all five streaming layers, which are legacy
  for the new direction even though wired. Dormant-by-reachability ≠
  carry-worthy.
- `arena-blazium/`: 33 production `.gd` / 8,226 lines; reachable **2 files /
  710 lines** (`main.gd`, `updater.gd`); **dormant 31 files / 7,516 lines** —
  every candidate (`iso_candidate`, `combat_candidate`,
  `combat_iso_candidate`, `weather_candidate`, `maps/story_world.gd`,
  `maps/briarford_cainos_proof.gd`) is unintegrated, confirming "iso
  candidates not integrated into arena main" exactly.
- `game/` main references three scenes that **do not exist**:
  `scenes/greybox_briarford.tscn`, `scenes/world/briarford_models.tscn`,
  `scenes/world/west_route_3d.tscn` (`main_3d.gd:54-56`); `_instance_scene`
  warns and skips (`:592-605`) and `_proto_ground()` spawns the empty plain.
  Reviewer claim verified verbatim. Missing-content-as-fallback is a pattern,
  not an accident (HD-2D fallback, portrait fallback, vista fallback).
- Duplication verified: 2 updaters, 2 `status_effects.gd`, 2
  `touch_controls.gd`, 2 sprite validators (`game/tools/` +
  `tools/studio/`), 5 streaming layers (above).

### 10. Global classes — VERIFIED, close to claim
113 `class_name` declarations repo-wide (96 in `game/`, 12 arena, 4 `art/`,
1 `studio/`); reviewer said 97 — that matches `game/` alone within counting
method. Exactly one duplicate name, `NpcSpriteLayer`
(`game/scripts/world/npc_sprite_layer.gd` vs
`art/npc-integration-prep/npc_sprite_layer.gd`) — different projects, so no
clash today; it becomes one the moment code is merged into one project.
96 globals in one project is the real cost: any file can reference any
system, which is how the session-reset leaks in §4 stay invisible.

### 11. Tests / CI absence — VERIFIED
- `game/tests/gdscript/`: **116 test files, exactly 759 `func test_*`** —
  reviewer's number is exact. Arena: 17 test files but only 6 `test_*`
  functions (rest are `shot_*` screenshot scripts). 3 more `*_test.gd` under
  `game/scenes/ui/`. All extend `AutoworkTest` (Blazium-native, GUT-like);
  `game/.autoworkconfig.json` points at `res://tests/gdscript`.
- **CI runs none of them.** The only workflow,
  `.github/workflows/studio-workflow.yml`, triggers only on
  studio/docs/skills paths, sparse-checks-out only those paths, and runs
  studio Python validation. No Blazium, no game tests, no export check. It is
  also locally modified and (per studio history) excluded from uploads for
  token-scope reasons — whether it exists/runs on GitHub at all is
  **UNVERIFIED** from here.
- **Pillow:** `tools/studio/tests/test_sprite_validator.py:19` imports PIL at
  module top; the workflow installs no Pillow (`setup-python` only), so that
  discover step should fail on a clean runner — actual CI history
  **UNVERIFIED**. `game/tools/` validators/tests also need Pillow
  (`sprite_validator.py:121`, `asset_validator.py:33`).
- Test hygiene spot-check: 34 of 116 game test files read source text
  (`get_file_as_string`/`.contains(` on `.gd`), i.e. source-grep tests exist
  at meaningful scale; several tests encode "pending XOR applied" states
  (e.g. `test_gameplay_cycle7_lane.gd`) that pass in both worlds. Whether the
  759 currently pass is **UNVERIFIED** — not run in this audit.

## Prioritized fix list for Slice Proof

Order = do in this sequence. Severity: S0 blocks playtest/trust, S1 blocks
slice quality, S2 hardening. Effort: S ≈ hours, M ≈ 1–2 days, L ≈ week+.

| # | Fix | Files | Sev | Effort |
|---|-----|-------|-----|--------|
| P0-1 | **One project is the game.** Slice lives in one Blazium project; `game/`+`arena-blazium/` become reference. Port, don't merge: save, dialogue validator, touch cluster, updater (one copy). Missing-scene fallback (`_instance_scene` warn-and-skip) is banned in slice code — missing required content fails loud in debug, blocks export in CI. | new slice project; reference `game/scripts/{save_game,dialogue}.gd`, `game/scripts/ui/mobile_touch_cluster.gd` | S0 | M (decision) + L (port) |
| P0-2 | **Touch skill state refresh.** Separate `locked` (story) from `cooling`; refresh cooldown HUD every physics tick while any cooldown > 0 (or on expiry edge); cluster denies only on locked, shows sweep on cooling. Acceptance: cast skill by touch, wait out cooldown, cast again by touch; same for ult/flask. Add Autowork test driving press→cooldown→expiry→press. | `game/scripts/main_3d.gd:1619-1638,3379`, `game/scripts/ui/mobile_touch_cluster.gd:241-246,313-319`, `game/scenes/ui/mobile_hud.gd:252-254` | S0 | S |
| P0-3 | **Session reset contract.** One `reset_session(state)` used by New Game, Load and Delete: fresh systems, ledger, interactables (clear-then-import), player cooldowns/buffer/ult, enemies/telegraphs, dialogue closed, pending autosave cleared, `current_slot` set/cleared explicitly. Load = reset then apply. Acceptance: progress slot A → load partial/old slot B → no A residue (inventory, doors, cooldowns); delete current slot → no autosave resurrection. | `game/scripts/main_3d.gd:1241-1310,1337-1455`, `game/scripts/combat3d/player_proto.gd` (add `reset()`), `game/scripts/world/interactable_registry.gd:264-275` | S0 | M |
| P0-4 | **Slot edges.** (a) `slot_summary` counts autosave files for corrupt detection; (b) New Game writes manual claim first, clears autosave only after claim lands (or renames autosave to `.bak` until claim verified); (c) add monotonic `save_seq` per slot, merge by seq not wall clock. Acceptance: autosave-only corrupt slot shows Damaged + confirm; failed claim leaves both old files intact. | `game/scripts/save_game.gd:850-895`, `game/scripts/main_3d.gd:1271-1296` | S0 | S–M |
| P0-5 | **Updater rollback before any new patch ships.** Keep previous pack + previous state; boot-success marker written after main scene ready; if marker absent on next boot, roll back to previous pack (or base) and quarantine the bad one. Prune only after a successful boot on the new pack. Atomic `state.json` via tmp+rename with `.bak`. One updater copy; pin URL host in both; size cap (e.g. 64 MB) + hex sha check; free `_http` on request error. | `arena-blazium/updater.gd` (keep) / `game/scripts/update/updater.gd` (delete copy), `:55-109,145-159,164-254` | S0 | M |
| P0-6 | **Android lifecycle.** `NOTIFICATION_WM_GO_BACK_REQUEST`: close top screen → else open pause (never instant-quit in gameplay); `NOTIFICATION_APPLICATION_PAUSED`/focus-out: autosave (respecting combat-defer rule) + release touches. Fix `permissions/vibrate=true` or remove haptics calls; decide `show_as_launcher_app`. Single-source version: generate updater `BASE_VERSION` + preset `version/name` from `project.godot` in build script, fail on mismatch. Device-verify on POCO (currently NOT RUN). | slice `main`, both `export_presets.cfg`, `game/tools/build_update.sh` | S0 | S–M |
| P1-1 | **Manifest signing** (after rollback): Ed25519/minisign-style detached signature over manifest, public key pinned in APK; updater refuses unsigned/bad-signature manifests. Until then, treat GitHub release write-access as code-signing-equivalent and say so. Release script: refuse baseline overwrite, validate patch N numeric+monotonic vs published manifest, `apksigner verify`, publish pack first, manifest last. | `game/tools/build_update_manifest.py`, `game/tools/build_update.sh`, `arena-blazium/tools/build_arena_update.sh`, updater `parse_manifest` | S1 | M |
| P1-2 | **Dialogue/save validation as gates.** `validate_data()` + save-corpus tests run in CI; debug boot asserts dialogue ok. No silent unknown-sequence in slice. | `game/scripts/dialogue.gd:127-145,366-526` | S1 | S |
| P1-3 | **Export exclusion** (see CI plan): arena preset currently excludes only `*.md,*tests/*,*maps/*,*tools/*`, so all `*_candidate/` + `local_assets/` ship; `game/` preset excludes tests/tools/docs but ships dormant scripts incl. `cainos_hud_candidate.gd`. Slice preset: allowlist mindset + CI PCK listing check. | `arena-blazium/export_presets.cfg`, `game/export_presets.cfg` | S1 | S |
| P1-4 | **Perf budget, measured not claimed.** Preload/threaded-load slice-critical audio/portraits/models behind a loading gate with a ms budget; log first-use sync loads in debug. Measure cold import + POCO frame time before quoting any number. Pick ONE streaming approach for the slice; other four layers stay parked. | `game/scripts/audio/audio_wiring.gd:661-683`, `game/scripts/dialogue.gd:272-288`, streaming files §8 | S1 | M |
| P2-1 | **De-duplicate + de-globalise on port:** one `status_effects`, one touch implementation, validators merged; new slice code uses preloads/typed refs, `class_name` only for true shared types (target < 25). Rename `NpcSpriteLayer` duplicate before any merge. | repo-wide | S2 | M (during port) |
| P2-2 | **Tool safety:** replace `eval()` in `game/tools/residency_audit.py:323` with `ast.literal_eval`/regex int parse; dedupe tool (`game/tools/dedupe_atlas.py:159-162`) hash-only delete → quarantine dir + manifest, never unlink in place. | `game/tools/` | S2 | S |
| P2-3 | **Test hygiene:** rename cycle/lane tests by system as they are ported; delete or rewrite source-grep tests (34 files) into behaviour tests; ban "pending XOR applied" pass states in slice suite. | `game/tests/gdscript/` | S2 | M (ongoing) |

Explicitly **not** Slice Proof work: fixing dormant arena candidates,
Ch2–12 greybox, HD-2D controller, or the other four streaming layers.
They stay as reference/history; porting any of them needs its own ticket.

## CI plan

Goal: every push proves (1) slice logic tests pass headless, (2) Python
validators pass with their real dependency, (3) the export contains only
intended content. Current state proves none of these (§11).

1. **Headless Blazium tests.** Autowork is engine-native; documented invoke
   (from `studio/skills/blazium-autowork/SKILL.md`):
   `blazium --headless --path <slice> --aw-dir=res://tests/gdscript`
   with exit code = failure count; results in `user://autowork_results.json`
   (upload as artifact). **Blocker to solve first:** getting a pinned
   Blazium 0.9.149 binary into CI — no official GitHub Action was verified in
   this audit. Options in order: (a) vendor the exact binary as a release
   asset of this repo with SHA-256 pin, download+verify in CI; (b)
   self-hosted runner on the studio machine; (c) container image built once
   and pinned by digest. Do not float on "latest". Cache `.godot/imported`
   keyed on asset hashes to keep runs short; measure cold import in CI once
   and record the real number (replaces the unverified 600 s claim).
   Scope: run the slice suite on every push; run legacy `game/tests`
   (759) nightly/manually until ported, so regressions in carried modules
   are visible without blocking slice work. Isolate save tests with
   `ECLIPSIA_SAVE_SLOT_PREFIX` (already supported, `save_game.gd:753-765`)
   and a temp `user://` per job.
2. **Pillow dependency.** Add `pip install Pillow==<pin>` (or a
   `requirements-ci.txt`) before any validator step; run
   `python -m unittest discover -s tools/studio/tests` and
   `game/tools/tests` only after install. Add a smoke `python -c "import PIL"`
   so a missing dep fails as itself, not as 40 test errors. Longer term,
   merge the two sprite validators into one.
3. **Export exclusion check.** CI exports the slice PCK headless
   (`--export-pack`), lists contents (`blazium --headless --path <slice>
   --export-pack` + PCK listing tool, or unzip-style listing of the pack),
   and fails if any path matches the denylist: `*_candidate/`, `tests/`,
   `tools/`, `*.md`, `local_assets/`, `archive/`, raw store art, `.qc/`.
   Also fail if required slice scenes are missing from the pack (the
   §9 missing-town class of bug becomes a CI failure, not a proto ground).
   Print pack size + top-20 largest entries as an artifact for budget drift.
4. **Workflow plumbing.** New workflow file needs the `workflow` token scope
   that previously blocked uploads — resolve that first, or the CI plan is
   paper. Trigger on push/PR touching slice + tools paths (not docs-only
   sparse checkout). Keep the existing studio-validation job, but fix its
   Pillow step (item 2) and confirm it actually runs on GitHub.
5. **Release job (manual dispatch only):** build APK + base pack + patch,
   `apksigner verify`, version-consistency check (P0-6), manifest generated
   and signed (P1-1), artifacts uploaded; publishing stays a human-approved
   step, manifest last. No auto-publish.

## Carry / park / drop

- **Carry (port + tests):** `save_game.gd` (with P0-4), dialogue data model +
  `validate_data()` (P1-2), `mobile_touch_cluster.gd` (P0-2), one updater
  (P0-5/P1-1), telegraph fairness logic (not audited in depth here —
  reviewer claim accepted as UNVERIFIED by this lane), front-end slot flow.
- **Park as reference:** all arena candidates, HD-2D, Ch2–12 greybox,
  four of five streaming layers, `game/` main_3d as a whole (3,525-line
  integrator is the coupling problem, not the solution).
- **Drop from exports (not from history):** candidate dirs, tests, tools,
  docs, local assets — enforced by CI item 3, not by deleting files.

## Unverified list (needs runs, not more reading)

759-test pass/fail status; CI actually running on GitHub; Pillow CI failure
in practice; cold-import time; POCO frame/touch/thermal; Android
rename-over-existing + back-button behaviour on device; updater stuck-UI
symptom; fall recovery; telegraph fairness quality; manifest-last publish
practice. Each becomes verified only by the CI plan above + one POCO session.
