# 90 — Traps, Hazards & Environmental Dangers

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
> **Overlap-cluster boundary:** balance numbers/coherence → 48 + roles/18 (this file summarises + links only).

> Owner (BOUNDARIES): authored traps/hazards as gameplay. 07 combat
> rules/telegraph floor, 06 placement, 60 collision, 53 water/terrain,
> 73 corruption. Scout gap 2026-12-27: hazard in 16 files, no owner.
> Labels: [Canon] [Proposal]. NOT RUN.

## 0. Verdict
[Proposal] Hazards are readable place-danger, never invisible tax.
Every hazard teaches its tell before it can hurt, can be avoided by
movement alone, and belongs to its place (ruin mechanism, corruption
growth, battlefield remnant) — no generic spike pits in Briarford.

## 1. Rules
- Tell first: shape + sound + ground mark, telegraph ≥0.45 s [Canon]
  before damage; red = danger only, purple = corruption [Canon].
- Classes: timed (sweep/jet), triggered (plate/collapse), zone
  (deep water 53, corruption 73), falling/debris. One class per
  screen in Ch1; never stack hazard + >3 telegraphs [Canon caps].
- Damage modest + knockback to safe ground; hazard never kills from
  full HP, never blocks main path without a bypass or off-switch.
- Enemies obey hazards too (17) — luring is a tactic, not an exploit;
  NPCs path around or wait (47).
- Reset state authored per map (06): story traps stay sprung,
  ambient hazards reset on sanctuary rest (78).

## 2. Chapter 1 slice
Battlefield: one collapsing-cover tell + corruption zone edge.
Briarford plaza: none [Canon]. Ford: deep-water block (53 owns).

## 3. Ticket checklist
Hazard table per map · tell/telegraph proof · bypass · enemy/NPC
behaviour · reset rule · phone-size readability capture.

## 4. Gates (NOT RUN)
HZ1 tell-before-damage · HZ2 bypass exists · HZ3 caps respected ·
HZ4 enemy fairness · HZ5 reset/save correct · HZ6 playtest fair.
