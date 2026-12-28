# 93 — Crafting, Alchemy & Repair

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

> Owner (BOUNDARIES): making/repairing things. 78 cooking/food,
> 71 items, 19 economy, 82 vendors/services, 79 restoration.
> Scout gap 2026-12-27: alchemy in 0 files, crafting scattered.
> [Canon] [Proposal]. NOT RUN.

## 0. Verdict
[Proposal] Crafting is care, not a second job: few authored recipes,
known sources, made at places with people. No gear crafting
[Canon], no grind, no random quality rolls, no inventory tetris.

## 1. Rules
- Outputs: consumables (71), restoration materials (79), gifts/
  quest items (13), repair of town things — never weapons/armour.
- Recipes learned from people/places (like Alba's soup, 78), not
  bought in bulk; each recipe names its teacher in data (56).
- Ingredients: gathered/bought/grown with visible sources (45/82);
  no rare-drop farming; vendor fallback for basics at fair price.
- Alchemy = Maren's plant healing path [Canon arc]: poultices/
  tonics with authored effects (76 statuses), taught over chapters.
- Repair: Elyra helps repairers (82) — shard precision as verb,
  town state improves (79); her own body repairs at sanctuary (92),
  never a repair bill.
- UI: one screen, make-max, undo before leaving (16/82 pattern).

## 2. Chapter 1 slice
No crafting menu. Alba soup (78) + help repairer one job (79)
plant the verbs; system opens Ch2+ if playtest wants it.

## 3. Ticket checklist
Recipe/teacher table · source audit · no-grind check · alchemy
effects vs 76 · repair state deltas · UI flow.

## 4. Gates (NOT RUN)
CR1 no gear/grind · CR2 sources visible · CR3 recipes taught ·
CR4 economy sane (19) · CR5 UI one-screen · CR6 playtest wanted.
