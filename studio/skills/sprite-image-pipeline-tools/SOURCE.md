# Source

- Skill: `sprite-image-pipeline-tools`
- Origin: custom, written for Eclipsia 2026-12-30 (skill-gap audit group C).
- External candidates reviewed: LobeHub asset-optimization (generic web,
  brew-install framing; pngquant->oxipng order independently matches local
  ENV.md rule, no text copied); Astral official uv skill
  (astral-sh/agent-plugins, Apache-2.0, docs-only) — method adapted in own
  words (uv run/uvx/PEP 723, avoid pip interface, don't force uv on
  other-managed projects) with Eclipsia venv override, because installing it
  standalone would fragment the grouped toolchain and its "always use uv"
  rule conflicts with installed venv truth. No godot-universal-spritepacker
  skill found externally.
- Licence: MIT (original text; uv method credited above). Tool
  versions/paths from `~/workspace/tools/ENV.md`.
