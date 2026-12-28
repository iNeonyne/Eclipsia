---
name: image-ledger
description: Record one append-only provenance row per image generation/edit (prompt, model/tool, seed/settings, accepted/rejected, faithful-edit); NOT for look/identity rules (31), cleanup (120), cast contract (121), review packets (126), or asset manifest mechanics (129 §3).
version: 0.1.0
status: candidate
date: 2026-12-28
owner: art lane + integrator · source playbooks: 131 (31, 120, 121, 126, 129, 58 pointers)
---
# Image Ledger — provenance rows, honest unknowns, verdict split

Authority: `../../131-image-reference-ledger.md`. This pack only
sequences it; on conflict 131 and its owners win. Locks:
BOUNDARIES PB-D1–PB-D15. Gates IRL1–IRL4 NOT RUN 2026-12-28: no
image is reproducible, accepted, or verdict-passed by being
described here. A recorded prompt is provenance, not canon and not
approval to draw final identity from it; the D24/D25 vs
PB-D2/PB-D4/31/121 identity conflict (123-Q1) is recorded, never
settled, by this ledger.

## Trigger / inputs
- Trigger: any image generation, edit, upscale, cleanup, or
  re-roll whose output may be shown, anchored on, or integrated.
- Inputs captured at event time, not from memory later: verbatim
  prompt/instruction (or evidence pointer holding it verbatim),
  model/tool + version as reported, seed/settings if exposed,
  input references with hashes and roles, output file.
- Living ledger: `studio/manifests/image-references.jsonl`, one
  JSON object per line, append-only, integrator hotspot (39 §8.1):
  lanes propose rows in handoff/evidence, integrator merges.
  Markdown tables are generated views; JSONL wins on disagreement.

## Steps
1. One row per event; ID `ref-<yyyymmdd>-<lane>-<seq>`, never
   reused. Corrections are new rows with `supersedes: <row_id>`;
   rejected outputs keep their rows — never rewrite history.
2. Fill every §3 field: date/lane/ticket, subject + intended use,
   event (`generate`/`edit`/`upscale`/`cleanup`/`re-roll`),
   verbatim `prompt`/`negative_prompt`/`edit_instruction`
   (paraphrase is a defect; unsaved = stated unsaved, never
   rewritten from memory), `model_tool`, `tool_choice`,
   `seed`/`settings`, `input_refs` (repo-relative path + sha256 +
   role), `output` (path + sha256 + bytes), `reference_status`,
   `status_reason`, `agent_recommendation`, `user_verdict`,
   `evidence`, `manifest_row`.
3. Honest unknowns: missing seed/settings/model = `null` +
   `unknown_reason`, or `model: unreported by tool` — never
   reconstructed or guessed. "Reproducible" only when prompt +
   model/version + seed + settings + input hashes are all present;
   else `reproducibility: partial|none` naming what is missing.
4. Tool choice (§4): why this tool/model in one line, alternatives
   ruled out, cost/licence constraints; availability/bans are
   BOUNDARIES Tool Status truth — point there, never use or list a
   banned tool as a choice. Mid-iteration switch = new row + reason.
5. Status (§5): `candidate` default; `accepted-reference` = anchor
   for further iteration only, not production, not a look PASS;
   `rejected` with reason code, never quietly reused as anchor
   (reuse needs a new row); `superseded` with chain intact.
   Exactly one live accepted anchor per subject+role unless the
   row scopes variants — two live anchors = integrator flags drift.
6. Faithful edits (§6): verbatim instruction + explicit
   preserve-list from 31/121; base pinned by sha256; no silent
   improvement/restyle/re-pose outside instruction/mask —
   unrequested changes are defects in `status_reason`; before/after
   same scale/crop in evidence; changed pixels = new candidate,
   never inherits the base verdict. Cleanup (120) is its own
   chained row, never merged into the generation row.
7. Join to 129 §3 (§7.1): every output created/modified/asked to
   integrate gets a ledger row and a manifest row joined by
   `output.sha256` + path, or `manifest_row: pending-integrator`.
   Hash mismatch across ledger/manifest/file = changed bytes:
   stop, investigate, new rows in both; never edit a hash to match.

## Checks
- Schema: every line parses, required fields present, IDs unique
  (IRL1); join integrity scripted over a real batch (IRL2).
- Known-bad test: a mutated-byte fixture, a paraphrased prompt, an
  invented seed, or two live identity anchors must be caught.
- Packet chain (§8): verdict packet (126 §7) lists row IDs so
  Neonyne's verdict attaches to exact hashes, not filenames; a
  verdict on one row says nothing about the next.
- No secrets, tokens, account names, or machine-local absolute
  paths in rows; repo-relative only; gitleaks before any push.

## Evidence
Proposed rows in the lane handoff/evidence bundle (129 §2) with
captures/contact sheet; integrator merge requested, not self-merged.
Handoff pins "ran image-ledger v0.1.0". Rejection retention (IRL4)
and faithful-edit drill (IRL3) evidence per 131 §9 before any
gate claim.

## Failure modes (131 §9)
- Prompt from memory / invented seed → verbatim-or-unsaved,
  `null` + reason, reproducibility claim rule.
- Anchor drift → one anchor per subject+role (§5).
- Faithful-edit creep → preserve-list + before/after (§6).
- Verdict laundering → `accepted-reference` is bookkeeping;
  `user_verdict` is Neonyne only, agents transcribe her stated
  verdict + pointer, never infer one (PB-D14, §7.2). No
  independent art-QC gate exists.
- Ledger/manifest split → join + stop rule (§7.1, 129 §3.2).

## Boundaries
131 owns ledger discipline only: no look, palette, size, or
identity rule. Neither ledger nor manifest approves an asset push;
Neonyne's separate explicit asset approval governs (129 §3.3,
zero-asset rule). Independent QC covers ledger/manifest mechanics
only; look verdict is Neonyne's. No gate decision may cite this
candidate pack beyond the rows themselves.

## Changelog
- 2026-12-28 — v0.1.0 candidate extracted from 131 (129 §5).
