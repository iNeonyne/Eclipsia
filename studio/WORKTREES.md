# Worktrees for parallel WRITE lanes (owner-adopted 2026-12-30, item 9)

Parallelise evidence, serialise taste — and serialise merges. Git
worktrees give each parallel WRITE lane its own checkout so lanes stop
clobbering each other's working tree, `.godot/` import cache, and
half-finished edits. This is a code/pipeline tool, not a licence to
spawn more lanes: max 5 critical lanes per Muse and the anti-sprawl
rule still win. If lanes don't need to write at the same time, they
don't need worktrees.

## Rule

- **Cap 3–4 concurrent WRITE worktrees** (plus the main checkout, which
  stays the integrator's). More than that and merge/integration cost
  eats the parallelism. READ/research/QC lanes share the main checkout
  read-only — no worktree.
- **Disjoint scopes, claimed in the brief.** Each lane brief names its
  files/dirs in and out (stage-brief contract, `studio/WORKFLOW-ADAPTS.md`
  §1). Two worktrees writing the same file = brief bug; stop and
  re-scope, don't merge-conflict your way out.
- **Frozen contracts before branching.** Interfaces other lanes build
  against (scene/node contracts, signal names, save format, asset
  naming/atlas rects, TRUTH locks) are frozen in the brief before
  worktrees split. A lane that needs a contract change reports it as a
  blocker to the coordinator — it does not quietly change the contract
  in its branch.
- **One branch per lane**, named `lane/<stage>-<slug>` (e.g.
  `lane/stageb-ci`). No lane commits to `main` directly from a worktree.
- **Sequential merge by the integrator** (Mue1): one lane at a time,
  re-run the acceptance check (import + zero-test guard / proof) on the
  merged result before merging the next. Maker ≠ QC still applies —
  independent QC reviews the branch diff/evidence before merge.
- **Cleanup same day:** after merge (or rejection), remove the worktree
  and branch. Stale worktrees are sprawl; `git worktree list` should
  show only live lanes. Rejected work that differs is kept as a variant
  per studio rule — archive the patch/branch name in the lane report
  before deleting, never silently drop differing work.

## Commands

```bash
cd ~/workspace/Eclipsia
git worktree add ../Eclipsia-wt-<slug> -b lane/<stage>-<slug>
# lane works only inside ../Eclipsia-wt-<slug>, only its claimed scope
git -C ../Eclipsia-wt-<slug> status --short   # scope check before report
# integrator, sequential:
git merge --no-ff lane/<stage>-<slug>         # then re-run acceptance
git worktree remove ../Eclipsia-wt-<slug>
git branch -d lane/<stage>-<slug>
git worktree prune                            # after any manual delete
```

Worktrees live **outside** the repo (`../Eclipsia-wt-*`), never nested
inside it (nested checkouts break hourly-upload manifests and Godot
import scans).

## Eclipsia-specific cautions

- **`.godot/` is per-worktree** — each lane pays its own first import.
  Budget it; don't copy `.godot/` between worktrees (stale class cache
  causes phantom parse errors — import fresh).
- **GLBs / big binaries are local, LFS exceeded.** Worktrees share the
  same `.git` object store; committing large candidate GLBs from any
  worktree still bloats the repo. GLB packs stay local/gitignored until
  QC-pass, per standing rule — worktrees don't change that.
- **`.github/workflows/` is local-only** (workflow-scope token blocker,
  `studio/CI-BLAZIUM.md`). No lane edits it in any worktree; workflow
  copies go in `studio/github-workflows/`.
- **Hourly lean upload runs from the main checkout only**, integrator
  owned. Lane branches are not uploaded; merged `main` is.
- Secrets/keystores/raw store art: never in any worktree commit, same
  as main.

## When NOT to use worktrees

- **Art / GLB pack lanes** (Mue2 environment, Elyra/cast models):
  binary assets don't merge; parallel art lanes already write disjoint
  candidate packs and are judged by QC + owner verdict, not merged.
  Worktrees add import/cache cost and zero merge benefit.
- Single-lane or sequential work — just use the main checkout.
- Read-only research/QC/audit lanes — no writes, no worktree.
- Anything touching frozen contracts, TRUTH, or shared scenes
  (`game3d/scenes/main.tscn`) from two sides — serialise it through
  the integrator instead; that's a taste/contract decision, not a
  parallelism opportunity.
- When the lane's acceptance check can't run standalone in the
  worktree (needs another lane's unmerged output) — the scopes aren't
  actually disjoint; re-brief.
