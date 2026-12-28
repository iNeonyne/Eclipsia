# Playbook: gitleaks — secret audit before any Eclipsia push

> ⚠️ **NOT INSTALLED (2026-12-28):** this tool is not on the current machine — the earlier toolchain was wiped. Installed locally only: **Blazium, Blender, Git LFS** (machine-local). This file is a historical reference: do **not** run its commands, do not assume its paths/versions exist, and treat every KEEP/REVIVED/default verdict below as superseded unless struck text says otherwise. Reinstall only via an approved ticket with licence/version/hash recorded.


> Context: Eclipsia (Blazium/Godot, mobile-only Android, agents headless).
> GitHub `iNeonyne/Eclipsia` is a **public milestone mirror only**; local
> checkout is authoritative. **Every push/PR/merge/release/APK needs
> explicit Neonyne approval** — gitleaks passing never grants that approval,
> and approval never skips gitleaks.

## Version / path / licence

| Item | Value |
|---|---|
| gitleaks | **8.30.1** (verified `gitleaks version`), MIT |
| Binary | `tools/bin/gitleaks (machine-local, wiped)` (21 MB; SHA-256 verified at install per APPS.md) |
| Modes | `git` (history), `dir` (working tree), `stdin` (pipe); `detect`/`protect` are deprecated pre-8.19 names — do not use in new scripts |
| Exit codes | 0 = no leaks; 1 = leaks **or** error; 126 = unknown flag (set `--exit-code 2` to tell leaks from crashes) |

Note: upstream gitleaks is feature-complete (security patches only, focus
moved to Betterleaks). Pin 8.30.1; adopting a successor is a ticket, not a
silent swap.

## Eclipsia use

- **Pre-push gate:** scan full history (`git`) *and* working tree (`dir`)
  before any approved mirror push — history is where deleted-but-committed
  secrets live; the tree is where uncommitted keystore passwords, `.env`,
  service-account JSON and export-preset credentials sit.
- Pre-commit/staged check during agent work (`git --pre-commit --staged`
  or pipe `git diff --cached` to `stdin`).
- Audit build/artifact folders before anything is shared (APK/AAB folders,
  zips, Docs exports) with `dir`.
- Redacted reports (`--redact`, default 100%) attached to the milestone
  record — proof the audit ran, without re-leaking anything.

## When NOT to use

- Not a substitute for never committing secrets: keystore passwords live
  in Secure Vault, tokens in connector/vault flows — gitleaks is the net,
  not the plan.
- Not a licence/privacy/content audit: it finds credential-shaped strings,
  not personal data, unlicensed assets, or canon leaks.
- Not proof of absence: custom formats, split/encoded secrets, and binary
  files can evade rules. A clean scan = "no findings under default rules",
  reported exactly that way.
- Never run with `--exit-code 0` as a permanent gate setting (report-only
  is for first-audit triage only), and never allowlist broadly to make a
  scan green.

## Explicit-approval gate (order of operations)

1. Milestone complete locally; coordinator validates build/tests.
2. **gitleaks `git` + `dir` clean** (or findings triaged per below).
3. Ask Neonyne for explicit push approval, naming repo/branch/tag/artifact.
4. Only after approval: push (never force-push), tag, draft release/APK
   upload if that was approved too.
5. Verify on GitHub: commit hash matches local; report in digest.

If gitleaks finds a real secret: **stop**. Do not push, do not just delete
the file (history still holds it). Rotate/revoke the credential first
(Neonyne/vault flow), then decide history rewrite vs. fresh mirror with
Neonyne. Report redacted: rule id, file, commit — never the secret value.

## Step workflow

1. `gitleaks git` on the repo (full history; `--log-opts` only to scope a
   re-check, full scan before any push).
2. `gitleaks dir` on the working tree / artifact folder.
3. Triage findings: real secret → stop/rotate (above). False positive →
   narrow allowlist (`.gitleaks.toml` path+rule, or `.gitleaksignore`
   fingerprint) with a comment why; re-run to green.
4. Save redacted JSON reports with the milestone record.
5. Proceed to approval gate. Record scan version + result in digest.

## Exact agent commands

```bash
GL=$HOME/workspace/tools/bin/gitleaks
REPO=$HOME/workspace/Eclipsia-Godot     # adjust to the actual repo root
OUT=$HOME/workspace/.qc/gitleaks && mkdir -p $OUT

$GL version                             # expect 8.30.1

# 1. Full-history scan (pre-push gate)
$GL git $REPO --no-banner --redact --exit-code 2 \
  --report-format json --report-path $OUT/history.json
echo "git-scan exit=$?"                 # 0 clean, 2 leaks, 1 error

# 2. Working-tree scan (uncommitted secrets, artifacts)
$GL dir $REPO --no-banner --redact --exit-code 2 \
  --report-format json --report-path $OUT/tree.json
echo "dir-scan exit=$?"

# 3. Staged-only check during work
cd $REPO && $GL git --pre-commit --staged --no-banner --redact --exit-code 2
# equivalent pipe form:
git diff --cached | $GL stdin --no-banner --redact --exit-code 2

# 4. Scoped re-check of new commits since last mirror tag
$GL git $REPO --no-banner --redact --exit-code 2 \
  --log-opts="<last-mirror-tag>..HEAD"

# 5. Baseline (only for triaging pre-existing findings, ticketed)
$GL git $REPO --no-banner --redact --exit-code 0 \
  --report-format json --report-path $OUT/baseline.json
$GL git $REPO --no-banner --redact --exit-code 2 \
  --baseline-path $OUT/baseline.json \
  --report-format json --report-path $OUT/new-findings.json
```

Config precedence (from `--help`): `-c/--config` > `GITLEAKS_CONFIG` >
`GITLEAKS_CONFIG_TOML` > `<target>/.gitleaks.toml` > built-in default.
Eclipsia default: built-in rules + repo `.gitleaks.toml` allowlists only
if a ticket adds one; never set env config silently in scripts.

## Gotchas

- Exit 1 conflates leaks and errors in default mode — always pass
  `--exit-code 2` in gates and read the log, not just the code.
- Reports contain secret values unless `--redact` is set. Redact always;
  treat unredacted reports as secrets themselves (never commit/share).
- `dir` scans what's on disk incl. `.git`-adjacent junk and build outputs;
  large binary trees are slow — scope to repo/artifact, use
  `--max-target-megabytes` deliberately (skipped files are unscanned).
- Archive scanning is off by default (`--max-archive-depth 0`): a secret
  inside a zip in the tree won't be found. Unzip-then-scan artifacts.
- Allowlist creep: path-wide allowlists hide real leaks. Prefer
  fingerprint-level `.gitleaksignore` entries with a reason comment.
- Baseline amnesty: a baseline records known findings to fail only on new
  ones — it is a triage list, not forgiveness. Real secrets in a baseline
  still need rotation.
- `gitleaks:allow` comments suppress a line; `--ignore-gitleaks-allow`
  audits them. Grep for them in review.
- Public mirror: anything pushed is world-readable incl. LFS objects and
  history. The scan protects the push; the approval gate protects the
  decision. Both, every time.

## QC checklist

- [ ] PASS/FAIL/NOT RUN — `gitleaks version` = 8.30.1 recorded
- [ ] PASS/FAIL/NOT RUN — `git` full-history scan exit 0 (redacted report saved)
- [ ] PASS/FAIL/NOT RUN — `dir` working-tree/artifact scan exit 0
- [ ] PASS/FAIL/NOT RUN — findings triaged: real → stop+rotate; false → narrow allowlist + reason
- [ ] PASS/FAIL/NOT RUN — no unredacted report committed/shared; no secret value in chat/logs
- [ ] PASS/FAIL/NOT RUN — explicit Neonyne approval obtained *after* clean scan, before push
- [ ] PASS/FAIL/NOT RUN — post-push GitHub head hash verified = local (no force-push)

## Verdict

~~**KEEP — mandatory pre-push gate.** gitleaks 8.30.1 `git`+`dir`, redacted,~~ — SUPERSEDED: NOT INSTALLED 2026-12-28 (historical verdict only).
`--exit-code 2`, before every approved mirror push. Clean scan ≠ approval;
approval ≠ skip scan.

## Sources

- Local: `tools/APPS.md (machine-local record, wiped/not in repo)`; `gitleaks version`/`git --help` verified 2026-12-27.
- gitleaks: https://github.com/gitleaks/gitleaks
- Cross-link: `workflows/37-version-control-backup.md` (mirror/backup rules),
  `workflows/tools/git-lfs.md` (public LFS exposure).
