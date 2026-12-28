# Cycle6 Ground/Level — Q0 freeze prep pack

Skills: level_design + eclipsia_game_dev + eclipsia-autonomous-studio
(speed rules). Verdict: **PASS-prep (Q0 freeze stamp only)**.
Gate 1A 0/2, Q1 RED, strictly-final 10 — all unchanged. No live
edits made by this pack. Unity licence BLOCKED (exit 198, verified
Cycle5 QC): compile / in-engine self-tests / walk / phone /
grayscale / device all **NOT RUN ≠ PASS**.

## 1. Frozen tree stamp / hash manifest (2026-12-27T05:00Z)

Scope frozen for ground integration = 5 live files + pinned
externals. Full sha256 in `evidence/freeze-sha256.txt`; re-run log
`evidence/validator-rerun.log`.

- Live == cycle5 `copy/` for all 5 (cmp SAME): GroundField
  `19a8b242…`, GroundFieldSelfTests `d2029c65…`, VisualKeyMap
  `2b3c9a15…`, GreyboxLevelBuilder `41cf6ac6…`, ProductionArt
  `33ccc435…` (prefixes; full hashes in evidence file, matching
  validator PACK_PINS copy side exactly).
- External pins match live: Q8 WestMapLevel (patched)
  `af8e9d11cbc69d5b017cefe1fcca9f13b09d024fb80d1f66d3b1ef68bfa2ca98`,
  marsh png a `4006992b…` / b `f14deb7c…`, meta a `a06e4cf0…` /
  b `fd69b8ea…`, BENCHMARK `df047ed1…`.
- Patch `cycle5-ground.patch` sha256 `353272a4…279c2f`;
  `git apply --check` vs live exit 0 (this run). Validator re-run
  this cycle: **PASS 61 / FAIL 0, exit 0** (549/549 Prop calls,
  pool partition 26/7/16 of 49, rect rows 25/25, Expect 83).
  Mutations 37/37 are Cycle5 QC evidence, not re-run here.
- Freeze rule: any hash drift in the 5 files or pins = freeze
  broken → stop, rebase in a reviewed cycle, fresh QC. Note:
  `~/workspace/Eclipsia` has no `.git` (not a repo) — stamp is
  hash-based, no commit id exists to pin; coordinator must not
  invent one.

## 2. Integration sequence checklist + pin rebase plan

Dependency order (coordinator/integrator executes; ground before
combat/cast). Do NOT apply ground patch before steps 2–3 despite
apply-check passing today — pins would break by design.

- [ ] Q0 freeze declared by coordinator on stamp above; no other
      lead edits the 5 files / marsh textures until step 5 done.
- [ ] Q2 cliff-mesh (`Docs/prep-cycle1-ground/q2-cliff-mesh`)
      integrated; record resulting hashes of any of the 5 files
      it touches.
- [ ] Q8 geometry (`Docs/prep-cycle1-ground/q8-geometry`)
      integrated; new live WestMapLevel sha256 recorded —
      expected ≠ `af8e9d11…` (that pin is the prep patched copy).
- [ ] **Pin rebase (reviewed, never to go green):** in a new
      pack copy, update ONLY: EXTERNAL_PINS q8 → integrated
      WestMapLevel hash; copy/ → new live 5 files + PACK_PINS
      copy side; re-derive rect table / pool partition from the
      integrated Q8 source by parsing (counts may change —
      25 rows / 26-7-16 are not assumed); regenerate patch +
      diff budgets from actual diff. Canon bodies unchanged
      unless logic intentionally changed (then maker+QC review).
- [ ] Re-run validator (must PASS, 0 FAIL) + mutation harness
      (37/37 or superset) on rebased pack; fresh independent QC
      (not maker): validator + ≥3 mutations + patch-apply check.
- [ ] Apply ground patch to live; post-apply `copy/==live`
      intentionally breaks — that is the re-QC trigger.
- [ ] Compile + GroundField self-tests in-engine — **BLOCKED**
      until licence re-activation (account-holder GUI/Hub);
      then one batched compile sequence, not per-pack probes.
- [ ] Independent QC: border hug/dash walk-test (drawn ==
      blocking at marsh edges), phone-size + grayscale marsh
      read (diamond-alpha seam risk), uncoached probe, device
      proof for Gate 1A-Production. Only then combat/cast on top.
- Stop rules: drift/pin/canon/budget mismatch at any step =
  STOP + rebase + fresh QC. Never edit pins/canon/budgets to
  turn a red run green. No publish/APK/spend; screenshots off.

## 3. Validator template compliance

Template: `game_making_workflow/templates/validator.py` (studio
speed rule 3: parse source, never hardcode geometry/counts;
read-only; mutation self-test must FAIL per mutation).

- **Read-only: PASS** — validator hash-snapshots pack tree
  before/after, asserts unchanged (check 61); this re-run left
  live tree untouched.
- **Mutation self-test: PASS** — separate `mutation_test.py`,
  37/37 caught, baseline PASS, crash ≠ caught (Cycle5 QC
  re-run). Deviation: not a `--mutations` flag on the validator
  itself; functionally equivalent, note for next pack.
- **Parse-source: CONDITIONAL** — geometry/counts are parsed
  from Q8 source (549 Prop calls, rect rows, pool partition,
  texture pixels/meta) but expected values (26/7/16, 25, 83,
  diff budgets, canon bodies, sha pins) are hardcoded freeze
  pins. That is deliberate fail-closed design for a frozen
  candidate and conflicts literally with "never hardcode
  counts". Accepted only because pins force reviewed rebase
  (step 2 above re-derives counts by parsing); a non-frozen
  validator must not copy this pattern. Flagged, not hidden —
  coordinator may rule auto-FAIL-prep under strict reading;
  ground recommendation: accept with rebase condition, since
  removing pins reopens Cycle4's 15/16 false-pass class.
