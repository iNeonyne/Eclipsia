# 95 — Sanctuary System & Services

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

> Owner (BOUNDARIES): sanctuary as a system — activation, closed
> service list, safety rules, cleanse ledger. 21 spacing, 06 map
> type, 92 respawn, 46 travel UX, 78 rest, 73 cleanse rules.
> Scout gap 2026-12-27: sanctuary in 76 files, no owner row.
> [Canon] [Proposal]. No new services = no scope growth.

## 0. Verdict
[Canon] Sanctuary = white-crystal safety, respawn and fast-travel
node. It is a promise the game never breaks: inside, Elyra is safe
and can recover; outside, the world is dangerous again.

## 1. Rules
- Closed service list: activate/discover, rest+heal (96/78), save
  point (20), respawn anchor (92), sanctuary-to-sanctuary travel
  (46), authored cleanse/resonance beats (73/13). Adding a service
  (shop, crafting station, storage) is a scope decision, not a
  sanctuary ticket.
- Safety: no enemy aggro, telegraph, hazard or corruption inside
  the authored radius [Proposal]; enemies leash/reset at the edge
  (17), never camp the exit. Corruption never in Briarford plaza
  [Canon]; white crystal = Elyra/sanctuary only [Canon].
- Ledger counts authored cleansings only [Canon §36]; early visits
  set `flag_early_*_seen` only, never story credit (66).
- Sanctuary vs shrine: a shrine (e.g. demoted Banner Road) is a
  landmark/trace, not a respawn/travel node — never blur the two
  in map icons or dialogue (46/13).
- Activation is witnessed in-world (light, sound, journal entry),
  not a menu unlock; repeat visits are quiet and skippable (55).
- Spacing/density numbers stay in 21; layout in 06; this file owns
  only what a sanctuary does and guarantees.

## 2. Chapter 1 slice
Battlefield wake sanctuary teaches safety/respawn; Briarford shrine
+ floating white crystal is the town anchor. No fast-travel network
needed beyond the authored pair.

## 3. Ticket checklist
Service matrix per sanctuary · safety radius + leash test · ledger
flag audit · shrine/sanctuary icon split · activation staging/skip.

## 4. Gates (NOT RUN)
SN1 safety radius holds · SN2 ledger authored-only · SN3 respawn/
travel anchor correct · SN4 shrine never acts as sanctuary ·
SN5 exit not camped · SN6 save integrity (20).
