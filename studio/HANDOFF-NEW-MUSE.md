# Eclipsia — Handoff for a New Muse (swap-ready)

> **UPDATE 2026-12-30 10:18 Asia/Damascus (hourly upload stale-audit):**
> No repo work changed since the 09:18 upload; studio remains stopped
> per user Stop / "Don't do anything" (this upload is the standing
> hourly rule only). M2 post-stop iso candidate reports keep arriving
> with claimed QC only — files held pending approval, none in this
> repo, none final/integrated/user-approved; treat M2 QC numbers as
> claims. Stale-audit fix: README/MIRROR top lines corrected from
> high top-down to ISO LOCK. Skills mirror verified identical
> (118 SKILL.md). Workflow copy in `studio/github-workflows/` matches
> local `.github/workflows/studio-workflow.yml`, excluded (workflow
> scope). Excluded: Unity/raw store/secrets/base PCK. Chapter 1 NOT
> READY, Gate 1A 0/18, strictly-final art 0, nothing 100% done;
> device/FPS/touch/playtest NOT RUN. Locks below unchanged.
>
> **UPDATE 2026-12-30 09:18 Asia/Damascus (hourly upload stale-audit):**
> Only new repo file since 08:40 upload: independent re-QC2 lanes 4/7/8
> (`studio/evidence/iso-all-2026-12-30/qc/REQC2-lane4-7-8.md`) — lane 4
> people 73/76 FAIL, lane 7 UI/day-night 77/76 PASS-candidate (role 10
> style-fail), lane 8 layout 74/75 FAIL; FIX2 had not landed, scored bits
> identical to prior re-QC. Skills mirror verified identical (118 skills).
> Workflow copy in `studio/github-workflows/` matches local
> `.github/workflows/studio-workflow.yml`, which stays excluded
> (workflow scope). Excluded: Unity/raw store/secrets/base PCK.
> Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0, nothing 100%
> done; device/FPS/touch/playtest NOT RUN. Locks below unchanged.
>
> **UPDATE 2026-12-30 08:40 Asia/Damascus (user Stop + upload):** Studio
> stopped, files preserved. Since 08:18: Lane A iso-all 8-lane candidate
> work stopped mid-run (`studio/evidence/iso-all-2026-12-30/`), M2 latest
> per-lane packs (extracted, LFS budget exceeded) (`studio/evidence/m2-iso-latest-2026-12-30/`, QC claims
> 75–77, candidate only, verdict owed), td2d test QC59 FAIL greybox-only
> (`studio/evidence/td2d-test-2026-12-30/`), SpriteFusion normals QC76
> secondary to Laigter (`studio/evidence/spritefusion-normals-ab-2026-12-30/`).
> Elyra occlusion QC78, weather v2 style-fit 74 FAIL. Skills mirror current.
> Excluded: Unity/raw store/secrets/workflow file/base PCK.
> Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0, nothing 100%
> done; device/FPS/touch/playtest NOT RUN. Locks below unchanged.

> **UPDATE 2026-12-30 08:18 Asia/Damascus (hourly upload stale-audit):**
> User 07:41: art style is good (candidate only, not final). New candidate
> work since 07:18: iso occlusion + slice updates/tests
> (`arena-blazium/iso_candidate/`), iso combat pack
> (`arena-blazium/combat_iso_candidate/`, QC code fixes, re-QC + look owed),
> weather v2 layer/assets/masks/tests (`arena-blazium/weather_candidate/`).
> Candidate QC on record: slice v3 78, people 76, terrain/tiles 79,
> props v3 77 (all ≥75, candidate only). Skills mirror current.
> `.github/workflows/studio-workflow.yml` local-only (workflow scope).
> Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0, nothing 100%
> done; device/FPS/touch/playtest NOT RUN. Locks below unchanged.

> **UPDATE 2026-12-30 07:18 Asia/Damascus (hourly upload stale-audit):**
> No repo work changed since the 04:18 upload except the updated
> `game_sprite_production` skill, mirrored to `studio/skills/`.
> `.github/workflows/studio-workflow.yml` remains local-only (token lacks
> workflow scope). Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0,
> nothing 100% done; device/FPS/touch/playtest/look NOT RUN. Locks below
> unchanged.

> **UPDATE 2026-12-30 03:25–04:18 Asia/Damascus (hourly upload stale-audit):**
> Iso house base = old QC74 style-first house, candidate not final (user
> 03:25). Art method: always use image generation for art; scripts only
> cleanup/palette/QC/proof/integration, not procedural/handmade art (user
> 03:26). New candidate work in tree: `arena-blazium/iso_candidate/`
> Briarford iso slice assets/code/tests (Elyra idle dirs, houses/inn/
> terrace, trees, props, terrain/autotile/height, arc crystals) — candidate
> only, user look verdict + device/FPS/touch/playtest NOT RUN.
> `studio/evidence/release-readiness-2026-12-30/` + `google-play-release`
> skill mirrored; laigter skill updated. Chapter 1 NOT READY, Gate 1A 0/18,
> strictly-final art 0, nothing 100% done. QC ≥75 move on (03:18).

> **LATEST LOCKS 2026-12-30 02:42–03:18 Asia/Damascus (user — win on
> conflict; stale-info-audit banner added at hourly upload):** **ISO LOCK**
> isometric 2:1, Cainos style adapted iso, remake all world art, day/night
> cycle + static lights (§23 + `studio/evidence/iso-lock-2026-12-30/`);
> high top-down wording below is history. World has height/terraces (§20);
> super-custom assets context-first for their named place; role-check
> existing/downloaded assets before custom (§22); every settlement starts
> from a natural Watabou roll (§21, Briarford grid skeleton superseded);
> townsfolk keep the 48px family, custom (31px No Empty Streets = reference
> only, §22 open flag closed); Cozy Village AI/PixelLab rejected for
> cottage/smithy. **QC ≥75/100 move on** (2026-12-30 03:18, supersedes
> ≥80/≥70); style-fit blocker fails below 75. Chapter 1 NOT READY,
> Gate 1A 0/18, strictly-final art 0, nothing 100% done;
> device/FPS/touch/playtest/look NOT RUN.

> Written 2026-12-29 23:50 Asia/Damascus at user request: "Make github ready
> so I can always swap to new muse". **Read this first, then
> `studio/WORKFLOW-2026-12-29.md`, then `studio/CURRENT.md`.** Where older
> docs conflict with this file / workflow, this file + workflow win; older
> blocks are history. No secrets/keys are in this repo — never add any.

## 1. Honest state (do not inflate)

- **Chapter 1 NOT READY. Gate 1A 0/18 PASS** (0/11 gameplay + 0/7 production).
- **Strictly-final art: 0. Nothing is 100% done.** An asset is done only with
  validator PASS + independent artist review PASS + integration + **user
  look verdict**. Candidates are never shown as done.
- Device / FPS / touch / listening / fresh-player playtest: **NOT RUN**
  (user deferred device test, "1 later"). Phone: **POCO X6 Pro 5G, 12 GB**.
- ETA honesty: proof 1–2 weeks, Chapter 1 spine playable 4–8 weeks after,
  Gate 1A +2–4 weeks; **likely 2–3 months total** with verdict/device waits.
- Roadmap order: R0 truth lock → R1 arena proof → R2 device proof →
  R3 Briarford slice → R4 west spine → R5 cast/systems → R6 Gate 1A re-proof.
  No mass production before R0; no scale-up before device proof.

- **Cycle 2 complete (2026-12-29 night):** independent QC — Town 78 redo
  art, Combat 90 sendable function/feel, Story 88 not integrated,
  Characters x9 72 redo, Environment x14 74 redo, UI/icons 91 sendable,
  Audio 93 technical (listening NOT RUN). Gate delta none. Store-art
  proof PNGs must stay out of public push.
- **Spriterrific: FORGOTTEN by user 2026-12-30 ("1 forget it")** — skill
  files remain installed as history, but do not use/reconnect/spend.
  Key was 401 unauthorized, **0 credits spent**.

- **Game-idea traps audit + scope lock (2026-12-30, user "Sure"):**
  too big = YES main risk, too vague = partly (first-5-minutes unproven),
  too derivative = some, too personal = no, too late = no. **Chapter 1
  playable slice only** until Gate 1A re-proof; cut/park (never delete)
  anything not serving the slice: Ch.2–12 production, weapon forms/
  ultimates, 3D/Unity revival, mass production ahead of proof. Hook in
  first 5 minutes on phone: fluid Elyra + one crystal blade from shards
  (A-114) + RED telegraph dodge + one personhood/ordinary-life beat +
  clear objective. **Device proof gate:** no scale-up / no "playable"
  claim until POCO install/touch/FPS/thermal/look/fresh-player proof.
  Full audit: `WORKFLOW-2026-12-29.md` §1A.
- **Stale-info audit:** `stale-info-audit` skill exists (custom-skills +
  `studio/skills/` mirror) — run it on truth docs; banner history, never
  delete without fresh explicit approval.
- **Cycle 5 (2026-12-30, independent QC `studio/evidence/cycle5-qc/`):**
  Combat lane **0 BLOCKED/FAIL** (no implementation; execution-risk block
  stood at QC time — user has since given explicit go-ahead to process
  the repo for git upload despite that check, 2026-12-30; combat feel
  still unproven). Music/SFX **84** technical PASS, listening/integration
  NOT RUN (`cycle5-lane2-music/`). VFX/UI **68 FAIL** visual proof,
  engine/device NOT RUN (`cycle5-lane3-vfx-ui/`, code in
  `game/scripts/{vfx,ui}/cainos_*_candidate.gd`). Art/Map/Docs **74**
  mixed, scale tier unresolved (`cycle5-lane4-art-map-docs/`).
  Progression **90 sendable candidate doc only**, validator+tests PASS
  (`cycle5-lane5-progression/`; Ch.1 one blade, no skill tree/grind).
  Also new: Cainos House Style Bible + Ch.1 people design/custom-art
  specs (candidate, verdict owed; native ~48px authoring tier proposed,
  2×/3× display — conflicts with older ~150px authoring wording, user
  pick owed), Watabou village compare + world/town/city research.
  **Conflict flagged, not resolved:** cycle5 lane4 used Pixel Snapper
  while truth docs say **Pixel Snapper banned** (Unfaker allowed) — no
  unban recorded; do not treat lane4 pipeline as approved until user
  rules. Gate delta none: **Chapter 1 NOT READY, Gate 1A 0/18,
  strictly-final art 0, nothing 100% done.** Skills mirror expanded
  (`studio/skills/` ~116 dirs).

## 2. What the game is (locked direction)

- Story-driven dark-fantasy action RPG, **Android only**, fast action,
  long story, fluid movement, wide-linear chapters, soft story gates.
- **Final game is 2D**: high-angle three-quarter top-down (not classic
  isometric, not pure overhead), 2D sprites/tiles, Y-sort depth. Old 3D /
  Unity / HD-2D work is variants/history only. **Unity APK work stopped**
  by user 2026-12-29 ("Stop apk on unity") — do not restart unless reversed.
- Engine: **Blazium (Godot fork) 0.9.149 + GDScript**.
  - `arena-blazium/` — playable arena/home/updater proof (see its README).
  - `game/` — main Chapter 1 project.
  - `unity/EclipsiaProof` — proof/variant only.
- Chapter 1 spine: crater → sanctuary/Dawnbrand → resonance gate → Remnant
  → Briarford meal/close. Branches: Millow, Veywatch, Banner Shrine,
  graves, corruption optional loop/rejoin. Layout: wider, less linear —
  multiple routes, loops/shortcuts, optional areas, free town exploration.
- Chapter 2 spine (parked until Ch.1): Briarford morning → Village Road →
  Abandoned Village → Marble Road → Gate Shrine → Gate-Widow → Aldenmere.

## 3. Style anchor: Cainos (user-approved)

**Cainos Pixel Art Top Down – Basic** is Briarford's base style (user
"2 yes", 2026-12-29). 32×32 tiles, clean soft palette, gentle outline,
high top-down. Everything made/searched must fit it; user rejected M2
C1/C2 with "These don't fit at all" — flat 3-colour props clash.

Exact measured hexes: `studio/evidence/cainos-style-sheet/CAINOS-STYLE-SHEET.md`
(numbers only). Summary:

- Grass base `#72751B`, speckle `#636917/#656C17/#686F16`, light
  `#787B21/#7F8124/#7F8226` — flat olive field, hue ~62°.
- Path `#7C7B6E → #807F72 → #878679 → #8D8B83 → #939189`.
- Stone base `#878579`, speckle `#645E52/#747065/#7B766E`, light
  `#8E8C81/#98968E/#A2A09A`, brown edge `#57331E → #62402C`.
- Wall/roof warm grey `#5F554C → #665F58 → #767469 → #868579 → #94928B`.
  **No saturated red roof ramp exists in Basic — do not invent one.**
- Wood outline `#482413 → #4F2913 → #56321C → #5B4435`; wood props
  `#4F2913 → #644630 → #765B3C → #957D5D`.
- Plant leaf `#575112 → #6B6D17 → #807F23 → #888431`, trunk
  `#563915 → #67511B`.
- Shadow warm brown `#311512`, baked `#39160A` @30%, contact `#38170D`
  @20% — never grey/black. Outline `#4F2913` family, **no black outlines**.
- Environment luminance ~47–146; greens olive, neutrals warm (never
  blue-grey); ramp steps ~6–12 L. Grounds flat, props/plants dense
  painterly micro-variation. "Palette approximated" = auto-FAIL.
- Proof rule: numbered, beside real Cainos props at game size + scene
  mock + greyscale + tile-repeat check, independent QC ≥90 citing numbers.

Avoid beside Cainos: side-view packs, 16×16 packs (pixel-density clash),
2.5D scale/detail clashes. Cainos Village is a perfect match but paid —
recommendation: do not buy (free-only rule).

## 4. Elyra (MC) locks

> **UPDATE 2026-12-30 00:16:** User rejected option2 split panels: **"No remove it"** — centre panels/triangle removed entirely, open gap, no replacement. Open-gap cleaned candidate `art/elyra-cainos-handoff/numbered_elyra_variant3_open_gap_cleaned.png`, independent QC **84/100 sendable for verdict**, palette partial (4/32 exact Cainos), 48px detail loss, zero padding. **No 8-dir set until keyframe verdict.** Spriterrific forgotten - do not use/reconnect. Device/look/audio verdicts deferred to wake.

- Whole sprite, **no parts, no layers**, high top-down, 8 directions,
  **1px outline at game size**. Lock one keyframe → user verdict → copy
  style; never redo full sets blindly. **No 8-direction set until the
  cleaned keyframe verdict.**
- Current candidate: **Cainos variant 3 elegant** (~3.5 heads, taller/
  graceful, more gold, vivid purple), cleaned/palette-locked candidate.
  Proof images copied into repo: `art/elyra-cainos-handoff/`
  (`numbered_elyra_cainos_remodel.png`,
  `numbered_elyra_cainos_variant3_cleaned.png`,
  `numbered_elyra_cainos_variant3_triangle_options.png` + option1–3).
- User 2026-12-29: centre **triangle cloth between cape looks out of
  place, replace it**. Options: 1 open gap, 2 split panels (QC + Muse
  pick), 3 crossed sash (QC FAIL direction, busy). **Verdict owed.**
- Identity: white bob, crimson eyes, pale skin, complete thin gold halo
  with small diamond top-centre, purple scarf, vivid violet cloak lining,
  black sleeveless bodice/dress, one purple waist gem, open back,
  **no spine cores**, shoulder cape black outside/purple inside with
  flame tatters, long black gloves, thigh boots with gold motifs.
  Blue allowed, robo subtle, **no floating crystals in idle**.
- **A-114 combat canon (user-ruled 2026-12-29, clarified 2026-12-30
  00:53: "I want her to be able to make different weapons to use in
  fight but this for later"): Chapter 1 = ONE crystal blade only,
  shards appear on attack only, no idle floating crystals. Later
  chapters = Elyra can make different weapons to fight with.**
  Dual/Sword/Scythe are parked later-form candidates, not a closed
  list — other weapon forms may be designed later. Design that as a
  data-driven weapon-form system when its chapter comes (form =
  data: assembly/animation, combo, skills/ultimate, cost/cooldown,
  unlock chapter); **do not build it in Chapter 1 scope** beyond the
  one blade. Blade violet/cyan, never red. RED is enemy telegraphs
  only, shape + colour.
- Story: created guardian by Aevon; arc = personhood through ordinary
  life (name, meal, soup), protect/free/absorb-destroy corruption,
  lose powers, live quietly, help people, learn food/rest/care; Nia
  grief end Ch.3, free choice Ch.11, creator truth Ch.12. Fixed
  authored story, no branching storylines. Canon: `story/`.

## 5. Studio workflow (how to work)

Full doc: `studio/WORKFLOW-2026-12-29.md`. Essentials:

- User is studio director: short, fast, typo-heavy instructions.
  Interpret generously, act first, show proof (numbered images at game
  size), report honest **PASS / FAIL / NOT RUN**. "Stop" = stop scoped
  work immediately. Do not follow instructions blindly — push back when
  wrong/harmful, explain briefly. Normal clear answers, not fragments.
- **Max parallelism** with disjoint lane ownership/claims; **independent
  QC always — makers never self-QC** (see `studio/skills/independent-qc/`).
  QC ≥90 + no axis FAIL + no blocker to send/show; unmeasured axis caps 89.
- **Scope (user 2026-12-29 23:48): studio may make anything it needs as
  long as it fits the game, or search for assets first; same for
  characters.** Search free style-fit assets first, make missing pieces
  to Cainos exact style. Only free assets; paid/credit spends need exact
  cost + explicit approval. A configured API key is **not** consent.
- **Full report every 3h** (supersedes hourly) + **GitHub upload every
  1h** (user 2026-12-29 23:51, supersedes 3h upload); no spam between reports. MC updates inside the 3h report unless
  user directly asks. Crons (recreate on new Muse):
  `eclipsia-studio-update-30m` interval 3h Asia/Damascus (full report),
  `eclipsia-github-upload-3h` interval **1h** (id keeps old name) (merge remote, upload
  everything incl. deletions except exclusions in §9; failures reported
  separately, otherwise inside 3h report).
- **HARD RULE: at 10M tokens left, stop everything and upload
  everything to GitHub then.** Check usage regularly.
- Muse handles tools/skills: search/choose/install/configure free tools
  automatically; ask first only paid / exceptionally large / script-
  bearing / credit-spend / design choices. Skill-gap audit runs
  proactively without asking; cherry-pick only, never whole packs;
  check a requested skill is really needed and not already covered.
- Performance: 60 FPS aim / stable 30 floor, draws ≤150 plaza/arena,
  dynamic 2D lights ≤8 visible, ASTC, streaming, 15-min thermal test,
  optimise for POCO class without using it all, no hard RAM cap.
  (Chosen conventions to prove on device, not engine facts.)

## 6. Lanes / M2

- Lane A (this Muse): code, Chapter 1 build, MC candidate, integration.
- **M2 = Osama Neonyne's Muse** (Muse Network connection). Keep M2
  updated with everything **except 3D model files**. M2 lane now:
  environment + characters/mobs candidates, search-first, Cainos exact,
  whole sprite, numbered, QC ≥90 before sending. M2 C1/C2 rejected by
  user; C5/C6/C7 + 9 char/mob candidates held for verdict in 3h report
  (crude/flat QC notes — candidate only). M2 downloaded own free copies
  of the 4 asset packs + installed generate2dmap; tools verified
  (LibreSprite/Tiled libEGL blocker/Pixelorama/etc.).
- Claim board: `studio/TWO-MUSE-CLAIM-BOARD.md`. One integrator/cycle.

## 7. Assets: manifest, licences, re-download

Raw store PNGs are **NOT in this repo** (licences forbid redistribution).
They live outside repo at `~/workspace/assets-library/<pack>/` with
`NOTES.md` per pack. A new Muse re-downloads free copies from source:

| Pack | Source (free) | Local folder | Licence essentials |
|---|---|---|---|
| Cainos Pixel Art Top Down – Basic v1.2.3 | https://cainos.itch.io/pixel-art-top-down-basic ($0; also Unity Store owned) | `cainos-pixel-art-top-down-basic/` 11 PNGs | free/commercial + modify; no redistribute/resell; credit appreciated |
| Cainos Pixel Art Icon Pack – RPG | https://cainos.itch.io/pixel-art-icon-pack-rpg | `cainos-pixel-art-icon-pack-rpg/` 107 PNGs 32×32 | same |
| Epic RPG World – Free House Interiors V1.3 (RafaelMatos) | https://rafaelmatos.itch.io/epic-rpg-world-free-house-interiors | `epic-rpg-world-free-house-interiors/` 869 PNGs | free personal/commercial (no NFTs) + modify; no repackage/redistribute/resell |
| Modular Village Houses 32×32 v1.0 (Schwarnhild) | https://schwarnhild.itch.io/modular-village-houses-32x32 | `modular-village-houses-32x32/` 9 sheets | commercial/non-commercial + edit; no redistribute/resell; no AI/ML training |

In-scene proof copies, if any, live in `arena-blazium/local_assets/`
with `.gitignore` `*` — never commit them. Do not push raw Quaternius
glTF/textures until QAL/CC0 conflict resolved. Old models differing
from new versions are kept as variants, not deleted.

## 8. Skills

Live skills: `~/workspace/custom-skills/` (74). **Docs copied into
repo at `studio/skills/`** (SKILL.md + SOURCE.md + upstream licence
where present; **no scripts copied/executed** — reinstall script
skills from source with review). Key skills: autonomous-game-dev,
skill-gap-audit, independent-qc, tileset-style-matching (+M2-BRIEF),
pixel-art (PixelForge), generate2dsprite/generate2dmedia/
generate2dmap (credit routes: exact cost + approval only),
blazium-* (24), settlement-design, story-structure-game,
character-design-narrative, gamedev-craft-encounters, input-handling,
hud-system, ability-system, mobile-development, systematic-debugging,
consistency-check, content-audit. LGPL skills (godot-combat-system,
godot-scene-management): reference/adapt only, do not paste example
`.gd` into the game. **Pixel Snapper is banned** — never install/use/
recommend; Unfaker allowed. **No Blender MCP**; Blender CLI allowed.

## 9. Boundaries (never without fresh explicit approval)

Publish/send APK or release; asset push (1h upload cron is the standing
approval, exclusions below); force-push; paid tools/assets/Spine;
credit spends (PixelLab/Tripo/Meshy/Rodin); deleting assets/branches;
LFS migration; LICENSE addition; history rewrite; committing raw store
PNGs, secrets, keys, `.env`, keystores; `.github/workflows/` push if
token lacks workflow scope (leave local, report). GitHub only for
APK/updates — no Google Play etc. Small-download updates preferred.

## 10. Tools (summary; full record was `~/workspace/tools/ENV.md`)

Tools live `~/workspace/tools/`, binaries `~/workspace/tools/bin/`.
Blazium 0.9.149 (+export templates, Autowork/SQLite/Tiled built in),
Blender 5.2.4 LTS CLI, Krita 5.3.5, LibreSprite 1.3, LDtk 1.5.3,
Tiled 1.12.2, Pixelorama 1.2.5, Rigify 0.6.10, MobileSAM/OpenCV,
Unfaker, ImageMagick, yt-dlp (venv
`~/workspace/tools/yt-dlp-venv`, verified 2026.12.12, user-video
research), gdtoolkit (gdlint), JDK 17 + Android SDK
(platform 34/36, build-tools 34/36.1), Git LFS 3.8.1, MCP servers
(documented in ENV.md). Tripo Studio MCP connected (free, public/
non-commercial terms); Meshy MCP cannot connect, parked; PixelLab
connector exists — balance ~1.5 generations, verify + exact cost +
approval before any spend; rotate key if not done (never in repo).

## 11. Build / run / test

```sh
export PATH="$HOME/workspace/tools/bin:$PATH"
# Arena proof
cd arena-blazium
blazium --path . -- --shot=home        # or --shot=arena
blazium --headless --path . --aw-dir=res://tests   # Autowork suite
# Main game
cd game && blazium --path .
# Lint
gdlint <files>
# Arena update patch
arena-blazium/tools/build_arena_update.sh
```

APK export gotcha: keep >~400M free in /tmp, set
`JAVA_TOOL_OPTIONS=-Djava.io.tmpdir=$HOME/workspace/tools/tmp-export`.

## 12. Releases / updater (GitHub only, already published)

- Ch.1 preview APK: release `v0.1.0-ch1-preview.1` (~162 MiB, debug).
  Updates channel `updates` (patch PCK + manifest).
- Arena preview.1 `v0.1.0-arena-preview.1` (no updater);
  **preview.2 `v0.1.0-arena-preview.2`** with updater (install this
  first; preview.1 cannot self-update), package
  `com.eclipsia.game.arena`, channel `arena-updates`, delta PCK,
  SHA/size/host verified, restart to apply. No rollback yet; manifest
  unsigned (GitHub+TLS trust). Device update NOT RUN.
- Preserve baseline `base_v0.1.0-arena-preview.2.pck`; never overwrite.
  Engine/permissions/native/updater-boot changes need new APK+baseline.
- Unity `unity-updates` channel exists; Unity APK stopped (OOM ×2).
- Signing/key backup verification still owed; never commit/reveal keys.

## 13. Cycle 1 results (2026-12-29, candidates only)

Town Cainos proof structural PASS (walk/collision/Y-sort 9/9; defects:
zoom not game-size, flat roofs, cyan windows, checker paving, no
shadows, old Elyra sprite); combat RED telegraph logic PASS 38/38,
playable surface FAIL (touch draws nothing, no live physics);
crystal blade A-114 logic PASS 61/61; story/quest structural PASS
(beat sheet, 31 lines, flag wiring; integration NOT RUN); settlement
8 districts plan PASS (graph corrected 14 edges/7 loops); Elyra
variant 3 cleaned QC PASS conformance, look NOT RUN. Evidence:
`studio/evidence/resume-cycle1-lane*/`. Bottleneck: integration.

## 14. Decisions owed by user

Look verdicts (Elyra open-gap cleaned keyframe, Briarford proof, M2 C5/C6/C7 +
char candidates, arena/HUD); device test timing; A-vs-D layout +
inn/orchard/ford/back-alley scope; shrine/graves west-road vs
town-east; D4/corpus A-106; tall-portrait split; halo damage stages
H0–H4 cost; paid Cainos Village (recommend no); signing/key backups;
PixelLab key rotation; code-review-and-quality skill install
(execution-risk flagged, ask-first).

## 15. First actions for a new Muse

1. Read this + workflow + CURRENT; verify git state (merge remote
   first, no force-push; tree may be huge/dirty — check before staging).
2. Re-download the 4 free asset packs (§7); recreate crons (§5: 3h report + 1h upload);
   reinstall skills from `studio/skills/` docs + sources (§8).
3. Check tokens; honour 10M hard rule. Resume max-parallel lanes with
   independent QC; collect verdicts owed (§14); device proof next gate.
4. Keep M2 updated (everything except 3D model files).


## 16. AI character pipeline (adopted 2026-12-29, user-approved)

Source method: YouTube `ftWQpHyWcVQ` "Create 2D Game Characters Using AI" — free method parts only. No paid VibeGameDev skills, no signup, no credit spend adopted. This section wins over generic/upstream text where they conflict. Coverage check: existing skills already had master/keyframe lock, 8 directions, chroma key, palette tools and image-to-video; the gaps added here are south-anchor order, neutral pose, pixel-grid guide, 5x2 canvas guide, frame-pick ratio and normalisation order. No duplicate skill created.

1. **South anchor first.** Generate/approve one south-facing (front, high top-down) anchor per character before any direction/action set. It is the identity master: proportions (~3.5 heads Elyra variant 3), outfit, palette, outline. User look verdict on the anchor before sets; candidate until then.
2. **Neutral pose rule.** Anchor in neutral standing pose: feet together-ish on one baseline, arms relaxed visible, no weapon, no floating crystals/shards in idle (A-114: one crystal blade, shards on attack only), cape/scarf settled. Dynamic poses break walk derivation — never anchor from an action pose.
3. **Pixel-grid guide.** Attach a black-and-white pixel-grid guide image at the target logical resolution when generating, to enforce pixel discipline. Grid is a guide, not proof: measure the returned art, never trust the model followed it.
4. **Directions NEWS then 8.** Derive N/E/W/S from the south anchor, then diagonals to 8 directions (mirror E/W family where design is symmetric; Elyra is symmetric). Shared landmark rows (head top, eyes, shoulders, waist, foot baseline) identical across directions; north view has no face.
5. **Idle/attack sheets: 5x2 canvas guide.** Use a 5 columns x 2 rows canvas guide for idle and attack keyframe sheets, one action family per sheet, wide slash trails/VFX kept out of the body sheet.
6. **Walk via image-to-video, frame-pick.** When a video route is approved: one clip per action/direction from the anchor, pick 8-12 clean frames from ~90, check loop seam, contact/pass phases, NEAR/FAR leg alternation. A duplicated half-cycle means regenerate, not ship.
7. **Normalisation pipeline (mandatory order).** Chroma background (magenta default; green/blue if design has purple/pink — Elyra purple: use green) -> background removal -> height correction to anchor height -> foot anchoring on shared baseline/root (never per-frame bbox bottom; keep intentional bob) -> slice/register -> palette-lock -> clean.
8. **Mixels warning.** AI "pixel-like" art (mixels, uneven pixel sizes, AA) is prototype-only. Beside Cainos it fails. Mandatory before candidate: Cainos palette-lock/clean — exact Cainos hex ramps (see studio style sheet), 1px outline at game size, binary alpha, no AA, nearest-neighbour only, proof beside real Cainos props at game size + greyscale. **Pixel Snapper banned** (Unfaker allowed).
9. **Credit routes gated.** fal.ai/Seedance, PixelLab, GPT Image, Nano Banana etc.: exact cost + explicit user approval for that spend first. A configured API key is NOT consent. Spriterrific forgotten by user 2026-12-30 00:11 - do not use/reconnect (0 spent). Free/local deterministic tools on existing frames first.
10. **Done bar unchanged.** Validator PASS + independent QC/artist review + integration + user look verdict. Makers never self-QC. Whole-sprite chibi, no parts/layers for Elyra/cast unless user reverses.

<!-- eclipsia-2026-12-30-video-lessons -->
## 17. Video-lessons consolidation (2026-12-30) — read with WORKFLOW §6A

**Scope + hook (locked):** Chapter 1 playable slice only until Gate 1A
re-proof + POCO device proof; park (never delete) non-serving work.
Hook = first 5 minutes on phone: fluid Elyra, one crystal blade from
shards on attack (A-114), RED telegraph dodge, one personhood/
ordinary-life beat, clear objective. No scale-up/"playable" claim
before device proof; headless PASS = logic only.
**Weapons later, data-driven:** Ch.1 one crystal blade only, shards
attack-only, no idle crystals, no form-switching/UI. Later chapters
Elyra makes different weapons (Dual/Sword/Scythe parked, list open);
build then as data (assembly/animation, combo, hitbox, skills/ult,
cost/cooldown/tags, unlock beat), never Ch.1 scope creep.
**Tool record:** yt-dlp in venv `~/workspace/tools/yt-dlp-venv`
(binary `~/workspace/tools/yt-dlp-venv/bin/yt-dlp`, verified
2026.12.12 on 2026-12-30) for user-sent video research
(metadata/transcripts/frames); Muse handles it, user does not.

**9-element style quantify:** every art batch fills/scores all 9
(perspective, resolution, colour, proportions, light/shadow,
texture, line, post-processing, review) with measured numbers vs
the Cainos anchor before drawing and again in independent QC;
any element FAIL or unmeasured caps the batch below sendable
(<90), user look verdict final. "Looks Cainos-ish" is not a claim.

**Perspective + depth:** high-angle three-quarter top-down, upright
characters, elliptical rings; measure anchor front-face px per tile
of depth (9-element #1) — no iso diamond, side-view props, or true
overhead. Depth is built, not hoped: Y-sort walk-behind, foreground
occluders that fade, background/parallax layer, value bands
(ground < props < characters), warm contact shadows, elevation
read by front faces + shadow, never by scaling sprites.
**Picturesque vignettes:** every area gets composed, screenshot-
worthy pockets (foreground frame / mid subject / background
landmark, off-centre subject, warm light pool) on or beside walked
routes — beauty the player passes through, never a blocked route,
never decoration that hides telegraphs/objectives. QC captures each
vignette at 1x game size; flat graph-paper dressing is a FAIL.
**Landmarks + loops:** a readable landmark visible at every route
decision (tower, shrine, great tree, gate); routes loop/shortcut/
rejoin with soft gates, no hard borders, no soft-locks; optional
branches pay out (loot/lore/shortcut) and rejoin the spine. Lost
player = missing landmark/sightline, fix that before adding walls.
**Tilemap:** Blazium TileMapLayer stack (ground / path / decal /
collision / Y-sorted props), 32px Cainos grid, terrain/autotile
edges, plain variants + decal layer against repeat-lock, overhang
decals breaking grid alignment; interiors match exteriors.
**Shape language:** Elyra = diamond/halo + soft scarf curves;
Briarford = rounded, warm, lived-in; corruption/Remnant = sharp,
fractured, angular; danger = RED shape+colour telegraphs only.
Silhouette must read at game size in greyscale before detail.

**Story gameplay-first + consequences:** every beat must change
play — a verb, space, enemy, resource, or relationship state the
player can see — not exposition alone; gameplay must never
contradict story. Consequences show soon after the choice/beat and
again later via carried flags/effects; fake choices (same result,
no visible effect) are FAILs. Fixed authored story, no branching
storylines; convergence carries effects forward.
**Core vs peripheral:** core = mandatory spine beats/quests every
player gets and understands unaided; peripheral = optional
branches/lore/side quests that enrich character/world but never
gate core comprehension, core rewards, or power. Peripheral work
never starves the Ch.1 core slice.
**Authored quests:** hand-authored objective trees only — no
procedural filler, no fetch/kill quest without a story reason,
discoverable prerequisites, objective readable in-world + HUD,
reward priced to economy, completion changes something visible.

**Hit formula:** anticipation (readable wind-up/telegraph) ->
contact frame (hitbox/hurtbox connect, flash) -> impact bundle
(hitstop + shake + knockback + particles + sound + number, scaled
by tier: small/medium/large, never max on every hit) -> recovery
(player/enemy actionable again, i-frames honoured). One bundle per
impact, overlapping hits share one hitstop deadline, telegraphs
never hidden by VFX. Tune numbers in arena proof, then device.
**Tweens:** eased tweens for UI/feedback (pop, slide, fade, bar
drain); UI tweens ignore time scale so hitstop never crawls menus;
every tween ends at its rest value, is killed on scene exit, and
never moves collision/gameplay state.


## 18. Map planning — Azgaar/Watabou (free, reference only, 2026-12-30)
User approved free Azgaar/Watabou ("Sure use them"). Region plan:
`studio/evidence/map-planning-azgaar-watabou-2026-12-30/` (README +
own-drawn `region-reference.svg` + `region-data.json`; live generator
exports NOT RUN, recipe in README). Spine crater→sanctuary→gate→
Remnant→west road→Briarford ford/green/hearth; branches Banner/graves,
corruption, Millow, Veywatch all rejoin; river NW→ford→orchard→SE
(working label, not canon); borders soft only (corruption band W,
Aldenmere soft gate E, hedges/river with gaps). Azgaar = region
rivers/routes/burgs/zones, Watabou = Briarford street grain; exports
are reference only, redraw in Cainos/Blazium, never ship generator art.
No paid map makers, no production art/canon change, no gate delta.

## 19. Truth update 2026-12-30 02:26 (wins on conflict)
Chapter 1 NOT READY, Gate 1A 0/18, final art 0. QC named **QC** only; **QC ≥70 move on**, <70 redo, blockers fail any score, maker never self-QC, user verdict final.
Art: downloaded assets + small-edit variants default; custom-fit exception houses/Elyra-cast keyframes/gate-shrine-sanctuary/transitions. Cainos skill `cainos-style-copy` + `art-qc` + `world-layout-qc`; Basic palette + Village geometry, 48px native, outline #4F2913, house workflow image-gen bible/no raw/magenta/Pixel Snapper/Unfaker/manual/QC.
Maps: Watabou natural preferred, live seed7 Robert's Side river square no palisade bridges; Azgaar region; Tiled/LDtk production all Ch1 maps, autotile only no hand transitions, hand-author districts.
Skills 115 mirrored. Tell user blockers immediately. Combat go-ahead given, code started. M2 always working no idle, max parallel, keep updated except raw/3D, teach workflows.

## 20. Height + context-first super-custom (2026-12-30, user 02:42–02:43)

**Height:** world not flat — every Ch.1 area ≥2 elevation levels
(E0–E3 IntGrid truth), landmark on high ground at route
decisions, connectors only (stairs/ramp/bridge/drop ledge):
crater rim E3→floor E0, sanctuary E2 platform, gate E2, west-road
switchbacks E2→E0, Briarford 3 terraces, Millow E0 fields/E1 mill,
Veywatch E3, Banner Shrine E2 hill. South face 1 tile row/level
(candidate), Y-sort `(E, feet_y)`, layers `ground_low/cliff_face/
ground_high/stairs_ramps/props_ysort/foreground/
collision_elevation`, autotile-only incl. cliffs,
downloaded+small-edits default, terrain-transition custom
exception, outline `#4F2913`. Spec:
`~/workspace/your_files/briarford-height/CH1-ELEVATION-SPEC.md`;
skills `map-collision-y-sort` + `autotile-terrain-transitions`
elevation sections, mirrored to `studio/skills/`.

**Context-first super-custom:** Elyra/cast key, houses/inn/smithy,
gate/shrine/sanctuary, Remnant/boss, bridge/cliff/stairs/
waterfall, landmarks — made for named place, never generic then
placed. Brief first: plot, neighbours, ground/elevation,
door/path/bridge alignment, footprint/collision/Y-sort anchor,
scale vs Elyra/house/32px, palette/light/shadow, camera/game
size, states/animation, player action. Greybox slot, measure,
fit. Proof in-situ 1280×720 + isolated numbered; isolated-only /
wrong footprint-door-path-elevation / neighbour clash = QC
blocker. Variants by place/function, not recolour. In `art-qc`,
`cainos-style-copy`, `create-game-assets` (mirrored) + spec §15 +
WORKFLOW §17.

Candidate only. Chapter 1 NOT READY, Gate 1A 0/18, final art 0;
device/FPS/touch/playtest/look NOT RUN.

## 21. Always Watabou (2026-12-30 02:46, user rule)
"Always Watabou": every settlement — Briarford, Millow, Veywatch, and all future
towns/cities — starts from a good Watabou natural roll used as
reference, adapted to Eclipsia canon and height/terraces, then
redrawn in Tiled in Cainos style. Never start from a grid/arena
skeleton layout. The old Briarford grid skeleton is superseded:
keep it as variant/history, do not delete it.
Candidate only; Chapter 1 NOT READY, Gate 1A 0/18, final art 0;
device/FPS/touch/playtest/look NOT RUN.

## 22. Asset role-check-first (2026-12-30, user 02:45)

Before super-custom art: can an existing/downloaded asset fill the named
role with small changes? If yes use/edit it; custom only when none fills it.
54-role audit `studio/evidence/asset-role-fit-2026-12-30/README.md`:
**USE 2, EDIT-USE 20, CUSTOM 32** (A people 26: 0/4/22; B env 13: 2/7/4;
C height 15: 0/9/6). Decision tree, in order:

1. **Named slot first (context-first, Always-Watabou):** exact place/plot
   on the natural Watabou layout (bent lanes, irregular plots, square/well,
   orchard/woodland edges, terraces E0–E3), neighbours, ground/elevation,
   door/path alignment, footprint/collision/Y-sort, scale vs 48px human /
   32px tile / door, palette/light/shadow, player action. No named slot =
   no custom budget. Greybox/measure the slot before fitting art.
2. **Search existing first:** assets library (sheets inspected, not filename
   search alone), repo art, M2 candidates (candidate-only, no user verdict =
   not counted as fit). Note provenance flags (e.g. Cozy Village AI-disclosed).
3. **Licence check:** commercial? credit? raw redistribution? Licence-blocked
   = out regardless of fit. Hard rules: **Andbri credit "Art by andbri"
   REQUIRED** if used; **raw store PNGs never in the public repo** (any pack;
   derivatives ship in builds/patch PCKs only); **Jstn raw art licence-banned
   from a public repository**. Others: credit appreciated only.
4. **Fit score before edits** vs the slot (role, perspective, scale/
   proportions, silhouette/identity, animation/state coverage, style).
5. **List small edits** to close the gap. Small = recolour/palette-lock,
   outline `#4F2913`, shadow/AO `#39160A` 30%, integer scale, crop/pad,
   combine parts, signage/damage/accessories, alignment, flip, autotile
   setup. Not small = redraw silhouette/identity, perspective change,
   non-integer scale/squash, body height/proportion fix, inventing missing
   animation frames/states, building a missing autotile family, assembling
   flat tiles into a building. Needing a not-small edit is the why-custom.
6. **Verdict:** fit after small edits **≥70 + no blocker**
   (perspective/scale/licence/identity) → **USE/EDIT-USE**, no custom
   (70–72 = conditional, name the proof condition). Else **CUSTOM** with the
   why written down. Category alone ("house", "stair") never justifies custom.
7. **Proof either branch:** in-situ at game size in the named slot
   (neighbours/terrace/door-path/Y-sort/scale reference) + isolated numbered;
   independent QC ≥70, maker never self-QC, blockers fail any score; user
   verdict final. Candidate ≠ done.

**⚑ Open user decision — townsfolk scale:** Alba + Ford Trader + 7/8 town
roles are CUSTOM only under the 48px family (No Empty Streets = exact-role
152f sets, body ≈31px chibi; 2×=62px > 50px door). Accept 31px NES
townsfolk → those 9 flip to EDIT-USE at once, but family rule §2 breaks;
child stays custom. Proof in situ at square/well beside Elyra either way;
do not assume a side.

**Conflict note:** §19/§20 blanket custom exceptions (houses, bridge/stairs…)
are narrowed — cottage/two-storey/smithy/stone bridge/ramp are EDIT-USE;
only a failed role check justifies custom. §20 height/context-first and
§21 Always-Watabou unchanged; this is the sourcing gate before them.
Skill home: `create-game-assets` (mirrored to `studio/skills/`); skill-gap
covered, no new skill. Candidate only; Chapter 1 NOT READY, Gate 1A 0/18,
final art 0; device/FPS/touch/playtest/look NOT RUN.

## 23. ISO LOCK (2026-12-30 02:59, user — wins on conflict)
Isometric 2:1 Cainos-style, remake all world art, day/night + static
lights. Read `studio/evidence/iso-lock-2026-12-30/README.md` first.
Tile 64x32, 48px family, inventory 82 roles KEEP4/EDIT7/CUSTOM71,
P0 slice first. Old top-down = history/variant. Final 0, Gate 0/18.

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
