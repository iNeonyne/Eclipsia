# 118 — Pooling & Allocation Discipline

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: object-pool + allocation discipline ONLY. Residency/shader warm-up/hitch = 113 (pointer). Neighbours: 15 VFX, 100 projectiles, 106 feedback, 40 coding. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 118 maker; unblock = body evidence.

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
- Warm-up timing/manifest = 113 (pointer); 118 only requires
  pools pre-filled to cap before first use in an area.
- Caps from worst-view budgets (08) inside the D27 guides (no
  hard RAM cap — pool residency over guide is WARN debt to
  optimise, not a cap-FAIL by itself): pool exhausted =
  oldest/lowest-priority *eligible* instance recycled per kind rule, logged in
  dev (84) — never silent growth, never crash (104). Active RED telegraphs and other gameplay-critical instances are never recycled mid-life; if none is eligible, the kind rule must shed the new request visibly in dev log, not steal a live telegraph (PB-D5/15).
- Zero allocation in hot loops: no per-frame arrays/strings/
  closures in combat/VFX/feedback paths (40); queries (117)
  and events (116) obey the same rule. Hitch/residency = 113.
- Ownership: pool owns lifetime; borrowers never free,
  never hold references past return (stale-ref = 104 log).

## 2. Chapter 1 slice
Pools for projectiles/telegraphs/feedback in the Briarford combat
pocket, warm-up list, exhaustion drill. (Elyra's Dual daggers are
persistent separate sprites, 70/121 — never pooled/spawned.)

## 3. Ticket checklist
Kind catalogue + caps · reset contracts + dirty tests ·
warm-up manifest · exhaustion policy per kind · alloc
audit of hot paths · stale-reference guard.

## 4. Gates (NOT RUN)
NOT RUN as of 2026-12-28; unblock = evidence named below.
PO1 no instantiate/free in combat (alloc audit of hot paths) · PO2 reset verified by dirty-state test per kind; stale-ref guard logs to 104 · PO3 exhaustion recycles per rule, never grows/crashes; caps from 08 worst view. Owner: 118 maker, independent code QC. NOT RUN.

## 5. Worked example, failure modes, evidence [Proposal]

### Worked example [Proposal] — Briarford combat pocket
- Before combat is reachable, the area warm-up (113 pointer)
  pre-fills each catalogue kind in §1 to its 08-derived cap;
  Elyra's Dual daggers stay persistent on their separate
  combat-only layer and outside every pool (70/121; idle hidden,
  0 floating crystals, LEDGER D24/D26 — there is no shard pool).
- A telegraph is acquired, shown RED per PB-D locks, then
  returned; on return its target/status fields are cleared, and
  on next acquire the reset contract runs again before any
  borrower writes new state.
- A projectile burst exhausts its pool mid-fight: the §1
  per-kind recycle rule reuses the eligible instance, the event
  is logged for dev review (84), and play continues — no new
  instantiation, no silent cap growth, no crash path (104).
- Floating text and drops follow the same acquire/reset/return
  shape through their own owners (106/101); borrowers hold no
  reference past return.

### Failure modes [Proposal]
- Dirty reuse: a returned enemy/projectile keeps prior status
  (76) or target (77) and acts on stale state next acquire.
  Catch: dirty-state test per kind, not visual spot-check.
- Borrower frees or retains: double-return, use-after-return,
  or a borrower freeing pool-owned lifetime. Catch: stale-ref
  guard logging to 104; ownership review against §1.
- Hot-loop allocation creep: per-frame arrays/strings/closures
  re-enter combat, query (117), or event (116) paths and hitch
  only under worst view. Catch: allocation audit of hot paths
  (PO1), with residency/hitch diagnosis owned by 113.
- Cap treated as suggestion: exhaustion grows the pool or drops
  gameplay-critical telegraphs silently. Catch: exhaustion
  drill per kind proving recycle rule + dev log (PO3).
- Uncatalogued kind: a new spawner bypasses §1's closed list.
  Catch: catalogue entry in this file before implementation.

### Evidence pack (NOT RUN)
NOT RUN as of 2026-12-28. To unblock PO1–PO3, attach: kind
catalogue with cap source (08), reset contract + dirty-state
test output per kind, warm-up manifest reference (113),
exhaustion-drill log showing recycle without growth/crash,
hot-path allocation audit, and stale-reference guard log (104).
No performance figure is claimed here; any future number must
come from that captured evidence, under PB-D1–PB-D15 locks.
