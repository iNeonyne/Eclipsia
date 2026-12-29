# Ledger — metrics + decision queue (minimal, 2026-12-28)

> The only metrics/decision record. One row per cycle (append, never
> rewrite; corrections are new rows). Blank = NOT RECORDED, never
> estimated after the fact. B-pilot report reads this file.

## 1. Metrics per cycle
| Cycle/date | Accepted tickets | Tokens / accepted | Rework (sent back) | Worst culled draws (/180) | Route walk | Device |
|---|---|---|---|---|---|---|
| ≤cycle5 (to 2026-12-27) | NOT RECORDED | NOT RECORDED | NOT RECORDED | NOT RECORDED | NOT RUN | NOT RUN |
| cycle6 QC 2026-12-28 | NOT RECORDED | NOT RECORDED | 1 FAIL found+fixed (dead 2D playthrough scripts) | 164 plaza (PASS) | headless 25/25, teleports | NOT RUN |
| cycle7 maker log 2026-12-28 | NOT RECORDED | NOT RECORDED | NOT RECORDED | 82 (maker log, QC owed) | no-teleport PASS (maker log) | NOT RUN |
| game cycle1 2026-12-28 (HEAD `123a049`, zero assets) | NOT RECORDED | NOT RECORDED | 1 stale pin found+fixed (127→136); independent code QC PASS | 80 worst static estimate, design tier (renderer NOT RUN) | PASS headless 35/35 no-teleport, scripted | NOT RUN |
| game cycle2 2026-12-28 (HEAD `123a049` + uncommitted lanes, zero assets) | 3 done headless (C2-AUDIO-01, C2-UI-01, C2-QUEST-01; listening/device/human NOT RUN) | NOT RECORDED | interim full suite 516 tests/15 failing asserts fixed by integrator wiring → **520/37,890/0 PASS**; independent QC owed | 82 worst static estimate, design tier (renderer NOT RUN) | PASS headless 35/35 no-teleport, scripted, re-walked post-collision-fix | NOT RUN (APK FAIL config: build-tools 36.1.0 missing) |
| studio cycles 9–10 sync 2026-12-28 (HEAD `6dff073`; local `bcce1f9` awaiting execution-risk go-ahead, not pushed) | D1/D12/D13/D14 decided+applied cycle 9 (maker PASS targeted, independent QC owed) | NOT RECORDED | NOT RECORDED | NOT RECORDED | NOT RUN this sync | NOT RUN |
| cycles 10–11 sync 12 2026-12-28 (HEAD `6dff073`, moving tree) | QC10 PASS targeted; EF9 capture PASS/look NOT RUN; Elyra A/B/C candidates; validator D21; G5/G11 progress, Gate 1A 0/2 | NOT RECORDED | cycle10 suite 602/44,157/1 pre-fix → fix QC PASS; cycle11 maker QC owed | NOT RECORDED | PASS headless scripted 35/35 (cycle10) | NOT RUN |
| cycle12 sync 13 2026-12-28 (HEAD `6dff073`, origin 12 ahead, moving tree) | QC11 PASS targeted; G5 S-10 PASS/S-12 NOT PASS; residency adapter default-off, audit 14/20 FAIL, G6 FAIL; Gate 1A 0/2 | NOT RECORDED | QC11 caught cycle12 adapter compile break, fixed+rerun targeted; full suite 634/44,617/12 telegraph-combat fails | NOT RECORDED | NOT RUN this sync | NOT RUN |
| crystals cycle14 2026-12-28 (D24, moving tree) | crystal companion ditched/paused; idle 0; validators idle-0; weapon forms OPEN, combat not redesigned; candidates non-conforming | NOT RECORDED | NOT RECORDED | NOT RECORDED | NOT RUN this lane | NOT RUN |
| budget cycle13 2026-12-28 (D23, moving tree) | budget/master-size decision applied maker-only: audit 14/20→15/20 FAIL, model 18/18, validators 20+15 tests, residency GDScript 6/29+9/51; independent QC owed | NOT RECORDED | NOT RECORDED | NOT RECORDED | NOT RUN this lane | NOT RUN |
| cycle13 sync 14 2026-12-28 (HEAD `6dff073`, moving tree) | suite green headless 634/44,640/0 maker QC-owed; QC12 PASS as-stated (G6 FAIL/G5 NOT PASS confirmed); halo H0–H4 A/B/C candidates maker PASS/look NOT RUN; Gate 1A 0/2 | NOT RECORDED | 12 stale-pin fails fixed test-only (+23 asserts, none weakened) | NOT RECORDED | NOT RUN this sync | NOT RUN |
| elyra locked cycle15 2026-12-28 (D25, moving tree) | locked refs front-fixed/back-fixed/side-nocore; dark-town previews 1x/2x, crystals 0 (D24); ledger/roadmap/model-sheet synced; look NOT RUN | NOT RECORDED | NOT RECORDED | NOT RECORDED | NOT RUN this lane | NOT RUN |
| cycle15 sync 16 2026-12-28 (moving tree) | Elyra sheet/layers/idle/walk/combat/weapon candidates; D24/D25/D26; QC13 PASS suite green 638/44,710/0; residency FAIL 15/20 914.23 vs 256 G6 FAIL; Gate 1A 0/2 | NOT RECORDED | artist FAILs: walk hand-final FAIL, idle 3-dir/transform only, layers heuristic; shipped manifest idle FAIL expected | NOT RECORDED | NOT RUN this sync | NOT RUN |
| elyra weapon-dual cycle15 2026-12-28 (D26, moving tree) | dual pure-crystal daggers candidate: standalone 512/256 + 11 attack frames composite/weapon-layer/trail, glow/crack variants; validator PASS master+cell (WARN lunge/crouch height+feet-centre); look NOT RUN | NOT RECORDED | NOT RECORDED | NOT RECORDED | NOT RUN this lane | NOT RUN |
| budget cycle16 2026-12-28 (D27, moving tree) | NO hard RAM cap: 12 GB class first, don't use it all, leave headroom; sprites ~512 MiB guide / game ~1.5–2 GB guide, not hard gates; audit hard 12/15 + guide 3/5 WARN (914.23 over guide), model 18/18 S1 town/combat + S2 within guide, GD 6/29+9/51+4/68; maker only, QC owed | NOT RECORDED | NOT RECORDED | NOT RECORDED | NOT RUN this lane | NOT RUN |
| cycle16 sync 17 2026-12-28 (moving tree) | QC15 FAIL/idlefix maker; Elyra colour/layers/8dir-derived/portraits candidates; EF9 capture PASS/look NOT RUN; Gate1A registers G2/G3/G9/G10 NOT PASS; UI sanctuary reachable/S-12 NOT PASS; audio Signature cue candidate; cast candidate validator FAIL; adopt dry-run PASS/not adopted; D27 guide WARN; Gate 1A 0/2 | NOT RECORDED | QC15 FAIL tear 18/36 + 3 README errors; artist FAILs walk hand-final/idle transform/portrait limits/cast validator inherited/Millow-Ford spec-only | NOT RECORDED | NOT RUN this sync | NOT RUN |
| cycle17 prep + QC16/QC17 sync 18 2026-12-28 (moving tree) | QC16 FAIL minor/substantive PASS; Elyra integration prep manifest 41/211 not adopted; QC17 FAIL as stated/manifest PASS exact; Gate 1A 0/2 | NOT RECORDED | QC16 audio endpoint wording; QC17 loader contract/dry-run/residency/shard-blocker defects, fixes+re-QC owed | NOT RUN this sync | NOT RUN this sync | NOT RUN |
| cycle18 sync 19 2026-12-28 (moving tree) | D28 no borders/open soft gating applied maker (test 4/45 PASS, G2/G3/G9/G10 NOT PASS); residency adoption EXECUTED cast+Elyra-body flag-on targeted PASS, audit 14/15 hard+guide 3/5 FAIL (dup 12.54, static 731.23 WARN, S2 163.47), G6 NOT PASS; Elyra colour+layers merged candidate validator PASS/look NOT RUN; Millow/Ford candidates validator FAIL inherited; cast fix 0 per-file FAILs/448, batch FAIL death-subset only; push-prep BLOCKED live tree; Gate 1A 0/2 | NOT RECORDED | independent QC owed all cycle18 lanes; validator subset-rule + baked-shard decisions owed | NOT RUN this sync | NOT RUN this sync | NOT RUN |
| cycle19-20 sync 20 2026-12-28 (moving tree) | cast integrated cycle19 verify PASS/QC19 0 fails/artist candidate PASS-conditional final FAIL; residency audit 15/15 hard PASS duplicate 1.29/static 947.98 WARN/S2 163.47 G6 NOT PASS; Millow/Ford cycle20 candidate validator PASS not integrated, enemy atlas-alpha+older-4 FAIL; Elyra 8-dir/portrait/weapon candidates validator PASS look NOT RUN; town recapture 42/42 PASS; systems targeted PASS full suite INCOMPLETE timeout; lazybind FAIL; Gate 1A 0/2 final art 0 | NOT RECORDED | independent QC owed cycle19-20 lanes; full-suite import/quiet rerun owed | NOT RUN this sync | NOT RUN this sync | NOT RUN |
| B-pilot cycle (next) | record | record | record | record | record | record or NOT RUN |

Residency: cycle6 74.9 MiB and cycle7 37.15 MiB are **superseded** —
they counted a partial `.import` set. Frozen-tree truth rerun
2026-12-28 (`ead539c`): worst resident **1,368.15 MiB pre-import /
2,063.85 MiB post-import vs 80 hard / 64 target, FAIL 7/13** (7/15
after audit hardening, same FAILs); alternate Elyra sets ~1,012 MiB
co-shipped, 63 missing `.import`, 49 mipmapped 2D pages, 52 pages
>2048, duplicate waste 123.23 MiB. G6 stays FAIL; fix is D13.
Autowork: cycle 2 full suite **PASS 520 tests / 37,890 passing
asserts / 0 failing / 0 SCRIPT ERROR** after integrator wiring
(HEAD + uncommitted lanes, moving tree diff-hash bound; frozen
rerun C2-TRUTH-02 still owed; 249 ObjectDB exit leaks remain).
Supersedes release lane interim 516/37,811/15 failing (lane-
interaction, fixed — not order dependence), cycle-1 frozen
408/35,600/1 stale pin, and 296/11,124 / 291/11,054. Residency
cycle-2 audit 8/15, worst still 2,063.85 MiB vs 80 hard, FAIL.
APK export **FAIL (config)**: build-tools 36.1.0 required, only
34.0.0 installed, no licences dir, adb blocked; no APK produced.
Audio registry 19→80 events wired in `main_3d` by integrator;
audio lane's own tests were scratch-harness (real-tree NOT RUN by
that lane), full-suite PASS above is the real-tree evidence;
listening NOT RUN. Town collision PASS headless (136 placements);
character audit FAILs (Alba/Maren/Nia + enemy 8-dir unwired, shard
countability; navy elsewhere no longer FAIL per D21). Route PASS is headless/scripted
only — fresh human playthrough, device, listening, Neonyne
verdicts NOT RUN. Cycle 9: D13 apply worst resident 914.23 MiB, audit 11/15, local APK 139.2 MiB not sent, G6 FAIL; D1 flask + D12 grant path + D14 heraldry applied, maker PASS targeted, independent QC owed; residual navy no longer FAIL (D21, blue allowed). Local `bcce1f9` (cycles 2–8, 173 files, zero asset files) awaiting execution-risk go-ahead — do not push. Gate 1A 0/2, Chapter 1 NOT READY, device NOT RUN. Committed
Playbook counts 119/16/27 + 132 routes; parallel `workflows/` wave
mid-sync uncommitted (excluded from cycle-2 commit), not cited.
Cycles 10–11 (synced cycle 12): independent QC10 PASS targeted
(flask fix save02 3/34 + d1 8/148; Elyra A metrics 256×384/43/7.71%/
12/blue-core; full/frozen NOT RUN); EF9 capture PASS 56/56 + 6/6
sheets, look NOT RUN; Elyra B/C candidates maker PASS (validator PASS,
B feet WARN), A/B/C none final; validator D21 maker PASS (candidate
PASS, C2-NAVY-01 retired, QC owed); residency audit reproduces
914.23 MiB 11/15 FAIL, model S2+ASTC4 40.87 / mixed 56.59 PASS-T
(arithmetic only), ASTC4 recommendation pending Neonyne; Gate 1A 0/2,
G5 blockers S-10/S-12, G11 blockers pose/cue/phone/D4/QC/frozen.
Evidence `evidence/{qc,ef9-recapture,gate1a,residency}-cycle10/`,
`evidence/{gate1a,residency,validator,elyra-pixel-bc}-cycle11/`.

Cycle 12 (synced cycle 13): QC11 PASS targeted (fast-travel/Signature
10/323 + boss 10/5,810, planner 6/29 + model 18/18, validator 13+17,
Elyra B/C metrics, C dress-gold 279≠278); gate1a-cycle12 maker QC owed
(save02 3/40, new 7/62, 8-file regression PASS, full NOT RUN by lane;
S-10 separation PASS headless, S-12 NOT PASS); residency-cycle12 maker
QC owed (adapter default-off, ≤3 archetypes, audit 14/20 FAIL 914.23,
full 634/44,617/12 telegraph-combat fails moving tree). Gate 1A 0/2,
G6 FAIL, device/look NOT RUN. Decision pack cycle 13:
`DECISION-PACK-CYCLE13-2026-12-28.md`, evidence `evidence/decisions-cycle13/`.

Cycle 13 Elyra lock update (Neonyne, 2026-12-28; LEDGER **D22**):
core = **short BLUE SPINE core on the upper back, 3 segments**
(supersedes chest core — no chest core); **NO ear units** (ear
choice resolved none); **purple inside lining only** — recorded
exactly; literal implication is purple scarf is now out (a scarf is
not inside lining), **scarf ambiguity flagged for Neonyne, no
replacement invented**; **dress gold minimal**; **no centre panel**;
**blue allowed per D21**. Current Elyra A/B/C + master + halo
composites are **non-conforming** (chest core / ear disc / purple
scarf; dress-gold-minimal + centre panel to re-check) — rebuild
owed, none final/integrated, look verdict on rebuilt candidates.
`workflows/` sync owed to Playbook loop (not edited by this lane).

Cycle 13 budget update (Neonyne, 2026-12-28; LEDGER **D23**):
sprite residency budget raised to **256 MiB max-safe** (supersedes
80 hard / 64 target; target retired), master sprites **512×768
authored in a 256×384 runtime cell**. Re-evaluated honestly:
static worst resident **914.23 MiB still FAIL vs 256** (3.57×,
658.23 over), audit **15/20 FAIL** (was 14/20; only the S2
lossless bound flips PASS), **G6 stays FAIL**. Scenario bounds
(RGBA, overhead incl., arithmetic not residency proof): S1 town
274.47 FAIL (+18.47), S1 combat 358.47 FAIL (+102.47), S1 boss
184.47 PASS, **S2 per-state caps 163.47 PASS lossless** (92.53
headroom), S2 ASTC4 40.87 / mixed 56.59 PASS, S0 ASTC4 228.56
PASS arithmetic. Streaming/per-state split + dedupe (>2048 pages
36, duplicate waste 48.54 MiB) still needed; ASTC is no longer
arithmetic-required for S2 but D8 stays pending (S1/headroom/
device+look). If 512×768 masters shipped resident instead of
256 cells, S2 = 541.47 FAIL — masters must not ship resident.
Evidence `evidence/budget-cycle13/`; maker only, QC owed;
`workflows/` sync owed (not edited by this lane).

Cycle 13 (synced cycle 14): full suite **GREEN headless 634 tests /
44,640 passing / 0 failing / 0 SCRIPT ERROR** (maker, QC owed,
moving tree; `evidence/suite-cycle13/`) — 12 prior fails were stale
pre-Signature phase-3 pins in 2 tests, test-only fix asserting the
Q-9 Signature ring then original params, +23 asserts, production
unchanged; orphan/exit-leak warnings unchanged, frozen rerun owed.
Independent **QC12 PASS as-stated** (`evidence/qc-cycle12/`):
adapter wiring/compile fix + flag-off legacy PASS, S-10 PASS
headless, flask PASS, S-12 NOT PASS honestly reported, audit
reproduced 14/20 FAIL as measured pre-D23; QC confirms residency/
G6 FAIL + G5 NOT PASS, upgrades nothing, full suite NOT RUN by QC.
Elyra **halo H0–H4 candidates A/B/C** (`evidence/elyra-halo-cycle13/`):
15 layers + 15 composites, maker conformance PASS, validator PASS
sampled (B feet WARN), 8-dir turnaround spec PASS spec-only (art
NOT RUN); composites inherit D22-non-conforming bodies (chest
core/ear disc/purple scarf) — rebuild + re-composite owed, palette
pending, look NOT RUN, none final/integrated. Gate 1A 0/2,
Chapter 1 NOT READY, device/listening/playtest/look NOT RUN.

Cycle 15 (synced cycle 16, moving tree):
- **Decisions D24/D25/D26 stand:** D24 crystal companion/shards
  ditched/paused, **0 floating idle crystals** (6-faceted-B not a lock);
  D25 locked refs front-fixed/back-fixed/side-nocore (purple scarf kept +
  lining <15%, no ear units, no chest/side core, blue segmented spine
  core back upper-back→waist, 8 orbs as drawn superseding D22 short/3);
  D26 Dual only = short pure-crystal daggers, glowing white cracks,
  separate combat-only layer; **Sword/Scythe PAUSED**, later decision.
- **Elyra sheet/layers candidate** (`evidence/elyra-final-cycle15/layers/`):
  `model_sheet_elyra_cycle15.png`; front/back/side 512×768 masters +
  256×384 cells, shared 128-colour palette, body/scarf-skirt/halo
  H0–H4/core-glow (back-only) disjoint layers reconstructing master;
  maker checks + sprite validator **PASS with WARNs** (height 730–738
  vs 600–728, feet 749–754 vs 736, feet-centre off). Heuristic
  segmentation, **not hand-authored**; look NOT RUN, none final/integrated.
- **Idle candidate** (`.../idle8/`): A/B/C × s/w/n × f0–f3 = 36
  composites / 144 layers (master+cell), 0 crystals, core n-only, full
  halo. **Artist FAIL/limits:** only 3 dirs authored (not 8-dir art),
  transform-derived motion not hand poses; hand A/B/C + cleanup owed.
- **Walk candidate** (`.../walk/`): S/N/W/E 8f each master+runtime,
  body/skirt/scarf sway layers, GIFs/contact sheets, 0 crystals —
  built PASS. **Artist FAIL:** hand-authored final quality FAIL/not
  claimed (procedural warp, displacement legs/arms); diagonals
  SE/SW/NE/NW NOT RUN (plan only); validator/in-engine NOT RUN.
- **Combat candidate** (`.../combat/`): Dual/Sword/Scythe/hurt-death
  pose sheets, 5 frames each on 768×768 (wide swings exceed 512 cell),
  0 floating crystals. Placeholder weapons in sheets imply no source;
  imperfections flagged (hidden/short Dual blade, Sword length/halo
  overlap, collapse reads crouch-fall). Candidate poses only.
- **Weapon-dual candidate** (`.../weapon-dual/`, D26): standalone
  daggers 512/256, glow g0/g1/g2 + crack variants, 11 attack frames
  composite + separate weapon + trail layers; validator **PASS**
  master+cell, WARN lunge/crouch height+feet-centre; remnant
  placeholder tips / rear-grip artefacts flagged. Look NOT RUN.
- **Validator candidate** (`.../validator/`): shared-128 palette +
  idle-0/detached-crystal/ear-token/spine-core checks; maker tests
  green, QC13 rerun 26+26. Independent QC of cycle15 validator owed.
  Shipped manifest still **FAIL expected** (32 idle entries carry 12≠0,
  `evidence/crystals-cycle14/`). Previous detailed candidate remains
  **FAIL by 2 artist reviews — do not use**.
- **Independent QC13: PASS as-stated** (`evidence/qc-cycle13/`):
  suite test-pin fix PASS, **full suite GREEN 638 tests / 44,710
  asserts / 0 failing / 0 SCRIPT ERROR** on moved tree (maker run
  634/44,640/0; +4 tests from parallel lanes), budget D23 PASS
  as-stated, halo metrics 88/88 PASS. Confirms, upgrades nothing.
- **Residency FAIL, G6 FAIL:** cycle14 per-state split pipeline PASS
  on copies only (plan/split/verify, Python 12/12, GDScript 4/68,
  model 18/18; `evidence/residency-cycle14/`); audit still **15/20
  FAIL, 914.23 MiB vs 256 max-safe D23**, 36 oversize pages, 48.54
  MiB dup waste, credit inactive. Ship split + remove whole/idle8dir
  pages + dedupe + frozen/device proof owed; QC owed.
- **Gate 1A still 0/2, Chapter 1 NOT READY, strictly-final art 0;
  device/listening/playtest/look NOT RUN.** Decision pack:
  `DECISION-PACK-CYCLE15-2026-12-28.md` (supersedes cycle13 pack
  items on scarf/weapon/QC). `workflows/` sync owed, untouched here.

Cycle 16 budget update (Neonyne, 2026-12-28; LEDGER **D27**):
**NO hard RAM cap.** User's phone is **12 GB RAM — target that
class first, do not use it all, leave headroom.** Resident
sprites **~512 MiB guide**, full game **~1.5–2 GB guide** —
guides for optimization/streaming, **not hard gates**; residency
over guide is WARN/optimization debt, **never a FAIL gate solely
on budget**. Supersedes D23's 256 MiB max-safe budget (master
512×768 in 256×384 cell stands). Re-evaluated: static worst
**914.23 MiB over guide** (+402.23, 1.79× guide) — audit now
**12/15 hard PASS + guide 3/5 within** (2 WARN worst-resident;
hard FAILs remain oversize pages 36, duplicate waste 48.54 MiB,
runtime credit inactive); bounds arithmetic within guide: S1
town 274.47 PASS, S1 combat 358.47 PASS, S1 boss 184.47 PASS,
**S2 163.47 PASS** (348.53 headroom vs guide); resident 512
masters S2 541.47 over guide — masters still never ship
resident. **Streaming/optimization still required** (split
pages/flag/credit/dedupe/frozen/device owed); ASTC D8 pending
headroom/device/look, not arithmetic-required. G6/Phase A no
longer FAIL solely on residency budget; G6 stays **NOT PASS**
(frozen Q-1 + FPS-equivalence NOT RUN, credit inactive).
Gate 1A 0/2, Chapter 1 NOT READY. Evidence
`evidence/budget-cycle16/`; maker only, QC owed, device NOT RUN;
`workflows/` sync owed (not edited by this lane).

Cycle 16 (synced cycle 17, moving tree):
- **Independent QC15: FAIL as stated** (`evidence/qc-cycle15/`):
  validator/palette/extractor PASS (26+26), weapon/walk metrics PASS,
  but idle tear 18/36 masters detached 18,051–40,600 px (FAIL
  `--elyra-final` detached gate) + 3 README misstatements (f07 not
  f09 merged, heights 626/547/571/473, cell colours 101–113);
  `--elyra-final` idle/walk/weapon FAIL off shared palette.
- **Idlefix maker** (`evidence/elyra-idlefix-cycle16/`): inverse warp,
  detached 0–60 px all 36, plain PASS 36+36, `--elyra-final` FAIL
  sole off-palette (remap owed), README corrections in place; QC owed.
- **Elyra candidates:** colour fixes artist FAILs (crimson eyes,
  purple desat share→7.2/10.1/11.2%, scarf shortened, black lift/rim,
  gold legs bronzed, 9-seg spine channel candidate vs D25 8 orbs;
  validator PASS/WARN geometry); layers registration PASS,
  `--elyra-final` PASS no WARNs, semantic underpainted layers
  (heuristic, not hand-authored; colour↔layers merge owed);
  8-dir idle/walk **derived** candidates validator PASS (hand
  turnaround owed); portraits 8+H0–H4 candidate with scarf/halo/
  choker/face/pseudo-pixel limits. Walk hand-final FAIL, idle
  transform-derived, previous detailed FAIL by 2 reviews stand.
- **EF9 cycle16 capture PASS** 56/56, 7/7 sheets, D25 true-scale
  composite labelled not in-engine (in-engine pre-D25 crystals=12);
  look/device NOT RUN.
- **Gate1A/UI/audio maker, QC owed:** registers G2/G3/G9/G10 NOT
  PASS (POI p90 6.20 s, every-prop 4-dir matrix headless PASS,
  `GAP-BRIDGE-PLAIN`/`GAP-VISTA-FALLBACK` FAIL legs, PH-01…PH-20,
  diary NOT RUN); UI sanctuary reachable + S-10 labels + dp PASS
  headless, S-12 NOT PASS, device NOT RUN; audio Signature cue
  candidate wired 82/94/113 scratch PASS, listening/G11 pose NOT RUN.
- **Cast/residency:** cast-gap candidate 448 frames validator FAIL
  inherited all 4 sets, Millow/Ford FAIL spec-only, integration NOT
  RUN; adopt dry-run PASS 19/19 cast+Elyra-body scope, nothing
  adopted (go/baked-shard/audit-semantics owed), D27 ~512 guide,
  914.23 WARN, audit 12/15 hard+guide 3/5, G6 NOT PASS.
- **Gate 1A 0/2, Chapter 1 NOT READY, final art 0, look/device/
  listening/playtest NOT RUN.** Pack
  `DECISION-PACK-CYCLE17-2026-12-28.md`; `workflows/` sync owed.

Cycle 17 prep + QC16/QC17 (synced cycle 18, moving tree):
- **QC16 FAIL minor** (`evidence/qc-cycle16/`): substantive
  cycle-16 claims PASS exact; audio zero-endpoint wording FAIL;
  core-glow additive/separate + cell-crimson definition caveats.
- **Integration prep NOT adopted** (`evidence/elyra-integrate-cycle17/`):
  manifest 41/211, atlas/VRAM 57.0/16.5/105.5 MiB, loader
  prototype only; look/merge/registration/palette/halo/weapon
  blockers stand, adoption go owed.
- **QC17 FAIL as stated** (`evidence/qc-cycle17/`, 28/35):
  manifest PASS exact; loader contract/malformed/`_validate`,
  dry-run claim, residency field, D24 shard blocker, GDScript
  log FAILs — fixes + re-QC owed before wiring. Gate 1A 0/2,
  Chapter 1 NOT READY, final art 0, look/device NOT RUN.

## 2. Decision queue (one place; defaults apply until decided)
| # | Decision | Owner/gate | Default until decided | Blocks |
|---|---|---|---|---|
| D1 | **DECIDED + APPLIED cycle 9:** capped refillable flask (cap 3 Ch.1, 40% max HP over 2.0 s, drink lock 1.2 s, refill sanctuary/meal/death-respawn only; potion model deleted). Evidence `studio/evidence/d1-flask-cycle9/` — maker PASS targeted 8/148, full suite NOT RUN by lane, independent QC owed, device NOT RUN | independent QC; Neonyne device/playtest verdict | flask live in code | C2-CONSUME-01 QC, SLICE-01, G1 |
| D2 | CF-1 scope: Dual-only slice vs 3 forms — **enforced in code cycle1** (Ch1 Dual-only, Sword ch2, Scythe ch4, ult ch8); coordinator to confirm closure | coordinator | Dual-only Ch1 enforced fail-closed; G4 hinges on phone readability NOT RUN | G4 verdict |
| D3 | Elyra candidate pick — **A/B/C candidates now all exist** (A cycle-10 QC metrics PASS; B/C cycle-11 maker/validator PASS, `elyra-pixel-bc-cycle11/preview_ABC_dark_2x.png`; earlier B master no-blue-core to reconcile/retire at verdict); look verdict NOT RUN (pack items 2/5; item 3 ear resolved none D22) + look/identity verdict (black-glove/variant-C + D16 android-cues check rides here) + D17 halo-arc + D18 armoured-legs checks ride here too; pixel-sprite **direction approved** 2026-12-28 (D19), final verdict on A/B/C candidates (earlier B master reconcile/retire); D22 short blue spine core (upper back, 3 segments; no chest core) / NO ear units / purple inside lining only (scarf ambiguity flagged) / dress gold minimal / no centre panel + final palette verdict ride here; current A/B/C + halo H0–H4 composites (cycle13 candidates) non-conforming (D22 + D24 floating idle crystals ditched), rebuild + re-composite owed before any final look approval; **D25 locked refs + cycle15 sheet/layers/idle/walk/combat/weapon-dual candidates (artist limits in cycle-15 narrative above), D26 Dual daggers, cycle16 colour/layers/8dir-derived/portraits candidates + QC15 FAIL/idlefix (cycle-16 narrative above; pack cycle17), user look verdict NOT RUN** | Neonyne identity | no body integrated as final; candidates only | SLICE-01, P1* |
| D4 | Sanctuary IDs (`sanctuary_banner_road` vs shrine) — cycle-11 corpus seeded on doc06 #13 default (`banner_road` kind=shrine, legacy anchor preserved verbatim, respawn fallback; 12-case candidate corpus); **formal ruling still owed** (implement-#13 vs grandfather) | studio/coordinator | seeded basis above; do not seed other ID set | G11, Q-14 |
| D5 | Camera pitch −35.264° vs −30° phone A/B | device run | −35.264°/45°/ortho 12 m working lock | G3, G8 |
| D6 | Renderer Mobile vs Compatibility | device proof | Compatibility proven headless; Mobile unproven (no Vulkan on VM) | P4*, P5* |
| D7 | Fast travel sanctuary-only vs anywhere-safe | Neonyne/studio | sanctuary-to-sanctuary (doc06) | G5 |
| D8 | Q-10 compression per page class — **D27 reframe cycle16: NO hard RAM cap, ~512 MiB sprite guide; ASTC not arithmetic-required for S1 town/combat or S2 lossless bounds (all within guide); still pending for headroom/optimization, device/look.** (D23 cycle13 reframe superseded on budget.) Cycle-11 recommendation pending Neonyne: ASTC 4×4 cast/Elyra/enemy/boss (mixed model 56.59 MiB PASS-T with per-state caps; ETC2 primary + ASTC6/8 cast rejected); gated on approval + POCO A/B + look; no `.import` flipped (`evidence/residency-cycle11/`); cycle12 adapter wired default-off + audit 14/20 FAIL, credit inactive until this gate (`evidence/residency-cycle12/`); pack item 1 | Neonyne + device | uncompressed/lossless; ASTC not locked | G6, P5* |
| D9 | Q-13 lower-tier device — **D27: target 12 GB RAM class first (user's phone), do not use it all, leave headroom; lower tiers later/optimization, no hard RAM cap** | Neonyne/hardware | BLOCKED for lower-tier claim; claim 12 GB-class-first | P6* |
| D10 | Publish/send/APK/GitHub push | Neonyne, each time | not authorised | G7 send, P7* |
| D11 | Rust toolchain / clone tools; local tool set | coordinator | Rust not an approved local route. **Installed set updated 2026-12-28:** Blazium 0.9.149, Blender (+addons/config), Git LFS, JDK 17, Android SDK platform 34 + build-tools 34.0.0 + adb (**build-tools 36.1.0 + licences missing — APK FAIL config**), ImageMagick, gitleaks, Unfaker v1.4.0, Tiled, `~/workspace/tools/bin` CLI set (gdtoolkit, spritepacker, oxipng, pngquant, gltfpack, glTF-Transform, KTX/toktx, rfxgen, actionlint, shellcheck, pre-commit). Muse installs/configures free tools without asking; paid/exceptionally large ask first. **Pixel Snapper banned, Unfaker allowed** | C2-BUILT-01 (build-tools 36) |
| D12 | **DECIDED + APPLIED cycle 9 (engineering shape B):** idempotent once-only `grant_milestone_beat` + `skill_milestones` tiers + ShardForms read. Evidence `studio/evidence/d12-beats-cycle9/` — maker PASS targeted, independent QC owed. Canon progression nodes/beats still unnamed in every doc, none invented; Ch.1 grants nothing | independent QC; canon nodes (progression ticket) | grant path live; S2/S3 locked throughout Ch.1 | C2-S23-01 QC |
| D13 | **DECIDED + APPLIED cycle 9:** shipping set + 35 export-exclude patterns + 2D mips off. Evidence `studio/evidence/d13-apply-cycle9/` — worst resident 2,063.85 → 914.23 MiB, audit 11/15 PASS, local debug APK 139.2 MiB not sent; maker only, independent QC owed. Asset deletion/LFS/history/APK send NOT approved, none done. Cycle-11: audit reproduces 914.23/11/15; per-state planner+model maker PASS arithmetic, wiring/audit-credit owed; ASTC4 gate = D8 | independent QC; Neonyne ASTC4 gate (D8); streaming wiring | residency 914.23 MiB over ~512 guide (D27, WARN not budget FAIL gate; was D23 256); G6 NOT PASS (frozen/FPS/credit) | C2-TRUTH-02, G6, G1A-P item 5 |
| D14 | **DECIDED 2026-12-28 (Neonyne approved internal choice): warm ink-black field + red cross/accents + gold trim** (base `#262018`); ~~navy stays a violation~~ **superseded by D21: no-blue rule removed, blue incl. navy allowed, stop navy purges; D14 heraldry itself stands and is not reverted**. Cycle-9 applied to greybox `C_INK`, `panel_navy.png` + `west_prop_banner_navy.png` pixels (legacy filenames kept), canon text (`evidence/d14-heraldry-cycle9/`). Residual navy (rest of UI kit, other banners, characters incl. remnant banner 15.96%) is **no longer FAIL** and no purge is owed (D21); look verdict Neonyne's | Neonyne look verdict | heraldry stays ink/red/gold as applied (not reverted); blue/navy allowed elsewhere and in new work; historical candidate names = inventory only | banner/stall dressing; C2-NAVY-01 purge obsolete — cancel/retire ticket (ticket file sync owed, not edited here) |
| D15 | **DECIDED 2026-12-28 (Neonyne): Elyra fighting outfit variant C direction** — combat gown, high-slit layered skirt, thigh boots, light armour, less arm armour; white crystals (never purple); **black cloth gloves with gold trim KEPT, replacing the skin-hands lock**. Candidate reference only: `~/workspace/imagine_media/media-generation-edit-the-first-image-keep-elyr-0-b92ef05b-18de-4000-846a-a60d31ce266f.webp` — not integrated, not approved as final sprite. Earlier pixel sprite candidate rejected. Evidence: `studio/evidence/elyra-look-update-cycle9/`; `workflows/` sync owed to Playbook loop (not edited by this lane) | Neonyne look verdict (D3) for any final sprite | new Elyra work follows variant C + black cloth gloves/gold trim; no asset integrated by this decision | Phase C cast production, D3 |
| D16 | **DECIDED 2026-12-28 (Neonyne): Elyra android cues, options 1+2 combined** — at full health subtle seams, ring irises, and (per D22) a **short BLUE spine core on the upper back, 3 segments (no chest core)**; when hurt, left chassis damage reveal. **Ceramic doll option 3 NOT chosen.** ~~small glowing blue chest core (D21)~~ **superseded by D22: short blue spine core, upper back, 3 segments; NO ear units (ear choice resolved none, D22)**; **purple inside lining only (D22; scarf ambiguity flagged, see D22)**; **dress gold minimal (D22)**; **no centre panel**; **final palette pending** Neonyne verdict. Sits with D15 fighting outfit variant C, black cloth gloves with gold trim, white crystals (never purple). CAST8-03 mapping: tier 0 / full health = subtle seams, ring irises, short blue spine core (upper back, 3 segments), no ear units, purple inside lining only; D1 (≤50% HP) = left chassis reveal begins; D2 (≤25% HP) = left chassis reveal progressed / further exposed. No D1/D2 art exists yet; selection falls back to base honestly. Evidence: `studio/evidence/elyra-android-cues-cycle9/`; `workflows/` sync owed to Playbook loop (not edited by this lane); no asset integrated/final by this decision | Neonyne look verdict (D3) for any final sprite | new Elyra work follows D15 + D16 android cues as amended by D22 (blue spine core upper back/3 segments, no chest core, no ear units, purple inside lining only, dress gold minimal, no centre panel); ceramic doll direction not used | Phase C cast production, CAST8-03 D1/D2 art, D3 |
| D17 | **DECIDED 2026-12-28 (Neonyne): Elyra halo arc** — starts with a FULL halo; it gets more damaged/cracked as she becomes more human; breaks completely at the end. Halo damage = humanity progress (story arc), story-permanent/monotonic, never repaired by healing/rest/sanctuary/death-respawn. Distinct from D16 battle-damage left-chassis reveal (HP-based CAST8-03 D1/D2, reversible by heal): the two compose orthogonally. Stage plan H0 full → H1 hairline crack → H2 cracked → H3 fractured/missing segment → H4 broken/absent finale/epilogue; endpoints + permanence canon, chapter/beat mapping **proposal** (state table + sprite/save/resolver plan in evidence). Halo = separate sprite layer like shards, stage flag in save, variant resolver seam CAST8-03-style; halo H0–H4 layer/composite candidates A/B/C exist cycle13 (maker PASS, `evidence/elyra-halo-cycle13/`; composites D22-non-conforming, rebuild + re-composite owed), none integrated/final. Evidence: `studio/evidence/elyra-halo-arc-cycle9/`; `workflows/` sync owed to Playbook loop (not edited by this lane) | Neonyne look verdict (D3) for any final sprite; Neonyne/studio to confirm proposed beat mapping | new Elyra work: full halo early, never heal-repair it, never bake stage into body frames; Ch.1 = H0 | Phase C cast production, halo-layer art H0–H3, save/resolver seam, D3 |
| D18 | **DECIDED 2026-12-28 (Neonyne): Elyra armoured legs / thigh boots KEPT** — soft cloth-leg variant **NOT chosen**. Less arm armour + black cloth gloves with gold trim stay (D15 variant C). Evidence: `studio/evidence/elyra-halo-arc-cycle9/` (same recording pass); `workflows/` sync owed to Playbook loop (not edited by this lane); no asset integrated/final by this decision | Neonyne look verdict (D3) for any final sprite | new Elyra work keeps armoured legs/thigh boots; soft cloth-leg direction not used | Phase C cast production, D3 |
| D19 | **APPROVED 2026-12-28 (Neonyne): Elyra pixel-sprite direction** — `~/workspace/imagine_media/media-generation-true-hd-2d-pixel-art-sprite-of-0-b36d87e5-aca0-4351-8390-7edc2c548d0d.webp` (true black, purple <15%, white hair/crystals, crimson eyes, antique gold sparse (**dress gold minimal per D22; exact amount with pending palette/look verdict**), contained silhouette, dark background; black cloth gloves gold trim, armoured legs/thigh boots, variant C combat gown). Direction approved, **not** a final-sprite approval: verdict still on authored candidates: A cycle-10 (QC metrics PASS), B/C cycle-11 (maker/validator PASS), earlier B master cycle-10 to reconcile/retire; none integrated into shipping game assets, look NOT RUN. Previous detailed candidate FAIL by 2 artist reviews — do not use it. Sits with D15 variant C / black cloth gloves gold trim, D16 android cues, D17 halo arc H0–H4 (separate halo layer), D18 armoured legs/thigh boots; 12 white crystals separate layer; purple <15% measured on authored pixel | Neonyne look verdict (D3) on authored pixel master | author/keep candidate master in evidence for QC + Neonyne look; no shipping integration until verdict | Phase C cast production, D3 |
| D20 | **APPROVED 2026-12-28 (Neonyne): Elyra idle poses **A regal still / B ready stance / C gentle human ALL approved** as context idles (A exploration, B combat, C dialogue) with humanity progression A→C alongside D17 halo damage; **black hems lock** (no white/grey lining).** Pose B authored first as cycle-10 master; **A (cycle-10) + B/C (cycle-11) candidates now all exist** same 256×384 cell/layers; look verdict NOT RUN, none final. Variant matrix pose×halo stage in `studio/evidence/elyra-pixel-master-cycle10/README.md`. Black hems enforced+measured on authored pixel (white/grey lining in hem band 1,225px → 0). No asset integrated/final by this decision; `workflows/` sync owed (list in evidence README, not edited by this lane) | Neonyne look verdict (D3) on authored poses | author A/C to B master spec; context-idle selection + A→C progression weighting with halo stage | Phase C cast production, D3 |

| D21 | **DECIDED 2026-12-28 (Neonyne): no-blue rule REMOVED — blue is allowed, incl. navy; stop navy-as-violation purges; residual navy is no longer FAIL.** Supersedes the navy-violation parts of D14 and every no-blue/navy-free lock; **D14 heraldry work is NOT reverted** (warm ink-black field + red cross/accents + gold trim as applied cycle-9 stands; blue elsewhere/new work is allowed, any heraldry repaint is a fresh look decision, not an automatic revert). ~~Elyra: small glowing BLUE chest core~~ **superseded by D22: short BLUE spine core on the upper back, 3 segments; no chest core.** ~~Dress gold reduced~~ **superseded/strengthened by D22: dress gold minimal.** ~~Ear-unit choice PENDING: disc / fin / none~~ **resolved by D22: NO ear units (none).** **Purple inside lining only (D22; scarf ambiguity flagged). No centre panel.** Blue-allowed part of D21 stands. **Final palette still PENDING.** `workflows/` sync owed to Playbook loop (not edited by this lane); ticket **C2-NAVY-01 RETIRED cycle 11** + both sprite validators updated to D21 (maker PASS, QC owed; `evidence/validator-cycle11/`) | Neonyne look verdict (D3): palette, spine-core/dress-gold look (ear resolved none, D22) | blue/navy allowed, no navy purge; Elyra new work per D22 (spine core/no ear units/purple inside lining only/dress gold minimal/no centre panel), palette candidate only | Phase C cast production, D3, C2-NAVY-01 retirement |

| D22 | **DECIDED 2026-12-28 (Neonyne, cycle 13): Elyra core = short BLUE SPINE core on the upper back, 3 segments** — supersedes the D21/D16 small glowing blue chest core (**no chest core**; glow/emissive treatment was not specified in this lock and rides palette/look, not invented here). **NO ear units — ear choice resolved `none`**, superseding disc/fin/none pending (no disc, no fin, no ear hardware). **Purple inside lining only** (recorded exactly as given): literal implication — a purple scarf is not inside lining, so **purple scarf is now out / non-conforming**; **⚠ scarf ambiguity flagged for Neonyne** (confirm scarf recolour / removal / other treatment; studio must not author a purple scarf under this lock and must not invent a replacement colour/form until clarified). **Dress gold minimal** (supersedes/strengthens D21 reduced). **No centre panel** (reaffirmed). **Blue allowed per D21** (reaffirmed, incl. the blue spine core; D14 heraldry still stands). Production implication: spine core reads in back/three-quarter-back directions (3 segments on upper back); front directions show no chest core. **Existing candidates non-conforming:** A/B/C pixel candidates, earlier B master, and halo composites built on them carry chest core (or no core) / ear disc / purple scarf, with dress-gold-minimal + centre-panel debt to re-check — **rebuild owed**, none final/integrated; D3 look verdict is on rebuilt candidates, not approval of current art as final. Final palette exact ramps still PENDING (purple ramp now lining-only). `workflows/` sync owed to Playbook loop (not edited by this lane); no asset integrated/final by this decision | Neonyne: scarf clarification + look verdict (D3) on rebuilt candidates + final palette | new Elyra work: short BLUE SPINE core on the upper back, 3 segments (no chest core); NO ear units (ear choice resolved none); purple inside lining only (purple scarf now out on a literal reading — scarf ambiguity flagged, replacement not invented); dress gold minimal; no centre panel; blue allowed per D21; candidates only until rebuild + verdict | Phase C cast production, D3, 8-dir turnaround (back dirs), CAST8-03 D1/D2 art |

| D23 | **Budget part SUPERSEDED by D27 (cycle16: no hard cap, ~512 guide); master-size part stands.** **DECIDED 2026-12-28 (Neonyne, cycle 13): sprite residency budget raised to 256 MiB max-safe** — supersedes 80 MiB hard / 64 MiB target (target retired; code keeps TARGET/HARD names =256 for compat). **Master sprites 512×768 authored in a 256×384 runtime cell** (2× authoring; runtime/atlas cells stay 256×384, validators accept masters only via `--master`, loose PNGs, geometry ×2). Applied maker-only cycle13: `game/tools/residency_audit.py` + `cast_residency_model.py` + planner `cast_residency.gd` thresholds =256, both sprite validators `--master` + tests (20+15 PASS), residency GDScript targeted PASS (6/29 + 9/51), model 18/18. **Re-evaluation: 914.23 MiB still FAIL vs 256, audit 15/20 FAIL, G6 FAIL** — budget raise passes no gate by itself. S1 town 274.47 FAIL / combat 358.47 FAIL / boss 184.47 PASS; **S2 163.47 PASS lossless bound** (arithmetic, flag default-off, per-state split pages + frozen rerun owed, credit inactive); S0 ASTC4 228.56 PASS arithmetic. Streaming/per-state split + dedupe (36 pages >2048, 48.54 MiB duplicate waste) still needed; ASTC (D8) still pending for S1/headroom/device+look, no `.import` flipped. **Resident-master guard:** 512 masters resident ⇒ S2 541.47 FAIL; masters are authoring source, downsample/pack to 256 cells, never ship resident. World-streaming 64 MiB byte budget is a conservative sub-budget, not raised. Evidence `studio/evidence/budget-cycle13/`; decision-pack item 1 synced cycle 14, `workflows/` sync owed (not edited by this lane); no asset/`.import` change, nothing integrated/final | independent code QC; Neonyne D8 ASTC + device/look verdicts | budget = 256 MiB max-safe; author masters 512×768 in 256×384 cell, ship 256 cells; residency/G6 still FAIL until streaming+dedupe+frozen proof | G6, Phase A/C, D8, C2-TRUTH-02 |

| D24 | **DECIDED 2026-12-28 (Neonyne, cycle 14): crystal companion/shards DITCHED/PAUSED for now** — **no floating crystals in Elyra idle design** (idle crystal expectation **0**; both sprite validators enforce idle-0: idle crystal/shard layer files and idle manifest entries FAIL). The **6 faceted white variant-B** crystal proposal is recorded as **ditched/paused, not a lock** (supersedes the brief 12→6 direction; do not author 6 or 12 floating idle crystals). **Existing candidates non-conforming for idle:** Elyra A/B/C + master + halo composites and the baked/per-crystal shard sets carry floating crystals — rebuild owed (idle without crystals), none final/integrated, look verdict on rebuilt candidates. **Weapon-form implications OPEN user decision:** Dual/Sword/Scythe assembly from shards (keep / redesign / replace, incl. lore/story crystal-body canon) is **undecided**; **combat is NOT redesigned by this lane** — existing 12-pool shard code/metadata stands as-is pending the decision and must not be cited as endorsed final design. Evidence `studio/evidence/crystals-cycle14/`; maker only, independent code QC owed; `workflows/` sync owed to Playbook loop (not edited by this lane); no asset integrated/final by this decision | Neonyne: weapon-form decision (Dual/Sword/Scythe assembly) + look verdict (D3) on rebuilt idle candidates; independent code QC | idle: 0 floating crystals; 6-faceted-B ditched/paused; candidates non-conforming/rebuild owed; combat unchanged pending OPEN weapon decision | Phase C cast production, D3, combat forms, CAST8-05 |
| D25 | **DECIDED 2026-12-28 (Neonyne, cycle 15): Elyra locked design = `~/workspace/elyra-res/front-fixed-512x768-128c.png` (sha256 `f86bb4df…d594`) + `back-fixed-512x768-128c.png` (`21fc4025…ce54`) + `side-nocore-512x768-128c.png` (`f0f44abb…a0c2`), 512×768/128-colour masters** — white jaw-length bob, full gold halo, **NO ear units**; **purple scarf wrap + single long tail KEPT** (resolves the D22 scarf ambiguity; supersedes D22 purple-inside-lining-only: purple = scarf + inside lining, <15%); black variant-C combat gown, high slits, long side panels, bare arms with clean joint seams, black cloth gloves with gold trim, armoured thigh boots with gold knee diamonds/bands, heeled; dress gold minimal. **Core: NO chest core (front), NO core visible in side profile, blue segmented spine core on the back running upper-back→waist, gold-framed — 8 orb segments as drawn in back-fixed, superseding D22 'short, upper back, 3 segments' (flagged; if 3 was intended, look verdict corrects it).** **Crystals ditched: 0 in idle per D24** — floating shards still in the refs are pre-ditch residue, not part of the locked design, removed in previews; weapon-form shard assembly stays OPEN (D24), combat not redesigned. Evidence `studio/evidence/elyra-final-cycle15/previews/` (dark-town 1x 1280×720 + 2x 2560×1440 from existing `ef9-recapture-cycle10/town_plaza_wide.png` graded dark — not an in-game night capture; crystal-free alpha cutouts; build script + metrics). Model sheet + roadmap synced cycle 15; `workflows/` sync owed to Playbook loop (not edited by this lane); no asset integrated/final by this decision | Neonyne look verdict (D3) — **NOT RUN**; weapon-form decision (D24) | new Elyra work follows the locked refs + 0 idle crystals; candidates/previews only until verdict | Phase C cast production, D3, 8-dir turnaround |

| D26 | **DECIDED 2026-12-28 (Neonyne, cycle 15): Elyra Dual weapon = short dual PURE-CRYSTAL dagger blades with GLOWING WHITE CRACKS, as a SEPARATE layer** — faceted white/pale-ice crystal, no metal/no gold; glow variants dim/standard/flare + crack patterns; combat-only layer (idle = hidden, **0 floating crystals per D24**; held blades are not orbiting shards). **Supersedes D24 weapon-form OPEN for the Dual form only. Sword/Scythe PAUSED — other weapons later, not locked/redesigned by this lane**; combat timings/counts unchanged (existing Dual 4 hits/0.92 s referenced only). Candidate evidence `studio/evidence/elyra-final-cycle15/weapon-dual/` (dagger sprites 512 master/256 cell, 11 attack frames composite + separate weapon layer + trail layer on 512×768/256×384, contact sheet, GIF, manifest; body = cycle15 combat dual poses with placeholder blades erased/inpainted, small remnant tips flagged; sprite validator PASS master+cell with lunge/crouch WARNs, weapon layer 0 purple/0 gold-metal px). No asset integrated/final by this decision; `workflows/` sync owed to Playbook loop (not edited by this lane) | Neonyne look verdict (D3) — **NOT RUN**; Sword/Scythe decision later | new Elyra Dual work follows pure-crystal daggers + glowing white cracks on a separate combat-only layer; Sword/Scythe paused; candidates only until verdict | Phase C cast production, D3, combat forms |

| D27 | **DECIDED 2026-12-28 (Neonyne, cycle 16): NO hard RAM cap — optimize/stream, target 12 GB RAM class first, do not use it all, leave headroom. Resident sprites ~512 MiB GUIDE, full game ~1.5–2 GB GUIDE; guides, not hard gates.** Supersedes D23 budget (256 MiB max-safe) only; **master 512×768 authored in 256×384 runtime cell stands, masters never ship resident** (resident-master S2 541.47 over guide). Applied maker-only cycle16: audit/model/planner/adopt thresholds =512 guide (compat MAX_SAFE/TARGET/HARD names kept, guide checks WARN not FAIL), tests updated (model 18/18, GD residency 6/29+9/51+4/68, python page-split/adopt PASS). **Re-evaluation: 914.23 MiB over guide (+402.23) WARN, audit 12/15 hard PASS + guide 3/5 within; hard FAILs = 36 oversize pages, 48.54 MiB duplicate waste, runtime credit inactive. S1 town 274.47 / combat 358.47 / boss 184.47 PASS arithmetic within guide, S2 163.47 PASS lossless bound (348.53 headroom; flag default-off, split/frozen/credit owed). Streaming/optimization still required; ASTC (D8) pending headroom/device/look, no `.import` flipped. Gates: residency is a guide, not a FAIL gate solely on budget — Phase A/G6 updated; G6 stays NOT PASS on frozen Q-1/FPS NOT RUN + credit inactive, Gate 1A 0/2, Chapter 1 NOT READY.** World-streaming 64 MiB sub-budget not raised; planner caps 54/72/37.47 unchanged (planner clamp = streaming working-set guide, pinned still load flagged, not a device hard cap). Evidence `studio/evidence/budget-cycle16/`; `workflows/` sync owed (not edited by this lane); no asset/`.import` change | independent code QC; Neonyne D8 ASTC + device/look verdicts (12 GB class) | no hard RAM cap; ~512 MiB sprite / ~1.5–2 GB game guides, leave headroom, stream/optimize; residency over guide = WARN debt, not budget FAIL gate | G6, Phase A/C/E, D8/D9, C2-TRUTH-02 |

| D28 | **DECIDED 2026-12-28 (Neonyne, cycle 18): NO BORDERS — open soft gating** (cycle18 border-prep option C, superseding the border-ruling question in decision-pack cycle17 §3 and the border FAIL legs in the cycle16 registers). Traversal is open: the 1100×1100 m bridge plain has no enclosing border/wall ring and sealed Aldenmere/Veywatch gates can be walked around by design. Gating is soft only: `sealed_by_story` locks the gate interactable/shortcut until its story flag, quest machines refuse early/out-of-order beats (early arrival = exploration, no flag set), danger/regional-band scaling teaches the route. **Border FAIL legs removed:** `GAP-BRIDGE-PLAIN` is no longer a FAIL leg (open plain is the design; its unauthored emptiness/finite fall-off edge remain content-completion debt, not a pass); `GAP-VISTA-FALLBACK` is removed as a G2/G10 border leg and reclassified as **G3 collision debt** (14.80×3.00×22.69 m fallback box vs rotated vista silhouette; authored COL/proxy still owed, not passed). **Streaming scope:** proximity load 155 m / unload 225 m hysteresis; every non-dormant compass region load-eligible regardless of chapter/story flags (`ModelStreaming.streaming_eligible`, state flags swap variants only); ch2 preload trigger x=35 (29 m west of Aldenmere gate) is by design, resident cost accepted under D27 guide WARN/optimization, device NOT RUN; PH-01 dormant `west_ch1` duplicate scene is the sole load exclusion (content disposition, ground open, not a border/story gate). Applied maker-only: `model_streaming.gd`/`interactable_registry.gd`/`region_authoring.gd` contract + comments, new `test_gate_softgate_cycle18` PASS 4/45 headless, regressions cycle18-prep 4/30 + cycle16 5/33 PASS; GATE-MAP/CURRENT/doc06 Q-8 updated; full suite NOT RUN by this lane. **No criterion passes by this decision: G2/G3/G9/G10 stay NOT PASS** (marker-off/any-order human, uncoached probe, device/frozen/QC legs NOT RUN/owed), Gate 1A 0/2, Chapter 1 NOT READY. Evidence `studio/evidence/gate-softgate-cycle18/`; `workflows/` sync owed (not edited by this lane); no asset/scene change | independent code QC; marker-off/any-order human + device legs | no borders, open soft gating only; never add border/wall ring or story-flag load gate; vista fallback = G3 debt | G2/G3/G10, Q-8, streaming, D27 |

## 3. Machinery honesty (downgraded claims)
**Ticket model (binding, 2026-12-28): single legacy file**
`studio/tickets/P0-P1-TICKETS.md` with the mandatory fields listed in
`05-TICKET-SYSTEM.md` (incl. `Lane`, `Budget`, `Touch map`); validator
enforces those exact labels for new/Ready tickets. Per-ticket files /
`new_ticket.py` scaffolding are proposal-only until the tool fixer updates
the template. Described in 02/05/39 but **not built**: `state.json`
checkpoint, per-run JSONL trace, senses packets — proposal, not operating
machinery. What exists: this ledger, CURRENT/CHANGELOG, GATE-MAP, the
single ticket file, QC reports, `game/tools/run_blazium.sh`,
`game/tools/proof_ladder.sh`, `game/.autoworkconfig.json`.

| RESUME-1 | 2026-12-29 studio resumed by user (device later); cycle 1 lanes A/B/B2/C/D/F candidates + independent QC E; A-114 ruled one crystal blade Ch.1 shards attack-only forms later; Elyra Cainos variant3 cleaned candidate verdict owed; Gate 1A 0/18 NOT READY, device NOT RUN; evidence studio/evidence/resume-cycle1-lane*/; no commit/push/publish/spend |
