# 95 — Sanctuary System & Services

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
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
  [Canon]; white = sanctuary/Elyra/Dual dagger crystal (PB-D5).
  The sanctuary crystal is an authored node, not Elyra's ditched
  floating idle crystals/companion (0 idle, LEDGER D24).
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
- No borders (LEDGER D28): the safety radius is an aggro/service
  rule, never a wall, traversal block, or story-flag region-load
  gate. Elyra may enter, leave, and early-visit the surrounding
  region regardless of story state; an unactivated sanctuary
  withholds its services, not the ground around it, and travel
  unlock never gates walking there.

## 2. Chapter 1 slice
Exactly 1 Ch1 sanctuary: battlefield wake (teaches safety/respawn/
cooking). [Proposal, pending LEDGER D4 above] A Briarford shrine,
if ruled a shrine, is a landmark only — not respawn/travel/heal
node, and carries no white-crystal/sanctuary language unless LEDGER D4
rules it a sanctuary (white crystal = Elyra/sanctuary, PB-D5;
SN4 tests the proposal once ruled). No fast-travel network
in Ch1.

## 3. Ticket checklist
Service matrix per sanctuary · safety radius + leash test · ledger
flag audit · shrine/sanctuary icon split (BLOCKED on LEDGER D4 —
do not seed icons/IDs either way) · activation staging/skip.

## 4. Gates (NOT RUN)
Owner: 95 maker; checker ≠ maker (independent code QC for code/proof; art look = Neonyne, no art-QC gate). NOT RUN as of 2026-12-28; unblock = evidence named below.
SN1 0 aggro/telegraph/hazard inside radius (log) · SN2 ledger authored-only (data audit: 0 runtime-added entries) · SN3 respawn anchor = battlefield sanctuary in Ch1 · SN4 (BLOCKED on LEDGER D4 ruling, §1 — not a plain NOT RUN) shrine grants 0 sanctuary services · SN5 exit not camped + radius never blocks traversal/early entry (leash + walk-in/out test, LEDGER D28) · SN6 save integrity = 20 SAV2/SAV3 (owner gate, pointer only — no duplicate criterion).

## 5. Worked examples [Proposal — NOT RUN]
### 5.1 Battlefield sanctuary services (SN1/SN3)
Wake at the sole Ch1 sanctuary (§2): activation witnessed
in-world (§1), then rest+heal (96), cooking station (78),
save point (20) and respawn anchor (92) from the closed
service list — nothing beyond it. Pass reading: no aggro,
telegraph, hazard or corruption inside the authored radius
(SN1 log); death returns Elyra here (SN3). A shop/storage/
crafting addition would be a scope decision, not this ticket
(§1; vendors → 82).
### 5.2 Exit not camped (SN5)
Pull an enemy toward the sanctuary edge: it leashes/resets
at the boundary (17) and does not camp the exit. Pass
reading: Elyra can leave and re-enter without an ambush
waiting on the radius line; safety inside never becomes a
trap at the door, and the radius itself never blocks the
walk in or out (§1, LEDGER D28).
### 5.3 Ledger + LEDGER D4 boundary (SN2/SN4 BLOCKED)
Audit the ledger: authored cleansings only, early visits set
`flag_early_*_seen` only, no story credit (§1, 66) — SN2.
Sanctuary-vs-shrine identity stays OPEN under LEDGER D4
(§1): until it closes, seed no sanctuary/shrine IDs, icons
or white-crystal language either way, and SN4 stays BLOCKED
on the ruling, not a plain NOT RUN (§4). No worked example
here presumes the LEDGER D4 outcome.

## 6. Failure modes
| Failure | Symptom | Root cause to check first | Gate |
|---|---|---|---|
| Safety breach | Aggro/telegraph/hazard inside radius | Radius/leash (17) not enforced | SN1 |
| Exit camped | Enemy waits on the radius line | Leash/reset missing at edge (§1) | SN5 |
| Ledger over-credit | Early visit grants story credit | Runtime-added entry; §36/66 breach | SN2 |
| Service creep | Shop/storage/crafting at sanctuary | Closed list (§1) extended without scope decision | SN1 |
| Wrong respawn anchor | Death returns elsewhere in Ch1 | Anchor not the battlefield sanctuary (§2) | SN3 |
| LEDGER D4 pre-seeded | Shrine/sanctuary IDs, icons or white-crystal language seeded pre-ruling | LEDGER D4 still open; §1/§3 do-not-seed breached | SN4 |
| Keeper as vendor | Sanctuary keeper sells goods | Vendors → 82 (§1) | SN1 |

## 7. Evidence template (copy per ticket)
```text
95 evidence — <ticket> — <date> — maker: <name> — checker: <name, not maker>
Tree/commit: <hash>  Device/build: <device, dev build id>
  Service matrix: <per sanctuary vs closed list (§1); Ch1 = battlefield only (§2)>
SN1/SN5 safety: <inside-radius aggro/telegraph/hazard log; leash/exit test>
SN2 ledger audit: <authored-only check; runtime-added entries count>
SN3 respawn: <death-return anchor observed>
SN4 LEDGER D4: <BLOCKED on LEDGER D4 ruling — no IDs/icons seeded either way;
  test only once ruled>
SN6 save integrity: <20 SAV2/SAV3 verdict ref (pointer only)>
Verdicts: SN1 <PASS|FAIL|NOT RUN> SN2 < > SN3 < > SN4 <BLOCKED-D4>
  SN5 < > SN6 <pointer>
  (NOT RUN until the logs/audit above exist; SN4 cannot pass
  before the LEDGER D4 ruling, whatever the build does)
```
