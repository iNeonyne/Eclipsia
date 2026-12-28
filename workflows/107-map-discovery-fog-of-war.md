# 107 — Map Discovery & Fog of War

> Locks: BOUNDARIES PB-D1–PB-D15 (HD-2D 256×384, RED telegraphs, gl_compatibility, Android-only).
> Owner: what the map knows (reveal/discovery/knowledge state) ONLY. Map UX, markers, fast-travel UI = 46 (pointer, not duplicated here). Neighbours: 21 gating, 80 secrets, 95 sanctuary. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 107 maker; unblock = body evidence.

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
- Markers/fast-travel UI/marker modes = 46 (pointer only).
  107 supplies only the knowledge state 46 renders; authored
  objective markers never reveal fog by themselves.
- Early-visit law holds [Canon §36]: seeing a later area sets
  only early-seen flags; map reveal does not unlock its story,
  hosts, or fast travel (East pass closed till Ch10).
- No completion % for fog; region name + visited state only.
  Spoiler control: unrevealed names stay hidden (13).

## 2. Chapter 1 slice
Briarford revealed by walking it; Millow/Veywatch named on
arrival; exactly 1 Ch1 sanctuary (battlefield, 95) — Briarford/
Banner Road shrine ≠ sanctuary, its status is a proposal pending
LEDGER D4, and no sanctuary ID is seeded for it (95).

## 3. Ticket checklist
Reveal triggers per area · discovery sight-lines · save/
rehydrate of revealed set (20) · early-visit audit · marker-
mode interaction test.

## 4. Gates (NOT RUN)
NOT RUN as of 2026-12-28; unblock = evidence named below.
MF1 reveal = presence/sight-line only; objective markers never reveal fog (46 interaction test) · MF2 early-visit sets no story/host/fast-travel unlock; unrevealed names hidden · MF3 revealed set + sanctuary knowledge round-trip save/load. Owner: 107 maker, independent code QC. NOT RUN.
