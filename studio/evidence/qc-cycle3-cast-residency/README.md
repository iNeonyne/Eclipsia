# QC cycle3 — CAST8-02 + residency-code (independent QC)

Date: 2026-12-28. HEAD `123a049`, makers' work uncommitted in a
moving working tree (other lanes landing in parallel). QC made
none of this code; read-only except this file. No git
add/commit/push/edit. Sources:
`studio/evidence/cast8-02-cycle3/README.md`,
`studio/evidence/residency-code-cycle3/README.md`.

## Verdicts

| Lane | Verdict |
|---|---|
| CAST8-02 named-NPC sector8 wiring | **PASS** (headless logic) |
| Residency per-action-group Elyra loading | **PASS** (held-ref accounting; device NOT RUN) |
| Full autowork suite (QC re-run, current tree) | **PASS** — 530 tests, 38,387 passing asserts, 0 failing, exit 0 |

`game/tools/run_blazium.sh` has no filter argument (`autowork`
hardcodes `--aw-dir=res://tests/gdscript`), so the full suite was
re-run headless; log `/tmp/qc-cycle3-autowork.log` (ephemeral).
Both new files ran inside it: `test_cast8_02_named_npc.gd`
(6 tests) and `test_elyra_residency_cycle3.gd` (4 tests), zero
failing asserts. This supersedes both makers' observed suite
FAILs (24 / 38 failing asserts in save/UI/dialogue areas at
their run times); the tree moved since. Suite log also shows
main-integration bind: alba/nia/maren + all 6 detailed ids
`bound`, 5 no-set ids `kit_fallback:no_detailed_sprite`.

## CAST8-02 — verified

- SPECS: alba/nia/maren point at
  `<id>_cast8dir_spriteframes.tres` with `facing_mode:"sector8"`
  (`game/scripts/world/npc_sprite_layer.gd:88-96`); the 5 no-set
  ids keep `path:""` + `"flip"` (`:97-111`).
- Set shape independently parsed from the three `.tres`: exactly
  16 anims each (`idle_<dir>` 8×4f + `talk_<dir>` 8×6f), no plain
  idle/talk, no walk; 80 AtlasTexture regions each, all
  256×384, on a 2048×3840 atlas. Walk not invented — confirmed.
- `anim_for` (`npc_sprite_layer.gd:220-234`): sector8 + talking
  prefers `talk_<dir>` when present (all 8 sectors, incl.
  `talk_n` facing away — no snap-around); plain-talk-only sets
  talk only in front arc sectors [0,1,7] (s/se/sw), sector idle
  elsewhere; flip returns plain idle/talk. Correct for named,
  detailed, and flip routes. `_refresh_anim` delegates (`:458-463`).
- Validation (`:404-441`): flip still requires plain idle+talk;
  sector8 requires all 8 `idle_<dir>` plus either all 8
  `talk_<dir>` (any `talk_<dir>` present ⇒ all 8 required, plain
  talk does not rescue a partial set, `:412-421`) or plain
  `talk`. Named sets (no plain idle/talk) now validate; partial
  set rejected whole. Frame-0 cell size checked per anim
  (256×384, 320 exception warned) — pre-existing behaviour.
- `_bind_one` initial play via `anim_for(...,0,false)`
  (`:310-313`), desync frame count from that anim; no hardcoded
  `&"idle"` left on the sector8 path.
- Flip fallback untouched: `git diff HEAD` shows no change to
  `_apply_facing`/`_apply_flip`/`tick`/`sector_for`
  (`:502-521`); sector8 branch never writes `flip_h`. Test drives
  Alba through all 8 sector centres via `tick()` asserting
  `idle_<dir>` + `flip_h==false`, talk_sw → talk_n → idle_n.
- Minor, non-blocking: `anim_for` clamps sector for the dir name
  but tests the raw sector against [0,1,7]; all internal callers
  pass 0-7, so no live path is affected. Detailed-route test
  asserts s/se talk but not sw (code list includes 7).

## Residency code — verified

- Sets: resident idle/walk/run/dash/hurt/talk/kneel
  (`game/scripts/hd2d/elyra_hd2d_controller.gd:52-53`), streamed
  attack_dual/sword/scythe + ultimate + death (`:54-56`);
  `build()` adds only resident anims (`:129-137`). The two
  `.tres` are no longer loaded by the controller and are
  unmodified in the tree.
- `ACTION_SPEC` (`:41-50`) independently checked against both
  `.tres`: all 96 anims per layer match frame count/fps/loop
  exactly, no extra anims; all 376 AtlasTexture regions per
  layer match the code's grid (col=frame×256, row=dir8×384,
  dirs s/se/e/ne/n/nw/w/sw). Naming `<action>_<dir8>` unchanged
  (`_add_action_anims` `:230-249`, `_refresh_anim`).
- Aliasing identity (`PAGE_ALIAS` `:62-66`, `page_path`
  `:203-207`): independently md5-verified byte-identical —
  shards talk=idle, body attack_sword=attack_scythe=attack_dual.
  Aliased actions resolve to the same page path, so one texture
  serves each group; `resident_page_count`/`resident_mib_estimate`
  dedupe by `resource_path` (`:351-371`). Maker test re-hashes
  the files, so an art replacement breaking identity fails loud.
- On-demand + threaded paths: `_set_action` →
  `ensure_action_loaded` (`:608`, `:261-273`) sync-loads a
  streamed beat, collecting only its own pending pages first;
  `preload_streamed_group` (`:286-297`) threaded-requests the
  group, polled in `advance()` (`:572`); anims are added only
  when the pending set drains (`_collect_pending` `:300-328`),
  failed pages fall back to the sync path in `ensure_*`.
- Release safety (`:333-347`): refused while a streamed action
  is current or a preload is in flight; otherwise removes all
  streamed anims from both layers and drops page refs. No
  resident action aliases a streamed page, so release cannot
  pull a resident texture. Test covers refuse-while-on-screen,
  release, and death reload after release. Refuse-while-preload
  is code-verified only (no test).
- Pivot/shards unchanged: diff touches only the frames source in
  `_make_layer`; `FEET_PIVOT (128,368)` (`:71`), offset
  `FEET_PIVOT.y - CELL.y*0.5 = 176` (`:194`), `SHARD_COUNT 12`
  (`:73`) untouched. Test asserts offset 176 + crystal_count 12.
- Integrator hook: maker README said preload/release callers in
  main_3d were owed; in the current tree callers exist
  (`game/scripts/main_3d.gd:377-393`, a parallel lane — not
  QC'd here). Boot saving is in the controller regardless.

## MiB arithmetic — verified exactly

Page dims read from the PNGs (all height 3072 = 8×384; width =
frames×256): 4-frame page 1024×3072×4 B = 12.00 MiB, 3-frame
= 9.00 MiB, 6-frame (ultimate) = 18.00 MiB.

- Before: 24 pages = 282.00 MiB ✓
- Resident at build: 7 actions × 2 layers = 150, minus shards
  talk alias 12 → 13 distinct pages, 138.00 MiB ✓ (−144.00)
- All loaded: 282 − alias saving 36 (12+12+12) = 21 distinct
  pages, 246.00 MiB ✓ (−36.00)
- After release: back to 13 pages / 138.00 MiB ✓
- Mip estimate ×4/3: 376 → 184 MiB, −192 est. ✓ arithmetic;
  labelled estimate by the maker, correctly.

These are held-reference decoded-RGBA figures (mips excluded),
not measured VRAM.

## NOT RUN

Device/Android, playtest, listening, engine capture/visual look
(incl. cast8dir authored-dir convention and feet baseline
ground_y=368, figure_px/nameplate heights), combat-entry hitch,
whether dropping refs returns loader-cache/VRAM memory, APK,
G6 (unchanged FAIL per maker; not re-run here). No art verdict
is claimed by this QC.
