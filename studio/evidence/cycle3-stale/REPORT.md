# Cycle 3 stale-info audit — duplicate / orphan / reference scan (read-only)

Date: 2026-12-30 ~00:15 Asia/Damascus. Scope: `studio/` tree only.
Authority: latest user rulings > `studio/HANDOFF-NEW-MUSE.md` >
`studio/WORKFLOW-2026-12-29.md` > `studio/CURRENT.md` truth block
(2026-12-30 00:09, added by a parallel stale-fix lane during this scan).
**No deletions, no edits outside this evidence folder.** Raw data: `scan.json`.
Git: `main...origin/main [ahead 2]`, 27 dirty/untracked entries at scan time
(mostly the parallel banner fixes + untracked `stale-info-audit` copies).

## Counts

- Scanned: **40,750 files / 1,743 dirs / 2.45 GB** in `studio/`.
  - `evidence/` = 40,366 files / 2.42 GB (99% of size); top-level docs 35;
    `skills/` 167; `p0/` 96; `fullparallel/` 60; `handoffs/` 11.
  - By type: 38,540 PNG, 490 txt, 482 log, 414 md, 354 gif, 174 json.
  - Git-tracked: 40,316 studio files, of which **39,934 are evidence** —
    evidence PNGs are in git history, not just on disk.
- Duplicate (exact SHA-256): **2,588 groups, 16,107 files, 166.7 MB wasted**.
- Orphan: 2 top-level docs unreferenced; 49 evidence subdirs unmentioned
  by name in any studio markdown; 7 empty files; 2 empty dirs.
- References (top-level + handoffs docs, 1,139 unique refs checked):
  395 resolve as written, **700 resolve only by basename elsewhere**
  (ambiguous shorthand), **44 truly missing** (~25 unique targets).
- Mirrors: `studio/skills/` vs `~/workspace/custom-skills/` — 76 skills in
  both, **all 76 SKILL.md byte-identical**, but **65/76 differ as folders**
  (repo mirror lacks `references/`, `SPEC.md`, assets present in custom).
- Classification: current = authority docs + bannered truth blocks;
  history = ~40.4k evidence files + dated decision packs (true then,
  keep, label); superseded = Unity/HD-2D/3D-era docs (most now bannered);
  duplicate = above; orphan = above; stale-claim = 8 unbannered top docs
  + broken/ambiguous refs; unknown = 49 unmentioned evidence dirs
  (recent, may be cited in chat/wildcards — verify before any action).

## Top findings / actions owed (priority order)

1. **Stale-claim, unbannered top docs (8):** `01-ORG-AND-LEADS.md`,
   `02-OPERATING-LOOP.md`, `04-GATES-AND-QC.md`, `05-TICKET-SYSTEM.md`,
   `07-BEHAVIOUR-TOUCH-MAP.md`, `DECISION-PACK-CYCLE17/19-2026-12-28.md`,
   `LEDGER.md` have no history/truth banner in their first 2.5 KB, unlike
   the other 26 top docs (bannered 2026-12-30). Action: add superseded/
   truth-pointer banner (LEDGER: live-history pointer, do not rewrite).
2. **Broken references (44):** e.g. `studio/CLAIM-BOARD.md` ×2 (real file
   is `TWO-MUSE-CLAIM-BOARD.md`), `state.json` ×3, `unity/Assets/Scripts/…`
   ×6 (Unity stopped — superseded), `workflows/roles/` ×2,
   `studio/tickets/generated/`, `tools/rust/`, `tools/hd2d/`,
   `studio/evidence/artist-cycle21/` + `qc-cycle21/` (never existed).
   Action: fix or banner as history; do not recreate dead paths.
3. **Ambiguous references (700):** mostly bare playbook names
   (`workflows/BOUNDARIES.md` ×7, `ROUTER.md` ×5, numbered playbooks)
   that now live under `archive/playbooks-2026-12-29/workflows/`.
   Action: one pointer note per doc (already in CURRENT) or rewrite to
   archive paths in authority docs only; history docs keep as-is.
4. **Skills mirror incomplete (65/76):** repo `studio/skills/` carries
   SKILL.md (+licence) only; references/SPEC/assets exist only in
   custom-skills. A new Muse cloning the repo gets thinner skills than
   this machine runs. Action: decide + label — sync full folders, or
   state "SKILL.md-only mirror" in `studio/skills/README.md`.
   `stale-info-audit` itself is untracked in 3 copies
   (`.agents/skills/`, `.claude/skills/`, `studio/skills/`).
5. **Evidence bloat / upload risk:** 4 APKs ≈ 478 MB on disk (gitignored,
   untracked — good), Unity plugin `.tgz` cache ≈ 245 MB (**10 apk/tgz
   tracked**, incl. 133 MB addressables tgz, untracked copy also present),
   largest tracked-era logs 13.8 MB. With hourly GitHub upload cadence,
   tracked evidence dominates push size. Action (user approval needed):
   gitignore + untrack `*.tgz` cache, archive old-cycle evidence packs
   out of the hourly push path; never delete art/history silently.
6. **Duplicates are mostly intentional history:** biggest groups are
   identical Elyra layer frames (4,582 × 6.9 KB + 4,524 × 1.8 KB =
   39 MB — same core layer across frames/directions, by construction)
   and ef9 NPC sheets copied across `ef9-lookpack-cycle9` /
   `ef9-recapture-cycle10` / `ef9-cycle16` / `town-cycle20`
   (each sheet 3–4 copies, ~1 MB each). Class: duplicate+history.
   Action: none without user call; if trimming, keep earliest + latest
   cycle copy and manifest the rest.
7. **Orphans:** `studio/GLB-CATALOG.md` (new 2026-12-29, bannered, but
   referenced by no other doc — link from MODEL-REGISTRY/HANDOFF or it
   will be missed); `studio/WORKSPACE-OPTIMIZATION-2026-12-27.md`
   (bannered history, unreferenced — archive candidate);
   `studio/manifests/assets.jsonl` is **0 bytes** (empty manifest beside
   219 KB `glb-catalog.csv` — stale or never populated);
   49 evidence dirs unmentioned (incl. `resume-cycle1-lane*` cited only
   as wildcard, `cycle2-laneE`, `cycle2-qc`, recent 2026-12-29 packs).
   Action: add an evidence index/manifest; confirm purpose before archive.
8. **Superseded handoffs unbannered:** `handoffs/2026-12-29-m2-unity-*.md`
   (3 files) + `2026-12-29-unity-workflow-m2-update.md` order Unity work
   that the user stopped 2026-12-29. Action: history banner so M2/a new
   Muse does not re-run them.
9. **Junk candidates (verify, then approval):** 4 `__pycache__/*.pyc`,
   3 `.bak` (`fullparallel/cycle4/npc01/*.gd.bak`,
   `evidence/arena-updater-2026-12-29/.export_presets.bak`),
   6 empty evidence logs/txt, empty dirs
   `evidence/unity-free-assets-2026-12-29/packages` (+ in-flight
   `cycle3-laneA`). Small, but deletion still needs the standing approval.
10. **Authority agreement now good at the top:** HANDOFF + WORKFLOW +
    CURRENT truth block agree (2D high top-down, Cainos anchor, Blazium,
    Unity stopped, A-114, Gate 1A 0/18, 3h report / 1h upload). Older
    Unity/HD-2D/3D blocks remain below banners as history — correct
    handling; risk is only agents reading past the banner.

## Axes

- Authority agreement: **PASS** (top docs; history below banners labelled)
- References: **FAIL** (44 missing + 700 ambiguous in authority/handoffs)
- Duplicates: **FAIL** by count (2,588 groups) but mostly intentional
  history/layers — no action without user call
- Orphans: **FAIL** (2 docs, 49 evidence dirs, 1 empty manifest unindexed)
- Mirrors synced: **FAIL** (SKILL.md yes 76/76; full folders 11/76)
- Deletions performed: **none** (read-only per task + skill guardrail)
- NOT RUN: content-level claim check of all 414 md (keyword/banner scan
  only); art/asset duplicate judgement beyond exact hash; anything
  outside `studio/` (art/, game/, archive/ internals).

Next audit trigger: next 3h report / before next GitHub upload, after
banner + reference fixes land.
