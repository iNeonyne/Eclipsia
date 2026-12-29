# Eclipsia Studio — STATUS (pointer)


> **TRUTH BLOCK 2026-12-30 00:09 Asia/Damascus (stale-info-audit fix — wins on conflict; older blocks below are history, do not follow conflicts):** Final game is **2D high top-down** (high-angle three-quarter, Y-sort), **Cainos Pixel Art Top Down – Basic is the approved style anchor** (exact hexes in `studio/evidence/cainos-style-sheet/CAINOS-STYLE-SHEET.md`; raw store PNGs never in public repo). Engine **Blazium (Godot fork) + GDScript**, Android/POCO X6 Pro class. **Unity stopped** — Unity APK work stopped by user 2026-12-29 ("Stop apk on unity"); Unity/HD-2D/3D-detailed-anime/isometric/rigged-parts work is proof/variant/history only, do not restart unless user reverses. Elyra/cast/mobs: **whole-sprite chibi, no parts/layers**, 8 directions, 1px outline at game size; variant 3 elegant picked, triangle replacement options 1/2 awaiting verdict before 8-dir set. **A-114:** one crystal blade Ch.1, shards attack-only, no idle crystals. **Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0, nothing 100% done; device/FPS/touch/playtest/listening NOT RUN.** Cadence: **full report every 3h, GitHub upload every 1h** (merge remote, everything incl. deletions except raw store PNGs/secrets/workflow-scope file; no force-push, no spam between reports). Makers never self-QC; candidate != done; Pixel Snapper banned; hard rule stop+upload at 10M tokens left.

> **STUDIO REVIEW 2026-12-29 (Unity move, docs only):** Chapter 1 NOT READY, Gate 1A 0/18, final art 0. Ready for proof slice only after G0 editor verified (install/login/headless/Android NOT RUN/pending); not ready for full migration. Map deleted no archive, assets kept, rebuild fresh simple grey. Dirty tree at review: main HEAD 1feeca80, 0 ahead/38 behind origin/main, 1,798 entries — no plain pull/rebase/push, no force-push, checkpoint decision owed (options in `studio/evidence/unity-studio-review-2026-12-29/README.md`). M2 docs update prepared, delivery NOT RUN. MC hourly-only. Older truth blocks below are timestamped history; Unity truth block wins on conflict.


> **UNITY WORKFLOW TRUTH 2026-12-29 (user direction, supersedes stale HD-2D/Blazium-first wording below; history preserved, do not follow conflicts):** Eclipsia moves to **Unity** workflow now — proof slice first, then decision gate, no full migration before user look/feel verdict. Chapter 1 first, **grey, no textures, simple layout**, open isometric, mobile Android (POCO X6 Pro class). Art: **3D detailed anime**; 2D kept only for UI/portraits/textures. **Assets kept; Chapter 1 map deleted by user choice, no archive** — rebuild fresh simple in Unity, do not restore/copy old map as active. Characters/mobs: **simple 3D placeholders only; no mob/character 3D models until user says** (Mint CC0 bases are candidate bases only). **MC/Elyra updates only inside hourly studio update**, not separate updates. Gate 1A **0/18**, Chapter 1 **NOT READY**, strictly-final art **0**; device/FPS/touch/listening/playtest/look NOT RUN.
>
> **Clean Unity workflow:** read `workflows/146-unity-unity7.md` first for any Unity task (finder: `python3 workflows/find_playbook.py "unity addressables gltfast humanoid"`). Unity 6.7 LTS compatibility first; **Unity 7 beta feature only if proven better** than 6.7 in recorded test/device proof, labelled beta-risk, with fallback. C# clean structure, data/dialogue/story as text/JSON separate from code, pinned package versions + lockfile, one plugin at a time with proof + licence recorded. Day-1 free stack: URP, Input System, Cinemachine, Addressables, **glTFast (required: Unity cannot import GLB natively; M2 59 + Mint bases are GLB)**, uGUI/TextMeshPro, AI Navigation, Test Framework, Yarn Spinner, DOTween free; UniVRM/MToon only if VRM route (VRM 1.0 only). No paid plugin/purchase without approval.
>
> **Non-negotiables before first Unity build:** **Addressables remote catalog + content-state preservation set up before first build** or small updates never work; durable Android keystore decision; signing break vs Blazium debug APK noted. Small updates = Addressables (GitHub test channel; Play build later = Play Asset Delivery/In-App Updates, self-updater removed). **Humanoid** rig/retarget is the character win (Mint bases unrigged: rig → Humanoid Avatar → retarget proof or honest FAIL).
>
> **Proof tooling (adapted Danm72/ai-gamedev-kit ideas, MIT):** dev-only JSON **bridge** (`get_state`/real input/`screenshot`, localhost, stripped from release/Play), API lookup do-not-guess pinned to exact editor/package versions, **guard** hooks (`tools/unity_guard.py`), **process cap** (`tools/engine_slot.sh`), proof before done (player-camera screenshot at game size, test failed first or independent breaker). CLI stays backbone; Beckett/Unity MCP = live-debug extra only, tested on copy. Independent code QC, makers never self-QC; honest PASS/FAIL/NOT RUN; no push/APK/release without explicit approval for that release; no force-push; Pixel Snapper banned.
>
> **Multi-Muse lanes (user 2026-12-29: include M2 in Unity rewrite; set studio up for two or more Muses):** Lane A (this Muse) = integrator default + Unity proof/core/integration/QC coordination, MC candidate, keep other Muses updated. **M2 (Lane B) now also codes Unity C# in separate claimed files/systems** (Playbook 137 §9 + claim board), plus its Chapter 1 mesh work under the same mesh rules: mesh only, no textures, no mobs/characters, max parallel, do not send/show below 90% QC/reviews, old different = variant keep. Future Muses join as Lane C, D, … by onboarding (137 §9.7), never by editing unclaimed files. One integrator per cycle; disjoint write scopes; interface contracts first; **makers never self-QC code/proof — QC Muse ≠ maker Muse**. Keep M2/other Muses updated with docs only — **never send 3D model files** unless user changes the sharing rule. Hourly studio card on the hour (MC inside it only); hard rule: at 10M tokens left stop everything and upload everything to GitHub.


> **Crystal companion/shards DITCHED/PAUSED for now (Neonyne, 2026-12-28, cycle 14, LEDGER D24):** no floating crystals in Elyra idle design (idle crystal expectation **0**); the 6 faceted white variant-B proposal is **ditched/paused, not a lock**. Existing candidates with floating idle crystals are **non-conforming** for idle — rebuild owed, none final/integrated. **Weapon-form implications OPEN user decision:** Dual/Sword/Scythe shard assembly (keep / redesign / replace) is undecided; combat is **not redesigned** by this update and existing shard code stands as-is pending that decision, not as endorsed final design. `workflows/` sync owed (not edited by this lane).

> Current state lives in **[CURRENT.md](CURRENT.md)** (1 page,
> overwritten each cycle). History: [CHANGELOG.md](CHANGELOG.md)
> (append-only). Gate mapping: [GATE-MAP.md](GATE-MAP.md).
> Metrics + decision queue: [LEDGER.md](LEDGER.md). Cycle-2 decision
> proposals: [DECISION-PROPOSALS-CYCLE2-2026-12-28.md](DECISION-PROPOSALS-CYCLE2-2026-12-28.md).
> This file stays as a pointer so existing links do not break;
> do not append status history here.

Headline at last update (2026-12-29, non-art full-suite sync — full Autowork suite PASS 722 tests / 45,697 asserts / 0 failing, independent QC PASS, studio validator PASS exit 0 (139/16/28, 160 routes, 0 missing); earlier 2026-12-29 Gate1A-proof/chunk-guard, lazybind/import-enforcement + A-107 syncs and 2026-12-28 cycle-20 sync below; art cycles after cycle 20 not synced by this lane; CURRENT.md wins
on conflict): **Chapter 1 NOT READY, Gate 1A 0/18 criteria (0/11 G1A-G, 0/7 G1A-P; sub-gates 0/2), strictly-final art 0, human/device/listening/playtest/look/frozen NOT RUN, G6 NOT PASS.**
HD-2D (detailed 2D cast 256x384 runtime cell, masters 512x768 authored in-cell D23, 8-dir guaranteed/16 stretch, iso 3D
town), mobile-only Android, Blazium 0.9.149, crystals ditched/paused/0 floating idle (D24, weapon forms OPEN), black cloth
gloves with gold trim kept (replaces skin-hands lock; fighting outfit
variant C direction — combat gown, high-slit layered skirt, thigh
boots, light armour, less arm armour; white crystals, never purple;
LEDGER D15; candidate reference only, not integrated/final; earlier
pixel sprite candidate rejected; android cues D16 as amended by D22 (options 1+2: full-health subtle seams, ring irises, short BLUE spine core upper back, 3 segments, no chest core; hurt = left chassis damage reveal; ceramic doll option 3 NOT chosen; NO ear units resolved none; purple inside lining only, scarf ambiguity flagged; dress gold minimal; no centre panel; final palette pending Neonyne verdict)), halo arc D17 (FULL halo → cracks as she becomes more human → breaks completely at the end; story-permanent, never heal/rest-repaired; H0–H4, beat mapping proposal), armoured legs/thigh boots KEPT, soft cloth-leg NOT chosen (D18),
blue allowed, no-blue rule removed, navy no longer a violation (D21; D14 heraldry decided 2026-12-28 stands, not reverted: warm ink-black field +
red cross/accents + gold trim; banner/panel applied cycle-9, residual
navy elsewhere no longer FAIL, stop navy purges), Pixel Snapper banned / Unfaker allowed, no
art-QC gate (Neonyne look verdict). Elyra pixel-sprite direction APPROVED 2026-12-28 (LEDGER D19: true black, purple <15%, white hair/crystals, crimson eyes, antique gold sparse, contained silhouette, dark background); authored 256×384 true-pixel master is a cycle-10 evidence candidate only (`studio/evidence/elyra-pixel-master-cycle10/`), QC + Neonyne verdict on the authored pixel owed, not integrated into shipping assets; previous detailed candidate FAIL by 2 artist reviews, do not use. Idle poses A regal still / B ready stance / C gentle human ALL approved (LEDGER D20: context idles exploration/combat/dialogue, humanity progression A→C with halo damage, black hems lock no white/grey lining; B authored first). Cycle 2 (HEAD `123a049` +
uncommitted lanes, zero assets pushed): full Autowork **PASS 520
tests / 37,890 asserts / 0 fail** after integrator wiring (supersedes
interim 516/15), route walk PASS headless 35/35 no-teleport
(scripted), town collision PASS headless, audio registry wired in
main (lane tests scratch-harness; listening NOT RUN), residency
**FAIL 914.23 MiB vs 80 hard after D13 cycle-9 apply** (audit 11/15,
G6 FAIL), local debug APK built cycle 9 (139.2 MiB, not sent;
install/device NOT RUN), character audit FAILs (cast/enemy 8-dir
unwired at HEAD, shard countability; navy elsewhere no longer FAIL per D21). **D1/D12/D13/D14
decided + applied cycle 9** (maker PASS targeted, independent QC
owed; D12 canon nodes unnamed, residual navy no longer FAIL per D21). Local commit
`bcce1f9` (cycles 2–8) **awaiting execution-risk go-ahead — do not
push**; HEAD `6dff073`, origin/main 12 ahead (last recorded).
Playbook counts on disk (synced 2026-12-29): 146 topics / 16 roles /
28 tool files / 160 routes. **Cycle 10–11 (synced cycle 12):** independent QC
cycle 10 **PASS targeted** (flask-refusal fix + Elyra Idle A metrics;
full/frozen NOT RUN); EF9 recapture **capture PASS** (56/56, 6/6 sheets),
**look verdict NOT RUN** (Neonyne); Elyra **A/B/C candidates** all exist
(A cycle-10 QC metrics PASS; B/C cycle-11 maker PASS, validator PASS,
`preview_ABC_dark_2x.png`; none final/integrated, palette pending, ear resolved none (D22), candidates D22-non-conforming/rebuild owed,
look NOT RUN); sprite validator **D21 applied cycle 11** (navy/blue
metrics only, candidate PASS, C2-NAVY-01 retired; maker, QC owed);
residency still **FAIL 914.23 MiB, G6 FAIL**, model shows per-state caps
+ ASTC4 needed (mixed 56.59 MiB PASS-T) — **ASTC4 recommendation pending
Neonyne** approval/device A/B, no `.import` flipped; **Gate 1A still
0/2** — G5 §8 enumerated, blockers S-10 autosave ruling + S-12
repair/reset unbuilt; G11 Q-14 12-case corpus seeded (candidate) + Q-9
Signature ring built headless, blockers pose/cue/phone-readability/D4/
QC/frozen. Device/listening/playtest NOT RUN throughout.

**Cycle 12 (synced cycle 13):** independent QC cycle 11 **PASS targeted**
(fast-travel/Signature/planner/validator-D21/Elyra B-C metrics; pose/cue/
phone legs open); Gate1a cycle12 maker (QC owed) — flask assert closed,
**S-10 autosave separation PASS headless, S-12 repair/reset NOT PASS**
(no allocation state/integrity pool/live UI), **G5/Gate 1A still NOT PASS/0/2**;
residency cycle12 maker (QC owed) — planner wired **default-off**, ≤3
archetypes, audit **14/20 FAIL** (914.23 vs 80/64), full suite 634/44,617/12
telegraph-combat fails on moving tree, **G6 FAIL**. Decision pack:
`DECISION-PACK-CYCLE13-2026-12-28.md` (ASTC4/palette/EF9-D14/Elyra A-B-C rebuild+look/
`bcce1f9` push/device session; ear resolved none D22). Device/listening/playtest/look NOT RUN.

**Elyra D22 lock update (cycle 13, Neonyne 2026-12-28):** short BLUE SPINE core on the upper back, 3 segments (no chest core); NO ear units (ear choice resolved none); purple inside lining only (purple scarf now out on a literal reading — scarf ambiguity flagged, replacement not invented); dress gold minimal; no centre panel; blue allowed per D21.
Current A/B/C + master + halo composites are non-conforming (chest
core / ear disc / purple scarf) — rebuild owed, none final/integrated;
D3 look verdict on rebuilt candidates. `workflows/` sync owed (not
edited by this lane). CURRENT.md/LEDGER D22 win on conflict.

**Budget D23 update (cycle 13, Neonyne 2026-12-28):** sprite
residency budget **256 MiB max-safe** (was 80 hard/64 target);
masters **512×768 authored in 256×384 cell** (validators
`--master`; runtime cells stay 256×384, masters never resident).
Residency **still FAIL: 914.23 MiB vs 256, audit 15/20, G6 FAIL**;
S1 town 274.47/combat 358.47 FAIL, **S2 163.47 PASS lossless
bound** (arithmetic; flag-off/split/frozen owed). Streaming +
dedupe still needed; ASTC D8 pending (S1/headroom/device/look).
Maker PASS targeted, independent QC owed, device/look NOT RUN.
Evidence `evidence/budget-cycle13/`; `workflows/` sync owed.
CURRENT.md/LEDGER D23 win on conflict.

**Cycle 13 (synced cycle 14):** full suite **GREEN headless
634 tests / 44,640 asserts / 0 failing / 0 SCRIPT ERROR** (maker,
QC owed, moving tree not frozen; 12 prior fails were stale
pre-Signature pins in 2 tests, test-only fix, production unchanged;
`evidence/suite-cycle13/`); independent **QC12 PASS as-stated**
(adapter flag-off/S-10/flask PASS, S-12 NOT PASS, audit then 14/20
FAIL; confirms G6 FAIL + G5 NOT PASS, upgrades nothing;
`evidence/qc-cycle12/`); Elyra **halo H0–H4 candidates A/B/C**
(15 layers + 15 composites, maker conformance + validator PASS,
B feet WARN; 8-dir spec only, no turnaround art; composites
D22-non-conforming — rebuild bodies to spine-core/no-ear/
purple-lining-only, then re-composite; look NOT RUN;
`evidence/elyra-halo-cycle13/`). D22 spine core + D23 256/master-512
stand as above. **Gate 1A still 0/2, Chapter 1 NOT READY, G6 FAIL;
device/listening/playtest/look NOT RUN.** Decision pack item 1
synced to D23 cycle 14; `workflows/` sync owed. CURRENT.md wins.

**Cycle 15 (synced cycle 16):** D24 crystals ditched/0 idle, D25 locked
refs (purple scarf kept, spine core back 8 orbs), D26 Dual pure-crystal
daggers separate layer (Sword/Scythe paused). Elyra candidates in
`evidence/elyra-final-cycle15/`: model sheet + layered masters
(validator PASS/WARN height+feet, heuristic not hand-authored);
idle A/B/C s/w/n only, 36 composites/144 layers, transform-derived
(hand poses owed — artist limit); walk S/N/W/E 8f built, hand-authored
final **FAIL/not claimed**, diagonals NOT RUN; combat Dual/Sword/
Scythe/hurt-death 5f sheets on 768 canvas, placeholder weapons;
weapon-dual 11 attack frames composite/weapon/trail, validator PASS/
WARN. Previous detailed candidate **FAIL by 2 artist reviews, do not
use**. Independent **QC13 PASS as-stated, full suite GREEN 638/
44,710/0** (maker 634/44,640/0, moving tree). Residency cycle14 split
pipeline PASS on copies, audit still **15/20 FAIL, 914.23 vs 256,
G6 FAIL**. **Gate 1A 0/2, Chapter 1 NOT READY, final art 0, look/
device/listening/playtest NOT RUN.** Pack:
`DECISION-PACK-CYCLE15-2026-12-28.md`; `workflows/` sync owed.

**Budget D27 update (cycle 16, Neonyne 2026-12-28): NO hard RAM cap — target 12 GB RAM class first, do not use it all, leave headroom; resident sprites ~512 MiB guide / full game ~1.5–2 GB guide, guides not hard gates; optimize/stream still required.** Supersedes D23 256 max-safe budget (masters 512×768 in 256×384 cell stand, never resident; resident-master S2 541.47 over guide). Static worst **914.23 MiB over guide = WARN**, audit **12/15 hard PASS + guide 3/5 within** (hard FAILs oversize 36 / dup 48.54 / credit inactive); S1 town 274.47/combat 358.47 **PASS arithmetic within guide**, **S2 163.47 PASS lossless bound** (flag-off/split/frozen owed). Residency is a guide, **not a FAIL gate solely on budget**; G6 stays **NOT PASS** (frozen Q-1/FPS NOT RUN, credit inactive), Gate 1A 0/2, Chapter 1 NOT READY. Maker PASS targeted, QC owed, device NOT RUN. Evidence `evidence/budget-cycle16/`; `workflows/` sync owed. CURRENT.md/LEDGER D27 win on conflict (earlier D23 residency-FAIL lines above are as-measured history).

**Cycle 16 (synced cycle 17):** Independent **QC15 FAIL as stated**
(`evidence/qc-cycle15/` — validator PASS 26+26/metrics mostly exact,
but idle tear 18/36 detached 18,051–40,600 px + 3 README
misstatements; `--elyra-final` idle/walk/weapon FAIL off-palette).
**Idlefix** (`elyra-idlefix-cycle16/`) tear fixed maker (detached
0–60 px, plain PASS 36+36; `--elyra-final` still FAIL sole
off-palette), QC owed. Elyra **colour** candidate fixes artist FAILs
(crimson eyes, purple desat, scarf shortened, black lift/rim, gold
legs bronzed, 9-seg spine channel vs D25 8 orbs) + **layers**
candidate registration PASS/`--elyra-final` PASS no WARNs (heuristic,
not hand-authored; colour↔layers not merged); **8-dir derived**
idle/walk candidates validator PASS (hand turnaround owed);
**portraits** 8 expressions+H0–H4 candidate (scarf/halo/choker/face
limits). Standing artist FAILs: walk hand-final, idle
transform-derived, previous detailed candidate FAIL by 2 reviews —
do not use. **EF9 cycle16 capture PASS** 56/56 + D25 true-scale
composite labelled (in-engine still pre-D25 crystals=12), look NOT
RUN. **Gate1A registers** G2/G3/G9/G10 NOT PASS (POI p90 6.20 s +
every-prop 4-dir matrix headless PASS; `GAP-BRIDGE-PLAIN`/
`GAP-VISTA-FALLBACK` FAIL legs, inventory PH-01…PH-20, diary NOT
RUN). **UI** sanctuary menu reachable + S-10 labels + dp audit PASS
headless (S-12 still NOT PASS, device NOT RUN). **Audio** Signature
unique cue candidate wired (82/94/113, scratch tests PASS, listening
NOT RUN; G11 pose/phone/D4 open). **Cast gaps** candidate 448 frames
**validator FAIL inherited** all 4 sets, Millow/Ford art FAIL/spec
only, integration NOT RUN. **Residency-adopt** dry-run PASS 19/19,
cast+Elyra-body scope recommended, nothing adopted (go/baked-shard/
audit-semantics owed); D27 guide stands, 914.23 WARN, G6 NOT PASS.
**Gate 1A 0/2, Chapter 1 NOT READY, final art 0, look/device/
listening/playtest NOT RUN.** Pack:
`DECISION-PACK-CYCLE17-2026-12-28.md`; `workflows/` sync owed.

**Cycle 18 (synced cycle 19):** **D28 no borders — open soft gating**
applied maker-only (`evidence/gate-softgate-cycle18/`, test PASS
4/45 + regressions; border-prep superseded): traversal open, story
locks/quest refusal/band scaling only, border FAIL legs removed as
G2/G10 legs (vista fallback = G3 collision debt, empty plain =
content debt), streaming proximity-only/non-dormant eligible;
G2/G3/G9/G10 NOT PASS, human/device/QC NOT RUN/owed. **Residency
adoption EXECUTED** cast+Elyra-body (`residency-adopt-cycle18/`):
88 PNG+46 .tres placed, loaders rewired, flag on, targeted suites
PASS; audit 14/15 hard + guide 3/5 **FAIL overall** (duplicate
12.54 MiB FAIL, static 731.23 WARN vs D27 ~512 guide, S2 163.47
within guide, oversize 0, lossless credit PASS), **G6 NOT PASS**;
baked-shard retire/keep, spawn-idle cap hole, full suite/QC/device
NOT RUN/owed. **Elyra merge candidate** (`elyra-merge-cycle18/`):
colour+layers merged on registered layers, detailed 9-orb spine
restored (cyan bar rejected), 128-colour palette, validator PASS
static/idle/walk f0 (inherited feet WARNs), look/integration/
registration unification NOT RUN/owed, not final. **Millow/Ford**
8-dir idle+talk candidates from existing authored masters
(`cast-millow-ford-cycle18/`, 80+80 frames, figure 325/313),
validator FAIL inherited semi-transparent/talk-subset classes,
look divergences (Millow no cap; Ford hood+green vs hat+rust),
integration NOT RUN. **Cast fix** (`cast-fix-cycle18/`): 448 enemy
frames 0 per-file FAILs (semi 0%, feet 367–368, death min 7.84%),
batch FAIL death 8-dir subset rule only, independent validator
NOT RUN, idle/walk untouched. **Push prep BLOCKED**
(`push-prep-cycle18/`, stale live-tree snapshot — regenerate after
freeze; zero-assets push go given, integrator executes, no git by
sync lane). **Gate 1A 0/2, Chapter 1 NOT READY, final art 0, look/
device/listening/playtest NOT RUN.** Pack:
`DECISION-PACK-CYCLE19-2026-12-28.md`; `workflows/` sync owed.

**Cycle 19-20 (synced cycle 20):** cast integrated cycle19 (`cast-integrate-cycle19/` verify PASS 0 fails, split 120 pages; QC19 checks fails=0; artist re-review candidate PASS/conditional, final FAIL all, look NOT RUN; push snapshot 581 stable-include/10 hold, point-in-time, regenerate after freeze). Residency cycle20 (`residency-gate-cycle20/`): duplicate 12.54→1.29 MiB fixed, audit **15/15 hard PASS** frozen-window, guide 3/5, static 947.98 WARN vs ~512 guide, S2 163.47, **G6 NOT PASS**, `test_npc_lazybind_cycle4` **FAIL**. Cast cycle20: Millow/Ford candidate validator **PASS both**, integration NOT RUN; enemy death structural PASS 8/8, atlas-alpha FAIL all sets, older-4 art FAIL, villager/boss-phase/damage gaps FAIL/not delivered. Elyra cycle20 8-dir idle/walk/attack/hurt + portraits/dual-dagger candidates validator PASS, derived/procedural limits, look/integration NOT RUN. Town/EF9 recapture PASS 42/42 look NOT RUN; systems/audio/UI targeted PASS, full suite **INCOMPLETE** (900 s timeout, import+quiet rerun owed). **Gate 1A 0/2 (0/11 G1A-G, 0/7 G1A-P), Chapter 1 NOT READY, strictly-final art 0, device/listening/playtest/look NOT RUN.** Handoff `handoffs/2026-12-28-cycle20-roadmap-sync.md`; `workflows/` sync owed.

**Non-art 2026-12-29 (maker + independent QC, moving tree HEAD `1feeca80`; art after cycle 20 not synced here):** lazybind fixed (`evidence/lazybind-atlas-code-2026-12-29/`): headless `--import` generated 13 missing split-page `.ctex` (0 missing/120 split PNGs), pins to 5 named NPCs (10 pages/60.0 MiB), `test_npc_lazybind_cycle4` **PASS 4/83** (far 60.000/10 → plaza 127.500/184), `test_cast8_01_enemy_sprite` PASS 15/464, regressions PASS (cast8_02 6/351, adopt 4/38, dup 3/158, cast-residency 9/51, softgate 4/45). `page_split.py` quantized-alpha guard **PASS** (16/16; real tree refuses exit 1, 24 quantized sources, writes nothing); shipped atlas alpha **FAIL** until alpha-exact art rebuild. Independent QC (`evidence/qc-nonart-2026-12-29/`) **PASS**: lazybind exact, guard, systems hardening (`test_systems_hardening_20261229` 8 tests; combined targeted 27/578/0), Playbook validator (`validate_studio.py` exit 0, 135/16/28/160 routes; finder 53 OK). **Import-before-autotest enforced** (`evidence/import-before-autotest-2026-12-29/`, maker; independent QC PASS `evidence/qc-import-before-autotest-2026-12-29/`): `run_blazium.sh autowork|autotest|playthrough|run` import first/fail closed, `proof_ladder.sh` blocks AUTOTEST/RUNTIME/BUILT as NOT RUN if IMPORTED fails; stub tests 7/7 PASS, real-tree import/full suite NOT RUN by that lane. Full Autowork suite **NOT RUN** (QC attempt OOM-killed exit 137, 0 FAIL lines before kill). **Gate 1A 0/2 (0/11 G1A-G, 0/7 G1A-P), Chapter 1 NOT READY, strictly-final art 0, G6 NOT PASS, device/listening/playtest/look NOT RUN.** No art edited, no push, no APK; `workflows/` sync owed.

**Gate 1A proof + chunk guard 2026-12-29 (maker + independent QC PASS, moving tree HEAD `1feeca80` + uncommitted lanes; evidence `evidence/gate1a-route-proof-2026-12-29/`, `evidence/qc-chunk-delta-gate1a-2026-12-29/`):** `run_blazium.sh gate1a` **PASS 46/46, exit 0, 0 FAIL/SCRIPT ERROR** (maker run 6 + QC rerun, identical): boss in-route input-only TTK 22.8 s/42 hits/phases [1,2,3]/HP 100→34 no top-up, fresh-save claim/autosave/reload PASS, Ford-before-Millow + cart-early refusal/cart-after-both PASS, chapter 2 reached; baseline 35/35. Chunk activation delta guard **PASS 9/68/0** after QC fixed tick-prompt/threaded-stale/`already_active` holes; regressions streaming_lane 10/113, systems_cycle2 8/90, ch1_playthrough 3/41. Flagged open: auto cache-hit re-instantiation (fails closed), resident `auto=false` semantics. Validator **PASS** exit 0 (139/16/28, 160 routes, 0 missing). **Gate 1A still 0/18 (0/11 G, 0/7 P), Chapter 1 NOT READY, strictly-final art 0; human/device/listening/look/frozen/full-suite NOT RUN.** No art edited, no push, no APK; `workflows/` sync owed.

**Full suite PASS 2026-12-29 (non-art sync, CURRENT/STATUS/roadmap only; no art/code/assets edited, no push, no APK):** full Autowork suite **PASS 722 tests / 45,697 asserts / 0 failing**, independent QC **PASS**; studio validator **PASS** exit 0 (`tools/studio/validate_studio.py`, 146 topics / 16 roles / 28 tool files, 160 routes, 0 missing; rerun by this sync lane). Supersedes the earlier 2026-12-29 full-suite NOT RUN/OOM (exit 137) and cycle-20 INCOMPLETE verdicts as current state (kept above as history). **Gate 1A still 0/18 (0/11 G, 0/7 P), Chapter 1 NOT READY, strictly-final art 0, G6 NOT PASS; human/device/listening/playtest/look/frozen-tree NOT RUN.** `workflows/` sync owed.
