# Lane 5 — GitHub Plan, Eclipsia Rebuild (Mue Studio v1)

Status: **PLAN ONLY — nothing pushed/committed/uploaded/deleted by this lane.**
Scope (user, 2026-12-30 11:10–11:12 +03): ground-up studio, **keep story/world/Elyra identity only**,
old locks revoked, hourly GitHub upload is standing, **no force-push / no history rewrite**
(GitHub = backup), exclusions = secrets + purchased raw store art.
All facts below are read-only checks run 2026-12-30 ~11:10 +03 in `~/workspace/Eclipsia`.

---

## 1. Verified state (evidence)

| Check | Result |
|---|---|
| Remote | `origin https://github.com/iNeonyne/Eclipsia.git` (fetch is partial clone, `blob:none`, promisor) |
| Branch / HEAD | `main` @ **`bfa99fc9863fa6d2c40f9fcff138de7e418b42dc`** ("hourly upload 2026-12-30 10:18 +03") |
| vs `origin/main` | **0 ahead / 0 behind** — local HEAD == last fetched remote. NOTE: no fetch was run (read-only lane), so this is "remote as last fetched", not a live GitHub check. |
| Context SHA `4dd0f7e0` | **Verified, but superseded.** It is 2 commits back (08:40+03 workflow-copy commit). Since it: `21dfc28b` (09:18) + `bfa99fc9` (10:18), touching only 5 files (README, MIRROR, `studio/CURRENT.md`, `studio/HANDOFF-NEW-MUSE.md`, +1 re-QC2 md). So the last verified remote is **bfa99fc9**, not 4dd0f7e0. |
| Working tree | **1 modified file, 0 untracked:** `M .github/workflows/studio-workflow.yml` (+16/−2). Everything else clean. |
| Tracked files | **61,763** — `studio/` 42,637 · `art/` 11,724 · `game/` 6,216 · `arena-blazium/` 840 · `archive/` 215 · `story/` 74 · `tools/` 16 · `docs/` 15. By type: 51,000 PNG, 1,108 GLB, 335 GDScript, 1,264 md. |
| Sizes on disk | `.git` 8.9 GB · `art/` 3.1 GB · `studio/` 2.6 GB · `unity/` 2.6 GB (untracked) · `game/` 997 MB · `build/` 293 MB · `story/` 1.9 MB |

### Exclusions — current `.gitignore` (verified with `git check-ignore`)
Covered: `.env(. *)`, `*.pem`, `*.key`, `*.keystore`, `*credentials*`, `*secret*`, `id_rsa*`,
`*.apk/.aab/.AppImage/.exe/.dll`, `*.log`, `.godot/`, `android/build/`, `**/AssetStorePackages/`,
`*.unitypackage`, `unity/`, `build/update/*.pck` (base PCK 130 MB excluded ✔), one named Cainos
proof PNG. Tracked-tree scan: **0 files under `unity/`, 0 secret-named files tracked.** ✔
Gaps (fix in first upload, §6): no generic raw-store rule (only one filename), no `*.blend1`,
no `*.mp4/*.gif` policy, no nested-vendor/`.git` guard, `*.so/*.dylib` not ignored,
`build/update/` still tracks an `.apk.idsig` + manifest (harmless, but decide), and 2 evidence
`.pck` files are tracked under `studio/evidence/` (only `build/update/*.pck` is ignored).

### The workflow-file trap (blocker for a naive `git add -A`)
`.github/workflows/studio-workflow.yml` **is tracked** (an older version is live on GitHub) and is
locally modified, but the push token lacks `workflow` scope — GitHub rejects any push touching that
path (documented in `studio/github-workflows/README.md`; the copy there is the workaround).
**Rule: never stage `.github/workflows/**`.** Keep the local modification uncommitted, mirror edits
to `studio/github-workflows/studio-workflow.yml`, and activate via GitHub web UI / a workflow-scoped
token when wanted. This is the single easiest way to make an hourly upload fail.

### LFS — honest state (this is the messy part)
- `.gitattributes` marks `*.glb *.blend *.fbx *.pck *.tgz *.zip *.tar.gz` as LFS.
- **Mixed state in HEAD:** `git lfs ls-files` = **481 LFS pointers** (largest ~976 KB, mostly
  GLB/blend from the chunked upload — the "481 pointers" claim is accurate). The other ~925
  tracked files with LFS extensions are **plain git blobs** (working-tree scan: 1,400 files,
  ~966 MB expanded; smudged pointers and plain blobs look identical on disk, which is how
  `MIRROR.md`'s "~0 LFS objects" note went stale). So LFS is real but partial: roughly a third
  of the binary set, added after the plain-blob era, with no migration of the rest.
- `.git/lfs/` locally holds 536 MB / 393 objects — leftovers of the chunked upload
  (`a2f7b699` … 22 chunks) and the 08:40 "M2 packs extracted, **LFS budget exceeded**" event
  (`f440a090`, `studio/CURRENT.md`). GitHub free LFS = 1 GB storage / 1 GB bandwidth/mo;
  the budget was already blown once, so assume **no LFS headroom until proven otherwise**
  (check github.com/settings/billing → LFS, or the repo's LFS usage — NOT RUN here, needs web).
- `git-lfs` is **not on PATH** in this shell; binary exists at `~/workspace/tools/bin/git-lfs`
  (3.8.1). No `filter.lfs.*` in repo config → **staging a `.glb` right now would not produce a
  pointer** (plain blob or filter error). Must `git lfs install` (with tools/bin on PATH) and
  verify a staged pointer before any binary goes up.
- Consequence: repo history already carries ~1 GB of plain binaries + 51k PNGs. That is the
  backup; we do **not** rewrite it (user rule). We just stop making it worse (§7).

### Hourly upload mechanism — what exists
- **No cron/scheduler in the repo.** The `:18`-past-the-hour commits (07:18, 08:18, 09:18, 10:18)
  come from an external Muse scheduled job (not discoverable/editable from the repo; this lane
  did not touch crons). Commit-message convention is consistent and good — keep it.
- `.github/workflows/studio-workflow.yml` is **CI validation only** (push/PR on `studio/**` etc.,
  sparse blob:none checkout, runs `tools/studio/validate_studio.py`). It does not upload anything.
- Skills mirror: `studio/skills/` has 118 `SKILL.md`; `~/workspace/custom-skills/` has **125**.
  Drift = exactly the 7 new 3D-pixel skills (§5). Mirror must be re-synced in first upload or a
  swapped-in Muse loses them.

---

## 2. Clean structure — add alongside, never mass-move

GitHub is the backup and history rewrite is banned, so a "clean tree" is achieved by **freezing
legacy dirs in place** (they stay as backup, stop growing) and building the new studio in new,
clearly-owned dirs. Moving 61k files would create a giant diff and re-upload binaries for zero gain.

```
Eclipsia/
  story/            KEEP AS-IS — the one thing carried over (74 files, 1.9 MB). Mue3 curates.
  game/             NEW 3D-pixel project (from lane2-pipeline/project, Robert-K pipeline).
                    NOTE: name collides with legacy game/ (6,216 files). Decision for Mue1:
                    either game3d/ (zero churn, recommended) or retire legacy game/ to
                    legacy/game-iso/ in ONE rename commit later. Do not mix new code into old game/.
  assets/           NEW source models/textures that the new game actually uses (Mue2).
                    Only promoted/used assets; experiments stay in studio/evidence or local.
  studio/           TRUTH.md (single current truth), CLAIM-BOARD.md, CURRENT/HANDOFF (legacy,
                    banner-superseded), skills/ (mirror), research/ (Mue3), qc/ (Mue3 verdicts),
                    evidence/ (proofs, capped — see §7), github-workflows/ (workflow copy).
  tools/            pipeline scripts only (Mue1). No tool binaries, no vendor repos.
  art/ arena-blazium/ archive/ docs/ workflows/   LEGACY — frozen backup, no new files,
                    no deletions without user naming them. README banner says so.
  unity/ build/     local only (gitignored), unchanged.
```

Rules: one `studio/TRUTH.md` replaces the banner-stack in CURRENT/HANDOFF (old files stay,
marked superseded — history preserved, nobody reads them as current). Root `README.md` rewritten
to: what Eclipsia is now, story pointer, how to run `game3d/`, studio map, backup/exclusion rules.

## 3. Ownership domains (path = owner; claim board arbitrates overlaps)

| Muse | Owns (writes) | Never |
|---|---|---|
| **Mue1** orchestrator/code/pipeline | `game3d/**` code+shaders+scenes, `tools/**`, root files, `.gitignore/.gitattributes`, `studio/TRUTH.md`, claim board, **sole integrator: only Mue1 commits/pushes to main** | self-QC own code/proof; stage `.github/workflows/**`; force-push |
| **Mue2** art/environment models | `assets/**`, model sources + manifests, `game3d/assets/**` (promoted only) | code, story, QC verdicts on own models, raw store art into repo |
| **Mue3** research/QC/acquisition | `studio/research/**`, `studio/qc/**`, `story/**` curation, skills mirror sync, licence ledger | integrating code/models, verdicts on own research claims without evidence link |
| Shared | `studio/evidence/**` (whoever made the proof, capped), claim board rows (own row only) | editing another lane's claimed paths |

Makers never QC their own work (Mue3 QCs Mue1/Mue2 output; Mue1 or user QCs Mue3 claims).
User look verdict is final over any QC score. Candidate ≠ done.

## 4. Branch/PR vs direct-main → **direct-main, integrator-only**

Three Muses, one account/token, hourly backup purpose: PRs would add review theatre with no
second human and slow the backup. Instead:
- Mue2/Mue3 deliver files + claim-board row; **Mue1 stages by explicit path list** (never `git add -A`),
  commits, pushes `main`. One writer to main = no merge conflicts, ever.
- Short-lived branches only for risky/long work (>1 h, engine/pipeline experiments):
  `mue1/<topic>`, `mue2/<topic>`; Mue1 merges (no squash needed), deletes branch after merge.
  Backup branches already exist (`backup/*`, `snapshot/*`) — keep, don't add hourly ones.
- Claim board (`studio/CLAIM-BOARD.md`, replacing TWO-MUSE-CLAIM-BOARD): claim before start —
  row = owner, paths, started, state (working/QC/done/blocked). No row, no writes.
- Commit message: keep existing convention —
  `Eclipsia hourly upload YYYY-MM-DD HH:MM +03 (<what changed>; exclusions)` /
  non-hourly: `mue1|mue2|mue3: <what> (QC <verdict>)`.

## 5. First upload — file list (what's new since bfa99fc9 / outside the repo)

Repo itself is clean except the workflow file, so the first upload = **importing the new-studio
work that currently lives only in `~/workspace/your_files/` + skills drift.** Curated, not bulk:

| Category | Source | Size | → Destination | Notes |
|---|---|---|---|---|
| Rebuild lane docs/project | `your_files/studio-rebuild-v1/lane2-pipeline/` (project+docs+qc+tools) | 2.4 MB total, ~0.5 MB excl. `.godot/` cache | `game3d/` + `studio/` | exclude `project/.godot/**` (shader cache ~1.9 MB) |
| Research | `your_files/studio-rebuild-v1/lane3-research/README.md` (32 KB), `your_files/3d-pixel-game-research/README.md` (12 KB), `your_files/workflow-rewrite-brief.md` (3.4 KB) | ~48 KB | `studio/research/` | text, trivial |
| t3ssel8r proof v3 (current look target) | `your_files/t3ssel8r-test-v3/` project 7.9 MB (`.godot` 6.5 MB of it), models 1.2 MB, proofs: gif 5.4 MB + mp4 3.1 MB + 3 PNG ~1.7 MB | ~19 MB gross, **~11 MB curated** | `studio/evidence/t3ssel8r-v3/` (+ project → basis of `game3d/`) | keep ONE gif or mp4, not both (§7) |
| t3ssel8r v2 | project 4.6 MB (`.godot` 4.4 MB), proofs ~8 MB (gif 4.8 + mp4 3.3 + PNGs 3.2) | ~16 MB gross excl. vendor | `studio/evidence/t3ssel8r-v2/` | **vendor/ = 167 MB nested git repo (Robert-K) — DO NOT UPLOAD.** Record upstream URL+commit+licence in `studio/research/` instead; v3 already carries `vendor-license/ROBERT-K-LICENSE.txt` |
| t3ssel8r v1 | `your_files/t3ssel8r-test/` | 2.4 MB | `studio/evidence/t3ssel8r-v1/` | optional; small |
| Skills drift | 7 skills missing from mirror: `3d-pixel-art, 3d-pixel-ui, 3d-pixel-vfx-weather, 3d-pixel-world-building, android-device-proof, asset-pipeline-design, low-poly-character-3d` | ~32 KB | `studio/skills/` | sync 118 → 125; verify identical after |
| Story | already in repo | — | `story/` unchanged | verify no story edits pending outside repo (none found) |
| Housekeeping | `.gitignore` additions (§6), root README rewrite, `studio/TRUTH.md`, claim board, legacy-freeze banners | KBs | root + `studio/` | Mue1 |

**Curated first upload ≈ 15–20 MB**, mostly proof media. Without curation it would be ~205 MB
(vendor repo + caches + duplicate gif/mp4) — that is the difference between a clean backup and
another LFS/budget incident. Nothing in the first upload needs LFS if §7 caps are followed
(largest single file: proof gif 5.4 MB — under GitHub's 100 MB hard limit, over the 50 MB warning
only if vendor slipped in).

## 6. Exclusions — additions to `.gitignore` for first upload

Keep all existing rules; add:
```
# raw purchased store art — never redistribute (generalise the one-filename rule)
assets-library/
**/raw-store/
# caches / editor state
**/.godot/
*.blend1
# vendor checkouts & tool binaries (record upstream URL+commit instead)
vendor/
*.so
*.dylib
# proof media: keep stills + one motion file per proof, chosen deliberately
# (no blanket *.mp4/*.gif ignore — explicit path staging is the control)
```
Plus process exclusions (not gitignore-able): `.github/workflows/**` never staged (workflow
scope); secrets/keystores never staged even if renamed (Mue1 eyeballs `git diff --cached --stat`
+ name scan for `secret|credential|keystore|.env|token` before every push); raw Cainos/store PNGs
stay in `~/workspace/assets-library/` outside the repo.

## 7. LFS strategy (budget already exceeded once)

1. **Default: no new LFS beyond what's already there** (481 pointers, all <1 MB — storage impact
   is small; the budget blowout was bandwidth/pack size, not pointer count). History's plain-blob
   binaries are sunk cost; don't migrate the remaining ~925 (that is a history rewrite — banned,
   and would re-upload ~1 GB against an exceeded budget).
2. New binaries: keep them **small and few** — GLB models for the new game are 17–879 KB
   (lane2 models), fine as plain blobs. Cap: single file ≤ 10 MB plain; proof media ≤ 1 motion
   file per proof, prefer mp4 (smaller) over gif, stills as PNG.
3. **Before any file >10 MB or any `.blend`/source archive:** check actual LFS usage on GitHub
   (billing page — NOT RUN), `export PATH=~/workspace/tools/bin:$PATH && git lfs install`,
   stage one file, verify `git show :<path>` is a pointer, then proceed. If budget is still
   exceeded, the file stays local + a manifest row (name, size, sha256, where it lives) goes in
   `studio/evidence/` so the backup still knows it exists.
4. `.gitattributes` stays as-is (harmless; activates only once filters are installed — which is
   exactly why step 3's pointer check matters: after `git lfs install`, *every* newly staged
   `.glb/.blend/.zip` becomes LFS, including small ones. Decide consciously: either install LFS
   and accept small-model LFS use, or trim `.gitattributes` to `*.blend *.zip *.pck` only and let
   small GLBs ride plain. **Recommendation: trim to `*.blend *.fbx *.zip *.pck`** — models the
   game loads stay diffable-by-size in plain git, sources/archives use LFS when budget allows.)
5. Never commit: vendor repos, `.godot/` caches, APK/PCK builds, `*.blend1`, tool binaries.

## 8. Hourly upload checklist (Mue1, integrator)

1. Read claim board; collect finished lane deliveries. No claim row → not uploaded.
2. `git status` — expect only claimed paths + the standing workflow-file modification.
   **Unstage/never stage `.github/workflows/**`.**
3. Stage by explicit paths per lane. Never `git add -A`.
4. `git diff --cached --stat` + name scan (secret/credential/keystore/.env/token/raw-store/vendor/.godot).
   Any hit → unstage, report, continue without it.
5. Size gate: any staged file >10 MB → §7 step 3 or leave local + manifest row.
6. Skills mirror sync if `custom-skills/` changed; stale-audit TRUTH.md banner (date, gate, verdicts owed).
7. Commit with convention message; push `main` (no force, ever). If push rejected
   (workflow scope / LFS budget / non-fast-forward): **stop, report exact error, do not retry
   with force or history edits.**
8. Record new HEAD SHA + what went up in claim board / hourly report. Verify
   `git rev-list --left-right --count origin/main...HEAD` = 0/0 after push (fetch first).
9. Hard rule unchanged: at 10M tokens left, stop everything and upload everything (curated as above).

## 9. Readiness verdict

**Upload readiness: FAIL for a naive upload today; PASS after the §5–§8 curation (est. <1 h of Mue1 work).**

Blockers, in order:
1. **Workflow-file trap** — the only dirty file is the one path the token cannot push. Mitigated by rule, fatal if `git add -A`.
2. **New work lives outside the repo** (`your_files/`, skills drift 118 vs 125) — first upload is an import, needs the §5 curated path list, incl. excluding the 167 MB vendor nested repo and `.godot/` caches.
3. **LFS not installed / budget state unknown** — `git-lfs` off PATH, no filter config, budget exceeded at 08:40, current usage NOT RUN (needs GitHub billing check). No binary >10 MB until resolved; small GLBs fine plain.
4. **Remote freshness** — HEAD == origin/main as last fetched; a fetch + live check is owed before first push (not run here, read-only lane).
5. Naming decision owed (Mue1, not user): `game3d/` vs renaming legacy `game/` — recommendation `game3d/`, zero churn.

Non-blockers verified good: exclusions for Unity/secrets/base-PCK actually work; 0 secret-named
or Unity files tracked; story intact in repo; hourly cadence + message convention already proven
(4 uploads today); CI validation workflow exists and is path-scoped.
