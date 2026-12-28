# 100 — Projectiles & Area Attacks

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
> **Overlap-cluster boundary:** balance numbers/coherence → 48 + roles/18 (this file summarises + links only); animation craft/feel → 05/25 + roles/08 (HD-2D direction sets: 8 guaranteed / 16 stretch); renderer cost/budgets → 52 (+41 asset budgets, 08 device proof, 29 tiers; draw tiers in BOUNDARIES).

> Owner (BOUNDARIES): projectile/area-attack mechanics contract.
> 07 combat rules, 25 feel, 60 collision, 15 VFX, 77 targeting.
> Scout gap 2026-12-28: projectile in 20 files, no owner;
> "area of effect" in 0. [Canon] [Proposal]. Closed types only.

## 0. Verdict
[Proposal] Every ranged/area threat is one of four authored
types — straight, lobbed, lingering zone, expanding ring — each
with a readable tell before it can hurt. No homing in Ch1.

## 1. Rules
- Telegraph law [Canon]: >=0.45 s tell, <=3 major telegraphs,
  <=6 enemies; ground decal/shape shows final footprint before
  activation, never smaller than the real hit area.
- One shared pooled projectile system (15/40): speed, radius,
  lifetime, pierce count in data (56); no per-enemy bespoke code.
- Collision: swept or step-capped so fast shots cannot tunnel
  through Elyra/walls (60); blocked by terrain height, not
  invisible walls; dash i-frames answer every type (07/25).
- Friendly fire off by default; enemy zones hurt enemies only
  where authored as a tactic, never by accident.
- Colour law [Canon]: danger red tell, corruption purple zone,
  white only Elyra/sanctuary; shape + motion carry meaning,
  colour alone never does.
- Caps per screen [Proposal]: <=24 live projectiles, <=4 zones;
  oldest cosmetic trail dies first, gameplay shapes never culled.

## 2. Chapter 1 slice
Remnant straight shot + one lingering corruption zone in the
ford pocket; both dashable, both taught before combined.

## 3. Ticket checklist
Type schema + pool · tell/footprint audit · tunnelling test ·
caps test · dash-answer test · colour/shape read capture.

## 4. Gates (NOT RUN)
PJ1 tells >=0.45 s/footprint true · PJ2 no tunnelling ·
PJ3 caps hold · PJ4 dash answers all · PJ5 shape read at phone
size · PJ6 worst-view budget.
