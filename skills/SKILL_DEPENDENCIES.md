# Skill dependencies

```
Neonyne decisions / gdd-canon / handoff docs   (project authority)
        ^ referenced by
eclipsia_game_dev ---- canon/specs/budgets ----> level_design (Eclipsia numbers)
        |                                        blazium_android_game_builds (budgets)
        +---- domain acceptance ----> game_making_workflow (tickets/review/gates)
level_design -------- method -------> eclipsia_game_dev/isometric-merge, design-specs (deltas)
blazium_android ----- export ----> eclipsia performance-and-packages
game_making_workflow - process -----> all (dispatch, review, release gate)
```

Rules: full rule lives with its owner; others keep a one-line pointer + domain delta. No circular mandatory loads: entry files never require reading another skill's whole folder. Templates/scripts are loaded/run on demand only. External provenance: each skill's `THIRD_PARTY.md` (`blazium_android_game_builds/THIRD_PARTY.md` records the 2026-12-27 Godot→Blazium swap; the Unity and Godot build skills were deleted per Neonyne, not archived). `eclipsia-autonomous-studio` is the execution contract layered over `game_making_workflow`, not a domain owner.
