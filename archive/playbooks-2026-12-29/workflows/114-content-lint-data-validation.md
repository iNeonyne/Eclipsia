# 114 — Content Lint & Data Validation

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: content-lint contract (schemas/reference checks). Neighbours: 56 authoring/data, 66 flags, 40 testing, 57 CI. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 114 maker; unblock = body evidence.

## 0. Verdict
[Proposal] Content errors are build errors. A broken flag,
missing dialogue node, or dead objective fails lint in the
author's cycle — not in a player's save.

## 1. Rules
- Schema per content type (quest, dialogue, item, enemy,
  objective 98, sanctuary 95): required fields, ID law (56),
  enum closure; unknown field = error, not ignored.
- Reference integrity: every flag read has a writer, every
  dialogue choice target exists, every objective completable
  in order (main-chain law), every reward/item ID resolves
  (71/101); dead flags reported, never silently kept.
- Canon locks as lint [Canon]: colour-law tags, plaza
  corruption ban, reveal timing (no creator/entity leak
  before finale), Nia/Maren locked beats — violations fail.
  Identity locks (LEDGER D24–D26, BOUNDARIES PB-D2/D4/D5,
  reconciled cycle 19) lint as decided: idle crystal count 0,
  no ear units, no chest/side core (spine core back-only),
  purple scarf + inside lining (<15%) only on Elyra; black cloth
  gloves with gold trim kept (PB-D3); halo H0–H4 story-permanent
  (D17 — content lint rejects heal/rest halo-repair flags).
- Errors are agent-fixable: file, ID, field, expected, found,
  suggested fix (56); lint runs headless in CI (57) and
  pre-integrator, same command both places.
- Save-compat check: schema change ships migration or fails
  (20); golden saves lint clean.

## 2. Chapter 1 slice
Second Bowl chain + Ch1 dialogue + flags lint clean; seeded
broken reference must fail.

## 3. Ticket checklist
Schemas + ID registry · reference checker · canon-lock rules ·
CI wiring · seeded-error drill · migration check.

## 4. Gates (NOT RUN)
NOT RUN as of 2026-12-28; unblock = evidence named below.
CL1 schemas + reference integrity enforced; seeded broken ref/dead flag fails lint · CL2 canon locks fail violations (colour/plaza/reveal-timing/locked beats; blue/navy allowed PB-D4, purple crystals/RED-telegraph violations rejected) · CL3 same lint command headless in CI (57) + golden saves clean/migration present. Owner: 114 maker, independent code QC. NOT RUN.

## 5. Worked examples (illustrative; §1/§4 win on conflict)

Placeholders in `<…>` are filled from the owning files (56 ID
law, 66 flags, 98 objectives, 95 sanctuary, 71/101 rewards);
this file invents no IDs, fields, or enum values of its own.

### 5.1 Seeded broken reference (CL1)
1. In a throwaway copy of Ch1 content, break one reference on
   purpose — e.g. point a dialogue choice at
   `<dialogue_node_id_that_does_not_exist>`, or read
   `<flag_id>` with no writer anywhere (66).
2. Run the lint command exactly as CI runs it (57). Expected:
   non-zero exit and an agent-fixable error naming file, ID,
   field, expected, found, and suggested fix (§1) — not a stack
   trace, not a warning that still exits clean.
3. Restore the content, re-run, expect clean. Both outputs are
   evidence (§7); a drill that only shows the clean run proves
   nothing about the checker.

### 5.2 Dead flag vs missing writer (CL1)
These are different defects and lint reports them differently:
- **Read with no writer** — content waits on a flag nothing
  sets: hard error, the beat/objective can never fire.
- **Written with no reader** — a dead flag: reported (§1), never
  silently kept; the fix is wiring a reader or removing the
  writer in the author's cycle, with the report as the record.
Collapsing both into one generic "flag problem" message fails
the agent-fixable requirement, because the fixes are opposite.

### 5.3 Canon-lock violation (CL2)
Seed each class in turn and confirm lint fails it: a colour-law
tag violation, plaza corruption content (banned [Canon]), a
creator/entity reveal placed before the finale, a change to a
Nia/Maren locked beat. Blue/navy content is allowed (PB-D4) and
must lint clean — a canon rule that also rejects allowed content
is itself a defect. Purple-crystal and RED-telegraph violations
are rejected (§4); white crystals and RED telegraphs stand on
both sides of the identity conflict and keep failing violations.

### 5.4 Identity locks (CL2)
Content touching Elyra identity lints against the decided locks
(LEDGER D24–D26 / PB-D2/PB-D4/PB-D5): idle floating crystals = 0, ear units
absent, chest/side core absent, spine core back-only, Dual
daggers combat-only, Sword/Scythe paused, gloves/halo as §1.
Lint also rejects MC state claims in content metadata that mark
Elyra final/integrated/look-PASS without a CURRENT/verdict
pointer (cycle 20: candidate, look NOT RUN, final art 0), and
requires derived/procedural direction/frame provenance where
121/135 require it. Lint encodes the
owner files (BOUNDARIES/121) by reference — it never invents a
local identity variant.

### 5.5 Schema change with a golden save (CL3)
Add/rename a required field in a schema, then lint the golden
saves. Expected: either a migration ships with the change and
the golden saves lint clean after it, or lint fails (20 owns
save-compat). "Old saves are probably fine" without the golden
run is CL3 NOT RUN, however small the schema change looks.

## 6. Failure modes

| Failure | Symptom | Root cause to check first | Gate |
|---|---|---|---|
| Unknown field ignored | Typo'd field silently drops content behaviour | Schema treats unknown as ignorable instead of error (§1) | CL1 |
| Reference checked one way only | Dialogue target exists, but objective chain dead-ends | Objective order/completability (98, main-chain law) not checked alongside existence | CL1 |
| Reward/item ID unresolved at runtime | Quest completes, reward missing | 71/101 IDs not part of reference integrity | CL1 |
| Dead flags accumulate | Flag registry grows, nobody knows what is live | Written-no-reader not reported, or report ignored without record | CL1 |
| Canon rule over-rejects | Allowed blue/navy (PB-D4) content fails lint | Colour-law rule written broader than the lock | CL2 |
| Lint invents identity | Content fails/passes against a local identity variant | Lint hard-codes identity instead of referencing BOUNDARIES/121 (§5.4) | CL2 |
| Error not agent-fixable | Author cannot locate/fix from the message | Missing file/ID/field/expected/found/suggested-fix (§1) | CL1 |
| Local/CI command drift | Passes locally, fails (or worse, passes) in CI | Two lint invocations instead of one command both places (57) | CL3 |
| Migration skipped | Golden save breaks after schema change | Schema shipped without migration or golden-save run (20) | CL3 |
| Seeded drill only shows clean run | Checker claimed working, never seen failing | §5.1 both-outputs rule not followed | CL1 |

## 7. Evidence template (copy per ticket; gates stay NOT RUN until filled)

```text
114 evidence — <ticket> — <date> — maker: <name> — independent QC: <name, not maker>
Tree/commit: <hash>   Lint command (verbatim, same local + CI 57): <command>
Content scope: <Second Bowl chain / Ch1 dialogue / flags / other>
CL1 schemas + references: <schemas covered per content type;
  ID registry source (56)>  Seeded-error drill: <what was broken,
  failing output, restored clean output — both attached>
  Dead-flag report: <flags reported and disposition>
CL2 canon locks: <seeded violations per class and lint result;
  allowed blue/navy clean check; identity locks D24–D26 checked
  by reference to BOUNDARIES/121>
CL3 CI + saves: <CI run reference for the same command;
  golden saves linted <list/source 20>; migration present or N/A
  with reason>
Verdicts: CL1 <PASS|FAIL|NOT RUN> CL2 < > CL3 < >
  (a PASS needs the seeded failure above it on record; clean-only
  output leaves the gate NOT RUN)
```
