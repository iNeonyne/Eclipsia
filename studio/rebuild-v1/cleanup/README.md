# Cleanup Execution — Eclipsia Studio Rebuild v1

Date: 2026-12-30 ~11:17 Asia/Damascus. **Verdict: PASS.**
User direction: keep story only, old locks revoked, archive-remove
everything not actively required for the new 3D pixel studio.
**Zero permanent deletes. Nothing committed or pushed.** All removals
are recoverable moves to `~/workspace/archive-pre-rebuild-2026-12-30/`
preserving relative paths; full per-move record in `manifest.csv`
(source,dest,files,bytes,category; copy also at archive root).

## Totals (160 moves, 121,918 files, 9,937,390,248 bytes ≈ 9.25 GiB)

| Category | Moves | Files | Bytes |
|---|---:|---:|---:|
| repo-archive-remove | 13 | 118,146 | 9,727,926,525 |
| skill-retired | 97 | 716 | 10,620,283 |
| your_files-candidate | 50 | 3,056 | 198,843,440 |

## 1. Repo `~/workspace/Eclipsia` → `archive-pre-rebuild-2026-12-30/Eclipsia/`

Moved: `unity/` (48,766f), `art/` (11,742f, incl. HD-2D staging
projects), `arena-blazium/` (1,612f), `archive/` old (218f),
`studio/` whole (43,095f, incl. evidence, docs, skills mirror, P0
projects), `game/` (12,653f, code ported later per lane4),
`build/` (7f artifacts), `docs/` (15f), `tools/` repo scripts (27f),
`workflows/` stub (1f), `.agents/` (5f), `.claude/` (4f), `MIRROR.md`.

Kept in repo (only these remain): `story/` untouched, `.git`,
`.github`, `.gitignore`, `.gitattributes`, `README.md`, `AGENTS.md`
(parent rewrites). No `LICENSE` existed. No cache dirs remained in
active repo root, so no permanent cache deletes were made.

## 2. Skills

97 non-operative custom skills moved to
`archive-pre-rebuild-2026-12-30/custom-skills-retired/`.
28 operative skills remain in `~/workspace/custom-skills/` exactly per
lane1 audit list (3d-pixel-art, 3d-pixel-world-building,
3d-pixel-vfx-weather, 3d-pixel-ui, low-poly-character-3d,
android-device-proof, android-sdk-adb-jdk, asset-pipeline-design,
art-qc, independent-qc, fresh-player-playtest, blazium-gdscript,
blazium-nodes-scenes, blazium-shaders, blazium-performance,
blazium-export, blazium-input, blazium-camera, blazium-animation,
blazium-save-systems, blender-core, sculta-marmor-3d,
character-design-narrative, story-structure-game, dialogue-systems,
level-design, combat-frame-data, game-feel).

## 3. your_files candidates

50 dirs matching `iso-*` / `briarford-*` / `cycle*` / `*-cycle*`
moved to `archive-pre-rebuild-2026-12-30/your_files-candidates/`
(28 iso-*, 9 briarford-*, 13 cycle* incl. char-fix-cycle3 and
env-town-fix-cycle3).
Kept: `t3ssel8r-test`, `t3ssel8r-test-v2`, `t3ssel8r-test-v3`,
`studio-rebuild-v1`, `3d-pixel-game-research`,
`workflow-rewrite-brief.md`.

## Safety floor / NEVER-DESTROY

- No permanent destruction of anything; zero permanent deletes total.
- Untouched: `story/` (74 files before and after), raw purchased
  store art `~/workspace/assets-library/` (exists, not opened/moved),
  `~/workspace/tools/eclipsia-update-signing/` and
  `~/workspace/tools/blazium/keystores/` (exist, contents not read),
  `your_files/store-assets/` (not moved — possible store material).
- Pre-move scan of the repo found **no actual secret files** (no
  `.env*`, `*.keystore`, `*.pem`, `*.key`, `*.jks`); only three
  doc names containing "keystore"/"secret"
  (`studio/evidence/addressables-keystore-2026-12-29/README.md`,
  a secret-regex-scan.txt, a playbook .md) — moved with their parent
  dirs into the recoverable archive, not destroyed.
- No force-push, no publish, no spend, no commit/push. GitHub history
  remains the backup (HEAD `bfa99fc9`).

## Verification (after moves)

- `story/` intact: **74 files** (same as before). PASS
- Operative skills: **28** present, retired: **97** in archive. PASS
- Lane2 proof: file exists and
  `tools/verify_proof.py proof/proof_480x270_to_1280x720.png` →
  **PASS** (1280x720, luminance_stddev 15.33, unique_colours 12,290,
  308,706 bytes). Re-render not needed.
- Repo top level now only the kept list above. PASS
- `git status --porcelain`: **61,684 unstaged deletions (` D`),
  1 modified (` M`, pre-existing `.github/workflows/studio-workflow.yml`),
  0 staged.** Working tree left as-is for parent's hourly upload.
  (Moved-but-untracked/gitignored bulk, e.g. unity/, does not appear.)

## Skipped / left for parent decision (not in task scope)

- your_files entries not matching the named patterns were left in
  place: asset-role-fit, asset-style-research, cainos-tile-transitions,
  ch1-asset-audit-iso, ch1-landmarks, ch1-landmarks-boss,
  ch1-vfx-ui-audio, ec-art-review, elyra-cainos-style, elyra-iso-family,
  elyra-petal-restyle, elyra-redo-proportions, house-cainos-fit,
  laigter-lighting, mue-prompts, pixel-bow-icon, pixel-snapper-compare,
  shadow-help, spritefusion-normals-ab, store-assets (NEVER-DESTROY
  caution), td2d-eval, td2d-test, weather-readiness, weather-v2, plus
  loose PNG/MD files. Archive these too if parent wants the audit's
  full 82-entry your_files sweep.
- `~/workspace/tools/` old-direction installs (unity, laigter, tiled,
  etc. per audit §4) not touched — task scope was repo/skills/
  your_files only; signing/keystore dirs there are NEVER-DESTROY.
- t3ssel8r-test v1/v2 kept per task ("keep t3ssel8r-test*"), though
  audit suggested archiving v1/v2 after v3 manifest.
- Nothing was skipped due to NEVER-DESTROY conflicts inside the
  moved trees; skipped list is empty.
