# 37 — Version Control & Backup Playbook (Eclipsia)

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: version control/backup. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = this file; unblock = body evidence.

**LEDGER D24–D28 audit sync (2026-12-28):** checked — no Elyra-identity (D24–D26), RAM-budget (D27), or gating (D28) rule is restated here, so nothing below contradicts them; version-control/backup rules unchanged. Identity truth = BOUNDARIES PB-D2/PB-D4 + LEDGER D25 locked refs; budget/gating truth = BOUNDARIES/20/21.

## 0. Hard gates — read first
> Gate status 2026-12-28: NOT RUN until run; owner: 37 (this file); unblock: named evidence in this section (independent code QC; art = Neonyne look verdict).
1. **Local checkout is authoritative.** GitHub is not the daily remote.
2. **Every push / PR / merge / release / APK / distribution needs
   explicit Neonyne approval.** No standing pre-approval.
3. **Never force-push.** No history rewrite on shared/mirrored history
   without explicit Neonyne decision + incident process (38-security-privacy).
4. **No routine fetch/push.** Do not fetch/push to "stay in sync",
   check for updates, or back up daily to GitHub.
5. **Free tools only** unless Neonyne approves exception. LFS/storage
   that needs payment is spend — gated.
6. **No signup/spend/publish without go.** New remotes, LFS hosts,
   backup services, CI services are gated.
7. **MCP/network editor services off** without security review + go.
   Version control must work headless/CLI; no network editor plugin
   by default.
8. **Canon/unique source never deleted** unless Neonyne names it.
   Delete non-needed material only hash/reference-verified + reported.
   A backup is not permission to delete the only verified copy.
9. **Secrets never committed** — keystore, passwords, tokens, export
   credentials. See `38-security-privacy.md`.
10. **Makers never self-QC.** Integrator/independent QC verifies
    restore, mirror, and release evidence.

### How to read sourced vs proposal
- **[Sourced]** = backed by cited source in §15; re-verify, limits change.
- **[Proposal]** = recommended application here; not canon,
  not Neonyne-approved until Neonyne says so.
- **[Gate]** = explicit Neonyne go required before execution.

---

## 1. Purpose
Eclipsia combines text that diffs well (GDScript, `.tscn`, `.tres`,
docs, canon) with binaries that do not (Blender `.blend`, textures,
audio, exported meshes, APK/AAB). Agent studio work multiplies both
speed and collision risk: many writers, disjoint scopes, parallel
tickets, frequent generated assets.

This playbook ensures:

- any milestone can be rebuilt and identified exactly;
- parallel agents do not overwrite each other or canon;
- binary assets are versioned without bloating history beyond use;
- loss of VM, disk, account, or a bad delete is recoverable;
- GitHub mirror happens rarely, deliberately, and only with approval;
- "backup exists" is proven by restore drills, not assumed.

Non-goals: public open-source workflow, routine PRs to GitHub,
CI/CD publishing, paid LFS/storage, marketing release process.

---

## 2. Principles
1. **Local-first, mirror rarely.** Daily work local; GitHub milestone only.
2. **Text in Git, large binaries deliberate.** Every binary class gets
   an explicit decision: Git, LFS, or outside repo with manifest.
3. **Small, single-purpose commits.** One ticket/change per commit;
   revertible without collateral damage.
4. **Short-lived branches / disjoint scopes.** Parallelism without
   long divergence. Binary conflicts are prevented, not merged.
5. **Main stays buildable.** Broken main blocks every agent.
6. **Names are API.** Asset paths referenced by scenes/scripts;
   rename = breaking change, handled like code.
7. **Hash everything important.** Milestones, assets, backups, APKs:
   SHA-256 recorded; verify before delete/mirror/restore.
8. **Backup ≠ version control ≠ mirror.** Each protects against
   different loss; none substitutes for the others (§10).
9. **Restore is the test.** Untested backup = NOT RUN, not PASS.
10. **Delete carefully, report always.** Hash/reference verification,
    canon protection, digest entry.
11. **No secrets in history.** Deleting a secret in a later commit
    does not remove it from history/clones [Sourced §15].
12. **Record decisions in repo docs.** LFS choice, naming, retention:
    written, dated, superseded openly — not chat memory.

---

## 3. Repository layout (proposal)
[Proposal] Adapt to existing tree; do not reorganise casually.
Renaming top-level folders breaks references and agent briefs.

```
game/            (project root; legacy name retained)
  project.godot
  export_presets.cfg       (commit; secrets elsewhere, §5)
  .gitignore  .gitattributes
  scenes/  scripts/  shaders/  ui/
  assets/
    characters/  props/  environment/  textures/  audio/  vfx/
  docs/                    (master directive, canon pointers, playbooks)
  tools/                   (validators, packers; no secrets)
  tests/                   (autotest/headless checks)
  addons/                  (vendored, pinned, licence files kept)
  # NOT in repo: .godot/, builds/, keystores, local backups
```

Separate concerns if size demands (open decision §14):

| Repo / store | Contents | Why separate |
|---|---|---|
| Game repo | Code, scenes, final assets, docs | Milestone mirror candidate |
| Source-art store | .blend sources, layered textures, DAW projects | Huge, binary, rarely mirrored |
| Canon/docs | May live in game repo docs/ | Must never be casually deleted |
| Backup vault | Encrypted snapshots, keystore backup | Never in Git, never mirrored |

Splitting repos has cost: cross-repo version pinning. Only split when
size/clone pain is measured, with manifest linking exact revisions.

---

## 4. Git for Godot/Blazium — what to track
### 4.1 Sourced baseline
[Sourced] Godot aims to be VCS-friendly with mostly readable/mergeable
files. For Godot 4.1+, ignore `.godot/` (project cache) and
`*.translation` (binary generated translations). Godot can generate
`.gitignore`/`.gitattributes` via Project > Version Control >
Generate Version Control Metadata, enforcing LF line endings.
Export passwords/keys live in `.godot/export_credentials.cfg`
(inside ignored folder) in 4.1+, so `export_presets.cfg` is safe to
commit in that version range — verify Blazium 0.9.149 behaviour
before trusting this; fork differences are possible.

Source: Godot docs, Version control systems (§15).

[Proposal] Treat Blazium as Godot-compatible until proven
otherwise per-feature. Test ignore/credential behaviour on a scratch
project; record result. Do not assume upstream docs equal fork.

### 4.2 Track / ignore table
| Track in Git | Ignore / never commit |
|---|---|
| `project.godot`, `export_presets.cfg` (verified secret-free) | `.godot/` entire cache |
| `*.gd`, `*.gdshader`, `*.tscn`, `*.tres` (text) | `*.translation` generated binaries |
| `*.import` beside each asset (import settings) | Build output: `*.apk`, `*.aab`, `*.pck`, exports/ |
| `*.uid` files (resource identity; verify Blazium) | Keystore `*.jks`, `*.keystore`, passwords, `.env` |
| Docs, canon, playbooks, licence files | OS/editor junk, thumbnails, temp renders |
| Asset manifest + hashes | Local backup snapshots, VM images |
| Final game assets per §6 decision | Source-art intermediates per §6 decision |

Why `.import` matters [Eclipsia proposal, consistent with Godot
practice]: without it, clones reimport with defaults and silently
change filtering/compression — visual change with no diff in scene.

### 4.3 `.gitignore` starter (proposal — verify in project)
```gitignore
# Godot/Blazium cache & generated
.godot/
*.translation
# Builds (archive milestones separately, §11)
builds/
exports/
*.apk
*.aab
*.pck
# Secrets — never commit (see 38)
*.jks
*.keystore
.env
*credentials*
export_credentials.cfg
# OS / editor
.DS_Store
Thumbs.db
*.tmp
```

Warning: broad patterns like `*credentials*` can hide legitimate docs.
Review `git status --ignored` after changes. Ignore rules do not
untrack already-committed files; that needs explicit, reviewed removal.

### 4.4 Line endings & text handling
[Sourced] Godot-generated `.gitattributes` enforces LF; Godot docs
suggest `core.autocrlf input` on Windows to avoid whole-file diffs.

[Proposal]

```gitattributes
* text=auto eol=lf
*.gd text eol=lf
*.tscn text eol=lf
*.tres text eol=lf
*.md text eol=lf
*.png binary
*.blend binary
*.glb binary
*.ogg binary
*.wav binary
```

Set once, early. Changing text/binary classification later creates
mass diffs; schedule as its own reviewed commit, never bundled.

---

## 5. Binary assets: Blender, textures, audio
### 5.1 The problem
Git stores every version of a binary in history; clones download
history. A 40 MB `.blend` edited 50 times is not "40 MB repo".
Binaries also do not merge: two agents editing same `.blend`/texture
= one wins, other redoes work. Pixel textures are smaller but numerous;
audio WAV masters are large; exported `.glb` duplicates source.

### 5.2 Asset classes & proposal
| Class | Examples | Proposal | Rationale |
|---|---|---|---|
| Final game texture | pixel PNG, normal/emissive | Git if small; LFS if repo grows | Needed to build; diff visually |
| Final mesh | `.glb` exported for game | Git/LFS per size threshold | Build input |
| Blender source | `.blend` | Source store or LFS; not plain Git long-term | Large, frequent saves |
| Layered source | `.xcf`, `.kra`, `.psd` | Source store + manifest | Huge, not build input |
| Audio master | WAV, DAW project | Source store; game `.ogg` in repo/LFS | Master vs shipped |
| Reference/concept | mood, screenshots | Docs store, labelled; delete non-needed verified | Provenance vs bloat |
| Build artifact | APK/AAB | Archive vault + hash; not Git | Rebuildable, large, gated |

[Proposal] Threshold trigger, not vibes: review LFS/split
when repo `.git` exceeds ~1 GB, clone exceeds agreed time, or single
asset exceeds 50 MB. GitHub warns >50 MiB and blocks >100 MiB in
normal Git pushes [Sourced §15] — a mirror must not discover this
at milestone time. Keep single files well under mirror limits.

### 5.3 Blender-specific hygiene
- One `.blend` per character/prop family; no `final_v7_REAL.blend`.
- Pack or relative-path external textures consistently; broken texture
  paths make source unrestorable. Record Blender version in manifest.
- Export settings scripted/documented; exported `.glb` regenerated
  deterministically where possible, hash recorded.
- Locking: one owner per binary at a time (§7). Announce in ticket.
- Autosave/backup `.blend1` files ignored, not committed.
- Licence/provenance for CC0/third-party models kept beside asset;
  historical licence records kept labelled, not deleted.

### 5.4 Generated assets
AI/generated/packed assets: commit the `production` asset (58 §11A.1:
maker conformance + technical validation passed, placeable) + prompt/
provenance record if licence/policy requires, not every `candidate`.
Rejected candidates are non-needed material after the maker/Neonyne
decision: delete hash/reference-verified, reported. Art status is
`blockout / candidate / production` only; `production` is not
Neonyne-look-approved, and no independent art-QC gate promotes art
(PB-D14) — Neonyne's look verdict can reject/reopen any asset, while
independent QC covers code/proof claims only. Keep manifest: asset,
source, licence, hash, art status, Neonyne look verdict,
supersedes/superseded-by.

---

## 6. Git LFS — pros, cons, decision

### 6.1 How it works (sourced)

[Sourced] Git LFS replaces large files in Git with text pointer files;
actual content stored on LFS server, downloaded on checkout/pull.
Godot docs recommend setting LFS up before committing large assets;
retrofitting means migration or fresh repo. GitHub Free/Pro LFS
per-file limit is 2 GB (Team 4 GB, Enterprise 5 GB) with storage/
bandwidth quotas (Free 10 GiB each in cited summaries — re-verify
current GitHub docs before planning). Collaborators without LFS
installed get pointer files, not assets.

Sources: Godot VCS docs; GitHub About Git LFS (§15).

### 6.2 Pros

- Repo clone/history stays light; pointers diff as text.
- Large textures/audio/meshes versioned with code revision.
- Selective fetch possible (partial clone / LFS fetch filters).
- Standard tooling; Godot docs provide `.gitattributes` patterns.

### 6.3 Cons / risks for Eclipsia

- **Mirror friction:** GitHub mirror now needs LFS push too; quota/
  bandwidth counts; every mirror download by others counts.
- **Local-first mismatch:** LFS content lives on server; local-only
  LFS (no remote) gives little benefit and adds pointer risk.
- **Pointer trap:** backup/mirror/restore that copies Git without LFS
  objects looks complete but assets are pointers. Restore drill must
  open assets, not just clone.
- **Quota/spend:** exceeding free quota without payment can disable
  LFS downloads/pushes until reset [Sourced summaries §15]; paying
  is spend — Neonyne gate.
- **No merge help:** LFS does not make `.blend` mergeable; locking
  (LFS file locking) helps only if everyone uses it.
- **Migration pain:** converting history rewrites commits/hashes;
  conflicts with never-force-push and milestone tags.
- **Public mirror exposure:** LFS assets on public repo are downloadable;
  canon/source-art must not ride along by accident.

### 6.4 Decision framework

Git LFS 3.8.1 is **INSTALLED** locally (BOUNDARIES Tool Status) —
installed ≠ adopted for this repo. Adopt LFS only if all true:

- [ ] Measured size/clone pain, not anticipated fear.
- [ ] Mirror plan includes LFS quota, cost (free), and approval.
- [ ] Every agent/toolchain has LFS installed + verified checkout.
- [ ] Backup includes LFS objects; restore drill opens binary assets.
- [ ] `.gitattributes` committed before first LFS asset commit.
- [ ] Neonyne approves host/quota/spend implications. [Gate]

Otherwise [Eclipsia proposal default]: plain Git for final game assets
under threshold + separate source-art store with manifest/hashes +
3-2-1 backup. Revisit at each milestone with repo-size evidence.

### 6.5 If LFS adopted — starter patterns

```gitattributes
*.png filter=lfs diff=lfs merge=lfs -text
*.ogg filter=lfs diff=lfs merge=lfs -text
*.wav filter=lfs diff=lfs merge=lfs -text
*.glb filter=lfs diff=lfs merge=lfs -text
*.blend filter=lfs diff=lfs merge=lfs -text
```

Do not LFS-track small text-like assets (SVG, `.tres`) without reason.
Test: fresh clone + `git lfs pull` + open project + build headless.

---

## 7. Branching for agent studio

### 7.1 Model (proposal): trunk + short-lived ticket branches

[Sourced context] Trunk-based development: integrate small changes
frequently to one shared trunk/main; if branches used, keep them
short-lived (a day or two) to minimise divergence/conflicts [§15].

[Proposal] Adapted for local-first agent studio (no routine
GitHub PRs):

- `main` = integrated, buildable, local authoritative trunk.
- Ticket branch: `ticket/<id>-<slug>` e.g. `ticket/ch1-shrine-lighting`.
- Experiment: `exp/<slug>`; never merge wholesale without review;
  delete after decision (verified, reported).
- Milestone tag: `milestone/<name>` or `v0.x-ch1-<date>` on main.
- Release/hotfix branch only when a tester build needs fixes while
  main moves on: `release/<version>`, short-lived, merged back.

No GitFlow develop/release/hotfix long-lived branch zoo. One chapter
at a time; Chapter 2 parallel only by Neonyne direction, on clearly
disjoint scope, integrated deliberately.

### 7.2 Parallel agent rules

1. Coordinator assigns disjoint file scopes per ticket. Two agents
   never edit same scene/binary/canon file concurrently.
2. Branch from current main; rebase/merge main frequently (daily
   for multi-day ticket) — local operation, no GitHub involved.
3. Binary asset = single owner lock in ticket; others wait or work
   on copy clearly named as candidate, integrated by owner.
4. Scene (`.tscn`) conflicts: prefer splitting scenes (per-area,
   per-character) so agents touch different files. Text merge of
   scenes still needs editor open + visual capture verification.
5. Integrator merges to main after independent review/QC evidence.
   Maker does not merge own work as final without review.
6. Delete merged ticket branches (local) after verification; keep
   commit history, not branch clutter. Report deletions in digest.
7. Long branch (> few days or > agreed commits) = escalate: split,
   integrate partial behind flag, or accept conflict risk explicitly.

### 7.3 Merge checklist

- [ ] Ticket scope respected; no stray files, secrets, candidates.
- [ ] Headless import/build/test evidence attached (PASS/FAIL).
- [ ] Visual change: real Blazium-renderer capture inspected internally.
- [ ] Asset manifest/hashes/licences updated.
- [ ] Canon/docs updated if decision changed; conflicts resolved by
      authority (canon `story/gdd-canon.md` etc.), not by merge order.
- [ ] Commit messages follow §8; no force-push, no history rewrite.

---

## 8. Commit hygiene

### 8.1 Format (proposal)

```
<type>(<scope>): <imperative summary ≤72 chars>

Why: <one-two lines, ticket/decision link>
Evidence: <test/capture/QC result PASS/FAIL/NOT RUN>
Assets: <manifest/hash change if binary>
```

Types: `feat fix art level story docs chore test perf refactor revert`.
Scope: `ch1 combat elyra ui audio build canon workflow`.

Examples:
- `fix(ch1): prevent shrine soft-lock after dialogue`
- `art(props): add Briarford well final candidate, QC pending`
- `docs(canon): record identity decision, supersedes §X note`

### 8.2 Rules

- One logical change per commit; art + code + canon in one commit
  only if inseparable, explained in body.
- Commit working states; WIP commits stay on ticket branch, squashed/
  cleaned before merge if noise — local history cleanup before merge
  only, never rewrite main/mirrored history.
- No `update`, `fix stuff`, `final`, `asdf` messages.
- Reference ticket/decision; do not paste secrets, tester personal
  data, or private feedback into commit messages.
- Generated files: commit only if build input; note generator+version.
- Large binary commit: state size, source, licence, QC status.
- Revert with `git revert` (new commit) on main; never reset/force
  shared history to hide mistake. Report incident honestly.

### 8.3 Pre-commit checks (local, free)

- `git status` + `git diff --stat` reviewed by maker.
- Secret scan local with **gitleaks 8.30.1 (INSTALLED, BOUNDARIES)**
  redacted — especially before mirror.
- Large-file check: any new file >10 MB explained; >50 MB blocked
  pending LFS/store decision.
- `.gitignore` respected: no `.godot/`, builds, keystores staged.
- Headless project import/test for code/scene changes.

---

## 9. Naming: assets, files, versions

### 9.1 Asset naming (proposal)

```
<category>_<subject>_<variant>_<state>.<ext>
chr_elyra_hood-off_idle.png
prop_briarford_well_day.png
prop_briarford_well_normal.png
env_briarford_cottage_wall-a.glb
aud_briarford_market_loop.ogg
ui_icon_dual-dagger.png
```

Rules:

- Lowercase, hyphen/underscore only, no spaces, no `final/new/real/v2`
  in filename — version in Git/manifest, not name. Exception: explicit
  variant that coexists in game (`wall-a`, `wall-b`).
- Stable names: rename breaks scene references; rename via editor/
  scripted reference update + test, own commit.
- Match manifest ID to filename; hash in manifest, not filename
  (hash in name churns references). Build artifacts exception §9.3.
- Source and exported share stem: `prop_well.blend` → `prop_well.glb`
  → textures `prop_well_albedo.png`.
- No personal/tester names in asset paths.

### 9.2 Folder rules

By function/area, not by agent or date. `assets/props/briarford/`
beats `assets/agent7/march/`. Date folders only in backup/archive
vault, labelled, retention-defined.

### 9.3 Build / milestone naming

```
eclipsia-<version>-<chapter>-<yyyymmdd>-<short-hash>.apk
eclipsia-0.3.0-ch1-20261227-a1b2c3d.apk  (+ .sha256 sidecar)
```

Version scheme open decision (§14): semver-like `0.x` pre-release
recommended. Every tester/milestone build maps to commit + tag +
patch notes (35 release) + hash. Unknown-build feedback is weak evidence.

---

## 10. Backup 3-2-1 (+ offline, tested)

### 10.1 Sourced rule

[Sourced] CISA 3-2-1: 3 copies of important files, 2 different
storage media types, 1 copy off-site; choose automatic/regular
solution; test restore fully and partially, able to roll back at
least seven days. Ransomware guidance adds offline/encrypted backups
and regular integrity testing [§15].

### 10.2 What to back up (inventory)

| Data | Examples | Loss impact |
|---|---|---|
| Game repo (full history) | `.git` + working tree + LFS objects if any | Project loss |
| Source art | `.blend`, layered, DAW, prompts/provenance | Cannot revise assets |
| Canon/docs/playbooks | gdd-canon, handoff docs, workflows | Story/decision loss |
| Signing/secrets vault | Keystore + alias/passwords (encrypted; 38 owns policy) | Cannot update app |
| Milestone builds | APK/AAB + hash + patch notes + tag | Cannot reproduce test |
| Tester/community records | Triage decisions, mod log (minimised) | Decision/trust loss |
| Toolchain record | Blazium version, export templates, SDK versions | Cannot rebuild same |
| Licence records | CC0/third-party provenance | Legal/asset risk |

Exclude regenerable cache (`.godot/`) from backup scope; include
export credentials only inside encrypted secrets vault, never plain.

### 10.3 Eclipsia 3-2-1 layout (proposal)

- **Copy 1 (live):** local VM/project checkout (authoritative).
- **Copy 2 (different medium, local/offline):** encrypted snapshot
  archive on separate storage, rotated, at least one offline/
  disconnected copy. Free tools only; encryption key in vault (38-security-privacy).
- **Copy 3 (off-site):** milestone GitHub mirror (approved, §11)
  **plus/or** encrypted off-site snapshot approved by Neonyne.
  GitHub mirror alone is not full backup: it excludes source store,
  secrets, unmirrored commits, LFS objects if not pushed.

[Proposal] Snapshot cadence: daily incremental during active
studio cycles if tooling allows without network services; full snapshot
at each milestone and before risky operations (mass delete, migration,
engine upgrade). Retention: daily 7, weekly 4, milestone permanent
until Neonyne decision. Adjust to storage reality; record actuals,
do not claim cadence not achieved (NOT RUN/BLOCKED honesty).

### 10.4 Backup integrity

- SHA-256 manifest per snapshot; verify after write.
- Encryption at rest for off-site/offline copies; key separate from data.
- Snapshot naming: `eclipsia-backup-<yyyymmdd-hhmm>-<commit>-<hash>.tar.zst`
  (format open decision; must be restorable with free tools).
- Log: date, commit, size, hash, location, verified Y/N, owner.
- Failed backup = FAIL in digest, not silent retry forever.

---

## 11. Restore drills

### 11.1 Cadence & scope

[Proposal] Monthly drill + before/after milestone mirror +
after backup tool/format change. Rotate: full restore, partial
(single asset/canon file), old-milestone restore.

### 11.2 Drill workflow

1. Pick snapshot/mirror tag; record expected commit/hash/manifest.
2. Restore to isolated folder/VM path — never overwrite live tree.
3. Verify hashes; if LFS, `git lfs pull` and open binary assets
   (pointer files = FAIL).
4. Open project headless in Blazium 0.9.149; import; run tests.
5. Build debug APK/AAB if drill scope includes build; compare
   version/hash expectations (byte-identical may not hold; explain).
6. Open sample `.blend`/texture/audio source; check paths/licences.
7. Time the restore (RTO) and data age (RPO); record both.
8. Independent QC verdict PASS/FAIL; maker of backup does not
   solely verify own drill.
9. Delete drill copy hash/reference-verified, reported; or keep
   labelled if it becomes new live copy by decision.

### 11.3 Failure handling

Restore FAIL = backup system FAIL until fixed and re-drilled.
Escalate in digest with blocker; do not mirror/delete source material
relying on failed backup. Common causes: missing LFS objects,
missing `.import`, keystore password absent, toolchain version drift,
snapshot encrypted with lost key, canon outside backup scope.

---

## 12. Milestone mirror to GitHub (approval-gated)

### 12.1 When

Only at completed major milestone (e.g. Chapter 1 gate, major system
complete), coordinator-validated. Not daily, not hourly, not routine.
Each mirror is a publish/send action.

### 12.2 Pre-mirror checklist

- [ ] Milestone definition met; independent QC evidence recorded.
- [ ] Main buildable; tests PASS or FAIL/NOT RUN honestly listed.
- [ ] Secret scan (redacted gitleaks 8.30.1, installed)
      clean; keystore/credentials absent from history to be pushed.
- [ ] Large-file audit: no file >100 MiB normal Git; LFS plan/quota
      confirmed if LFS used; repo size recorded.
- [ ] Canon/source exposure review: public repo? What story/source
      art becomes public by mirroring? Neonyne explicitly accepts.
- [ ] Licence/provenance files included; third-party notices present.
- [ ] Tag created locally: `milestone/<name>`; changelog/patch notes.
- [ ] Backup snapshot taken + hash verified before mirror.
- [ ] **[Gate] Neonyne explicit approval for this push** (+ tag,
      release, APK upload separately approved if any).

### 12.2.1 Asset SHA-256 manifest — text only, zero assets (mr-mak adoption, 2026-12-28)

- **Zero-assets rule:** no 2D/3D asset file is included in any
  commit/push without Neonyne's explicit approval for those assets
  (cf. 74 §0.1 asset-scope conflict). What travels instead is a
  **text manifest**: one sorted line per local asset,
  `<sha256>  <repo-relative path>  <size-bytes>`, at
  `studio/evidence/<milestone-or-push-id>/asset-sha256-manifest.txt`.
  The manifest proves exactly which asset bytes exist locally without
  uploading them; it is text and may be committed/pushed with the
  approved non-asset change.
- **Verify pre-push (every approved push/mirror, incl. 74 §0.1):**
  regenerate or re-check the manifest (`sha256sum -c` against the
  local tree) and audit the staged/push file list for asset files.
  Missing/changed asset, stale manifest, or any unapproved asset in
  the push set = FAIL: stop, do not push, report. Independent QC
  verifies (makers never self-QC, §0.10); result + manifest path go
  in the mirror log (§12.3 step 5). Handoffs reference assets by this
  manifest (39 §7.1), never by embedding them.
- **Portable skills are text, not assets:** extracted skills follow
  `129-studio-knowledge-handoffs-portable-skills.md` (pointer only
  here) and version like docs; the zero-assets rule does not block
  them, and they never carry asset payloads.
- Gate: NOT RUN until a manifest is generated, `sha256sum -c`
  verified, and zero-asset push-set audit recorded for a real push.

### 12.3 Mirror workflow (after approval)

1. Confirm remote is exactly `iNeonyne/Eclipsia`; confirm branch/tag.
2. Push main + milestone tag only (no ticket/experiment branches,
   no force). Push LFS objects if applicable; verify quota.
3. Verify on GitHub: commit hash, tag, file count, LFS pointers
   resolve, README/docs render, no secrets/canon surprises.
4. Release/APK/draft: only if separately approved; upload signed
   artifact + SHA-256; unpublished draft vs public release stated.
5. Record mirror log: date, commit, tag, approver, verification,
   artifact hashes. Report in digest.
6. If push rejected (large file, secret protection, non-fast-forward):
   STOP. Do not force-push, do not rewrite history to force fit.
   Report blocker; Neonyne decides next step.

[Sourced] GitHub push protection blocks supported secrets in public
repos; real exposed secrets must be revoked/rotated and removed from
history [§15] — but history removal on mirrored repo conflicts with
never-force-push and needs Neonyne incident decision (38-security-privacy).

### 12.4 What mirror is not

Not backup of everything, not collaboration remote, not issue tracker
by default, not distribution channel unless Neonyne approves release.
No PR workflow assumed; external PRs, if ever, need policy decision.

---

## 13. QC gates (PASS / FAIL / NOT RUN / BLOCKED)
> Gate status 2026-12-28: NOT RUN until run; owner: 37 (this file); unblock: named evidence in this section (independent code QC; art = Neonyne look verdict).

| Gate | PASS evidence | FAIL | NOT RUN | BLOCKED |
|---|---|---|---|---|
| Repo hygiene | status clean, ignore/attrs correct, no secrets staged | Secret/build/cache committed | Audit not done | Toolchain unclear |
| Branch integration | Review+tests+capture, disjoint scope | Main broken / conflict loss | No integration | Owner lock conflict |
| Large files | Audit < thresholds, LFS decision recorded | >100 MiB normal Git, pointer trap | No audit | Quota/spend decision |
| Backup | Snapshot+hash+log, 3-2-1 locations | Snapshot failed/corrupt | No snapshot taken | Storage/key unavailable |
| Restore drill | Isolated restore, build/open assets, timed | Assets pointers/missing, build fails | Drill not run | No isolated space/tool |
| Milestone mirror | Approval+push+verify log, hashes match | Unapproved/force/wrong remote | No milestone | Awaiting Neonyne go |
| Deletion | Hash/reference verified, reported, canon safe | Unique/canon deleted | Nothing deleted | Ownership unclear |
| Naming/manifest | Manifest matches files/hashes/licences | Orphan/missing/licence-less asset | Manifest not checked | QC status pending |

Never mark backup PASS from snapshot existence alone; restore drill
is separate gate. Never mark mirror PASS from push exit code alone;
verify remote content.

### Risky-operation checklist (mass delete, migration, upgrade)

- [ ] Full snapshot + hash verified; restore point named.
- [ ] Reference search: scenes/scripts/docs pointing at targets.
- [ ] Canon/unique check; Neonyne names canon deletions. [Gate]
- [ ] Dry-run list with hashes/sizes; independent review.
- [ ] Execute in own commit; report deleted list in digest.
- [ ] Post-check: import/build/test/capture PASS or rollback plan.

---

## 14. Anti-patterns

- Daily push to GitHub as "backup"; routine fetch to sync.
- Force-push, reset main, rewrite mirrored history to hide error.
- Committing `.godot/`, APKs, keystores, `.env`, export credentials.
- `final_v2_REAL.blend`, spaces in paths, rename without references.
- Two agents editing same `.blend`/scene; merge by overwrite.
- Long-lived branches per agent/chapter diverging for weeks.
- LFS adopted without quota/backup/restore plan; pointer-only backup.
- Backup on same disk/account only; unencrypted off-site snapshot.
- Deleting candidates/source before QC/hash/reference verification.
- Mirror without secret scan, large-file audit, or Neonyne approval.
- Treating GitHub public mirror as private storage for canon/secrets.
- Commit messages that leak tester data or claim unverified PASS.

---

## 15. Open decisions for Neonyne

1. LFS adopt now, later at threshold, or never (source store instead)?
2. Source-art store location/format; split repo vs folder?
3. Backup destinations (offline medium, off-site service) — free only?
4. Snapshot tool/format/encryption; retention periods; RPO/RTO targets.
5. Version scheme and milestone tag naming.
6. Mirror contents: source art/canon included or excluded? Public risk.
7. Branch naming/ticket ID system; integrator authority.
8. Large-file threshold for blocking commits (10/25/50 MB).
9. Secret-scan cadence (gitleaks 8.30.1 installed; cadence/owner only).
10. Drill cadence owner; isolated restore environment.
11. Whether GitHub issues/PRs ever used, or mirror-only forever.
12. Keystore/secrets vault location (with 38-security-privacy).

Defaults above are proposals; gated actions wait for decisions.

---

## 16. Sources

- Godot docs — Version control systems (.godot/ ignore, LF, LFS setup):
  https://docs.godotengine.org/en/stable/tutorials/best_practices/version_control_systems.html
- GitHub Docs — About Git Large File Storage (pointer files, limits):
  https://docs.github.com/en/enterprise-server@3.21/repositories/working-with-files/managing-large-files/about-git-large-file-storage
- CISA — Back Up Government Data (3-2-1, test restore, 7-day rollback):
  https://www.cisa.gov/back-government-data
- GitHub Blog — Keeping secrets out of public repositories
  (push protection; revoke exposed secrets):
  https://blog.github.com/news-insights/product-news/keeping-secrets-out-of-public-repositories/
- GitHub Docs — Working with push protection from command line:
  https://docs.github.com/en/enterprise-server@3.12/code-security/secret-scanning/working-with-secret-scanning-and-push-protection/working-with-push-protection-from-the-command-line
- Graphite — Trunk-based development workflow (short-lived branches;
  secondary source, practice summary):
  https://graphite.com/guides/trunk-based-development-workflow

GitHub file-size/LFS quota figures in §5–6 summarise GitHub docs as
reported in search results (50 MiB warning, 100 MiB block, Free LFS
2 GB/file, 10 GiB storage/bandwidth). Re-verify on current GitHub
Docs before mirror/LFS decision; do not spend on quota without go.
All other workflow detail is [Proposal].
