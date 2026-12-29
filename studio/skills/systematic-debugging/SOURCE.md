# Source

- Repo: `obra/superpowers`
- Upstream path: `skills/systematic-debugging`
- Commit: `522986dabe61efd8bee711a6ffe30df679cf6195`
- Licence: MIT (Copyright (c) 2025 Jesse Vincent) — full text in `LICENSE-upstream.txt`
- Installed: 2026-12-29, cherry-picked with user approval after execution-risk warning.
- Script review: find-polluter.sh runs `npm test` on matched test files (bisection helper) — do not run it without reviewing targets first. condition-based-waiting-example.ts is an inert example with unresolved imports. No network/secret access found. No upstream script was executed during install.
- Local changes: Eclipsia override appended to SKILL.md; Claude-specific frontmatter/inline shell stripped where present.
