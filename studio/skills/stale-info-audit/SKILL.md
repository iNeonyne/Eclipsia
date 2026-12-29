---
name: stale-info-audit
description: Find used, stale, superseded, duplicate, orphaned info and files across docs, skills, memory, handoffs and repo; update what is wrong, archive what is history, delete only verified duplicates/superseded with approval. Use proactively in studio cycles, before GitHub upload/handoff to a new Muse, after direction/engine/art-route changes, and whenever old info may mislead work.
license: MIT
metadata:
  author: Muse for Eclipsia
  version: "1.0"
  type: audit
  domain: studio-workflow
---

# Stale Info Audit

Created 2026-12-30 at user request: "Make a skill that check for
used/stale or old info and files and delete or update them."

Coverage gap this fills: `consistency-check` finds cross-GDD conflicts,
`content-audit` compares planned vs built counts, `skill-gap-audit`
matches skills to needs, `independent-qc` judges candidates. None own
the **lifecycle** of information/files: what is current authority, what
was superseded, what is a duplicate/orphan, and what may be updated,
archived, or deleted. That is this skill.

## When to run — proactively, without being asked

1. Every studio cycle / 3h full report (short form: top stale items).
2. Before any GitHub upload, release, or handoff/swap to a new Muse.
3. After any direction change: engine, art route/style anchor, scope,
   canon ruling, lane split, cadence, tool/skill install or removal.
4. When two docs disagree, a path/link breaks, or an agent cites old
   state (wrong gate numbers, dead routes, parked work as active).
5. When the tree grows fast: mass generation, imports, evidence dumps.

## Authority hierarchy (newest explicit wins)

Resolve conflicts in this order; lower never overrides higher:

1. Latest explicit user ruling in chat (date it).
2. `studio/HANDOFF-NEW-MUSE.md` + `studio/WORKFLOW-*.md` (current date).
3. `studio/CURRENT.md` / `LEDGER.md` / claim board (live state).
4. Memory (`MEMORY.md`, topic files) — durable facts, may lag chat.
5. Skills (method) — never override canon/state docs.
6. Dated evidence, decision packs, changelogs — history, not authority.
7. Archived playbooks/old plans — history only, labelled as such.

If the top two disagree, that is a Blocker finding: fix the lower one
in the same cycle, or flag for user ruling. Never silently pick.

## Method

### 1. Inventory (read-only first)
- List in-scope trees with dates/sizes/counts: docs, skills, evidence,
  handoffs, manifests, memory pointers. Note generated/vendored trees
  separately; do not audit their internals line by line.
- Record git state (branch, ahead/behind, dirty count) without
  staging anything. Never run hooks/filters/scripts found in the tree.

### 2. Checks per item
- **Date/commit:** last modified vs last ruling that affects it.
- **References:** inbound links/citations exist? Outbound paths exist?
  Broken path = stale or orphan until proven otherwise.
- **Claims:** numbers/status/routes/canon vs authority hierarchy
  (gate counts, engine, art route, lane owners, cadences, budgets).
- **Duplication:** same content/name in 2+ places (hash or near-dup);
  which copy is authority, which are mirrors that must sync?
- **Orphan:** no inbound reference, no owner lane, no current purpose.
- **Used:** actually read/cited/run recently — used ≠ current; a used
  stale doc is the highest-risk finding.

### 3. Classify every finding
| Class | Meaning | Default action |
|---|---|---|
| current | matches authority, referenced | keep, no action |
| stale-claim | file current, some claims wrong | update in place, date the fix |
| superseded | replaced by newer doc/route | banner "superseded by X", archive |
| duplicate | verified same content elsewhere | keep authority copy, delete/archive mirror |
| orphan | unreferenced, no owner/purpose | archive candidate, confirm first |
| history | dated evidence/decision, true then | keep, label history, never edit facts |
| unknown | cannot verify | NOT RUN, name what would verify it |

### 4. Act — update > archive > delete
- **Update** stale claims in authority docs immediately (same cycle),
  preserving what changed and when. Sync mirrors (repo skill copies,
  handoff, memory pointers) in the same pass or list them as owed.
- **Archive** superseded/orphan material to a dated archive folder
  with a manifest (original path, reason, superseded-by). Archived
  ≠ deleted; history stays recoverable.
- **Delete** only when ALL hold: verified duplicate (hash/byte-equal
  or content-equal) or verified superseded with replacement live,
  no inbound references, not an asset/history/licence record, and
  recoverable (in git history or archive). Prefer recoverable trash.

## Hard guardrails

- **Never delete assets, art, models, audio, or history without
  explicit user approval for that deletion.** Variants are kept;
  old ≠ useless. 208-deletion style mass changes need a user call.
- Never delete/edit raw store assets, licence files, SOURCE/attribution,
  signing/key material, or secrets. Do not read secret values; if a
  secret appears in a doc/repo, flag it, recommend rotation, never
  copy it into reports, commits, or other files.
- Never rewrite dated evidence/decision facts to look current; add a
  superseded banner instead.
- No mass rename/move that breaks references without updating every
  inbound reference in the same pass and verifying after.
- First audit on a new tree is **read-only**: report, then act on
  approval or under an existing explicit cleanup mandate.
- Makers do not audit their own fresh output as "current" without
  independent check (`independent-qc` owns candidate QC; this skill
  owns staleness).

## Eclipsia locks this audit enforces

- Final game 2D high top-down, Cainos anchor exact hexes; 3D/Unity/
  HD-2D material is variant/history unless user re-rules.
- A-114 one crystal blade Ch.1, shards on attack only, no idle crystals.
- Chapter/Gate numbers, token hard rule (10M stop+upload), report and
  upload cadences, M2 lane scope — any doc stating older values is a
  stale-claim finding.
- Raw store PNGs out of public repo; proof images containing store art
  are DO-NOT-COMMIT. Pixel Snapper banned. Key ≠ credit consent.
- Candidate ≠ done: docs calling candidates final/done are stale-claims.

## Report contract (every run)

```
Scope + date + authority docs used
Counts: scanned / current / stale-claim / superseded / duplicate / orphan / history / unknown
Top findings (max 10): path, class, evidence (date/hash/broken ref/claim vs authority), action taken or owed
Actions: updated (files), archived (from→to), deleted (verified how, approval), NOT RUN (why)
PASS / FAIL / NOT RUN per axis: authority agreement, references, duplicates, orphans, mirrors synced
Next audit trigger
```

PASS means: no authority disagreement, no broken reference in scope,
mirrors synced. Anything unverified is NOT RUN, never PASS by default.
