# Skill routing

Activate only relevant skills. Add game_making_workflow when work is ticketed/parallel/reviewed/released; when both process and domain fit, process comes first. For an Eclipsia task using Muse, load eclipsia-autonomous-studio as the execution contract. Symptom index: INDEX.md.

| Task | Skills |
|---|---|
| Muse Code/autonomous studio/subagents/workflows | eclipsia-autonomous-studio + game_making_workflow |
| Benchmark similar games, design patterns, reference-game studies | eclipsia-autonomous-studio + eclipsia_game_dev (reference-game-benchmarking.md) + owning domain skill |
| Write gameplay code (Eclipsia) | eclipsia_game_dev + game_making_workflow |
| Create a new level | eclipsia_game_dev + level_design |
| Design an environment | level_design + eclipsia_game_dev |
| Ground/terrain/grass/roads/water-edge design or fix | level_design (ground-terrain-design.md) + eclipsia_game_dev |
| Build Android APK | unity_android_game_builds + game_making_workflow |
| Investigate performance | unity_android_game_builds + eclipsia_game_dev |
| Implement a combat system | eclipsia_game_dev + game_making_workflow |
| Review level implementation | level_design + game_making_workflow |
| Character art integration | eclipsia_game_dev + game_making_workflow (art team) |
| Code/system/bugfix ticket | domain skill + game_making_workflow (code team) |
| Level/zone/open-world ticket | level_design + eclipsia_game_dev + game_making_workflow (level team) |
| Story/dialogue/quest ticket | eclipsia_game_dev + game_making_workflow (story team) |
| Soundtrack/music/SFX ticket | eclipsia_game_dev + game_making_workflow (audio team) |
| QA/gate verification | game_making_workflow (QA team) + domain skill |
| Release preparation | unity_android_game_builds + game_making_workflow (release team) |
| Ideas/improvements for other teams, retrospective, better tool/method | game_making_workflow (improver team) + owning domain skill |
| Bug investigation | owning domain skill + game_making_workflow |
| Independent code review | game_making_workflow + domain skill of the code |
| Story/lore/dialogue (Ch.1 authorised) | eclipsia_game_dev |
| Skill audit/merge/create | game_making_workflow (skill-meta.md) |
| Other game, no Eclipsia content | workflow/level/unity as fits; never eclipsia_game_dev |
| Genshin / Silver Palace news | none; web search, label leaks |

Reference loading: SKILL.md contract + invariants first, then only routed references. New detail file = add a routing row in INDEX.md and its owning SKILL.md in the same change.
