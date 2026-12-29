# 107 — Map Discovery & Fog of War

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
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
- Early-visit law holds [Canon §36] under D28 no borders: Elyra can
  walk into/around later areas (sealed gates are `sealed_by_story`
  interactables only, walk-around-able; no border/wall ring, no
  story-flag load gate — the old "East pass closed till Ch10" border
  reading is superseded). Seeing/visiting a later area reveals its
  geography by presence and sets early-seen flags; map reveal does
  not unlock its story, hosts, or fast travel — quest refusal +
  band scaling teach the route instead.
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

## 5. Worked example — Chapter 1 discovery walk [Proposal]

Walk §2 through §1; presence and sight-lines, never markers,
decide what the map knows:

| Moment | Knowledge state after | System truth |
|---|---|---|
| Elyra walks Briarford | Briarford outline + name revealed by presence | reveal follows where she has been; unexplored corners stay fog, with no completion % shown (§1) |
| Arrival at Millow / Veywatch | each name appears on arrival, hidden before | unrevealed names stay hidden (13); an objective marker pointing there reveals no fog by itself (46 renders, 107 knows) |
| Battlefield sanctuary discovered | the 1 Ch1 sanctuary becomes known and stays travel-eligible (95/46) | visited sanctuary knowledge is safety information already earned — fog never re-hides it |
| Briarford/Banner Road shrine visited | shrine may be known as a visited place; **no sanctuary knowledge is set** | shrine ≠ sanctuary: its status is a proposal pending LEDGER D4 (open), and no sanctuary ID is seeded for it here or in save data (95) |
| Later area entered early (walked around its sealed gate) | outline/name revealed by presence + early-seen flag | D28: traversal was open, the sealed interactable stays refused until its flag; early-visit law [Canon §36]: no story, host, or fast-travel unlock follows from visiting it |

Pass reading: the map is a memory of the walk — every revealed
name can be traced to presence or a sight-line, and nothing
unearned (sanctuary status, story, travel) leaks through fog.

## 6. Failure modes & recovery

- **Marker reveals fog:** an authored objective marker, quest
  ping, or proximity trigger uncovers geography → MF1 defect;
  markers render knowledge (46), they never create it.
- **Shrine seeded as sanctuary:** the Briarford/Banner Road
  shrine gains a sanctuary ID, travel eligibility, or sanctuary
  icon before LEDGER D4 is decided → §2 defect; remove the seed
  and keep shrine ≠ sanctuary until the decision lands (95).
- **Early visit unlocks / fog as border:** seeing a later area sets
  story, host, or fast-travel state → MF2 defect [Canon §36]; keep
  only the early-seen flag, never backfill unlocks from reveal.
  Conversely, fog/unrevealed state must never block traversal or
  loading (D28) — unrevealed is unknown, not closed.
- **Spoiler by label:** an unrevealed area or landmark name is
  readable through fog, tooltip, or marker text → MF2 defect
  (13); hide the name, not just the geography.
- **Checklist creep:** a fog completion %, unexplored counter,
  or discovery reward pressure appears → §0/§1 defect; region
  name + visited state only, discovery stays memory.
- **Forgotten map:** revealed set or visited-sanctuary knowledge
  fails to round-trip save/load, or fog re-covers earned safety
  information → MF3 defect (20); persist the knowledge state,
  never re-derive it from quest state.

## 7. Evidence bundle (what unblocks MF1–MF3)

Filed together per claim: reveal-trigger table per Ch1 area
naming presence/sight-line source for each reveal; marker-mode
interaction test record showing objective markers reveal no fog
(46); early-visit audit showing early-seen flags with no story/
host/fast-travel unlock and unrevealed names hidden; shrine
audit showing no sanctuary ID or travel eligibility seeded for
the Briarford/Banner Road shrine while LEDGER D4 remains open;
and save/load round-trip record for the revealed set plus
visited-sanctuary knowledge (20). Name the build/commit the
records came from. Until that bundle exists for a gate, its
verdict stays **NOT RUN** (§4) — a reveal table alone passes
nothing.
