# Eclipsia Docs Space — refresh content pack (2026-12-27)

Content only. **No Space was edited by this pack's author.** Apply through
the artifact builder / `update_docs` action, or by regenerating
`seed-docs.ts` verbatim from sources and bumping `SEED_VERSION` 28 → 29.

## Snapshot state

- Space: `eclipsia-docs`, seed version **28**, 26 docs, 10 tabs.
- Compared byte-for-byte (SHA-256) against current source files on
  2026-12-27: **19 changed, 6 match, 1 generated** (`skills-summary`).
  Per-doc detail: `CHANGE-LIST.md` + `manifest.json`.
- ⚠️ 16 agents are editing in parallel. This is a snapshot: **re-hash
  every source at apply time** and embed the then-current source files
  verbatim for file-backed docs. Never embed this pack's summaries in
  place of a file-backed doc — the Space's rule is full content, no
  summarising.

## How to apply (builder)

1. Re-run the hash comparison in `manifest.json` against live sources.
2. Regenerate the seed verbatim from the 25 file-backed `sourcePath`s;
   regenerate `skills-summary` from `~/workspace/custom-skills/*/SKILL.md`
   + `skill.yaml` (skills changed since seed 28: hourly-upload rule
   corrected in `eclipsia_game_dev` + `game_making_workflow`, ground-terrain
   material added inside `level_design`).
3. Bump `SEED_VERSION` to 29 so stored docs replace once on next load.
   Keep slugs/tabs/titles/sortOrder; keep `REMOVED_SLUGS=["rework-proposal"]`.
4. Optionally add the status card from `CONTENT.md` as a new doc
   (suggested slug `status-2026-12-27`, Progress tab, sortOrder 0) —
   it is new content, not a replacement for PROGRESS/CHANGELOG.
5. Verify: byte-for-byte round-trip per doc; stale-phrase probes return
   only dated-history hits: "seamless open world", "Sculta-first",
   "production v2" as current Elyra, "icon slots empty",
   "licence dead", "hourly auto-upload" as a positive instruction.
6. Append the refresh entry to the Space `DATA-PLAN.md` in the established
   format (seed version, byte total, changed slugs, verification).

## Files in this pack

- `CHANGE-LIST.md` — what is stale in the Space now, per doc, and what
  replaces it.
- `CONTENT.md` — ready-to-apply structured content: status card, canon
  snapshot, art direction, roadmap/gate, open decisions. Sourced from
  current canon/docs; no canon changes made here.
- `manifest.json` — machine-readable slug/tab/source/size/SHA-256 table.
