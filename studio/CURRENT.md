# Eclipsia Studio — CURRENT (1 page, overwritten each cycle)

> **UPDATE 2026-12-30 10:18 Asia/Damascus (hourly upload stale-audit):** No repo work changed since the 09:18 upload; studio remains stopped per user Stop / "Don't do anything" (this upload is the standing hourly rule only). M2 post-stop iso candidate reports keep arriving with claimed QC only — files held pending approval, none in this repo, none final/integrated/user-approved; treat M2 QC numbers as claims. Stale-audit fix this upload: README/MIRROR top lines corrected from high top-down to ISO LOCK. Skills mirror identical (118 SKILL.md). Workflow copy in `studio/github-workflows/` matches local `.github/workflows/studio-workflow.yml`, which stays excluded (workflow scope). Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0, nothing 100% done; device/FPS/touch/playtest NOT RUN. Locks below unchanged.
>
> **UPDATE 2026-12-30 09:18 Asia/Damascus (hourly upload stale-audit):** Only new file since 08:40: re-QC2 lanes 4/7/8 (`studio/evidence/iso-all-2026-12-30/qc/REQC2-lane4-7-8.md`) — lane 4 73/76 FAIL, lane 7 77/76 PASS-candidate (role 10 style-fail), lane 8 74/75 FAIL, FIX2 not landed. Skills mirror identical (118). Workflow copy current in `studio/github-workflows/`; `.github/workflows/` excluded. Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0, nothing 100% done; device/FPS/touch/playtest NOT RUN. Locks below unchanged.
>
> **UPDATE 2026-12-30 08:40 Asia/Damascus (user Stop + upload):** Studio stopped, files preserved. Lane A iso-all 8-lane candidates stopped mid-run (`studio/evidence/iso-all-2026-12-30/`), M2 latest per-lane packs (extracted, LFS budget exceeded) QC claims 75–77 candidate only (`studio/evidence/m2-iso-latest-2026-12-30/`), td2d QC59 FAIL greybox-only, SpriteFusion QC76 secondary, occlusion QC78, weather style 74 FAIL. Excluded Unity/raw store/secrets/workflow/base PCK. Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0, nothing 100% done; device/FPS/touch/playtest NOT RUN. Locks below unchanged.

> **UPDATE 2026-12-30 08:18 Asia/Damascus (hourly upload stale-audit):** User 07:41: art style is good (candidate only, not final). New candidate work since 07:18: iso occlusion + slice updates/tests (`arena-blazium/iso_candidate/`), iso combat pack (`arena-blazium/combat_iso_candidate/`, QC code fixes, re-QC + look owed), weather v2 layer/assets/masks/tests (`arena-blazium/weather_candidate/`). Candidate QC on record: slice v3 78, people 76, terrain/tiles 79, props v3 77 (all ≥75, candidate only). Skills mirror current. `.github/workflows/studio-workflow.yml` local-only (workflow scope). Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0, nothing 100% done; device/FPS/touch/playtest NOT RUN. Locks below unchanged.

> **UPDATE 2026-12-30 07:18 Asia/Damascus (hourly upload stale-audit):** No repo work changed since the 04:18 upload except the updated `game_sprite_production` skill, mirrored to `studio/skills/`. `.github/workflows/studio-workflow.yml` remains local-only (token lacks workflow scope). Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0, nothing 100% done; device/FPS/touch/playtest/look NOT RUN. Locks below unchanged.

> **UPDATE 2026-12-30 03:25–04:18 Asia/Damascus:** Iso house base = old QC74 style-first house (candidate, user 03:25); always image generation for art, scripts only cleanup/palette/QC/proof/integration (user 03:26). Iso candidate slice assets/code/tests in `arena-blazium/iso_candidate/` + release-readiness evidence + google-play-release/laigter skills — candidate only. Chapter 1 NOT READY, Gate 1A 0/18, final art 0; device/FPS/touch/playtest/look NOT RUN; QC ≥75.

> **LATEST LOCKS 2026-12-30 02:42–03:18 Asia/Damascus (user — win on conflict):** **ISO LOCK** isometric 2:1 Cainos-style, remake all world art, day/night + static lights; height/terraces; context-first super-custom; role-check existing assets before custom; Always Watabou natural settlements; townsfolk keep 48px family custom (31px reference only); Cozy AI rejected for cottage/smithy. **QC ≥75/100 move on** (03:18, supersedes ≥80); style-fit blocker below 75. Detail: HANDOFF §20–23 + top banner, `studio/evidence/iso-lock-2026-12-30/`, `studio/evidence/asset-role-fit-2026-12-30/`. Chapter 1 NOT READY, Gate 1A 0/18, final art 0; device/FPS/touch/playtest/look NOT RUN. Older blocks below are history where they conflict.

> **HEIGHT + CONTEXT-FIRST 2026-12-30 02:42–02:43 (user "Add some hight to the world" + super-custom context rule — candidate only):** World not flat: every Ch.1 area ≥2 elevation levels (E0–E3), landmark on high ground, connectors only (stairs/ramp/bridge/drop): crater rim→floor, sanctuary E2 platform, gate E2, west-road switchbacks, Briarford 3 terraces, Millow low fields/raised mill, Veywatch E3, Banner Shrine hill; face 1 tile row/level candidate, Y-sort (E, feet_y), autotile-only incl. cliffs. Spec `~/workspace/your_files/briarford-height/CH1-ELEVATION-SPEC.md`; WORKFLOW §17, HANDOFF §20; skills map-collision-y-sort/autotile-terrain-transitions/art-qc/cainos-style-copy/create-game-assets updated + mirrored. **Super-custom** (Elyra/cast key, houses/inn/smithy, gate/shrine/sanctuary, Remnant/boss, bridge/cliff/stairs/waterfall, landmarks) made for named place, never generic-then-placed: brief (plot/neighbours/elevation/door-path/footprint-collision-Y-sort/scale/palette-light/camera/states/player action) → greybox slot → fit → in-situ 1280×720 + isolated numbered proof; isolated-only/wrong fit/neighbour clash = QC blocker; variants by place/function. **Chapter 1 NOT READY, Gate 1A 0/18, final art 0, device/FPS/touch/playtest/look NOT RUN.**

> **CYCLE 5 QC 2026-12-30 (independent, `studio/evidence/cycle5-qc/QC-REPORT.md` — wins on cycle-5 state):** Combat **0 BLOCKED/FAIL** (no implementation; user since gave explicit go-ahead to process repo for git upload despite execution-risk check — combat feel still unproven), Music/SFX **84** technical PASS / listening NOT RUN, VFX/UI **68 FAIL** visual proof, Art/Map/Docs **74** mixed (scale tier unresolved: native ~48px authoring + 2×/3× display proposed vs older ~150px wording, user pick owed), Progression **90 sendable candidate doc only**. New candidates: Cainos House Style Bible, Ch.1 people design/custom-art specs, Watabou compare, world/town/city research, expanded `studio/skills/` mirror. **Conflict flagged:** lane4 used Pixel Snapper vs standing **Pixel Snapper banned** — no unban recorded, user ruling owed. **Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0, nothing 100% done; device/FPS/touch/playtest/listening/look NOT RUN.**


> **MAP PLANNING 2026-12-30 (user "Sure use them"):** free Azgaar (region rivers/routes/borders) + Watabou (Briarford street grain) approved **reference only** — plan/data/SVG in `studio/evidence/map-planning-azgaar-watabou-2026-12-30/`, live exports NOT RUN, no paid tools, no production art/canon change, redraw in Cainos/Blazium. Spine crater→Briarford, branches rejoin, soft borders only. Gate 1A 0/18.

<!-- eclipsia-2026-12-30-video-lessons -->
> **VIDEO-LESSONS CONSOLIDATION 2026-12-30 (wins on conflict; full text WORKFLOW §6A + HANDOFF §17):** Ch.1 slice only + hook first 5 min + device-proof gate; 9-element style quantify measured vs Cainos (any FAIL/unmeasured = not sendable, user verdict final); perspective = high top-down front-face ratio, depth = Y-sort/foreground fade/parallax/value bands/contact shadow; picturesque vignettes on walked routes; landmarks at every route decision, loops/shortcuts/soft gates; story gameplay-first with visible carried consequences, core spine vs peripheral optional (peripheral never gates core), authored quests only (no filler); hit formula anticipation→contact→tiered impact bundle→recovery; TileMapLayer stack 32px anti-repeat; eased tweens (UI ignores time scale, rest values, killed on exit); shape language Elyra diamond/soft, Briarford rounded/warm, corruption sharp/fractured, RED telegraphs only; weapons later data-driven (Ch.1 one blade A-114); yt-dlp venv `~/workspace/tools/yt-dlp-venv` verified 2026.12.12 for user-video research. Chapter 1 NOT READY, Gate 1A 0/18, device/playtest NOT RUN.


> **WEAPON RULING 2026-12-30 00:53 Asia/Damascus (user: "I want her to be able to make different weapons to use in fight but this for later" — wins on combat conflict):** **Chapter 1 A-114 unchanged: one crystal blade only**, shards attack-only, no idle crystals. **Later chapters: Elyra can make different weapons to fight with.** Dual/Sword/Scythe + any other forms parked (list not closed); design later as data-driven weapon-form system, **not Chapter 1 scope** — no form-switching/extra weapons/form UI in the slice.

> **SCOPE LOCK 2026-12-30 00:29 Asia/Damascus (game-idea traps audit, user "Sure" — wins on scope conflict):** Too big YES (main risk) / too vague partly / too derivative some / too personal no / too late no. **Chapter 1 playable slice only** until Gate 1A re-proof; cut/park non-serving work (Ch.2–12 production, Dual/Sword/Scythe forms, 3D/Unity revival, mass production ahead of proof) — parked = variant/history, **no deletions**. Hook = first 5 minutes on phone: fluid Elyra, one crystal blade from shards (A-114), RED telegraph dodge, one personhood/ordinary-life beat, clear objective. **Device proof gate closed until POCO proof** — no scale-up, no "playable" claim; headless PASS = logic only. Full audit `WORKFLOW-2026-12-29.md` §1A.


> **TRUTH BLOCK 2026-12-30 00:09 Asia/Damascus (stale-info-audit fix — wins on conflict; older blocks below are history, do not follow conflicts):** Final game is **2D high top-down** (high-angle three-quarter, Y-sort), **Cainos Pixel Art Top Down – Basic is the approved style anchor** (exact hexes in `studio/evidence/cainos-style-sheet/CAINOS-STYLE-SHEET.md`; raw store PNGs never in public repo). Engine **Blazium (Godot fork) + GDScript**, Android/POCO X6 Pro class. **Unity stopped** — Unity APK work stopped by user 2026-12-29 ("Stop apk on unity"); Unity/HD-2D/3D-detailed-anime/isometric/rigged-parts work is proof/variant/history only, do not restart unless user reverses. Elyra/cast/mobs: **whole-sprite chibi, no parts/layers**, 8 directions, 1px outline at game size; variant 3 elegant picked, centre panels/triangle removed entirely 2026-12-30 (user "No remove it"), open-gap cleaned keyframe QC84 candidate awaiting verdict before 8-dir set; Spriterrific forgotten do not use; device/look/audio deferred to wake. **A-114:** one crystal blade Ch.1, shards attack-only, no idle crystals. **Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0, nothing 100% done; device/FPS/touch/playtest/listening NOT RUN.** Cadence: **full report every 3h, GitHub upload every 1h** (merge remote, everything incl. deletions except raw store PNGs/secrets/workflow-scope file; no force-push, no spam between reports). Makers never self-QC; candidate != done; Pixel Snapper banned; hard rule stop+upload at 10M tokens left.

> **RESUME CYCLE 1 2026-12-29 23:06 (user: device later, "3 sure" resume):** New workflow `WORKFLOW-2026-12-29.md` + autonomous-game-dev/skill-gap-audit. Cainos Basic approved Briarford base; free combo downloaded to ~/workspace/assets-library/; Elyra Cainos variant 3 elegant picked, cleaned keyframe candidate, verdict owed before 8-dir. A-114 RULED: one crystal blade Ch.1, shards attack-only, Dual/Sword/Scythe later, no idle crystals. Lanes A town proof / B telegraph / B2 blade / C story / D settlement / F art candidates done; independent QC E: structural PASSes, defects named, **Gate 1A still 0/18, Chapter 1 NOT READY, final art 0, device/FPS/touch/playtest/look NOT RUN (device deferred by user)**. Evidence: studio/evidence/resume-cycle1-lane*/. No publish/push/spend/commit. Older blocks below are history where they conflict with workflow/canon above.

> **Playbooks archived 2026-12-29 (user decision):** all playbooks preserved at `archive/playbooks-2026-12-29/workflows/` (152 numbered, 216 files total, manifest-verified). Archived playbooks are historical reference only, not active authority; `workflows/README.md` is now only a pointer stub. References below to archived paths are lookup-only.

> **STYLE TRUTH 2026-12-29 16:36-16:41 (user: "100% this style", environment pretty, camera "Use it", character scale "Copy his" — supersedes 3D-detailed-anime / isometric / grey-no-texture / 3D-placeholder wording wherever it conflicts; history preserved below, do not follow conflicts):** High-angle **three-quarter top-down** orthographic camera, tilted ground **~50-60° pitch**, upright characters, follow+lookahead, elliptical ground rings/telegraphs (not pure overhead, not classic isometric diamond). **Character scale copy reference: ~150 px tall at 720p, numbered test 140/150/170 in arena slice, user picks readability** (supersedes 170-190 recommendation). **2D characters/mobs as rigged sprite parts** (paper-doll bones + procedural cloak/scarf/hair/halo springs; not frame sheets, not 3D models): **5 authored directions S/SE/E/NE/N + mirror = 8 played**, continuous movement + lean/lag, **not 32** unless slice evidence + user re-decides. Elyra locked design (149, sheet `workspace/user/files/1000536770_21_pels.png` cell 1): symmetric both hip cutouts/thigh boots/arm bands, complete thin gold halo diamond top, strong gold, purple major scarf+cloak lining, centre panel, open back **no spine cores**, no floating crystals idle, no weapon base (daggers parked separate). **Pretty 2D environment with depth, no 3D buildings** (150): painted chunks+autotile+path ribbons, scatter flowers/grass, layered tree/building/prop cutouts base+roof/canopy fade, fog/parallax/foreground. **Fluid combat VFX** (151): continuous slash arcs, ellipse rings, **RED telegraphs only**, dash afterimages, hitstop/shake, density budgeted (impact, not effects reel). Route B 2.5D ground plane + yaw-billboard sprites recommended, Route A pure-2D Y-sort fallback same art/rig, Route C true-3D skeleton not base (152). **Arena proof gate before full rewrite/Chapter 1 scale-up** (152 §4 + `studio/ROADMAP-STYLE-ARENA-CH1-2026-12-29.md`): Elyra rig + pretty arena + dummy mob/RED telegraph + APK on POCO FPS/touch/thermal + independent QC + user look/feel verdict = route/engine decision. Chapter 1 **NOT READY**, Gate 1A **0/18**, strictly-final art **0**, candidate != done. M2: no Unity install there; mesh work parked/variants (no 3D buildings in this style), code-spec/QC + 2D environment/rig support only as claimed; anything can move between Muses if current/version-noted. No push/APK publish without explicit approval; no force-push; Pixel Snapper banned; makers never self-QC; hard rule stop+upload at 10M tokens left (135M at 2026-12-29 16:00).
>
> Roadmap candidate: `studio/ROADMAP-STYLE-ARENA-CH1-2026-12-29.md`. Playbooks 149-152. Older blocks below timestamped history; style truth wins on conflict.

> **STUDIO REVIEW 2026-12-29 (Unity move, docs only):** Chapter 1 NOT READY, Gate 1A 0/18, final art 0. Ready for proof slice only after G0 editor verified (install/login/headless/Android NOT RUN/pending); not ready for full migration. Map deleted no archive, assets kept, rebuild fresh simple grey. Dirty tree at review: main HEAD 1feeca80, 0 ahead/38 behind origin/main, 1,798 entries — no plain pull/rebase/push, no force-push, checkpoint decision owed (options in `studio/evidence/unity-studio-review-2026-12-29/README.md`). M2 docs update prepared, delivery NOT RUN. MC hourly-only. Older truth blocks below are timestamped history; Unity truth block wins on conflict.


> **UNITY WORKFLOW TRUTH 2026-12-29 (user direction, supersedes stale HD-2D/Blazium-first wording below; history preserved, do not follow conflicts):** Eclipsia moves to **Unity** workflow now — proof slice first, then decision gate, no full migration before user look/feel verdict. Chapter 1 first, **grey, no textures, simple layout**, open isometric, mobile Android (POCO X6 Pro class). Art: **3D detailed anime**; 2D kept only for UI/portraits/textures. **Assets kept; Chapter 1 map deleted by user choice, no archive** — rebuild fresh simple in Unity, do not restore/copy old map as active. Characters/mobs: **simple 3D placeholders only; no mob/character 3D models until user says** (Mint CC0 bases are candidate bases only). **MC/Elyra updates only inside hourly studio update**, not separate updates. Gate 1A **0/18**, Chapter 1 **NOT READY**, strictly-final art **0**; device/FPS/touch/listening/playtest/look NOT RUN.
>
> **Clean Unity workflow:** read `workflows/146-unity-unity7.md` first for any Unity task (finder: `python3 workflows/find_playbook.py "unity addressables gltfast humanoid"`). Unity 6.7 LTS compatibility first; **Unity 7 beta feature only if proven better** than 6.7 in recorded test/device proof, labelled beta-risk, with fallback. C# clean structure, data/dialogue/story as text/JSON separate from code, pinned package versions + lockfile, one plugin at a time with proof + licence recorded. Day-1 free stack: URP, Input System, Cinemachine, Addressables, **glTFast (required: Unity cannot import GLB natively; M2 59 + Mint bases are GLB)**, uGUI/TextMeshPro, AI Navigation, Test Framework, Yarn Spinner, DOTween free; UniVRM/MToon only if VRM route (VRM 1.0 only). No paid plugin/purchase without approval. Easy-life setup before proof (Playbook 146 §6G): naming rules, shared grey palette, POCO touch spec, performance budget (30 FPS floor, draws/tris/memory reported), Yarn dialogue format with localisation IDs, licence ledger per plugin/asset, keystore/update-signing backup verified, screenshot comparison same angles numbered.
>
> **Non-negotiables before first Unity build:** **Addressables remote catalog + content-state preservation set up before first build** or small updates never work; durable Android keystore decision; signing break vs Blazium debug APK noted. Small updates = Addressables (GitHub test channel; Play build later = Play Asset Delivery/In-App Updates, self-updater removed). **Humanoid** rig/retarget is the character win (Mint bases unrigged: rig → Humanoid Avatar → retarget proof or honest FAIL).
>
> **Proof tooling (adapted Danm72/ai-gamedev-kit ideas, MIT):** dev-only JSON **bridge** (`get_state`/real input/`screenshot`, localhost, stripped from release/Play), API lookup do-not-guess pinned to exact editor/package versions, **guard** hooks (`tools/unity_guard.py`), **process cap** (`tools/engine_slot.sh`), proof before done (player-camera screenshot at game size, test failed first or independent breaker). CLI stays backbone; Beckett/Unity MCP = live-debug extra only, tested on copy. Independent code QC, makers never self-QC; honest PASS/FAIL/NOT RUN; no push/APK/release without explicit approval for that release; no force-push; Pixel Snapper banned.
>
> **Multi-Muse lanes (user 2026-12-29: include M2 in Unity rewrite; set studio up for two or more Muses):** Lane A (this Muse) = integrator default + Unity proof/core/integration/QC coordination, MC candidate, keep other Muses updated. **M2 (Lane B) now also codes Unity C# in separate claimed files/systems** (Playbook 137 §9 + claim board), plus its Chapter 1 mesh work under the same mesh rules: mesh only, no textures, no mobs/characters, max parallel, do not send/show below 90% QC/reviews, old different = variant keep. Future Muses join as Lane C, D, … by onboarding (137 §9.7), never by editing unclaimed files. One integrator per cycle; disjoint write scopes; interface contracts first; **makers never self-QC code/proof — QC Muse ≠ maker Muse**. Keep M2/other Muses updated with docs only — **never send 3D model files** unless user changes the sharing rule. Hourly studio card on the hour (MC inside it only); hard rule: at 10M tokens left stop everything and upload everything to GitHub.
>

> **Crystal companion/shards DITCHED/PAUSED for now (Neonyne, 2026-12-28, cycle 14, LEDGER D24):** no floating crystals in Elyra idle design (idle crystal expectation **0**); the 6 faceted white variant-B proposal is **ditched/paused, not a lock**. Existing candidates with floating idle crystals are **non-conforming** for idle — rebuild owed, none final/integrated. **Weapon-form implications OPEN user decision:** Dual/Sword/Scythe shard assembly (keep / redesign / replace) is undecided; combat is **not redesigned** by this update and existing shard code stands as-is pending that decision, not as endorsed final design. `workflows/` sync owed (not edited by this lane).

> Updated 2026-12-29, doc/count sync (docs + validator only; no
> push/APK): Playbook inventory verified on disk **146 topics**
> (01–148 excl. cut 11/36; 138 image-to-3D mesh, 139 Marmor
> workflow, 140 parallel 3D modelling, 141 texture making,
> 142 anime hair mesh, 143 anime face mesh, 144 character
> rigs & bones added 2026-12-29;
> 141–143 review/fix loop 2026-12-29: 3D detailed anime
> supersession, hair/face FAIL state, no-weapons parked) / 16
> roles / 28 tool files / **160 finder routes**, 0 missing
> targets. `workflows/*.md` totals 147 files = 142 numeric topics
> + 5 non-topic files (AUDIT-2026-12-27, BOUNDARIES, README,
> ROUTER, eclipsia-roadmap-draft) — 143 is a file count, not a
> topic count. Earlier dated validator bullets below were run on
> the then-current 135-topic/149-route inventory; their counts
> were updated to the current inventory by this sync, verdicts
> unchanged. Latest code proof: A-102 frozen-window suite maker
> **PASS 732 tests / 45,856 asserts / 0 failing**
> (`evidence/a102-suite-freeze-2026-12-29/`; independent QC
> **NOT RUN/owed**, Orphaned Objects 11,057 leak leg open, not a
> frozen-tree/Q-1 claim) and residency LRU-bound targeted maker
> **PASS 30/357** (`evidence/residency-lru-bound-2026-12-29/`;
> independent QC NOT RUN). No criterion verdict changes:
> **Gate 1A 0/18 (0/11 G + 0/7 P), Chapter 1 NOT READY**,
> strictly-final art 0; human/device/listening/playtest/look/
> frozen-tree NOT RUN.
> Updated 2026-12-29, non-art full-suite sync
> (CURRENT/STATUS/roadmap only; no art/code/assets edited, no
> push/APK): full Autowork suite **PASS 722 tests / 45,697
> asserts / 0 failing**, independent QC **PASS**, studio
> validator **PASS** exit 0 (139/16/28, 160 routes, 0 missing;
> rerun by this sync lane) — see Headline bullet. Supersedes
> the earlier 2026-12-29 full-suite NOT RUN/OOM verdicts below
> as current state (kept as history). No criterion verdict
> changes: **Gate 1A 0/18 (0/11 G + 0/7 P), Chapter 1 NOT
> READY**, strictly-final art 0; human/device/listening/look/
> frozen-tree NOT RUN.
> Previous update 2026-12-29, non-art Gate1A-proof/chunk-guard sync
> (CURRENT/STATUS/roadmap only; no art/code/assets edited, no
> push/APK): Gate 1A route proof **PASS 46/46** maker + independent
> QC rerun PASS, chunk activation delta guard **PASS 9/68** after
> QC fixes, studio validator **PASS** exit 0 — see Headline bullet
> + §Non-art 2026-12-29. No criterion verdict changes: **Gate 1A
> 0/18 (0/11 G + 0/7 P), Chapter 1 NOT READY**; human/device/
> listening/look/frozen/full-suite NOT RUN.
> Previous update 2026-12-29, non-art A-107 doc sync (CURRENT/GATE-MAP only;
> no art/code/assets edited, no revert/commit/push): headline
> restated as **Gate 1A 0/18 criteria** (= 0/11 G1A-G + 0/7 G1A-P;
> sub-gates 0/2), **Chapter 1 NOT READY**; MC placeholder direction
> below; `doc06` pointer fixed in GATE-MAP to
> `docs/docs/06_ROADMAP_AND_ACCEPTANCE.md` §5. No criterion verdict
> changes; device/listening/playtest/look/full-suite NOT RUN.
> Previous update 2026-12-29, non-art sync (lazybind/atlas-code maker +
> independent non-art QC + import-before-autotest enforcement;
> art cycles after cycle 20 **not synced by this lane** — see
> §Non-art 2026-12-29 below; evidence
> `evidence/lazybind-atlas-code-2026-12-29/`,
> `evidence/qc-nonart-2026-12-29/`,
> `evidence/import-before-autotest-2026-12-29/`; no art edited,
> no push, no APK). Previous update: 2026-12-28, roadmap sync
> cycle 20 (cycle-19+20 lanes
> synced: cast **integrated cycle19** (Millow/Ford + enemy fix,
> verify PASS, QC19 checks 0 fails; artist re-review candidate
> PASS/conditional, final FAIL); **residency audit 15/15 hard
> PASS** cycle20 frozen-window (duplicate 12.54→1.29 MiB fixed,
> static 947.98 WARN vs ~512 guide, S2 163.47), **G6 still NOT
> PASS**; Millow/Ford validator **PASS both** cycle20 candidate
> (integration NOT RUN); Elyra 8-dir idle/walk/attack/hurt +
> portraits/weapon **candidates** validator PASS, look NOT RUN,
> not integrated/final; town/EF9 recapture PASS 42/42, look NOT
> RUN; systems/audio/UI targeted PASS, full suite **INCOMPLETE**
> (900 s timeout, 0 assert fails partial); `test_npc_lazybind`
> **FAIL**; see §Cycle 19-20 below; handoff
> `handoffs/2026-12-28-cycle20-roadmap-sync.md`; studio md only,
> no git/workflows by this lane).
> This page
> is the only current-state summary; history in `CHANGELOG.md`, gate
> mapping in `GATE-MAP.md`, metrics/decisions in `LEDGER.md`, cycle-2
> decision proposals in `DECISION-PROPOSALS-CYCLE2-2026-12-28.md`.
> PASS/FAIL/NOT RUN/BLOCKED only — internal checks are never
> "Chapter 1 ready".

## Headline
- **Chapter 1: NOT READY. Gate 1A: 0/18 criteria PASS (0/11 G1A-G + 0/7 G1A-P; sub-gates 0/2).**
- **MC (Elyra) placeholder direction:** Elyra remains **placeholder/candidate only** — not integrated as final, **strictly-final art 0**, Neonyne look/identity verdict **NOT RUN**. Placeholder is allowed for G1A-G only when labelled + inventoried (criteria of record `docs/docs/06_ROADMAP_AND_ACCEPTANCE.md` §5); placeholder-zero is a G1A-P requirement and currently **FAIL**. No candidate/keyframe cycle is presented as done or as art progress by this non-art sync; art cycles after cycle 20 remain not synced here.
- **Full Autowork suite PASS 2026-12-29 (independent QC PASS):**
  **722 tests / 45,697 asserts / 0 failing**; studio validator
  **PASS** exit 0 (`tools/studio/validate_studio.py`, 146 topics
  / 16 roles / 28 tool files, 160 routes, 0 missing; rerun by
  this sync lane). Supersedes earlier 2026-12-29 full-suite
  NOT RUN (OOM-killed QC attempt, exit 137) and cycle-20
  INCOMPLETE as the current full-suite verdict. **No gate
  criterion passes by this: Gate 1A still 0/18 (0/11 G + 0/7 P),
  Chapter 1 NOT READY, strictly-final art 0, G6 NOT PASS;
  human/device/FPS/touch, listening, look, frozen-tree rerun
  NOT RUN.**
- **Non-art 2026-12-29 (maker + independent QC PASS targeted, moving tree):** `test_npc_lazybind_cycle4` FAIL **fixed, PASS 4/83** (headless `--import` generated the 13 missing split-page `.ctex`; pins to 5 named NPCs, far 60.000 MiB/10 → plaza 127.500/184; QC PASS exact); `test_cast8_01_enemy_sprite` PASS 15/464; `page_split.py` quantized-alpha guard **PASS** (16/16, real tree refuses 24 quantized sources, writes nothing) — shipped atlas alpha still **FAIL**, alpha-exact art rebuild owed; systems hardening **PASS** (8 tests; QC combined targeted 27/578/0); Playbook validator **PASS** (139/16/28, 160 routes, finder 53 OK). **Import-before-autotest now enforced** in `game/tools/run_blazium.sh` + `proof_ladder.sh` (stub tests 7/7 PASS, independent QC PASS `evidence/qc-import-before-autotest-2026-12-29/`; real-tree import/full suite NOT RUN). Full Autowork suite then **NOT RUN** (QC attempt OOM-killed exit 137, 0 FAIL lines before kill), since **PASS 722/45,697/0 + QC PASS** (bullet above); device/listening/playtest/look NOT RUN; **G6 NOT PASS**.
- **Gate 1A route proof + chunk delta guard — independent QC PASS
  2026-12-29 (moving tree, HEAD `1feeca80` + uncommitted lanes;
  evidence `evidence/gate1a-route-proof-2026-12-29/`,
  `evidence/qc-chunk-delta-gate1a-2026-12-29/`):** `run_blazium.sh
  gate1a` (import first, isolated save prefix) **PASS 46/46 checks,
  exit 0, 0 FAIL/SCRIPT ERROR** on maker run 6 and QC rerun
  (identical numbers): boss killed in-route input-only (TTK 22.8 s,
  42 hits, phases [1,2,3], HP 100→34, no top-up/teleport/direct
  damage), fresh-save claim/autosave/reload PASS, Ford-before-Millow
  branch + cart-early refusal/cart-after-both PASS, chapter 2
  reached; baseline playthrough PASS 35/35. Chunk activation delta
  guard (20 §10.4) **PASS**: no activation/show/enable with deltas
  pending (incl. cache hits, tick, threaded, `already_active`);
  QC found+fixed 3 residual holes (tick never prompted for deltas,
  threaded stale node simulating, `already_active` exemption);
  guard suite **PASS 9/68/0**, regressions streaming_lane 10/113,
  systems_cycle2 8/90, ch1_playthrough 3/41. Open flagged: auto-mode
  cache-hit re-instantiation hole (fails closed), resident
  `auto=false` activation semantics (design call). Studio validator
  **PASS** exit 0 (139/16/28, 160 routes, 0 missing). **No gate
  criterion passes by this: Gate 1A still 0/18 (0/11 G + 0/7 P),
  Chapter 1 NOT READY; human fresh-save/marker-off, device/FPS/
  touch, listening, look, frozen-tree rerun NOT RUN; full suite
  NOT RUN at that lane, since PASS 722/45,697/0 (bullet above).**
- **No borders — open soft gating (D28, Neonyne cycle18):** traversal open, soft gating only (story locks/quest refusal/band scaling); border FAIL legs removed as G2/G10 legs (vista fallback = G3 debt); streaming proximity-only, non-dormant eligible regardless of story flags. G2/G3/G9/G10 stay NOT PASS; evidence `evidence/gate-softgate-cycle18/`, test PASS 4/45 headless maker, QC owed.
- **Residency: adoption EXECUTED cycle18, duplicate FIXED cycle20** (`evidence/residency-gate-cycle20/`): audit **15/15 hard PASS exit 0** frozen-window, guide 3/5, duplicate 12.54→**1.29 MiB PASS**, static worst 947.98 MiB WARN vs D27 ~512 guide (120 split pages after cycle19 cast integration), S2 163.47 within guide, runtime credit PASS arithmetic; **G6 still NOT PASS** (Q-1 frozen truth ladder/FPS/device NOT RUN/owed; `test_npc_lazybind_cycle4` FAIL at cycle20, fixed PASS 2026-12-29 — §Non-art). Baked shards export-excluded, retire/keep owed.
- **Cast integrated cycle19, Elyra still candidate-only:** Millow/Ford + enemy-fix split pages integrated (verify PASS 0 fails, QC19 0 fails, artist candidate PASS/conditional, final FAIL); cycle20 Millow/Ford hard-alpha candidate validator **PASS both ids**, integration NOT RUN; enemy death contract structural PASS 8/8, **atlas-alpha FAIL** (quantized alpha) + older 4 sets art FAIL. Elyra cycle20 8-dir idle/walk/attack/hurt (176 composites, validator PASS master+cell) + portraits/dual-dagger candidates, look NOT RUN, **not integrated, strictly-final art 0**.
- **RAM/budget (D27): NO hard RAM cap — target 12 GB RAM class first, do not use it all, leave headroom; resident sprites ~512 MiB guide / full game ~1.5–2 GB guide (guides, not hard gates); optimize/stream still required.**
- Locks (Neonyne): **HD-2D** — detailed 2D cast **256×384 runtime cell (master sprites 512×768 authored in the 256×384 cell, D23), 8-dir
  guaranteed / 16-dir stretch**, isometric 3D town, **mobile-only
  Android**, **Blazium 0.9.149**/GDScript, **crystals ditched/paused — 0 floating idle crystals (D24; weapon forms OPEN)**, **black cloth gloves with gold trim kept
  (replaces skin-hands lock; fighting outfit variant C direction —
  combat gown, high-slit layered skirt, thigh boots, light armour,
  less arm armour; white crystals, never purple; LEDGER D15)**,
  **android cues D16 as amended by D22 (options 1+2: full-health subtle seams, ring irises, short BLUE spine core on upper back, 3 segments, no chest core; hurt = left chassis damage reveal; ceramic doll option 3 NOT chosen; NO ear units — resolved none; purple inside lining only; dress gold minimal; no centre panel)**;**halo arc D17 (FULL halo at start → cracks as she becomes more human → breaks completely at the end; story-permanent, never heal/rest-repaired; distinct from D16 HP chassis reveal; H0–H4 stage plan, beat mapping proposal)**, **armoured legs/thigh boots KEPT, soft cloth-leg variant NOT chosen (D18)**; **Elyra pixel-sprite direction APPROVED 2026-12-28 (D19:** true black, purple <15%, white hair/crystals, crimson eyes, antique gold sparse, contained silhouette, dark background — direction only, final verdict on authored 256×384 true-pixel master in `studio/evidence/elyra-pixel-master-cycle10/`, candidate only, not integrated; previous detailed candidate FAIL by 2 artist reviews, do not use**)**; **idle poses A regal/B ready/C gentle ALL approved (D20:** context idles exploration/combat/dialogue, humanity A→C with halo damage, black hems no white/grey lining; B authored first**)**; **Elyra D22 (2026-12-28): short BLUE SPINE core on the upper back, 3 segments (no chest core); NO ear units (ear choice resolved none); purple inside lining only (purple scarf now out on a literal reading — scarf ambiguity flagged, replacement not invented); dress gold minimal; no centre panel; blue allowed per D21; final palette PENDING** Neonyne verdict (D19 values candidate only); current A/B/C non-conforming, rebuild owed;
  **blue allowed — no-blue rule REMOVED, navy no longer a violation, stop navy purges (D21)** (D14 heraldry decided
  2026-12-28 stands, not reverted: warm ink-black field + red cross/accents + gold trim;
  historical candidate names are inventory, not approval). **Pixel Snapper banned;
  Unfaker allowed.** Local tools: LEDGER D11 (installed set incl.
  JDK/Android/ImageMagick/gitleaks/Unfaker/Tiled/tools/bin; Android
  build-tools 36 missing — see APK FAIL below).
- **Strictly-final art: 0.** All art candidate. **No art-QC gate**:
  maker conformance checks + Neonyne look/identity verdict. Code makers
  never self-QC; independent code QC only (QC13 PASS as-stated,
  **QC15 FAIL** idle tear → idlefix; **QC16 FAIL minor** audio
  "zero endpoints" wording, substantive cycle-16 claims PASS exact;
  **QC17 FAIL as stated** integration-prep claims, manifest PASS).
- Library: on-disk counts (synced 2026-12-29) **146 topics
  (01–148 excl. cut 11/36) / 16 roles / 28 tool files / 160 finder
  routes**. B-pilot VB1–VB5 NOT RUN.

## Cycle 1+2 proof (honest; evidence `studio/evidence/*-2026-12-28/`, `*-cycle2/`)
- **Full Autowork PASS (cycle 2, after integrator wiring): 520 tests /
  37,890 passing asserts / 0 failing / 0 SCRIPT ERROR** on HEAD +
  cycle-2 uncommitted lanes (moving tree, diff-hash bound in
  integrator report; frozen-tree rerun still owed, C2-TRUTH-02).
  Supersedes release lane's interim 516 tests / 15 failing asserts
  (lane-interaction fails, reproduced targeted and fixed by the
  integrator — not order dependence) and cycle 1's 408/1 stale pin.
  249 ObjectDB exit leaks remain.
- **Route walk PASS (headless, scripted):** Ch1 35/35, no-teleport
  (`max_step_m=0.397 < 0.5`), wake→boss→meal→Second Bowl→chapter 2,
  re-walked after town collision fixes. Caveats: dialogue/boss
  programmatic, HP topped, boss combat in-route NOT RUN; combat
  balance PASS headless, teleport-staged, form rows now real
  (Dual/Sword/Scythe). Fresh-save human playthrough NOT RUN (G1).
- **Residency FAIL:** D13 decided + applied cycle 9
  (`evidence/d13-apply-cycle9/`): worst resident 2,063.85 →
  **914.23 MiB vs 80 hard / 64 target**, audit 8/15 → **11/15 PASS**,
  local debug APK 139.2 MiB (not sent). Maker only, independent QC
  owed. Town textures small (4.19 + 2.44 MiB). **G6 stays FAIL**.
- **APK:** cycle-2 export FAIL (config, build-tools 36.1.0 missing)
  superseded locally cycle 9 — debug APK built (139.2 MiB, moving
  tree, size proof only), **not sent/published**. Install/smoke,
  device verdicts NOT RUN; G7 NOT RUN until frozen-tree export +
  read-back (C2-BUILT-01).
- **Town collision PASS headless:** 136 Briarford placements
  capsule-cast (135 solid blocked before centre, 2 gates by design),
  authored dressing + region fallback fixed after FAIL, occlusion
  shadow-restore fixed, draws worst static 82 (design ≤120).
  Every-prop matrix / device / renderer NOT RUN. D14 cycle-9:
  heraldic banner + HUD panel recoloured navy→ink-black (legacy
  filenames), greybox `C_INK`; residual navy elsewhere no longer FAIL (D21, blue allowed; D14 work not reverted),
  look verdict Neonyne's (`evidence/d14-heraldry-cycle9/`).
- **Audio registry PASS headless, now wired in main:** 19→80 events,
  79/79 one-shot cues covered, death double-duck fixed (−15→−10 dB).
  Caveat: the audio lane's own tests ran in a **scratch harness**
  (byte-identical copies in `/tmp`, real-tree run NOT RUN by that
  lane); the integrator then wired `emit_event`/`emit_enemy`/
  `emit_boss` into `main_3d` (21-row table; rows with no flow —
  sanctuary menu, shield_block, analysis, pool telegraph, wood
  footsteps — honestly not wired) and the full real-tree suite PASSes
  above. Listening/mix/phone speaker NOT RUN.
- **Character audit FAILs:** Elyra cell/dirs/shards PASS metadata
  (256×384, 8-dir, 96 anims, 12 shards ids 0–11), but shard
  countability FAIL (closest pair 1.43 px, 34 centres clipped),
  Alba/Maren/Nia runtime `idle`/`talk` only and enemy spriteframes
  unwired (8-dir gens exist, unwired); navy elsewhere no longer FAIL (D21)
  (shrine_keeper 27.83%, remnant banner 15.96%, messenger 8.53%… are inventory, not violations),
  black-glove/variant-C + D16 android-cues + D17 halo-arc (H0 in Ch.1) + D18 armoured-legs identity check NOT RUN; pixel direction APPROVED (D19), authored true-pixel master candidate in `evidence/elyra-pixel-master-cycle10/` awaiting QC + Neonyne look verdict on the authored pixel (not integrated/final; previous detailed candidate FAIL by 2 artist reviews, do not use).
- **D1/D12/D13/D14 decided + applied cycle 9 (maker PASS targeted,
  independent QC owed each):** D1 capped refillable flask live
  (cap 3, 40%/2.0 s, potion model deleted; `evidence/d1-flask-cycle9/`,
  8/148 PASS, full suite NOT RUN by lane); D12 S2/S3 grant path live
  (`evidence/d12-beats-cycle9/`; canon nodes unnamed/owed, Ch.1
  grants nothing); D13 residency apply done (914.23 MiB, G6 FAIL,
  above); D14 heraldry applied (banner/panel/greybox ink/red/gold,
  residual navy no longer FAIL per D21, look NOT RUN).
- **NOT RUN:** device/FPS/touch/thermal, listening, fresh-player
  playtest, Neonyne visual/playtest verdicts, EF1–EF9, FPS-
  equivalence, renderer draws. **BLOCKED:** Q-13 lower-tier (claim
  POCO-class-only, itself NOT RUN). D1/D12/D13/D14 no longer block
  as decisions; QC/device/look legs NOT RUN. `bcce1f9` awaiting
  execution-risk go-ahead — do not push.

## Cycle 10–11 verified (synced cycle 12; moving tree, not frozen)
- **Independent QC cycle 10: PASS (targeted)** (`evidence/qc-cycle10/`):
  Gate 1A flask-refusal fix (`clear_ult_debt(refill)`; save02 3/34,
  d1-flask 8/148 rerun PASS; flask-refusal proven by trace, assert gap
  noted non-blocking) + Elyra Idle A candidate metrics PASS (256×384,
  43 colours, purple 7.71%, 12 crystals, blue core 125px+9px glow).
  Full suite/frozen rerun NOT RUN by QC; passes no gate.
- **EF9 recapture cycle 10: capture PASS, look NOT RUN**
  (`evidence/ef9-recapture-cycle10/`): 56/56 shots 1280×720, 6/6 contact
  sheets, NPC parse error not reproduced. EF9 + D14 heraldry look/identity
  verdict is Neonyne's, NOT RUN; device/listening NOT RUN. Plaza banners/
  most UI still read blue in shots (blue allowed D21; keep/extend-ink/mix
  is Neonyne's call). No mass repaint/rescale until EF9 verdict.
- **Elyra A/B/C candidates exist, none final/integrated:** A regal
  cycle-10 (`elyra-pixel-candidate-cycle10/`, QC metrics PASS above);
  B ready + C gentle cycle-11 (`elyra-pixel-bc-cycle11/`, maker PASS:
  256×384, 44/45 colours, purple 6.65%/7.62%, 12 crystals each, blue
  core+glow 116/124px, dress gold −63%; validator B PASS feet-centre
  WARN, C PASS clean; preview `preview_ABC_dark_2x.png`). Earlier B
  master (`elyra-pixel-master-cycle10/`, no blue core) to reconcile/retire
  at look verdict. Palette PENDING; **D22 non-conforming (chest core
  not spine core, ear disc now none, purple scarf vs purple-inside-
  lining-only with scarf ambiguity flagged, dress-gold-minimal +
  centre panel to re-check) — rebuild owed**; hand-authored final +
  Neonyne look on rebuilt candidates (D3): NOT RUN/owed.
- **Sprite validator D21 cycle 11: maker PASS, QC owed**
  (`evidence/validator-cycle11/`): both validators drop navy/blue
  FAIL/WARN (metrics only), C2-NAVY-01 RETIRED; cycle-10 candidate now
  PASS both files (navy=48, blue=125 reported, not violation); maker
  tests 13 + 17 OK. Validator does not verify core/ear/palette/pose.
  `workflows/` PB-D4 sync owed to Playbook loop (not edited here).
- **Residency cycle 10–11: still FAIL, model + ASTC recommendation
  pending Neonyne** (`evidence/residency-cycle10/`, `residency-cycle11/`):
  audit reproduces 11/15, worst resident **914.23 MiB vs 80 hard/64
  target, G6 FAIL**. Model (18/18 arithmetic PASS, not residency proof):
  neither lever alone closes it — per-state lossless S2 163.47 FAIL,
  ASTC4 alone on static set 228.56 FAIL; per-state caps + ASTC4 =
  40.87 PASS-T, honest mixed adoption (ASTC4 cast/model/region, UI/world
  lossless) = **56.59 PASS-T**. Recommendation: ASTC 4×4 for
  cast/Elyra/enemy/boss, gated on Neonyne approval (overturns
  uncompressed-pixel rule) + device A/B + look verdict; ETC2 primary and
  ASTC6/8 for cast rejected. No `.import` flipped, nothing integrated;
  planner prototype maker-only, wiring/audit-credit/page-split owed.
  Device VRAM/FPS/thermal, POCO ASTC A/B: NOT RUN.
- **Gate 1A cycle 10–11: still 0/2 (0/11 G, 0/7 P), Ch.1 NOT READY**
  (`evidence/gate1a-cycle10/`, `gate1a-cycle11/`). Cycle 10: route PASS
  headless scripted 35/35; full suite 602/44,157/**1 failing pre-fix**
  (flask collision, fix QC PASS above; frozen rerun owed); residency
  FAIL above; APK BUILT sub-leg PASS (local, not sent), install NOT RUN.
  Cycle 11 G5/G11 progress (maker, QC owed; suite 10/323 + 12-file
  regression PASS headless): **G5 NOT PASS** — §8 enumerated S-1…S-14,
  all headless-green except blockers **S-10 autosave-vs-manual ruling**
  and **S-12 repair/skill-reset services unbuilt** (+ frozen/QC/device
  telling NOT RUN); S-13 fast-travel combat/boss guard fixed. **G11
  NOT PASS** — Q-14 seeded 12-case Blazium-native corpus (candidate,
  ≠44-case record; formal D4 ruling owed) + Q-9 Signature ring built
  (r3.8m/1.05s/token3, drawn=strike 0 mismatches headless); blockers:
  unique pose + unique sound cue missing, phone readability/device
  NOT RUN, D4 ruling, corpus status, QC, frozen rerun.

## Cycle 12 verified (synced cycle 13; moving tree, not frozen)
- **Independent QC cycle 11: PASS targeted** (`evidence/qc-cycle11/`):
  fast-travel guard + Q-9 Signature (suite 10/323, boss 10/5,810),
  residency planner (6/29, model 18/18), validator D21 (13+17 tests,
  A/B/C PASS), Elyra B/C metrics PASS (1px dress-gold note C 279≠278).
  Gaps: main-path fast-travel assert, boss-room/origin reading,
  Signature pose/cue FAIL legs, phone readability NOT RUN.
  **Gate 1A still 0/2; G5/G11 NOT PASS; residency/G6 FAIL.**
  QC also caught cycle-12 adapter compile break mid-drift — fixed by
  that lane and rerun green targeted (below); frozen rerun owed.
- **Gate 1A cycle 12 maker: G5 still NOT PASS** (`evidence/gate1a-cycle12/`,
  QC12 PASS as-stated, §Cycle 13): flask-refusal assert gap closed (save02 3/40 PASS);
  **S-10 autosave/manual separation PASS headless** (disjoint autosave
  file, merge/recovery asserted; throttle + safe-boundary/mid-combat
  gating + backup ring/checksum NOT implemented); **S-12 repair/
  skill-reset plumbed but NOT PASS** — no allocatable skill state to
  refund, no crystal-integrity pool in 3D main, stub UI unreachable in
  live play. New suite 7/62 + 8-file regression PASS; full suite
  NOT RUN by lane.
- **Residency cycle 12 maker: still FAIL** (`evidence/residency-cycle12/`,
  QC12 PASS as-stated, §Cycle 13): planner wired into enemy/NPC/Elyra loaders behind
  **default-off flag**, encounter ≤3 archetypes rule (authored max 3),
  audit now **14/20 FAIL** (static 914.23 vs 80/64, >2048 pages,
  duplicate waste unchanged; runtime credit inactive by design —
  lossless S2 163.47 FAIL, ASTC4 arithmetic 40.87 PASS-T). Targeted
  suites PASS; full suite then 634/44,617/**12 failing** (stale
  pre-Signature pins; fixed + green cycle 13, §Cycle 13). **G6 FAIL.**
  Owed: ASTC4 gate, per-state page split, flag flip + `main_3d` call
  sites, frozen audit, QC.
- **NOT RUN:** device/FPS/touch/thermal, listening, playtest, Neonyne
  look verdicts (EF9/D14, Elyra rebuilt A/B/C, palette; ear resolved
  none D22), ASTC device A/B.
  Decision pack ready: `DECISION-PACK-CYCLE13-2026-12-28.md`
  (`evidence/decisions-cycle13/`; D22 banner: item 3 ear resolved
  none, item 5 A/B/C non-conforming/rebuild owed, scarf ambiguity). `bcce1f9` still **do not push**
  without execution-risk go-ahead (see pack item 6).

## Cycle 13 verified (synced cycle 14; moving tree, not frozen)
- **Full suite GREEN headless (maker, QC owed)** (`evidence/suite-cycle13/`):
  **634 tests / 44,640 passing asserts / 0 failing / 0 SCRIPT ERROR**
  (run 2, exit 0), superseding 634/44,617/12. Root cause was stale
  pins, not a game bug: 2 tests pinned pre-Signature phase-3 boss
  params (circle/r3.0/…) vs the intentional Q-9 Signature ring
  (ring/r3.8/1.05s/token3); fix is test-only (assert Signature, clear
  pending/active, original asserts unchanged; +23 asserts, none
  removed/weakened; production code unchanged). Caveats: moving tree
  (not frozen — C2-TRUTH-02 rerun still owed), orphaned-object/exit-
  leak warnings unchanged and untriaged, device/playtest/listening
  NOT RUN. Suite green passes no gate by itself: **Gate 1A still
  0/2, G5/G11 NOT PASS, G6 FAIL.**
- **Independent QC cycle 12: PASS on cycle-12 claims as stated**
  (`evidence/qc-cycle12/`; QC wrote no code, tree not frozen):
  residency adapter wiring + compile fix PASS flag-off (legacy
  behaviour unchanged, `DEFAULT_ENABLED=false`), S-10 separation
  PASS headless, flask asserts PASS (save02 3/40), S-12 honesty
  PASS (plumbed, limits stated). Reruns at maker counts (residency
  9/49, gate1a 7/62, flag-off loaders 15/457 + 6/231 + 6/286, main
  compile 9/826); audit reproduced **14/20 FAIL** as measured then
  (pre-D23 80/64; D23 re-evaluation 15/20 vs 256 below). QC confirms,
  does not upgrade: **residency/G6 FAIL, G5 NOT PASS, Gate 1A 0/2.**
  Full suite NOT RUN by QC. Non-blocking flag-flip observations:
  `request_encounter()` flag-off not a pure no-op, prefetched-never-
  displayed Elyra groups linger until eviction, `main_3d` call sites
  still owed, S-12 `in_combat` guard untested.
- **Elyra halo H0–H4 candidates A/B/C (maker conformance PASS, look
  NOT RUN)** (`evidence/elyra-halo-cycle13/`): 15 halo layers + 15
  composites (one crack pattern P θ=−38°/S1 −118°/S2 +32°; H0 full →
  H1 hairline → H2 cracked → H3 right-lower segment removed → H4
  absent; alpha monotonic, H0 composite == source candidate exactly);
  validator PASS on sampled composites (B feet-centre WARN only);
  8-dir turnaround spec + candidate plan PASS **spec only — no
  turnaround art authored** (7 dirs + true S owed). Candidates only,
  palette PENDING, **composites D22-non-conforming** (chest core /
  ear disc / purple scarf bodies) — rebuild bodies to D22 (short
  blue spine core, upper back, 3 segments; no ear units; purple
  inside lining only), then re-composite; halo pattern itself is a
  candidate choice, not canon-locked. Hand-authored final, Neonyne
  look, integration: NOT RUN. No art-QC gate (maker checks + Neonyne
  verdict).

## Cycle 13 budget update (D23, Neonyne 2026-12-28; maker, QC owed)
- **Sprite residency budget raised to 256 MiB max-safe** (was 80
  hard / 64 target, target retired); **masters 512×768 authored in
  a 256×384 runtime cell** (validators `--master`, loose PNGs only;
  runtime atlas cells stay 256×384; resident 512 masters would
  quadruple cast cost — S2 541.47 FAIL — so masters never ship
  resident). Evidence `evidence/budget-cycle13/`.
- **Residency still FAIL, G6 FAIL:** static worst **914.23 MiB vs
  256** (658.23 over), audit **15/20 FAIL** (14/20 before; only S2
  lossless bound flips). Bounds (arithmetic, not proof): S1 town
  **274.47 FAIL**, S1 combat **358.47 FAIL**, S1 boss 184.47 PASS,
  **S2 per-state caps 163.47 PASS lossless** (flag default-off,
  split pages/frozen/credit owed), S2 ASTC4 40.87, S0 ASTC4
  228.56 PASS arithmetic. Streaming/per-state split + dedupe
  (36 pages >2048, 48.54 MiB dup waste) still needed; ASTC (D8)
  no longer arithmetic-required for S2, still pending for
  S1/headroom + device/look. Maker tests PASS: model 18/18,
  validators 20+15, residency GDScript 6/29 + 9/51, audit
  mutations PASS. Independent QC owed; device/look NOT RUN;
  decision-pack item 1 synced cycle 14; `workflows/` sync owed.

## Cycle 15 verified (synced cycle 16; moving tree, not frozen)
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

## Cycle 16 budget update (D27, Neonyne 2026-12-28; maker, QC owed)
- **NO hard RAM cap.** Phone is **12 GB RAM — target that class
  first, do not use it all, leave headroom.** Resident sprites
  **~512 MiB guide**, full game **~1.5–2 GB guide**; guides for
  optimization/streaming, **not hard gates**. Supersedes D23
  256 MiB max-safe budget; **masters 512×768 in 256×384 cell
  stand, never resident** (resident-master S2 541.47 over guide).
  Evidence `evidence/budget-cycle16/`.
- **Residency over guide, not a budget FAIL gate:** static worst
  **914.23 MiB vs ~512 guide** (+402.23) = **WARN**; audit
  **12/15 hard PASS + guide 3/5 within** (hard FAILs: 36 oversize
  pages, 48.54 MiB dup waste, runtime credit inactive). Bounds
  arithmetic within guide: S1 town **274.47 PASS**, S1 combat
  **358.47 PASS**, S1 boss 184.47 PASS, **S2 163.47 PASS
  lossless** (348.53 headroom; flag-off/split/frozen/credit
  owed). **Streaming/optimization still required**; ASTC (D8)
  pending headroom/device/look. **G6 NOT PASS** (frozen Q-1 +
  FPS NOT RUN, credit inactive) — no longer FAIL solely on
  residency budget. Maker: model 18/18, GD 6/29+9/51+4/68,
  python page-split/adopt PASS. QC owed; device NOT RUN;
  `workflows/` sync owed. (Cycle-13/15 residency FAIL lines
  above are as-measured under D23, superseded by D27.)

## Cycle 16 verified (synced cycle 17; moving tree, not frozen)
- **Independent QC15: FAIL as stated** (`evidence/qc-cycle15/`): most
  cycle-15 metrics reproduce exactly and validator lane PASS (tests
  26+26, palette/extractor exact), but **idle tear major**: 18/36 idle
  masters (A/C f1–f3, s/n/w) detached 18,051–40,600 px, FAIL
  `--elyra-final` detached gate; + 3 README misstatements (weapon
  merged frame f07 not f09, attack heights 626/547/571/473 not ≈625,
  idle cell colours 101–113). Weapon/walk metrics PASS; walk N
  skirt/scarf panel detach understated. `--elyra-final` idle/walk/
  weapon **FAIL off shared palette** (candidates, remap owed).
- **Idlefix cycle16: tear FIXED maker, QC owed**
  (`evidence/elyra-idlefix-cycle16/`): inverse row warp + halo-lag/
  scarf-sway caps; largest detached **0–60 px** all 36 masters, 0
  empty bbox rows, plain validator PASS 36+36; `--elyra-final` all 36
  still **FAIL sole reason off-palette** (0 detached FAILs). 3 QC15
  README misstatements corrected in place. Shared-palette remap,
  hand poses, look, integration NOT RUN/owed.
- **Elyra colour + layers candidates (separate, not merged)**
  (`evidence/elyra-final-cycle16/{colour,layers}/`): colour lane fixes
  artist FAILs — crimson eyes (was magenta), purple desaturated
  (share →7.2/10.1/11.2%), scarf shortened, black value-lift+rim,
  gold legs bronzed/thinned, spine = continuous 9-segment channel
  (candidate vs D25 8 orbs — look call); validator PASS, WARNs
  inherited geometry. Layers lane: registration fixed (height
  720/714/712, feet 736, feetCx≈256), semantic skirt/body/scarf/
  core-glow/halo H0–H4 with underpainting, halo speckle clean,
  validator **`--elyra-final` PASS no WARNs** 25/25 — still heuristic
  segmentation, **not hand-authored**; colour↔layers merge/re-split
  owed if look approved. Look NOT RUN, none final/integrated.
- **Elyra 8-dir + portraits candidates:** 8-dir
  (`evidence/elyra-8dir-cycle16/`) idle se/e/ne/nw/sw (60) + walk
  diagonals (32) **DERIVED** (mirror/3-4 remap, not authored
  turnaround), validator PASS WARNs inherited; hand-authored owed.
  Portraits (`evidence/elyra-portraits-cycle16/`) 8 expressions +
  H0–H4 halo strip, maker PASS as candidate; **artist limits:** scarf
  oversized, halo thicker/gold choker not in D25, hair edge clips,
  two sheets not one face, pseudo-pixel/no alpha. Look NOT RUN.
  Standing artist FAILs unchanged: walk hand-final FAIL, idle
  transform-derived, previous detailed candidate **FAIL by 2 artist
  reviews — do not use**.
- **EF9 cycle16: capture PASS, look NOT RUN**
  (`evidence/ef9-cycle16/`): 56/56 shots 1280×720, 7/7 sheets incl.
  D25 true-scale composite (labelled, not in-engine; figure
  1.97–1.99 m). In-engine Elyra still pre-D25, **crystals=12** in
  shots (D24/D25 not integrated); blue banners/UI recorded neutrally
  (D21), keep/extend-ink/mix Neonyne's. Device NOT RUN.
- **Gate1A cycle16 registers: G2/G3/G9/G10 NOT PASS**
  (`evidence/gate1a-cycle16/`, maker, QC owed; test 5/33 + regressions
  PASS, full suite NOT RUN): POI cadence PASS headless (15 POIs, p90
  6.20 s), border register PASS headless; former FAIL legs
  `GAP-BRIDGE-PLAIN` + `GAP-VISTA-FALLBACK` **removed as border legs
  by D28 (no borders/open soft gating, cycle18)** — vista fallback
  remains G3 collision debt, open-plain emptiness content debt;
  G3 every-prop matrix headless PASS (136 placements, 4-dir, 0
  unblocked; 2 gates by design), overall NOT PASS (device/frozen/QC);
  G9 placeholder inventory 20 rows PH-01…PH-20, diary NOT RUN.
- **UI cycle16 maker, QC owed** (`evidence/ui-cycle16/`): sanctuary
  service menu now reachable from live interact (rest unchanged,
  dialogue precedence), autosave/manual UI distinction labelled
  (S-10 UI leg), touch dp audit PASS headless at simulated POCO
  density (rows 48.0 dp); tests 6/73 + regressions PASS. **S-12 still
  NOT PASS** (no skill allocations/integrity pool), S-10
  throttle/combat-gating unimplemented, device/G8 NOT RUN.
- **Audio cycle16 maker, QC owed** (`evidence/audio-cycle16/`):
  Q-9 Signature unique cue gap fixed as **candidate** (own telegraph
  1.05 s + strike cues/events/verbs wired; registry 82 events/94
  cues/113 files audit PASS; scratch-harness tests 37/1,202 PASS,
  real-tree import/fight NOT RUN). G11 still NOT PASS (unique pose
  missing, phone/listening NOT RUN, D4 ruling owed).
- **Cast gaps cycle16** (`evidence/cast-gaps-cycle16/`): audit PASS
  (pool_acolyte/standard_remnant/battlefield_brute/
  corrupted_remnant_boss lack 8-dir attack/hurt/death; millow/ford +
  villagers kit fallback); candidate fill 448 frames/40-anim atlases
  PASS as candidate, **validator FAIL all 4 sets** (inherited
  semi-transparent/feet/edge/death-fade classes, no new class;
  waiver/fix upstream), integration/look NOT RUN. **Millow/Ford art
  FAIL/not delivered — spec only** (identity gate) — **superseded
  cycle18:** candidates delivered from existing authored masters,
  validator FAIL inherited, look/integration NOT RUN (§Cycle 18).
- **Residency-adopt prep + D27 guide:** adoption dry-run PASS
  (19/19, tests 9/9, split verify PASS; `evidence/residency-adopt-cycle16/`)
  recommending cast+Elyra-body scope (46 groups, 88 PNG+46 .tres);
  **nothing adopted at cycle16** — **superseded cycle18: adoption
  EXECUTED** cast+Elyra-body on Neonyne go, lossless credit coded,
  baked-shard retire/keep still owed; static worst 731.23 over
  guide as projected (§Cycle 18). D27 stands
  (§Cycle 16 budget below): no hard cap, ~512 guide, 914.23 WARN,
  audit 12/15 hard + guide 3/5 (adopt lane's 15/20 was pre-guide
  counting, superseded), **G6 NOT PASS**, Gate 1A 0/2.
- **Gate 1A still 0/2, Chapter 1 NOT READY, strictly-final art 0;
  device/listening/playtest/look NOT RUN.** Pack then:
  `DECISION-PACK-CYCLE17-2026-12-28.md` (superseded cycle19).
  `workflows/` sync owed.

## Cycle 17 integration prep + QC16/QC17 (synced cycle 18; moving tree)
- **Independent QC16: FAIL minor, substantive PASS**
  (`evidence/qc-cycle16/`): colour/layers/idlefix/UI/audio/gate/
  budget claims reran/recomputed exact (metrics 85/86, GD UI 6/73,
  gate 5/33, audio 3/35, generators byte-identical); sole FAIL =
  audio "clean zero endpoints" (actual telegraph 2,2 / strike
  −262,−262 samples, correction owed). Caveats: layers
  reconstruction exact only with core-glow additive/separate;
  colour cell crimson counts are threshold-defined. Idlefix tear
  closed (detached ≤60 px, `--elyra-final` FAIL sole off-palette).
  Look/listening/device NOT RUN; S-12/G2/G3/G9/G10/G6 NOT PASS.
- **Elyra integration prep cycle17: NOT adopted**
  (`evidence/elyra-integrate-cycle17/`): manifest 41 anims/211
  frames (idle A/B/C×8dir, walk 8dir, attack_dual body/weapon/
  trail 11f front34-only, static/halo s/n/w), proposed 9 atlas
  pages, VRAM resident 1-pose 57.0 / streamed 16.5 / all 105.5 MiB
  RGBA8+mips, loader prototype evidence-only, controller unchanged,
  no assets in `game/`. Blockers stand: look verdict, colour↔layers
  merge, registration (idle/walk bottoms 374–378 vs static/pivot
  368), off-palette remap, halo double-draw, weapon single-dir
  cycle15, derived dirs, run/dash/hurt/talk/kneel/death/ultimate
  absent (mixed look if wired).
- **Independent QC17: FAIL as stated, manifest PASS exact**
  (`evidence/qc-cycle17/`, 28/35): all 1,015 fileinfo entries
  (1,000 unique paths) sha256/bytes/dims/bbox recomputed 0
  mismatches; atlas/VRAM/framing exact; QC loader simulation PASS
  per pose (body 20/110f, weapon/trail 11f, halo 15f). FAILs:
  loader missing-page returns blank-filled groups not `{}` as
  claimed, malformed manifest crashes vs errors, `_validate`
  idle/walk only (attack name lacks `_<dir8>`), dry-run 47 =
  41 fps + 6 structural (not a loader simulation), all 3 idle
  poses `resident` vs 57.0 MiB 1-pose plan, shard blocker stale
  vs D24 (0 idle crystals, weapon OPEN; controller still 12 ON),
  GDScript parse log banner-only. Fixes owed before wiring;
  engine/device/look/adoption NOT RUN.

## Cycle 18 lanes (synced cycle 19; moving tree, maker, QC owed)
- **D28 soft gating applied** (`evidence/gate-softgate-cycle18/`;
  border-prep `evidence/gate1a-cycle18/` superseded): open
  traversal, `sealed_by_story` gate locks + quest refusal + band
  scaling only; `GAP-BRIDGE-PLAIN` no longer a FAIL leg (empty
  plain = content debt), `GAP-VISTA-FALLBACK` = G3 collision debt
  (14.80×3.00×22.69 m box, authored COL owed); streaming
  proximity 155/225 m, every non-dormant region eligible
  regardless of story flags, PH-01 dormant `west_ch1` sole
  exclusion. Test PASS 4/45 + regressions 4/30, 5/33 headless;
  full suite/human/device NOT RUN; **G2/G3/G9/G10 NOT PASS**.
- **Residency adoption EXECUTED** (`evidence/residency-adopt-cycle18/`):
  steps 1–7 PASS targeted (tree not globally frozen, sources
  verified unchanged; 88 PNG+46 .tres hash-verified, engine
  `.import` lossless, 10 export excludes, enemy/NPC/Elyra loader
  rewire per-state, flag on, lossless audit credit coded);
  targeted suites PASS incl. new 4/37. Audit **FAIL overall**:
  14/15 hard, guide 3/5, oversize 0, credit PASS, duplicate
  12.54 MiB FAIL, static 731.23 WARN, S2 163.47/headroom 348.53.
  Holes: spawn-idle bind can exceed 72 MiB cast cap
  (over_budget flagged), damage-overlay pages unaccounted,
  detailed NPC unsplit, baked-shard retire/keep + ASTC Q-10
  owed. Full Autowork/QC/device/APK/look NOT RUN; **G6 NOT PASS**.
- **Elyra merge candidate** (`evidence/elyra-merge-cycle18/`):
  registered layers base + colour fixes per-layer (crimson eyes,
  purple cooled/desat, black lift/rim, leg gold bronzed, scarf
  shortened static-only, detailed 9-orb spine restored — cyan
  bar rejected, core opaque/binary-alpha); one 128-colour
  palette, 0 off-palette/320 files, reconstruction exact,
  validator PASS static master+cell, idle/walk f0 PASS with
  inherited feet/height WARNs. Caveats: procedural orbs,
  deep-violet read, 1px rim, anim scarf pre-shortening,
  idle/walk feet 374–378 vs 368 unification owed. Neonyne
  look/identity, integration, device, builder QC NOT RUN;
  Elyra direction approval does not settle this candidate.
- **Millow/Ford candidates** (`evidence/cast-millow-ford-cycle18/`):
  identity from existing authored masters (not invented);
  80 frames/id idle4+talk6 ×8dir derived, atlases 2048×3840,
  figure_px Millow 325/Ford 313, s-body identical to master.
  Validator **FAIL both, inherited classes only** (semi-transparent
  80/80/id, talk-subset batch ×6/id, idle-loop WARN ×8/id).
  Divergences for look call: Millow no cap; Ford hooded green
  cloak vs kit hat+rust. Integration/look/device NOT RUN.
- **Cast enemy fix candidate** (`evidence/cast-fix-cycle18/`):
  448 attack/hurt/death frames hard-alpha repaired, semi 0.0%,
  feet 367–368, death opaque min 7.84%, **0 per-file FAILs**
  (boss feet-centre WARN 74). Full-batch validator **FAIL on
  death 8-dir subset rule only** (contract tension, no waiver
  claimed); attack+hurt/death-s expected PASS, independent
  validator run NOT RUN. Idle/walk untouched (same inherited
  classes), atlases not rebuilt, integration/look NOT RUN.
- **Push prep BLOCKED** (`evidence/push-prep-cycle18/`, snapshot
  stale — live tree): plan ready (preserve `bcce1f9`, rebase on
  origin, explicit pathspecs, zero assets/APK/`.github`), blockers
  lanes landing + origin-overlap hold files + final gitleaks +
  asset-adjacent text confirm. Counts/HEAD/origin in that folder
  must be regenerated after freeze; do not cite as current.
  Push go (zero assets) given; execution is integrator's, after
  freeze. No git by this sync lane.
- **Gate 1A still 0/2, Chapter 1 NOT READY, strictly-final art 0;
  device/listening/playtest/look NOT RUN.** Pack:
  `DECISION-PACK-CYCLE19-2026-12-28.md`. `workflows/` sync owed.

## Cycle 19-20 lanes (synced cycle 20; moving tree, maker, QC owed)
- **Cast integration cycle19** (`evidence/cast-integrate-cycle19/`):
  Millow/Ford cast8dir + enemy core/split pages placed, verify
  **PASS 0 fails** (40 anims/set, split cells pixel-identical,
  import uids unique); split pages 88→120. Independent QC19
  (`evidence/qc-cycle19/`) checks **fails=0** (softgate, cast-fix
  448, Millow/Ford integrated byte-identical, Elyra merge palette/
  reconstruction; Elyra not integrated). Artist re-review
  (`evidence/artist-cycle19/`): Elyra merge static/portraits
  candidate PASS, idle/walk palette-propagation only; Millow/Ford
  CONDITIONAL PASS front dirs, validator FAIL then; enemy fix
  candidate PASS full-batch validator x4; **final FAIL all**,
  look NOT RUN. Push snapshot cycle19 (`evidence/push-cycle19/`):
  581 stable-include, 10 hold paths, counts point-in-time only —
  regenerate after freeze; no push claimed by this sync.
- **Residency/Gate cycle20** (`evidence/residency-gate-cycle20/`):
  duplicate fixed zero-pixel (walk f3 aliases f1, export-exclude
  30 copies), audit **15/15 hard PASS** frozen-window (input
  manifest identical before/after; not whole-repo freeze/Q-1),
  guide 3/5, duplicate 1.29 MiB, static 947.98 WARN, S2 163.47.
  Targeted PASS dup 3/158, adopt 4/38, cast-residency 9/51,
  softgate 4/45; **`test_npc_lazybind_cycle4` FAIL** (4 tests,
  pre-existing proof FAIL as stated). **Gate 1A 0/2 (0/11, 0/7),
  G6 NOT PASS**, device/FPS/full suite/QC NOT RUN.
- **Cast cycle20** (`evidence/cast-cycle20/`): Millow/Ford
  hard-alpha + feet-368 candidate, talk contract accepts front-arc
  subset or full 8-dir (validator tests 30 OK maker), validator
  **PASS both ids** (WARNs only); integration/look/device NOT RUN.
  Enemy death structural PASS 8/8; **FAIL atlas-alpha** (256-colour
  quantization alpha 254/stray, all sets — rebuild alpha-exact
  owed) and **FAIL older 4 sets** (remnant_soldier/husk_runner/
  grave_mite/banner_warden death fade/shadow/semi). Gaps audit
  PASS: villager sprites, boss-phase dirs, damage overlays
  FAIL/not delivered (look/canon gates).
- **Elyra cycle20 candidates** (`evidence/elyra-cycle20/`,
  `evidence/portrait-weapon-cycle20/`): 8-dir idle32/walk64/
  attack48/hurt32, 512 master + 256 cell, layers, 128-colour
  palette, 0 off-palette/semi, blue spine back-only, 0 idle
  crystals; validator **PASS all** master+cell (duplicate-frame
  WARNs). Portraits 8-expression android-to-human + per-dagger
  23-frame weapon timeline candidates. Limits: diagonal/transform-
  derived, procedural attack/hurt, heuristic layers, single-dir
  weapon; look/integration/device/builder-QC NOT RUN, not final.
- **Town/EF9 + systems cycle20** (`evidence/town-cycle20/`,
  `evidence/systems-cycle20/`): recapture **PASS 42/42**, sheets
  4/4, HD-2D fit PASS (envfit 11/156), D28 proofs PASS; EF9 look/
  device NOT RUN, no H lock. Audio dispatch audit PASS (82 events,
  0 unknown), sanctuary/town cues + UiKit routing + touch floors
  fixed headless, targeted/regressions PASS; full suite
  **INCOMPLETE** 900 s timeout (0 assert fails/0 SCRIPT ERROR
  partial, split-asset .ctex load FAILs — import + quiet rerun
  owed); listening/device/playtest NOT RUN.
- **Gate 1A still 0/2, Chapter 1 NOT READY, strictly-final art 0;
  device/listening/playtest/look NOT RUN.** `workflows/` sync owed.

## Non-art 2026-12-29 (maker + independent QC; moving tree, HEAD `1feeca80`)
- **Lazybind fixed** (`evidence/lazybind-atlas-code-2026-12-29/`,
  QC `evidence/qc-nonart-2026-12-29/` **PASS**): cycle-20 FAIL
  root cause was 13 cycle-19 split pages never imported (missing
  `.ctex`) + stale pins. Headless `--import` PASS exit 0, 0
  missing split `.ctex` (120 PNGs, QC-checked), 14 `.import`
  sidecars uid-only diffs, no PNG touched. Pins: NAMED =
  alba/nia/maren/millow_repairer/ford_trader, 10 pages / 60.0 MiB
  (QC: faithful to `npc_sprite_layer.gd` SPECS design, not
  weakened; making Millow/Ford lazy is a design ticket).
  `test_npc_lazybind_cycle4` **PASS 4/83**, far 60.000/10 →
  plaza 127.500/184. Regressions PASS: cast8_02 6/351,
  residency-adopt 4/38, residency-dup 3/158, cast-residency
  9/51, softgate 4/45. `test_cast8_01_enemy_sprite` **PASS
  15/464** (boss-phase assert now pins intent — never phases
  set, always boss split set; QC: `set_phase` record-only,
  intent preserved).
- **Atlas alpha: code guard PASS, shipped pixels FAIL.**
  `page_split.py` `alpha_audit()` (alpha254 > alpha255 =
  quantization signature; genuine semi with opaque body does
  not trip it) — `split()` refuses quantized sources unless
  `--allow-quantized-alpha`; planner alias-chain parser fixed
  (D27 `MAX_SAFE_MIB := GUIDE_MIB`). Python tests **16/16**,
  real tree plans 76 groups / S2 163.47 then refuses exit 1
  naming 24 quantized sources, writes nothing (QC PASS).
  Shipped core8dir/cast8dir atlases remain palette-quantized:
  **atlas-alpha FAIL** until art-lane alpha-exact rebuild.
- **Systems hardening PASS** (`test_systems_hardening_20261229`,
  8 tests; QC combined targeted **27 tests / 578 asserts / 0
  failing**): corrupt-save inner types fail closed, stock/price/
  buff/XP clamps, chunk-streaming config rejects NaN/INF/string,
  balance validator extended, authored tables clean. QC notes
  (non-blocking): unguarded `neighbours` cast in
  `chunk_streaming.register`; `main_3d` `state`/`world_deltas`
  rely on upstream save sanitiser.
- **Playbook validator PASS** (QC): `validate_studio.py` exit 0
  (146 topics / 16 roles / 28 tool files / 160 routes, missing
  targets 0), `test_find_playbook.py` 53 OK.
- **Import-before-autotest enforced**
  (`evidence/import-before-autotest-2026-12-29/`, maker;
  independent QC PASS `evidence/qc-import-before-autotest-2026-12-29/`): `run_blazium.sh autowork|autotest|playthrough|run`
  import first and fail closed (no skip flag; `all` imports
  once); `proof_ladder.sh` blocks AUTOTEST/RUNTIME/BUILT as
  NOT RUN when IMPORTED fails (rung order corrected). Stub-
  binary tests **7/7 PASS**; real-tree import/full suite NOT
  RUN by this lane (moving tree, `.import` churn, prior OOM).
- **Gate 1A route proof (detail) + chunk delta guard — independent QC PASS
  2026-12-29 (moving tree, HEAD `1feeca80` + uncommitted lanes;
  evidence `evidence/gate1a-route-proof-2026-12-29/`,
  `evidence/qc-chunk-delta-gate1a-2026-12-29/`):** `run_blazium.sh
  gate1a` (import first, isolated save prefix) **PASS 46/46 checks,
  exit 0, 0 FAIL/SCRIPT ERROR** on maker run 6 and QC rerun
  (identical numbers): boss killed in-route input-only (TTK 22.8 s,
  42 hits, phases [1,2,3], HP 100→34, no top-up/teleport/direct
  damage), fresh-save claim/autosave/reload PASS, Ford-before-Millow
  branch + cart-early refusal/cart-after-both PASS, chapter 2
  reached; baseline playthrough PASS 35/35. Chunk activation delta
  guard (20 §10.4) **PASS**: no activation/show/enable with deltas
  pending (incl. cache hits, tick, threaded, `already_active`);
  QC found+fixed 3 residual holes (tick never prompted for deltas,
  threaded stale node simulating, `already_active` exemption);
  guard suite **PASS 9/68/0**, regressions streaming_lane 10/113,
  systems_cycle2 8/90, ch1_playthrough 3/41. Open flagged: auto-mode
  cache-hit re-instantiation hole (fails closed), resident
  `auto=false` activation semantics (design call). Studio validator
  **PASS** exit 0 (139/16/28, 160 routes, 0 missing). **No gate
  criterion passes by this: Gate 1A still 0/18 (0/11 G + 0/7 P),
  Chapter 1 NOT READY; human fresh-save/marker-off, device/FPS/
  touch, listening, look, frozen-tree rerun, full suite NOT RUN.**
- **Full suite since PASS:** full Autowork suite **PASS 722
  tests / 45,697 asserts / 0 failing**, independent QC PASS,
  validator PASS exit 0 (2026-12-29 sync; supersedes the
  earlier QC attempt OOM-killed exit 137 at
  `test_integrator_cycle2` after ~520 script-sections, 0 FAIL
  lines before kill — that attempt stays NOT RUN as history).
- **NOT RUN:** device/FPS/listening/playtest/look, frozen-tree
  rerun. **Gate 1A still 0/2
  (0/11, 0/7), Chapter 1 NOT READY, strictly-final art 0,
  G6 NOT PASS** (Q-1 frozen/FPS/device owed). Art cycles after
  cycle 20 not synced by this non-art lane; `workflows/` sync
  owed.

## Where the build actually is
Roadmap phases A–G (`03-ROADMAP-P0-P1.md` §2; old P0–P6 mapped in
`GATE-MAP.md`): A residency/truth NOT PASS (adoption EXECUTED, audit 15/15 hard PASS cycle20 duplicate fixed, static 947.98 WARN vs ~512 guide D27, S2 163.47, G6 NOT PASS on Q-1 frozen/FPS/device (lazybind fixed PASS 2026-12-29, QC PASS targeted; full suite PASS 722/45,697/0, QC PASS); ASTC4 pending); B Gate 1A proof 0/11 +
0/7 (full suite PASS 722/45,697/0 QC PASS 2026-12-29, superseding cycle20 INCOMPLETE;
G5 S-10 separation+UI PASS/S-12 reachable but NOT PASS, G2/G3/G9/G10/G11 NOT PASS, border legs removed by D28 not passed); C cast production partial
(Elyra cycle20 8-dir + portrait/weapon candidates validator PASS, look NOT RUN;
cast integrated cycle19, Millow/Ford cycle20 candidate validator PASS not integrated,
enemy atlas-alpha + older-4 FAIL); D Ch1 playable partial (scripted route + boss-in-route/fresh-save/
Ford-first branch proof PASS 46/46, QC PASS 2026-12-29; human NOT RUN); E device proof NOT RUN (local APK built,
not sent); F vertical slice partial
(unit costs NOT RUN — measure via constrained slice in parallel,
not after E); G chapters/release not started, not authorised.

## Next (ranked; tickets in `tickets/P0-P1-TICKETS.md` §Cycle 2)
1. Neonyne look/device verdicts (pack cycle19 items still open
   where not resolved cycle19-20): Elyra cycle20 candidate look
   (derived dirs, procedural attack/hurt, portraits halo/framing,
   Dual glow), Millow/Ford look divergences + cycle20 candidate
   integration go, EF9/D14, baked-shard retire/keep, Sword/Scythe
   later, ASTC4, push execution after freeze, device. Resolved —
   do not re-ask: ear none, scarf kept, D27 guide, D28 no borders,
   residency adoption, validator death/talk subset rules,
   duplicate-waste fix. No mass repaint/integration before go;
   push zero assets only, integrator after freeze.
2. Independent QC cycle19-20 lanes (makers never self-QC;
   lazybind/systems/page_split + import-before-autotest
   enforcement QC PASS 2026-12-29); frozen-tree full-suite rerun (full suite PASS
   722/45,697/0 + QC PASS 2026-12-29 on moving tree; prior OOM
   exit 137 superseded), atlas alpha-exact
   rebuild + older-4 cast fix, QC16/17
   defects; C2-TRUTH-02/Q-1 frozen rerun; C2-BUILT-01 export
   read-back (no send/publish without go).
3. G5 build: S-10 throttle/combat gating, S-12 allocation state +
   integrity pool (UI reachable cycle16); G11: D4 ruling, Signature
   pose (cue candidate cycle16, listening owed). D12 canon nodes owed.
4. C2-PLACE-01: inventory/register done cycle16 maker — QC recount +
   diary/human legs owed. C2-NAVY-01 RETIRED cycle 11 (validator D21).
   Done cycle 2: C2-AUDIO-01, C2-UI-01, C2-QUEST-01 (headless;
   listening/device/human legs NOT RUN).

## Gates needing Neonyne's explicit go
Publish/send/spend, canon/identity look, listening/device verdicts,
resume-after-stop, every GitHub push/PR/merge/release/APK, asset or
asset-adjacent (`.import`/export-preset) changes. Decision queue:
`LEDGER.md` §2.

## Truth update 2026-12-30 02:26 (wins on conflict)
- Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0, candidates only.
- QC reviewer named **QC** only (not EC). **QC ≥70/100 move on** (user 2026-12-30); <70 redo failing axes; blockers fail any score; maker never self-QC; user verdict final. Supersedes ≥90 sendable/move-on bar.
- Art source: **downloaded assets + small edits for variants default**. Custom-fit exception only: houses, Elyra/cast keyframes, gate/shrine/sanctuary, tile transitions/autotile setup. No generated painterly/smooth art, no raw store art to repo/M2/model.
- Cainos copy: skill `cainos-style-copy` (103rd, now 115 skills total) + `art-qc` + `world-layout-qc`. Basic muted palette + Village geometry, roof 55-65%, door 32x48-64, outline #4F2913 never black, shadow #39160A 30%, native 48px human/32px tiles integer 2x/3x, 150px authoring retired. House workflow: image-gen from bible text no raw fed, magenta bg, Pixel Snapper free CLI 32, Unfaker palette-lock, manual cleanup, numbered game-size proof, QC.
- User verdicts 2026-12-30: Elyra open-gap bad body/proportions, skirt 2 shape liked style not, cast not pixel enough, MC out of place, town way too empty, house placed not bad needs work, transitions cuts. QC scores: Elyra classic 72 move on, cast 66, town+house 63, house 55, transitions 58.
- Maps: **Watabou natural preferred** ("I like watabou more", "natural"). Live pick Robert's Side pop61 seed7 river,isolated 300x300, square/well fields west river east bridges not ford, no palisade: https://watabou.github.io/village-generator/?seed=7&tags=river,isolated&width=300&height=300 . Combo locked: Watabou village layout + Azgaar region + **Tiled/LDtk production for all Chapter 1 maps** (crater/sanctuary/gate/west road/Briarford/Millow/Veywatch/shrine), autotile transitions only, **do not hand-make transitions if auto exists**. Hand-author districts/plots, no auto-generate city.
- Skills **115** custom (10 added: autotile, collision/Y-sort, NPC anchors, set dressing, frame data, steering, interiors, 8dir animation, weather, playtest), mirrored repo.
- **Blockers needing user: tell immediately** (user 2026-12-30). Combat execution-risk blocker cleared: user "Go" process repo, combat frame-data/steering/A-114 cleanup started.
- **M2 always working, no idle** (user), max parallel art, next task queued each batch, keep updated except raw store/3D models. Teach M2 Cainos/art-QC/world-QC workflows.
- Studio design Chapter 1 people + 39 custom art specs done QC71, re-QC owed. World/town research applied burgage/Lynch/vignettes/hidden rows/NPC anchors.

## Always Watabou (2026-12-30 02:46, user rule)
"Always Watabou": every settlement — Briarford, Millow, Veywatch, and all future
towns/cities — starts from a good Watabou natural roll used as
reference, adapted to Eclipsia canon and height/terraces, then
redrawn in Tiled in Cainos style. Never start from a grid/arena
skeleton layout. The old Briarford grid skeleton is superseded:
keep it as variant/history, do not delete it.
Candidate only; Chapter 1 NOT READY, Gate 1A 0/18, final art 0;
device/FPS/touch/playtest/look NOT RUN.

## Asset role-check-first (2026-12-30, user 02:45)

Before super-custom art, check existing/downloaded assets for the named
role; small-edit fit = use it, custom only when none fills the role.
54-role audit `studio/evidence/asset-role-fit-2026-12-30/README.md`:
**USE 2, EDIT-USE 20, CUSTOM 32** (A 26: 0/4/22; B 13: 2/7/4; C height
15: 0/9/6). Tree: named Watabou slot/context-first → search library/repo/M2
candidate (sheets inspected; M2 candidate-only ≠ fit) → licence (Andbri
credit "Art by andbri" REQUIRED; raw store never public repo; Jstn raw
licence-banned from public repo) → fit score → small-edits list (recolour/
palette-lock, outline `#4F2913`, shadow `#39160A` 30%, integer scale, crop,
combine, signage/accessories, alignment, autotile setup; NOT silhouette/
identity redraw, perspective change, non-integer scale, proportion fix,
invented frames/states, missing autotile family) → ≥70 + no
perspective/scale/licence/identity blocker = USE/EDIT-USE, else CUSTOM with
why written → in-situ proof + independent QC ≥70 + user verdict either way.

**⚑ Townsfolk scale flag (user call owed):** Alba + Ford Trader + 7/8 town
roles custom only under 48px family; accepting 31px No Empty Streets
townsfolk flips all 9 to EDIT-USE (child stays custom), breaks family §2.
Proof at square/well beside Elyra either way; assume neither side.

**Conflict note:** truth-update/height sections' blanket custom categories
(houses, bridge/stairs…) narrowed by this audit — cottage/two-storey/smithy/
stone bridge/ramp are EDIT-USE; failed role check only justifies custom.
Height + Always-Watabou sections above stand. Skill: `create-game-assets`
role-check-first (mirrored); skill-gap covered. Candidate only; Chapter 1
NOT READY, Gate 1A 0/18, final art 0; device/FPS/touch/playtest/look NOT RUN.

## ISO LOCK (2026-12-30 02:59, user — wins on conflict)
"Lets move to iso, keep our art style, remake all our art, add day
and night and some still light." Isometric true 2:1, Cainos Basic
style adapted iso, supersedes high top-down lock. Tile 64x32 native
diamond, display 2x, elevation step 32px, 48px character family,
author S/SE/E/NE/N mirror, houses two walls/roofs x2 orientations,
roof 55-65%, outline #4F2913, SE sun, NW shadow. Day/night = 4
grades dawn/day/dusk/night (grade, don't redraw) + static light
pools (lanterns, lit windows, hearth, forge, shrine crystal, ford
beacon), fake pools default mobile. Remake inventory 82 roles:
KEEP 4 (UI/icons/HUD) / EDIT-USE 7 / REMAKE-CUSTOM 71; P0 Briarford
slice tiles+Elyra+cottage/inn/smithy+lantern/telegraph/husk, P1
cast/landmarks/mobs, P2 iso cutaway interiors. Free iso role-check:
no straight USE, terrain (Antahonist/Groundweave) + VFX (PVFX CC0)
edit-use candidates only, mostly custom, download needs approval.
Evidence `studio/evidence/iso-lock-2026-12-30/`. Old top-down art
variant/history, not deleted/mixed. Candidate only, Chapter 1 NOT
READY, Gate 1A 0/18, final art 0, device/verdict NOT RUN.

## ISO style/QC update (2026-12-30 03:07–03:08, user — wins)
Iso house lost style, QC 78.6 inflated. **QC ≥80 move on;
style-fit ≥80 blocker regardless of total** (supersedes ≥70).
Skills cainos-style-copy/art-qc/create-game-assets/map-collision-
y-sort/autotile-terrain-transitions/sprite-animation-8dir updated
iso-first: measured per-plane density/texture, shingle/stone/timber
clusters, material proportions, outline/shadow, props density,
proof beside top-down Cainos, true 2:1 64×32 SE/SW, anchors
reserved moving later, day/night static lights + Laigter normal
maps A/B. Bible §9. Candidate only, Gate 0/18, final art 0.
Role-check fit ≥70/70–72 rescinded → fit ≥80, conditional 80–82, independent QC ≥80 + style-fit ≥80 blocker everywhere.
