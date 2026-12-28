# 115 — Update Staggering & Tick Budgets

> Locks: BOUNDARIES PB-D1–PB-D15 (HD-2D 256×384, RED telegraphs, gl_compatibility, Android-only).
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
  spatial-index upkeep ≤0.5 ms (steady upkeep only — cell activation bursts are 20's ≤1/1.5/2 ms by tier and shed staggered work that frame); audio logic ≤1.0 ms (109).
  Per-system figures are ceilings, not simultaneous entitlements:
  total staggered (non-combat) work ≤2.5 ms in any frame is the
  binding aggregate (ceilings sum above it; shed order below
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
