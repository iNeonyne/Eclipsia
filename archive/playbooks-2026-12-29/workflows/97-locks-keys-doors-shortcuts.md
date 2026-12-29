# 97 — Locks, Keys, Doors & Shortcuts

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: this file owns door/gate states+shortcuts (21 macro gating, 71 key items, 80 secrets). Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 97 maker; unblock = body evidence.

## 0. Verdict
[Canon] Gating is diegetic and soft (LEDGER D28, no borders):
a sealed gate locks its interactable/shortcut, not the world —
Elyra can walk around sealed town gates, and the answer is
story, a key, or a route, never a border/wall ring, an
invisible wall, a story-flag region-load gate, or a minigame.

## 1. Rules
- Door states are authored data: open / closed / locked-by-key /
  sealed-by-story (interactable/shortcut only, LEDGER D28) /
  shortcut-barred-from-this-side; state saves (20) and is
  flag-audited (66). One writer per door.
- No borders (LEDGER D28): `sealed_by_story` never blocks
  traversal around a gate, never makes a region load-ineligible
  (proximity load only, BOUNDARIES), and early arrival is
  exploration — quest beats refuse early/out-of-order progress
  (66), danger/band scaling teaches the route; nothing here
  adds a border ring to make a seal feel real.
- Soft-lock law: a key is never behind its own door; a consumed
  key is never needed again; quest keys cannot be sold/dropped
  (71/82). Validator walks key-before-door reachability (66).
- Tell before touch: lock, seal, bar or damage reads at gameplay
  zoom before the prompt (42); sealed ≠ locked ≠ secret (80) —
  different silhouettes, sounds and journal wording (13).
- Shortcuts unlock from the far side and stay open; one-way drops
  (85) pair with a return route or sanctuary, never a trap.
- Enemies/NPCs respect door state in pathing (17); a door never
  becomes a combat exploit (kite-through-door) by accident (07).
- Occlusion/roof fade around doors stays 43; this file owns state
  and fairness, not rendering.

## 2. Chapter 1 slice
Exactly 2 Ch1 *gated* doors/interactables: Veywatch sealed gate
(sealed-by-story interactable, walk-around open per LEDGER D28) + 1
Briarford shortcut (barred-from-this-side). The 3 hero in-place
interiors (43, BOUNDARIES) are not gated/locked doors and are not counted here (walk-in threshold vs door prompt = open decision in 43 §14/§15). 0 key hunts, 0 lockpicking.

## 3. Ticket checklist
Door-state schema · key reachability validator · tell silhouettes ·
shortcut pairing audit · enemy pathing test · save-state test.

## 4. Gates (NOT RUN)
Owner: 97 maker; checker ≠ maker (independent code QC for code/proof; art look = Neonyne, no art-QC gate). NOT RUN as of 2026-12-28; unblock = evidence named below.
LK1 (DEFERRED — 0 key hunts/keys in Ch1, §2; validator leg runs with first key) validator: 0 key-behind-own-door · LK2 states save/reload (test log) · LK3 sealed/barred tells distinct (DEFERRED leg: locked tell — no locked door in Ch1) in phone-zoom capture (shape+sound) · LK4 shortcut stays open after reload · LK5 0 kite-through-door in combat test · LK6 0 invisible-wall gates, border/wall rings, or story-flag load gates in map audit + walk-around-the-sealed-gate and proximity-load proof (LEDGER D28).

## 5. Worked example, failure modes, evidence [Proposal]

### Worked example [Proposal] — sealed gate and barred shortcut
- Elyra reaches the Veywatch sealed gate (§2): its silhouette,
  sound and journal wording read as sealed-by-story before any
  prompt (42/13), so the player understands the gate interactable
  waits on story progress, not a key hunt — Ch1 has none (§2).
  She can still walk around it into the open region (LEDGER
  D28); early arrival sets no story flag and loads by proximity.
- Later, from the far side of the Briarford shortcut, Elyra
  lifts the bar; the door state flips from
  shortcut-barred-from-this-side to open under its single
  writer, saves (20), and stays open on return and reload.
- The hero interiors are untouched by this example: they are
  not gated doors (§2), and their threshold-vs-prompt question
  stays with 43, not decided here.
- Enemies path around both states (17); neither door becomes a
  kite-through-door combat exploit (07).

### Failure modes [Proposal]
- Sealed reads as locked (or secret): player hunts for a key
  that does not exist. Catch: LK3 sealed/barred tell capture at
  phone zoom, shape+sound; the locked tell leg stays DEFERRED
  until a locked door exists (§4).
- Shortcut re-bars on reload, or a one-way drop strands Elyra
  with no return route/sanctuary. Catch: LK4 reload test and
  the §1 shortcut-pairing audit.
- Border creep: a wall ring, invisible wall, or story-flag
  load gate is added to make a seal block traversal (LEDGER
  D28 defect). Catch: LK6 map audit + walk-around proof.
- Two writers fight over one door state, or state is lost on
  save/reload. Catch: one-writer rule (§1) and LK2 test log.
- Key-before-door soft-lock in future content: a key behind
  its own door, or a consumed key needed again. Catch: LK1
  validator — DEFERRED while Ch1 has no keys (§2/§4); it runs
  with the first key, not before.

### Evidence pack (NOT RUN)
NOT RUN as of 2026-12-28. To unblock LK2–LK6, attach:
door-state schema, save/reload test log, sealed/barred tell
capture (shape+sound), shortcut pairing audit, enemy-pathing
and kite-through-door combat test, and invisible-wall/border
map audit with walk-around + proximity-load proof (LK6). LK1 and the LK3 locked-tell leg remain DEFERRED as
tagged in §4. No asset is approved or included by this
section; PB-D1–PB-D15 locks apply.
