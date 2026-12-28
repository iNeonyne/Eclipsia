# 118 — Pooling & Allocation Discipline

> Locks: BOUNDARIES PB-D1–PB-D15 — HD-2D 256×384 8/16, 12 shards separate, navy violation, RED telegraphs, gl_compatibility, pitch −35.264°, mobile-only Android.
> Owner: object-pool + allocation discipline ONLY. Residency/shader warm-up/hitch = 113 (pointer). Neighbours: 15 VFX, 100 projectiles, 106 feedback, 40 coding. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order) — exact pointer, variants are defects. Tool status: BOUNDARIES.
> Gates: NOT RUN (2026-12-28) until run; owner = 118 maker; unblock = named evidence in body.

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
- Caps from worst-view budgets (08): pool exhausted =
  oldest/lowest-priority recycled per kind rule, logged in
  dev (84) — never silent growth, never crash (104).
- Zero allocation in hot loops: no per-frame arrays/strings/
  closures in combat/VFX/feedback paths (40); queries (117)
  and events (116) obey the same rule. Hitch/residency = 113.
- Ownership: pool owns lifetime; borrowers never free,
  never hold references past return (stale-ref = 104 log).

## 2. Chapter 1 slice
Pools for projectiles/telegraphs/feedback in (Elyra's 12 shards
are persistent separate sprites, 70/121 — never pooled/spawned)
Briarford combat pocket, warm-up list, exhaustion drill.

## 3. Ticket checklist
Kind catalogue + caps · reset contracts + dirty tests ·
warm-up manifest · exhaustion policy per kind · alloc
audit of hot paths · stale-reference guard.

## 4. Gates (NOT RUN)
NOT RUN as of 2026-12-28; unblock = evidence named below.
PO1 no instantiate/free in combat (alloc audit of hot paths) · PO2 reset verified by dirty-state test per kind; stale-ref guard logs to 104 · PO3 exhaustion recycles per rule, never grows/crashes; caps from 08 worst view. Owner: 118 maker, independent code QC. NOT RUN.
