# Cycle7 Ground/Level — freeze/rebase decision (B3 ruled), licence-blocked route-around

Skills: level_design (+ground-terrain-design) + eclipsia_game_dev +
eclipsia-autonomous-studio. Verdict: **PASS-prep, decision made —
APPLY-ALL in one frozen window, then pin-rebase + fresh independent
QC on the integrated tree.** Gate 1A 0/2, Q-1 RED, strictly-final 10
unchanged. No live edits by this pack; rehearsals in temp copies only.
Unity licence exit 198: compile/self-tests/walk/phone/grayscale/
device **NOT RUN ≠ PASS**. Depth-2: maker + same-agent QC
re-derivation (labelled, NOT independent QC).

## Decision: apply-all vs rebase+reQC (Cycle6 blocker B3)

Evidence (`validate_cycle7_ground.py` 14/14, mutations 5/5,
`evidence/validation.log` + `mutation.log`):

- Patch sets parsed: cliff 3 files, Q8 9, cycle5 5, union 13.
  cliff∩Q8 = ∅ (order-free); cycle5 overlaps predecessors on 4/5
  files (GroundField, GroundFieldSelfTests, VisualKeyMap,
  GreyboxLevelBuilder); ProductionArt cycle5-only.
- Route A (cliff→Q8→cycle5): all rc=0, zero fuzz, hunks offset-only
  (+16 GroundField ×2, +365 Greybox ×4), each step changes only its
  own files, anchors land (UseCliffMeshForCorrupted, IsMarshPool,
  5 crossing_*), final WestMapLevel hash == Q8 patched ==
  cycle5 validator pin `af8e9d11…`, Prop(level, count parsed equal
  final vs Q8 source (550 by this regex; cycle5's stricter parse
  549 — equality is the check, not the number).
- Route B (cliff→Q8, regenerate cycle5 patch by diff = rebase):
  applies rc=0 and final tree **byte-identical to Route A on all
  13 union files**. Rebase-before therefore adds a full maker+QC
  cycle with zero semantic delta — pure pin bookkeeping.
- cycle5 `patched/` vs Route-A final differ on exactly the 4
  overlapped files (predecessor lines included) — expected, and the
  precise re-QC surface. Cliff/cycle5 added method identifiers
  disjoint (no symbol collision in shared files).
- Hazard found: plain `patch` leaves `GroundField.cs.orig` +
  `GreyboxLevelBuilder.cs.orig` (offset-hunk backups) in the Unity
  tree. `--no-backup-if-mismatch` required; script enforces + checks.

**Ruling: apply-all**, because (1) final tree identical either way,
(2) licence blocks compile anyway, so an intermediate green
validator is not compile proof and buys no bisect power that
per-step hash snapshots don't, (3) cycle5 pins already point at the
Q8 patched source that becomes live truth, counts re-derive
unchanged. Conditions (non-negotiable): declared freeze on scope
below; snapshot manifest after each of the 3 applies (bisect =
reapply subset in copy); pin-rebase AFTER apply only to integrated
hashes with counts re-parsed — any count change = STOP, never edit
pins/canon/budgets to go green; fresh independent QC (not maker) on
integrated tree before combat/cast stack on top.

## Freeze scope (executable without Unity compile)

`evidence/freeze-scope-sha256.txt` — 20 entries, verified OK this
cycle: 13 union files + marsh png/meta ×4 + 3 patch files.
Coordinator declares freeze on this manifest; other leads may work
outside scope (note cycle6-cast/perf-docs mention ground files —
coordinator confirms no in-scope edits). Any drift = STOP, rebase
in a reviewed cycle. No `.git` in tree: hash stamp is the pin, no
commit id exists — do not invent one.

## Exact next integration step (coordinator, one window)

```bash
bash ~/workspace/your_files/cycle7-ground/apply_ground_sequence.sh          # dry-run, read-only
FREEZE_DECLARED=1 bash ~/workspace/your_files/cycle7-ground/apply_ground_sequence.sh --apply
```
Script: freeze verify → cycle7 validator → cycle5 validator (61/0
pre) → 3 dry-runs → apply cliff/Q8/cycle5 with snapshots 0–3 →
`Tools/validate_west_map.py` → rej/orig + anchor checks. Then,
still licence-free: cliff delta-9 manifest annotation, Q8 tiled
round-trip, pin-rebase + fresh independent QC (validator + ≥3
mutations + patch-apply + border-hug logic review). Blocked until
licence re-activation (account-holder GUI/Hub): one batched compile
+ GroundFieldSelfTests + `[Q2-CLIFFMESH]` N>0, walk/dash border
test, phone+grayscale marsh read, uncoached probe, device proof.
Only then Q-2/Q-8/Gate 1A claims; ground before combat/cast.

## Validator template compliance

Template `game_making_workflow/templates/validator.py` (studio
speed rule 3): **parse-source PASS** (patch file sets, anchors,
pin, counts, freeze rows all parsed; no hardcoded geometry/counts/
hashes), **read-only PASS** (live union snapshot asserted unchanged;
rehearsals temp-only), **`--mutations` PASS** 5/5 CAUGHT (live
drift, anchor rename, truncated Q8 patch, tampered Q8 west,
injected cliff/Q8 overlap; crash ≠ caught). Known limit: freeze
check also catches several mutations (defence in depth; anchor/
apply/disjoint checks independently catch theirs too, per log).
Cycle5 validator remains CONDITIONAL as Cycle6 ruled (hardcoded
freeze pins, deliberate fail-closed) — post-apply pin-rebase is
where it gets re-derived, not weakened.

## Blockers remaining
B1 integration not yet executed (coordinator act, script ready) ·
B2 tree-free confirmation = coordinator freeze declaration on
manifest above · B3 **ruled: apply-all + post pin-rebase/reQC** ·
B4 licence exit 198 blocks compile/proof/promotion past candidate ·
B5 Q-1 RED stands. No publish/APK/spend; screenshots off.
