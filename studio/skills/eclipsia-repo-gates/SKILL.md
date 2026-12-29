---
name: eclipsia-repo-gates
description: Eclipsia local repository gates for GitHub, Git LFS, gitleaks, pre-commit, actionlint, shellcheck and gdtoolkit (gdlint/gdformat). Use before any commit, push, milestone mirror, release or workflow/shell/GDScript change, when staging large/binary assets, or when a secret, LFS pointer, hook or lint failure appears. Local only — no CI.
license: MIT
metadata:
  author: Muse for Eclipsia
  version: "1.0"
  type: workflow
  domain: repo-hygiene
---

# Eclipsia repo gates (local only)

One gate skill instead of seven tool skills: these tools only matter here as a
pre-commit / pre-push chain. Engine truth stays in `blazium-*`, rigging in
`blender-character-rigging` (Rigify), QC verdicts in `independent-qc`.

Verified local versions (2026-12-30, `~/workspace/tools/ENV.md` is truth):
git-lfs 3.8.1, gitleaks 8.30.1, pre-commit 4.7.0, actionlint 1.7.12,
shellcheck 0.12.0, gdtoolkit 4.8.0 (`gdlint`/`gdformat`), gh 2.102.0.
All except `gh` live in `~/workspace/tools/bin/`:

```sh
export PATH="$HOME/workspace/tools/bin:$PATH"
cd ~/workspace/Eclipsia
```

## Eclipsia override (authoritative, beats any generic advice)

- **No CI (user).** Never add/enable GitHub Actions jobs, CI parity, badges or
  `pre-commit.ci` to "mirror" these checks. actionlint only lints the existing
  local workflow file; it is not a reason to create workflows. The
  `.github/workflows/studio-workflow.yml` change is local-only (token lacks
  workflow scope) — do not push it without explicit user approval.
- **No Blender MCP (user).** Blender/Rigify work is CLI/scripts only
  (`blender-core`); this skill never routes through a Blender MCP server.
- **No force-push, ever.** No history rewrite (`git lfs migrate import`,
  filter-repo, rebase of pushed commits) to fix LFS/secret mistakes without
  explicit user approval naming that rewrite. Default fix is a new commit.
- **GitHub is a milestone archive mirror, not the workspace.** Local checkout
  is authoritative; no routine fetch/push/PR. Push only at a completed major
  milestone with explicit approval for that push/release; asset pushes and
  APK/release publication each need their own approval. After an approved
  push, verify remote SHA equals local SHA before claiming success.
- **LFS exclusions — never stage, LFS or not:** `unity/` and Unity caches/
  packages (`.gitignore`d; note `*.glb` LFS pattern still matches under
  `unity/`, so check staged paths, not just attributes), raw store assets
  (e.g. Cainos PNGs stay outside the repo — licence, no redistribution),
  secrets/credentials/keystores (`.env*`, `*.pem`, `*.key`, `*.keystore`,
  `*credentials*`, `*secret*`), APK/AAB/AppImage/build output. LFS is not a
  safe place for any of these; excluded means excluded.
- Makers never self-QC: gate output is evidence for independent QC, not a
  PASS verdict by the maker. Report PASS / FAIL / NOT RUN per gate actually run.

## Gate order (run only the rows your change touches)

| Change | Gate |
|---|---|
| Any commit/push | staged-path + large-file check, gitleaks staged |
| Large/binary asset | Git LFS attribute + pointer check |
| `.gd` file | `gdformat --check`, `gdlint`, then Blazium headless verify |
| `.sh` file | `shellcheck` |
| `.github/workflows/*.yml` | `actionlint` (local lint only, see override) |
| Hook config present | `pre-commit run --files <changed>` |
| Milestone push/release | full gitleaks history scan + LFS + remote-SHA verify |

## 1. Staged paths, large files, Git LFS

Current `.gitattributes` tracks `*.glb *.blend *.fbx *.pck *.tgz *.zip
*.tar.gz` via LFS. Text (`.gd`, `.tscn`, `.tres`, JSON, SVG, docs) stays in
plain Git even when large-ish; do not add broad patterns (`*.png`, `*`) —
sprites diff/review better un-LFS'd and LFS quota/bandwidth is finite.

```sh
git status --porcelain
git diff --cached --name-only            # eyeball vs exclusions above
git diff --cached --numstat | grep '^-'  # staged binaries
git check-attr filter -- path/to/file.glb   # must print: filter: lfs
git lfs ls-files                          # pointers actually in LFS
git lfs status
```

- New binary type that belongs in LFS: `git lfs track "*.ext"` then stage
  `.gitattributes` in the same commit, before staging the binary. Tracking
  after committing the blob does not convert history — stop and ask, do not
  migrate/rewrite (override).
- A staged file >50 MB not in LFS, or any excluded path staged: unstage it
  (`git restore --staged <path>`) and report; never "fix" by force-adding.
- Pointer-vs-blob check before push: an LFS file in the index is a ~130-byte
  pointer (`git show :path | head -c 200` shows `version https://git-lfs...`).
  A multi-MB blob in plain Git is a FAIL.
- Fresh-clone proof (milestone only): `git lfs ls-files` shows `*` for
  downloaded files; `-` means pointer only, not verified content.

## 2. gitleaks (secrets)

Always `--redact` (default 100%); never paste a finding's secret into chat,
reports or commit messages — report rule id + file + line only.

```sh
gitleaks git --staged --redact --no-banner .          # pre-commit gate
gitleaks git --redact --no-banner .                   # full history, pre-push/milestone
gitleaks dir --redact --no-banner path/to/new/files   # untracked drop before staging
```

- Exit 1 = leaks found (or error): read which; a scan that errored is NOT RUN,
  not PASS. Old `detect`/`protect` subcommands are gone in 8.30 — use
  `git`/`dir`.
- A real secret found: stop, do not commit/push, tell the user it must be
  rotated; removing it from the working tree does not un-leak history.
- False positive: prefer a narrow `.gitleaksignore` fingerprint or
  `gitleaks:allow` on that line with a reason, reviewed by QC — never disable
  a whole rule or add broad path allowlists to make the gate green. There is
  currently no `.gitleaks.toml`; adding one is a reviewed change, not a fix-up.

## 3. gdtoolkit (`gdlint` / `gdformat`)

Advisory style gate only. Blazium headless compile/verify (`blazium-verify`)
is acceptance; lint output alone never justifies changing working code, and
gdtoolkit 4.8 can crash (`NotImplementedError`) on some class shapes — a crash
is NOT RUN for that file, report it, do not contort code to please the parser.

```sh
gdformat --check path/to/file.gd    # or --diff to preview; never mass-format
gdlint path/to/file.gd
```

- Format only files you touched, after `--diff` review; a repo-wide
  `gdformat .` creates unreviewable churn. No `.gdlintrc`/`gdformatrc` exists
  yet — defaults apply; adding config (tolerant style rules, correctness on)
  is its own reviewed change. gdtoolkit ignores `pyproject.toml`.
- Version major must match Godot/Blazium 4.x syntax (4.8.0 installed — ok).

## 4. shellcheck

```sh
shellcheck game/tools/*.sh tools/*.sh   # or just the changed script
```

Fix quoting/`$@`/exit-code findings in touched scripts; suppress with
`# shellcheck disable=SCxxxx` + reason only for proven false positives.
Scripts that other scripts `source` need `-x`/`-P SCRIPTDIR` to be checked
honestly. A clean shellcheck is not proof the script works — run it or mark
execution NOT RUN.

## 5. actionlint (existing workflow only)

```sh
actionlint .github/workflows/studio-workflow.yml
```

actionlint reads the working tree, not the index — if the staged and unstaged
versions differ, say which one was linted. With shellcheck on PATH it also
checks `run:` blocks. Valid YAML ≠ valid workflow; actionlint is the check.
Linting never authorises pushing the workflow file or adding CI (override).

## 6. pre-commit (framework)

No `.pre-commit-config.yaml` exists yet, so today this gate is NOT RUN — run
the individual tools above instead and say so. If a config is added later:

- Hooks must wrap the already-installed local binaries (`repo: local`,
  `language: system`) pinned to the versions above. Remote hook repos
  download and execute third-party code on commit — that needs explicit user
  go-ahead naming the repos, same as any script-bearing skill. No
  `pre-commit autoupdate` without review (it silently bumps pins).
- Run scoped: `pre-commit run --files <changed files>`; `--all-files` only
  for a deliberate full sweep. Hooks see staged content — re-stage after a
  formatter hook rewrites a file, then re-run.
- Never `--no-verify` / `SKIP=` to get a commit through; a failing hook is a
  FAIL to fix or report. `pre-commit install` changes `.git/hooks` — do it
  only as part of the approved config change, and note Git LFS also installs
  hooks (`git lfs install`); check both survive (`ls .git/hooks`).

## 7. GitHub / gh (milestone mirror only)

```sh
git remote -v                       # origin = iNeonyne/Eclipsia
gh repo view iNeonyne/Eclipsia      # read-only state check
git ls-remote origin main           # compare with: git rev-parse HEAD
```

- Read-only `gh` checks are fine; writes (push, release, tag upload, issue/PR
  creation) need the explicit approval named in the override. Draft/unpublished
  release is the archive default; publishing is a separate approval.
- Before an approved push: gates 1–2 full run, LFS objects present
  (`git lfs push --dry-run origin main` shows what would upload), then push
  without `--force`/`--force-with-lease`, then verify remote SHA + spot-check
  one LFS file resolves on the remote. Any mismatch = FAIL, report, do not
  retry with force.
- Token scope failures (e.g. workflow files) are a stop-and-report, not a
  reason to widen scopes or use another credential.

## Report format

One line per gate touched: `gitleaks staged: PASS (0 findings)` /
`gdformat --check: FAIL (2 files)` / `pre-commit: NOT RUN (no config)`.
Name files, never secret values. Candidate ≠ done; user verdict final.
