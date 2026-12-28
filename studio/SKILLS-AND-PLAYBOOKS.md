# Eclipsia — Skills, Playbooks and Tools

These are three different systems. Keep them distinct.

## Repository playbooks (always available in this checkout)
- Task router: `workflows/ROUTER.md`
- Search: `python workflows/find_playbook.py "<task>"` and `--grep "<term>"`
- Conflict/ownership: `workflows/BOUNDARIES.md`
- Topic guides: `workflows/NN-*.md`
- Roles: `workflows/roles/`
- Tool references: `workflows/tools/`
- Approved app inventory: `tools/APPS.md`

Current inventory: **120 topic playbooks, 18 role guides, 31 tool guides, 120 finder routes**. Additions must update the index, router, finder, boundaries, and counts in one change.

## Runtime skills (only when actually installed)
Inspect the active Muse/agent runtime's skill catalogue. Use applicable skills for Eclipsia development, level design, studio orchestration, test-driven implementation, independent review, and verification. Names and locations vary by runtime; the runtime catalogue is authoritative. Never invent a skill identifier or assume it exists.

**Engine mismatch:** a Unity-only Android build skill is not technical authority for the current Blazium/GDScript project. Use the Blazium engine, Android toolchain, headless test, performance, and device playbooks.

## When to add a skill
Only add a skill after demonstrating a repeated gap not covered by existing playbooks, roles, tools, or installed runtime skills. Give it a narrow trigger, clear owner, and validation plan. Do not bulk-import generic skills or duplicate a role guide as a skill. No new runtime skill is required for this overhaul: the current library covers orchestration, research, engineering, QA, performance, continuity, and tool use; the gap was hierarchy and executable validation.

Do not download/install/merge third-party skills or tools automatically. Verify source, licence, capabilities, permissions, network access, and security impact before proposing additions.

## Tool policy
Use only approved routes in `tools/APPS.md` and `workflows/tools/`. Confirm version and availability before version-sensitive commands. Prefer free/open-source tools and standard-library automation. New paid services, APIs, or middleware require explicit approval.
