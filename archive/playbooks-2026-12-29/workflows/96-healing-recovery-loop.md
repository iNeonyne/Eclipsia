# 96 — Healing & Recovery Loop

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: this file owns healing sources/cadence (95 sanctuary, 82/93 flask-charge refill, 71 flask item, 48 cap numbers). Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 96 maker; unblock = body evidence.

## 0. Verdict
Healing LOCKED: sanctuary rest (full) + limited draughts (field,
capped) only. Route-planning resource, not a spam button; never free
inside a RED telegraph (07).

## 1. Rules
- Closed source list (exactly 2): sanctuary rest (95, full heal) and
  limited draughts [48 owns cap numbers (Ch1 2–3 charges there); 71 item;
  refill at sanctuary/table/vendor (82) or by alchemy (93; Ch1 leg
  is sanctuary/table/vendor only, alchemy refill DEFERRED — 93 CR6)
  — same charges, no stockpile]. Meals/inn food = buff only, 0 HP (78/82).
  Maren refills/authorises draughts (93) — not a third heal source. New source = scope
  decision (48).
- Ultimate self-damage [Canon; ultimate itself DEFERRED to Ch8,
  49/70 — no Ch1 ultimate] must not be trivially refunded by
  the next heal; cost/cadence maths stay in 48, this file owns
  which sources may repay it and when.
- Field healing has a cost beyond the item: time, position or
  interrupt risk [Proposal]; never usable to erase a telegraph
  already committed (07 floor 0.45 s). Dash-cancel, if adopted
  (48 §5.6), = partial heal or refund + lockout, never silent
  full consumption for zero healing.
- Anti-softlock: at 1 HP with no consumables, a survivable route
  back to a sanctuary always exists; death (92) is the floor,
  never a stuck save. That route is never closed by a border/wall
  ring or story-flag load gate (D28 open soft gating, BOUNDARIES
  pointer): a `sealed_by_story` lock on the route needs a named
  alternate path at authoring time.
- Status cleanse is separate from HP (76): sanctuary rest clears
  statuses (78 §4/76), meals never heal or cleanse; bitterleaf (71)
  is the field cleanse. Rest is not a general cure-all beyond 76 rules.
- Enemy/NPC healing is roster/AI design (61/17), not this loop;
  protect-objective NPC recovery is 98.

## 2. Chapter 1 slice
Battlefield sanctuary teaches full heal; first draught taught after
first real damage (carry cap shown); Second Bowl meal teaches buffs,
explicitly not healing.

## 3. Ticket checklist
Source matrix (2 sources) · ultimate-refund audit (48) · interrupt rule ·
1-HP route test · cleanse-vs-heal split · flask-charge cap audit (71/82/93).

## 4. Gates (NOT RUN)
Owner: 96 maker; checker ≠ maker (independent code QC for code/proof; art look = Neonyne, no art-QC gate). NOT RUN as of 2026-12-28; unblock = evidence named below.
HL1 exactly 2 sources in data audit · HL2 draught cannot erase committed telegraph (07 log) · HL3 (DEFERRED to Ch8 ultimate unlock; no Ch1 leg) ultimate cost not refunded by next heal (48) · HL4 1-HP no-draught route to sanctuary survivable · HL5 flask charge cap/refill points agree across 71/82/93/96 · HL6 draught interrupt/cost logged in combat test.

## 5. Worked examples (illustrative; §1/§4 win on conflict)

### 5.1 Source audit walk (HL1/HL5)
1. List every HP-restoring path found in data/code; each row must
   resolve to sanctuary rest (95) or a limited draught (71 item,
   cap numbers in 48 — Ch1 2–3 charges there).
2. A meal/inn row showing HP >0 (78/82: buff only, 0 HP), a Maren
   row restoring HP directly (93: refills/authorises draughts, not
   a third source), or an alchemy refill claimed for Ch1 (93 CR6:
   DEFERRED; Ch1 leg is sanctuary/table/vendor, 82) each fails
   HL1/HL5 as written — fix the row, do not widen §1 to fit it.
3. Cross-check the same charge cap/refill points in 71/82/93/96;
   any disagreement is HL5 FAIL until the owning file (48 for cap
   numbers) is the one changed and the others re-read against it.

### 5.2 Committed telegraph + draught (HL2/HL6)
Enemy RED telegraph commits (07 floor 0.45 s); Elyra starts a
draught inside it. Pass reading: the heal does not erase the
committed telegraph — its time/position/interrupt cost (§1) is
visible in the combat log, and a dash-cancel, if adopted
(48 §5.6), resolves as partial heal or refund + lockout, never
silent full consumption for zero healing. A log showing full
heal landed with no cost/interrupt entry is HL2/HL6 FAIL, not a
generous draught.

### 5.3 1-HP route + cleanse split (HL4)
At 1 HP, no draughts: walk the route back to a sanctuary using
only §1's guarantee. Pass = survivable route exists; death (92)
is the floor, a stuck save is the failure. Separately: sanctuary
rest clears statuses (78 §4/76), bitterleaf (71) is the field
cleanse, meals neither heal nor cleanse — a meal clearing a
status, or rest curing beyond 76 rules, breaks the split.

## 6. Failure modes

| Failure | Symptom | Root cause to check first | Gate |
|---|---|---|---|
| Third heal source creeps in | Meal/Maren/NPC row restores HP | §1 closed list (exactly 2) bypassed; new source needs scope decision (48) | HL1 |
| Stockpile via refill points | Charges exceed cap after table/vendor/alchemy | Refill adds instead of refilling same charges; cap owner is 48 | HL5 |
| Ch1 alchemy refill claimed | Draught refilled by alchemy in Ch1 | 93 CR6 DEFERRED leg treated as live | HL5 |
| Draught erases telegraph | Full heal inside committed RED, no cost logged | Interrupt/time/position cost (§1) not implemented or not logged | HL2/HL6 |
| Dash-cancel eats charge | Charge consumed, zero healing, no refund/lockout | 48 §5.6 resolution not honoured | HL6 |
| Ultimate refunded trivially | Next heal repays ultimate self-damage in full | Source/cadence maths (48) vs §1 repayment rule; DEFERRED to Ch8, no Ch1 leg | HL3 |
| 1-HP softlock | No survivable sanctuary route, no draughts | Anti-softlock route (§1) broken by placement/encounter change | HL4 |
| Cleanse/heal conflation | Meal cleanses, or rest cures beyond 76 | Cleanse split (76/71/78) merged into HP loop | HL1 |

## 7. Evidence template (copy per ticket)

```text
96 evidence — <ticket> — <date> — maker: <name> — independent QC: <name, not maker>
Tree/commit: <hash>   Build/device: <build id / device or headless>
HL1 source matrix: <path; every HP-restoring row → sanctuary rest
  (95) or draught (71); meal rows 0 HP; Maren refill-only>
HL2/HL6 combat log: <path; committed RED telegraph (07) + draught
  attempt; cost/interrupt entry; dash-cancel resolution if any>
HL3 ultimate-refund audit (48): <DEFERRED to Ch8 / audit path>
HL4 1-HP route: <start point, route walked, draughts = none,
  outcome; capture/log path>
HL5 cap/refill agreement: <71/82/93/96 values as read; cap owner 48;
  Ch1 refill points sanctuary/table/vendor only>
Cleanse split: <rest clears per 76; bitterleaf field cleanse;
  meal neither heals nor cleanses — evidence path>
Verdicts: HL1 <PASS|FAIL|NOT RUN> HL2 < > HL3 < > HL4 < > HL5 < > HL6 < >
  (PASS needs the evidence above filled; a data read alone does
  not close HL2/HL4/HL6, which need the logged/walked run)
```
