# 05 — Ticket System

> **Precedence:** see `OPERATING-CONTRACT.md` §1 (process authority; exact order there — do not restate). `workflows/BOUNDARIES.md` = playbook/subject ownership only.

> **Eclipsia lock (2026-12-28):** **HD-2D (direction lock 2026-12-28):** detailed 2D cast 256x384, 8-dir guaranteed / 16-dir stretch, isometric 3D town, mobile-only Android, Blazium 0.9.149/GDScript, 12 white shards as separate 2D sprites. Pixel Snapper banned; Unfaker allowed. QC: independent code QC, **no independent art-QC gate**, user (Neonyne) look verdict. Local tools: Blazium + Blender + Git LFS only (machine-local: `~/workspace/tools/blazium`, `~/workspace/tools/blender`, `~/workspace/tools/git-lfs`). Repo layout: `art/ docs/ game/ story/ studio/ tools/ workflows/`. Director: Neonyne —
> he directs, decides identity/publish, and playtests; he does not control
> agents and is never asked to do manual editor/dev steps. The coordinator
> decides agent count, roles, tickets and parallelism.
> Roadmap: `03-ROADMAP-P0-P1.md`. Gates/QC/proof ladder:
> `04-GATES-AND-QC.md`. Playbooks: `09-game-design-studio-process.md`,
> `10-roadmap-studio-process.md`, `27-qa-playtest.md`,
> `29-mobile-only-android.md`, `56-content-authoring-tools-data-design.md`,
> `57-ci-headless-build-test-automation.md`, `58-qc-quality-control.md`;
> roles `01-coordinator-producer.md`,
> `02-design-roadmap.md`, `11-test-qc.md`, `12-performance-release.md`.
>
> Agents have no shared memory between sessions. **The ticket is the
> memory**: if it isn't written in the ticket (goal, scope, criteria,
> evidence), the next agent will guess — and consistency is a hard rule.

---

## Binding ticket model — DECISION (2026-12-28)

**Chosen model: single legacy ticket file** `studio/tickets/P0-P1-TICKETS.md`
(matches existing practice on disk: all tickets live there; no per-ticket
files exist, `studio/tickets/generated/` does not exist). Per-ticket files
and the §2 template extras beyond the mandatory fields below are
**proposal/reference only**, not binding machinery. `tools/studio/new_ticket.py`
is outside studio docs: integrator/tool fixer must update its template to
emit exactly the mandatory fields below (incl. `Lane`, `Budget`, `Touch map`)
or mark it proposal-only; until then do not scaffold per-ticket files as Ready.

**Mandatory fields — every NEW or READY ticket in `P0-P1-TICKETS.md` must
carry each label verbatim (validator enforces these exact labels; legacy
prep tickets without them are historical/not Ready until completed):**
`ID`, `Lane` (Vibe Spike | Studio Production), `Title`, `Status`, `Priority`,
`Owner`, `Reviewer` (independent code QC; art = maker checks + Neonyne look
verdict, no art-QC gate), `Outcome` (player-visible), `Why`, `Scope IN`,
`Scope OUT`, `Dependencies`, `Affected paths`, `Touch map` (allowed |
forbidden | escalation trigger+owner), `Canon/creative constraints`,
`Risks`, `Playbooks/roles/skills`, `Acceptance criteria`,
`Test-first plan`, `Verification commands` (exact; real entry points
`game/tools/run_blazium.sh`, `game/tools/proof_ladder.sh`,
`game/.autoworkconfig.json` where relevant), `Evidence`, `Budget`
(tokens/time/steps cap + reserve for build+independent code QC+digest),
`Rollback/checkpoint`, `Independent review verdict`,
`Final status` (PASS/FAIL/NOT RUN/BLOCKED + reason).
A ticket missing any mandatory field is not Ready and cannot be Done.

## 1. Principles

1. **One ticket, one player-visible goal**, stated in one sentence from
   the player's side ("a fresh tester can dash out of an attack on
   touch"), not task completion ("combat tasks done").
2. **Briefs must name playbook + role.** Find them first via
   `workflows/ROUTER.md` or
   `python3 workflows/find_playbook.py "<task>"`
   (`--grep "<term>"` searches inside playbooks; 120 routes, `--list` shows
   all). Overlap/conflict: `workflows/BOUNDARIES.md` decides the
   owner. Every ticket brief names the
   relevant playbook file(s) in `workflows/` and the owning
   role file(s) in `workflows/roles/`, and turns their
   checklists into ticket items. A brief without playbook + role is not
   Ready (§5). Skills, where relevant, are named the same way.
3. **Disjoint scopes, one integrator** (§4). Parallelism is cheap;
   integration and QC are the constraint.
4. **Evidence closes tickets, not self-report.** Makers never self-QC
   code/proof claims; art follows maker checks + Neonyne look verdict
   (`04-GATES-AND-QC.md` §5).
5. **No invented dates.** Sizes are S/M/L (S = one focused iteration
   chunk, M = several iterations / one track, L = multi-track,
   multi-iteration). A ticket bigger than M is split — hidden
   dependencies live inside big tickets. Estimate, forecast and
   commitment are different things and are labelled as such.
6. **Ticket contract (39 §18):** every ticket carries allowed/forbidden
   paths+tools, budget, exit condition and rollback (template below);
   out-of-scope discoveries queue, missing canon/spec escalates — never
   invent. No ticket starts unless the token reserve covers build +
   independent QC + digest.
7. **Lane label (B pilot, 39 §19):** every ticket is `Vibe Spike`
   (disposable/timeboxed, short form: question, timebox, keep/kill
   signal, expiry; promotion gate before any production use) or
   `Studio Production` (requirement IDs `R1…Rn` each mapped to
   test/capture/evidence). Unlabelled = not Ready. Slice-focus,
   WIP-cap, frozen-tree, isolation and senses-packet rules: 39 §19 /
   `02-OPERATING-LOOP.md` §11.
8. **Touch map + CHANGELOG + playable-by (GiantWaffle discipline,
   `07-BEHAVIOUR-TOUCH-MAP.md`):** allowed/forbidden files/systems and
   escalation named on the ticket; behaviour change gets a CHANGELOG line;
   gameplay tickets name the cycle by which they are playable integrated
   (or labelled spike) — docs-only never closes a gameplay ticket.
9. **Neonyne gates are flagged on the ticket**, never discovered mid-work
   (`04-GATES-AND-QC.md` §2). A ticket carrying a publish/send/spend/
   canon-identity/listening/device/resume step without that exact go is
   BLOCKED on that step.

## 2. Ticket template (PROPOSAL/reference — only mandatory fields above are binding)

```text
ID:            [phase-track-number, e.g. P1-A-03]
Lane:          [Vibe Spike | Studio Production — 39 §19; spike = short
                form question/timebox/keep-kill/expiry, production =
                R1…Rn mapped to test/capture/evidence]
Title:         [player-visible outcome in one line]
Phase / gate:  [P0/P1/P2… + exit criterion this ticket feeds]
Playbook(s):   [REQUIRED — e.g. workflows/29-mobile-only-android.md §2]
Role(s):       [REQUIRED — owner role + reviewer role, e.g. owner 04, QC 11]
Owner:         [one accountable agent/role]   Reviewer/QC: [never the maker]
Priority:      [Critical / High / Normal / Low — §3]   Size: [S / M / L]
Pillar(s):     [which roadmap pillar(s) this serves; none = challenge it]

Goal:          [one sentence, player's side]
Scope IN:      [explicit]
Scope OUT:     [explicit; Won't-list checked]
Disjoint scope:[exact files / scenes / assets this ticket may touch;
                shared files named with their single owner — §4]
Touch map:     [allowed systems/files | FORBIDDEN systems/files |
                escalation trigger+owner — 07-BEHAVIOUR-TOUCH-MAP.md]
Design doc:    [canon §/spec pointer this implements; none = escalate]
CHANGELOG:     [line owed: date/ticket/behaviour before→after/proof, or n/a why]
Playable by:   [cycle/date integrated-playable or spike expiry; senses packet]
Inputs:        [canon section, spec, budgets, reference captures — exact links]
Dependencies:  [named deliverable + owner + needed-by phase; "art" is not
                a dependency, "rigged Elyra v1 (owner: character track)
                before combat-animation integration" is]
Provisional?:  [what may proceed on assumptions (greybox, stub data) and
                what may not — the sentence that makes parallelism safe]
Neonyne gate?: [none / which §2 gate, and whether go is already given
                for this exact action]

Acceptance criteria: [binary, a stranger could mark PASS/FAIL; numbers
                in tables, not adjectives — "telegraph ≥0.45 s in data",
                not "telegraph feels fair"]
Evidence required:   [senses packet for gameplay tickets (39 §19.2):
                replay/walked route + real capture + state/flag dump +
                draws/primitives/frame time + log scan; proof-ladder
                rungs owed: tests, capture, playtest,
                BUILT read-back, device smoke… — 04-GATES-AND-QC.md §4]
Stop conditions:     [gate hit, blocker, scope discovery beyond agreed
                threshold, kill/pivot trigger — when to stop and report
                instead of pushing on]
Budget:        [tokens/time/steps cap + reserve check — 39 §18.2; max
                2–3 repair rounds, then escalate/cut]
Exit / rollback:[binary exit condition; how to undo cleanly if it fails]
Checkpoint:    [state.json/progress-log entry + idempotency key for any
                side-effecting step]

Estimate basis: [comparable work / measured unit cost / assumptions stated]
Actual:         [filled at close: size actual incl. rework/QC — this is
                how the next forecast stops being fiction]
```

Feature/system tickets additionally carry the one-page spec shape:
player purpose, verbs, rules table, feedback, cost/trade-off,
inputs/outputs, edge cases (interrupted, spammed, death mid-action,
backgrounding, legacy save), cross-system interactions, readability
criteria, content demanded (counted anims/VFX/audio/text), tuning targets
+ the observation that would prove them wrong, prototype question +
keep/kill signals. Prototype tickets state: one question, throwaway-or-keep
decided up front, hard timebox, keep-if / kill-if observable signals.

Bug tickets use: title (system + specific failure), severity
(blocker/major/minor/cosmetic) × priority (now/gate/later) as separate
axes, build/tree identity, numbered repro from a stated starting state,
expected (cite ticket/canon) vs actual, evidence (log excerpt, capture,
test that should pin it), regression history. Every escaped bug gets a
regression test before its fix is called done.

## 3. States & priority

### States

```text
BACKLOG ──► READY ──► IN PROGRESS ──► IN REVIEW ──► DONE
              ▲            │  ▲            │
              │            ▼  │            ▼ (rework)
           (re-scope)   BLOCKED ───────► IN PROGRESS
BACKLOG ──► DEFERRED (explicit, revisit condition)   any state ──► KILLED (reason logged)
```

| State | Meaning | Entry rule |
|---|---|---|
| **BACKLOG** | Idea/ticket exists, not yet shaped | Pillar fit noted; new ideas land here, never directly in a cycle |
| **READY** | May start | Definition of Ready complete (§5), incl. playbook + role named |
| **IN PROGRESS** | One owner actively building | WIP limit respected (§4); state tracked by evidence, not self-report |
| **BLOCKED** | Cannot proceed | Blocker + owner + unblock condition + exact ask written on the ticket; float work re-sequenced so tracks don't idle or drift into Won't-list work |
| **IN REVIEW** | Integrated, awaiting independent verdict | Handoff complete: change summary, files touched, how to run/test, captures, known limitations, estimate-vs-actual |
| **DONE** | Closed | Definition of Done complete (§5); reviewer ≠ maker for code/proof |
| **DEFERRED** | Explicitly out of current scope | Revisit condition/gate named; deferred ≠ quietly still in scope |
| **KILLED** | Will not be built | Reason + what was learned logged, so it isn't re-pitched blindly |

Rules: a broken integrated build stops feature work until fixed (build
stability is a feature). Urgent injections that endanger the cycle goal go
to the next cycle unless Neonyne directs otherwise. After Alpha entry, new
features need change control with an offsetting cut; after Beta/content
lock, new content is the same breach. "Mostly done", "done except testing"
and "works on my scene" are not states — the ticket is IN PROGRESS or
BLOCKED, with the gap named.

### Priority

Priority is fix/build **order**, decided by coordinator against the phase
gate — not by who shouted last, and not the same axis as bug severity.

| Priority | Meaning | Examples |
|---|---|---|
| **Critical** | On the critical path or gate-blocking; slip slips the phase | Rig pipeline, camera/occlusion proof, blocker bug on gate path |
| **High** | Needed for this phase's exit gate | Telegraph system, touch multi-touch, dialogue hook proof |
| **Normal** | Phase work with float; can help critical path | Greybox props, second-enemy sketch, SFX hooks |
| **Low** | Could-list; first to cut, never endangers a Must | Cosmetic trails, extra variants, side content |

Within a priority, order by **risk retired earliest** (fun → readability/
camera → pipeline → unit cost → content volume → stability → device
proof), then pillar value. Promoting anything requires naming what moves
down. Musts fit roughly half–60% of capacity; the rest is the buffer that
absorbs estimation error — buffer is held at milestone level, not padded
invisibly into every ticket.

## 4. Disjoint scope rule (how parallelism stays safe)

- Parallel agents are assigned **only to disjoint scopes**: no two
  in-progress tickets may touch the same file, scene, asset set or
  manifest section. The ticket's *Disjoint scope* field is the contract.
- **Shared files get one owner per cycle** — main scene, project settings,
  asset manifest, canon/roadmap docs, shared materials/kits. That owner is
  the **integrator** for that surface; specialists hand off to the
  integrator, who merges into the real game (not a throwaway demo scene,
  unless the ticket is a labelled spike with a keep/kill question).
- **One integrator** merges specialist work into integrated builds at a
  frequent cadence (not big-bang merges). Integrated build stays runnable;
  smoke runs on every build.
- **WIP limits:** cap concurrent tracks to what integration + independent
  QC can absorb. A queue of unreviewed work is inventory, not velocity.
  Starting work is not progress; agent count is not progress.
- **Handoff rule:** the receiver must be able to act **without asking what
  was meant**. A handoff that needs a follow-up question to start was a
  notification, not a handoff. Maker → integrator: summary, files, run/test
  steps, captures, limitations, estimate-vs-actual. Integrator → QC: build
  id, what changed, test results, capture set, criteria to judge against.
  QC → coordinator: PASS/FAIL/NOT RUN/BLOCKED per criterion, defects with
  repro + severity, required rework — not vibes.
- Style/scale consistency is a scope problem too: shared kit, scale
  reference, art bible and reference captures are inputs on every art
  ticket, so parallel makers converge instead of drifting.

## 5. Definition of Ready / Definition of Done

### Ready (ticket may start)

- [ ] Player-visible goal in one sentence; pillar(s) named; Won't checked
- [ ] **Playbook(s) + role(s) named in the brief**; their checklists turned
  into ticket items
- [ ] Scope in/out explicit; disjoint file/asset scope; integrator named;
      touch map (allowed/forbidden/escalation) + design-doc pointer named
- [ ] Inputs linked (canon section, spec, budgets); dependencies named as
  deliverables with owners; provisional-vs-blocked work stated
- [ ] Acceptance criteria binary/testable; evidence rungs owed stated
- [ ] Size S/M/L with estimate basis + assumptions; spike first if novel
- [ ] Reviewer named (not the maker); Neonyne-gate needs flagged (§2 list)
- [ ] Stop conditions + kill/pivot triggers where applicable

### Done (ticket may close)

- [ ] Behaviour implemented **and integrated** into the real game
- [ ] Acceptance criteria each scored PASS/FAIL/NOT RUN/BLOCKED with
  evidence: commands, tree/build identity, counts (tests/asserts),
  capture paths — on the identified tree, log scanned for `SCRIPT ERROR`
- [ ] Visual change inspected in real Blazium-renderer capture (internal;
  sent to Neonyne only on ask; never mock/concept substitutes)
- [ ] Performance implication measured, or explicitly NOT RUN with reason
  (device claims only in the `04-GATES-AND-QC.md` §6 format)
- [ ] Independent review passed for substantial code/proof claims
  (art: maker quality/consistency/scale/budget checks; Neonyne look
  verdict route preserved; no art-QC gate invented)
- [ ] Regression test added for any bug fixed; save/legacy-save path
  checked if flags/format touched; canon oracles checked
- [ ] CHANGELOG line written for any behaviour change (`07` §3);
      NOT RUNs date-stamped with owner/unblock/age (`04` §4 aging rule)
- [ ] Docs/backlog/decision log updated at source (mirror second);
  obsolete material deleted (verified, reported), not archived
- [ ] Remaining limitations disclosed; follow-ups ticketed, not implied;
  estimate-vs-actual recorded

Work missing the Definition of Done returns to the backlog/in-progress —
it is never closed on optimism, and its NOT RUNs are never hidden.

### Change control (any addition, any state)

```text
Change: [addition]  Proposed by: [role]  Phase/gate affected:
Player value / pillar fit:
Cost: design/code/art/anim/VFX/audio/UI/test/docs/integration + perf risk
Offsetting cut (required): [what moves down/out]
Dependency impact: [critical path?]
Verdict: approve / defer / reject + decider + reason
```

## 6. Digest format (one digest, no per-agent spam)

One digest per cycle/gate, in Neonyne's approved shape. Plain words,
explain what changed and why, no jargon walls and no 2–3 word replies.
Progress bars are **counted checklist fractions with denominators** — if
the denominator doesn't exist yet, the bar says so instead of inventing a
percentage. Proof uses icons per check; NOT RUN and BLOCKED are always
shown, never omitted to make the remainder look complete. Screenshots are
sent only when Neonyne asks; the Visual line describes captures either way.

```text
Gate 1A: [▓▓░░ x/2]  Chapter 1: [▓░░░ n/N counted items | not counted yet — P0]
Phase: [P0/P1/P2… + cycle goal in player-visible words]

Done:
- [player-visible states achieved, with build/tree id]

Proof:
- ✅ PASS [check — command/device/build named]
- ❌ FAIL [check — what failed, ticket for the fix]
- ⏳ NOT RUN [check — why, what unblocks it; device/listening/playtest
  stay here until they truly run]
- ⛔ BLOCKED [check — blocker + owner]

Visual: [what real-renderer captures show; sent only if asked]
Review: [independent QC verdict + outstanding rework; art = maker checks
  + Neonyne look route]
Blocked: [blocker, owner, exact ask, what happens if unanswered]
Next: [next cycle goal + size basis: measured unit cost, or
  "unknown until slice" — never an invented date]
Decisions for you: [batched Neonyne-gate asks with options + "you decide"
  route, or "none"]
```

Digest honesty checklist (coordinator, before sending):

- [ ] Every claim traces to evidence (build, test, capture, playtest)
- [ ] PASS/FAIL/NOT RUN/BLOCKED per criterion; no blended verdicts;
  device/listening/playtest verdicts not upgraded from lower rungs
- [ ] Bars/percentages have denominators (Gate 1A x/2, content n/N)
- [ ] Gate 1A and P-phase status both shown until the mapping in
  `03-ROADMAP-P0-P1.md` §1 is approved and recorded
- [ ] Blockers name owner + exact ask; decisions batched, options clear
- [ ] No publish/send/spend/identity/resume step implied without explicit
  go for that exact action
- [ ] Roadmap/docs updated before the digest claims they are; deletions
  reported; cut list / risk changes noted
- [ ] Chapter 1 called "ready" only on gate + playthrough + device proof

## Contract pointer (2026-12-28)

Mandatory fields: binding decision above + [OPERATING-CONTRACT.md](OPERATING-CONTRACT.md) §4 (contract = process authority). `tools/studio/new_ticket.py` now emits the 25 mandatory fields as a proposal scaffold; per-ticket files are still not Ready/authoritative — copy into the single legacy ticket file.
