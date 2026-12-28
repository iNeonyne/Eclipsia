# Systems / audio / UI lane cycle20 — 2026-12-28

Scope: `game/scripts/audio/audio_wiring.gd`, `game/scripts/ui/ui_kit.gd`,
`game/scripts/ui/map_objective_journal_screen.gd`, `game/scripts/dialogue.gd`,
dispatch sites in `game/scripts/main_3d.gd`, new
`game/tests/gdscript/test_systems_cycle20.gd` (+`.uid`), one stale pin in
`test_integrator_cycle2.gd`, this evidence dir. No git/commit/push, no
`workflows/`, no assets, no APK. Moving tree (parallel lanes active).
**Listening / device / playtest: NOT RUN.** Independent code QC owed
(maker lane, never self-QC).

## Verdicts

| Area | Verdict |
|---|---|
| Audio registry dispatch audit | PASS (static/headless) — 82 events, 42 literal-dispatched, rest dynamic or honestly no-flow (below); 0 unknown literals (`logs/audit-dispatch.txt`, `audit_dispatch.py`) |
| Sanctuary menu cues | FIXED — `sanctuary_menu_open/close` were registered but silent (generic `ui_cancel` on close, nothing on open); now dispatched |
| Town repair cue | FIXED — paid `repair_town_object` played the sanctuary-specific `sanctuary_repair_confirm`; now `repair_complete` |
| UiKit cue routing | FIXED — `play_ui_cue` bypassed the registry cooldown domain; now routes via `AudioWiring.emit_ui_event` → main's registry, refusal is final (no direct-play fallback) |
| UI touch (map/journal) | FIXED headless — POCO dp audit seam + catchment/label/tab floors (below); device NOT RUN |
| Quest/dialogue UI | FIXED headless — dialogue font dp floors; deferred choice-focus lambda SCRIPT ERROR on same-frame free fixed |
| Headless suite | TARGETED PASS / FULL INCOMPLETE — new + regression asserts pass (below); full `--aw-dir` timed out at 900 s under parallel load with 0 assert failures / 0 SCRIPT ERROR in the partial log; split-asset `.ctex` load FAILs are a parallel lane's un-imported cycle19 files, not asserts |

## Audio audit detail

`audit_dispatch.py` parses the registry table and every literal
`_dispatch_audio(&"…")` / `play_ui_cue(…, "…")` site in `game/scripts/`:
82 events, 42 literal-dispatched, 0 unknown literals. Non-literal but
routed: enemy archetype + boss verb events via `emit_enemy`/`emit_boss`
(incl. Signature pair), `step_stone/grass/marble/ford` via
SurfaceResponse cue → registry, music/ambience via state/zone maps.
Still registered-but-silent, honestly (no flow exists to emit them;
inventing one would be fake wiring): `repair_start` (no timed repair;
stacking start+complete would double-play), `analysis_complete`,
`shield_block` (no block verb), `telegraph_boss_pool` (boss verb exists,
no pool attack in `attack_params`), `step_wood` + `step_dirt`
(`_surface_tag()` never returns a wood/worn-road tag), legacy
`telegraph_enemy` alias. Listening/mix/phone speaker NOT RUN — cue
identity/levels remain Neonyne-ear owed, candidate only.

Wiring changes: main sets `audio.event_registry` so front-end / pause /
HUD / dialogue-skip UiKit cues share the registry cooldowns main
dispatches in (previously a front-end tap + main confirm could stack
inside 30 ms). No-registry managers (title/tests before audio boots)
keep the direct-cue path; a registry refusal never falls back.

## UI touch detail (POCO profile 2712×1220 @446dpi, per_dp ≈ 1.645)

Map/journal screen was the one screen without the cycle16
`per_dp_override` seam, so its dp floors were un-auditable headless.
Now: seam added; `_layout()` re-floors tab/close height, Close width
and fonts (rows are built in `_ready`, possibly before an override);
empty-places label font floored; `open()/close()` off-tree safe
(`get_tree()` is null off-tree — previously a crash path).
Map canvas: tap catchment was a fixed 56 units claimed "≥48dp" but is
≈34dp at POCO — now `maxf(56, 48·per_dp)`; place/objective labels were
fixed 16 units ≈9.7dp — now floored at 12dp via `label_font_size()`.
Dialogue: `per_dp_override` seam; font floors in `_layout_panel()`
(hint 18u ≈10.9dp → 12dp floor; text/speaker/choice 14dp floor; skip
12dp); choice rows remain 64dp. All asserted in the new test at POCO
density. Device touch, rotations/cutout, mis-tap rate: NOT RUN.

## Quest/dialogue detail

No quest-state changes. Dialogue choice focus: the deferred
`first.grab_focus()` lambda captured the first choice button; freeing
the box in the same frame delivered a null capture and a SCRIPT ERROR
(reproduced in the first cycle20 test run) — now `is_instance_valid`
guarded; rerun has 0 SCRIPT ERROR. Skip guard / Alba reaccept /
story-unlock integrator items from the quest lane report were already
wired in main (verified by grep; not re-claimed here).

## Tests

Baseline (pre-edit): test_audio05_cycle16 3/35, test_quest_dialogue_lane
9/89, test_ui_touch_lane_20261228 205 asserts — all PASS, rc=0
(`logs/base-*.log`).

New `test_systems_cycle20.gd` (5 tests): registry-routed UI cue +
cooldown suppression without fallback + unknown-event refusal;
sanctuary interact → `sanctuary_menu_open`, sanctuary repair keeps
`sanctuary_repair_confirm`, Leave → `sanctuary_menu_close` (not
`ui_cancel`); town repair → `repair_complete` (not sanctuary confirm);
map/journal POCO dp audit (rows/fonts/catchment/labels, all tabs);
dialogue POCO font/choice/skip floors.
Result: **52 passing asserts, 0 assert failures, 0 SCRIPT ERROR**
(`logs/test_systems_cycle20-rerun.log`). Autowork also counts 30
engine `[FAIL]` load lines as failing asserts — all are missing
`.godot/imported/*.ctex` for cycle19 split assets
(`ford_trader_idle_dirhalf*`, `battlefield_brute_attack_dirhalf*`,
`corrupted_remnant_boss_attack_dirhalf*`) placed by a parallel lane
without an import pass; main-scene tests inherit them. Not this
lane's files; an import on a quiet tree clears them. First run
(`logs/test_systems_cycle20.log`) additionally exposed the dialogue
lambda SCRIPT ERROR above, since fixed.

Regression (post-edit, `logs/reg-*.log`): test_audio04_cycle2 7/221,
test_quest_dialogue_lane 9/89, test_ui_touch_lane_20261228 8/205,
test_dialogue_walk_ch1 6/459, test_ui_phone_audio 6/110 — all PASS
rc=0, 0 SCRIPT ERROR. test_ui_cycle16_20261228 6 tests / 73 passing
asserts, 0 assert failures, 0 SCRIPT ERROR (rc=1 from the same 30
split-asset `.ctex` engine FAILs). test_integrator_cycle2 hit a 300 s
timeout under parallel-lane CPU load after 4 tests / 63 passing
asserts, 0 assert failures, 0 SCRIPT ERROR — incomplete, rerun owed;
its town-repair pin was updated to `repair_complete` (cycle20 cue
change) but that assert sits in the unreached audio-routing test, so
it is NOT yet proven by that file (the new cycle20 test proves the
dispatch itself). Full suite (`--aw-dir`, 900 s cap, `logs/full-suite.log`):
**TIMEOUT / incomplete** — rc=124 at 900 s under parallel-lane CPU
load, reached `test_main_integration.gd` (66 script starts), no
summary line. In the partial log: **0 assert failures, 0 SCRIPT
ERROR**; all 31,575 `[FAIL]` engine lines are the split-asset
`.ctex` load errors above. This is not a suite PASS; rerun on a
quiet/imported tree owed (integrator/QC).

## FAIL / NOT RUN / owed

- **NOT RUN:** listening/mix/phone speaker, device touch/FPS/thermal,
  playtest, Neonyne look/ear verdicts, APK.
- Silent-by-design events listed above need real flows (block verb,
  pool attack, wood/dirt surface tags, timed repair, analysis) —
  design/integrator work, not wiring.
- Full-suite result is point-in-time on a moving tree; frozen-tree
  rerun + import owed at integrator/QC pass.
- Independent code QC owed.
