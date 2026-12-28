# Integrator prep audit — cycle 8 (read-only, nothing staged)

Snapshot: 2026-12-28T11:32Z, before this README was written (410 dirty entries).
This README itself is one additional untracked `studio/**/*.md` file; if the
integrator stages class A after this audit, A becomes 151 including this file.
No `git add`/`commit`/`push` was run; staged count at audit time: 0.

## HEAD / origin

- Local HEAD: `6dff073a0a612b55d4e4bc957342e6c9b0c0ee6a` (branch `main`)
- `git ls-remote origin refs/heads/main`: `6dff073a0a612b55d4e4bc957342e6c9b0c0ee6a`
- Verdict: **MATCH** — no divergence.

## Classification counts (410 total: 244 modified tracked, 166 untracked)

| Class | Count | Breakdown |
|---|---:|---|
| (a) safe to stage | 150 | game/**/*.gd 72; studio/**/*.md 55; evidence logs (.txt/.json under studio/evidence) 19; game/tools/**/*.py/.sh 4 (69 modified, 81 untracked) |
| (b) exclude | 239 | workflows/ 169; *.import 63; tools/studio/ 5; .github/ 1; APK idsig 1 |
| review / unclassified | 21 | *.gd.uid 18; AGENTS.md 1; evidence .py 2 |
| .tres (separate) | 0 | no dirty .tres |
| asset binaries | 0 | no dirty png/jpg/glb/gltf/blend/fbx/wav/ogg/mp3; only .import sidecars |
| APK / downloads | 0 / 0 | only `studio/evidence/apk-cycle3/Eclipsia-debug.apk.idsig` (in b) |

Class (a) total working-tree size: 2,397,585 bytes; no binary files among
tracked class-(a) diffs.

## Secrets scan (class a)

- Exported tracked class-(a) diff (69 files, 404,361 bytes) to
  `/tmp/integrator-A-tracked.diff` and copied all 150 class-(a) working files
  plus that diff to `/tmp/integrator-A-scan/`.
- gitleaks 8.30.1 (`~/workspace/tools/gitleaks/gitleaks dir /tmp/integrator-A-scan --redact`):
  scanned ~2.80 MB, **no leaks found** (report `[]`).
- Manual pattern grep over class (a): private keys 0, GitHub tokens 0,
  AWS keys 0, bearer tokens 0, password/secret/api-key assignments 0.

## Risky / flagged (integrator decision)

1. **18 `*.gd.uid` (review, below)** — outside strict class (a) but text
   `uid://…` sidecars pairing with new `.gd` files; staging the `.gd` files
   without them risks UID regeneration/churn. Low risk, needs explicit OK.
2. **`AGENTS.md` (modified, review)** — root doc, in neither (a) nor (b) as
   specified; 5 insertions / 5 deletions. Needs explicit OK.
3. **2 evidence `.py` (review)** — `studio/evidence/character-cycle2/audit_character_sprites.py`,
   `studio/evidence/residency-cycle3/measure_residency.py`; text code but not
   README/logs as specified.
4. **63 excluded `*.import`** — several pair with already-tracked PNGs (e.g.
   `game/assets/characters/cast_ch1/*_cast8dir_atlas.png` is tracked, its
   `.import` is not). Excluded per instruction; Godot will regenerate, but
   import settings may differ from the author's machine.
5. **Large evidence logs in (a)**: `studio/evidence/residency-code-cycle3/logs/01-autowork.txt`
   (220,746 B) and `studio/evidence/residency-hook-cycle3/logs/01-autowork.txt`
   (217,446 B).
6. **`studio/evidence/release-cycle2/logs/00-env.txt` in (a)** contains 2
   absolute local paths (`/home/hatch/workspace/tools/...`); no secrets found.
   Also in (a): two gitleaks JSON logs, `export-preset-exclude-proposal.diff.txt`,
   and status/sha256 txt logs — all text, scanned clean.
7. Class-(a) code contains 482 references to asset filenames
   (png/glb/wav/ogg etc.) but **no asset binaries are dirty**; references are
   to already-tracked or excluded-import assets.
8. `workflows/` still has 169 modified files after the 6dff073 playbook wave
   (presumably the next wave); excluded here regardless.
9. `.github/workflows/studio-workflow.yml` modified — excluded (known
   OAuth-scope push blocker).

## (a) Exact staging path list (150; + this README = 151)

- `M` `game/scenes/ui/mobile_hud.gd`
- `M` `game/scenes/ui/ui_test.gd`
- `M` `game/scenes/world/briarford_models.gd`
- `M` `game/scripts/audio/audio_event_registry.gd`
- `M` `game/scripts/audio/audio_wiring.gd`
- `M` `game/scripts/combat/telegraph_director.gd`
- `M` `game/scripts/combat3d/arena.gd`
- `M` `game/scripts/combat3d/form_kit.gd`
- `M` `game/scripts/combat3d/player_proto.gd`
- `M` `game/scripts/combat3d/remnant_dummy.gd`
- `M` `game/scripts/combat3d/telegraph_decal.gd`
- `M` `game/scripts/dialogue.gd`
- `M` `game/scripts/hd2d/crystal_field_2d.gd`
- `M` `game/scripts/hd2d/elyra_hd2d_controller.gd`
- `M` `game/scripts/hd2d/env_fit.gd`
- `M` `game/scripts/hud.gd`
- `M` `game/scripts/main_3d.gd`
- `M` `game/scripts/quest_second_bowl.gd`
- `M` `game/scripts/save_game.gd`
- `M` `game/scripts/streaming_coordinator.gd`
- `M` `game/scripts/systems/balance_tables.gd`
- `M` `game/scripts/systems/recovery.gd`
- `M` `game/scripts/telegraph_manager.gd`
- `M` `game/scripts/touch_controls.gd`
- `M` `game/scripts/ui/compact_hud.gd`
- `M` `game/scripts/ui/dialogue_choice_polish.gd`
- `M` `game/scripts/ui/front_end_flow.gd`
- `M` `game/scripts/ui/map_objective_journal_screen.gd`
- `M` `game/scripts/ui/mobile_touch_cluster.gd`
- `M` `game/scripts/ui/pause_settings_panel.gd`
- `M` `game/scripts/ui/service_screen.gd`
- `M` `game/scripts/ui/ui_kit.gd`
- `M` `game/scripts/vfx/telegraph_marker_3d.gd`
- `M` `game/scripts/world/authored_dressing.gd`
- `M` `game/scripts/world/greybox_briarford.gd`
- `M` `game/scripts/world/npc_sprite_layer.gd`
- `M` `game/scripts/world/npc_staging.gd`
- `M` `game/scripts/world/region_models.gd`
- `M` `game/tests/gdscript/test_audio01_wiring.gd`
- `M` `game/tests/gdscript/test_audio02_emitters.gd`
- `M` `game/tests/gdscript/test_combat01_telegraph.gd`
- `M` `game/tests/gdscript/test_combat_enemy_lane.gd`
- `M` `game/tests/gdscript/test_cycle4_integrator.gd`
- `M` `game/tests/gdscript/test_dialogue_walk_ch1.gd`
- `M` `game/tests/gdscript/test_hd2d_envfit_lane.gd`
- `M` `game/tests/gdscript/test_integrator_wiring_20261228.gd`
- `M` `game/tests/gdscript/test_npc_cycle9_lane.gd`
- `M` `game/tests/gdscript/test_save_corpus.gd`
- `M` `game/tests/gdscript/test_save_game.gd`
- `M` `game/tests/gdscript/test_ui_touch_lane_20261228.gd`
- `M` `game/tools/combat_balance_playthrough.gd`
- `M` `game/tools/proof_ladder.sh`
- `M` `game/tools/run_blazium.sh`
- `M` `studio/00-CHARTER.md`
- `M` `studio/01-ORG-AND-LEADS.md`
- `M` `studio/02-OPERATING-LOOP.md`
- `M` `studio/03-ROADMAP-P0-P1.md`
- `M` `studio/04-GATES-AND-QC.md`
- `M` `studio/05-TICKET-SYSTEM.md`
- `M` `studio/06-VERTICAL-SLICE-PREP.md`
- `M` `studio/CHANGELOG.md`
- `M` `studio/CREATIVE-DIRECTION-VISUAL-AUDIO-NARRATIVE.md`
- `M` `studio/CURRENT.md`
- `M` `studio/GATE-MAP.md`
- `M` `studio/LEDGER.md`
- `M` `studio/MODELS-WHOLE-GAME.md`
- `M` `studio/README.md`
- `M` `studio/STATUS.md`
- `M` `studio/tickets/P0-P1-TICKETS.md`
- `??` `game/scripts/combat3d/enemy_sprite_layer.gd`
- `??` `game/scripts/hd2d/damage_variant.gd`
- `??` `game/scripts/hd2d/per_crystal_shard_layer.gd`
- `??` `game/scripts/hd2d/shard_metadata.gd`
- `??` `game/tests/gdscript/test_audio04_cycle2.gd`
- `??` `game/tests/gdscript/test_cast8_01_enemy_sprite.gd`
- `??` `game/tests/gdscript/test_cast8_02_named_npc.gd`
- `??` `game/tests/gdscript/test_cast8_03_damage_variant.gd`
- `??` `game/tests/gdscript/test_cast8_04_npc_walk.gd`
- `??` `game/tests/gdscript/test_cast8_05_per_crystal_shards.gd`
- `??` `game/tests/gdscript/test_cast8_06_sorting.gd`
- `??` `game/tests/gdscript/test_cast8_08_facing_cleanup.gd`
- `??` `game/tests/gdscript/test_combat_cycle2_lead.gd`
- `??` `game/tests/gdscript/test_elyra_residency_cycle3.gd`
- `??` `game/tests/gdscript/test_hd2d_character_cycle2.gd`
- `??` `game/tests/gdscript/test_integrator_cycle2.gd`
- `??` `game/tests/gdscript/test_npc_lazybind_cycle4.gd`
- `??` `game/tests/gdscript/test_npc_routes_cycle6.gd`
- `??` `game/tests/gdscript/test_systems_cycle2.gd`
- `??` `game/tests/gdscript/test_town_cycle2_lane.gd`
- `??` `game/tests/gdscript/test_ui_cycle2_20261228.gd`
- `??` `game/tools/sprite_validator.py`
- `??` `game/tools/tests/test_sprite_validator.py`
- `??` `studio/DECISION-PROPOSALS-CYCLE2-2026-12-28.md`
- `??` `studio/evidence/apk-cycle3/README.md`
- `??` `studio/evidence/audio-cycle2/REPORT.md`
- `??` `studio/evidence/audio-cycle2/sha256.txt`
- `??` `studio/evidence/cast8-01-cycle4/README.md`
- `??` `studio/evidence/cast8-01-fix-cycle5/README.md`
- `??` `studio/evidence/cast8-02-cycle3/README.md`
- `??` `studio/evidence/cast8-03-cycle6/README.md`
- `??` `studio/evidence/cast8-04-cycle5/README.md`
- `??` `studio/evidence/cast8-05-cycle8/README.md`
- `??` `studio/evidence/cast8-06-cycle4/README.md`
- `??` `studio/evidence/cast8-06-fix-cycle4/README.md`
- `??` `studio/evidence/cast8-07-cycle6/README.md`
- `??` `studio/evidence/cast8-08-cycle8/README.md`
- `??` `studio/evidence/cast8dir-cycle3/README.md`
- `??` `studio/evidence/character-cycle2/README.md`
- `??` `studio/evidence/character-cycle2/logs/01-audit.txt`
- `??` `studio/evidence/character-cycle2/logs/02-gdlint.txt`
- `??` `studio/evidence/character-cycle2/logs/03-targeted-test.txt`
- `??` `studio/evidence/character-cycle2/logs/04-crystal-regression.txt`
- `??` `studio/evidence/character-cycle2/logs/05-residency.txt`
- `??` `studio/evidence/combat-cycle2/REPORT.md`
- `??` `studio/evidence/cycle7-fixes/README.md`
- `??` `studio/evidence/gate1a-cycle3/README.md`
- `??` `studio/evidence/integrator-cycle2/REPORT.md`
- `??` `studio/evidence/integrator-cycle2/logs/pre-full-diff-sha.txt`
- `??` `studio/evidence/navy-cycle3/README.md`
- `??` `studio/evidence/navy-scrim-cycle3/README.md`
- `??` `studio/evidence/npc-lazybind-cycle4/README.md`
- `??` `studio/evidence/npc-routes-cycle6/README.md`
- `??` `studio/evidence/qc-cast8-01/README.md`
- `??` `studio/evidence/qc-cast8-06-recheck/README.md`
- `??` `studio/evidence/qc-cycle3-cast-residency/README.md`
- `??` `studio/evidence/qc-cycle4-sort-lazy/README.md`
- `??` `studio/evidence/qc-cycle4-suite-hook-scrim/README.md`
- `??` `studio/evidence/qc-cycle5/README.md`
- `??` `studio/evidence/qc-cycle6/README.md`
- `??` `studio/evidence/qc-cycle7/README.md`
- `??` `studio/evidence/release-cycle2/REPORT.md`
- `??` `studio/evidence/release-cycle2/export-preset-exclude-proposal.diff.txt`
- `??` `studio/evidence/release-cycle2/logs/00-env.txt`
- `??` `studio/evidence/release-cycle2/logs/00-status-before.txt`
- `??` `studio/evidence/release-cycle2/logs/04-gitleaks-head.json`
- `??` `studio/evidence/release-cycle2/logs/04b-gitleaks-workdiff.json`
- `??` `studio/evidence/release-cycle2/logs/08-status-after.txt`
- `??` `studio/evidence/release-cycle2/sha256.txt`
- `??` `studio/evidence/residency-code-cycle3/README.md`
- `??` `studio/evidence/residency-code-cycle3/logs/01-autowork.txt`
- `??` `studio/evidence/residency-cycle3/README.md`
- `??` `studio/evidence/residency-cycle3/logs/01-measure.txt`
- `??` `studio/evidence/residency-cycle3/logs/02-residency-audit.txt`
- `??` `studio/evidence/residency-hook-cycle3/README.md`
- `??` `studio/evidence/residency-hook-cycle3/logs/01-autowork.txt`
- `??` `studio/evidence/suitefix-cycle3/README.md`
- `??` `studio/evidence/suitefix-cycle3/run-summaries.txt`
- `??` `studio/evidence/systems-cycle2/REPORT.md`
- `??` `studio/evidence/town-cycle2/README.md`
- `??` `studio/evidence/ui-cycle2/README.md`

## Review / unclassified (21) — do not stage without decision

- `M` `AGENTS.md`
- `??` `game/scripts/combat3d/enemy_sprite_layer.gd.uid`
- `??` `game/scripts/hd2d/damage_variant.gd.uid`
- `??` `game/scripts/hd2d/shard_metadata.gd.uid`
- `??` `game/tests/gdscript/test_audio04_cycle2.gd.uid`
- `??` `game/tests/gdscript/test_cast8_01_enemy_sprite.gd.uid`
- `??` `game/tests/gdscript/test_cast8_02_named_npc.gd.uid`
- `??` `game/tests/gdscript/test_cast8_03_damage_variant.gd.uid`
- `??` `game/tests/gdscript/test_cast8_04_npc_walk.gd.uid`
- `??` `game/tests/gdscript/test_cast8_06_sorting.gd.uid`
- `??` `game/tests/gdscript/test_combat_cycle2_lead.gd.uid`
- `??` `game/tests/gdscript/test_elyra_residency_cycle3.gd.uid`
- `??` `game/tests/gdscript/test_hd2d_character_cycle2.gd.uid`
- `??` `game/tests/gdscript/test_integrator_cycle2.gd.uid`
- `??` `game/tests/gdscript/test_integrator_wiring_20261228.gd.uid`
- `??` `game/tests/gdscript/test_npc_lazybind_cycle4.gd.uid`
- `??` `game/tests/gdscript/test_systems_cycle2.gd.uid`
- `??` `game/tests/gdscript/test_town_cycle2_lane.gd.uid`
- `??` `game/tests/gdscript/test_ui_cycle2_20261228.gd.uid`
- `??` `studio/evidence/character-cycle2/audit_character_sprites.py`
- `??` `studio/evidence/residency-cycle3/measure_residency.py`

## (b) Exclude list (239)

- `M` `.github/workflows/studio-workflow.yml`
- `M` `tools/studio/README.md`
- `M` `tools/studio/sprite_validator.py`
- `M` `tools/studio/tests/test_finder_and_tickets.py`
- `M` `tools/studio/validate_studio.py`
- `M` `workflows/01-godot-3d-isometric.md`
- `M` `workflows/02-blender-character.md`
- `M` `workflows/03-prop-modeling.md`
- `M` `workflows/04-pixel-textures-3d.md`
- `M` `workflows/05-rig-animation.md`
- `M` `workflows/06-level-town-design.md`
- `M` `workflows/07-combat-design.md`
- `M` `workflows/08-mobile-performance-godot.md`
- `M` `workflows/09-game-design-studio-process.md`
- `M` `workflows/10-roadmap-studio-process.md`
- `M` `workflows/100-projectiles-area-attacks.md`
- `M` `workflows/101-drops-pickups-reward-delivery.md`
- `M` `workflows/102-sky-horizon-atmosphere.md`
- `M` `workflows/103-encounter-spawning-aggro-reset.md`
- `M` `workflows/104-fault-recovery-safe-fallback.md`
- `M` `workflows/105-screen-transitions-loading-presentation.md`
- `M` `workflows/106-floating-combat-feedback.md`
- `M` `workflows/107-map-discovery-fog-of-war.md`
- `M` `workflows/108-celestial-cycle-eclipse-moon-stars.md`
- `M` `workflows/109-audio-spaces-reverb-occlusion.md`
- `M` `workflows/110-enemy-variants-elite-modifiers.md`
- `M` `workflows/111-navmesh-pathfinding-authoring.md`
- `M` `workflows/112-visual-regression-golden-captures.md`
- `M` `workflows/113-memory-shader-compile-stutter.md`
- `M` `workflows/114-content-lint-data-validation.md`
- `M` `workflows/115-update-staggering-tick-budgets.md`
- `M` `workflows/116-event-bus-decoupled-messaging.md`
- `M` `workflows/117-spatial-partitioning-query-layer.md`
- `M` `workflows/118-pooling-allocation-discipline.md`
- `M` `workflows/119-deterministic-fixed-tick-replay.md`
- `M` `workflows/12-blender-3d-modeling-deep.md`
- `M` `workflows/120-ai-2d-sprite-cleanup-consistency.md`
- `M` `workflows/121-hd2d-sprite-cast-contract.md`
- `M` `workflows/13-game-writing-story-dialogue-lore-quests.md`
- `M` `workflows/14-audio-music.md`
- `M` `workflows/15-vfx.md`
- `M` `workflows/16-ui-ux.md`
- `M` `workflows/17-enemy-ai.md`
- `M` `workflows/18-boss-design.md`
- `M` `workflows/19-economy-progression.md`
- `M` `workflows/20-save-streaming.md`
- `M` `workflows/21-world-design-open-world.md`
- `M` `workflows/22-tools-needed-3d-iso.md`
- `M` `workflows/23-analytics-telemetry.md`
- `M` `workflows/24-shader-lighting-3d-iso.md`
- `M` `workflows/25-animation-combat-feel.md`
- `M` `workflows/26-procedural-generation.md`
- `M` `workflows/27-qa-playtest.md`
- `M` `workflows/28-engine-blazium-godot-deep.md`
- `M` `workflows/29-mobile-only-android.md`
- `M` `workflows/30-art-direction-bible.md`
- `M` `workflows/31-character-design.md`
- `M` `workflows/32-environment-storytelling.md`
- `M` `workflows/33-tutorial-onboarding.md`
- `M` `workflows/34-difficulty-balancing.md`
- `M` `workflows/35-release-google-play.md`
- `M` `workflows/37-version-control-backup.md`
- `M` `workflows/38-security-privacy.md`
- `M` `workflows/39-agents-parallel-work.md`
- `M` `workflows/40-coding-gdscript-architecture-testing-optimization.md`
- `M` `workflows/41-asset-pipeline-import-validation.md`
- `M` `workflows/42-interaction-system-interactables.md`
- `M` `workflows/43-interiors-roof-occlusion-transitions.md`
- `M` `workflows/44-how-to-research-game-dev.md`
- `M` `workflows/45-vegetation-nature-foliage-performance.md`
- `M` `workflows/46-map-navigation-fast-travel-quest-tracking.md`
- `M` `workflows/47-ambient-npc-town-life-companion.md`
- `M` `workflows/48-game-balance.md`
- `M` `workflows/49-skills-and-skill-trees.md`
- `M` `workflows/50-isometric-game-design.md`
- `M` `workflows/51-icon-making-game-ui.md`
- `M` `workflows/52-rendering-godot-mobile.md`
- `M` `workflows/53-terrain-ground-roads-water.md`
- `M` `workflows/54-hand-painted-pixel-texture-production.md`
- `M` `workflows/55-cutscene-dialogue-staging.md`
- `M` `workflows/56-content-authoring-tools-data-design.md`
- `M` `workflows/57-ci-headless-build-test-automation.md`
- `M` `workflows/58-qc-quality-control.md`
- `M` `workflows/59-lore-worldbuilding-canon-continuity.md`
- `M` `workflows/60-character-controller-physics-collision.md`
- `M` `workflows/61-enemy-creature-roster-design.md`
- `M` `workflows/62-chapter-arc-structure-pacing.md`
- `M` `workflows/63-character-arcs-antagonist-design.md`
- `M` `workflows/64-scene-writing-craft-dialogue.md`
- `M` `workflows/65-branching-consequence-endings.md`
- `M` `workflows/66-narrative-systems-integration.md`
- `M` `workflows/67-dialogue-portraits-expression-art.md`
- `M` `workflows/68-post-launch-chapter-content-update-pipeline.md`
- `M` `workflows/69-modular-architecture-building-kit.md`
- `M` `workflows/70-elyra-shard-forms-production.md`
- `M` `workflows/71-inventory-items-consumables-key-items.md`
- `M` `workflows/72-weather-day-night-gameplay.md`
- `M` `workflows/73-corruption-system-design-production.md`
- `M` `workflows/74-token-economy-lean-briefs.md`
- `M` `workflows/75-puzzle-design-shard-environment.md`
- `M` `workflows/76-status-effects-elements-poise.md`
- `M` `workflows/77-targeting-soft-lock-aim.md`
- `M` `workflows/78-cooking-food-rest.md`
- `M` `workflows/79-town-restoration-rebuilding.md`
- `M` `workflows/80-secrets-collectibles-discovery.md`
- `M` `workflows/81-factions-reputation-standing.md`
- `M` `workflows/82-vendors-shops-services.md`
- `M` `workflows/83-front-end-game-flow-screens.md`
- `M` `workflows/84-dev-tools-debug-gyms.md`
- `M` `workflows/85-traversal-movement-verbs.md`
- `M` `workflows/86-wildlife-ambient-animals.md`
- `M` `workflows/87-dynamic-world-events.md`
- `M` `workflows/88-minigames-challenge-trials.md`
- `M` `workflows/89-festivals-calendar-events.md`
- `M` `workflows/90-traps-hazards-environmental-dangers.md`
- `M` `workflows/91-breakables-destruction-physics-props.md`
- `M` `workflows/92-death-respawn-failure-recovery.md`
- `M` `workflows/93-crafting-alchemy-repair.md`
- `M` `workflows/94-replay-new-game-plus-chapter-select.md`
- `M` `workflows/95-sanctuary-system-services.md`
- `M` `workflows/96-healing-recovery-loop.md`
- `M` `workflows/97-locks-keys-doors-shortcuts.md`
- `M` `workflows/98-quest-objective-types-failure.md`
- `M` `workflows/99-surface-material-response.md`
- `M` `workflows/BOUNDARIES.md`
- `M` `workflows/README.md`
- `M` `workflows/ROUTER.md`
- `M` `workflows/find_playbook.py`
- `M` `workflows/roles/01-coordinator-producer.md`
- `M` `workflows/roles/02-design-roadmap.md`
- `M` `workflows/roles/03-level-town-design.md`
- `M` `workflows/roles/04-gameplay-combat.md`
- `M` `workflows/roles/05-character-art.md`
- `M` `workflows/roles/06-prop-environment-art.md`
- `M` `workflows/roles/08-rig-animation.md`
- `M` `workflows/roles/09-ui-ux.md`
- `M` `workflows/roles/10-audio.md`
- `M` `workflows/roles/11-test-qc.md`
- `M` `workflows/roles/12-performance-release.md`
- `M` `workflows/roles/13-docs-continuity.md`
- `M` `workflows/roles/14-team-making.md`
- `M` `workflows/roles/16-agents-game-making.md`
- `M` `workflows/roles/17-playbook-scout.md`
- `M` `workflows/roles/18-balance-designer.md`
- `M` `workflows/roles/README.md`
- `M` `workflows/test_find_playbook.py`
- `M` `workflows/tools/README.md`
- `M` `workflows/tools/android-toolchain.md`
- `M` `workflows/tools/astcenc.md`
- `M` `workflows/tools/blazium.md`
- `M` `workflows/tools/blender-addons.md`
- `M` `workflows/tools/blender.md`
- `M` `workflows/tools/ffmpeg.md`
- `M` `workflows/tools/gdtoolkit.md`
- `M` `workflows/tools/git-lfs.md`
- `M` `workflows/tools/gitleaks.md`
- `M` `workflows/tools/gltf-transform.md`
- `M` `workflows/tools/gltfpack.md`
- `M` `workflows/tools/imagemagick.md`
- `M` `workflows/tools/inklecate.md`
- `M` `workflows/tools/inkscape.md`
- `M` `workflows/tools/jsfxr.md`
- `M` `workflows/tools/krita.md`
- `M` `workflows/tools/ktx-rfxgen-ci-linters.md`
- `M` `workflows/tools/libresprite.md`
- `M` `workflows/tools/oxipng-pngquant.md`
- `M` `workflows/tools/pil-fonttools.md`
- `M` `workflows/tools/pixfix.md`
- `M` `workflows/tools/ripgrep-node-python.md`
- `M` `workflows/tools/scrcpy-adb.md`
- `M` `workflows/tools/spritepacker.md`
- `M` `workflows/tools/tiled.md`
- `M` `workflows/tools/unfaker.md`
- `M` `workflows/tools/uv.md`
- `??` `game/assets/characters/cast_ch1/alba_cast8dir_atlas.png.import`
- `??` `game/assets/characters/cast_ch1/banner_warden_core8dir_atlas.png.import`
- `??` `game/assets/characters/cast_ch1/battlefield_brute_core8dir_atlas.png.import`
- `??` `game/assets/characters/cast_ch1/corrupted_remnant_boss_core8dir_atlas.png.import`
- `??` `game/assets/characters/cast_ch1/grave_mite_core8dir_atlas.png.import`
- `??` `game/assets/characters/cast_ch1/husk_runner_core8dir_atlas.png.import`
- `??` `game/assets/characters/cast_ch1/maren_cast8dir_atlas.png.import`
- `??` `game/assets/characters/cast_ch1/nia_cast8dir_atlas.png.import`
- `??` `game/assets/characters/cast_ch1/pool_acolyte_core8dir_atlas.png.import`
- `??` `game/assets/characters/cast_ch1/remnant_soldier_core8dir_atlas.png.import`
- `??` `game/assets/characters/cast_ch1/standard_remnant_core8dir_atlas.png.import`
- `??` `game/assets/characters/elyra_hd2d_16dir/atlas_cycle4.png.import`
- `??` `game/assets/characters/elyra_hd2d_16dir/combat_cycle5/elyra_attack_dual_body_odd.png.import`
- `??` `game/assets/characters/elyra_hd2d_16dir/combat_cycle5/elyra_attack_dual_shards_odd.png.import`
- `??` `game/assets/characters/elyra_hd2d_16dir/combat_cycle5/elyra_attack_scythe_shards_odd.png.import`
- `??` `game/assets/characters/elyra_hd2d_16dir/combat_cycle5/elyra_attack_sword_shards_odd.png.import`
- `??` `game/assets/characters/elyra_hd2d_16dir/combat_cycle5/elyra_hurt_body_odd.png.import`
- `??` `game/assets/characters/elyra_hd2d_16dir/combat_cycle5/elyra_hurt_shards_odd.png.import`
- `??` `game/assets/characters/elyra_hd2d_16dir/combat_cycle5/elyra_ultimate_body_odd.png.import`
- `??` `game/assets/characters/elyra_hd2d_16dir/combat_cycle5/elyra_ultimate_shards_odd.png.import`
- `??` `game/assets/characters/elyra_hd2d_16dir/combat_cycle5/preview_cycle5_combat.jpg.import`
- `??` `game/assets/characters/elyra_hd2d_16dir/combat_cycle5/preview_cycle5_combat.png.import`
- `??` `game/assets/characters/elyra_hd2d_16dir/elyra_ene_cloak.png.import`
- `??` `game/assets/characters/elyra_hd2d_16dir/elyra_ene_head.png.import`
- `??` `game/assets/characters/elyra_hd2d_16dir/elyra_ene_leg_l.png.import`
- `??` `game/assets/characters/elyra_hd2d_16dir/elyra_ene_leg_r.png.import`
- `??` `game/assets/characters/elyra_hd2d_16dir/elyra_ene_torso.png.import`
- `??` `game/assets/characters/elyra_hd2d_16dir/elyra_ese_cloak.png.import`
- `??` `game/assets/characters/elyra_hd2d_16dir/elyra_ese_head.png.import`
- `??` `game/assets/characters/elyra_hd2d_16dir/elyra_ese_leg_l.png.import`
- `??` `game/assets/characters/elyra_hd2d_16dir/elyra_ese_leg_r.png.import`
- `??` `game/assets/characters/elyra_hd2d_16dir/elyra_ese_torso.png.import`
- `??` `game/assets/characters/elyra_hd2d_16dir/elyra_nne_cloak.png.import`
- `??` `game/assets/characters/elyra_hd2d_16dir/elyra_nne_head.png.import`
- `??` `game/assets/characters/elyra_hd2d_16dir/elyra_nne_leg_l.png.import`
- `??` `game/assets/characters/elyra_hd2d_16dir/elyra_nne_leg_r.png.import`
- `??` `game/assets/npc_detailed_ch1/portraits/npc_guard_captain_portrait_384.png.import`
- `??` `game/assets/npc_detailed_ch1/portraits/npc_guard_captain_portrait_talk_384.png.import`
- `??` `game/assets/npc_detailed_ch1/portraits/npc_innkeeper_portrait_384.png.import`
- `??` `game/assets/npc_detailed_ch1/portraits/npc_innkeeper_portrait_talk_384.png.import`
- `??` `game/assets/npc_detailed_ch1/portraits/npc_messenger_boy_portrait_384.png.import`
- `??` `game/assets/npc_detailed_ch1/portraits/npc_messenger_boy_portrait_talk_384.png.import`
- `??` `game/assets/npc_detailed_ch1/portraits/npc_scout_cartographer_portrait_384.png.import`
- `??` `game/assets/npc_detailed_ch1/portraits/npc_scout_cartographer_portrait_talk_384.png.import`
- `??` `game/assets/npc_detailed_ch1/portraits/npc_shrine_keeper_portrait_384.png.import`
- `??` `game/assets/npc_detailed_ch1/portraits/npc_shrine_keeper_portrait_talk_384.png.import`
- `??` `game/assets/npc_detailed_ch1/portraits/npc_smith_portrait_384.png.import`
- `??` `game/assets/npc_detailed_ch1/portraits/npc_smith_portrait_talk_384.png.import`
- `??` `game/assets/npc_detailed_ch1/sprites_y368/npc_guard_captain_8dir_atlas_256x384.png.import`
- `??` `game/assets/npc_detailed_ch1/sprites_y368/npc_guard_captain_e.png.import`
- `??` `game/assets/npc_detailed_ch1/sprites_y368/npc_guard_captain_idle_0.png.import`
- `??` `game/assets/npc_detailed_ch1/sprites_y368/npc_guard_captain_idle_1.png.import`
- `??` `game/assets/npc_detailed_ch1/sprites_y368/npc_guard_captain_n.png.import`
- `??` `game/assets/npc_detailed_ch1/sprites_y368/npc_guard_captain_ne.png.import`
- `??` `game/assets/npc_detailed_ch1/sprites_y368/npc_guard_captain_nw.png.import`
- `??` `game/assets/npc_detailed_ch1/sprites_y368/npc_guard_captain_s.png.import`
- `??` `game/assets/npc_detailed_ch1/sprites_y368/npc_guard_captain_se.png.import`
- `??` `game/assets/npc_detailed_ch1/sprites_y368/npc_guard_captain_sw.png.import`
- `??` `game/assets/npc_detailed_ch1/sprites_y368/npc_guard_captain_talk_0.png.import`
- `??` `game/assets/npc_detailed_ch1/sprites_y368/npc_guard_captain_talk_1.png.import`
- `??` `game/assets/npc_detailed_ch1/sprites_y368/npc_guard_captain_w.png.import`
- `??` `game/assets/npc_detailed_ch1/sprites_y368/npc_guard_captain_walk_e_0.png.import`
- `??` `game/assets/npc_detailed_ch1/sprites_y368/npc_guard_captain_walk_e_1.png.import`
- `??` `studio/evidence/apk-cycle3/Eclipsia-debug.apk.idsig`
- `??` `tools/studio/tests/test_sprite_validator.py`
