# Cycle 7 validator hardening (maker)

`validate_cycle7.py` — template-compliant (`game_making_workflow/templates/validator.py`:
parse source, never hardcode counts, read-only, `--mutations` must FAIL).
Default `--pack` = cycle6 pack (test target); `--pack DIR` for a cycle7 pack
once its README lands (headline patterns are the cycle6 claim shapes — extend
them if cycle7 wording changes; a missing claim pattern FAILs, never skips).

## Cycle6 defect
17 checks, but README was only token-matched (`NOT RUN`/`FAIL 4/16`/`BLOCKED`/
`prep-only`) and only a subset of `measurements.json` was checked. Every
headline number could lie and still pass. Proof (9 lies injected into a copy
of the cycle6 README: 38 PNGs, 64.08 MiB, format split swapped, 0 downscale,
WestCells 16, Resources 1,000 B, corpus 45 v3, Gate 1A 2/2, strictly-final 99):
cycle6 validator unchanged at 16/17 (only pre-existing doc06 drift);
this validator 79/93, catching all 9 lies in 11 headline checks.

## Layers (93 checks vs cycle6)
1. **Live**: re-measures live tree (PNG IHDR+.meta formats/downscale/effective
   MiB, doc06 budgets, WestCells/schemas, Resources bytes, handoff
   most-mobiles scan, corpus manifest, live `.cs` banner/millow scan, docs
   seed manifest) and compares **every** `measurements.json` field.
2. **Headline**: regex-parses every README numeric/verdict claim (Gate 1A,
   Q-1, strictly-final, licence exit, docs 22/3/1/seed/drifted, Q-10
   PNGs/px/MiB/format split/cast-ASTC6/downscale/maxTextureSize, Q-11
   verdict/tex-hard, Q-12 entries/BundleMode/Resources/FAIL fraction, Q-13
   floor/unqualified, Q-14 corpus/version/banner/millow, device/licence/
   prep-only tied to measured state) vs measurements/live doc06. Rounding
   tolerance = half unit of claimed decimals.
3. **Coverage**: FAILs if any `measurements.json` leaf is unchecked, so new
   fields cannot silently become blind spots.
4. **Manifest**: pack docs-manifest counts/seed/per-doc sha+bytes vs live.

## Mutations
`--mutations`: 68 in-memory mutations (34 measurements, 30 README headline,
4 manifest). A mutation counts as caught only if it adds a **new** failing
(name, detail) signature vs the unmutated baseline — baseline drift cannot
mask blindness. Result vs cycle6: **68/68 caught, MUTATIONS PASS** (exit 0).
First run caught 65/68; the 3 blind (doc06_bytes under existing drift,
manifest sha under existing drift, `Device PASS` beside a second
`Device NOT RUN`) drove the signature-delta + contradictory-claim guard.

## Test vs cycle6 numbers (logs/)
- `logs/validate-cycle6.log`: **90/93 PASS, exit 1**. All headline claims and
  all live measurements match cycle6 numbers. The 3 FAILs are one root
  cause — live doc06/roadmap drifted since the cycle6 pack
  (97,462→97,737 B, sha `57efec…`→`34b1e8…`, manifest `roadmap` entry stale);
  mirror still byte-identical. Honest drift, not a claim lie; re-measure
  before quoting cycle6 doc06 hashes.
- `logs/mutations-cycle6.log`: 68/68 OK, MUTATIONS PASS.
- `logs/validate-cycle7-pack.log`: cycle7 root pack has no README.md yet
  (parallel maker) → clean `FAIL pack file present`, exit 1, no traceback.

No live edits/publish/APK/push. Device NOT RUN ≠ PASS; Gate 1A 0/2, Q-1 RED,
licence BLOCKED exit198 — unchanged by this validator work.
