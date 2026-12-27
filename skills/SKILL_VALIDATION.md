# Skill validation

Run: `python3 ~/workspace/custom-skills/validate_skills.py` (exit 0 = pass; PASS requires 0 errors, 0 warnings). Checks:

- Five skills present (four domain/process + studio execution contract), `skill.yaml` metadata (name matches folder, description, include_in_prompt).
- Each `SKILL.md` has Contract sections (Purpose/Activation/Inputs/Procedure/Constraints/Outputs/References) and stays under 400 lines (always-loaded budget).
- Relative `.md` references in entry files resolve; routed reference files exist; deleted superseded files (`3d-reference-only.md`, `model-pixel-merge.md`, `SKILL_AUDIT.md`) stay deleted and unreferenced.
- No long duplicated instruction lines (>90 chars) shared across two entry files.
- Deprecated-design terms only with superseded context; current visual policy (256 PPU, benchmark route) present, superseded production instructions absent.
- **Blazium-first (Neonyne 2026-12-27):** every entry/top-level file routes Blazium + GDScript; superseded-engine production instructions (Unity/Godot routes, Addressables, Cinemachine, EditMode/PlayMode, MonoBehaviour, ScriptableObject, Built-in RP, IL2CPP, Confiner2D, NavMesh, RuleTile, uGUI, DOTween, …) fail outside `THIRD_PARTY*` provenance. Studio queues name TileMapLayer/Autowork/headless proof + 0.9.149 pin; level_design names TileMapLayer/Camera2D.
- Routing test prompts (gameplay, level, character art, Android build, bug, review) map to expected skills via `SKILL_ROUTING.md`.

Conflicting-instruction scenario: canon/gdd > operating rules > specialist references; validator flags stale terms, humans report conflicts instead of choosing arbitrarily. Run after any skill edit, before commit.
