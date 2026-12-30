# Lane 1 Audit — Eclipsia Studio Rebuild v1

Date: 2026-12-30 ~11:10 Asia/Damascus. **Nothing deleted. No repo edits.**
Only writes: this folder. Scope update applied: user "Just keep the story",
old locks revoked; classification = KEEP-STORY / KEEP-ACTIVE /
ARCHIVE-REMOVE / NEVER-DESTROY. Coordinator executes removals only after
this list (recommend: archive tag/branch + signed manifest first).

Verdict: **Audit PASS (inventory) / Game FAIL-not-ready / Device NOT RUN.**
Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0 — consistent in
README, CURRENT, WORKFLOW. No playable 3D-pixel slice in repo yet.

## 1. Repo inventory (`~/workspace/Eclipsia`, excl. `.git`)

118,225 files, 9,729.70 MB logical size. `.git` alone `du` 8.9G;
whole-tree `du` 9.4G (disagrees with logical sum — sparse/LFS/hardlink
effect, unresolved; do not quote either as upload size). HEAD `bfa99fc9`
(hourly upload 10:18). Dirty: only `M .github/workflows/studio-workflow.yml`.
Branches: main + 5 backup/snapshot/push branches + origin/main.

| Dir | Files | MB | Class |
|---|---:|---:|---|
| unity/ | 48,766 | 2,574.78 | ARCHIVE-REMOVE (local history; gitignored) |
| studio/ | 43,095 | 2,615.72 | mostly ARCHIVE-REMOVE; new TRUTH KEEP-ACTIVE |
| art/ | 11,742 | 3,207.54 | ARCHIVE-REMOVE (candidates, final 0) |
| game/ | 12,653 | 1,008.32 | port-selectively, then ARCHIVE-REMOVE |
| arena-blazium/ | 1,612 | 7.47 | port-selectively, then ARCHIVE-REMOVE |
| archive/ | 218 | 6.05 | ARCHIVE-REMOVE (152 playbooks, history) |
| story/ | 74 | 1.75 | **KEEP-STORY** (see §5) |
| tools/ (repo) | 27 | 0.51 | review per-script; default ARCHIVE-REMOVE |
| docs/ | 15 | 0.73 | ARCHIVE-REMOVE unless story canon |
| build/ | 7 | 306.71 | ARCHIVE-REMOVE artifacts; signing NEVER-DESTROY |
| workflows/ | 1 | ~0 | ARCHIVE-REMOVE (pointer stub) |
| .agents/.claude/.github | 10 | 0.10 | ARCHIVE-REMOVE / replace with new CI |

By type (top): .png 54,837 (4,561.85MB), .meta 19,328 (Unity),
.cs 10,146, .import 3,178, .md 2,912 (21.50MB), .ctex 2,366 (418MB cache),
.dll 1,720, .json 1,470, .bin 1,170 (417MB), .glb 1,121 (457.94MB),
.gd only 335 (3.20MB), .py 510. Signal: asset/cache/Unity bulk,
tiny GDScript core — rebuild cost is integration, not code volume.

Studio docs: studio/ 585 .md of 43,095 files; top level 34 docs incl.
CURRENT.md 84KB, WORKFLOW 52KB, HANDOFF 42KB, MODEL-REGISTRY 80KB,
03-ROADMAP 107KB; `studio/evidence/` 229 entries; `studio/skills/` mirror
118 skill dirs (+README =119 entries). Docs are the second game.

## 2. Projects / mains found (8 Godot + 1 Unity)

- `game/project.godot` main `res://scenes/main.tscn`, gl_compatibility,
  252 .gd / 29 .tscn — legacy main project, NOT the 3D-pixel slice.
- `arena-blazium/project.godot` main `res://main.tscn`, gl_compatibility,
  55 .gd / 5 .tscn — arena/updater/iso-candidate proof, unintegrated.
- `art/hd2d-cast-staging`, `art/hd2d-elyra-8dir/project`,
  `art/hd2d-town-proof/project` — HD-2D history.
- `studio/p0/P0-{CAM,REN,TEX}-01/project` — P0 proofs.
- `unity/EclipsiaProof/ProjectSettings/ProjectSettings.asset` — Unity, stopped.
- Outside repo (the actual new direction): `your_files/t3ssel8r-test{,-v2,-v3}/project/project.godot`,
  main `res://scenes/main.tscn`; v1 forward_plus, **v2/v3 gl_compatibility**
  (Mobile-class default per brief — note: not literally `mobile` renderer;
  Robert-K outline shader is Forward+-only per ENV.md, so outline path on
  POCO is unproven). v3 has models/ + proof PNG/GIF/MP4. **KEEP-ACTIVE: v3
  as seed; v1/v2 ARCHIVE-REMOVE after v3 manifest.**

Blocker: no single "the game" project. TRUTH must name one (recommend new
`game3d/` seeded from t3ssel8r-test-v3, porting only proven systems).

## 3. Skills: 125 custom, 118 mirrored

`~/workspace/custom-skills` = 125 dirs. Repo mirror `studio/skills` = 118;
only-in-custom (the 7 newest, all 3D-pixel/device): 3d-pixel-art,
3d-pixel-ui, 3d-pixel-vfx-weather, 3d-pixel-world-building,
android-device-proof, asset-pipeline-design, low-poly-character-3d.
Mirror is a verified duplicate set → ARCHIVE-REMOVE mirror, keep source.

**KEEP-ACTIVE operative (28):** 3d-pixel-art, 3d-pixel-world-building,
3d-pixel-vfx-weather, 3d-pixel-ui, low-poly-character-3d,
android-device-proof, android-sdk-adb-jdk, asset-pipeline-design, art-qc
(rewrite to one QC bar), independent-qc, fresh-player-playtest,
blazium-gdscript, blazium-nodes-scenes, blazium-shaders,
blazium-performance, blazium-export, blazium-input, blazium-camera,
blazium-animation, blazium-save-systems, blender-core, sculta-marmor-3d,
character-design-narrative, story-structure-game, dialogue-systems,
level-design, combat-frame-data, game-feel.

**ARCHIVE-REMOVE (97, recoverable from archive tag; not operative):**
ability-system, ai-behavior-trees-utility-ai, audacity-app, audio-design,
autonomous-game-dev, autotile-terrain-transitions, blazium-2d-movement,
blazium-addon-tools, blazium-audio, blazium-autowork, blazium-navigation,
blazium-pixel-perfect, blazium-project-config, blazium-resources,
blazium-signals-groups, blazium-sprites, blazium-sqlite, blazium-tiled,
blazium-tilemap, blazium-ui, blazium-verify, blazium-visual-proof,
blender-animation, blender-asset-qa, blender-character-rigging,
blender-export-pipelines, blender-game-optimization, blender-hair-grooming,
blender-hardsurface-modeling, blender-pbr-materials, blender-retopology-uv,
blender-stylized-npr, blender-texture-baking, cainos-style-copy,
consistency-check, content-audit, context-steering-separation,
create-game-assets, eclipsia-audio-tools, eclipsia-music-composition,
eclipsia-repo-gates, game-accessibility-l10n, game-ai, game-bosses,
game-design-loop, game-economy-balance-sheet, game-license-auditor,
game-ui-ux, game-visuals, game_sprite_production, gamedev-craft-encounters,
generate2dmap, generate2dmedia, generate2dsprite, godot-code-review,
godot-combat-system, godot-localization, godot-scene-management,
google-play-release, hud-system, input-handling, interior-scene-design,
inventory-system, isometric-game-art, laigter-2d-lighting,
level-map-editors, lmms-app, map-collision-y-sort, meshy-mcp,
mobile-development, npc-routines-anchors, particles-vfx, pixel-art,
pixel-cleanup-tools, pixel-paint-editors, procedural-gen,
quest-mission-design, responsive-ui, set-dressing-density,
settlement-design, skill-gap-audit, sprite-animation-8dir,
sprite-cut-tools, sprite-gen, sprite-image-pipeline-tools,
spriterrific-api, stale-info-audit, systematic-debugging,
texture-gltf-optimization-tools, tileset-style-matching,
tools-mcp-generation-profiling, tripo-studio-mcp, tween-animation,
weather-ambience-2d, world-layout-qc, world-map-generators, yt-dlp.
(Re-add from archive only when a slice ticket needs it; audio/UI/quest
skills return at that phase, not by default.)

## 4. Tools (`~/workspace/tools`, 53 top entries + ENV.md 211 lines)

Sizes: full `du` **NOT RUN to completion** (timed out at 50s; ENV.md gives
Robert-K 167M, vengi 100M, flexible-toon 3.1M). Inventory from listing+ENV.

- KEEP-ACTIVE: blazium, android-sdk, jdk-17, git-lfs, bin, 3d-pixel-art
  (Robert-K MIT; flexible-toon redundant — Robert-K bundles it, ENV.md),
  vengi, marmor, blender (+blender-addons/config), godot-addons (select),
  gltfpack, gltf-transform, ktx-software, astcenc, imagemagick, oxipng,
  pngquant, gitleaks, yt-dlp-venv, fonts, tmp-export, ENV.md.
- ARCHIVE-REMOVE (reinstallable / old-direction): unity-cli, unity7, agi,
  audacity, lmms, rfxgen, azgaar, laigter, ldtk, tiled, krita,
  libresprite, pixelorama, pixel-snapper, pixel-snapper-compare, unfaker,
  sprite-gen, spritefusion-sprite-normals, threedee-twodee, cut-tools,
  renderdoc, inklecate, mcp, python-tools, rust, actionlint, shellcheck,
  downloads, eclipsia-update-signing is **not** in this class (below).
- NEVER-DESTROY: `tools/eclipsia-update-signing/`, `tools/blazium/keystores/`
  (names only inspected; contents not read).

## 5. Classification (evidence)

**KEEP-STORY:** `story/` canon (gdd-canon.md, framework.md, content/,
chapter1/first-area beats, crystal-forms) + Elyra identity (adult woman,
short white bob, crimson eyes, broken segmented gold halo, purple
scarf/lining, petal skirt, black gloves gold trim, subtle robo cues).
Story-adjacent art/design docs inside story/ (PIXEL_ART_PRODUCTION_BIBLE,
ART_AND_LEVEL_DESIGN_BENCHMARK) → ARCHIVE-REMOVE, they encode revoked locks.
A-114 (one crystal blade Ch.1, shards attack-only, later forms) kept as
story/combat canon in TRUTH-draft, flagged re-confirmable — it is story,
not an art lock.

**KEEP-ACTIVE:** t3ssel8r-test-v3 seed, 28 skills, tools above, repo
.gitignore/.gitattributes, selectively ported systems from game/
(save/dialogue/telegraph/updater — claims unverified by this audit,
verify on port), new TRUTH.md + Slice Proof gate docs.

**ARCHIVE-REMOVE (everything else):** unity/ (48,766f, gitignored, stopped),
art/ (11,742f, final 0), studio/ evidence+docs+skills-mirror (~43k f,
duplicate/superseded), archive/ playbooks, hd2d/p0 projects, game/ +
arena-blazium/ after port, your_files candidates: 82 entries (78 dirs,
4 files) — iso-* 28, briarford-* 9, elyra-* 5, cycle* 13, ch1-* 4,
t3ssel8r v1/v2, td2d, weather, store-assets, etc. (keep only v3 +
workflow-rewrite-brief.md + studio-rebuild-v1/). Regenerable caches with
strongest delete-safe evidence: `game/.godot`, `arena-blazium/.godot`,
`unity/EclipsiaProof/Library`, .ctex/.import bulk, build/ artifacts
(306.71MB), __pycache__/*.log per .gitignore. Verified duplicates:
studio/skills mirror (118 ⊂ 125). Superseded/no-inbound: workflows/ stub,
MIRROR.md, OPERATING-CONTRACT Unity banner, CURRENT/WORKFLOW/HANDOFF
stacked truth blocks (replace with one TRUTH.md).

**NEVER-DESTROY (named, do not delete/move without explicit naming):**
secrets/keystores — `~/workspace/tools/eclipsia-update-signing/`,
`~/workspace/tools/blazium/keystores/`, any `.env*/*.keystore/*.pem/*.key`
per .gitignore patterns; raw purchased/store art —
`~/workspace/assets-library/` 10 packs (cainos-pixel-art-top-down-basic,
cainos-pixel-art-icon-pack-rpg, modular-village-houses-32x32,
epic-rpg-world-free-house-interiors, cozy-village-sample,
no-empty-streets-starter, andbri-tileset-sampler, dungeon-lite-tinytileset,
village-lite-tinytileset, free-rpg-starter-jstn). Licence: never in public
repo, never redistributed to other Muses.

## 6. Contradictions (README vs AGENTS vs contracts vs brief)

1. **Direction:** brief/MEMORY-update = 3D pixel Robert-K adopted, old locks
   revoked. README/AGENTS banner/CURRENT/HANDOFF = ISO LOCK Cainos 2:1.
   OPERATING-CONTRACT banner = Unity 3D detailed anime grey. WORKFLOW §1 =
   high top-down chibi. Four directions, each claiming to win.
2. **QC bar:** 75 (CURRENT 03:18 lock) vs ≥80 (AGENTS:61, CURRENT:957,
   WORKFLOW:802) vs ≥90 (HANDOFF:257, WORKFLOW:234/430) vs "no independent
   art-QC gate" (AGENTS:18, CURRENT:196). One bar needed: 75.
3. **Pixel Snapper:** banned (AGENTS/CURRENT/WORKFLOW/HANDOFF) vs used in
   house workflow (CURRENT:890, HANDOFF:535) vs ban-lifted-free-CLI (memory).
4. **GitHub:** mirror-only/no routine push (AGENTS:27, MIRROR) vs hourly
   upload everything (CURRENT:33, HANDOFF:263, brief). Also `.github/workflows`
   excluded for token scope yet present+dirty locally.
5. **Elyra details:** spine cores yes (CURRENT:189, memory) vs no
   (WORKFLOW:34, AGENTS:57); centre panel yes (AGENTS:57) vs removed
   (CURRENT:33, HANDOFF:207); purple scarf vs lining-only ambiguity.
   → Identity kept, detail locks revoked; re-decide on 3D model.
6. **Scale/camera:** 48px family vs ~150px@720p vs 256×384 HD-2D vs
   3D-pixel texel grid — all in current docs.
7. **Renderer:** brief says POCO Mobile default; game/arena/v2/v3 =
   gl_compatibility, v1 = forward_plus, Robert-K outline = Forward+-only.
   Outline-on-POCO unproven = Slice Proof blocker.
8. **Distribution:** GitHub-only/no Google Play (WORKFLOW:38) vs
   google-play-release skill + Play wording in contracts.
9. **Skills count:** 117 (memory 03:00) vs 118 mirror (CURRENT) vs
   125 actual custom. Mirror lags by the 7 newest.
10. **Roles/sharing:** Lane A/B, M2 art-only vs M2 codes Unity, "never send
    3D models" vs "anything can move except raw store" vs new Mue1/2/3.

## 7. Blockers / NOT RUN

- BLOCKER: direction freeze + one named game project (above §2/§6.1).
- BLOCKER: POCO device/FPS/touch/thermal, listening, fresh-player
  playtest, user look verdict on v3 — all NOT RUN.
- NOT RUN: tests/CI/APK build, tools `du`, secret scan, port-candidate
  code verification, LFS budget state. External review claims in
  workflow-rewrite-brief.md unverified (reviewer ran no code).
- Risk: ARCHIVE-REMOVE is ~115k files; without archive tag+manifest+
  rollback, removal is irreversible. Hourly upload must exclude
  NEVER-DESTROY + raw store + Unity + workflow-scope file.

Deliverables: this README + TRUTH-draft.md (≤2 pages) in same folder.
