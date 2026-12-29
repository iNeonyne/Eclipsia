# 129 — Studio Knowledge, Handoffs & Portable Skills

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: studio knowledge process — handoff files, asset SHA-256 manifest discipline, context/knowledge/processes index, portable-skill extraction. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 129 maker + integrator; unblock = body evidence (§8).

Adoption record (2026-12-28): the four mr-mak ideas in the brief —
durable handoff files, an asset SHA-256 manifest, a
context/knowledge/processes index, and portable skills extracted from
repeatable workflows — are adopted here as **Eclipsia process
proposals**. Nothing in this file is proven until gates SKH1–SKH4
(§8) run; until then every rule below is [Proposal], and existing
owners (39/10/74/41/58) keep winning on their subjects.

**Core claim:** chat is transport, not memory. Work survives only
where a later agent — fresh context, no transcript — can find *what
happened, what files prove it, who checked it, and what is next*
from files alone. This file owns that survival layer; it owns no
game rule, number, asset spec, or canon fact.

## 0. Ownership boundaries

| Question | Owner | This file may only |
|---|---|---|
| Parallel topology, briefs, RETURN shape, file ownership, integration order | 39 | Require the RETURN to land in a handoff file (§2) |
| Roadmap, milestones, gate/cut order, Definition of Done | 10 + `studio/03-ROADMAP-P0-P1.md` | Point handoffs at the milestone/gate they serve |
| Token economy, lean briefs/returns, 10M reserve rule | 74 | Keep handoffs lean by pointer, never transcript (§2.4) |
| Asset pipeline, import validation, per-asset budgets, model-QC catalogue | 41 | Record identity/provenance of an asset (§3), never its quality |
| QC verdict system, independent code QC, art verdict policy (PB-D14) | 58 | Carry the verdict + evidence pointer in the handoff |
| Version control, backup, push mechanics | 37 | Add the manifest check to the pre-push list (§3.4) |
| Security/privacy, secret handling | 38 + `workflows/tools/gitleaks.md` | Ban secrets from handoffs/manifests/skills; scan before push |
| Research method, playbook lifecycle | 44 | Reuse its fresh-executor test for skills (§5.4) |
| RACI, who leads/reviews | `roles/` (14 = RACI truth) | Name owner/reviewer/integrator per handoff |
| **Handoff file contract, SHA-256 manifest schema/checks, three-layer index, portable-skill extraction/adoption** | **129** | — |

Sync state 2026-12-28 (working tree, uncommitted): BOUNDARIES
ownership rows + count (135 topics; 129–136 adoption, 137 two-Muse), `workflows/README.md`
rows, finder routes (149) + regenerated `ROUTER.md` (never
hand-edit ROUTER), `roles/` coverage, `studio/handoffs/` +
`workflows/skills/` candidates, and pointers from 39 §7.1 /
37 §12.2.1 / 74 landed via parallel lanes + integrator sync;
independent QC PASS (adoption only, gates SKH1–SKH4 NOT RUN).
Still owed: commit/push integration (local main behind origin;
re-verify counts against the tree actually integrated — counts
are claimed only with validator evidence, contract §9).
`tools/asset_manifest.py verify` checks manifest rows only; it
cannot catch unmanifested assets in a push/integration set —
SKH2 needs a set-diff mode or companion audit step.

## 1. The three-layer map: context / knowledge / processes

Every question an agent asks belongs to exactly one layer. Asking
the wrong layer is how stale numbers and invented canon happen.

| Layer | Question it answers | Source of truth | Examples |
|---|---|---|---|
| **Context** — what is true *now* | What did Neonyne decide? What state is the game in? What is locked? | `workflows/BOUNDARIES.md` (PB-D1–PB-D15 locks, tool status, ownership) · confirmed canon records named by the contract/CURRENT (e.g. `studio/CREATIVE-DIRECTION-VISUAL-AUDIO-NARRATIVE.md`, `story/gdd-canon.md`) · `studio/CURRENT.md` (current state; history in `studio/CHANGELOG.md`, decision queue in `studio/LEDGER.md`) | "Is blue allowed?" → PB-D4. "Is Gate 1A passing?" → CURRENT. "Who is Elyra?" → canon, not a playbook summary |
| **Knowledge** — how the subject works | How do we make/check X well? What are the numbers? | Topic playbooks `workflows/NN-*.md` (owner per BOUNDARIES table) · `workflows/roles/` (RACI/handoffs only, never numbers) · `workflows/tools/` (per-tool commands/gotchas; installed truth stays BOUNDARIES) | Sprite cell/pivot → 121. Draw-call budget → BOUNDARIES provisional table via 52/41. gitleaks invocation → `workflows/tools/gitleaks.md` |
| **Processes** — how work moves | How is work split, handed off, costed, gated, integrated? | **39** parallel agents/briefs/integration · **10** roadmap/milestones/DoD · **74** token economy/lean returns · **129** (this file) handoffs/manifest/index/skills | "Can these lanes run together?" → 39. "Is this milestone done?" → 10. "Why is this brief expensive?" → 74. "Where does the result live?" → 129 |

Precedence between layers is not this file's to invent: it is
`../studio/OPERATING-CONTRACT.md` §1 (7-step order) — Neonyne's
latest direction and confirmed canon outrank CURRENT, which
outranks BOUNDARIES' subject owner, which outranks supporting
docs. A conflict between layers (e.g. CURRENT recording a newer
Neonyne decision than a PB-D lock reflects) is **flagged in the
handoff and escalated to coordinator/integrator for
reconciliation** — never silently resolved by the lane that
noticed it, and never papered over by editing the other layer.

### 1.1 How to find things (in this order)

1. **Route first:** `python3 workflows/find_playbook.py "<task words>"`
   — returns primary playbook(s), supporting ones, owning role.
   Run it before starting work (contract §3 step 4).
2. **Owner check:** `workflows/BOUNDARIES.md` ownership table —
   if an owner exists, extend/consult the owner; a second table
   anywhere else is a defect (report to role 17, Playbook Scout).
3. **Browse:** `workflows/README.md` (topic index + suggested
   Chapter 1 order) and `workflows/ROUTER.md` (task → playbooks;
   generated from `find_playbook.py` ROUTES — edit the finder,
   regenerate, never hand-edit ROUTER).
4. **Search inside:** `python3 workflows/find_playbook.py --grep "<phrase>"`
   (or ripgrep) before writing a number/rule that might already
   exist — one table per number (BOUNDARIES "How we keep it clean").
5. **Current state:** `studio/CURRENT.md` slice for the area,
   then `studio/LEDGER.md` for the decision queue. Do not read
   the whole tree; lean slices are 74's rule and this file's too.

Fresh-agent read order (lean, §5 of 74 applies): contract §1
pointer → CURRENT slice → BOUNDARIES locks + owner row → finder
route → owner topic slice → role file → the one process file
(39/10/74/129) the task actually touches. Anything more must be
justified by the ticket, not by anxiety.


### 1.2 Index — verified paths per layer (2026-12-28)

Pointers only; the target file wins over this index. Re-verify on
use (136 freshness); a missing path here is a defect to flag, not
a licence to guess a replacement.

| Layer | Entry points (repo-relative) |
|---|---|
| Context | `studio/OPERATING-CONTRACT.md` §1 precedence · `workflows/BOUNDARIES.md` PB-D1–PB-D15 + tool status + ownership · `studio/CURRENT.md` current state · `studio/LEDGER.md` decision queue · `studio/CHANGELOG.md` history · canon: `story/gdd-canon.md`, `studio/CREATIVE-DIRECTION-VISUAL-AUDIO-NARRATIVE.md` |
| Knowledge | `workflows/find_playbook.py` route first · `workflows/ROUTER.md` generated routes · `workflows/README.md` topic index · `workflows/NN-*.md` topic owners · `workflows/roles/` RACI · `workflows/tools/` per-tool notes · `workflows/skills/` candidate portable packs (index: `workflows/skills/README.md`) |
| Processes | `workflows/39-agents-parallel-work.md` lanes/briefs/integration · `workflows/10-roadmap-studio-process.md` + `studio/03-ROADMAP-P0-P1.md` milestones/DoD · `workflows/74-token-economy-lean-briefs.md` token economy · `workflows/129-studio-knowledge-handoffs-portable-skills.md` (this file) handoffs/manifest/index/skills · records: `studio/handoffs/` (+ `TEMPLATE-feature-handoff.md`), `studio/manifests/assets.jsonl` (+ `tools/asset_manifest.py`) |

## 2. Handoff files — no chat-only handoffs

### 2.1 Rule

**Every lane that changes files, produces evidence, or reaches a
verdict leaves a handoff file. A chat/subagent report alone is
not a handoff.** Chat may *point* at the handoff (path + one-line
status); the file is the record. Rationale: 39 §6 — chat history
is not shared state; 74 §7 — returns are compression, and the
compression must survive context compaction, session death, and
the 10M-token stop (74 §0.1), after which the next session
reconstructs state from files or not at all.

- Path: `studio/handoffs/<YYYY-MM-DD>-<lane>-<task>.md`
  (e.g. `studio/handoffs/2026-12-28-art-elyra-idle-candidate.md`;
  this is the `<task-id>` form 39 §7.1 points at — 39 owns the
  location, this file owns format/lifecycle).
  One file per lane-task; a follow-up lane writes a new dated
  file and links the one it supersedes — handoffs are append-only
  history, never rewritten to look cleaner.
- **Integrator owns** `studio/handoffs/`: the directory, its
  index (one line per handoff: date, lane, task, status, path),
  naming collisions, and folding accepted results into CURRENT /
  LEDGER / roadmap. Makers write only their own handoff file;
  nobody edits another lane's handoff — corrections go in a new
  file or an integrator note appended below a dated divider.
- A handoff is required even for FAIL / BLOCKED / NOT RUN
  outcomes. "Nothing worked, here is exactly where it stopped"
  is the most valuable handoff there is; a missing handoff for a
  failed lane reads as "never attempted" and gets re-attempted.

### 2.2 Template (copy verbatim, fill every field)

Canonical copy source: `studio/handoffs/TEMPLATE-feature-handoff.md`
(extends the lean core below with the freshness stamp, verbatim
user-decisions table, proof-links table, Next-3 and tokens fields;
index + per-cycle auto-update rules: `studio/handoffs/README.md`).
If template and this section disagree, this section wins on
contract, the template wins on field layout — flag the drift.

```md
# Handoff — <task title>
- Date / lane / task-id: <YYYY-MM-DD> / <lane> / <ticket id or none>
- Owner (maker): <role/agent> · Reviewer (QC): <name or NOT RUN>
- Integrator: <name> · Milestone/gate served: <10/CURRENT pointer>
- Status: DONE | DONE_WITH_CONCERNS | NEEDS_CONTEXT | BLOCKED
  (39 §7 RETURN vocabulary; task state per 39 §6 — maker DONE =
  "reported", never "done", until QC + integration)
- Verdicts: PASS / FAIL / NOT RUN / BLOCKED per claim (contract §6)
- MC/art state (if touched): candidate vs integrated vs final,
  look verdict, derived/procedural/mirrored provenance per
  direction/frame, validator result — validator PASS is never
  look PASS, cast integration is never Elyra integration
  (cycle 20: Elyra candidate, look NOT RUN, final art 0;
  CURRENT wins, re-read it, do not copy this line as state)

## What changed (files)
- <repo-relative path> — <created/modified, one line each>
- Explicitly NOT touched: <hotspots/assets/canon held back, why>

## Evidence
- <command> → <one-line result> · artefact: <evidence path>
- (commands + results, not logs; large output lives in files)

## QC
- Maker checks run: <validator/tests/captures + results>
- Independent QC: <reviewer + verdict + evidence path, or NOT RUN
  + who owes it> (code/proof: makers never self-QC, PB-D14;
  art: maker conformance + Neonyne look verdict, no art-QC gate)

## Blockers / concerns / ruled-out paths
- <blocker + owner + unblock condition; dead ends tried, so the
  next lane does not rediscover them (39 §6)>

## Next
- <exact next step + owner; what the integrator must merge/sync;
  decisions owed by Neonyne, named as decisions, not buried>
```

### 2.3 Lifecycle

`maker writes handoff → integrator indexes it → independent QC
verdict appended/linked → integrator integrates (small batch,
39 §10) → CURRENT/LEDGER/roadmap synced → handoff marked
integrated by integrator note`. A handoff whose work was
rejected stays, with the rejection reason — rejected work is
knowledge. Stale handoffs (superseded, >1 cycle with no
integration decision) are escalated like NOT RUNs (BOUNDARIES
rule 7): integrate, cut, or re-scope — never silently carried.

### 2.4 Lean discipline (74 owns the numbers)

Handoff = paths, verdicts, one-line results. No pasted logs, no
transcripts, no whole-file contents, no restated locks (pointer
to BOUNDARIES), no secrets or credential-shaped strings ever
(38; gitleaks scans handoffs like any text before push, §3.4).
If a handoff needs >~120 lines, the bulk belongs in an evidence
bundle it points to. The chat return that accompanies it is
capped per 74 §7: status + handoff path + verdicts + next.

## 3. Asset SHA-256 manifest — identity without shipping assets

### 3.1 Rule and schema

State on disk (2026-12-28): `studio/manifests/assets.jsonl`
 exists but is **empty (0 rows)** and the 8 `workflows/skills/`
 packs are candidate v0.1.0, none adopted — neither is process
 evidence yet; counts re-derived from disk at write time (136 §7).

Every 2D/3D/audio asset that a lane creates, modifies, or asks
to integrate gets a manifest row. The manifest answers *"is this
exact byte sequence the one that was checked/verdicted, where
did it come from, and may it ship?"* — questions filenames
cannot answer after the third `elyra_final_v2_REAL.png`.

Two text forms, one truth: the **living registry** below
(integrator-owned, `studio/manifests/assets.jsonl` — schema/tool/
zero-asset rules in `studio/manifests/README.md`; created empty
2026-12-28, zero rows recorded yet — rows are added per asset by
integrator merge, never backfilled from filenames — one
JSON object per line so lanes can propose rows without merge
conflicts; lanes propose rows in their handoff/evidence,
**integrator merges** — manifest files are integrator hotspots,
39 §8.1) carries provenance/status/verdict/licence; the
**push snapshot** (37 §12.2.1, owner 37) is derived from it per
push at `studio/evidence/<milestone-or-push-id>/asset-sha256-manifest.txt`
(sorted `<sha256>  <path>  <size-bytes>` lines) as the
zero-asset proof for that push. If registry and snapshot
disagree, the push stops — regenerate, never hand-patch either.

| Field | Meaning |
|---|---|
| `path` | Repo-relative path (never absolute/machine-local — leaks layout, breaks other checkouts) |
| `bytes` | Exact byte size at record time |
| `sha256` | Lowercase hex SHA-256 of the file bytes |
| `source` | Provenance: `studio-authored` / tool+version+settings pointer / external origin + URL-or-record pointer |
| `status` | `blockout` (shape/placeholder, never final) · `candidate` (conformance-checked, awaiting verdict/integration) · `production` (integrated, verdict passed) |
| `user_verdict` | Neonyne look/identity verdict: `PASS` / `FAIL` / `NOT RUN` + date + pointer (PB-D14 — agents never fill this in for her) |
| `licence` | Licence/provenance terms; `unknown` is an honest value and blocks `production` |
| `recorded` | Date + handoff path that introduced/updated the row |

Status transitions are one-way without a new row: a modified
file is a new `sha256`/`bytes` and its `user_verdict` resets to
`NOT RUN` unless the verdict explicitly covered the change.
`production` requires: conformance evidence (41/121 as
applicable) + `user_verdict: PASS` where art identity is
concerned + `licence` known + integrator integration. Anything
else calling itself production is a defect.

### 3.2 Verify before integration and before push

Recompute, never trust the row:

```sh
# per row (or scripted over the manifest; print verdicts, not logs)
sha256sum <path>        # compare hex + `wc -c < <path>` vs bytes
```

Checks, all must pass or the batch stops: (1) every manifest
path exists, size + hash match; (2) every asset in the
integration/push set has a row (no unmanifested assets);
(3) no row claims `production` without verdict+licence above;
(4) mismatches are investigated as *changed bytes*, not fixed
by editing the hash to match — re-record via a new handoff
explaining what changed and re-running conformance.

### 3.3 The manifest is text, not an asset

**Zero-asset push rule is unchanged.** The manifest (and
handoffs) are text: they may be committed/pushed under the
normal approval + gitleaks rules, and doing so ships *no*
asset. Conversely, an asset appearing in the manifest is **not**
approved for push — asset push still needs Neonyne's separate
explicit approval, asset by asset/set, exactly as before
(BOUNDARIES "Push go" record; 74 §0.1 asset-scope confirm at
the 10M threshold). The manifest's job in a zero-asset push is
to let the pushed text *name precisely* what was held back
locally, so a later session can verify the held files are
byte-identical to what was verdicts-pending. Asset-adjacent
files (`.import`, `.tres`, atlases, baked data) are classified
by the integrator; default when unsure: hold as asset.

### 3.4 Pre-push sequence (adds to 37 + workflows/tools/gitleaks.md)

1. Manifest verify (§3.2) on the exact push set.
2. Asset audit of the staged set: zero 2D/3D assets unless
   Neonyne approved those assets explicitly for this push.
3. gitleaks `git` + `dir`, redacted, clean or triaged
   (`workflows/tools/gitleaks.md` canonical invocation) — handoffs and
   manifest included; a hash is not a secret, a pasted token in
   a handoff is.
4. Explicit Neonyne push approval naming repo/branch/scope;
   never force-push; verify remote hash after (37).

## 4. Worked example (illustrative — not evidence)

Lane: art produces an Elyra idle candidate set. (Paths/sizes
below are invented for shape; the hash is a placeholder, never
copy it into a real manifest.)

Handoff `studio/handoffs/2026-12-28-art-elyra-idle-candidate.md`
(excerpt): Status `DONE_WITH_CONCERNS`; files: 8 candidate PNGs
under `art/elyra-idle-candidate/` (held local, zero-asset rule);
evidence: `sprite_validator.py … --tier elyra` → PASS (evidence
bundle path); QC: maker conformance PASS, independent proof-QC
NOT RUN (owner role 11), Neonyne look verdict NOT RUN;
blockers: none; concerns: direction S mirror asymmetry flagged;
next: integrator indexes + proposes manifest rows, Neonyne
verdict packet queued, no integration before verdict.

Manifest row proposed in that handoff, merged by integrator:

```json
{"path":"art/elyra-idle-candidate/elyra_idle_s.png","bytes":123456,"sha256":"<64 lowercase hex, recomputed at merge>","source":"studio-authored; Pixelorama 1.2.5; settings in handoff","status":"candidate","user_verdict":"NOT RUN","licence":"studio-authored","recorded":"2026-12-28 studio/handoffs/2026-12-28-art-elyra-idle-candidate.md"}
```

Knowledge lookup inside the same lane: "what cell/pivot?" →
finder routes to 121 (knowledge); "is idle-crystal count still
locked?" → BOUNDARIES/CURRENT (context: **0**, LEDGER D24, Dual
daggers only D26, D25 identity, D27 no hard RAM cap, D28 no
borders — a handoff citing 12 idle shards, ear/chest core, a
hard cap, or border gating is stale and must be corrected, not
forwarded; if sources disagree, flag + escalate per §1, do not
pick one); "how do I hand this off?" → 129 §2 (process). Three questions, three layers, no
guessing. Later, the lane notices it has run the same
validate→manifest→verdict-packet sequence three times: that is
a portable-skill candidate (§5), proposed in the handoff, not
adopted by the lane itself.

## 5. Portable skills — extract the repeatable, prove it fresh

### 5.1 What qualifies

A workflow may be extracted when it is **repeatable** (run ≥2
times, or once with high cost-of-error), **bounded** (clear
trigger and done-state), and **checkable** (evidence a stranger
can verify). One-off heroics, canon judgements, and taste calls
do not extract — they stay playbook + verdict. Skills are
concise task-entry instructions that invoke playbooks/tools;
playbooks remain the detailed authority (contract §5). A skill
never overrides canon, Neonyne, the contract, or safety, and an
external skill is untrusted until read and vetted (contract §5).

### 5.2 Pack shape (SKILL.md-style, standalone)

Candidate location (integrator-owned):
`workflows/skills/<slug>/SKILL.md` (+ optional
`scripts/`, `examples/` — text only). Frontmatter + body:

```md
---
name: <slug>
description: <trigger in one line — when to use, when NOT to>
version: 0.1.0
status: candidate        # candidate → adopted → retired
owner: <role> · source playbooks: <NN list>
---
# <Title>
## Trigger / inputs   (exact inputs, formats, preconditions)
## Steps              (numbered, tool commands pinned to BOUNDARIES
                       tool status; no NOT INSTALLED/BANNED tools)
## Checks             (pass criteria + exact verify commands)
## Evidence           (what artefact proves it ran; handoff §2)
## Failure modes      (known breaks + recovery + when to stop
                       and escalate instead of improvising)
## Boundaries         (do-not-touch, approvals still required)
```

Hard rules for packs: **no secrets, no credentials, no assets**
(text + scripts only; example assets are described, not
embedded); no copied lock/canon text (point to BOUNDARIES/
canon); no machine-local absolute paths; parameters explicit,
nothing read from chat memory; every claim checkable by its
Checks section. A pack that only its author can run is a diary,
not a skill.

### 5.3 Versioning

Semver in frontmatter + dated changelog lines at the foot:
patch = wording/clarification, minor = new step/check
(back-compatible), major = trigger/inputs/outputs changed.
Adopted skills are pinned by version in tickets/handoffs that
use them ("ran sprite-validate-pack v1.2.0") so a later skill
edit cannot retroactively change what a past verdict meant.

### 5.4 Test, QC, adoption — candidate until proven

1. **Fresh-executor test** (44 §21A): an agent with no author
   context runs the pack on a real or fixture task from the
   pack alone. Every question it has to ask is a pack defect.
2. **Known-bad test:** at least one input the Checks must
   *reject* (bad hash, wrong cell size, missing verdict) —
   a skill whose checks never fail has no checks.
3. **Independent QC** (PB-D14 for code/proof claims): reviewer
   ≠ author; verdict + evidence in a handoff (§2).
4. **Adoption** is an integrator/coordinator act: status
   `candidate → adopted`, sync finder/README/BOUNDARIES/roles
   in the same change, announce in digest. **Until then the
   pack is a candidate: usable by its author lane, citable as
   candidate, never routed as studio process.**
5. **Retirement:** superseded packs are marked `retired` with a
   pointer to the successor, never deleted while cited (grep
   first, BOUNDARIES rule 8 discipline).

## 6. Failure modes

| Failure | Symptom | Guard |
|---|---|---|
| Chat-only handoff | Result exists only in a compacted transcript | §2.1: no file = not handed off; integrator refuses integration |
| Handoff as log dump | 2,000-line paste nobody re-reads (74 cost) | §2.4 lean rule; evidence bundles hold bulk |
| Silent rewrite | Handoff edited after QC to match outcome | Append-only; corrections = new dated file/note |
| Hash edited to match | Manifest "fixed" instead of bytes investigated | §3.2(4): mismatch = changed asset, re-conformance |
| Manifest as approval | "It's in the manifest, push it" | §3.3: manifest ≠ asset approval; zero-asset rule unchanged |
| Verdict inheritance | Tweaked sprite keeps old PASS | §3.1: new hash resets `user_verdict` to NOT RUN |
| Licence `unknown` → production | Unshippable asset integrated | §3.1 production gate; unknown blocks |
| Wrong-layer answer | Playbook summary quoted over newer CURRENT/Neonyne decision | §1 map + contract §1 precedence; flag conflicts |
| Second source of truth | Skill/handoff restates locks or numbers | Pointers only; copies are defects (BOUNDARIES rule 1) |
| Skill drift | Pack edited, past verdicts silently change meaning | §5.3 version pinning in handoffs |
| Untested skill adopted | Author-only know-how routed as process | §5.4 fresh-executor + known-bad + independent QC |
| Secret in text layer | Token pasted into handoff/skill example | §2.4/§5.2 ban + gitleaks pre-push (§3.4); rotate if found, never just delete (workflows/tools/gitleaks.md) |
| Index rot | Handoffs/manifest/skills exist but unfindable | Integrator index + finder/README/ROUTER sync (§0, §2.1) |

## 7. Checklists

Maker, before reporting: handoff file written (§2.2, every
field) · files/evidence/QC/blockers/next explicit · manifest
rows proposed for every asset touched · verdicts honest
(PASS/FAIL/NOT RUN/BLOCKED, no self-QC of code, no invented
Neonyne verdict) · no secrets/assets in text · chat return =
status + handoff path + verdicts + next (74 §7).

Integrator, before integrating/pushing: handoff indexed ·
independent QC verdict present or NOT RUN owned · manifest
merged + verified (§3.2) · CURRENT/LEDGER/roadmap/BOUNDARIES/
README/finder/ROUTER/roles synced where touched · push set
asset-audited + gitleaks clean + Neonyne approval (§3.4) ·
stale handoffs/NOT RUNs escalated, not carried.

## 8. Gates SKH1–SKH4 — all NOT RUN 2026-12-28

| Gate | Proves | Evidence required | Owner / unblock |
|---|---|---|---|
| SKH1 Handoff drill | A fresh agent reconstructs a finished lane's state from its handoff alone | One real lane handoff (§2.2) + fresh-agent reconstruction note matching files/verdicts/next, gaps listed as template defects | Integrator / first lane run under §2 |
| SKH2 Manifest verify drill | Manifest catches changed/missing/unmanifested assets | Fixture set with one mutated byte, one missing file, one unmanifested asset; verify (§3.2) rejects all three, accepts the clean set; commands + results in evidence bundle | Integrator + role 11 / fixture built (text + throwaway files, no production assets) |
| SKH3 Knowledge-find test | Three-layer map (§1) routes questions correctly | Fresh agent answers ≥6 seeded questions (2 per layer) via finder/README/ROUTER/BOUNDARIES only, citing layer + source; wrong-layer answers = map defects | Role 17 scout / seeded question set |
| SKH4 Portable-skill proof | One extracted pack works without its author | Candidate pack (§5.2) + fresh-executor run + known-bad rejection + independent QC verdict in a handoff; adoption decision recorded (adopt/revise/retire) | Pack author + independent QC / first repeatable workflow extracted |

Until SKH1–SKH4 pass, cite this file as [Proposal] process:
lanes may follow it, integrators may require handoffs/manifest
rows, but no gate, milestone, or push decision may claim
"129-compliant" as evidence of anything beyond the files
themselves. NOT RUN aging per BOUNDARIES rule 7 applies.
