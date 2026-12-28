# 95 — Sanctuary System & Services

> Locks: BOUNDARIES PB-D1–PB-D15 (HD-2D 256×384, RED telegraphs, gl_compatibility, Android-only).
> Owner: this file owns sanctuary system+closed service list (96 healing, 92 death, 46 travel UX, 78 cooking/rest). Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 95 maker; unblock = body evidence.

## 0. Verdict
[Canon] Sanctuary = white-crystal safety, respawn and fast-travel
node. It is a promise the game never breaks: inside, Elyra is safe
and can recover; outside, the world is dangerous again.

## 1. Rules
- Closed service list (owned here; mechanics by pointer): activate/
  discover, rest+heal (96), Ch1 cooking station (78), save point (20),
  respawn anchor (92), sanctuary-to-sanctuary travel (46), authored
  cleanse/resonance beats (73/13). Adding a service (shop, storage,
  crafting station) is a scope decision, not a sanctuary ticket.
  Vendors/shops → 82; sanctuary keeper is not a vendor.
- Safety: no enemy aggro, telegraph, hazard or corruption inside
  the authored radius [Proposal]; enemies leash/reset at the edge
  (17), never camp the exit. Corruption never in Briarford plaza
  [Canon]; white crystal = Elyra/sanctuary only [Canon].
- Ledger counts authored cleansings only [Canon §36]; early visits
  set `flag_early_*_seen` only, never story credit (66).
- Sanctuary vs shrine [Proposal — pending studio/LEDGER.md
  queue item LEDGER D4, sanctuary IDs unresolved; do not seed corpus
  either way until it closes]: a shrine (e.g. a demoted Banner
  Road site, if that is the ruling) would be a landmark/trace,
  not a respawn/travel node — never blur the two in map icons
  or dialogue (46/13) once ruled.
- Activation is witnessed in-world (light, sound, journal entry),
  not a menu unlock; repeat visits are quiet and skippable (55).
- Spacing/density numbers stay in 21; layout in 06; this file owns
  only what a sanctuary does and guarantees.

## 2. Chapter 1 slice
Exactly 1 Ch1 sanctuary: battlefield wake (teaches safety/respawn/
cooking). [Proposal, pending LEDGER D4 above] A Briarford shrine,
if ruled a shrine, is a landmark only — not respawn/travel/heal
node, and carries no white-crystal/sanctuary language unless D4
rules it a sanctuary (white crystal = Elyra/sanctuary, PB-D5;
SN4 tests the proposal once ruled). No fast-travel network
in Ch1.

## 3. Ticket checklist
Service matrix per sanctuary · safety radius + leash test · ledger
flag audit · shrine/sanctuary icon split (BLOCKED on LEDGER D4 —
do not seed icons/IDs either way) · activation staging/skip.

## 4. Gates (NOT RUN)
Owner: 95 maker; checker ≠ maker (independent code QC for code/proof; art look = Neonyne, no art-QC gate). NOT RUN as of 2026-12-28; unblock = evidence named below.
SN1 0 aggro/telegraph/hazard inside radius (log) · SN2 ledger authored-only (data audit: 0 runtime-added entries) · SN3 respawn anchor = battlefield sanctuary in Ch1 · SN4 (BLOCKED on LEDGER D4 ruling, §1 — not a plain NOT RUN) shrine grants 0 sanctuary services · SN5 exit not camped (leash test) · SN6 save integrity = 20 SAV2/SAV3 (owner gate, pointer only — no duplicate criterion).
