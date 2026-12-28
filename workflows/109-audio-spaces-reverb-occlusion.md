# 109 — Audio Spaces: Reverb, Occlusion & Ambience Layers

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

> Owner (BOUNDARIES): how places sound — reverb zones, audio
> occlusion, ambience layering, interior/exterior transitions.
> 14 music/SFX/buses, 43 interiors, 99 surface response,
> 102/72 atmosphere state. Scout gap 2026-12-28: "occlusion
> audio" in 0 files. [Canon] [Proposal]. Listening verdict
> is Neonyne's gate.

## 0. Verdict
[Proposal] Every space has an acoustic signature Elyra can
learn: plaza open, shrine stone-quiet, ford water-forward.
Few zones, authored, crossfaded — no per-wall simulation.

## 1. Rules
- Closed zone set per area (interior stone/wood, street,
  plaza, orchard/field, water edge, ruin, sanctuary): one
  reverb preset + ambience layer stack each (14 buses own mix).
- Transitions crossfade on zone boundaries with hysteresis
  (43 enter/exit states); never hard-cut ambience or music.
- Occlusion is authored simplification: behind-building/wall
  = low-pass + level step for emitters, not raycast-per-source;
  gameplay-critical audio (telegraphs, aggro) never occluded
  below audibility (07 fairness).
- Ambience layers follow state: day/night/weather (72, later),
  corruption presence (73), town life (47); sanctuary ambience
  is quiet safety (95), corruption never in plaza [Canon].
- Budget: pooled emitters, distance culling (08/14); phone
  speaker first, headphones second.

## 2. Chapter 1 slice
Plaza, street, orchard, ford, shrine interior, sanctuary:
six signatures, one walk demonstrates all.

## 3. Ticket checklist
Zone map + presets · boundary crossfade audit · critical-audio
occlusion test · state-layer table · Neonyne listening pass.

## 4. Gates (NOT RUN)
AS1 zone signatures distinct · AS2 no hard cuts · AS3 critical
audio audible · AS4 budget pooled/culled · AS5 plaza law ·
AS6 Neonyne listening verdict.
