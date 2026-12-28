# Cycle6 ground — integration sequence, stop rules, blockers (maker)

Candidate prep only. Gate 1A 0/2, Q-1 RED, strictly-final 10.
Maker did NOT edit the live Unity tree: gate evidence does not allow
it (steps 2–3 below are not integrated; no current tree-free
confirmation). Coordinator/integrator executes; makers never self-QC.
Companion: `README.md` (Q0 freeze stamp, same pack),
`validate_cycle6_ground.py` (13/13 PASS, mutations 6/6).

## Evidence snapshot (this cycle, read-only checks)
- Q-0: doc06 board "Q-0 done (`d17bde29`)"; baseline stamp file
  `Eclipsia/Docs/GATE1A-FROZEN-BASELINE.json` stamp `aac57d22eeae4b04`,
  5078 files, 2026-12-27T03:26:17Z — but its own note says other
  agents were actively editing around the stamp and it is "not proof
  the tree stayed frozen". Q-1 RED (validators 95/5/4, benchmark
  30/4/11, doc06). No explicit current tree-free confirmation found
  (cliff-mesh QC condition 1 requires one).
- Cliff-mesh pack exists: `Eclipsia/Docs/prep-cycle1-ground/q2-cliff-mesh`
  (patch + patched/ + validator 86 PASS + independent QC
  PASS-for-integration with conditions). NOT integrated: anchor
  `UseCliffMeshForCorrupted` absent from live Assets/Data+Gameplay.
- Q8 geometry pack exists: `Eclipsia/Docs/prep-cycle1-ground/q8-geometry`
  (9-file patch, validator 80 PASS, independent re-QC
  PASS-for-integration C1–C5). NOT integrated: live WestMapLevel
  sha256 `e3bbd296e1ba…` (pre-patch), 16 generic `west_edge_*`,
  0 `crossing_*` closures. Cycle5 validator's Q-8 pin
  `af8e9d11cbc6…` points at the prep patched copy, not live — which
  is why cycle5 validator passes 61/0 today despite Q8 not landing.
- Cycle5 pack NOT integrated: copy/ == live all 5 files,
  patched/ != live all 5; `IsMarshPool` absent live. Rerun this
  cycle: validator PASS 61/0, mutations 37/37 CAUGHT
  (`evidence/cycle5-*-rerun.log`).
- Composition rehearsal (temp tree, live untouched): cliff patch →
  Q8 patch → cycle5 patch all apply rc=0 (cycle5 hunks offset-only:
  GroundField +16 lines, GreyboxLevelBuilder +365), all anchors
  land. Each patch also dry-runs clean vs current live.
- Unity headless licence exit 198 (cycle5 coordinator QC) blocks
  compile/in-engine self-tests/captures for every pack. GUI state
  unverified; unblock = account-holder re-activation, then one
  batched compile sequence. Do not retry-loop probes.

## Exact sequence (coordinator, one frozen window)
```bash
# 0. Declare freeze; confirm no lead edits ground-scope files.
#    Record stamp; any drift after this = STOP (see stop rules).
cd ~/workspace/Eclipsia
python3 ~/workspace/your_files/cycle6-ground/validate_cycle6_ground.py
python3 ~/workspace/your_files/cycle5-ground/validate_cycle5_ground.py   # expect 61/0 pre-integration

# 1. Q2 cliff-mesh (preconditions in its INTEGRATION.md: Q-0 stamp +
#    tree-free confirmation + fresh ground --check)
python3 Docs/prep-cycle1-ground/q2-cliff-mesh/validate_q2_cliff_mesh.py  # expect 86 PASS, no drift
patch -p1 --dry-run < Docs/prep-cycle1-ground/q2-cliff-mesh/q2-cliff-mesh.patch
patch -p1 < Docs/prep-cycle1-ground/q2-cliff-mesh/q2-cliff-mesh.patch
#    + delta-9 manifest annotation per its INTEGRATION.md step 5 (no deletes)

# 2. Q8 geometry (exact commands from its INTEGRATION.md)
git apply --check Docs/prep-cycle1-ground/q8-geometry/q8-geometry.patch  # note: no .git in tree; patch -p1 --dry-run equivalent verified
patch -p1 < Docs/prep-cycle1-ground/q8-geometry/q8-geometry.patch
python3 Tools/validate_west_map.py            # expect ALL PASS
python3 Tools/tiled_pipeline.py export && python3 Tools/tiled_pipeline.py import
python3 Tools/tiled_pipeline.py validate      # expect round-trip PASS
python3 Docs/prep-cycle1-ground/q8-geometry/validate_q8_geometry.py ~/workspace/Eclipsia --out-dir /tmp/q8-out

# 3. REBASE POINT (coordinator decision, see blocker B3): cycle5
#    validator now MUST go red (copy/ != live, freeze pins stale).
#    Rebase in a new reviewed pack per README §2 pin-rebase plan,
#    re-derive counts by parsing integrated Q8 source, regenerate
#    patch/budgets, rerun validator + mutations, fresh independent QC.
#    Never edit pins/canon/budgets to turn a red run green.

# 4. Apply rebased cycle5 ground patch; verify anchors live
patch -p1 --dry-run < <rebased-pack>/cycle5-ground.patch
patch -p1 < <rebased-pack>/cycle5-ground.patch
grep -rn "IsMarshPool\|UseCliffMeshForCorrupted" Assets/Data Assets/Gameplay

# 5. Compile + self-tests — BLOCKED until licence re-activation.
#    Then: Unity compile, GroundFieldSelfTests + full self-test
#    suites, [Q2-CLIFFMESH] trigger log N>0 (N=0 = FAIL, stop).

# 6. Independent QC (fresh agent): border hug/dash walk-test,
#    phone-size + grayscale marsh/cliff read, uncoached probe,
#    device proof for Gate 1A-Production. Ground before combat/cast.
```

## Stop rules
- Any hash drift in the 5 cycle5 files / pins before step 1, validator
  red at any gate, patch dry-run failure, `[Q2-CLIFFMESH]` N=0, or
  compile/self-test failure = STOP, rebase in a reviewed cycle,
  fresh independent QC. Never force, never edit pins to go green.
- NOT RUN is never PASS: no Q-2/Q-8/Gate 1A claim until step 6
  evidence exists. No publish/APK/spend; screenshots to Neonyne off.

## Blockers (exact)
- **B1 — Steps 2–3 not integrated** (evidence above): this maker
  cannot integrate cycle5 ahead of cliff/Q8, and integration is the
  coordinator/integrator's act in a declared freeze, not a maker act.
- **B2 — No current tree-free confirmation**: Q-0 stamp exists but
  the tree is being actively worked (cycle6 packs landing); cliff QC
  condition 1 (stamp + explicit tree-free + fresh `--check`) is not
  evidenced as currently held.
- **B3 — Sequence rebase point undecided**: cycle5 INTEGRATION.md
  requires validator 61/0 before applying cycle5, yet steps 2–3
  necessarily break copy/==live. Coordinator must rule: rebase+fresh
  QC between Q8 and cycle5 (README §2 plan), or apply all three in
  one window and re-QC the integrated tree. Either is executable
  (rehearsal proves patches compose); neither is a maker decision.
- **B4 — Licence exit 198** blocks step 5 proof; integration can
  apply patches but cannot prove compile or promote past candidate.
- **B5 — Q-1 RED** stands; no gate verdict may be quoted regardless.
