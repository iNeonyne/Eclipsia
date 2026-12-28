# Gate 1A / roadmap audit — 2026-12-28 (lane C, read-mostly)

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


Playbooks (finder): 58-qc-quality-control, 10-roadmap-studio-process;
roles 11-test-qc, 02-design-roadmap, 01-coordinator. Canonical criteria:
handoff doc 06 §5 (G1A-G 11 items, G1A-P 7 items); studio P-phases:
03-ROADMAP-P0-P1.md (P1 exit 7 items, P2 exit 6 items). Mirror was
byte-identical to doc 06 at audit (sha256 96a30d59…7279, both files).

## Headline (honest)

- **Gate 1A: 0/2 passed = 0%. Criteria fully PASS: 0/18** (0/11 G1A-G,
  0/7 G1A-P). Partial headless evidence exists under several items;
  partial ≠ PASS (58: NOT RUN/BLOCKED on a required item = not passed).
- **Chapter 1: NOT READY.** Device/listening/playtest/Neonyne verdicts
  NOT RUN. No APK/BUILT proof on current tree.
- P0 re-baseline done, P1 skeleton/greybox built, P2 slice partial,
  P3 not done, P4–P6 not started — but **P1 exit gate itself is not
  passed** (fresh-tester touch run + Android smoke on named phone both
  NOT RUN), so "P1 done" means skeleton built, not gate passed. Same
  for P2: no fresh-player finish, no device perf, no measured unit
  costs, no post-mortem/decision recorded.
- Gate1A↔P-phase mapping (03 §1) is still **proposed, not approved/
  recorded in doc 06** — two vocabularies still run in parallel (risk R8).

## Evidence verified from files (not brief claims)

- Code QC 2026-12-27 (`QC-CODE-ALL-ASPECTS-2026-12-27.md`, independent):
  import PASS, Autowork 259/5718/0, main headless PASS; leak hygiene
  FAIL inside exit (10,524 orphans); device/APK/listening/visual/
  playtest NOT RUN; consumable UNDECIDED; Ch2 dialogue gap confirmed.
- Cycle6 independent QC 2026-12-28 (STATUS + doc06 changelog +
  KNOWN_ISSUES KI-02): Autowork 296/11124/0, culled plaza 164 draws
  (≤180), residency 74.9 MiB (≤80 hard, >64 target), headless Ch1
  playthrough 25/25 (teleports between beats), shipped RGBA
  364.1→131.1 MiB. Gate 1A 0/2.
- Cycle7 (IMPROVEMENT_LOG 2026-12-28, maker/integrator log — not yet
  independent QC, not yet in STATUS/doc06 at audit): route walk with
  real Input+move_and_slide, no teleports, PASS (dialogue/boss still
  programmatic, HP topped); residency 37.15 MiB (≤64 target PASS),
  all-shipped 57.39 MiB; Autowork 291/11054/0 that run (suite count
  moved vs cycle6 — moving tree); perf worst culled 82/180 draws;
  capture inspected. BUILT/DEVICE/listening NOT RUN.
- Town finish 2026-12-28 (STATUS): captures
  `your_files/briarford_town_whole.png` + `_plaza.png` on disk,
  127 placements, capture PASS, candidate only.
- Elyra candidates: VRoid-base 38,148 tris (`your_files/vroid-elyra-base/
  README.md`: idle/walk/dash, Blazium import/device NOT RUN, look
  verdict pending) and parallel integrated 99,712 tris
  (`your_files/elyra-vroid-parallel/integrated/README.md`: validator
  QC FAIL on budgets, 8.3× body budget; import/device NOT RUN).
  Neither is integrated as the in-game body or final.
- Tricks adoption (`TRICKS-ADOPTION-2026-12-28.md`): MultiMesh/
  visibility/occlusion/streaming/pooling verified in tree; TRK1–TRK3
  tickets open, device FPS (TRK3) NOT RUN.
- Absent at audit: placeholder inventory file, border register /
  cadence heatmap / uncoached probe diary, APK in project root,
  frozen-tree Q-1 green rerun (doc06: Q-1 RED, Unity-era figures).

## G1A-G (greybox) — per criterion

| # | Criterion (doc06 §5) | Verdict | Why |
|---|---|---|---|
| G1 | Fresh-save playthrough wake→boss→meal, any-order West, no soft-lock | NOT RUN | Headless 25/25 + route-walk PASS are programmatic (dialogue/boss scripted, HP topped); no fresh-save human run, any-order roaming unproven |
| G2 | Open-region proof, marker-off legibility, POI p90 ≤45 s, no invisible walls | NOT RUN | Q-8 exit artefacts absent (no border register/heatmap/probe) |
| G3 | Collision/sorting walk-test every prop, camera all directions, seams | NOT RUN | Route walk PASS is one route; every-prop/camera/seam matrix not run |
| G4 | Dual Blades+Dawnbrand only, Form hidden, ult floor 1 HP, 200 ms buffer, telegraphs readable | FAIL | Ult floor/buffer code PASS, but 3 forms integrated (scope vs CF-1 unreconciled) and telegraph readability at phone size NOT RUN |
| G5 | Save/sanctuary suite (§8) passes | NOT RUN | Code round-trip PASS in tests; §8 suite + corpus green not evidenced |
| G6 | Truth ladder clean, 30/60/120 same outcomes, Q-1 green frozen | FAIL | Autowork PASS on moving tree; Q-1 RED, no frozen rerun, FPS-equivalence NOT RUN |
| G7 | APK packaging proof (BUILT + install/smoke) | NOT RUN | BUILT NOT RUN; only stale proof APK in history |
| G8 | Touch layout reachable, safe area, mirror | NOT RUN | HUD capture fits (cycle7); no touch/device run |
| G9 | Placeholder inventory + uncoached diary | NOT RUN | Neither artefact exists |
| G10 | Q-8 West-opening exit | NOT RUN | See G2 |
| G11 | Q-14 corpus seeded + Q-9 Signature placeholder-readable | FAIL | Q-14 pins stale (`dawnbrand` vs `dawnbrand_arc`, D4 IDs, KI-13); signature constants/palette in code, measured drawn=strike + readability NOT RUN |

## G1A-P (production) — per criterion

| # | Criterion | Verdict | Why |
|---|---|---|---|
| P1 | Placeholder inventory zero, shipped sets final/candidate listed | FAIL | Town/Elyra/cast all candidate; Elyra not integrated; strictly-final 0 |
| P2 | Production audio listened on POCO speaker+headphones | NOT RUN | Listening verdict NOT RUN (Neonyne gate) |
| P3 | Readability: one cast family, telegraph shape truth phone size | NOT RUN | No phone-size/grayscale proof; Q-3 shape truth unmeasured in 3D |
| P4 | Device proof §9 (thermal soak, sustained FPS, streaming, residency, touch) | NOT RUN | No device run at all |
| P5 | Q-9 final, Q-10 compression decided, Q-11 budget on device, Q-12 streaming Android, Q-14 corpus green | NOT RUN | Headless residency now ≤64 target (cycle7, maker log); device legs all NOT RUN; Q-10/Q-12 undecided/unproven |
| P6 | Q-13 lower-tier or claim downgraded | BLOCKED | No Helio G99-class device/run; claim must stay POCO-class-only (and POCO itself NOT RUN) |
| P7 | Neonyne POCO playtest verdict | NOT RUN | Neonyne gate, not yet possible (no build sent; publish/send needs go) |

## Doc drift found (fix in ticket 1, not silently here)

- Doc06 STATE digest still describes the 2D integrator cycle
  (205 tests, pure-2D direction text, strictly-final contradictions
  10 vs 0 across header/§5) while STATUS/cycle6–7 describe the 3D
  game. Doc06 changelog is current to cycle6; STATE/§5 queue are not
  reconciled to 3D (Q-2/Q-4/Q-5 are 2D-art items).
- STATUS headline/progress still say "vertical slice not yet built"
  and omit cycle7; research counts in Done section lag headline syncs.
- This audit updates only: this file, a doc06 changelog line + mirror,
  and a STATUS audit bullet. No gate/asset status upgraded.

## Next 5 tickets (ranked, owners, dependencies)

1. **GATE-MAP-01 — Approve Gate1A↔P1/P2 mapping + reconcile doc06
   STATE/§5 to 3D** (Owner: Lead E / role 02; QC: role 11 ≠ maker).
   Decide CF-1 scope (Dual-only vs 3 forms in slice), retire/rewrite
   2D Q-items, fix strictly-final wording, record mapping in doc06
   then mirror. Dep: none. Blocks honest % reporting for everything.
2. **TRUTH-01 — Frozen-tree truth rerun** (Owner: role 11 Test/QC;
   maker lanes freeze). Freeze tree, rerun import/Autowork/playthrough/
   residency/perf on the frozen revision, sign results; resolve
   296-vs-291 suite-count drift and Autowork exit leaks. Dep: ticket 1
   criteria; blocks G6 and any gate verdict.
3. **SLICE-01 — P2 slice completion pack** (Owners: Lead A town,
   Lead B combat, Lead D cast/audio/UI; QC role 11). Integrate chosen
   Elyra candidate (maker checks + Neonyne look verdict), placeholder
   inventory, Q-8 border register + cadence heatmap, telegraph
   drawn=strike measurement. Dep: Elyra pick (Neonyne identity gate);
   blocks G2/G3/G9/G10, P1/P3.
4. **BUILT-01 — Android export + BUILT read-back, prepare device pack**
   (Owner: role 12 Performance/Release; QC role 11). Matching Blazium
   templates, ARM64 APK read-back (hash/version/signer), install/smoke
   evidence plan; **no send/publish without Neonyne go**. Dep: ticket 2
   frozen tree; blocks G7, P4, P7.
5. **PLAY-01 — Fresh-tester + uncoached probe** (Owner: role 11;
   facilitator ≠ maker). Move→dash→fight→kill unguided on touch,
   marker-off open-region probe, diary filed. Dep: tickets 3+4
   (playable slice build on phone); blocks P1-exit, G1/G2/G9, P2-exit.

Then: device soak/streaming (Q-11/Q-12 device legs, TRK3), listening
pack (Neonyne), Q-13 lower-tier (BLOCKED, claim downgraded), Q-14
corpus re-pin (D4 decision), consumable-model decision.
