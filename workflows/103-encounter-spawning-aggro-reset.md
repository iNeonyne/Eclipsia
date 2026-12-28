# 103 — Encounter Spawning, Aggro & Reset

> Locks: BOUNDARIES PB-D1–PB-D15 (HD-2D 256×384, RED telegraphs, gl_compatibility, Android-only).
> Owner: encounter lifecycle (spawn/aggro/leash/reset). Neighbours: 17 behaviour, 07 combat, 87 dynamic events, 48 balance (pointer only). Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 103 maker; unblock = body evidence.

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
NOT RUN as of 2026-12-28; unblock = evidence named below.
EN1 caps hold incl. waves (≤6 enemies, ≤3 telegraphs) + no spawn behind player in encounter audit · EN2 sanctuary aggro-break + leash/reset clean in headless test · EN3 resolved state persists save/reload, retreat always possible. Owner: 103 maker, independent code QC; evidence: test log. NOT RUN.

## 5. Worked example — Ford remnant lifecycle [Proposal]

Walk the §2 slice through §1; the state, not proximity alone,
decides what the encounter may do next:

| State | Trigger / authored data | Player experience / system truth |
|---|---|---|
| Dormant | authored pair placed per encounter data (06/21, 56) | visible before contact; no spawn-in needed, so nothing pops in behind Elyra |
| Alerted | sight/hearing per 17 perception numbers; alert tell shown | propagation stays inside the encounter group; the tell gives a retreat choice before engagement |
| Engaged | combat begins inside authored boundary | composition incl. any authored waves stays ≤6 enemies / ≤3 telegraphs [Canon]; telegraphs are RED (PB-D5), shape+colour |
| Leashed / reset | Elyra crosses authored boundary or enters sanctuary radius | sanctuary is a hard aggro break (95); reset restores HP/positions and clears status (76), so retreat is valid and never a farm (101) |
| Resolved | encounter cleared; save flag set (66/20) | stays resolved on revisit; respawn only via authored dynamic event (87) or rest cycle, never by re-entering the area |

Pass reading: Elyra can always read the state, always leave,
and a resolved ford stays resolved — difficulty comes from the
authored fight, not from surprise spawns or reset exploits.

## 6. Failure modes & recovery

- **Pop-in behind the player:** spawn-in without a rise/gather
  tell, or outside the authored composition → EN1 defect;
  re-author placement/tell (06/21), never widen aggro to hide it.
- **Alert leaks past the group:** propagation chains into a
  neighbouring encounter and breaks the ≤6 / ≤3 caps → EN1
  defect; cap propagation to the encounter group (§1, 17).
- **Sanctuary does not break aggro:** enemies pursue into the
  sanctuary radius → EN2 defect against the 95 safety promise;
  sanctuary break wins over perception/alert state.
- **Leash/reset farm:** kiting to the boundary or sanctuary
  leaves damaged enemies, kept status, or repeatable rewards →
  EN2 defect; reset restores HP/positions, clears status (76),
  and pays nothing repeatable (101).
- **Wave without a breather / endless spawner:** authored waves
  chain with no breather beat, or total count is absent from
  design data (56) → §1 defect; no endless spawners in Ch1.
- **Resolved encounter respawns:** save flag (66/20) lost on
  reload/revisit → EN3 defect; fix persistence, never re-clear
  as the recovery path. Boss/arena variant: doors seal
  invisibly or no exit shortcut on resolve → 18/97 defect;
  death reset stays the 92 sanctuary return.

## 7. Evidence bundle (what unblocks EN1–EN3) — NOT RUN

Filed together per claim: encounter audit listing authored
composition incl. waves against ≤6 enemies / ≤3 RED telegraphs
with spawn-tell placement (EN1); headless test log for
sanctuary aggro-break plus leash/reset restoring HP/positions
and clearing status (EN2); save/reload + revisit record showing
resolved state persists and retreat stays possible (EN3).
Name the build/commit each log/capture came from; captures run
under `gl_compatibility` (PB-D6). Blue/navy are allowed colours
(PB-D4) and are not a defect; telegraphs remain RED (PB-D5).
Independent QC covers code/logs only — no independent art-QC
gate (PB-D14); look verdict is the user's. Pixel Snapper is
banned (PB-D13) and forms no part of this evidence. Until that
bundle exists for a gate, its verdict stays **NOT RUN** (§4).
