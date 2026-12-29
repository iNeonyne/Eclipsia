> **CURRENT TRUTH 2026-12-29 23:08 (story/roadmap review; supersedes
> Unity/HD-2D/grey blocks below, kept as history):** Blazium + GDScript,
> Cainos Basic base style, chibi whole-sprite Elyra variant 3 elegant,
> studio resumed, device test deferred by user. Gate 1A **0/18**,
> Chapter 1 **NOT READY**, final art **0**, device/FPS/touch/listening/
> playtest/look **NOT RUN**. Reordered roadmap: WORKFLOW-2026-12-29
> §16.5 R0-R6. A-114 combat canon + D4/corpus A-106 rulings owed.

# Gate 1A ↔ P-phase map (recorded 2026-12-28, GATE-MAP-01)

> **UNITY WORKFLOW TRUTH 2026-12-29 (user direction, supersedes stale HD-2D/Blazium-first wording below; history preserved, do not follow conflicts):** Eclipsia moves to **Unity** workflow now — proof slice first, then decision gate, no full migration before user look/feel verdict. Chapter 1 first, **grey, no textures, simple layout**, open isometric, mobile Android (POCO X6 Pro class). Art: **3D detailed anime**; 2D kept only for UI/portraits/textures. **Assets kept; Chapter 1 map deleted by user choice, no archive** — rebuild fresh simple in Unity, do not restore/copy old map as active. Characters/mobs: **simple 3D placeholders only; no mob/character 3D models until user says** (Mint CC0 bases are candidate bases only). **MC/Elyra updates only inside hourly studio update**, not separate updates. Gate 1A **0/18**, Chapter 1 **NOT READY**, strictly-final art **0**; device/FPS/touch/listening/playtest/look NOT RUN.
>
> **Clean Unity workflow:** read `workflows/146-unity-unity7.md` first for any Unity task (finder: `python3 workflows/find_playbook.py "unity addressables gltfast humanoid"`). Unity 6.7 LTS compatibility first; **Unity 7 beta feature only if proven better** than 6.7 in recorded test/device proof, labelled beta-risk, with fallback. C# clean structure, data/dialogue/story as text/JSON separate from code, pinned package versions + lockfile, one plugin at a time with proof + licence recorded. Day-1 free stack: URP, Input System, Cinemachine, Addressables, **glTFast (required: Unity cannot import GLB natively; M2 59 + Mint bases are GLB)**, uGUI/TextMeshPro, AI Navigation, Test Framework, Yarn Spinner, DOTween free; UniVRM/MToon only if VRM route (VRM 1.0 only). No paid plugin/purchase without approval.
>
> **Non-negotiables before first Unity build:** **Addressables remote catalog + content-state preservation set up before first build** or small updates never work; durable Android keystore decision; signing break vs Blazium debug APK noted. Small updates = Addressables (GitHub test channel; Play build later = Play Asset Delivery/In-App Updates, self-updater removed). **Humanoid** rig/retarget is the character win (Mint bases unrigged: rig → Humanoid Avatar → retarget proof or honest FAIL).
>
> **Proof tooling (adapted Danm72/ai-gamedev-kit ideas, MIT):** dev-only JSON **bridge** (`get_state`/real input/`screenshot`, localhost, stripped from release/Play), API lookup do-not-guess pinned to exact editor/package versions, **guard** hooks (`tools/unity_guard.py`), **process cap** (`tools/engine_slot.sh`), proof before done (player-camera screenshot at game size, test failed first or independent breaker). CLI stays backbone; Beckett/Unity MCP = live-debug extra only, tested on copy. Independent code QC, makers never self-QC; honest PASS/FAIL/NOT RUN; no push/APK/release without explicit approval for that release; no force-push; Pixel Snapper banned.
>
> **Multi-Muse lanes (user 2026-12-29: include M2 in Unity rewrite; set studio up for two or more Muses):** Lane A (this Muse) = integrator default + Unity proof/core/integration/QC coordination, MC candidate, keep other Muses updated. **M2 (Lane B) now also codes Unity C# in separate claimed files/systems** (Playbook 137 §9 + claim board), plus its Chapter 1 mesh work under the same mesh rules: mesh only, no textures, no mobs/characters, max parallel, do not send/show below 90% QC/reviews, old different = variant keep. Future Muses join as Lane C, D, … by onboarding (137 §9.7), never by editing unclaimed files. One integrator per cycle; disjoint write scopes; interface contracts first; **makers never self-QC code/proof — QC Muse ≠ maker Muse**. Keep M2/other Muses updated with docs only — **never send 3D model files** unless user changes the sharing rule. Hourly studio card on the hour (MC inside it only); hard rule: at 10M tokens left stop everything and upload everything to GitHub.


> **CURRENT TRUTH 2026-12-29 12:00 Asia/Damascus (supersedes stale HD-2D wording below): Chapter 1 first; user does not care about rest yet. Art style: 3D detailed anime. Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0. Tokens 152M remaining. Code independent QC route PASS; full suite/device/listening/playtest/look/frozen-tree NOT RUN. Elyra MC merged candidate only, no weapons, hair/face included, not final/integrated; next verdict/retopo/UV/texture/rig. M2: 35 Chapter 1 prop meshes candidate, rest buildings/vegetation/terrain running, mesh only, no textures, no mobs/characters until user says, 90% QC before send. Old different models = variants, do not delete everything old. Playbooks 141 texture, 142 hair, 143 face, 144 rigs/bones, 145 3D animation. Roadmap Space manual update only; this file update does not auto-refresh Space.**
>

> **Crystal companion/shards DITCHED/PAUSED for now (Neonyne, 2026-12-28, cycle 14, LEDGER D24):** no floating crystals in Elyra idle design (idle crystal expectation **0**); the 6 faceted white variant-B proposal is **ditched/paused, not a lock**. Existing candidates with floating idle crystals are **non-conforming** for idle — rebuild owed, none final/integrated. **Weapon-form implications OPEN user decision:** Dual/Sword/Scythe shard assembly (keep / redesign / replace) is undecided; combat is **not redesigned** by this update and existing shard code stands as-is pending that decision, not as endorsed final design. `workflows/` sync owed (not edited by this lane).

> **Doc/count sync 2026-12-29 (docs + validator only): Gate 1A
> 0/18 criteria PASS (0/11 G1A-G + 0/7 G1A-P; sub-gates 0/2),
> Chapter 1 NOT READY — unchanged.** Playbook inventory verified
> 138 topics / 16 roles / 28 tool files / 152 finder routes
> (143 `workflows/*.md` files incl. 5 non-topic files). Latest
> code proof in CURRENT.md: A-102 frozen-window suite maker PASS
> 732/45,856/0 (independent QC NOT RUN, orphan leak leg open)
> and residency LRU targeted maker PASS 30/357 (QC NOT RUN);
> neither passes a gate criterion. Human/device/listening/
> playtest/look/frozen-tree NOT RUN.
>
> **A-107 sync 2026-12-29 (non-art, docs only): Gate 1A 0/18
> criteria PASS (0/11 G1A-G + 0/7 G1A-P; sub-gates 0/2),
> Chapter 1 NOT READY.** Latest verified state is in
> `CURRENT.md` (2026-12-29 non-art: lazybind PASS 4/83 + QC PASS
> targeted, page_split alpha guard PASS / shipped atlas alpha
> FAIL, systems hardening PASS, import-before-autotest enforced;
> full suite/device/listening/playtest/look NOT RUN, G6 NOT PASS;
> cast integrated cycle19, Elyra candidate-only cycle20).
> Where the dated header/table below conflicts with CURRENT.md,
> CURRENT.md wins; no criterion verdict changes by this sync.
> **MC (Elyra) placeholder direction:** placeholder/candidate
> only, not final/integrated, strictly-final art 0, look verdict
> NOT RUN; labelled+inventoried placeholder is allowed for
> G1A-G, placeholder-zero (G1A-P item 1) is FAIL.
>
> One vocabulary for "ready". Criteria of record:
> `docs/docs/06_ROADMAP_AND_ACCEPTANCE.md` §5 ("doc06"; not
> `studio/06-VERTICAL-SLICE-PREP.md`, whose §5 is the Elyra model
> list, nor `workflows/06-level-town-design.md`) — G1A-G 11
> items, G1A-P 7 items, 18 total. Phases: `03-ROADMAP-P0-P1.md` §2 **A–G**
> (old P0–P6 retained below for traceability only). This map passes
> nothing by itself. A gate passes only when every required
> criterion is PASS on an identified/frozen tree; NOT RUN/BLOCKED on a
> required item = not passed. Verdicts below: GATE1A audit 2026-12-28,
> updated studio cycle 2 with game cycle 1+2 proof (HEAD `123a049` +
> uncommitted cycle-2 lanes, evidence `studio/evidence/*-2026-12-28/`
> and `*-cycle2/`; **updated cycle 12 with cycle-10/11 evidence**
> (`evidence/{qc,ef9-recapture,gate1a,residency}-cycle10/`,
> `evidence/{gate1a,residency,validator,elyra-pixel-bc}-cycle11/`).
> **Gate 1A 0/2 (0/11 G1A-G, 0/7 G1A-P); Chapter 1 NOT READY.**
> QC10 PASS targeted, EF9 capture PASS/look NOT RUN, Elyra A/B/C
> candidates, validator D21, G5/G11 progress — none passes a criterion
> by itself; residency FAIL (914.23 MiB, G6) stands, ASTC4 pending.
> > **D23 cycle13:** budget 256 MiB max-safe (was 80/64), masters
> 512×768 in 256×384 cell; 914.23 still FAIL vs 256, audit 15/20,
> S2 lossless bound 163.47 PASS arithmetic, G6 still FAIL.
> **Updated cycle 14 with cycle-13 evidence:** full suite green
> headless 634/44,640/0 (maker, QC owed, moving tree), QC12 PASS
> as-stated, halo H0–H4 candidates A/B/C (maker PASS, look NOT RUN,
> composites D22-non-conforming). No criterion verdict changes:
> Gate 1A 0/2, G5/G11 NOT PASS, G6 FAIL.

> **Updated cycle 16 with cycle-15 evidence:** Elyra sheet/layers/
> idle/walk/combat/weapon candidates (maker PASS/WARN, artist FAILs:
> walk hand-final, idle 3-dir transform, heuristic layers), D24/D25/
> D26, **QC13 PASS, suite GREEN 638/44,710/0**, residency cycle14
> split PASS on copies but audit **15/20 FAIL 914.23 vs 256, G6 FAIL**.
> No criterion verdict changes: Gate 1A 0/2, final art 0, look/device
> NOT RUN. Pack `DECISION-PACK-CYCLE15-2026-12-28.md`.

> **D27 cycle16 (Neonyne): NO hard RAM cap — target 12 GB RAM
> class first, do not use it all, leave headroom; resident
> sprites ~512 MiB guide / full game ~1.5–2 GB guide, guides
> not hard gates. Residency over guide (914.23 MiB) = WARN/
> optimization debt, not a FAIL gate solely on budget;
> streaming/optimization still required.** Audit 12/15 hard +
> guide 3/5; S1 town/combat + S2 bounds within guide arithmetic.
> G6 stays NOT PASS (frozen Q-1/FPS NOT RUN, credit inactive).
> No criterion passes by this: Gate 1A 0/2, Chapter 1 NOT READY,
> device NOT RUN, QC owed. Evidence `evidence/budget-cycle16/`.
>
> **Updated cycle 17 with cycle-16 evidence:** QC15 **FAIL**
> (idle tear 18/36) → idlefix maker (detached 0–60 px, off-palette
> FAIL remains); Elyra colour/layers/8-dir-derived/portraits
> candidates (artist FAILs/limits, look NOT RUN); EF9 cycle16
> capture PASS 56/56 (in-engine pre-D25 crystals=12); Gate1A
> registers G2/G3/G9/G10 NOT PASS (border FAIL legs); UI sanctuary
> reachable/S-12 NOT PASS; audio Signature cue candidate (G11 pose/
> listening open); cast candidate validator FAIL inherited;
> residency-adopt dry-run PASS/not adopted, D27 guide WARN.
> No criterion verdict changes: Gate 1A 0/2, Chapter 1 NOT READY,
> final art 0, device/listening/playtest/look NOT RUN.
> Pack `DECISION-PACK-CYCLE17-2026-12-28.md`.
>
> **D28 cycle18 (Neonyne): NO BORDERS — open soft gating.**
> Traversal open; soft gating only (story locks, quest refusal, band scaling); border FAIL legs removed as G2/G10 legs (vista fallback = G3 debt); streaming proximity-only, non-dormant eligible regardless of story flags. G2/G3/G9/G10 stay NOT PASS, Gate 1A 0/2. Evidence `evidence/gate-softgate-cycle18/`.
>
> **Updated cycle 18 with cycle-17 prep + QC16/QC17:** QC16
> **FAIL minor** (audio endpoint wording; substantive PASS);
> Elyra integration prep manifest 41/211 **not adopted**;
> QC17 **FAIL as stated** (manifest PASS exact; loader contract/
> dry-run/residency/shard-blocker defects, fixes owed). No
> criterion verdict changes: Gate 1A 0/2, Chapter 1 NOT READY,
> final art 0, device/listening/playtest/look/adoption NOT RUN.

## Why P1≠G1A-G and P2≠G1A-P (the old shorthand was wrong)
P1 exit proves a greybox street loop; G1A-G additionally requires the
full Chapter 1 fresh-save playthrough, open-West proof (Q-8), APK
packaging, touch layout, placeholder inventory, Q-9/Q-14. P2 exit
proves a near-final slice + unit costs; G1A-P additionally requires
placeholder-zero production build, device proof (§9), listening, and
Neonyne's POCO playtest verdict. So phases *feed* gates; gate verdicts
are taken in Phase B/D (G) and Phase E (P), not at old P1/P2 exits.

| Phase (03 §2) | State 2026-12-28 | Feeds | Gate verdict taken |
|---|---|---|---|
| A Residency & truth | **NOT PASS** — **no hard RAM cap (D27): 12 GB class first, don't use it all, leave headroom; sprites ~512 MiB guide / game ~1.5–2 GB guide, not hard gates.** Residency **914.23 MiB over guide = WARN** (not FAIL solely on budget), audit **12/15 hard PASS + guide 3/5 cycle16** (hard FAILs oversize 36/dup 48.54/credit inactive; S1 town 274.47/combat 358.47 PASS + **S2 163.47 PASS lossless bound arithmetic within guide**, ASTC4 40.87); **ASTC4 pending Neonyne** (D8, headroom/device/look), planner wired default-off, split pipeline PASS on copies, ship split/dedupe/frozen rerun owed — **streaming/optimization still required** | G6 | — |
| B Gate 1A proof | in progress as bookkeeping; **0/11 G, 0/7 P** (suite green headless cycle13 maker/QC-owed + QC12 PASS as-stated pass no criterion) | all G1A | **G1A-G then G1A-P verdicts** |
| C HD-2D sprite cast | partial — Elyra metadata PASS; cast/enemy 8-dir unwired FAIL, shard countability FAIL, navy elsewhere no longer FAIL (D21 blue allowed), EF9 capture PASS cycle10 (56/56) / look NOT RUN; Elyra A/B/C + halo H0–H4 candidates cycle13 (A QC metrics PASS, B/C maker/validator PASS, halo maker/validator PASS, none final, palette pending, ear resolved none D22, composites D22-non-conforming/rebuild owed); validator D21 applied cycle11 (QC11 PASS); Elyra look lock 2026-12-28 (LEDGER D15): variant C combat gown/high-slit layered skirt/thigh boots/light armour/less arm armour, white crystals never purple, black cloth gloves with gold trim kept (replaces skin-hands lock), candidate reference only not integrated/final, earlier pixel sprite candidate rejected; android cues D16 as amended by D22 (options 1+2: full-health subtle seams, ring irises, short BLUE spine core upper back/3 segments, no chest core; hurt = left chassis damage reveal; ceramic doll option 3 NOT chosen; NO ear units resolved none; purple inside lining only, scarf ambiguity flagged; dress gold minimal; no centre panel; final palette PENDING; masters 512×768 in 256×384 cell D23); glove/variant-C/D22 identity check NOT RUN | G1A-P items 1, 3 | — |
| D Chapter 1 playable | partial — scripted route PASS 35/35 cycle10, town collision PASS headless, full suite green headless cycle13 (maker, QC owed, moving tree); human playthrough/boss in-route NOT RUN; D1/D12 decided+applied cycle9; G5 S-10 PASS/S-12 NOT PASS (QC12 PASS as-stated), G11 corpus+Signature progress (pose/cue/phone/D4 blockers) | G1–G5, G9–G11 | G1A-G input |
| E Device proof | **NOT RUN** — local debug APK BUILT sub-leg PASS (cycle3 248 MiB, cycle9 139.2 MiB, not sent; old FAIL-config superseded); install/smoke/device NOT RUN | G7, G8, G1A-P items 2, 4–7 | G1A-P input |
| F Vertical slice | partial — fresh finish/device/unit costs NOT RUN; **measure unit costs via a constrained slice in parallel with C/D, not after E** (sequencing note in 03 Phase F) | G1–G4, G1A-P item 3, forecast | proceed/rework/pivot |
| G Chapters & release | not started, not authorised | — | per-chapter, after G1A-P |

Old P-phase traceability: P0/P1 → A–B inputs; P2 → F; P3 → C–D;
P4 → G1A-G verdict (B/D); P5–P6 → G1A-P verdict (E). P1 exit ≠
G1A-G and P2 exit ≠ G1A-P (see below).

## Criterion map (`docs/docs/06_ROADMAP_AND_ACCEPTANCE.md` §5 → phase → verdict; 0/18 PASS)
| ID | Criterion (short) | Phase | Verdict |
|---|---|---|---|
| G1 | Fresh-save playthrough wake→boss→meal, any-order West | D→B | NOT RUN (headless route PASS 35/35 no-teleport, scripted dialogue/boss, HP topped; human fresh-save + any-order NOT RUN) |
| G2 | Open-region proof, marker-off, POI p90 ≤45 s | D (Q-8) | **NOT PASS** (D28 no borders/open soft gating: border FAIL legs removed by design decision, soft-gate test PASS 4/45 headless maker QC-owed; cycle16 POI cadence PASS headless p90 6.20 s/15 POIs; marker-off human, free-roam cadence at open scale, frozen/QC NOT RUN/owed) |
| G3 | Collision/camera walk-test every prop | D (was P1→P4) | **NOT PASS** (cycle16 every-prop matrix headless PASS: 136 placements 4-dir capsule-cast, 0 unblocked, 2 gates by design; vista fallback box 14.80×3.00×22.69 m = G3 collision debt under D28, authored COL/proxy owed; device camera/seam, frozen, QC NOT RUN) |
| G4 | Combat scope/telegraphs/ult floor/buffer | D/F | NOT RUN (scope leg reconciled cycle1: Ch1 Dual-only enforced fail-closed, ult floor/200 ms buffer code PASS; phone telegraph readability NOT RUN — was FAIL on scope) |
| G5 | Save/sanctuary suite §8 | D | **NOT PASS** (§8 enumerated cycle11; S-10 separation PASS + cycle16 UI labels PASS headless maker QC-owed — throttle/combat-gating/backup owed; **S-12 menu reachable cycle16 but NOT PASS** no allocations/integrity pool; frozen/device NOT RUN) |
| G6 | Truth ladder, FPS-equivalence, Q-1 green frozen | A→B | **NOT PASS** (residency 914.23 MiB over ~512 guide D27 = WARN, **not FAIL solely on budget**; audit 12/15 hard + guide 3/5 cycle16, S1/S2 bounds within guide arithmetic only, credit inactive; ASTC4 pending Neonyne D8; suite green headless moving tree ≠ frozen Q-1, frozen rerun owed; FPS-equivalence NOT RUN; exit leaks remain) |
| G7 | APK packaging BUILT + install/smoke | E (smoke early) | **NOT RUN** (BUILT sub-leg PASS local cycle3+cycle9, not sent, moving tree; frozen export/read-back + install/smoke NOT RUN) |
| G8 | Touch layout/safe area/mirror | D→E | NOT RUN (cycle16 dp audit PASS headless simulated POCO 48.0 dp rows maker QC-owed; device touch/rotations NOT RUN) |
| G9 | Placeholder inventory + uncoached diary | C–D | **NOT PASS** (cycle16 inventory PH-01…PH-20 maker QC-owed, final art 0; uncoached diary NOT RUN, protocol filed) |
| G10 | Q-8 West-opening exit | D | **NOT PASS** (D28: Q-8 redefined to open soft gating — no border register/crossings leg; soft-gate + streaming-scope test PASS headless maker; any-order human, uncoached probe, open-scale cadence NOT RUN) |
| G11 | Q-14 corpus seeded + Q-9 Signature readable | C–D | **NOT PASS** (Q-14 corpus candidate, D4 owed; Signature ring headless + cycle16 unique cue **candidate** wired scratch PASS; blockers unique pose missing, listening/phone NOT RUN, frozen/QC owed) |
| P1* | Placeholder zero, shipped sets listed | A/C | FAIL (all candidate, final 0) |
| P2* | Production audio listened (POCO) | E | NOT RUN (Neonyne gate; registry wired in main headless, lane tests scratch-harness) |
| P3* | Readability one cast family, phone size | C/F→E | NOT RUN |
| P4* | Device proof §9 (thermal/FPS/streaming/touch) | E | NOT RUN |
| P5* | Q-9 final, Q-10/11/12/14 device legs | C/E | NOT RUN |
| P6* | Q-13 lower-tier or claim downgraded | E | BLOCKED (claim = 12 GB-class-first D27; lower-tier later) |
| P7* | Neonyne POCO playtest verdict | E | NOT RUN (Neonyne gate) |

*P1*–P7* here are G1A-P items, not phases — always write G1A-P item N
in reports to avoid the collision. Chapter 1 is ready only after
G1A-P passes (= Phase E + playthrough + device proof + Neonyne verdict);
Chapter 2 production (Phase G) waits for that. CF-1 scope is
enforced in code since game cycle 1 (LEDGER D2, coordinator to
confirm closure); G4's remaining leg is phone telegraph readability.
Biggest current blockers: G6 truth/streaming credit (914.23 MiB
over ~512 guide D27 WARN — not budget FAIL gate; adopt split
cast+Elyra-body/dedupe + frozen/FPS proof, ASTC4 pending, LEDGER D8/D13/D27), G5 S-12 (+ S-10 throttle/gating),
G2/G10 marker-off/any-order human + open-scale cadence (D28 border ruling resolved: no borders), G11 pose/listening/phone/D4, EF9 + Elyra cycle16 look verdict (D3/D25/D26), frozen-tree rerun +
cycle-16 QC (QC15 FAIL/idlefix done maker), device proof NOT RUN. D1/D12 decided+applied cycle9
pass no criterion by themselves. D14 heraldry stands (not reverted);
residual navy no longer FAIL (D21, validator updated cycle11).

## Environment-fit gates EF1–EF9 → phase → Gate 1A (added 2026-12-28)

Owner: Playbook 04 §"Making the 3D environment fit the detailed 2D
cast" (256×384 Elyra vs 128 px/m town proposal). Cycle-1 env-fit
code landed (sorting/contact ellipse/zone tint, headless metrics
PASS; measured door 0.90H vs EF6 1.15–1.35H, cast:town density 1.45
at 128 px/m in band) — measured inputs only. EF9 recapture pack
cycle10 capture PASS, look NOT RUN (below). All EF verdicts are
**NOT RUN proposals** — no style/density lock, and none of them passes
or upgrades any G1A item by itself. EF9 is the only EF verdict gate;
EF1–EF8 are its measured inputs. Desktop/Xvfb A/B can rank variants
but cannot pass EF9: its device leg is Phase E and its look leg is
Neonyne's verdict. Sprite lighting maps (04 SL1–SL8, also NOT RUN)
are an EF7/EF8 implementation dependency, not a separate gate here.

| ID | Criterion (short, 04 owns numbers) | Phase | Feeds G1A | Verdict |
|---|---|---|---|---|
| EF1 | Town density 128 px/m, cast:env ratio 1.25–1.75:1 cap 2:1 | F A/B → C repaint | G1A-P item 3 (readability), item 1 (placeholder-zero repaint scope) | NOT RUN |
| EF2 | Detail hierarchy: Elyra edge/cluster vs quiet town | F → C | G1A-P item 3 | NOT RUN |
| EF3 | Value band: town mid-L*, perimeter ΔL*, greyscale read | F → C | G1A-P item 3; G1A-G item 11 (Signature readable, input only) | NOT RUN |
| EF4 | Saturation ceiling, reserved red/purple budget | F → C | G1A-P item 3 | NOT RUN |
| EF5 | Edge language: Elyra selout vs un-outlined town | F → C | G1A-P item 3 | NOT RUN |
| EF6 | H-ratio scale: doors/props derived from locked H | F lock → C rescale | G1A-P item 3; G1A-G item 3 (collision walk-test re-run after rescale) | NOT RUN |
| EF7 | Grounding: contact ellipse + alpha-scissor cast shadow | F/C (01/24 mechanics) | G1A-P item 3 | NOT RUN |
| EF8 | Shared light: clamped response, floor, per-map presets | F/C (01/24 + SL1–SL8) | G1A-P item 3 | NOT RUN |
| EF9 | A/B proof: locate/silhouette/blind belongs-vs-pasted + POCO FPS/thermal | F visual ranking → E device + Neonyne verdict | G1A-P items 3, 4 (device), 7 (Neonyne verdict) | **Capture PASS cycle16 (56/56, 7/7 sheets incl. D25 true-scale composite labelled; in-engine pre-D25 crystals=12); look/device verdict NOT RUN** |

Sequencing consequence: EF9's Phase F/C ranking must land before Phase C mass
repaint/rescale (EF1/EF6 change every town surface and door), or Phase C
content is built twice. Until EF9 ranks, 64 px/m town surfaces and
the 128×160 hero cell are superseded proposals, not production input.
