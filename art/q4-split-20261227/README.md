# Q-4 cast split prep — Elyra + white shards (2026-12-27)

Maker prep only. No live project file edited or deleted; candidate
status throughout (independent QC / device proof owed at integration).

- `parts/` — 4 split parts (3072×3072) + cloned metas, byte-verified
  against live sources, ready for integrator copy into
  `Assets/Resources/Production256/`.
- `make_q4_parts.py` — regenerates + verifies parts (read-only vs live
  project); `verification.json` — hashes, GUIDs, per-cell mapping.
- `PATCH-PLAN.md` — measured problem, part table, patch summary,
  integrator steps, risks.
- `ElyraSprite.split.patch` / `ElyraSprite.patched.cs` — split-aware
  loader patch (applies clean to live file; not applied, not compiled).
- `SELF-TEST-SPEC.md` — ElyraSplitSelfTests spec + ready-to-paste code
  (Presentation assembly; Cast256SelfTests cannot reference it).
- `registration-entries.json` — manifest_256 + naming entries for the
  4 parts, with deltas vs running the live splitter directly.

Verdict (prep scope): PASS — 96/96 cells byte-identical, parts ≤3072,
patch applies. NOT RUN: Unity compile, in-engine tests, screenshots,
device proof.
