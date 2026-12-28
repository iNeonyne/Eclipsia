# 113 — Memory & Shader-Compile Stutter

> Locks: BOUNDARIES PB-D1–PB-D15 (HD-2D 256×384, RED telegraphs, gl_compatibility, Android-only).
> Owner: residency + shader-compile hitch contract ONLY. Pooling/allocation discipline = 118 (pointer). Neighbours: 08/52 perf, 20 streaming, 41 import budgets. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: MS1/MS3 NOT RUN, MS2 FAIL on 2026-12-28 evidence; owner = 113 maker; unblock = body evidence (§4).

> **⚠️ Identity conflict flag (2026-12-28):** studio LEDGER D24/D25 DECIDED idle 0 crystals, NO ear units, NO chest core (segmented spine core) — conflicts PB-D2/PB-D4/31/121 (12 shards, ear units, chest core). Reconciliation owed (123-Q1); do not draw final identity from this file alone until integrator/Neonyne rules which side wins.

## 0. Verdict
[Proposal] A hitch is a bug with a budget: first-use compile,
first-load texture, and per-frame allocation are measured,
warmed, or pooled — never discovered by the player.

## 1. Rules
- Warm-up at load/transition (105): shaders/materials for the
  incoming area compiled behind the fade; no first-cast,
  first-telegraph, or first-sanctuary hitch in gameplay.
- Residency budget per chunk ring (20): textures/meshes for
  current + neighbour chunks only; eviction on ring exit;
  ASTC/preset law stays 41/52. **Ceilings (two distinct numbers,
  never conflated):** streamed texture VRAM **≤350 MB**
  (BOUNDARIES provisional table, 41/28) and cast/Elyra residency
  **≤80 MiB hard / 64 MiB target** (studio LEDGER evidence
  2026-12-28: frozen-tree worst resident 2,063.85 MiB
  post-import vs 80 hard = FAIL, shipping-set decision
  LEDGER D13 residency DECIDED by user 2026-12-28 (BOUNDARIES
  user-approvals record; D13 is the studio LEDGER namespace, not
  PB-D13) — so MS2 is currently FAILing evidence, not a clean
  NOT RUN, until the decided shipping set is applied and
  re-measured). Device proof may tighten, never loosen silently.
- Allocation/pooling discipline = 118 (pointer only); 113
  measures the hitch it prevents, does not restate pool rules.
- Hitch metric: frame-time spike log in dev builds (84);
  [Proposal] spike = frame >2× rolling median or >33.4 ms at
  60 FPS design, worst offender captured with cause tag
  (compile/load/alloc); 0 first-use spikes in the warm-up drill
  (MS1). Thermal soak stays 52.
- Low tier sheds residency first (backdrop, ambience layers),
  never telegraph/combat readability.

## 2. Chapter 1 slice
Briarford warm-up list (Ch1 kit Dual + Dawnbrand only — 49/70;
RED telegraphs, sanctuary),
chunk residency table, spike log on dev build.

## 3. Ticket checklist
Warm-up manifest · residency budget table · spike-log drill ·
low-tier shed order test. (Alloc audit = 118.)

## 4. Gates (MS2 FAIL on current evidence; MS1/MS3 NOT RUN)
MS1 no first-use hitch: warm-up manifest covers 100% of
incoming-area shaders/materials, spike log 0 frames >2× median
(and none >33.4 ms) in drill · MS2 residency ceilings held in
profiler: streamed texture VRAM ≤350 MB **and** cast residency
≤80 MiB hard (64 target), current+neighbour ring only —
evidence 2026-12-28 is FAIL (2,063.85 MiB; LEDGER D13 residency
DECIDED 2026-12-28, re-measure still owed),
re-measure on frozen tree after shipping-set pick · MS3 low-tier
shed order sheds backdrop/ambience before telegraph/combat
(shed list exercised in order, readability capture). Owner: 113 maker, independent code QC; device numbers where stated.
