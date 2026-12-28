# 112 — Visual Regression & Golden Captures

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

> Owner (BOUNDARIES): golden screenshot contract — approved
> captures, diff thresholds, re-baseline rules. 27 QA proof
> ladder, 52 rendering captures, 58 QC, 39 autonomous gates.
> Scout gap 2026-12-28: "golden screenshot" in 0 files.
> [Canon] [Proposal]. Real-renderer only; never mock/PIL.

## 0. Verdict
[Proposal] Goldens catch silent visual breakage between
cycles. They prove "unchanged", never "good" — look verdict
stays Neonyne's, art has no independent QC gate [Canon].

## 1. Rules
- Golden set: fixed camera/state captures (Briarford plaza,
  street, shrine, ford, combat pocket, HUD, dialogue) from the
  real Blazium renderer at locked iso camera; deterministic
  seed/time/state, recorded with renderer + settings (52).
- Diff: pixel-diff with threshold + region masks for animated
  elements (water, shards, particles); failure = reviewable
  side-by-side, not auto-fail of taste.
- Re-baseline only by non-maker checker with reason logged
  (39: never edit goldens to pass); intentional art change
  updates goldens in the same ticket, old set kept in history.
- Headless-blank or wrong-renderer captures are invalid proof;
  Compatibility vs Mobile goldens are separate sets (52).
- Suite stays small (20–50 from real failures, 39); escaped
  visual bugs become permanent goldens.

## 2. Chapter 1 slice
Seven Briarford goldens above; run per integrator cycle.

## 3. Ticket checklist
Capture harness + state fixtures · threshold/mask tuning ·
re-baseline log · renderer tagging · failure-report format.

## 4. Gates (NOT RUN)
VR1 deterministic recapture · VR2 seeded-change detected ·
VR3 re-baseline by checker only · VR4 renderer sets separate ·
VR5 no mock captures · VR6 suite runtime budget.
