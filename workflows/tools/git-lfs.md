# Playbook: Git LFS — honest current state (2026-12-28), adoption rules

> **Installed locally (2026-12-28), machine-local** (outside this repo; paths below are this machine's, not repo paths). Direction: HD-2D detailed 2D cast 256x384, 8-dir guaranteed/16 stretch, mobile-only Android, Blazium 0.9.149.

> Context: Eclipsia (3D isometric, pixel-texture, mobile-only Android,
> Blazium/Godot + Blender sources, agents headless). Local-first; GitHub
> `iNeonyne/Eclipsia` is a public milestone mirror, pushes only with
> explicit Neonyne approval. **This playbook does not adopt LFS** — it is
> the decision procedure. Strategy home: playbook
> `workflows/37-version-control-backup.md` (§6 LFS decision,
> §6.5 starter patterns, locking §7); this file is the per-tool companion.

## Version / path / licence

| Item | Value |
|---|---|
| Git LFS | **3.8.1** (`git-lfs/3.8.1 (GitHub; linux amd64; go 1.27.3)`, verified), MIT |
| Binary | `~/workspace/tools/git-lfs` (machine-local, outside this repo; Git LFS **3.8.1**) — use via `PATH=~/workspace/tools:$PATH git lfs …` |
| State today (2026-12-28) | Root `.gitattributes` **does** cover `*.glb`, `*.blend`, `*.fbx` (`filter=lfs diff=lfs merge=lfs -text`), **but** the main GLB/BLEND files already in the repo are plain Git blobs with **~0 LFS objects**, and PNGs (~1.73 GB) are **not** LFS-tracked. So LFS is configured on paper, not actually carrying the assets. **No asset migration** is performed or implied by this file; any migration needs explicit user approval. |

How it works: tracked files become small text pointer files in Git; real
content lives on an LFS server (or local `.git/lfs` cache), fetched on
checkout/pull via clean/smudge filters. `.gitattributes` patterns decide
what is tracked — there is no track-by-size.

## Eclipsia use (if/when adopted)

- Large, frequently-revised binaries that must be in the repo to build:
  `.blend` sources, final `.glb` meshes, texture atlases/normal/emissive
  maps, `.ogg`/`.wav` audio — per playbook 37's asset table (small pixel
  PNGs stay in plain Git while the repo is small).
- **File locking** for unmergeable binaries (`.blend`, hero textures):
  one owner at a time, complementing playbook 37 §7's ticket lock with a
  server-enforced lock.
- Keeping clone/mirror size sane as Chapter 1 art lands, with selective
  fetch for agents that only need code.

## When NOT to adopt / use

- **Not yet, by default.** Local-only LFS (no remote) gives little benefit
  and adds pointer risk: a backup/mirror that copies Git without LFS
  objects silently loses the actual assets (playbook 37 §6).
- Not for small text-like assets (SVG, `.tres`, `.tscn`, GDScript, `.ink`)
  — LFS kills diff/merge for no gain.
- Not as a dumping ground: build outputs, APKs/AABs, caches and
  regenerable bakes don't belong in Git *or* LFS.
- Not to exceed quotas on hope: GitHub LFS storage/bandwidth is separately
  metered (free tier is small; verify current quota in official docs
  before adopting). Public repo = LFS assets are publicly downloadable.
- Never `git lfs migrate import` (history rewrite) casually: it rewrites
  every hash and normally needs force-push — **force-push is banned** for
  Eclipsia; migration needs its own Neonyne-approved plan (likely fresh
  mirror repo, not rewritten history).

## Adoption decision (all must be true — playbook 37 §6.4)

- [ ] A real trigger hit: repo/clone size or a file >50 MB (GitHub warns
      >50 MiB, blocks >100 MiB in plain Git) — not vibes.
- [ ] Mirror plan includes LFS: quota checked, cost = free, Neonyne go.
- [ ] Every agent/toolchain has git-lfs 3.8.1 on PATH + verified checkout.
- [ ] Backup includes LFS objects; restore drill opens binary assets.
- [ ] `.gitattributes` committed **before** the first LFS asset commit.
- [ ] gitleaks gate updated (pointer files scan clean; LFS content is
      still public on the mirror — see `gitleaks.md`).

If any box is unchecked: stay on plain Git + size discipline
(>10 MB new file explained, >50 MB blocked pending decision — 37 §12).

## Step workflow (adoption ticket only)

1. Record decision + patterns in repo docs and playbook 37; get Neonyne go
   (mirror/quota/public-exposure implications named).
2. `git lfs install` (per-user filters; `--local` for repo-only), commit
   `.gitattributes` with agreed patterns (starter set in 37 §6.5, scoped
   by path where possible, e.g. `assets/**` over bare `*.bin`).
3. Add a test binary, commit, verify pointer in Git + object in
   `.git/lfs`; fresh-clone test: clone → `git lfs pull` → open project →
   headless Blazium import/build.
4. Only then move real assets in (new commits; no history rewrite).
5. First mirror push follows the full gate: gitleaks → explicit approval →
   push (Git + LFS objects) → verify hashes/file count/LFS pointers on
   GitHub → quota check.

## Exact agent commands

```bash
export PATH=$HOME/workspace/tools:$PATH  # machine-local git-lfs 3.8.1
git lfs version                       # expect 3.8.1

# --- inspection (safe any time, read-only) ---
git lfs ls-files                      # tracked LFS files in HEAD (empty if not adopted)
git lfs status                        # pending LFS changes
git lfs env | head -20                # endpoint/config sanity
git check-attr filter -- path/to/file.blend   # is this path LFS-tracked?

# --- adoption (ticket + approval only) ---
git lfs install                       # or: git lfs install --local
git lfs track "*.blend" "*.glb"       # writes .gitattributes — quote patterns!
git lfs track "assets/textures/**"    # path-scoped beats extension-wide
git add .gitattributes && git commit -m "chore: adopt Git LFS for binary assets"
git lfs ls-files --size               # verify after adding assets

# --- fetch / checkout discipline ---
GIT_LFS_SKIP_SMUDGE=1 git clone <url> # pointers only (code-only agent)
git lfs pull                          # materialise LFS files in worktree
git lfs fetch --include="assets/**" --exclude=""   # selective fetch
git lfs prune --dry-run               # see what local cache cleanup would drop

# --- locking (needs LFS server + lockable attribute) ---
# .gitattributes:  *.blend filter=lfs diff=lfs merge=lfs -text lockable
git lfs locks                         # who holds what
git lfs lock assets/elyra/elyra.blend
git lfs unlock assets/elyra/elyra.blend
# unlock --force is for breaking a stale lock: ticket + owner notified, never routine

# --- migration analysis (read-only; import = history rewrite, gated) ---
git lfs migrate info --everything --above=10MB
```

## Binary locking (cross-link playbook 37)

Playbook 37 §7 is the policy: **one owner per binary at a time, announced
in the ticket**; others wait or work elsewhere. LFS locking is the
enforcement layer *if* LFS is adopted and a server exists: mark patterns
`lockable` (checked out read-only until locked), `git lfs lock` before
editing, unlock on commit/hand-off. Until adoption, the ticket lock is
the only lock — agents must check the ticket/board before touching a
`.blend`/hero asset another agent owns. LFS never makes binaries
mergeable; it only prevents simultaneous edits.

## Gotchas

- Pointer trap: worktree full of tiny text files = LFS not installed or
  smudge skipped; fix is `git lfs install && git lfs pull`, not editing
  pointers. Never commit a pointer as if it were the asset.
- `.gitattributes` not committed = tracking diverges per machine; some
  agents commit real binaries, others pointers. Commit it first, always.
- Quota/bandwidth: every clone/CI fetch of LFS objects counts; when the
  free quota is exhausted, LFS downloads/pushes stop until reset.
  Selective fetch + skip-smudge for code-only agents.
- Public mirror exposure: LFS objects on `iNeonyne/Eclipsia` are public
  downloads. Source `.blend` files in LFS = public source. Decide per
  asset class before tracking.
- Rename/extension change can drop a file out of tracking patterns;
  re-check with `git check-attr` after asset moves.
- `git lfs migrate import` rewrites history (hashes change, force-push
  implied) — banned route without a dedicated approved plan.
- Locking needs server support + auth; local-only repos can't lock.
  Stale locks block everyone — unlock in the same ticket that took it.

## QC checklist

- [ ] PASS/FAIL/NOT RUN — adoption trigger + all §6.4 boxes evidenced (or NOT RUN: not adopted)
- [ ] PASS/FAIL/NOT RUN — `git lfs version` 3.8.1 on every agent PATH
- [ ] PASS/FAIL/NOT RUN — `.gitattributes` committed before first LFS asset
- [ ] PASS/FAIL/NOT RUN — fresh clone + `git lfs pull` + Blazium headless import/build
- [ ] PASS/FAIL/NOT RUN — backup/restore drill includes LFS objects, assets open
- [ ] PASS/FAIL/NOT RUN — quota headroom checked; public-exposure decision recorded
- [ ] PASS/FAIL/NOT RUN — locking: lockable patterns + ticket lock agree (37 §7)
- [ ] PASS/FAIL/NOT RUN — gitleaks clean + explicit approval before any LFS push

## Verdict

**INSTALLED (machine-local, 3.8.1), `.gitattributes` covers glb/blend/fbx,
but ~0 LFS objects — main GLB/BLEND are plain blobs and PNGs (~1.73 GB)
are not LFS-tracked. No migration without explicit user approval.**
Locking policy lives in 37 §7 either way.

## Sources

- Local: machine-local `~/workspace/tools/git-lfs` (3.8.1); root `.gitattributes` in this repo.
- Playbook 37: `workflows/37-version-control-backup.md` (§6–§7, §12).
- Git LFS: https://git-lfs.com — docs/man pages in https://github.com/git-lfs/git-lfs
- GitHub LFS quotas/limits: https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-git-large-file-storage
