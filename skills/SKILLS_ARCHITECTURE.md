# Skills architecture

Five skills only (four domain/process + the studio execution contract); no new core skill without demonstrated need.

| Skill | Owns | Does not own |
|---|---|---|
| `eclipsia_game_dev` | Eclipsia canon, gameplay, story/lore, art direction/asset standards, project constraints | generic process, level method, packaging mechanics |
| `game_making_workflow` | planning, orchestration, tickets, main/reviewer coordination, QA, handoffs | canon/specs, layout, packaging |
| `level_design` | isometric level method, greybox, spatial composition, navigation, encounter spaces | balance numbers, story, character art, builds |
| `blazium_android_game_builds` | Blazium/Android export, Autowork, updater, device proof, release engineering | ticket process, canon, layout |
| `eclipsia-autonomous-studio` | studio structure/loop/roster/reporting execution contract | canon, layout, packaging mechanics (routes to owners) |

## Authority hierarchy (higher wins; conflicts are reported, never silently resolved downward)

1. **Project authority:** Neonyne's explicit decisions; GDD/canon (`gdd-canon.md`), approved art/technical specs, gameplay/story decisions in handoff docs.
2. **Agent operating rules:** `game_making_workflow` + `agent-orchestration.md` (main/coordinator, independent reviewer, approval gates).
3. **Specialist knowledge:** the specialist skills' references (level techniques, Blazium/Android, art production, testing).

System/developer/safety instructions outrank all of the above; a skill never authorises scope expansion, publishing, spending or installing.

## Entry vs reference

Each `SKILL.md` is a concise contract (purpose, activation, inputs, procedure, constraints, outputs, references) plus invariants and a routing table. Detail, tutorials, examples and checklists live in selectively loaded reference files beside it. Never read a whole skill folder; open the routed file(s) only.

## Main agent / reviewer

Main: understand, route skills, plan, delegate, integrate, report honestly. Reviewer: independent, loads domain canon, re-runs cheap checks, challenges assumptions, reports blocking/non-blocking. Main addresses findings before DONE. Briefs: `game_making_workflow/templates/roles.md`.

See `SKILL_ROUTING.md`, `SKILL_DEPENDENCIES.md`, `SKILL_VALIDATION.md`. Engine: Blazium + GDScript (Neonyne 2026-12-27); superseded-engine material is provenance only, never routing.
