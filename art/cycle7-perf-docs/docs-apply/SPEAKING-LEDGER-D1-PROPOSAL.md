# Speaking-ledger D-1 alignment proposal (doc06 → canon §31.2) — PROPOSAL, not applied

Source: Cycle 6 continuity QC `~/workspace/your_files/cycle6-writer/qc-continuity-audit.md`
D-1 (HIGH) + D-2 (MEDIUM). Canon wins: gdd-canon §31.2 (L3122–3129).
This maker did NOT edit live doc06/mirror; coordinator/writers apply (doc
alignment to decided canon, no Neonyne gate per audit).

## Current defect (doc06 L693 = roadmap.md L693, verified live 2026-12-27)
Speaking-cast row counts "Elyra + Nia + Maren + Alba speaking in C1 (3 new
besides protagonist)", disposition "**Over by 1. GRANDFATHER** … repayment:
C2 ≤1 newly speaking character", and keeps the ambient exception (38 barks /
~15 roles, "do not count against the cap"). §31.2 says the opposite on all
three: ledger = Millow Repairer (#1) + ford Trader (#2) = **2/2 full**;
ambient/unnamed speakers **count**; exception **withdrawn**, zero ambient
speech; Tomas Reed / Captain Vey silent in Ch.1. Repairer/Trader unmentioned.

## Exact replacement row (doc06 L693, then re-mirror roadmap.md byte-identical)
| Speaking cast | ≤2 newly speaking/chapter (counting basis: anyone not in the §24.10 speaking production cast counts, incl. unnamed role figures and demoted one-scene figures when they speak — canon §31.2) | Ch.1 ledger 2/2 FULL: Millow Repairer (#1) + ford Trader (#2), quest-scene only; Elyra/Nia/Maren/Sister Alba are §24.10 cast, exempt as existing production cast; Tomas Reed + Captain Vey silent in Ch.1 | **Inside cap, full — no ambient exception** (Cycle 3 exception withdrawn, §31.2): ambient/unnamed speakers count against the cap, zero ambient speech in Ch.1 (38 barks retired); any new Ch.1 speaker reopens this ledger and needs a cut. No C2 repayment owed (the old "Over by 1 / C2 ≤1" grandfather is deleted as superseded by §31.2, not carried forward); Tomas counts against the C2 ledger when he first speaks |

## D-2 counting basis (one sentence, add to doc06 ledger header + §31 cross-ref)
"Newly speaking" counts anyone not in the §24.10 speaking production cast —
including unnamed role figures and demoted one-scene figures (e.g. Tomas in
C2) in the chapter they first speak. (Audit-recommended basis; coordinator
confirms once so future chapter ledgers don't re-litigate it.)

## After applying
1. `cp doc06 roadmap.md` mirror byte-identical; verify sha256 equal.
2. Re-hash `roadmap` in manifest-cycle7.json before Docs Space embed
   (APPLY.md step 1) — byte count will change from 97,737.
3. Grep probes must return 0 in doc06/mirror: "Ambient exception",
   "Over by 1. GRANDFATHER" (speaking row), "repayment: C2 ≤1 newly speaking".
4. Independent QC reruns validate_cycle7.py (its D-1 checks flip to the
   applied-state expectations only after this lands — see validator note).
