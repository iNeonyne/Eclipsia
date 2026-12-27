# OW-3 — Sanctuary network completion (Chapter 1 / West)

Status: **candidate, headless-verified; device/playtest NOT RUN.**
Canon: gdd §30 (Neonyne, 2026-12-27) — sanctuaries are the
respawn/rest/repair/skill-reset/fast-travel network; fast travel
sanctuary-to-sanctuary only, free, never in combat or dungeon boss
rooms. Roadmap: handoff doc 06 §4.6 (density: one per settlement
cluster plus route sanctuaries, death re-travel ≤ ~2 min).

## Benchmarks (≥3, lessons applied)

- **Elden Ring (sites of grace):** discovered-only destination
  list, free, travel refused while enemies are engaged / in boss
  arenas. Applied literally.
- **Genshin Impact (waypoints, mobile):** proves a dense waypoint
  network works at phone scale; rejected its travel-from-anywhere
  map selection — §30 requires standing at a sanctuary, and the
  map must never teleport (ui-systems-specs).
- **Breath of the Wild (shrines):** discovery is the unlock, no
  cost, no checklist tease of undiscovered nodes. Applied:
  undiscovered sanctuaries have no menu row at all.

## What was wired

`SanctuaryService.TryFastTravel` already held the §30 logic; it
had no Presentation caller and the sanctuary menu showed a locked
"shrines remember you" row. Now:

- `Assets/Gameplay/Sanctuary/SanctuaryTravelModel.cs` (pure):
  discovered-only rows with honest disabled reasons, main-row
  label/enabled, player-facing refusal text, `Attempt()` delegating
  to the service as sole authority.
- `Assets/Presentation/PauseMenu.cs`: real fast-travel page —
  84-unit touch rows, armed second tap to confirm (UI spec),
  refusal message line, paging for the whole-game network.
- `Assets/Presentation/GreyboxBootstrap.cs` (integrator hooks
  only): catalogue from authored POI names, per-frame context
  (current sanctuary / combat / boss room / QC-03 hold), and the
  streaming-gated transition — `PrepareTeleport` + view-cell pins,
  fade, commit hard-cut only when `ViewReady`, 4 s abort with no
  state mutated (the service is first called at commit).
  Arrival mirrors rest exactly: heal, sanctuary reset, difficulty
  boundary, autosave at the safe point, banner/audio bundle.
- `SanctuaryService.TryFastTravel(..., moveRespawn)` mirrors
  `Rest(moveRespawn)` (QC-03): refusal order and gating unchanged.

## Refusal matrix (all headless-tested)

| Case | Result |
|---|---|
| Destination undiscovered | No menu row; direct attempt → `NotDiscovered` |
| Destination unknown/unregistered | `UnknownSanctuary` |
| Not standing at a (discovered) sanctuary | Rows disabled, reason shown; attempt → `NotAtSanctuary` |
| In combat (any pack Alert/Combat, or boss engaged) | Rows disabled; attempt → `InCombat` |
| In boss room (clearing, remnant alive) | Rows disabled with boss-arena line; attempt → `InCombat` gate |
| Same sanctuary | "You are here" row; attempt → `SameSanctuary` |
| Travel-disabled shrine (story-sealed) | Row disabled, "does not answer yet"; attempt → `TravelDisabledHere` |
| Destination streaming not ready in 4 s | Abort under fade, banner reason, **no state mutated** |
| State changes during transition | Service re-judges at commit; refusal banner, no mutation |

Every refusal mutates nothing (no heal, no respawn move, no
discovery) — asserted in tests. Travel is free: no cost field
exists anywhere in the path.

## Death-respawn hold pre-boss (QC-03) preserved

Resting at the Banner Road Shrine before the remnant is broken
already healed/discovered without moving the death point from the
First Sanctuary. Fast travel now honours the same hold: travelling
First → Banner pre-boss succeeds and heals, the row and arrival
banner say the rest point is held, `LastSanctuaryId` stays
`sanctuary`, and death afterwards still returns to the First
Sanctuary (end-to-end test). Autosave safe position mirrors the
held rest (held sanctuary point), so quit/reload cannot smuggle
the respawn move either. Post-boss, banner arrival moves respawn
normally (Alba leg).

## Scope ledger

Sanctuaries: **2 used / 3 West cap** (15 whole-game, 3/region);
per-chapter cap ≤2 new already consumed by Ch.1's two. This ticket
authors **no** new sanctuary, POI, prop, enemy, dialogue or Ch.2
content; no ground/telegraph/ProductionArt files touched.

## Third sanctuary — proposal only (not authored)

The network hole is the south-west. Straight-line distance to the
nearest existing sanctuary (run speed 5.2 u/s; routes are longer):
Briarford 24 u from Banner, Veywatch 34 u from First, **Millow
71 u from First** (84 u from Banner) — the only settlement cluster
with no sanctuary, against doc 06 §4.6. Graves (50 u) and the
corruption-front southern approach are also served from there.

**Proposed:** `sanctuary_millow`, "Millow Shrine", just inside
Millow's east fence entry near the authored signpost
(`signpost_millow`, −33, −27.5), respawn point ≈ (−33.5, −29.5),
radius 3, band 0 — on the grain-yard lane, clear of Tomas's marker
(−39.5, −28.5) and the well lane, visible on entry as the
settlement's landmark pull. It completes a First–Banner–Millow
triangle over the West's three settlement clusters.

**Why not now:** authoring it in Ch.1 would exceed the per-chapter
sanctuary cap (≤2 new, both used) and spend the West's last slot
(3/3 = 100% cap) before independent QC of the current two. Author
it in the first West-revisit chapter (or by explicit cap swap),
with greybox walk-test, enemy-home separation check (no pack homes
in Millow today; graves guard is 40 u east), shrine prop/precinct
at 256 PPU, and a WestMapSelfTests count update 2 → 3. Rejected
alternative: Veywatch/Aldenmere-approach shrine — that staging
belongs to Ch.2 (Gate-Widow), and Veywatch is already 34 u served.

## Known gap outside this ticket's files

`CandidateIntegrationView.DrawMap` hardcodes both sanctuary
markers (lines ~504–505) regardless of discovery, which leaks
undiscovered sanctuaries against the discovered-only marker rule.
Fix (map owner): plumb discovered sanctuary ids like
`ClearedPacksProvider` and draw a marker only when discovered.
Not touched here per file ownership.

## Evidence

- `[ran: Tools/run_self_tests.sh SanctuarySelfTests → PASS]`
  (compile-all assemblies + suite; baseline was green before edits).
- Mutation spot-check: forcing `moved = true` in `TryFastTravel`
  turned the suite red (held-travel + death-return checks), then
  reverted. Tests prove the hold, not just cover it.
- NOT RUN: Unity PlayMode, device/POCO, uncoached playtest,
  visual capture of the menu page. Candidate until independent QC.
