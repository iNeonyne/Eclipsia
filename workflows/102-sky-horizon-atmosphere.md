# 102 — Sky, Horizon & Atmosphere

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

> Owner (BOUNDARIES): sky/horizon/fog backdrop contract.
> 24 lighting look, 72 weather/day-night, 52 renderer cost,
> 21 region identity, 30 palette. Scout gap 2026-12-28:
> "skybox" in 0 files, fog/backdrop scattered, no owner.
> [Canon] [Proposal]. Visual only, no new gameplay.

## 0. Verdict
[Proposal] The horizon sells the region before any prop does:
one authored sky state per region/phase, layered backdrop
silhouettes, fog matched to sky — never a default blue void.

## 1. Rules
- Closed sky states per region (21 identity axes): gradient +
  sun/moon disc + cloud band + 2-3 backdrop silhouette layers
  (cross-game horizon models reuse, registry-checked).
- Fog colour = horizon colour, density capped so telegraphs,
  landmarks and the sanctuary crystal stay readable (07/24);
  fog never hides a required tell or objective.
- Day/night is roadmap-later (72): sky states are authored
  keyframes now, interpolation later; no dynamic sky sim in Ch1.
- Colour law [Canon]: white crystal/sanctuary only, purple
  corruption skies only where corruption is authored, never
  Briarford plaza; region sky differs in >=2 of hue/value/cloud/
  silhouette, not hue alone (21 variety law).
- Cost (52): backdrop = merged static meshes/gradient shader,
  <=3 draw calls per view; no volumetric clouds on mobile.
- Interior/underground swaps to authored dark backdrop (43),
  never leftover outdoor sky through a roof gap.

## 2. Chapter 1 slice
West morning sky + battlefield haze variant + shrine clear
state; backdrop hills/treeline layers behind Briarford.

## 3. Ticket checklist
Sky-state table per region · fog/telegraph read test ·
backdrop draw-call count · plaza colour audit · interior swap
test · phone-size capture review.

## 4. Gates (NOT RUN)
SK1 region read from sky alone · SK2 fog hides no tell ·
SK3 <=3 backdrop draw calls · SK4 colour law held · SK5
interior swap clean · SK6 day/night keyframes ready for 72.
