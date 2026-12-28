# 103 — Encounter Spawning, Aggro & Reset

> Owner (BOUNDARIES): encounter lifecycle (spawn/aggro/leash/
> reset). 17 enemy behaviour, 07 combat rules, 87 dynamic
> events, 21 placement. Scout gap 2026-12-28: spawn in 63
> files, leash in 8, no lifecycle owner. [Canon] [Proposal].

## 0. Verdict
[Proposal] Encounters are authored scenes with a lifecycle,
not enemies sprinkled on a map: dormant -> alerted -> engaged
-> resolved/reset, always readable and always escapable.

## 1. Rules
- Spawn authored per encounter (06/21): composition inside caps
  [Canon] <=6 enemies/<=3 telegraphs; spawn-in is telegraphed
  (rise/gather tell), never pop-in behind the player.
- Aggro: sight/hearing radii + alert propagation capped to the
  encounter group (17 perception numbers); sanctuary radius is
  a hard aggro break (95 safety promise).
- Leash: enemies return/reset past authored boundary; reset
  restores HP/positions and clears status (76), so kiting to a
  sanctuary is a valid retreat, never an exploit farm (101).
- Waves only where authored with a breather beat; total count
  visible in design data (56), no endless spawners in Ch1.
- Resolved encounters stay resolved per save flags (66/20);
  respawn only via authored dynamic events (87) or rest cycle.
- Boss/arena locks follow 18/97: doors seal visibly, exit
  shortcut opens on resolve, death reset = 92 sanctuary return.

## 2. Chapter 1 slice
Ford remnant encounter: dormant pair, alert tell, leash at
ford banks, resolved flag, no respawn on revisit.

## 3. Ticket checklist
Lifecycle state table · spawn-tell audit · aggro/sanctuary
break test · leash/reset test · wave budget data · save-flag
persistence test.

## 4. Gates (NOT RUN)
EN1 no pop-in/unfair spawn · EN2 caps hold incl. waves · EN3
sanctuary break works · EN4 leash reset clean · EN5 resolved
persists · EN6 retreat always possible.
