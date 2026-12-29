# Elyra integration lane — cycle22 A+B apply pipeline (prep only)

Date: 2026-12-28. **No `game/` edits.** This lane prepares the apply
pipeline for the cycle22 A+B candidate (A: idle/walk/hurt/death,
B: attack + portraits, same shape as cycle21 A+B) and proves it
refuses on the cycle21 A+B tree. Apply stays locked until artist +
independent QC PASS are reported for the exact cycle22 pixels.

## Deliverables (this folder only)

- `integrate_elyra_cycle22.py` — audit / stage / apply / self-test.
  - **Shared palette check**: exactly one 128-colour palette per lane,
    A and B colour sets identical, every opaque cell pixel (composite
    + layers) on-palette, zero semi-alpha.
  - **MC order cell recomposite**: all six layers
    (body/core/scarf/halo/weapon/effects, workflows/121 §5) required
    per frame; cell **and** master recomposite in MC order must equal
    the shipped composite pixel-exactly. Staging packs the
    recomposite, not the composite file.
  - **Remap frame counts to runtime**: candidate vs runtime
    `ACTION_SPEC` (parsed from `game/`, read-only) with
    `--remap-mode adopt|downsample`, explicit `--remap state=i,j,k`,
    `--fps state=fps`; durations + duration-preserving fps reported.
    No mode chosen = audit FAIL (integrator never silently stretches).
  - **Residency impact**: per-action RGBA MiB old→new, resident /
    all-loaded totals, loco+ult vs `ELYRA_CAP_RGBA_MIB`, dir-half
    page ≤2048, planner `ELYRA_ACTION_RGBA_MIB` deltas, shard pose
    entry count delta. Masters/layers never ship.
  - **Stage**: dir-half pages + whole atlas pages + `.tres`
    (sword/scythe alias `.tres` re-pointed at dual halves, speeds
    kept) under game-relative paths, pixel-verified, hash manifest.
    Refuses on any audit FAIL.
  - **Apply**: refuses unless audit PASS **and** staged manifest hash
    matches current candidate **and** criteria file records
    artist/QC/validator PASS + `asset_go: true` bound to the exact
    candidate tree sha256 **and** `--confirm-apply`. Backs up every
    replaced file first. `--apply-code` adds exact-pattern,
    preflighted (exactly-one-match, all-or-nothing) edits to
    `ACTION_SPEC`, planner MiB, shard `FRAMES_PER_ACTION`.
- `capture_elyra_cycle22.gd` — in-engine capture for apply time
  (idle/walk/hurt/attack_dual/death × 8 dirs + s sequences, frame
  counts asserted vs remap). gdparse/gdlint PASS; **NOT RUN**
  (running it now would capture old art and write engine cache into
  `game/`). Copy to `game/tools/` only at apply.
- `dry-run-cycle21/` — audit report on cycle21 A+B (see verdicts).
- `logs/` — self-test + dry-run + refusal logs.
- `APPLY.md` — exact apply sequence + owed post-apply work.

## Dry-run on cycle21 A+B (refusal proof)

See `dry-run-cycle21/report.md` and `logs/`. Result: **11 FAIL** —
cycle21 A and B do **not** share a palette (intersection 12/128
colours; ~0.7–2.0M px per state off the other lane's palette), lane
A ships only 4 of 6 MC layers (no weapon/effects files on all 160
frames, so MC-order recomposite cannot run), lane B attack **cell**
recomposite is 0/48 exact (master 48/48; 463 px differ on s/f0 —
cell layers ≠ cell composite), and no remap mode / artist / QC PASS
exists for those pixels. `--stage` refused (exit 3, no pack
created); `--apply --apply-code` refused (exit 3, all four reasons
listed). Game-file hashes before/after identical (47 files,
`logs/game-hashes-{before,after}.txt`). Passing parts: frame counts
idle4/walk8/hurt4/death4/attack6 × 8 dirs, own-palette pixels clean,
feet 368 all states, portraits 8/8 recomposite, residency arithmetic
(resident 75→90 MiB, all-loaded 117→138, loco+ult 66 vs cap 54).

## Self-test

`python3 integrate_elyra_cycle22.py --self-test` builds a synthetic
shared-palette A+B candidate + fake game tree in a temp dir and
proves: audit PASS → stage (22 files, pixel-verify) → apply refused
without criteria → refused with wrong-hash criteria → applied with
correct-hash PASS criteria incl. `--apply-code` edits, all inside
the temp tree. Real `game/` untouched. Log: `logs/self-test.log`.

## Verdicts (honest)

- Pipeline audit/stage/apply/refusal machinery: see logs (self-test
  synthetic PASS; cycle21 dry-run FAIL + refusal as designed).
- Cycle22 candidate audit: **NOT RUN** (candidate not delivered to
  this lane yet; defaults expect `../elyra-cycle22-a|b`).
- Artist look/identity, independent QC, validator on cycle22:
  **NOT RUN / owed** — apply locked until reported PASS.
- In-engine capture, device, playtest, listening: **NOT RUN**.
- Independent code QC of this pipeline: **NOT RUN** (maker ≠ QC).
- Apply into `game/`: **NOT RUN** (refusal path tested only).
