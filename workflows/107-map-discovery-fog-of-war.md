# 107 — Map Discovery & Fog of War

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

> Owner (BOUNDARIES): what the map knows — revealed areas,
> landmark discovery, marker memory, fast-travel knowledge.
> 46 map UX/markers, 21 world/gating, 80 secrets, 95 sanctuary
> travel. Scout gap 2026-12-28: "fog of war/map fog" in
> 0 files. [Canon] [Proposal].

## 0. Verdict
[Proposal] The map remembers where Elyra has been, not where
the game wants her to go. Discovery is memory, not a checklist
of unexplored percentages.

## 1. Rules
- Reveal by presence: entering a named area reveals its outline
  + name; landmarks reveal on sight-line discovery (80), not
  on proximity ping. No reveal-by-quest-marker.
- Fog hides geography, never safety information already earned:
  visited sanctuaries stay known and travel-eligible (95/46);
  unvisited sanctuary shows only after discovery.
- Marker memory: player-placed markers persist (46); authored
  objective markers follow marker-mode law (Full/Direction/Off)
  and never reveal fog by themselves.
- Early-visit law holds [Canon §36]: seeing a later area sets
  only early-seen flags; map reveal does not unlock its story,
  hosts, or fast travel (East pass closed till Ch10).
- No completion % for fog; region name + visited state only.
  Spoiler control: unrevealed names stay hidden (13).

## 2. Chapter 1 slice
Briarford revealed by walking it; Millow/Veywatch named on
arrival; shrine ≠ sanctuary on the map (95).

## 3. Ticket checklist
Reveal triggers per area · discovery sight-lines · save/
rehydrate of revealed set (20) · early-visit audit · marker-
mode interaction test.

## 4. Gates (NOT RUN)
MF1 reveal=presence only · MF2 sanctuary knowledge correct ·
MF3 no fog completion % · MF4 early-visit no story unlock ·
MF5 spoiler names hidden · MF6 save round-trip.
