# 131 — Image-Reference Ledger

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: image-reference provenance — saved prompts, model/tool choice, seed/settings, accepted/rejected references, faithful-edit record. Look/identity = 31, cleanup = 120, cast contract = 121, review protocol = 126, SHA manifest/handoffs = 129, verdict system = 58. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = art lane + integrator; unblock = body evidence (§9).

**Identity locks (D24–D26, BOUNDARIES reconciled cycle 19):** idle 0 crystals, no ear/chest core, spine core back-only, Dual daggers combat-only. This ledger records what was prompted/shown/verdicted; it never settles identity. A recorded prompt is provenance, not
canon, and not approval to draw final identity from it.

## 1. Purpose — the one gap this file owns

Generated/edited art is only reproducible if the exact inputs
survive: prompt text, model/tool, seed/settings, input
references, and which outputs were accepted or rejected and why.
Chat scrollback is not that record (129 §2: no chat-only
handoffs). This file owns the **ledger discipline** for image
generation and image editing: one append-only row per
generation/edit event, honest `unknown` where a setting was not
captured, and a hard separation between agent bookkeeping and
Neonyne's look verdict (PB-D14, §7).

It defines no look, palette, size, or identity rule; owner
files govern their subjects under
`../studio/OPERATING-CONTRACT.md` §1 (7-step order). It also ships no asset: ledger rows are
text, and a row naming an image is not approval to push it
(129 §3.3 zero-asset rule unchanged).

## 2. Ledger location and format

- **Living ledger (one truth):** `studio/manifests/image-references.jsonl`
  — one JSON object per line, append-only. **Not yet created on
  disk (2026-12-28):** integrator creates it with the first
  merged row; until then rows are proposals in handoffs/evidence
  and no ledger-compliance claim may be made. Like the 129 §3.1
  asset registry it is an **integrator hotspot** (39 §8.1):
  lanes propose rows in their handoff/evidence bundle,
  integrator merges. Lanes never edit it concurrently.
- **Markdown table = generated view, never a second truth.**
  A verdict packet (126 §7) may render selected rows as a
  table in its evidence bundle for readability; if table and
  JSONL disagree, JSONL wins and the table is regenerated.
- **Append-only:** a correction is a new row with
  `supersedes: <row_id>`; never rewrite history in place.
  Rejected outputs keep their rows (§5) — deletion destroys
  the reason the next iteration changed.
- **IDs:** `ref-<yyyymmdd>-<lane>-<seq>` (e.g. shape only:
  `ref-20261228-art-001`). IDs are never reused, even for
  rejected rows.
- **No secrets, no absolute paths:** repo-relative paths only;
  no tokens, account names, or machine-local paths in rows
  (129 §3.4 gitleaks applies before any push).

## 3. Row schema — every field, honest unknowns

| Field | Meaning |
|---|---|
| `row_id` / `supersedes` | This row; prior row it corrects/replaces, else `null` |
| `date` / `lane` / `ticket` | When, who (role/lane), ticket or brief pointer |
| `subject` | Character/asset + intended use (sprite, portrait, reference-only…) |
| `event` | `generate` · `edit` · `upscale` · `cleanup` · `re-roll` |
| `prompt` | **Verbatim** prompt as sent, or pointer to the evidence file holding it verbatim; paraphrase is a defect |
| `negative_prompt` | Verbatim, or `null` if none was sent |
| `edit_instruction` | For `edit`: verbatim instruction + masked region if any (§6) |
| `model_tool` | Tool + model name/version exactly as reported by the tool |
| `tool_choice` | Why this tool/model for this job + alternatives considered (§4) |
| `seed` / `settings` | Seed, size, steps, guidance, sampler, strength, etc. **if known**; else `null` + `unknown_reason` — never reconstructed or guessed |
| `input_refs` | Each input/reference image: repo-relative path + `sha256` + role (`identity-anchor`, `pose`, `palette`, `style`, `edit-base`) |
| `output` | Output path (repo-relative) + `sha256` + `bytes` (joins 129 §3, §7.1) |
| `reference_status` | `accepted-reference` · `rejected` · `candidate` · `superseded` (§5) |
| `status_reason` | Why, citing lock/owner spec or verdict pointer; taste alone is labelled taste (126 §5.3) |
| `agent_recommendation` | Maker/reviewer recommendation only — never a verdict (§7) |
| `user_verdict` | Neonyne look verdict `PASS`/`FAIL`/`NOT RUN` + date + pointer; agents never fill this in for her (PB-D14) |
| `evidence` | Evidence bundle path (captures, contact sheet, packet) |
| `manifest_row` | Pointer to the 129 §3.1 registry row for the output, or `pending-integrator` |

Reproducibility claim rule: "reproducible" may be written only
when prompt + model/version + seed + settings + input hashes
are all present. Anything missing ⇒ the row says
`reproducibility: partial|none` and names what is missing.
A re-roll with a new seed is a new row, not an edit of the old.

## 4. Model/tool choice

Record the choice at generation time, not from memory later:

1. Tool/model name + version as the tool reports it; if the
   tool hides the model, record that fact (`model: unreported
   by tool`) instead of naming a guessed model.
2. Why this tool for this job in one line (e.g. reference-image
   fidelity, alpha output, pixel-art control) and what was
   ruled out and why. Cost/licence constraints if any.
3. Tool availability/bans are BOUNDARIES Tool Status truth —
   point there, do not restate a tool list here; a banned tool
   is never used and never appears as a choice.
4. Switching model/tool mid-iteration is a new row with the
   reason; silent switches make before/after comparisons void.

## 5. Accepted vs rejected references

- `accepted-reference`: approved **as an input anchor** for
  further iteration (identity/pose/palette), by the person
  named in `status_reason`. This is not `production` status
  (129 §3.1) and not a look PASS (§7) unless Neonyne's verdict
  says so in `user_verdict`.
- `rejected`: kept in the ledger with reason code + note —
  e.g. lock violation (cite PB/owner §), identity drift,
  cleanup cost too high (120), superseded by a better anchor,
  Neonyne verdict FAIL (pointer). Rejected references are
  never quietly reused as anchors; reuse needs a new row
  explaining what changed.
- `candidate`: shown or awaiting verdict; default for anything
  not yet decided. `superseded`: replaced, with `supersedes`
  chain intact.
- Exactly one current `accepted-reference` per subject+role
  (e.g. Elyra identity-anchor) unless the row explicitly
  scopes variants (direction, outfit, expression). Two live
  anchors for the same role = drift waiting to happen; the
  integrator flags it, Neonyne/owner resolves it. For Elyra,
  `accepted-reference` is an iteration anchor only: cycle-20
  candidates remain look NOT RUN / not integrated / final 0
  until Neonyne's verdict + integration say otherwise.

## 6. Faithful-edit rules

An edit must change only what its instruction names:

1. **Instruction verbatim** in `edit_instruction`, plus the
   explicit preserve-list: identity anchors from 31/121 that
   must not move (face, hair, purple scarf, black gloves with
   gold trim, blue back spine core, halo stage, proportions,
   0 floating idle crystals / Dual daggers combat-only — as
   the owner files define them; never a shard count).
2. **Base is pinned:** `edit-base` input ref with `sha256`;
   editing from an unrecorded or since-modified base voids
   the row.
3. **No silent improvement:** the editor/model must not
   "fix", restyle, or re-pose anything outside the
   instruction/mask. Unrequested changes found in review are
   defects, recorded in `status_reason`, not absorbed.
4. **Before/after evidence:** both images (or contact sheet)
   in the evidence bundle, same scale/crop, so drift is
   visible; changed pixels = a new candidate needing its
   own verdict (126 §9.4) — an edit never inherits the
   base image's verdict.
5. **Strength/settings recorded** (§3); if the tool exposes
   no seed/strength, `null` + reason, and the edit is
   labelled non-reproducible.
6. Cleanup after generation (120) is its own `cleanup` row
   chained to the generation row — prompt provenance and
   cleanup provenance are never merged into one vague row.

## 7. Verdict separation (PB-D14) and the 129 §3 link

### 7.1 Join to the asset SHA manifest (129 §3)

- The ledger explains **how an image came to be**; the
  129 §3.1 manifest proves **which bytes exist and may
  ship**. Every output that is created/modified/asked to
  integrate gets both: a ledger row here and a manifest row
  there, joined by `output.sha256` + path.
- Hash mismatch between ledger, manifest, and file = changed
  bytes: stop, investigate, new rows in both (129 §3.2);
  never edit a hash to match.
- Neither record approves an asset push; Neonyne's separate
  explicit asset approval still governs (129 §3.3).

### 7.2 PB-D14 separation

| Field | Who writes it | What it can decide |
|---|---|---|
| `reference_status`, `agent_recommendation` | Maker/reviewer agents | Bookkeeping: anchor vs rejected, defect notes, recommendation |
| `user_verdict` | Neonyne only (agents transcribe her stated verdict + pointer, never infer one) | Look/identity PASS/FAIL — final |

No independent art-QC gate exists: an agent marking
`accepted-reference` prepares iteration, it does not pass
art. Elyra's recorded approval (126 header) covers Elyra as
shown for that verdict only; every other cast member, and
every changed-pixel version, needs its own verdict row.

## 8. Elyra/cast iteration — example structure (template only)

No prompts are invented here. Fill from the actual evidence
bundle named in the lane handoff (e.g. the cast/Elyra bundles
under `studio/evidence/`); if a prompt was not saved, the row
says so — it is never rewritten from memory.

```text
Iteration chain for <subject: Elyra | cast member>, role <identity-anchor>
  row ref-<date>-<lane>-001  event: generate
    prompt: <verbatim from evidence file, or "not saved — see evidence ptr">
    model_tool / tool_choice: <as reported> / <one-line why>
    seed/settings: <values or null + unknown_reason>
    input_refs: [<path + sha256 + role>, …] or []
    output: <path + sha256 + bytes>   reference_status: candidate
    user_verdict: NOT RUN
  row ref-<date>-<lane>-002  event: edit   supersedes: null
    edit_instruction: <verbatim>  preserve-list: <31/121 anchors>
    input_refs: [edit-base = output of -001, sha256 …]
    output: <path + sha256 + bytes>   reference_status: candidate
    agent_recommendation: <maker/reviewer note>
    user_verdict: <Neonyne PASS/FAIL + date + pointer, or NOT RUN>
  row ref-<date>-<lane>-003  event: generate (re-roll / new anchor)
    … reference_status: accepted-reference | rejected (+ reason code)
    manifest_row: <129 §3.1 row pointer or pending-integrator>
```

Chain rules: each row points at its base/anchor row; the
packet shown to Neonyne (126 §7) lists the chain IDs so her
verdict attaches to exact hashes, not filenames; a verdict
on `-002` says nothing about `-003`.

## 9. Failure modes, checklist, gates

| Failure | Symptom | Guard |
|---|---|---|
| Prompt from memory | Paraphrased "prompt" that never ran | Verbatim-or-pointer (§3); unsaved = stated unsaved |
| Invented seed/settings | Fake reproducibility | `null` + `unknown_reason`; claim rule (§3) |
| Anchor drift | Two live identity anchors, cast diverges | One anchor per subject+role (§5) |
| Faithful-edit creep | Edit restyles unasked regions | Preserve-list + before/after (§6) |
| Verdict laundering | `accepted-reference` read as look PASS | PB-D14 field split (§7.2) |
| Ledger/manifest split | Hashes disagree, bytes unknown | Join + stop rule (§7.1, 129 §3.2) |
| Rejected-row deletion | Same dead end re-generated | Append-only (§2, §5) |
| Secret/path leak | Token or absolute path in a row | Repo-relative only; gitleaks (129 §3.4) |

**Checklist (per generation/edit batch):** rows proposed in
handoff/evidence · prompt verbatim or honestly unsaved ·
model/tool + choice reason recorded · seed/settings present
or `null`+reason · input refs hashed with roles · output
hashed, manifest row proposed (129 §3) · reference_status +
reason set, one live anchor per role · faithful-edit
preserve-list + before/after for edits · `user_verdict`
left `NOT RUN` unless Neonyne stated one · no secrets/
absolute paths · integrator merge requested, not self-merged.

**Gates IRL1–IRL4 — all NOT RUN 2026-12-28.** Owner: art
lane + integrator; checker: independent code/proof QC for
ledger/manifest mechanics only, look verdict Neonyne (PB-D14).

| Gate | Pass evidence required |
|---|---|
| IRL1 Ledger exists + schema-valid | `image-references.jsonl` merged by integrator; every line parses, required fields present, IDs unique |
| IRL2 Join integrity | Scripted check: ledger `output.sha256` = manifest row = file bytes for a real batch; one mutated fixture is caught |
| IRL3 Faithful-edit drill | One real edit chain with verbatim instruction, preserve-list, before/after evidence, verdict NOT RUN or Neonyne-stated |
| IRL4 Rejection retention | A rejected reference row survives with reason code and is not reused as anchor without a new row |

Until IRL1–IRL4 evidence exists, this file is process only:
no image is reproducible, accepted, or verdict-passed by
virtue of being described here.
