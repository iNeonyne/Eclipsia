# Playbook Boundaries — who owns what (anti-redundancy / anti-conflict)

> Locks: BOUNDARIES PB-D1–PB-D15 — HD-2D 256×384 cell (512×768 masters) 8/16, 0 floating idle crystals / Dual crystal daggers separate combat layer, blue spine core (back), blue allowed, RED telegraphs, gl_compatibility, pitch −35.264°, mobile-only Android.
> Owner: coordinator — Locked Decisions (PB-D1–PB-D15) + Tool Status below are the single source (2026-12-28); every other file links here instead of restating them. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order) — exact pointer, variants are defects. Tool status: this file.

Created 2026-12-27 audit. **This file is the tie-breaker when two
Playbooks say different things.**

## Locked Decisions PB-D1–PB-D15 (2026-12-28, owner: coordinator) — single source

**Namespace:** **PB-D<n>** = playbook locks in this file. **D<n>** alone =
studio decision-queue entries in `studio/LEDGER.md` (integrator-owned) —
a different namespace. A bare `D<n>` citing a playbook lock anywhere in
`workflows/` is a defect; write PB-D<n>. Ledger D = studio queue,
PB-D = playbook locks.

| # | Decision (locked; contradicting text anywhere is a defect) |
|---|---|
| PB-D1 | **HD-2D:** detailed 2D cast in a 3D isometric town. Elyra/NPC sprites **256×384 runtime cell, masters 512×768 authored in-cell (LEDGER D23; masters never ship resident)**, **8 directions guaranteed / 16 stretch**. Sprite-cast + NPC/enemy sprite spec owner: **121-hd2d-sprite-cast-contract.md**. |
| PB-D2 | **Crystals ditched/paused in idle (LEDGER D24–D26, supersedes 12-shard lock): 0 floating crystals in Elyra idle** (6-faceted variant-B also ditched/paused, not a lock); **Dual only = short pure-crystal daggers with glowing white cracks, separate combat-only layer, idle hidden (D26); Sword/Scythe PAUSED** pending later decision. Existing 12-shard code/candidates stand as non-conforming prototype material, not endorsed final design; combat not redesigned by this lock. 70/123 12-shard machinery = paused/spec-ready only. |
| PB-D3 | Elyra wears **black cloth gloves with gold trim** — KEPT (user lock 2026-12-28; supersedes the historical skin-hands lock). Fighting outfit: **light armour, less arm armour**. **Damage-state robotics LOCKED:** gloves tear/crack as HP drops, progressively revealing gold joints/robotic parts; dagger crystals stay white/pale-ice, never purple (PB-D2). Hurt reveal = left chassis (LEDGER D16), distinct from halo arc D17. |
| PB-D4 | **BLUE ALLOWED** (LEDGER D21): blue/navy allowed, navy is no longer a violation (stop navy purges; D14 heraldry stands, not reverted). Elyra identity per **D25 locked refs**: **NO ear units, NO chest/side core; blue segmented spine core on the back, upper-back→waist, gold-framed, 8 orbs as drawn** (supersedes D22 short/3-segment and all chest-core text; cycle-18 merged candidate's detailed 9-orb spine is a candidate, look NOT RUN, not a lock change); **purple scarf wrap + long tail KEPT** (resolves D22 ambiguity; purple = scarf + inside lining, <15%); dress gold minimal, no centre panel, black hems. UI dark token stays purple-black **#14101C** family (chosen token, not a blue ban); heraldry stays #14101C + red cross (chosen heraldry). |
| PB-D5 | **Colour law:** white = sanctuary/Elyra/Dual dagger crystal; purple = corruption + Elyra scarf/inside lining (<15%); red = danger/hostile telegraphs/eyes/gems; blue = Elyra's back spine core (blue/navy allowed elsewhere, PB-D4); clothing black+gold (dress gold minimal). **Telegraphs are RED** (shape+colour, never purple fill). |
| PB-D6 | **Renderer `gl_compatibility`** (matches `game/project.godot`). Forward+/Mobile-Vulkan-primary wording is superseded. |
| PB-D7 | **Camera:** orthographic, yaw 45°, pitch **−35.264°** (true iso), ~9 m, **128 px/m**. (−30° dimetric and −26.57° screen-slope-as-pitch are superseded.) |
| PB-D8 | **Streaming cell 64 m. Elyra move speed 4.5 m/s. Input buffer 200 ms.** |
| PB-D9 | **Cooking/rest EXISTS in Ch1** (Second Bowl + sanctuary hearths only); materials exist. **Healing = sanctuary + limited non-farmable draughts;** cooking buffs are separate from healing. |
| PB-D10 | **Portraits = detailed 2D** (never 3D-render). |
| PB-D11 | **Accessibility IN SCOPE (baseline):** text scale, telegraph shape+colour, reduce flash/shake, touch-zone size. Owner: **role 09** (UI/UX); topic 16 implements. |
| PB-D12 | **Mobile-only Android:** no desktop, WASD/keyboard, gamepad or ultrawide. **Blazium 0.9.149 + GDScript.** |
| PB-D13 | **Pixel Snapper BANNED** — mention only as banned; delete/never surface its command blocks. **Unfaker allowed** (Track B fake-pixel cleanup). |
| PB-D14 | **QC:** independent code QC (makers never self-QC code); **NO independent art-QC gate** — user's look verdict decides art. |
| PB-D15 | **Draw calls (single source, this file): design ≤120 / target ≤150 / ship-block >300.** |

## User approvals 2026-12-28 (studio LEDGER namespace D, NOT PB-D)

Pointer record only — detail lives in `studio/LEDGER.md` (integrator-owned);
the D<n> below are studio LEDGER entries, not the PB-D locks above.
**DECIDED / approved by user 2026-12-28, no longer pending-user:**
D1 flask · D12 S2/S3 · D13 residency · D14 heraldry
(#14101C + red cross, chosen heraldry) · D15–D22 Elyra outfit/
android cues/halo/legs/pixel direction/idles/blue-allowed/spine-core
(as amended by D25) · **D24 crystals ditched (0 idle) · D25 locked
refs · D26 Dual crystal daggers (Sword/Scythe paused) · D27 no hard
RAM cap (~512 MiB sprite / ~1.5–2 GB game guides, 12 GB class first,
leave headroom) · D28 no borders / open soft gating**. Detail and
supersessions: LEDGER; state: `studio/CURRENT.md` (cycle 19 sync).

**DECIDED 2026-12-28 (user directive, verbatim):** "Elyra approve,
residency go, no borders, design Millow/Trader, fix cast art, push go."
Applied since (maker, QC owed; CURRENT wins on state): Elyra
colour+layers **merged candidate** validator PASS, look/integration
**NOT RUN**, not final (direction approval ≠ merged-candidate
verdict); **residency adoption EXECUTED** cast+Elyra-body, flag on,
audit **FAIL overall** (14/15 hard, guide 3/5, duplicate 12.54 MiB
FAIL, static 731.23 MiB WARN vs D27 guide, S2 163.47 within guide),
**G6 NOT PASS**; **D28 soft gating applied** (open traversal,
`sealed_by_story`/quest-refusal/band scaling only, streaming
proximity-only, border FAIL legs removed — G2/G3/G9/G10 still
NOT PASS); Millow/Ford 8-dir idle+talk **candidates** delivered
(validator FAIL inherited, look/integration NOT RUN); cast enemy
fix 0 per-file FAILs/448, batch FAIL death-subset rule only.
123-Q1 document reconciliation is **done in this file** (PB-D2/D4/D5
above); remaining 12-shard machinery in 70/123 is paused/spec-ready.
- **Push go:** zero-assets push authorised, execution integrator-only
  after tree freeze (push-prep BLOCKED on live tree, cycle 18) —
  still **zero 2D/3D assets** without separate asset approval,
  **no force-push**, **no APK** publish/send, no `.github/` scope.

**Explicitly NOT approved:** APK publish, asset deletion, history rewrite
— each still needs its own explicit user go.

## Token hard rule (pointer only — owner 74 §0.1, not a PB-D lock)

**HARD RULE (Neonyne, 2026-12-28): when 10M tokens are left, stop
everything and upload everything to GitHub then** — check usage
regularly; at the threshold stop all loops, commit/push all, and
confirm 2D/3D asset scope with Neonyne first (standing asset-approval
rule conflicts with a literal "everything"). Full text:
`74-token-economy-lean-briefs.md` §0.1; this section is a pointer,
never a second copy.

## Tool Status (2026-12-28, verified on disk) — single source

Verified against the machine-local tools dir, its `ENV.md` and
its `bin/` (paths in ENV.md). Other files point here; per-tool files own
commands/gotchas only. "Installed" = present on this machine; PATH may
need `export PATH="$HOME/workspace/tools/bin:$PATH"`.

| Status | Tools |
|---|---|
| **INSTALLED** | Blazium 0.9.149 · Blender (+addons/config) · Git LFS 3.8.1 · JDK 17 · Android SDK + adb · ImageMagick 7.1.2 · gitleaks 8.30.1 · Unfaker (unfake-cli 1.4.0) · Tiled 1.12.2 · Pixelorama 1.2.5 · Python + Pillow (+fontTools) · ffmpeg · ripgrep · Node · `~/workspace/tools/bin`: gdtoolkit, godot_universal_spritepacker, oxipng, pngquant, gltfpack, glTF-Transform, KTX/toktx, rfxgen, actionlint, shellcheck, pre-commit |
| **NOT INSTALLED** | Krita · Inkscape · Audacity · LMMS · Material Maker · LibreSprite · **Aseprite** (paid; trial cannot save — separate entry, not LibreSprite) · laigter · sox · astcenc (also: Sculta, pixfix, spright, jsfxr, scrcpy, inklecate, uv — historical records only; do not run their commands) |
| **BANNED** | Pixel Snapper (PB-D13) — never install/build/run; mention only as banned |
| **CAVEAT** | Android: build-tools **36.1.0** (+34.0.0) and platform **android-36** (+android-34) installed 2026-12-28 (official archives, SHA1-verified vs Google manifest, per `~/workspace/tools/ENV.md` update + disk check); `android-sdk/licenses/` holds the 6 standard published licence-hash files (offline equivalent of `sdkmanager --licenses`; Java TCP still blocked, so first-party sdkmanager acceptance is **not** proven — rerun it once Java networking works). **Proven:** headless Blazium debug APK export PASS 2026-12-28 (attempt 5, EXIT=0; aapt2 badging + apksigner verify v2/v3 + zipalign read-back PASS; evidence `studio/evidence/apk-cycle3/`). **Not proven / NOT RUN:** device install + on-device run, release AAB + release signing, Play upload. Publish/send still needs explicit Neonyne go. Export gotcha: keep >~400M free in /tmp and set `JAVA_TOOL_OPTIONS=-Djava.io.tmpdir=$HOME/workspace/tools/tmp-export`. |

Superseded tool claims: "Blazium + Blender + Git LFS only", Tiled/
pngquant/gltfpack/oxipng/Unfaker as deleted-or-not-installed, and any
KEEP verdict for a NOT INSTALLED tool above.

## Playbook header spec (title + ≤3 short blockquote lines)

Every topic/role/tool file opens with exactly this shape; no lock
restatement beyond line 1, no summary card unless the file exceeds
800 lines (then the summary card is a separate blockquote after the
header, not part of it):

```md
# <NN> — <Title>

> Locks: BOUNDARIES PB-D1–PB-D15 (HD-2D 256×384, RED telegraphs, gl_compatibility, Android-only).
> Owner: <owner/owns phrase; tool files also carry Status (verified …) here>. Precedence: `<relative>/studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = <owner>; unblock = body evidence. (Line 3 only if the file has gates.)
```

Token-economy compression 2026-12-28 (cycle 11): line 1 is a pointer +
highest-risk discriminators only — full lock text lives above in this
file; the precedence gloss "exact pointer, variants are defects" is
stated here once, not repeated per file (pointer itself stays exact).

This is the **single** header spec — other files point here, never
restate a variant. Owner info must not be lost in the shrink (roles
keep coverage ownership in line 2). A summary/intro after the header
is plain text, not a second blockquote (summary card only if >800
lines). No header validator exists yet (NOT RUN, owner role 17; unblock = script + known-bad fixture) — check headers by grep/review until then.

## Merges/cuts end state (2026-12-28; counts reconciled)

Topics **11 and 36 cut**; roles **07→06** (texture/material into
prop/environment art) and **15→14** (team leading into team making),
stubs deleted; tool files material-maker, pixellight-2d, sculta,
spright, spritefusion-normals, spriteterrain, sox, laigter, lmms and
audacity deleted (all NOT INSTALLED; truth = Tool Status above);
new **121** owns the sprite-cast contract and 5 new tool files
(gdtoolkit, imagemagick, ktx-rfxgen-ci-linters, ripgrep-node-python,
spritepacker) were added; gap audit 2026-12-28 added topics 122–128 (portrait production, weapon layer, 12GB size budget proposal, chapter ETA, art review, Pixelorama sheets, HD-2D fit) + tools/pixelorama; mr-mak adoption 2026-12-28 added topics 129–136 (studio knowledge/handoffs/portable skills, video watch, image-reference ledger, workspace authoring, HD-2D routing, materials bake, motion ledger, freshness/single-source) + studio/handoffs/ + workflows/skills/ candidates + tools/asset_manifest.py + tools/stale_check.py. Staged addons (Dialogue Manager 4.3.0, Phantom Camera 0.12.1.1, LimboAI 1.9.0) in ~/workspace/tools/godot-addons — NOT integrated. **Counts: 134 topics, 16 roles, 28 tool
files** (+ tools/README).

## Playbook tie-break rules (subordinate to contract §1)

Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order) — exact pointer, variants are defects.
The rules below only break ties *between Playbooks* at step 6 of that
order; they never override canon, the contract, PB-D1–PB-D15 above, or
Neonyne's latest explicit direction. Dead scope (desktop/WASD/keyboard/
gamepad/ultrawide, 3D Elyra, pure-2D world, Forward+) stays dead even
if an old checklist lists it; the HD-2D sprite cast is not dead scope.

1. **The owner Playbook in the table below** owns the rule/number.
   Every other file may keep a ≤5-line summary + link, never a second
   table. If you find a second table, the owner's wins and the copy
   is a defect to report to Playbook Scout (role 17).
2. **Newer dedicated Playbook beats older general one** (e.g. 43 beats
   01/20 on interiors; 46 beats 16/29 on minimap; 52 beats 08/24 on
   renderer cost; 48 beats 19 on ultimate cost; 49 beats 19 on tree;
   53 beats 06/26 on ground production; 54 beats 04 on making craft;
   55 beats 13/42 on staging; 62–66 beat 13/59 on chapter structure/arcs/scene craft/branching/narrative state; 75–84 own their scout-gap subjects (puzzle/status/targeting/cooking/restoration/secrets/factions/vendors/front-end/dev tools); 85–89 own theirs (traversal/wildlife/dynamic events/minigames-trials/festivals); 90–94 own theirs (traps-hazards/breakables/death-respawn/crafting-alchemy/replay-ng+); 56 beats 40 on content data;
   57 beats 40/27 on automation pipeline; 60 beats 01/40/53 on
   controller/physics/collision; 61 beats 17/31 on roster composition;
   21 (expanded) beats 46 on sanctuary spacing metres/minutes, 46 keeps
   fast-travel UX).
   **Enumeration complete to 136:** 61 roster, 62 chapter/arc, 63 arcs,
   64 scene craft, 65 branching, 66 narrative state, 67 portraits,
   68 post-launch, 69 building kit, 70 shard forms, 71 inventory,
   72 weather/clock, 73 corruption, 74 token economy, 75 puzzle,
   76 status/poise, 77 targeting, 78 cooking/rest, 79 restoration,
   80 secrets, 81 factions, 82 vendors, 83 front-end, 84 dev tools,
   85 traversal, 86 wildlife, 87 dynamic events, 88 minigames/trials,
   89 festivals, 90 traps, 91 breakables, 92 death/respawn, 93 crafting,
   94 replay/NG+, 95 sanctuary, 96 healing, 97 doors/keys, 98 quest
   objectives, 99 surface response, 100 projectiles, 101 drops,
   102 sky/horizon, 103 encounters, 104 fault recovery, 105 transitions,
   106 floating feedback, 107 map discovery, 108 celestial, 109 audio
   spaces, 110 enemy variants, 111 navmesh, 112 visual regression,
   113 memory/stutter, 114 content lint, 115 tick budgets, 116 event bus,
   117 spatial queries, 118 pooling, 119 determinism/replay,
   120 AI 2D sprite cleanup, 121 HD-2D sprite cast contract, 122 portrait
   expression production, 123 weapon/shard layer, 124 12GB size budget
   (proposal), 125 chapter estimation/ETA, 126 art agent review,
   127 Pixelorama sheet making, 128 HD-2D fit proof, 129 studio
   knowledge/handoffs/portable skills, 130 video watch, 131
   image-reference ledger, 132 workspace authoring, 133 HD-2D
   production routing, 134 materials bake, 135 motion take ledger,
   136 freshness/single-source — each beats older general files on
   its subject; ownership table below is complete
   (11/36 cut; 134 topics, 16 roles, 28 tool files).
3. **Stricter budget wins interim** until device proof replaces the
   provisional table below. Numbers are proposals, not facts.
4. **Roles own RACI/handoffs, topics own rules/numbers.** A number in
   `roles/` that differs from its topic is wrong by definition.
5. **Tool-status truth:** the Tool Status table above is the only
   source. NOT INSTALLED tools are historical/research mentions until
   re-verified and re-installed under 22's install policy. Pixel
   Snapper BANNED (PB-D13); Unfaker allowed and installed.
6. Excluded, never re-propose: localization, marketing, monetization.
   **Accessibility is IN SCOPE baseline (PB-D11, owner role 09)** — older
   "accessibility excluded" text is superseded.
7. **NOT-RUN aging (audit order 1):** every NOT RUN is date-stamped with owner +
   unblock condition and ages in each digest (`studio/04-GATES-AND-QC.md` §4).
   Gate/critical-path NOT RUN older than 1 cycle, or any NOT RUN older than
   3 cycles, escalates to coordinator cut/re-scope/Neonyne decision packet —
   it is never silently carried, and dependent Done/gate claims stay blocked.
8. **Gate inflation (cycle 6):** a gate whose evidence needs scope outside
   the Chapter 1 slice (later chapter/form/system, post-launch, release
   aftermath) is tagged **DEFERRED** in its row; a gate waiting on a named
   decision/dependency is **BLOCKED** on it. Neither ages as a Ch1 NOT RUN
   (rule 7); a mixed gate keeps its Ch1 leg NOT RUN and tags only the
   future leg. Duplicate criteria merge to the owner file's gate — the
   duplicate row becomes a pointer, its ID is never deleted while cited
   (grep first). Bare colliding IDs (G1–G12, SC, CA, C, I, V, S families
   are reused across topics) must be cited qualified by topic number
   (e.g. `68 G1`, `121 SC1`); new gates get a topic-unique prefix.

## Ownership table (one owner per subject)

| Subject | Owner | Others may only summarise + link |
|---|---|---|
| Iso design contract, pitch vocabulary, arena readability | **50** | 01 (engine recipe), 06, 43 |
| Camera rig implementation in Blazium | **01** | 50, 28 |
| 2D sprite characters in 3D iso world / HD-2D presentation (§11) | **01** | 04 (pixel design/HD-2D reference), 30/31 (look/identity), 05/25 (animation), 52 (renderer cost) |
| Renderer choice, frame cost, presets, resolution scale, MSAA, trick stack §17 (LOD/HLOD/impostor/instancing/atlas/vertex-colour/pooling/streaming adoption) | **52** | 24 (look), 08 (device-proof gate), 28, 29 |
| Shader/lighting look, day/night, emissive, occlusion fade + lighting placement/meaning §16 (value/focal, practicals, region cards) | **24** (expanded 2026-12-27) | 52 (cost), 30 (palette), 72 (weather/clock), 15 (VFX), 06 (layout) |
| Device tiers, touch layout, safe areas, 60 FPS design target | **29** | 08, 16, 52 |
| Mobile performance proof / profiling gate checklist | **08** | 52, 29, 40 |
| Google Play release, AAB, tracks, Data safety steps | **35** | 29 (implications only), 38 |
| Combat rules, encounters, telegraph timing floor | **07** | 25, 15, 18, 50 |
| Combat feel, frame data, hitstop, buffer implementation | **25** | 07, 29 |
| Numeric balance coherence, ultimate cost, dominance math | **48** | 19, 34, 49 |
| Difficulty presets, assists, death loop, TTK bands | **34** | 19, 48 |
| Economy, XP/crystal curves, progression | **19** | 48, 49 |
| Skills, skill tree, builds, respec | **49** | 19, 07, 48 |
| Enemy AI, perception, attack tokens, shared nav/LOD substrate | **17** | 47, 18, 61 |
| Enemy & creature roster: which types exist, combat jobs, composition, corruption stages, per-enemy production cost | **61** | 17 (behaviour), 18 (boss), 31 (look), 48 (numbers), 21 (regional presence) |
| Character controller, physics & collision: bodies, layers/masks law, stairs/slopes, dash collision, hitbox/hurtbox mechanics | **60** | 01, 07 (rules), 17, 25 (feel), 40 (code craft), 53 (terrain artefacts) |
| Boss design | **18** | 07, 17 |
| Ambient NPC behaviour, town life, companion follower | **47** | 17, 42, 31 (NPC identity/look/kit) |
| Interaction system, prompts, interactables | **42** | 16, 13 |
| Map/navigation UX, markers, fast-travel UX | **46** | 16, 21, 20 |
| Single-map design + production: map types/topologies, town/level/dungeon/arena layout, greybox→final pipeline, map validation, city/town morphology+frontage+level integration §15 | **06** (expanded 2026-12-28) | 21 (macro/spacing), 46 (map UX), 53 (ground), 50 (iso/arena readability), 60 (collision), 69 (kit grid), 43, 47, 20, 61 |
| Macro world, regions, routes, gating, continent scale, POI/sanctuary spacing, variety/natural-looking/verticality contracts, map size/travel-minutes §20 | **21** (expanded 2026-12-28) | 06, 20, 26, 46 (map/fast-travel UX), 59, 61 |
| Environment storytelling, dressing, clutter, worldbuilding + asset placement craft (§13), story→game prop translation (§14 beat→hero/supporting/ambient, state variants, brief=registry) | **32** (expanded 2026-12-27) | 06, 13, 21, 26, 30, 59 |
| Interiors, roof/occlusion transitions | **43** | 01, 20, 50 |
| Vegetation/foliage incl. grass production + community/ecology (§17) | **45** | 26, 04, 53, 86 (wildlife tells), 14 (rustle mix) |
| Terrain, ground, roads, water production + water physics (§9.5–9.10), landform/erosion/slope-aspect §18 | **53** (expanded 2026-12-28) | 06, 21, 26, 45, 50, 85 (verbs), 60 (controller) |
| Procedural generation/scatter | **26** | 21, 45 |
| Character design (look, silhouette, cast family) + NPC identity/kit/registry (§7.4–7.11) + **2D character design for bigger HD-2D cast (§7.12: size/proportions/8-dir sheet/anti-clone/mirroring/design-for-rig)** | **31** (expanded 2026-12-27 + 2026-12-28) | 30 (palette/concept), 01 §11 (HD-2D presentation), 04 (pixel craft), 05 §16D (2D rig), 02 (3D modelling, stopped for MC), 47 (behaviour), 13 (dialogue/quests), 67 (portraits) |
| **Sprite-cast production route** (HOW to make it: layer stack, per-direction drawing order, variant economy, cleanup/atlas pipeline with installed tools, conformance checks) — **not the contract**: cell/pivot/directions/atlas/validator spec = **121**, which wins on any spec conflict; 31 look/identity, 04 pixel craft, 05 rig/animation; Blender town/props stay 03/12 — no 3D cast | **02** (production) / **121** (contract) | 121, 31, 04, 05, 120, 41 |
| Prop modelling craft + reuse/parts library | **03** (expanded 2026-12-27) | 12, 41, 69 (buildings) |
| Deep Blender technique + **layers in 3D models (construction stack L0–L8, authoring/surface-data/export/render layer namespaces; physics layers stay 60, paint layers stay 54)** | **12** (expanded 2026-12-27; professional workflow/tricks 2026-12-28) | 02, 03, 41, 43, 69 |
| Rig/animation craft + animation content/procedural layer + jiggle/secondary-motion tuning §8A + **2D skeletal cutout/mesh-deform rigging §16D + 2D animation method/frame maths §16E** (hybrid rigid/deformed parts, native Skeleton2D, live-viewport vs baked atlas, direction sets, rig-vs-redrawn clip split, smear/contact craft, ms uneven holds) | **05** (§16D 2D rigging + §16E 2D animation 2026-12-28, §8A jiggle 2026-12-27) | 25 (feel/timing), 02, 70 (shard assembly), 47 (NPC behaviour), 61 (enemy jobs) |
| Pixel-art style for 3D execution (pillars, references, texel/screen maths, snapping, sampling/shimmer) + pixel textures/texel density + **pixel design for bigger HD-2D characters (canvas/grid, clusters, selout, cast palette ramps, 8-dir economy) + environment↔detailed-2D-cast cohesion (density ratio 128px/m town, detail/value/saturation hierarchy, selout vs town edges, H-ratio scale, grounding/shared-light gates EF1–EF9) + sprite lighting-map authoring/clamped response (SL1–SL8)** | **04** (expanded 2026-12-27 + 2026-12-28) | 01 (presentation/mechanics), 03/53/69 (density/H-scale consumers), 06 (layout), 24 (lighting rig), 30 (palette law), 31 (identity), 41 (validation), 43/45, 52 (renderer cost), 54 (paint craft), 58 (EF9 verdict method), 120 (cleanup targets) |
| Hand-painted pixel-texture making craft (paint/bake/trim/atlas/clusters) | **54** | 04 (density numbers), 30, 41 |
| Art direction, style lock, colour law + palette construction/governance/testing (§4.6–4.10) + **concept art production process §8A** (stages/variants/selection/handoff/AI governance) + **concept art for 3D models §8B** (model-ready sheet spec: ortho turnaround/alignment, construction/parts, material + geometry-vs-texture callouts, AI view audit) | **30** (expanded 2026-12-27) | 04 (texel execution), 24 (lighting), 31 (cast look), 54 (paint craft), 72 (phases), 06/03/61/69/70 (subject sheets), 58 (verdict system), 74 (cost) |
| **Pipeline ownership:** asset pipeline, import validation, per-asset budgets, **tris allocation/counting, external-model wireframe triage, six-sign wireframe review, polygon distribution (§5.3–5.7)**, **model QC defect catalogue/detection/evidence (§16)** | **41** | 01, 02, 03, 12, 22, 54, 58 (verdict system), 60 |
| **VFX ownership:** VFX construction + glow construction §16 (24 owns glow on/off look decision); telegraphs RED shape+colour (PB-D5) | **15** | 24, 25, 70 (emissive tiers), 07 (telegraph rules) |
| Audio/music/SFX | **14** (batch audio = tools/ffmpeg; Audacity/LMMS/sox NOT INSTALLED, no per-tool files) | 15 |
| UI/HUD system, touch controls | **16** | 29, 42, 46, 51 |
| Icon craft/production | **51** | 16 |
| **Writer ownership:** writing, dialogue system/mechanics (§3.11 conversation state, agency verbs, knowledge/beliefs, lying), quests, naming conventions, journal/codex surfaces, lore registers, foreshadowing plant craft (§10A) | **13** (expanded 2026-12-27) | 32, 33, 42, 46, 47, 55 (staging), 56, 59, 64 (line craft), 65 (branching), 66 (reachability) |
| Lore & worldbuilding system: cultures/factions/religion/history generation, truth tiers, reveal rationing, canon/continuity governance | **59** | 13, 21, 32, 30 |
| Cutscene/dialogue staging, scene director, skip/replay | **55** | 13 (words), 42, 16, 47 |
| Chapter/arc structure, hooks, chapter load balance, recap/re-entry shape | **62** | 13 (word budgets), 59 (reveal rationing), 10 (milestones), 55 |
| Character arcs over chapters, antagonist dramaturgy, arc quotas/ledgers | **63** | 13 (voice/no-meter), 59 (truth), 31 (look), 18 (boss mechanics), 47 |
| Scene-level writing craft: subtext, beats, silence, phone dialogue economy | **64** | 13 (system/quests), 55 (staging), 59 (truth) |
| Branching strategy, long-range payoff ledger, endings/epilogue design | **65** | 13 (choice classes/T0–T3), 59, 20 (save), 56 (data) |
| Narrative state correctness: flags, order protection, reachability proof, witness rule | **66** | 13, 42, 46, 56 (schemas/validation), 20, 40 |
| Tutorial/onboarding | **33** | 16, 13 |
| Save/streaming/transitions implementation | **20** (expanded 2026-12-27) | 21, 28, 46 (UX), 68 (chapter compat) |
| Engine facts/limits (Blazium) | **28** | 01 (topic 11 cut 2026-12-28) |
| Tool stack index / install policy | **22** (index only) | tools/ per-tool files; **installed-status truth = Tool Status table above** |
| Per-tool commands/gotchas | **tools/<name>.md** | 22 |
| Game design process, pillars, GDD, slice content, genre position ARPG/JRPG (§13A) | **09** (expanded 2026-12-27) | 10, 13 (storytelling/foreshadowing) |
| Roadmap/milestones/gates/cut order | **10** + `studio/03-ROADMAP-P0-P1.md` (working roadmap) | 09; `eclipsia-roadmap-draft.md` is HISTORICAL |
| Behavioural touch/don't-touch map, CHANGELOG + playable-turnaround discipline | **`studio/07-BEHAVIOUR-TOUCH-MAP.md`** | 39 §19, 05 ticket template, 09 (design doc) |
| Parallel agents method + autonomous workflow loop (ticket contract, checkpoint/resume, budget/reserve gates, golden regression, simulated play) + **vibe-coding B pilot lanes/promotion/WIP/frozen-tree/isolation/senses/metrics (§19, one-cycle pilot)** | **39** (§18–§19) | 09 §13B–§13C (design verdict/slice intent), roles 14–16 (RACI only), 74 §10.1 (cost/fresh-context/research-stop) |
| Token/context economy: brief size, context inheritance/fork tax, step/tool-output/render-pass budgets, fan-out cost decision, effort tiers, cost per accepted ticket, **10M-token reserve hard rule (§0.1: stop everything, upload everything to GitHub; confirm asset scope at threshold)** | **74** | 39 (topology/brief contract), 44 (research cost-per-claim), 58 (QC verdicts) |
| Research method + playbook making/lifecycle (§21A: template, freedom tag, fresh-executor test, prune/retire) | **44** | 39, 74 (token length), roles/17 (gap scoring/backlog) |
| Coding/GDScript architecture/testing craft | **40** | 27, 28 |
| Content authoring, data schemas/IDs/validation, addon integration verdicts | **56** | 40, 48, 41, 13 |
| CI/headless build+test automation pipeline | **57** | 40, 27, 41, 58 |
| QA/playtest method, proof ladder + playtester-feedback triage (36 cut) | **27** | 40 |
| QC decision system: independent inspection, acceptance gates, verdicts, defect triage/escapes; **art-QC decision system §11A** (no art-QC gate — maker conformance/proof-claim QC/Neonyne look verdict, evidence pack, art defects/escapes) | **58** | 27 (test/playtest method), 40, 41 (model-QC catalogue §16), 57, 30 (look rules), 54, 51 |
| Analytics/telemetry | **23** | 38 |
| Security/privacy policy | **38** | 23, 35 |
| Version control/backup | **37** | 38 |
| Modular architecture / building-kit system, grid/sockets/recipes, culture kit parameters | **69** | 03 (prop craft), 06, 43, 41, 54 |
| Elyra weapon-form presentation: Dual crystal daggers live (D26); 12-shard allocations/choreography + transformation staging §10A **paused/spec-ready** (D24, Sword/Scythe paused) | **70** (expanded 2026-12-27) | 07 (rules), 48 (numbers), 49, 15, 25, 31 |
| Inventory, items, consumables, key/quest/lore items (no gear) | **71** | 19 (curves/prices), 48 (healing numbers), 42, 16, 51, 56 |
| Weather + day/night as system (clock/phases/couplings) | **72** | 24 (look), 15 (construction), 47 (routines), 52 (cost) |
| Corruption system: stage ladder, spread/cleanse/sever/absorb rules | **73** | 59 (truth/reveal), 45/61 (local execution), 30 (colour law), 07 |
| Dialogue portraits & expression art — **detailed 2D, never 3D-render (PB-D10)** | **67** | 31 (look), 13 (words), 55 (staging), 16 (UI), 51 |
| Post-launch chapter/content-update pipeline, save-compat across chapters | **68** | 35 (Play steps), 20, 57, 10 |
| Puzzle grammar, teach/test/twist, hint ladder, puzzle state/reset | **75** | 06, 33, 70, 42, 80 |
| Status effects, elemental application/reactions, poise/stagger/interrupt | **76** | 07, 48 (numbers), 49, 61, 15, 51 |
| Target selection/priority, soft lock, magnetism, manual aim, haptics | **77** | 07, 42, 29, 60, 25 |
| Cooking/food/rest mechanics (**exists Ch1, Second Bowl + sanctuary hearths only, Second Bowl; materials exist; buffs ≠ healing, PB-D9**), meal buffs, recipes, rest loop | **78** | 71, 19, 13/63, 72, 20 |
| Town restoration projects, town-state tiers, before/after deltas | **79** | 47, 32, 69, 13, 19, 66 |
| Secrets, collectible sets, discovery signalling/rewards | **80** | 06, 21, 46, 71, 13, 75 |
| Faction standing/reputation memory, splits, hostility rules | **81** | 59 (truth), 13, 31, 65, 82 |
| Vendors/shops/services, stock rules, buy/sell flow | **82** | 19 (prices), 71, 16, 47, 81 |
| Front-end/game-flow screens: title/pause/settings/credits/slots | **83** | 16, 20, 52, 29, 35 |
| Dev/debug tools, cheat flags, test gyms, tester builds | **84** | 57, 40, 27, 38, 56 |
| Traversal/movement verbs: allowed set, heights, wading, marked crossings | **85** | 60 (mechanics), 06, 21, 49, 70 |
| Wildlife/ambient animals, ecology tells, animal reactions | **86** | 61, 17, 47, 45, 78 |
| Dynamic world events, ambush triggers, event director | **87** | 07, 61, 47, 21, 66, 72 |
| Minigames, challenge trials, boss-rush verdict | **88** | 07, 18, 13, 78, 80, 34 |
| Festivals, market days, in-world calendar rhythm | **89** | 72, 47, 79, 81, 59 |
| Traps, hazards, environmental dangers | **90** | 07, 06, 60, 53, 73 |
| Breakables, destruction, physics props | **91** | 03, 60, 41, 71, 79 |
| Death, respawn, failure recovery loop | **92** | 34, 20, 46, 62 |
| Crafting, alchemy, repair | **93** | 78, 71, 19, 82, 79 |
| Replay, New Game+, chapter select, completion marks | **94** | 65, 62, 20, 83, 88 |
| Sanctuary system: activation, closed service list, safety radius, cleanse ledger, shrine≠sanctuary | **95** | 21 (spacing), 06 (layout), 92 (respawn), 46 (travel UX), 78 (rest), 73 (cleanse) |
| Healing sources/cadence (**sanctuary + limited non-farmable draughts, PB-D9**), recovery loop, anti-softlock | **96** | 48 (numbers), 71 (items), 78 (rest), 82 (healer), 92, 95 |
| Door/gate states, keys, sealed gates, shortcut unlocks (no lockpicking) | **97** | 21 (macro gating), 71 (key items), 42, 80, 75, 43, 66 |
| Quest objective-type contracts, protect/defend/survive, objective failure/retry | **98** | 13 (quest writing), 66 (flags), 87, 92, 46 (markers), 17 |
| Ground surface-tag contract: footstep/splash/dust/bend/friction responses | **99** | 53 (ground/water), 14, 15, 45, 60, 85, 56 |
| Projectile/area-attack types, tells, pooling, caps | **100** | 07, 25, 60, 15, 77 |
| Drop tables, pickups, reward delivery, anti-farm | **101** | 19, 71, 82, 80, 91 |
| Sky states, horizon/backdrop layers, fog readability | **102** | 24, 72, 52, 21, 30 |
| Encounter lifecycle: spawn/aggro/leash/reset/waves | **103** | 17, 07, 87, 95, 66 |
| Runtime fault containment, safe fallback, fault injection | **104** | 20, 27, 83, 84, 38 |
| Screen transitions, chapter cards, loading presentation, death-return presentation | **105** | 83, 20, 55, 92, 95 |
| Floating combat text, damage numbers, combo readout caps | **106** | 07, 15, 16, 25, 76, 48 |
| Map discovery, fog of war, revealed areas, marker memory | **107** | 46, 21, 80, 95 |
| Celestial state: eclipse, moon phase, stars, story sky | **108** | 102, 72, 24, 59 |
| Audio spaces: reverb zones, occlusion, ambience layers | **109** | 14, 43, 99, 72 |
| Enemy variants, elite modifiers, rare treatments | **110** | 61, 17, 48, 103, 101 |
| Navmesh bake, clearance, off-mesh links, stuck recovery | **111** | 17, 60, 53, 06, 47 |
| Visual regression, golden captures, re-baseline rules | **112** | 27, 52, 58, 39 |
| Memory residency, shader-compile warm-up, hitch budgets | **113** | 08, 52, 20, 41, 40 |
| Content lint, schema/reference validation, canon locks | **114** | 56, 66, 40, 57 |
| Update staggering, tick rates, per-system ms budgets | **115** | 08, 52, 17, 47, 86, 119 |
| Event bus, cross-system messaging, ordering/lifecycle | **116** | 40, 66, 07, 16, 14 |
| Spatial partitioning, broadphase, proximity query API | **117** | 08, 60, 77, 42, 103 |
| Object pooling, reset contracts, allocation discipline | **118** | 15, 100, 106, 113, 40 |
| Fixed-tick determinism, seeds, input/golden replay | **119** | 40, 27, 57, 115, 116 |
| AI 2D sprite cleanup, batch consistency conformance, rejection codes | **120** | 04, 30, 31, 41, 22 |
| HD-2D depth/sorting/occlusion engine contract (§12) | **01** | 43, 50, 55, 52 |
| 2D sprite lighting maps, clamped anti-flat response | **04** | 24, 15, 52, 01 |
| 256×384 character atlas/memory/streaming packs (§17) | **41** | 52, 113, 20, 04 |
| Elyra damage stages DMG0–DMG4 (robotics lock PB-D3): **31** §6A = stage definitions/thresholds/read (identity/design authority); **121** §4/§8 = production drawn/overlay/pulse counts (DMG0 base set, DMG1–DMG3 overlays, DMG4 pulse-only) | **31** (design) + **121** (production) | 67, 05, 30, 70, 96 |
| **HD-2D sprite cast contract: Elyra/NPC/enemy sprite spec, 256×384 cell / 512×768 masters, 8-dir guaranteed/16 stretch, 0 floating idle crystals + Dual daggers separate combat layer, black cloth gloves with gold trim, damage-state robotics (PB-D1–PB-D3); validator `tools/studio/sprite_validator.py`** | **121** | 120 (cleanup), 31 (identity/look), 04 (pixel craft), 05 (rig/animation), 67 (portraits) |
| Portrait/dialogue expression production (67 decision/counts) | **122** | 67, 16, 64 |
| Weapon layer production: Dual crystal daggers separate combat layer (D26, 0 idle crystals D24); 12-shard route paused/spec-ready | **123** | 70, 121, 15 |
| Total size budget 12GB ceiling proposal (68 binding interim) | **124** | 68, 41, 29 |
| Chapter estimation/ETA | **125** | 62, 68, 10 |
| Art agent review protocol (PB-D14, no art-QC gate) | **126** | 31, 120, 121, 67 |
| Sprite-sheet making Pixelorama | **127** | tools/pixelorama, 121, 120 |
| HD-2D fit integration proof | **128** | 121, 04, 06, 43 |
| Studio knowledge, handoff files, asset SHA manifest, portable skills; context/knowledge/processes index pointer (mr-mak adoption) | **129** | 39 (parallel-agent method), 74 (context/token economy), 41 (asset pipeline), 44 (playbook lifecycle), roles/13, roles/17 |
| Video watch: frame sampling, motion/playtest video review | **130** | 05, 25, 58, 112, 126 |
| Image-reference ledger: prompts, model choice, accepted/rejected refs | **131** | 31, 120, 121, 126, 129 |
| Workspace authoring: roadmap cards, hourly updates, reports | **132** | 10, 74, 125, 129 |
| HD-2D production routing: 2D cast vs 3D town vs billboard | **133** | 01, 03, 12, 121, 123 |
| Materials-to-game bake checklist (3D town props) | **134** | 04, 12, 41, 54 |
| Motion take ledger (walk/attack/hurt reference takes) | **135** | 05, 25, 121, 123, 130 |
| Freshness & single source of truth; stale check each cycle | **136** | 129, 39, 74, roles/13, roles/17 |
| Accessibility baseline (PB-D11): text scale, telegraph shape+colour, reduce flash/shake, touch-zone size | **roles/09** (owner) + **16** (implementation) | 29 (touch layout), 07 (telegraph rules), 83 (settings) |
| Texture/material role duties (role 07 merged 2026-12-28) | **roles/06** | 04/54 (topic rules) |
| Team-leading role duties (role 15 merged 2026-12-28) | **roles/14** | 39 (method), roles/16 |
| Balance designer job/RACI | **roles/18** | 48 (numbers) |
| Playbook gaps/index guard | **roles/17** | 44 |

## Single-source provisional numbers (validate on device; stricter wins)

**Authoritative perf budget table (audit order 1, 2026-12-28).** This table is the only
scene/perf budget to quote. Owners: **52** frame cost/renderer/presets, **41** per-asset
and scene counts, **29** device tiers, **08** device-proof method; this file tie-breaks
until device proof (08/52 §10 protocol, NOT RUN) replaces a row. Draw-call tiers are single-source here: **design ≤120 / target ≤150 / ship-block >300**. Superseded for authoring: 150-as-design, **180** (measured count/stale cap, never a budget), 200/350 (28), 500 ship-block (08/41), "few hundred" (52).
Other Playbooks keep ≤5-line summary + link here, never a second table.

| Knob | Canonical provisional | Source owner |
|---|---|---|
| Design FPS | **60** (90 optional, 120 gated opt-in, never design around 120) | 29/52 |
| Renderer | **`gl_compatibility` LOCKED (PB-D6, matches `game/project.godot`)**; Forward+/Mobile-Vulkan-primary superseded; do not build/test two flavours | 52/29 via PB-D6 |
| Draw calls incl. shadow/UI/VFX, worst view | **design ≤120 / target ≤150 / ship-block >300** (single source — other files point here, never restate; 180/200/350/500 mentions superseded, see above) | 52/41/29 via this file |
| Frame time, worst view @60 | **p95 ≤16.7 ms** sustained (soak last-5-min; device NOT RUN) | 52 |
| Rendered primitives/frame, worst view | **≤750k design** (=250k visible × ≤3 shadow/prepass redraw), **>750k review, >1.2M ship-block unproven** (41's old ≤1.2M design superseded) | 41/52 via this file |
| Resident sprites / full game (LEDGER D27) | **No hard RAM cap: ~512 MiB resident-sprite guide, ~1.5–2 GB full-game guide, 12 GB RAM class first, leave headroom** — guides/WARN debt, not hard gates; optimize/stream still required. Streamed-texture design target ≤350 MB (41/28) is a separate provisional authoring target, never conflated with the sprite guide | 113/41 via D27 |
| Visible tris, worst view | **≤250k pre-shadow** (41; 28/29 higher caps superseded) | 41 |
| Elyra tris | **Superseded for the 2D cast** (Elyra is a 256×384 sprite, no tris; old 8–12k is historical); enemy tris only if a 3D enemy is approved (41 §5.1 table is the only per-asset table) | 41 |
| Skinned on screen | ≤12 at 60 FPS design (≤8 in 120 opt-in; NPC crowds need LOD proof to exceed) | 41/28 |
| Shadow-casting lights | 1 directional + ≤2 dynamic | 41/52 |
| Render scale Medium @60 | **0.67** preset (52); design range 0.67–0.85 | 52 |
| Texel density | **128 px/m town** (64 px/m superseded), Elyra/NPC sprite 256×384 (128×160 superseded), ortho ~9 m (12 m superseded); hero atlas 256² (512 only on proof); painted 1024 px/m / 2048² superseded | 04 |
| Texture compression | Per-class: lossless small pixel atlases/UI/hero; ASTC large tiling/environment; never blanket VRAM on pixel atlases | 41/52/04 |
| GLB optimisation | **Only `gltfpack -noq -kn -km`** may touch engine GLBs. No Draco, no meshopt, no quantization (`KHR_mesh_quantization` refused), no KTX2/WebP until Blazium smoke proof. Never join rigged characters | 41 |
| Camera | **Ortho yaw 45°, pitch −35.264° true iso, ~9 m, 128 px/m (PB-D7)**; −30° dimetric superseded; **−26.57° is screen slope, never a camera pitch** | 50/01 via PB-D7 |
| Input buffer | **200 ms canon** (07's 150/100 superseded) | canon/25 |
| Ultimate cost | 48 governs: 10–15% max HP test range, HP-actually-paid scaling or healing debt, cadence 45–75 s; 19's ~26% + kill-refund superseded (reopens 1 HP exploit) | 48 |
| Minimap | No live minimap in Ch1 (proposal, 46): objective chip + compass ticks + full map | 46 |
| Interiors Ch1 | 3 hero in-place interiors, shrine open, other houses honest facades, one-storey enterable | 43 |
| Audacity/sox | NOT INSTALLED (Tool Status), per-tool files deleted 2026-12-28; batch audio = ffmpeg (installed) | 14 / tools/ffmpeg |
| Streaming / speed / buffer | **Cell 64 m; Elyra 4.5 m/s; input buffer 200 ms (PB-D8). No borders/open soft gating (D28): proximity load 155 m / unload 225 m, every non-dormant region eligible regardless of story flags; gating = `sealed_by_story` interactable locks + quest refusal + band scaling only — never a border/wall ring or story-flag load gate** | 20/21/60/25 via PB-D8/D28 |

## How we keep it clean (the answer to "how make sure")

1. **Before writing a Playbook:** Scout checks this table + ROUTER;
   if an owner exists, extend the owner or write only the delta and
   link. New subject → new row here + route in `find_playbook.py`
   in the same change.
2. **One table per number.** Copies are defects; grep the number
   before publishing (`find_playbook.py --grep`).
3. **Boundary header** in every Playbook: the single header spec
   above (title + ≤3 blockquote lines).
4. **Audit cadence:** Scout re-runs this audit (overlap Jaccard,
   duplicate-line scan, conflict grep list in
   `AUDIT-2026-12-27.md`, index/router/count check) at each
   milestone and after any batch of ≥3 new Playbooks.
5. **Thin-file rule:** a Playbook under ~150 lines / 8 KB with no
   checklist or gates is either a labelled decision record/index
   (22) or a gap to expand (13 and 21 expanded 2026-12-27) — never silently "done".
6. **Standing rule (Neonyne, 2026-12-27): always update the studio as
   we add Playbooks.** Same change syncs index, ROUTER/finder, this
   file's ownership, `studio/` README counts/newest line,
   studio `00`/`01`/`02` headers, lead ownership/RACI, `STATUS.md`,
   and affected roadmap/tickets. Scout owns, Lead E checks; not
   synced = not done.

## Studio operating contract (2026-12-28)

Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order) — exact pointer, variants are defects. This file is authoritative only for specialist subject ownership, PB-D locks and tool status. Sprite conformance: `python3 tools/studio/sprite_validator.py <png-or-dir> --tier elyra` (see 121).
