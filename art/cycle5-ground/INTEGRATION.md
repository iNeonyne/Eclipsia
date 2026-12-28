# Cycle5 ground pack — integration order & conditions (coordinator)

Candidate only. Nothing here is final; Gate 1A 0/2 unchanged.
Ground integrates BEFORE combat/cast packs (they assume ground
footprints, sorting and material field).

## Dependency-first order
1. Q-0 freeze (coordinator): live tree frozen for ground scope.
2. Q-2 cliff-mesh pack (Docs/prep-cycle1-ground/q2-cliff-mesh).
3. Q-8 geometry pack (Docs/prep-cycle1-ground/q8-geometry) —
   this pack's rect table and pool classification assume Q-8
   WestMapLevel footprints exactly (validator pins its sha256).
4. This pack: apply cycle5-ground.patch (5 files:
   GroundField, GroundFieldSelfTests, VisualKeyMap,
   GreyboxLevelBuilder, ProductionArt). VisualKeyMap overlap
   with other packs: rebase check before applying.
5. Unity compile + GroundField self-tests in-engine.
6. Independent QC (fresh agent, not maker): border hug/dash
   walk-test (drawn == blocking at marsh edges), phone-size +
   grayscale marsh read (diamond-alpha tile repeated over rect
   quad: transparent half over MarshPool underlay, seam risk),
   uncoached probe, device proof for Gate 1A-Production.
7. Only then combat/cast integration on top of proven ground.

## Conditions / stop rules
- Before step 4: run validate_cycle5_ground.py. PASS 61/0
  required. copy/ != live, any external-pin (Q-8/png/meta/
  BENCHMARK) mismatch, canon mismatch or diff-budget mismatch
  = STOP: rebase in a new reviewed cycle, re-run validator +
  mutation_test.py (37/37), fresh independent QC. Never edit
  pins/canon/budgets to turn a red run green.
- After step 4, copy/ == live will intentionally break (patched
  becomes live): that is the re-QC trigger, not a failure of the
  integrated tree. Post-integration proof is compile + self-tests
  + QC walk/phone/device, all currently NOT RUN.
- NOT RUN is never PASS: no Q-2/Q-8/Gate 1A claim until step 6
  evidence exists. Screenshots to Neonyne stay off unless asked;
  internal QC captures are local evidence only.
- No publish/APK/spend in this pack. Strictly-final stays 10.
