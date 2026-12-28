# 118 — Pooling & Allocation Discipline

> Owner (BOUNDARIES): object-pool contract — warm-up, reset,
> caps, zero-alloc hot loops. 15 VFX, 100 projectiles,
> 106 feedback, 113 stutter, 40 coding. Scout gap
> 2026-12-28: "pooled" in 27 files, no owner.
> [Canon] [Proposal].

## 0. Verdict
[Proposal] Anything spawned in combat is pooled: acquired,
reset, returned — never instantiated or freed mid-fight.
One pool owner per kind; caps are budgets, not suggestions.

## 1. Rules
- Pooled kinds (closed list): projectiles (100), VFX
  bursts/telegraphs (15), floating text (106), drops (101),
  encounter enemies (103), audio voices (14). New pooled
  kind = catalogue entry here first.
- Reset contract per kind: every field restored on return,
  verified by dirty-state test; a pooled object leaking
  prior state (status 76, target 77) is a defect, not a
  tuning issue. Reset on acquire AND return (belt+braces
  for the fields that hurt).
- Warm-up behind transitions (105/113): pools pre-filled
  to cap for the incoming area; no first-cast allocation.
- Caps from worst-view budgets (08): pool exhausted =
  oldest/lowest-priority recycled per kind rule, logged in
  dev (84) — never silent growth, never crash (104).
- Zero allocation in hot loops: no per-frame arrays/strings/
  closures in combat/VFX/feedback paths (40/113); queries
  (117) and events (116) obey the same rule.
- Ownership: pool owns lifetime; borrowers never free,
  never hold references past return (stale-ref = 104 log).

## 2. Chapter 1 slice
Pools for shards/projectiles/telegraphs/feedback in
Briarford combat pocket, warm-up list, exhaustion drill.

## 3. Ticket checklist
Kind catalogue + caps · reset contracts + dirty tests ·
warm-up manifest · exhaustion policy per kind · alloc
audit of hot paths · stale-reference guard.

## 4. Gates (NOT RUN)
PO1 no instantiate/free in combat · PO2 reset verified
dirty-state · PO3 warm-up covers first use · PO4 exhaustion
recycles, never grows · PO5 zero-alloc hot loops measured ·
PO6 device soak no leak growth (52).
