# 16 — AI Agents Making Games: Orchestration, Coding, Assets, QC

> **Current direction (2026-12-28 lock — wins over older text below):**
> HD-2D detailed 2D cast in an isometric 3D town; Elyra/NPC gameplay
> sprite 256×384, 8 directions guaranteed / 16 stretch; ortho ~9 m,
> 128 px/m town; mobile-only Android; Blazium 0.9.149 + GDScript;
> 12 white crystal shards = separate 2D sprites (not MeshInstance3D).
> Pixel Snapper BANNED; Unfaker allowed (Track B only, ../120).
> QC: independent code QC; no independent art-QC gate — Neonyne's
> look verdict decides art. Draw tiers are single-source in
> [../BOUNDARIES.md](../BOUNDARIES.md) (design ≤120 / target ≤150 /
> ship-block >300) — point there, do not restate as new numbers.
> Renderer: verify-current before quoting (project.godot read
> `gl_compatibility` on 2026-12-28; BOUNDARIES names Mobile primary).
> Local tools only: Blazium + Blender + Git LFS (machine-local
> `~/workspace/tools/blazium|blender`); other tools named below are
> NOT INSTALLED unless a dated record proves otherwise.
> **Owner/precedence:** latest Neonyne direction > canon
> (`../../story/gdd-canon.md`) > BOUNDARIES owner Playbook > this
> role file. Roles own RACI/handoffs; topics own rules/numbers — a
> number here that differs from its topic is wrong by definition.
> Older numbers, directions and snapshots below are
> superseded/historical where they conflict with this header.
> NOT RUN gates: owner is this role; unblock = named evidence
> (in-engine capture / device run / Neonyne verdict as stated).
> **Companion topics (61–120):** 66, 68, 70, 74, 84, 104, 112, 114–120 (agent pipeline incl. sprite cleanup).
> Topic files own the rules/numbers; this role owns RACI/handoffs for them.

> How to run a multi-agent studio that actually ships a game — and how it
> fails when it doesn't. Written for the Eclipsia agent studio: solo
> director Neonyne (does not code, directs from mobile) + coordinator +
> leads + maker/QC subagents, Blazium/GDScript, Android mobile-only (no desktop),
> Chapter 1 first.
>
> **Authority:** this file is a workflow reference, not canon. The master
> directive `../../studio/OPERATING-CONTRACT.md`
> (canon §35) governs process; `gdd-canon.md` governs story/design facts.
> On conflict they win over this file. Note a live conflict the
> coordinator must resolve in every brief, not leave to agents to guess:
> the master directive says pure 2D isometric pixel art, while
> `../README.md` records a 2026-12-27 direction of 3D
> isometric / Blender / pixel-style textures. This document is deliberately
> art-pipeline-agnostic; **the brief must state the current direction
> explicitly** until canon/master are reconciled. An agent that guesses
> the art direction has already failed the ticket.
>
> **Evidence labels:** `[S#]` = external source in §18. Numbers from
> vendor posts and preprints are labelled as such. Budgets/thresholds
> marked *(Eclipsia proposal)* are starting values to calibrate from real
> cycle data, not researched facts.

---

## 0. The verdict in one page

1. **Multi-agent is a topology you must earn, not a default.** It wins on
   breadth-first, decomposable, independently-checkable work (research
   sweeps, audits, disjoint asset batches, parallel test runs). It loses
   on tightly-coupled sequential work where each step's implicit decisions
   must agree — which describes most game code, level layout, and art
   direction [S1][S2][S3].
2. **Parallelise reading and checking; keep writes single-threaded per
   surface.** Many agents may research, search, review, and playtest in
   parallel. One writer owns a file/scene/system at a time; one integrator
   merges. Cognition's updated position, after a year of running Devin,
   is exactly this: multi-agent works when extra agents contribute
   intelligence while writes stay single-threaded [S3].
3. **The dominant failures are organisational, not intellectual.** The
   MAST study (1,642 annotated traces, 7 frameworks) found 14 failure
   modes: system-design issues 44.2%, inter-agent misalignment 32.3%,
   task-verification failures 23.5%. Top modes: step repetition 15.7%,
   reasoning–action mismatch 13.2%, unaware of termination 12.4%,
   disobeying task specification 11.8% [S4]. Translation: vague briefs,
   no stop condition, and weak checking — not "model not smart enough."
4. **Token burn is structural.** Anthropic reports agents use ~4× the
   tokens of chat and multi-agent systems ~15×; token usage alone
   explained 80% of performance variance in their browsing eval — much of
   the multi-agent "win" is simply spending more, in parallel [S1].
   Budget tokens per ticket like money, or the studio pays swarm prices
   for single-agent value.
5. **A game is not done when code compiles; it is done when someone/something
   that didn't build it has played the actual build.** Playtest-loop
   research (Play2Code, Play2Evolve, RSIGame) consistently beats
   single-pass generation because interaction-level failures are invisible
   in code [S6][S7][S8]. Capture in the real renderer + blind playtest
   are QC gates, not polish.
6. **Feeling faster is not evidence.** METR's early-2025 RCT: experienced
   developers took 19% longer with AI tools while believing they were
   20% faster (later follow-up leans the other way but is weak/unreliable;
   METR itself marks the first result dated) [S5]. Measure integrated,
   QC-passed output per cycle — never agent count, lines, or reports.
7. **Maker never self-QCs substantial work** (code, proof claims,
   playthrough, device). Current Eclipsia ruling: art is exempt from
   independent QC — candidate art passing maker quality/consistency/cut
   checks is production-usable, Neonyne's look/identity verdict can
   reopen anything (master ruling 5). This file keeps an art *checklist*
   for the maker; it does not re-impose an art-QC gate Neonyne removed.

---

## 1. Choosing the topology (decision table)

Start from the simplest shape that can work; add agents only when a row
below clearly applies [S9].

| Work shape | Topology | Eclipsia examples |
|---|---|---|
| One sequential, coupled task | **1 agent**, full context, no fan-out | Fix combat state bug; refactor `main.gd` slice; tune dash feel |
| Fixed sequential steps with checkable seams | **Chain with gates** (spec → implement → test → review) | Feature ticket lifecycle §3 |
| Independent questions, answers compressed into a decision | **Orchestrator + parallel readers** | Benchmark ≥3 reference games; engine-API research; audit sweep |
| Disjoint files/assets, shared written spec/bible | **Parallel makers, 1 integrator** | Asset batch from manifest; dialogue for separate NPCs; icon set |
| Generate → critique against clear rubric → revise | **Evaluator–optimizer**, capped rounds | Icon/concept variants; balance table vs targets; copy pass |
| Same task, want confidence | **Voting / independent second opinion** | Reviewer re-derives verdict blind; A/B candidate vs current build |
| Open-ended, unknown subtasks | **Orchestrator–workers**, dynamic split, hard budget | "Why is Briarford flat?" investigation — timeboxed, ends in tickets |
| Coupled writes, shared implicit decisions | **Do NOT parallelise writers** | Two agents editing same scene/system; art + level inventing style separately |

**The Flappy Bird test** (Cognition's example): if you split "background +
pipes" and "bird" between parallel agents, each silently chooses a style
and scale; both can be locally good and jointly incoherent [S2][S3].
Before fan-out ask: *what implicit decisions will each agent make, and
where are they written down so they cannot diverge?* If the answer is
"in the brief / bible / spec, with numbers," fan-out is safe. If the
answer is "they'll figure it out," sequence it under one owner.

**Effort scaling** (adapted from Anthropic's research system [S1]):
simple fact = 1 agent, few tool calls; comparison = 2–4 readers;
complex sweep = more, with divided responsibilities. Never spawn the
roster by habit; count follows the dependency graph. Eclipsia caps from
existing orchestration practice: 1 sequential; 2–5 independent tickets;
~12 only for wide disjoint sweeps — beyond that coordination waste beats
speed. Capacity (16 default, up to 64 on Neonyne's ask) is a ceiling,
not a target.

---

## 2. Roles and ownership (Eclipsia studio map)

Neonyne directs the game (what, verdicts, go/no-go) and never manages
agents. The coordinator owns count, roles, parallelism, tickets, and the
one digest. Standing gates needing explicit Neonyne go: publish/send/
spend, canon/identity, listening/device verdicts, resume-after-stop;
every GitHub push/PR/merge/release/APK upload. Everything else inside
approved scope: decide and proceed.

| Role | Owns | Must never |
|---|---|---|
| **Neonyne** (director) | Vision, identity/look verdicts, gates above, playtest feel | Be asked to code, manage agents, or QC routine work |
| **Coordinator** | Roadmap→tickets, topology choice, integration order, digest, ETA from measured cycles | Serially spawn all QC (bottleneck); report agent count as progress |
| **Lead** (Ground/Level, Combat/VFX, Cast/Audio/UI, Perf/Release/Docs, Writer) | A queue of disjoint tickets; spawns own makers + QC | Edit another lead's surface without sequencing |
| **Maker** (coder / artist / level / writer / audio) | One bounded ticket, evidence pack, honest NOT RUN list | Self-approve; expand scope; claim unrun checks |
| **Independent QC / reviewer** | Verdict on frozen revision vs acceptance; may reject | Fix the work then pass it; review from maker's summary alone |
| **Playtester** (blind) | Play actual build without rubric/code access; report traces + where stuck/bored | Be the maker; read the spec first (destroys blindness) |
| **Integrator** (coordinator or named agent) | Merge in dependency order, rerun proof ladder on integrated tree | Merge unreviewed or stale-revision work |
| **Scout / improver** | Validated findings → tickets with owner + acceptance (max 3 ranked/cycle) | Report-only output; block critical path; implement in another team's domain |
| **Continuity editor** | Canon/voice/knowledge-state check on writer output | Co-write the draft it checks |

Flat dispatch rule (measured Eclipsia bottleneck, studio skill): leads
run top-level in parallel so each can spawn maker/QC; a coordinator that
serially spawns everyone's QC becomes the critical path. Batch QC: one
QC agent per lead pack, all spawned the same turn makers land.

---

## 3. The ticket lifecycle (workflow + gates)

Core loop per master directive: Inspect → Research → Design → Prototype
→ Implement → Test → Capture → Review → Improve. As gates:

| Gate | Entry | Exit (all must be true) | Owner |
|---|---|---|---|
| **G0 Intake** | Idea/defect/roadmap item | Player-facing goal, priority vs Foundation>Core>World>Ch1>Polish, in/out of scope | Coordinator |
| **G1 Spec** | G0 | Binary acceptance criteria; files in/out; dependencies; evidence required; budget + stop condition; current art/engine direction stated | Lead |
| **G2 Challenge** | G1 (non-trivial only) | Independent check: missing acceptance, hidden deps, canon conflict, scope creep, verification gap | Reviewer/planner |
| **G3 Prototype** (risky only) | G1/G2 | One question answered in-engine (greybox/ugly allowed, labelled); keep/kill decision recorded | Maker |
| **G4 Implement** | G1–G3 | Bounded change on owned files only; no silent scope adds (new ideas → backlog) | Maker |
| **G5 Automated checks** | G4 | Static/import/unit/integration/smoke as scoped — commands + output recorded, PASS/FAIL/NOT RUN/BLOCKED each | Maker, scripted |
| **G6 Capture / playtest** | G5 | Real-renderer capture inspected (visual work); blind playtest trace (playable work) | Maker captures; playtester plays |
| **G7 Independent review** | Frozen revision + evidence pack | Reviewer verdict PASS / FAIL with defect list; maker addresses, re-review | QC |
| **G8 Integrate** | G7 PASS | Merged same cycle in dependency order; proof ladder rerun once on integrated tree | Integrator |
| **G9 Digest** | G8 or blocker | One digest: done / proof icons / blocked / next + ETA basis; roadmap/doc06 updated | Coordinator |

Rules that make gates real:

- **No prep-only cycles.** Every cycle integrates ≥1 PASS pack or names
  the exact blocker. Two prep-only cycles in a row = re-scope/split
  tickets, escalate in digest. (Eclipsia-measured failure: 5–8 min
  cycles that only prepared.)
- **Integrate same cycle.** Never wait for all leads; a PASS pack merges
  while other leads continue. Deferred integration hides conflicts until
  they are expensive.
- **Iteration budget: 3 rounds per ticket** (maker↔QC). Round 4 does not
  exist: coordinator re-scopes, splits, reassigns, or brings Neonyne one
  clear choice. Silent loop-until-green is token burn with extra steps.
- **NOT RUN is never PASS.** Any required check not run downgrades the
  verdict and is named. Headless import ≠ renders correctly ≠ Android
  device proof. Each rung of the ladder proves only itself.
- **Frozen revision for review.** QC reviews a named commit/hash/file
  set. If the maker edits during review, the verdict is void.

---

## 4. Ticket sizing and the brief (copy-ready)

Briefs are self-contained: subagents inherit no chat context. A brief
missing any field below is incomplete — send it back before spawning.

```markdown
[Subagent Task] <one-line goal, player-facing>
Ticket: <id> | Lead: <queue> | Depends on: <ids or none>
Current direction: <engine/art/world facts that must not be guessed,
  e.g. Blazium 0.9.149/GDScript; art direction as currently ruled;
  Chapter 1 / Briarford scope>
Read first: <skills by name, canon sections, workflow files, spec paths>
Files you OWN (write): <explicit list>
Files you may READ: <list>   Files OFF-LIMITS: <list>
Acceptance (binary, checkable):
  - [ ] <observable behaviour / number / capture condition>
  - [ ] <...>
Out of scope: <explicit non-goals; adjacent ideas go to backlog, not code>
Evidence required: <commands to run, captures, traces, manifest rows>
Budget: <S/M/L tier §11, max rounds, wall-clock expectation>
Stop conditions: <when to stop and report BLOCKED instead of pushing on;
  gates that need Neonyne go>
Report format: Completed / Why / Files / Validation PASS-FAIL-NOT RUN-
  BLOCKED with commands / Visual evidence / Remaining / Next
```

Sizing rules:

- **One defect list = one maker pass.** Split packs with >3 defects
  *(Eclipsia studio rule)*. A ticket touching >~5 files or >1 system is
  usually two tickets *(proposal — calibrate)*.
- **Acceptance must be falsifiable.** "Combat feels better" is not
  acceptance. "Dash i-frames 120 ms; telegraph ≥0.45 s; ≤6 enemies /
  ≤3 telegraphs in arena; capture at gameplay zoom shows X" is.
- **Name the pattern file.** "Copy the structure of `<existing file>`"
  beats describing a style in prose [S10].
- **Hand over artifacts, not descriptions:** failing log, capture, exact
  paths, repro steps. Agents act on evidence; they hallucinate around
  summaries.
- **State what done is NOT:** out-of-scope list is the cheapest
  scope-creep defence there is (§10).

---

## 5. Handoffs (the seams where multi-agent work dies)

Inter-agent misalignment is ~a third of MAST failures [S4]: information
withheld, clarification not asked, other agent's input ignored, reasoning
≠ action. Handoffs are therefore structured artifacts, not chat prose.

### 5.1 Maker → QC evidence pack
- Frozen revision (commit/hash) + exact file list changed.
- Acceptance checklist with maker's own PASS/FAIL per item + command
  output for each automated check (not "tests pass" — the command and
  its result).
- Captures from the real renderer at gameplay resolution/zoom (visual
  work), before/after for large changes. Internal only; sent to Neonyne
  only on ask. Never mock/PIL/concept substitutes.
- Known limitations + NOT RUN/BLOCKED list, unprompted.
- Decisions made inside ticket scope that QC should know (implicit
  decisions made explicit — the anti-Flappy-Bird move [S3]).

### 5.2 QC → Maker verdict
- Verdict first: PASS / FAIL / BLOCKED, against acceptance items by
  number. No holistic vibes score.
- Each defect: location, observed vs expected, evidence (rerun command,
  capture, mutation result), severity.
- QC reruns checks itself; it does not trust the pack. For validators:
  parse source (never hardcode expected values), mutation self-test must
  fail, read-only. A validator that cannot fail is a tautology, and
  packs relying on one auto-FAIL-prep without burning QC time.
- QC does not fix. Fixes by QC destroy independence and hide maker
  defect rates.

### 5.3 Lead → Integrator
- PASS packs in dependency order, each with frozen revision + QC verdict.
- Conflict forecast: shared files/scenes, merge order, rollback point.
- Integrated-tree proof: which ladder rungs rerun after merge, results.

### 5.4 Coordinator → Neonyne (one digest, no per-agent spam)
Gate 1A + Chapter 1 progress bars, then Done / Proof (PASS/FAIL/NOT RUN
icons) / Visual / Review / Blocked / Next with ETA + basis. Label
version, local vs published, placeholder vs candidate vs production.
Decisions needed: max 3, options prepared with concrete pictures where
look/feel is judged. Roster grouped by lead (maker vs QC, ticket,
status) when reporting studio state — a count without the list is not
status. Blockers needing a gate decision surface immediately; everything
else waits for the digest.

### 5.5 Clarification rule
Failing to ask for clarification is a named MAST failure mode (6.8%)
[S4]. Inside a ticket: if acceptance is ambiguous on a point that changes
the output, the maker asks the lead/coordinator **before** building, or
records the assumption in the evidence pack as an explicit decision.
Guessing silently is the defect; asking is not.

---

## 6. Coding agents: best practice

- **Spec before prompt for anything bigger than a bug fix.** Separate
  deciding from doing: spec/plan reviewed, then implement in a fresh
  context against it. The spec doubles as the review yardstick [S10].
  Keep specs short — heavy up-front specification is its own failure
  mode; one page per system, counts over adjectives.
- **Context files are code.** `AGENTS.md`-style files: build/test/lint
  commands (copy-pasteable), decisions not visible in code, traps
  (generated dirs, version pins — e.g. Blazium 0.9.149 + matching
  templates, never Godot templates), explicit do-nots, definition of
  done. Keep concise, link don't paste. Beware agent-written context
  files: one 2026 study found LLM-generated context files slightly
  lowered success while raising cost >20% — agents obey every line, so
  needless instructions actively hurt [S10]. Prune ruthlessly; when an
  agent repeats a mistake twice, promote the correction to a rule.
- **Small batches, automated proof.** Intent + small diffs + tests/CI +
  review. Fast, deterministic checks first (format, parse/static, unit,
  integration, import, smoke); human/agent review spends attention on
  intent, architecture, canon fit — things machines can't check [S10].
  Flaky tests poison agent loops: fix or quarantine immediately.
- **Tests must be able to fail.** Agents write tautological/hardcoded
  validators (Eclipsia-measured). Require: test fails before fix (bug
  tickets), mutation check on validators, no asserting constants the
  same code defines. QC spot-mutates: break the thing, watch the test
  catch it.
- **Verify engine APIs against the pinned version.** Do not assume
  Godot docs/plugins match Blazium 0.9.149; probe headless CLI/Autowork
  first. MCP/network editor services stay off without security review +
  explicit Neonyne go (master ruling 6).
- **Incremental refactor only.** Map responsibilities → bounded
  extraction → preserve behaviour → tests → validate → next slice. No
  big-bang rewrites for architectural purity; no new dependency,
  framework, or abstraction without lead approval recorded in ticket.
- **Worktree/branch per parallel writer; disjoint files or sequence.**
  Overlapping edits without isolation produce merge soup that costs more
  than the parallelism saved.
- **Security/licence hygiene in every diff:** no secrets/credentials in
  repo, no paid assets/APIs without gate go, free/CC0 only per current
  policy with provenance recorded, secret scan before any milestone
  mirror (which itself needs explicit approval per push).

## 7. Asset agents: consistency is the product

Asset work parallelises well *only* behind a written bible + manifest;
without them, parallel makers manufacture inconsistency at scale — every
banner looking different is the canonical Eclipsia example of this
failure.

Pipeline: **Descriptor → Concept/verdict pilot → Batch makers →
Maker consistency checks → Integrator → In-engine capture → Playtest.**
(Current ruling: no independent art-QC gate; maker checks + Neonyne
identity/look verdict govern. The checks below are the maker's.)

- **Descriptor first:** per-asset spec from lore/canon (what it is, where
  used, size/scale reference, palette/material, silhouette, what it must
  NOT look like). Writers answer asset-detail questions; makers don't
  invent lore.
- **Verdict pilot before batch:** one hero example (character, building
  corner, icon) at final quality, in engine, real camera/zoom, judged
  before 50 variants exist. Concepts must be genuinely different options,
  not one idea recoloured.
- **Style bible as numbers:** pixel density/sprite scale or texel
  density, palette, outline treatment, light direction (neutral midday
  upper-left per current 2D rules), material families, proportion
  references. "Match the style" is not a spec; a reference sheet + values
  is.
- **One asset = one file, stable ID, manifest row:** id, path, variant,
  dimensions/scale, source/tool, licence/provenance, status
  (placeholder / candidate / production — never blurred). Removed IDs
  tombstoned, never reused. Placeholders labelled and deleted after
  replacement, never shipped as final.
- **Technical checks scripted, not eyeballed:** alpha/fringe, trim,
  binary alpha, normal/emissive companions where required (2D route);
  topology/UV/budget/LOD checks (3D route). Script output in evidence
  pack; "looks clean" is not a check.
- **In-context proof:** asset captured in the real scene at gameplay
  zoom, on light and dark backgrounds, beside cast/neighbours for scale
  and style-family check. An asset that only looks good alone on white
  is not done. No baked light/shadow/base where runtime lighting owns it.
- **Provenance + disclosure readiness:** record tool/model/source and
  licence per shipped asset. Platform rules evolve (e.g. Steam requires
  disclosure of shipped pre-generated AI content, dev-tool code help
  treated differently in its 2026 wording) — verify current policy per
  store before launch; this file is not legal advice [S12]. Keeping the
  manifest now is what makes any future disclosure/attestation possible.
- **Batch discipline:** same descriptor template, same references, same
  checks for every maker in a batch; integrator compares the batch
  side-by-side before integration. Drift caught at batch level is cheap;
  drift caught in Chapter 1 is a reset.

## 8. Level, story, audio, UI agents (brief)

- **Level:** Descriptor → greybox → blind playtest → dressing → checks.
  Spatial identity, circulation, landmarks, district logic designed
  before assets placed; decorations never count as fixing ground/layout.
  Parallelise districts only behind a shared layout spec + kit; one
  owner for navigation/collision truth.
- **Story:** Canon check → writer → continuity editor (separate agent) →
  integrator → in-game dialogue playtest. Writers may revise canon within
  dark-fantasy vision, recorded in canon/docs + digest; identity changes
  remain gated. Dialogue is text-only; Chapter 1 dialogue authorised,
  later chapters per current direction.
- **Audio:** Descriptor → concept → compose/SFX → consistency → integrate
  → **Neonyne listening verdict** (agents cannot hear; waveform/levels
  checks are necessary, never sufficient). Listening gate = explicit go.
- **UI:** spec with touch targets, safe areas, scaling, states
  (empty/error/loading) before art; capture on phone aspect at real size;
  icon sets judged as a family side-by-side, one style system.

## 9. QC gates matrix (what proves what)

| Claim | Minimum proof | Not proof |
|---|---|---|
| Code compiles/imports | Headless import + parse, command + output | Agent says so; editor opened once |
| Behaviour correct | Unit/integration tests that fail when mutated | Tests asserting own constants; coverage % alone |
| Game runs | Runtime smoke on integrated tree, error log inspected | Import PASS; desktop-only for Android claim |
| Looks right | Real-renderer capture at gameplay zoom, inspected, before/after | Concept art, PIL mock, asset alone on white |
| Plays right / fun / readable | Blind playtest trace (human or agent) + rubric | Maker playthrough; spec re-read |
| Fast enough | Profile on representative scene; device run for device claims | Desktop FPS; headline 120 FPS aspiration |
| Canon-consistent | Continuity check vs canon sections cited | Writer self-check |
| Safe/licence-clean | Secret scan, provenance manifest, licence check | "Free tool" assumption |
| Ready to publish/send | All above + explicit Neonyne go per channel/version | Milestone reached; previous approval |

**LLM-as-judge caution:** rubric judges show self-preference bias —
favouring own/family outputs, in one study >50% more likely to wrongly
mark a failed objective rubric as satisfied for own output; ensembling
mitigates, doesn't eliminate [S11]. Hence: QC agent ≠ maker, blind to
maker identity where possible, binary rubric items tied to evidence,
scripted checks wherever a script can decide. An LLM verdict is the
weakest rung, used only where no deterministic check exists (look, feel,
continuity) — and there Neonyne's verdict outranks it.

**Automated playtesting, three kinds — don't confuse them:**
1. *Scripted bots / replay traces:* deterministic regression (quest
   completable, door opens, save/load round-trip). Cheap, run every cycle.
2. *LLM/GUI playtester agents:* play the build from screenshots/inputs,
   rubric-blind, produce traces + stuck points. Play2Code reports 66.8%
   rubric pass vs 37.1 pts over single-pass generation [S6]; Play2Evolve
   adds A/B judge rejecting regressions [S7]; RSIGame loops
   explore–diagnose–improve with a quality monitor preserving the best
   checkpoint [S8]. Preprints/benchmarks — directionally strong, not a
   guarantee for Eclipsia; adopt the loop shape, measure locally.
3. *RL playstyle agents* (Ubisoft/EA/King lineage): coverage/balance at
   scale, human-like playstyles [S13]. Powerful, expensive to train;
   overkill until Eclipsia has a stable playable Chapter 1. Scripted +
   GUI-agent + Neonyne playtest is the right ladder now.

Best-checkpoint rule from RSIGame [S8]: always keep the last integrated
PASS build/state restorable; an "improvement" that regresses is rejected
by A/B comparison, not debated. Saturation/regression detection decides
stop vs new stage — loops need an exit that isn't exhaustion.

## 10. Failure catalogue → guardrails

| Failure | How it shows in Eclipsia | Guardrail |
|---|---|---|
| **Scope creep** | Ticket "fix dash" returns dash + skill tree + new region; later chapters built before Ch1 proven | Out-of-scope list; new ideas → backlog/scout max-3; priorities Foundation>Core>World>Ch1>Polish; alpha-style feature freeze per milestone |
| **Token burn** | Swarm on a sequential task; agents re-reading whole repo/docs each spawn; report-only cycles | Topology table §1; budget tiers §11; context diet §11; no prep-only cycles; measure cost per integrated PASS |
| **Step repetition** (MAST #1, 15.7%) | Re-benchmarking settled questions; rebuilding packs from scratch; re-running same failed approach | Cache benchmark/pack results in pack README; copy-forward + delta; retry once with corrected brief, then split/reassign |
| **Unaware of termination** (12.4%) | Polishing past acceptance; loop-until-green; studio never declares blocker | Binary acceptance; 3-round cap; stop conditions in brief; digest names blocker or next ticket |
| **Premature termination** (6.2%) | "Done" at code-written; NOT RUN hidden | Definition of done §3; NOT RUN downgrades verdict; evidence pack mandatory |
| **Incorrect / incomplete verification** (9.1% / 8.2%) | Tautological validators; QC trusting maker summary; mock screenshots | Mutation-tested validators; QC reruns; real-renderer capture only |
| **Disobey specification** (11.8%) | Wrong engine/art direction guessed; canon details dropped | Direction stated in brief; canon sections cited; G2 challenge |
| **Reasoning–action mismatch** (13.2%) | Report claims X, diff does Y | QC reviews diff/frozen revision, not report; evidence = commands/output |
| **Conflicting implicit decisions** | Parallel makers diverge on style/scale/API shape | Bible/spec with numbers; single writer per surface; decisions recorded in pack |
| **Context rot / loss** | Long sessions forget rulings; stale docs contradict current direction | Smallest high-signal context; progressive disclosure (link, don't paste); dated docs, historical labelled; fresh context per ticket from spec [S14] |
| **Self-preference QC** | Maker-adjacent judge passes weak work | Independent, blinded QC; scripted checks first [S11] |
| **Integration deferral** | Five PASS packs, none merged, conflicts compound | Integrate same cycle, dependency order, ladder rerun once |
| **Asset drift / placeholder-as-final** | Batches in mixed styles; greybox shipped | Verdict pilot, bible, manifest status labels, batch side-by-side |
| **Canon drift** | Writer/maker invents lore, identity quietly changes | Continuity editor; canon-change recording; identity gate |
| **Perceived-speed trap** | "16 agents running!" while nothing integrates | Metrics §12: integrated PASS/cycle, rework rate, escaped defects [S5] |
| **Unknown-outcome retry** | Irreversible action (push/send/delete) repeated blindly | Stop, verify state, report; explicit go per publish action; hash/reference-verified deletes |

## 11. Token, context, and cost discipline

- **Budget tiers per ticket** *(Eclipsia proposal — calibrate after
  ~10 measured cycles)*: **S** = 1 agent, single file/system, one pass +
  checks. **M** = maker + QC, ≤3 rounds. **L** = lead pack, parallel
  makers + batch QC, coordinator-approved split. Anything beyond L is a
  milestone, decomposed — never one mega-ticket. Record actuals; a tier
  that repeatedly overruns is mis-sized, not under-funded.
- **Context diet:** brief carries facts, links carry depth. Point agents
  at the exact canon sections/workflow files; do not paste whole GDDs.
  Performance degrades as context grows even before limits ("context
  rot"), distractors hurt disproportionately, focused prompts beat full
  ones [S14]. Skills/workflows loaded by name per ticket, not all always.
- **Cache, don't re-derive:** benchmark results, pack READMEs, decision
  log, declined-improvement ledger with revisit triggers. Re-research
  only on a new question.
- **Script over agent:** validators, captures, status refresh, manifest
  checks run as scripts. An agent re-reading files to confirm what a
  script can assert is pure burn. No polling loops; background results
  arrive on their own.
- **Reporting diet:** roster/ETA snapshot at cycle start, mid only if
  changed, digest at end — max 3/cycle. Heartbeat only if silent
  20–30 min. One digest to Neonyne, no per-agent pings.
- **Stop-loss:** if a ticket burns its budget without a PASS or a named
  blocker, coordinator stops it and re-scopes. Sunk tokens never justify
  more tokens.

## 12. Metrics (is the studio actually working?)

Track per cycle, review in digest; trends beat snapshots.

| Metric | Healthy sign | Red flag |
|---|---|---|
| Integrated PASS packs / cycle | ≥1 every cycle | Prep-only cycles |
| First-pass QC rate | Rising as briefs improve | Chronic FAIL → brief/spec problem, not maker problem |
| Rework rounds / ticket | ≤3, usually 1 | Round-3 habit → tickets too big/vague |
| Escaped defects (found after integrate/playtest) | Falling | QC checking wrong thing |
| NOT RUN count at digest | Named, shrinking | Hidden or growing |
| Token/time per integrated PASS | Stable/falling | Rising with agent count → topology wrong |
| Scope adds per ticket | ~0 (backlog instead) | Creep normalised |
| Time maker-done → integrated | Same cycle | Integration queue growing |

ETA in minutes + cycles, from measured cycle durations and remaining
gate evidence, labelled estimate with basis — never a guess as fact.

---

## 13. Worked example (one Chapter 1 ticket, end to end)

**Goal:** Briarford market fight readable on phone: Elyra + shard form vs
3 enemies, telegraphs clear at gameplay zoom.

1. **G0/G1:** Coordinator tickets under Combat lead. Acceptance: ≤6
   enemies/≤3 telegraphs (canon), telegraph ≥0.45 s, dash i-frames per
   spec, shards visibly assemble (freeze-frame countable), capture at
   phone aspect. Out of scope: new enemy type, balance pass, UI redo.
   Files owned: encounter scene + combat tuning resource. Budget M.
2. **G2 challenge:** Reviewer flags: acceptance lacks fail state (death →
   sanctuary) and perf bound. Spec amended before any code.
3. **G4–G5:** Maker implements, runs import/unit/smoke, records commands.
   One test initially tautological → rewritten to fail on mutation.
4. **G6:** Real-renderer captures before/after; blind playtester (agent)
   plays build, reports telegraph colour blends with market awning —
   invisible in code, exactly why playtest is a gate.
5. **G7:** QC reruns checks on frozen revision, verifies telegraph timing
   from trace, FAILs round 1 on contrast defect only. Maker fixes colour
   value, round 2 PASS. (Art contrast fix is maker-check + capture;
   identity unchanged, so no Neonyne gate needed.)
6. **G8/G9:** Integrator merges same cycle, ladder rerun on integrated
   tree, digest reports PASS with NOT RUN: device perf (named, scheduled
   at device gate — not silently claimed).

Parallelism used: researcher benchmarking telegraph readability in 3
reference games *while* maker built (independent read); QC + playtester
in parallel after freeze. Writers never parallel on the encounter.

## 14. Checklists

### Coordinator — start of cycle
- [ ] Inspect tree/state, roadmap doc 06 STATE, backlog/log, prior QC
- [ ] Pick highest-value safe tickets by priority order; dependency graph
- [ ] Topology per ticket from §1 table; count justified, not habitual
- [ ] Briefs complete per §4 (direction stated, acceptance binary,
      budget + stop conditions); skills named in each brief
- [ ] Leads dispatched flat/parallel; QC slots reserved same-turn as makers land

### Maker — before reporting
- [ ] Only owned files changed; scope adds sent to backlog, not code
- [ ] Every acceptance item self-checked with evidence, not assertion
- [ ] Automated checks run; commands + outputs recorded; NOT RUN named
- [ ] Capture/playtest evidence from real build (visual/playable work)
- [ ] Implicit decisions + limitations written in evidence pack
- [ ] No self-approval language ("final", "done") beyond ticket claim

### QC — verdict
- [ ] Reviewed frozen revision/diff, not maker's summary
- [ ] Reran checks; mutation-tested validators; blind to maker where possible
- [ ] Verdict per acceptance item; defects located with evidence + severity
- [ ] Did not fix anything; round count respected (≤3, then escalate)

### Integrator — merge
- [ ] Only QC-PASS frozen revisions, dependency order, rollback point known
- [ ] Proof ladder rerun once on integrated tree; results recorded
- [ ] Docs/roadmap/manifest updated; status labels honest
      (placeholder/candidate/production, local/published)

### Coordinator — end of cycle / digest
- [ ] ≥1 pack integrated or exact blocker named; metrics §12 updated
- [ ] One digest: bars, Done, Proof icons, Visual, Review, Blocked,
      Next + ETA basis; max 3 decisions for Neonyne, options prepared
- [ ] Gates respected: nothing published/sent/spent, no canon/identity
      change, no device/listening claim without Neonyne go/proof
- [ ] Next dependency-ready tickets spawned, or stop reason pinged once

### Spawn-or-not (30 seconds)
1. Can one agent with full context do this sequentially? → 1 agent.
2. Are subtasks independent *and* implicit decisions written down? →
   parallel readers/makers, disjoint files, 1 integrator.
3. Is checking separable from making? → always: independent QC/playtest.
4. Is the value worth ~an order of magnitude more tokens [S1]? → if not,
   shrink topology or ticket.
5. Is there a stop condition + budget? → if not, do not spawn yet.

## 15. Anti-patterns (stop and fix the system, not the agent)

- Spawning the full roster for a sequential task; agent count as status.
- Parallel writers on one scene/system/style without a written bible.
- Briefs that say "make it good / match style / fix combat" with no
  acceptance, files, or stop condition.
- QC that reads the maker's report and agrees; validators that can't fail.
- Research/scout output with no ticket, owner, or acceptance.
- Re-benchmarking settled decisions; rebuilding packs from scratch.
- Mock/concept/PIL images presented as in-game proof.
- "Done" declared on internal checks; Chapter 1 called ready without
  gate + playthrough + device proof.
- Asking Neonyne to manage agents, code, or routine-QC; or conversely
  deciding identity/publish/spend without the gate.
- Loops with no exit: loop-until-green, polish-past-acceptance,
  heartbeat/report spam substituting for integration.

## 16. What to adopt next for Eclipsia (ranked, small)

1. **Ticket/brief + evidence-pack templates (§4–§5) as the studio
   standard** — cheapest fix for the top MAST failure modes.
2. **Scripted proof ladder + mutation-tested validators** run once per
   cycle on the integrated tree; NOT RUN always named.
3. **Blind playtester slot in every playable milestone** (agent GUI/
   scripted trace now; Neonyne feel verdict at gates), rubric written
   before the build, playtester never sees it.
4. **Asset manifest with provenance + status labels** before the next
   batch, whichever art direction is ruled current.
5. **Cycle metrics (§12) in the digest** for ~10 cycles, then calibrate
   budget tiers and parallelism caps from data instead of opinion.

## 17. Open questions for coordinator/Neonyne (not decided here)

- [O] Reconcile art direction conflict (master 2D vs workflows README
  3D) in canon/master so briefs stop carrying the workaround.
- [O] Token/time budget ceiling per cycle Neonyne is comfortable with —
  sets L-tier size and swarm justification.
- [O] Which playtest layer first: scripted replay traces vs GUI-agent
  playtester, given Blazium headless capture route already proven.

## 18. Sources

Evidence quality: [S4][S5][S11][S13] peer-reviewed/RCT; [S6][S7][S8]
2026 preprints/benchmarks (directional); [S1][S3][S9] vendor engineering
posts (internal evals, labelled); [S2] vendor essay via summaries;
[S10][S12][S14] practitioner/secondary syntheses — verify platform/legal
details at launch.

- [S1] Anthropic multi-agent research system (90.2% internal eval;
  ~4×/~15× tokens; effort scaling), via Simon Willison summary:
  https://simonwillison.net/2025/Jun/14/multi-agent-research-system/
- [S2] Cognition, "Don't Build Multi-Agents" (share context; implicit
  decisions; Flappy Bird), summary:
  https://agentic-reading-list.vercel.app/posts/don-t-build-multi-agents
- [S3] Cognition, "Multi-Agents: What's Actually Working" (writes stay
  single-threaded): https://cognition.com/blog/multi-agents-working
- [S4] Cemri et al., MAST — "Why Do Multi-Agent LLM Systems Fail?"
  (1,642 traces, 14 modes), guide + notes:
  https://failuremodeweekly.com/guides/why-multi-agent-systems-fail
  https://github.com/benchflow-ai/awesome-evals/blob/HEAD/notes/articles/mast-why-multi-agent-llm-systems-fail.md
- [S5] METR early-2025 RCT (19% slower, felt 20% faster; dated, follow-up
  weak): https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/
- [S6] Play2Code / PlaytestArena, GUI playtesting agents (66.8% rubric
  pass): https://arxiv.org/abs/2605.28258
- [S7] Play2Evolve, playfulness as feedback, A/B judge:
  https://ai.info/paper/playfulness-as-feedback-for-agentic-game-development-2611.33457
- [S8] RSIGame, explore–diagnose–improve + best-checkpoint monitor:
  https://ai.info/paper/rsigame-autonomous-agentic-game-development-with-recursive-self-2609.39045
- [S9] Anthropic, "Building Effective Agents" (workflows vs agents,
  five patterns): https://learn-anthropic.pages.dev/en/articles/engineering/building-effective-agents
- [S10] Working with AI coding agents (context files, spec, task sizing):
  https://sokurenko.dev/practices/ai-coding-agents/
- [S11] Self-preference bias in rubric-based LLM judging:
  https://arxiv.org/pdf/2604.06996v3
- [S12] AI-generated game assets: IP + platform disclosure (secondary,
  verify current store policy): https://blog.promise.legal/ai-generated-assets-game-ip-disclosure/
- [S13] Ubisoft La Forge CARMI, RL human-like playstyles for automated
  play-testing: https://ar5iv.labs.arxiv.org/html/2211.17188
- [S14] Context rot synthesis (degradation with length, distractors,
  focused prompts): https://upsolve.ai/blog/context-rot

Internal Eclipsia sources: master directive
`../../studio/OPERATING-CONTRACT.md`;
orchestration `(historical orchestration note — dead path removed)`
(note: its GitHub auto-upload line is superseded by master ruling 2 —
explicit approval per push); autonomous-studio skill
`(historical studio skill — dead path removed)`
(flat dispatch, batch QC, validator template, no prep-only cycles);
workflows 09/10 for GDD/roadmap gates.
