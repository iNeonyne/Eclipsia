# 115 — Update Staggering & Tick Budgets

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: per-system update scheduling (tick rates/time-slicing/ms budgets). Neighbours: 08/52 perf, 17 AI, 47 NPC, 86 wildlife, 119 fixed tick. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 115 maker; unblock = body evidence.

## 0. Verdict
[Proposal] Nothing ambient updates every frame by default.
Every system declares a tick rate and an ms budget; work is
spread across frames so no single frame pays for everything.

## 1. Rules
- **Rates + ms budgets [Proposal, 60 FPS = 16.7 ms frame;
  prove worst-view on device]:** Elyra/combat/RED telegraphs
  every physics tick 60 Hz, never staggered (0.45 s tell floor,
  07), budget ≤3.0 ms; engaged enemies (≤6 alive) 60 Hz ≤1.5 ms — tick rate is not
  attack permission: attack-token pool 1 Ch1 / 2 standard / 3 late
  (07/17; ≤3 telegraphs is the separate ceiling);
  alerted enemies 20 Hz, dormant 5 Hz, combined ≤0.4 ms;
  ambient NPCs 10 Hz near / 4 Hz neighbour ring ≤0.3 ms;
  wildlife 8 Hz / 2 Hz ≤0.2 ms; VFX logic ≤1.0 ms; streaming/
  spatial-index upkeep ≤0.5 ms (steady upkeep only — cell activation bursts are 20's ≤1/1.5/2 ms by tier and shed staggered work that frame; streaming eligibility is proximity-only, never story-flag gated, LEDGER D28); audio logic ≤1.0 ms (109).
  Tick/ms budgets are frame-cost ceilings, not a RAM cap: memory
  follows the D27 guides (no hard cap, over-guide = WARN debt).
  Per-system figures are ceilings, not simultaneous entitlements:
  total staggered (non-combat) work ≤2.5 ms in any frame is the
  binding aggregate — staggered work = alerted/dormant + ambient +
  wildlife + VFX logic + streaming/spatial upkeep + audio logic
  (their ceilings sum to 3.4 ms, above the aggregate; shed order below
  enforces the aggregate, TB1 measures aggregate + ceilings);
  over-budget shed order: wildlife → ambient → dormant →
  alerted rate, never combat/telegraph/Elyra. Move speed
  4.5 m/s and 200 ms input buffer are never tick-quantised.
- Stagger by stable slot: entity id mod N frames, assigned at
  spawn (103), never all-on-frame-0; slot survives save/load.
- Budgets measured in dev build (84) profiler overlay;
  a system with no measured number has no budget claim.
- Distance rings reuse chunk rings (20/113): full rate in
  current chunk, reduced in neighbours, frozen beyond —
  frozen ≠ deleted; state resumes without pop (47).
- No catch-up spiral: a missed slot runs once with clamped
  delta, never replays backlog; long hitches stay 113's log.
- Determinism boundary: staggered systems are presentation/
  ambient only; anything replay-checked (119) ticks fixed.

## 2. Chapter 1 slice
Briarford rate table (combat full, townsfolk/wildlife
staggered), slot assignment at spawn, budget overlay (84).

## 3. Ticket checklist
Rate/budget table · slot assignment + save stability ·
distance-ring freeze/resume · over-budget shed order ·
frame-spike comparison before/after (113 log).

## 4. Gates (NOT RUN)
NOT RUN as of 2026-12-28; unblock = evidence named below.
TB1 rate/ms table (§1) held worst view in profiler; combat/telegraphs never staggered · TB2 slots spread (no frame-0 pile-up), stable across save/load · TB3 freeze/resume beyond neighbour ring with no pop; missed slot = one clamped run. Owner: 115 maker, independent code QC. NOT RUN.

## 5. Worked examples (illustrative; §1/§4 win on conflict)

### 5.1 Reading a profiler frame (TB1)
Report per-system ceilings and the binding aggregate on separate
lines, never substituted: Elyra/combat/RED telegraphs ≤3.0 ms at
60 Hz (never staggered), engaged enemies (≤6 alive) ≤1.5 ms,
alerted/dormant combined ≤0.4 ms, ambient NPCs ≤0.3 ms, wildlife
≤0.2 ms, VFX logic ≤1.0 ms, streaming/spatial upkeep ≤0.5 ms
(steady only; cell-activation bursts are 20's, and shed staggered
work that frame), audio logic ≤1.0 ms (109) — all inside the
16.7 ms frame at 60 FPS, with total staggered (non-combat) work
≤2.5 ms as the binding aggregate. Worked reading: every ceiling
green but aggregate over 2.5 ms = TB1 FAIL; ceilings are not
simultaneous entitlements (§1). Shed in §1 order (wildlife →
ambient → dormant → alerted rate), never combat/telegraph/Elyra,
then re-measure the same worst view. Attack-token pool
(1 Ch1 / 2 standard / 3 late, 07/17) and the ≤3-telegraph ceiling
are separate limits — a 60 Hz tick is not attack permission.

### 5.2 Slot spread + save/load (TB2)
Spawn a Briarford crowd; list slot = entity id mod N assigned at
spawn (103). Pass reading: work spread across frames, no
frame-0 pile-up, and the same entity keeps its slot after
save/load. All entities ticking on the spawn frame, or slots
re-rolled on load, is TB2 FAIL even if average ms looks fine.
Move speed 4.5 m/s and the 200 ms input buffer are never
tick-quantised — quantising either to a staggered rate is a §1
breach, not a budget saving.

### 5.3 Freeze/resume + missed slot (TB3)
Walk an ambient NPC/wildlife entity beyond the neighbour ring
(20/113): full rate in current chunk, reduced in neighbours,
frozen beyond. Return: state resumes without pop (47), frozen ≠
deleted. Force a hitch so a slot is missed: it runs once with
clamped delta, never replays backlog; the hitch itself is
113's log, not a catch-up debt here. Staggered systems stay
presentation/ambient — anything replay-checked (119) ticks fixed.

## 6. Failure modes

| Failure | Symptom | Root cause to check first | Gate |
|---|---|---|---|
| Ceilings summed as entitlement | Aggregate >2.5 ms, each system "in budget" | §1 aggregate ignored; shed order not applied | TB1 |
| Combat staggered to save ms | Telegraph/Elyra update skipped a tick | Shed order inverted; 0.45 s tell floor (07) at risk | TB1 |
| Tick rate = attack permission | More attackers than token pool allows | 60 Hz engaged tick conflated with 1/2/3 token pool (07/17) | TB1 |
| Frame-0 pile-up | Spike on spawn frame, idle frames after | Slot not id mod N at spawn (103) | TB2 |
| Slot re-rolled on load | Spread changes after save/load | Slot not persisted with entity | TB2 |
| Frozen = deleted / pop on return | Entity resets or jumps on re-entry | Ring freeze (20/113) discards state; resume rule (47) broken | TB3 |
| Catch-up spiral | Hitch followed by backlog replay frames | Missed slot replayed instead of one clamped run | TB3 |
| Budget claimed unmeasured | Rate table cited with no profiler number | §1: no measured number = no budget claim (84 overlay) | TB1 |
| Replay logic staggered | 119 replay diverges by frame timing | Determinism boundary (§1) crossed | TB1 |

## 7. Evidence template (copy per ticket)

```text
115 evidence — <ticket> — <date> — maker: <name> — independent QC: <name, not maker>
Tree/commit: <hash>   Device/build: <device, dev build id (84)>
  Worst view: <area/camera/encounter state measured>
TB1 profiler capture: <path; per-system ms vs §1 ceilings AND
  staggered aggregate vs ≤2.5 ms, separate lines; combat/
  telegraph/Elyra at 60 Hz unstaggered Y/N; shed order exercised
  if over budget>
TB2 slots: <spawn list id→slot; frame distribution; slot after
  save/load for sampled entities>
TB3 rings: <entity walked current→neighbour→beyond→return;
  rates observed; resume pop Y/N; missed-slot clamped run log>
Verdicts: TB1 <PASS|FAIL|NOT RUN> TB2 < > TB3 < >
  (PASS needs the measured capture above on the stated device/
  view; editor-only or average-frame numbers do not close TB1)
```
