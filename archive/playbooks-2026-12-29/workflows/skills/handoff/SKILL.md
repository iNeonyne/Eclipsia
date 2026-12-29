---
name: handoff
description: Write the durable handoff file for a finished/blocked lane and propose its manifest rows; NOT for parallel topology/briefs (39), roadmap/DoD (10), token budgets (74), or QC verdict rules (58).
version: 0.1.1
status: candidate
date: 2026-12-28
owner: 129 maker + integrator · source playbooks: 129 (39, 10, 74, 41, 58, 37 pointers)
---
# Handoff — chat is transport, the file is the record

Authority: `../../129-studio-knowledge-handoffs-portable-skills.md`
§2–§3. This pack only sequences it; on conflict 129 and its owners
win (39 topology/RETURN, 10 roadmap, 74 lean numbers, 58 verdicts,
37 push mechanics). Locks: BOUNDARIES PB-D1–PB-D15. 129 is
[Proposal] until gates SKH1–SKH4 pass (all NOT RUN 2026-12-28);
following it claims no gate PASS.

## Trigger / inputs
- Trigger: a lane changed files, produced evidence, or reached a
  verdict — including FAIL / BLOCKED / NOT RUN. A chat/subagent
  report alone is not a handoff (§2.1).
- Inputs: task/ticket id, milestone/gate served (10/CURRENT
  pointer), exact repo-relative paths changed and explicitly not
  touched, commands run with one-line results, QC state, blockers.
- Path: `studio/handoffs/<YYYY-MM-DD>-<lane>-<task>.md`, one file
  per lane-task. Follow-ups write a new dated file linking the one
  they supersede; never rewrite another lane's handoff.

## Steps
1. Copy the §2.2 template verbatim; fill every field. Status uses
   39 §7 vocabulary (DONE / DONE_WITH_CONCERNS / NEEDS_CONTEXT /
   BLOCKED); maker DONE = "reported", never "done", until QC +
   integration. Verdicts honest PASS/FAIL/NOT RUN/BLOCKED per claim.
2. What changed: one line per repo-relative path, plus explicitly
   NOT touched (hotspots/assets/canon held back, why).
3. Evidence: command → one-line result + artefact path. No pasted
   logs, transcripts, whole files, or restated locks (§2.4); bulk
   goes in an evidence bundle the handoff points to. Over ~120
   lines means the bulk is in the wrong place.
4. QC: maker checks run; independent QC reviewer + verdict +
   evidence, or NOT RUN + who owes it. Code/proof: makers never
   self-QC (PB-D14). Art: maker conformance + Neonyne look verdict,
   no art-QC gate; never invent her verdict.
5. Blockers/concerns/ruled-out paths with owner + unblock
   condition, so the next lane does not rediscover dead ends.
6. Next: exact next step + owner, what the integrator must
   merge/sync, decisions owed by Neonyne named as decisions.
7. Propose a manifest row (§3.1) in the handoff for every 2D/3D/
   audio asset created/modified/asked to integrate: path, bytes,
   sha256 (recomputed, `sha256sum` + `wc -c`), source, status
   (blockout/candidate/production), user_verdict, licence,
   recorded. Lanes propose; the integrator merges — manifest and
   `studio/handoffs/` index are integrator hotspots (39 §8.1).
8. Chat return stays lean (74 §7): status + handoff path +
   verdicts + next. Pin skill versions run ("ran handoff v0.1.1").

## Checks
- Fresh-agent test (SKH1): an agent with no transcript can state
  what happened, what files prove it, who checked it, and what is
  next, from the handoff alone. Every gap is a handoff defect.
- Every §2.2 field filled; no field answered from chat memory.
- Manifest rows: hash/size recomputed and matching; a modified
  file is a new row with `user_verdict` reset to NOT RUN (§3.1);
  `production` only when 100% done (132 §9): finished + checked +
  Neonyne look verdict on that exact version + known licence +
  integration. Candidates are lane work, never listed as finished
  assets; strictly-final art is 0 until that bar is met (CURRENT). Hash
  mismatch = changed bytes: stop and
  investigate, never edit the hash to match (§3.2).
- Known-bad test: a handoff claiming DONE with no QC field, a
  pasted token, or a manifest row whose hash was edited to match
  must be rejected by these checks.
- No secrets/credential-shaped strings, no machine-local absolute
  paths; gitleaks-clean before any push (§3.4).

## Evidence
The handoff file itself, indexed by the integrator (date, lane,
task, status, path); QC verdict appended/linked; integration
marked by integrator note, with CURRENT/LEDGER/roadmap synced.
Rejected work keeps its handoff with the rejection reason.
Stale handoffs (>1 cycle, no integration decision) escalate like
NOT RUNs: integrate, cut, or re-scope (§2.3).

## Failure modes (129 §6)
- Chat-only handoff → integrator refuses integration; write the file.
- Log dump → move bulk to evidence bundle, keep one-line results.
- Silent rewrite after QC → append-only; correction = new file/note.
- Manifest read as asset approval → §3.3: text ships no asset;
  asset push still needs Neonyne's explicit approval, zero-asset
  rule unchanged. Asset-adjacent files default to held-as-asset.
- Wrong-layer answer restated in handoff → point to BOUNDARIES/
  CURRENT/canon; flag layer conflicts, escalate, never resolve
  silently (§1).

## Boundaries
129 owns handoff format/lifecycle, manifest schema/checks, the
three-layer index, and skill extraction — no game rule, number,
asset spec, or canon fact. Pre-push sequence (§3.4) adds to 37 +
`tools/gitleaks.md`: manifest verify on the exact push set, asset
audit, redacted gitleaks, explicit Neonyne approval, never
force-push. No gate/milestone/push decision may cite this
candidate pack as evidence beyond the files themselves.

## Changelog
- 2026-12-28 — v0.1.0 candidate extracted from 129 §2–§3 (§5).
- 2026-12-28 — v0.1.1 stale-sync vs BOUNDARIES PB-D1–D15 +
  CURRENT cycle 20 (MC locks, 100%-done rule 132 §9); candidate.
