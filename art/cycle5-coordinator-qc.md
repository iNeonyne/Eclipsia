# Cycle 5 — Independent coordinator QC (not maker)

Date: 2026-12-27. Scope: cycle5-ground, cycle5-combat, cycle5-cast,
cycle5-perf-docs. Every validator/test/mutation below was re-run by this
QC pass; patch checks run by this QC pass. No live-tree edits, no pack
edits (only this report). All verdicts are candidate-prep only:
Gate 1A 0/2, strictly-final 10, Q1 RED unchanged. NOT RUN != PASS.

## Verdicts

| Pack | Verdict | Re-run evidence (exact) |
|---|---|---|
| cycle5-ground | **PASS-candidate-prep** | validator PASS 61 / FAIL 0, exit 0; mutations 37/37 caught, baseline PASS, exit 0 |
| cycle5-combat | **PASS-candidate-prep** | tests 29/29 PASS, exit 0; mutations 6/6 RED (each exit 1), harness exit 0 |
| cycle5-cast | **PASS-candidate-prep** | validator 54 PASS, 2 WARN, 2 KNOWN-FAIL, exit 0; 6/6 mutations replicated by QC, each exit 1 |
| cycle5-perf-docs | **PASS-candidate-prep (conditional)** | qc validator 17/17 PASS, exit 0 — but it only token-checks shipped logs (see caveat); licence BLOCKED stands |

No pack FAILs prep. No pack is final or integration-proven in-engine.

## Ground (Q-2/Q-8 validator hardening)
- `validate_cycle5_ground.py`: **PASS 61 / FAIL 0**. Key exacts: copy/ ==
  live tree (drifted=[]), diff budgets GF +82/-0, ST +18/-0, VK +18/-1,
  GB +134/-56, PA +40/-0; Q-8 Prop calls 549/549 parsed; pool partition
  marsh/clean/corruption 26/7/16 of 49; rect rows 25/25 unique;
  self-test Expect count 83; marsh tiles 512x256, opaque 0.500,
  distinct RGB 11, purple 0.000, PPU 256; patch 20,189 bytes,
  sha256 prefix 353272a4b9d4 == in-memory diff; validator read-only.
- `mutation_test.py`: **37/37 CAUGHT**, baseline PASS (46.6s).
- Patch: `git apply --check` vs live `~/workspace/Eclipsia` exit **0**;
  vs pristine copy/ exit **0**; applied tree diff-identical to patched/.
- Caveat: this is the Cycle4 design frozen + hardened validator; no new
  ground design/art. Compile/walk/phone/grayscale/device NOT RUN.

## Combat (checker parity, drawn=strike)
- `tests/test_cycle5.py`: **29/29 PASS**. Dark share Light 16/48 (33.3%),
  Standard 48/80 (60%), Heavy 80/160 (50%), Signature 96/192 (50%);
  worst 4x4-window minor share 0.333/0.400/0.500/0.500; fill area worst
  2.400:1 (Light/Standard/Heavy), 1.724:1 Signature; drawn=strike
  7 cases x 64,000 samples, far mismatches (>0.02u) **0** in all 7,
  max edge distance 0.0019u; chord sagitta 0.00241u (0.62px @256PPU).
- `tests/mutations.py`: **6/6 RED**, each exit 1 (parity-revert,
  dark-scale, view-local parity, selftest-pin, coverage, Bayer shift).
- Patch sha256 `1ce9f64d...` (matches README claim): `git apply --check`
  vs Cycle4 copy exit **0**, applied tree identical to cycle5 copy/;
  vs **live tree exit 1** (all 3 files fail) — expected and honest: base
  is the Cycle4 copy, so Cycle3/4 stack must land first. Do not attempt
  direct-to-live apply.
- Q-9/Q-5/ultimate logs present and green as claimed (Q-9 PASS sheet,
  Q-5 PASS pack-consistency 14 wired/10 blocked/9 sheets/24 rows,
  ultimate 88 tests OK) — log-verified, not re-derived by this QC.
  Q-3/Q-9/Q-5 FAIL-final stands. Compile/in-engine/device/human read NOT RUN.

## Cast (Q-4/Q-6 journal scroll + travel overlap + touch heights)
- `validate_cycle5_cast.py` (full, 53.0s): **54 PASS, 2 WARN**
  (elyra.palette_placement, audio.unreferenced_literal 61 files),
  **2 KNOWN-FAIL** (portraits 0 in live Assets; live tree unpatched),
  exit 0. Exacts: scale 1.2632, 112ref=50.8dp, 144ref=65.3dp;
  travel perPage 2/2/1 at panels 920/908/800, message bottom rel -296
  vs pager top -256 (Cycle4 overlapped 40); journal content
  244+96/entry, empty 308; main scroll 1460 >= extent ~1340;
  15 CHAR/CRY sheets PPU 256, magenta 0; Elyra purple 4.891%, red
  0.831%; audio 110 wav peak_max 0.841, RMS -37.1..-8.0 dB, 48kHz,
  13 ogg decodable, 72 literal refs 0 missing.
- Mutations: no harness shipped (only mutation-test.txt) — QC replicated
  all 6 against temp src copies with `--fast --skip-patch`: **6/6 exit 1**
  with the claimed FAIL lines. Recommend shipping the harness next cycle.
- Patch: `git apply --check` vs live exit **0**; applied to temp copies
  of live DialogueBox.cs/PauseMenu.cs, byte-identical to src/.
- Listening (Neonyne-gated)/device touch/scroll-vs-tap/compile/150% text
  NOT RUN. Portraits 0, dash/attack/hurt frames absent: open.

## Perf/Docs (Q-10/Q-11/Q-12/Q-14 truth + licence)
- `qc/validate_cycle5.py`: **17/17 PASS**, exit 0. Caveat: it verifies
  shipped log tokens (Q10 66/66, Q11 8/8, Q12 22/22, Q14 16/16, licence
  exit198) — it does not re-run those suites. Logs inspected: q10/q12/
  q14/q11-mutations tails match claims; Q-11 encounter 21.9532 and boss
  12.0547 both PASS-WITH-WARNINGS (over 20/10 MiB targets).
- Doc06 == mirror verified independently: both 97,462 B,
  sha256 57efec6c...da7b6d. No roadmap edit owed.
- Q truth unchanged: Q-10 CONDITIONAL not locked, Q-11 CONDITIONAL not
  ready to lock (synthetic provenance), Q-12 FAIL 4/16 stands
  (Resources 149,160,793 B), Q-14 CONDITIONAL prep. Docs Space refresh
  NOT applied (pack only).

## Licence blocker impact (verified from shipped probe log)
Unity 6000.3.31f1 `-version` exit 0; batchmode probe exit **198**:
"No valid Unity Editor license found", `'com.unity.editor.headless' was
not found`, 0 entitlement groups / 0 free entitlements. This blocks, for
ALL packs: Unity compile, in-engine C#/GroundField self-tests, EditMode
(Q-14 seeding), Q-12 editor generate-16 + Addressables Analyze, Q-10
Unity-encoder ASTC measurement, in-engine captures. It does NOT block
static prep, patch application to the tree, or Docs Space work. It
contradicts the memory note "licence fixed/active" for the headless
route; GUI state unverified. Unblock = account-holder re-activation/
rebind (GUI/Hub), then the one batched sequence in
cycle5-perf-docs/perf/COMPILE-INENGINE-PREP.md. Do not retry-loop probes.
Consequence: integration can apply patches but cannot prove compile or
promote anything past candidate until licence + device proof exist.

## Integration readiness: ground -> combat -> cast
File overlap across the three patches: **none** (10 distinct files:
ground 5, combat 3, cast 2). Order is dependency-driven, not conflict-driven.
1. **Ground first**, but only after Q-0 freeze -> Q-2 cliff-mesh -> Q-8
   geometry (its rect table/pool classification pin Q-8 sha256
   af8e9d11cbc6). Patch applies to live today (exit 0), but applying
   before Q-2/Q-8 would break the validator's external pins and force
   rebase + re-QC. Pre-apply gate: validator PASS 61/0 on the frozen tree.
2. **Combat second**, only on top of Cycle3 palette/bootstrap + Cycle4
   patch stack (patch does NOT apply to live, exit 1 — by design).
   Integrator must confirm no other FillColor/pattern consumers.
3. **Cast third** (per brief order; technically independent — applies to
   live now, exit 0, no shared files). After apply: device touch +
   scroll-vs-tap + compile before any final claim.
4. After each apply: compile + in-engine self-tests — **currently
   licence-BLOCKED**, so integration proof stops at "patch applied,
   static validators green" until re-activation. Then independent QC
   walk/phone/grayscale/device per pack. NOT RUN is never PASS.

## Send-back / watch items
- Combat dark cells reading as safe holes / checker moire at phone size;
  Signature dark-magenta vs corruption purple confusion (human read NOT RUN).
- Ground marsh diamond-alpha tile (50% opaque) seam read over MarshPool
  underlay (visual NOT RUN); validator pins are brittle by design —
  any drift = stop, rebase, fresh QC; never edit pins to go green.
- Cast perPage 3->2 tradeoff; 61 audio files not literal-referenced;
  portraits 0. Perf: Q-11 over-target warnings, Q-12 FAIL 4/16.
- Maker/QC in all four packs were same-agent sequential passes
  (depth 2/2, can_spawn=no); this report is the independent pass.
