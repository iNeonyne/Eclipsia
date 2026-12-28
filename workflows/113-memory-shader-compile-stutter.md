# 113 — Memory & Shader-Compile Stutter

> **Current direction (2026-12-28 lock — wins over older text below):**
> HD-2D detailed 2D cast in an isometric 3D town; Elyra/NPC gameplay
> sprite 256×384, 8 directions guaranteed / 16 stretch; ortho ~9 m,
> 128 px/m town; mobile-only Android; Blazium 0.9.149 + GDScript;
> 12 white crystal shards = separate 2D sprites (not MeshInstance3D).
> Pixel Snapper BANNED; Unfaker allowed (Track B only, 120). QC:
> independent code QC; no independent art-QC gate — Neonyne's look
> verdict decides art. Draw tiers are single-source in
> [BOUNDARIES.md](BOUNDARIES.md) (design ≤120 / target ≤150 /
> ship-block >300) — point there, do not restate as new numbers.
> Renderer: verify-current before quoting (project.godot read
> `gl_compatibility` on 2026-12-28; BOUNDARIES names Mobile primary).
> Local tools only: Blazium + Blender + Git LFS (machine-local
> `~/workspace/tools/blazium|blender`); other tools named below are
> NOT INSTALLED unless a dated record proves otherwise.
> **Owner/precedence:** latest Neonyne direction > canon
> (`../story/gdd-canon.md`) > BOUNDARIES owner Playbook > this file.
> Topics own rules/numbers; roles own RACI/handoffs. Older numbers,
> directions and snapshots below are superseded/historical where
> they conflict with this header. NOT RUN gates: owner is this
> topic's owner (BOUNDARIES) with the companion role; unblock =
> named evidence (in-engine capture / device run / Neonyne verdict
> as the gate states), never intention.
> **Overlap-cluster boundary:** renderer cost/budgets → 52 (+41 asset budgets, 08 device proof, 29 tiers; draw tiers in BOUNDARIES).

> Owner (BOUNDARIES): residency + hitch contract — texture/
> mesh memory, pipeline-cache warm-up, allocation/pooling
> budgets. 08/52 performance/rendering, 20 streaming, 41
> import budgets, 15 pooling. Scout gap 2026-12-28: "texture
> residency/pipeline cache" in 0 files. [Canon] [Proposal].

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
- Zero-alloc hot loops (40): combat/VFX/floating text (106)
  pooled; no per-frame string/array churn in _process paths.
- Hitch metric: frame-time spike log in dev builds (84),
  threshold + worst-offender capture; thermal soak stays 52.
- Low tier sheds residency first (backdrop, ambience layers),
  never telegraph/combat readability.

## 2. Chapter 1 slice
Briarford warm-up list (shard forms, telegraphs, sanctuary),
chunk residency table, spike log on dev build.

## 3. Ticket checklist
Warm-up manifest · residency budget table · allocation audit
of hot paths · spike-log drill · low-tier shed order test.

## 4. Gates (NOT RUN)
MS1 no first-use hitch · MS2 residency ceiling · MS3 zero-alloc
hot loops · MS4 spike log works · MS5 low-tier shed order ·
MS6 device soak (52).
