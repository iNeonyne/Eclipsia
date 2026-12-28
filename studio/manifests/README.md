# Asset SHA-256 Manifest — Living Registry

Contract: `workflows/129-studio-knowledge-handoffs-portable-skills.md`
§3 (schema, status/verdict rules, pre-push sequence). This README is
the local summary only; 129 §3 wins on any conflict. Asset pipeline /
quality remains workflow 41; push mechanics remain workflow 37
(§12.2.1 push snapshot).

## Files

- `assets.jsonl` — the living registry: one JSON object per line,
  fields in order `path` (repo-relative, never absolute), `bytes`,
  `sha256` (lowercase hex), `source`, `status`
  (`blockout|candidate|production`), `user_verdict`
  (`PASS|FAIL|NOT RUN`), `licence`, `recorded` (date + handoff path).
- Created 2026-12-28 **empty — zero rows recorded yet**. An empty
  registry is honest, not complete: no asset is manifested until a
  lane proposes a row in its handoff and the integrator merges it
  (129 §3.1; manifest files are integrator hotspots, 39 §8.1).
  Never backfill rows from filenames or invent verdict/licence —
  `user_verdict` is Neonyne's alone (PB-D14), `licence: unknown`
  blocks `production`.

## Tool — `tools/asset_manifest.py` (stdlib only)

```sh
python3 tools/asset_manifest.py add <repo-relative-path> \
  --source <provenance> --status candidate \
  --licence <terms|unknown> --verdict "NOT RUN" \
  --recorded "<YYYY-MM-DD> studio/handoffs/<handoff>.md"
python3 tools/asset_manifest.py verify      # recompute bytes+sha256 per row
python3 tools/asset_manifest.py snapshot    # sorted <sha256>  <path>  <bytes>
```

`verify` exits nonzero on mismatch, missing file, malformed row,
absolute/escaping path, bad status, or production-guard breach
(`production` requires known licence + `user_verdict: PASS`).
An empty manifest verifies PASS (zero-asset registry).
Known limit (129 §0): `verify` checks rows only — it cannot catch
an unmanifested asset in an integration/push set; that set-diff is
gate SKH2, NOT RUN 2026-12-28.

## Zero-asset rule (unchanged)

The manifest is **text, not an asset**: it may be committed/pushed
under normal approval + gitleaks rules and ships no asset.
Conversely, a row here is **not** approval to push the asset —
asset push still needs Neonyne's separate explicit approval
(129 §3.3). A modified asset is a new `sha256`/`bytes` row and its
`user_verdict` resets to `NOT RUN` unless the verdict explicitly
covered the change. Hash mismatches are investigated as changed
bytes, never "fixed" by editing the hash (129 §3.2).
