# Cycle22 A+B apply sequence (locked until artist + QC PASS)

Do not run step 3 until artist PASS and independent QC PASS for the
exact cycle22 candidate pixels have been reported to the integrator.
Changed pixels after a PASS = new candidate = re-audit + new PASS.

## 1. Audit (machine gate)

```sh
cd studio/evidence/elyra-integrate-cycle22
python3 integrate_elyra_cycle22.py \
  --a ../elyra-cycle22-a --b ../elyra-cycle22-b \
  --remap-mode adopt --out audit-cycle22
```

- `--remap-mode adopt` = candidate counts become runtime spec
  (idle 4, walk 8, hurt 4, attack_dual 6, death 4 if cycle22 keeps
  cycle21 counts). `--remap-mode downsample` keeps runtime counts
  (walk 0,2,4,6 / hurt 0,2,3 / attack 0,2,4,5 defaults; override
  with `--remap walk=...`). Record the choice + any `--fps` overrides
  in the apply evidence; fps kept = duration changes (report shows
  both kept-fps duration and duration-preserving fps).
- Audit must be **PASS with 0 FAIL**: shared 128 palette (identical
  A/B sets, 0 off-palette, 0 semi-alpha), 6 MC layers/frame,
  MC-order recomposite exact cell+master, feet 368±4, frame counts
  as expected (`--expect state=n` if cycle22 counts legitimately
  differ — recorded, never silent), dir-half pages ≤2048.
- Validator gate (separate, maker logs do not transfer):
  `python3 tools/studio/sprite_validator.py --tier elyra ...` on the
  exact cycle22 files, master + cell, every state.

## 2. Stage

```sh
python3 integrate_elyra_cycle22.py --a ../elyra-cycle22-a \
  --b ../elyra-cycle22-b --remap-mode adopt \
  --out audit-cycle22 --stage staged
```

Packs 22 files (5 actions × dirhalf0/1 + whole atlas + `.tres`,
plus sword/scythe alias `.tres`), pixel-verified, hash manifest in
`staged/stage-manifest.json`. Portraits are **not** staged: runtime
has one 256×256 `portrait_elyra.png` slot, no 8-expression
256×360 slot — portrait adoption is a separate decision.

## 3. Criteria file + apply

`criteria.json` (written from the reported verdicts, hash copied
from `audit-cycle22/report.json` `candidate.sha256_tree`):

```json
{"artist": "PASS", "qc": "PASS", "validator": "PASS",
 "asset_go": true, "candidate_sha256_tree": "<sha256>"}
```

```sh
python3 integrate_elyra_cycle22.py --a ../elyra-cycle22-a \
  --b ../elyra-cycle22-b --remap-mode adopt --out audit-cycle22 \
  --stage staged --apply --apply-code \
  --criteria-file criteria.json --confirm-apply
```

Refuses (exit 3, nothing written) if any gate is missing/FAIL, the
candidate changed since audit/stage/criteria, staged files changed,
or a code-edit pattern does not match exactly once. On success:
replaced files backed up to `audit-cycle22/apply-backup/`, log in
`audit-cycle22/apply-log.txt`. `--apply-code` edits only
`ACTION_SPEC` frames/fps, planner `ELYRA_ACTION_RGBA_MIB`, shard
`FRAMES_PER_ACTION` (exact-pattern). Cap/S2 decision (loco+ult vs
54 MiB cap under adopt) is **not** made by the script — record it.

## 4. Owed after apply (integrated gate, independent QC)

- Engine re-import regenerates `.import`/`.ctex` for replaced pages
  (never hand-forge uid); import log clean.
- `elyra_shard_forms.json` poses for new frame counts (adopt:
  376 → 464 entries) re-authored or explicitly clamped; baked-shard
  fallback sheets still old counts — retire/keep decision.
- `elyra_ch1/manifest.json` + spec-mirror `.tres` updated or retired.
- Test re-pins (residency MiB, 376-entry pins, alias speeds) to
  measured values; targeted headless tests PASS.
- Decisions recorded, not silently made: D24 idle crystals vs
  runtime per-crystal nodes; baked daggers vs crystal assembly;
  baked H0 halo vs H0–H4 overlay; walk/attack/hurt fps.
- Mixed-look states stay on current art (run/dash/talk/kneel/
  ultimate; sword/scythe alias dual) unless cycle22 adds them.
- In-engine capture: copy `capture_elyra_cycle22.gd` to
  `game/tools/`, set `EXPECTED_FRAMES`/`FPS` from the remap, run
  under Xvfb; death captured from all 8 dirs; feet pivot, streamed
  attack load/release, resident MiB vs planner arithmetic checked.
- Device/playtest/listening: separate verdicts, NOT RUN unless run.
  No APK/publish without explicit approval. No 2D/3D asset push
  without user approval.

## Rollback

Restore `audit-cycle22/apply-backup/` over `game/` (pages, `.tres`,
and the three code files), re-import, re-run targeted tests.
