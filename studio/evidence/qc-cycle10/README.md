# Independent QC — cycle 10 (2026-12-28)

QC lane did not write the fixes/candidate. No git add/commit/push;
`workflows/` untouched; no game/art edits. Blue allowed (D21) —
not counted as FAIL. Device/playtest/listening/Neonyne look: NOT RUN.

Tree: HEAD `6dff073`, 555 dirty entries, `git diff HEAD -- game/`
sha256 `81920667…` at QC start = maker gate1a-cycle10 end hash
(`logs/00-env.txt`). Hash drifted to `268d15da…` during QC
(parallel lanes / test-run import churn); the two files under QC
(`main_3d.gd`, `recovery.gd`, mtime 12:38Z) did not change during QC.
Moving tree — not a frozen-tree verdict. Blazium 0.9.149.release.

## 1. Gate 1A lane fix — PASS (targeted scope only)

Fix: `recovery.gd:65 clear_ult_debt(refill=true)` refills flask only
when `refill`; `main_3d.gd:1725 _clear_ult_debt(refill)` pass-through;
refused-respawn branch `main_3d.gd:1764` calls `_clear_ult_debt(false)`.
Other callers keep default refill (no-save death :1736, real respawn
:1771). Trace: `logs/05-qc-flask-refused-trace.txt`.

Independent reruns (headless Blazium, `--aw-file`):

| Test | Result | Log |
|---|---|---|
| `test_save02_main_death` | **PASS** 3 tests / 34 asserts / 0 failing / 0 SCRIPT ERROR, exit 0 | `logs/01-…` |
| `test_d1_flask_cycle9` | **PASS** 8 tests / 148 asserts / 0 failing / 0 SCRIPT ERROR, exit 0 | `logs/02-…` |

Matches maker claims (3/34, 8/148) exactly.

Flask-not-refilled / disk-untouched logic (code inspection):
- Refused branch: `_clear_ult_debt(false)` → debt=0, `cancel_flask()`
  (drink ends, spent charge not refunded), refill skipped. Then only
  HUD/objective/audio refresh + `return` — no `_persist()`, no sync,
  no teleport. Live recovery mutated; save dict untouched.
- Test asserts caller state byte-identical (`JSON.stringify` before/
  after, incl. after `_on_save_and_title()`), live debt 0.0, HP 80,
  position unchanged, refusal surfaced. Default `clear_ult_debt()`
  refill-to-3 asserted in `test_d1_flask_cycle9:163` area.
- **Coverage gap (non-blocking):** `test_save02_main_death` has zero
  flask asserts — "flask not refilled on refusal" is proven by code
  trace, not by an assert. Recommend maker add charges-before/after
  assert to the refused test. Semantics are correct as written.
- Full-suite green (expected 602/44,158/0) NOT rerun here — targeted
  QC only; still owed to frozen rerun. Gate 1A remains 0/2; this PASS
  is the fix, not the gate.

## 2. Elyra pixel candidate metrics — PASS

Independent PIL/scipy measurement (`logs/03-qc-elyra-metrics.txt`),
candidate `elyra-pixel-candidate-cycle10/elyra_idleA_candidate_256x384.png`:

| Claim | Measured | Verdict |
|---|---|---|
| 256×384 | 256×384 RGBA PNG, bbox (10,29)–(245,369) excl. = maker [10,29,244,368] incl., feet 368 | ✓ |
| 43 colours | 43 opaque colours (≤64), 24,932 opaque px, 0 semi-transparent | ✓ |
| Purple 7.71% | 1,922px = 7.71% (validator def R>50,B>R+10,B>G+30,R>G; <15%); white 10.04% | ✓ |
| 12 crystals | Crystal layer 1,111px, exactly 12 components (4- and 8-connectivity), sizes 60–183 = maker list | ✓ |
| Blue core | Single blue component 125px, bbox x108–123 y118–130 (chest, 3/4 pose), colours #1166CC/#35B6FF/#96C8EB + 9px #BFEFFF glow = 134 core+glow; visually confirmed on preview | ✓ |

Layers: body 23,481 / halo 340 / crystals 1,111, pairwise disjoint,
union = candidate alpha exactly (symmetric difference 0).

Notes:
- Maker "Blue 125px + navy-def 48px" double-counts: navy 48 ⊂ blue
  125, union = 125px. Metrics.json values individually correct.
- Validator rerun now **PASS** (`logs/04-…`, exit 0, composite+body):
  `tools/studio/sprite_validator.py` was updated in-tree for the
  blue-allowed lock since the maker run, superseding the maker's
  expected-FAIL report. Under D21 either way it is not a defect.
- PASS = metrics/candidate production only. Placeholder palette,
  ear-unit pending, hand-authored final NOT RUN, Neonyne look
  verdict NOT RUN and still required before integration.

## Verdicts

1. Gate1A cycle10 fix (`clear_ult_debt` + refused branch): **PASS**
   (targeted; flask-refusal assert gap noted; full suite/frozen owed)
2. Elyra candidate metrics (256×384/43/7.71%/12/blue core): **PASS**
