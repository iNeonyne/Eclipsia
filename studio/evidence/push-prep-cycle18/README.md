# Push prep — cycle 18 (integrator, NO push yet)

Snapshot: 2026-12-28 ~15:12 UTC (18:12 +03). Tree was LIVE during inspection
(other lanes landing): untracked 3,204 → 3,371 and unstaged 358 → 361 within
~10 min. **All counts must be regenerated after a lane freeze, immediately
before staging.** This folder itself is not in the lists below (add it to the
evidence commit).

## Divergence (verified)

- `HEAD` = `6dff073` (Playbook fix wave), local ahead 0 / **behind 32**.
- `origin/main` = `9cca778` (Playbook loop cycle 33). HEAD is its ancestor;
  the 32 origin commits touch only `workflows/` (179) + `tools/` (5) = 184 files.
- `bcce1f9` "Studio cycles 2-8…" parent is HEAD, on **no branch**, and the
  current index is exactly bcce1f9's tree (`git diff --cached bcce1f9` = empty).
  Preserve it first: `git branch backup/bcce1f9-cycles2-8 bcce1f9`.
- `git fetch --dry-run origin`: nothing newer than 9cca778 at snapshot.
  Re-fetch at push time; origin was advancing all day.

## Classification (snapshot counts)

| Source | Total | Include (text code/docs/evidence) | Exclude | Hold |
|---|---|---|---|---|
| Staged = bcce1f9 | 173 | **173** (.gd 72, .md 58, .uid 18, .txt 17, .py 4, .sh 2, .json 2) | 0 | 0 |
| Unstaged tracked | 361 | **131** (.md 72, .gd 51, .py 4, .json 2, .cfg 1, .godot 1) | 210 | 20 |
| Untracked | 3,371 | **396** (.txt 174, .json 68, .md 67, .py 43, .gd 17, .uid 14, .csv 8, .sh 4, .diff 1) | 2,973 | 2 |
| **Combined unique include** | | **646** (54 paths staged then modified again) | | **22** |

Explicit path lists in this folder: `*-include.txt`, `*-exclude.txt`,
`*-hold.txt`, `combined-include-explicit-paths.txt` (646 paths, pathspec-ready),
`origin-overlap.txt`, `counts.json`.

### Excluded (never stage)
- 2D/3D/audio assets & metadata: unstaged 54 (.import 52, .png 2);
  untracked 2,966 (mostly .png ~2,730 / ~453 MB, .tres 65, .import 65,
  .webp/.gif/.wav, .idsig/.bak/.gpl/.hex). `.tres` SpriteFrames excluded as
  asset-adjacent — check no included code hard-requires them.
- `.github/workflows/studio-workflow.yml` (1, unstaged) — OAuth-scope, local-only.
- APK/AAB: none present in staged/unstaged/untracked.
- **162 paths identical to origin/main** (155 unstaged + 7 untracked,
  workflows/tools): local copies of Playbook cycles already pushed. They
  vanish on fast-forward/rebase; do NOT commit them (would be no-ops/regressions).

### Hold — manual 3-way review (22, in `*-hold.txt`)
Paths overlapping origin's 32 commits but differing from origin/main
(20 unstaged + 2 untracked: `tools/studio/*` 3, `workflows/*` 19 incl.
`126-art-agent-review-protocol.md`, `BOUNDARIES.md`, roles 02/06).
Count grew 13 → 22 during inspection (live Playbook lane). Decide per file:
newer-than-cycle33 edit (keep, own commit) vs stale pre-origin edit (drop).
Do not bulk-add.

### Review-before-include (text, but asset/APK-adjacent, in unstaged-include)
`game/assets/audio/REGISTRY.json`, `game/assets/world/west/props/manifest.json`,
`game/export_presets.cfg`, `game/project.godot` — confirm references to
excluded assets / export presets are intended to ship without the assets.

## Secret scan
- `gitleaks git --staged` (bcce1f9 index, 1.37 MB): **no leaks**
  (`gitleaks-staged.json` = `[]`, log alongside).
- Regex scan of all 646 combined-include files: 1 hit,
  `test_gate1a_g5_g11_cycle11.gd:269` generic-secret-assign — inspected,
  false positive (game "token" wording in a test assert, no credential).
  See `secret-regex-scan.txt` (no values recorded).
- MUST re-run gitleaks on the final staged set after freeze (unstaged/
  untracked includes have only had the regex pass).

## Rebase / commit plan (after freeze, integrator only)

1. Freeze lanes; re-fetch; regenerate lists; re-run gitleaks.
2. `git branch backup/bcce1f9-cycles2-8 bcce1f9` (preserve dangling commit).
3. Commit 1 — bcce1f9 rebased: `git rebase origin/main bcce1f9` on a temp
   branch. Zero path overlap with origin's 184 files (0/173) → expect clean.
   Never `pull --rebase` with the current dirty tree/staged index.
4. Commit 2 — post-bcce code/docs: explicit pathspec from regenerated
   `unstaged-include.txt` + untracked `game/**` includes (snapshot: 131 + 48,
   incl. 54 paths modified again after bcce — later version wins).
   Stage ONLY via `git add --pathspec-from-file=…`; never `git add -A/.`.
5. Commit 3 — evidence text: untracked `studio/evidence/**` includes
   (snapshot 348) + this `push-prep-cycle18/` folder.
6. Optional commit 4 — the 22 hold files, only after per-file 3-way review.
7. Verify before push: `git diff --cached --name-only` greps empty for
   `\.(png|jpg|webp|gif|glb|gltf|fbx|obj|blend|wav|mp3|ogg|import|tres|apk|aab)$`
   and `^\.github/`; gitleaks staged clean; ahead/behind = N/0.
8. Push (user GO already given; integrator executes once lanes land).
   No force-push.

## Verdict: BLOCKED (ready-to-execute plan, not ready to push)
Blockers: (1) lanes still landing — tree changed during inspection;
(2) 22 origin-overlap hold files unreviewed; (3) final-set gitleaks not yet
run (only bcce index + regex); (4) 4 asset/APK-adjacent text files to confirm.
bcce1f9 itself is clean, asset-free, and conflict-free vs origin.
