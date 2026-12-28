# 113 — Memory & Shader-Compile Stutter

> Locks: BOUNDARIES D1–D15 — HD-2D 256×384 8/16, 12 shards separate, navy violation, RED telegraphs, gl_compatibility, pitch −35.264°, mobile-only Android.
> Owner: residency + shader-compile hitch contract ONLY. Pooling/allocation discipline = 118 (pointer). Neighbours: 08/52 perf, 20 streaming, 41 import budgets. Precedence/tool status: BOUNDARIES.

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
  ASTC/preset law stays 41/52. Memory ceiling set from device
  proof, stricter wins (BOUNDARIES numbers).
- Allocation/pooling discipline = 118 (pointer only); 113
  measures the hitch it prevents, does not restate pool rules.
- Hitch metric: frame-time spike log in dev builds (84),
  threshold + worst-offender capture; thermal soak stays 52.
- Low tier sheds residency first (backdrop, ambience layers),
  never telegraph/combat readability.

## 2. Chapter 1 slice
Briarford warm-up list (shard forms, telegraphs, sanctuary),
chunk residency table, spike log on dev build.

## 3. Ticket checklist
Warm-up manifest · residency budget table · spike-log drill ·
low-tier shed order test. (Alloc audit = 118.)

## 4. Gates (NOT RUN)
MS1 no first-use hitch: warm-up manifest covers incoming area, spike log shows no frame >2× median in drill · MS2 residency ceiling per chunk ring held in profiler (current+neighbours only) · MS3 low-tier shed order sheds backdrop/ambience before telegraph/combat. Owner: 113 maker, independent code QC; device numbers where stated. NOT RUN.
