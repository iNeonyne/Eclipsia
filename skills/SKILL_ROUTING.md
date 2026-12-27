# Skill routing

Activate only relevant skills. Add `game_making_workflow` when work is ticketed/parallel/reviewed/released (not for a pure design question); when both fit, process before domain. For an Eclipsia task using Muse, load `eclipsia-autonomous-studio` as the execution contract. For an Eclipsia APK also add `eclipsia_game_dev` (budgets/procedure refs); Eclipsia production is Blazium Engine (Godot 4.8-base fork) + GDScript (Neonyne 2026-12-27, superseding canon §33 Godot choice); Unity/Godot material is reference only and must not route into production briefs. Symptom index: `INDEX.md`.

Master directive (Eclipsia process authority): `~/workspace/Eclipsia-Godot/docs/MASTER_AGENT_INSTRUCTIONS.md` (Neonyne, 2026-12-27) + header rulings — loop Inspect→Research→Design→Prototype→Implement→Test→Capture→Review→Improve, priorities Foundation>Core>World>Chapter 1>Polish, scout→tasks not reports, reviewer may reject, session start/end + Completed/Why/Research/Files/Validation/Visual/Review/Remaining/Next reporting (studio/workflow own detail).

| Task | Skills |
|---|---|
| Muse Code/autonomous studio/subagents/workflows | `eclipsia-autonomous-studio` + `game_making_workflow` |
| Benchmark similar games, design patterns, reference-game studies | `eclipsia-autonomous-studio` + `eclipsia_game_dev` (`reference-game-benchmarking.md`) + owning domain skill |
| Write gameplay code (Eclipsia, GDScript) | eclipsia_game_dev + game_making_workflow (+ blazium_android_game_builds for Autowork/headless proof) |
| Create a new level (TileMapLayer) | eclipsia_game_dev + level_design |
| Design an environment | level_design + eclipsia_game_dev |
| Ground/terrain/grass/roads/water-edge design or fix | level_design (`ground-terrain-design.md`) + eclipsia_game_dev |
| Build Android APK | blazium_android_game_builds + game_making_workflow |
| Investigate performance / Q-10 import compression / Q-12 resource-scene streaming | blazium_android_game_builds + eclipsia_game_dev |
| Implement a combat system | eclipsia_game_dev + game_making_workflow |
| Review level implementation | level_design + game_making_workflow |
| Character art integration | eclipsia_game_dev + game_making_workflow (art team) |
| Code/system/bugfix ticket | domain skill + game_making_workflow (code team) |
| Level/zone/open-world ticket | level_design + eclipsia_game_dev + game_making_workflow (level team) |
| Story/dialogue/quest ticket | eclipsia_game_dev + game_making_workflow (Writer lead; continuity QC separate) |
| Studio Start/cycle/ETA/roster/lead briefs | eclipsia-autonomous-studio (canonical structure/loop/reporting) + owning domain skill |
| Soundtrack/music/SFX ticket | eclipsia_game_dev + game_making_workflow (audio team) |
| QA/gate verification | game_making_workflow (QA team) + domain skill |
| Release preparation | blazium_android_game_builds + game_making_workflow (release team) |
| Ideas/improvements for other teams, retrospective, better tool/method | game_making_workflow (improver team) + owning domain skill |
| Bug investigation | owning domain skill + game_making_workflow |
| Independent code review | game_making_workflow + domain skill of the code |
| Story/lore/dialogue (Ch.1 authorised) | eclipsia_game_dev |
| Skill audit/merge/create | game_making_workflow (`skill-meta.md`) |
| Other game, no Eclipsia content | workflow/level/blazium_android_game_builds as fits; never eclipsia_game_dev |
| Genshin/Silver Palace news | none; web search, label leaks |

Reference loading: SKILL.md contract + invariants first, then only the routed detail file. New detail file = routing row in `INDEX.md` and its SKILL.md in the same change, or it is invisible.
