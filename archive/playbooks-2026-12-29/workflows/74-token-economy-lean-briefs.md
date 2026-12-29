# 74 — Token Economy & Lean Briefs (agent cost without quality loss)

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: token/context cost of agent work — brief size, context inheritance, step/tool-output budgets, fan-out cost decision, cost-per-accepted-work measurement. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = this file; unblock = body evidence.

**74 resolution:** Accessibility IN SCOPE — never list it as excluded in briefs; lean briefs still carry lock line + gate owner. **D24–D28 audit sync (2026-12-28):** the lock line a brief carries is a pointer to BOUNDARIES/LEDGER, never a restated stale fact — briefs must not re-teach 12 floating shards, chest core/ear units, Sword/Scythe as live forms, a hard RAM cap, or border/story-flag load gating; the live pointers are idle 0 crystals (D24), D25 locked refs, Dual daggers only (D26), RAM guides not caps (D27), no borders/open soft gating (D28). Token budgets in this file are agent-cost budgets, unrelated to D27 device RAM guides — never conflate the two in a brief.

## 0.1 HARD RULE — 10M-token reserve: stop everything, upload everything (Neonyne, 2026-12-28)

**When 10M tokens are left, stop everything and upload everything to
GitHub then.** This overrides continuous improvement loops, max
parallelism, and any in-flight ticket plan; it is not a PB-D lock
(BOUNDARIES carries only a pointer here).

- **Check usage regularly:** coordinator checks remaining tokens at
  every cycle/digest boundary and before any wide fan-out, and reports
  the remaining figure in the digest. Never plan work that spends into
  the 10M reserve — the reserve exists to pay for the stop, the
  commit/push, and the final handoff itself.
- **At the threshold (≤10M left):** stop all loops (studio cycles,
  Playbook review/fix, tool search/install), spawn nothing new, and
  let in-flight workers finish only what is needed to leave files in a
  committable state — no new scope, no "one more pass".
- **Then commit and push all to GitHub** (no force-push; redacted
  gitleaks before push, per standing mirror rules), and report what
  was pushed (commit hash, branch) in the final digest.
- **Asset-scope conflict — confirm at threshold:** the standing rule
  is *do not include/push 2D or 3D assets without Neonyne's approval*,
  which conflicts with a literal reading of "upload **everything**".
  At the threshold, confirm asset scope with Neonyne before including
  any 2D/3D assets in the upload; the non-asset commit/push proceeds
  regardless, and unapproved assets are held locally and named in the
  final digest, never silently pushed or silently dropped.

## 0. Verdict in one page

**We do not have an output problem, we have a resent-context problem.**
[Observed] House (no textures): 1 agent, 51m50s, **7,883,306 tokens —
99.5% input**. Tree: 4 agents, 26m09s, **9,284,487 tokens — 99.2%
input**. The model writing is nearly free in this accounting; what we
pay for is re-sending everything the agent has seen, on every step.

Cost model [derived]: `total input ≈ Σ context_size(step)` over all
steps. A 250k-token context over 30 steps = 7.5M input before any new
content. Three multipliers, in order of leverage:

1. **Starting context** — a worker forked from the main chat inherits
   the whole conversation (observed first turns ~260–520k input).
   Every later step re-pays it. **Fresh isolated worker + lean brief
   is the single biggest lever.**
2. **Step count** — each tool call / render-inspect loop / retry
   re-sends the full context. Batch work into scripts and parallel
   tool calls; cap iteration passes.
3. **Context growth per step** — whole-file reads, raw logs, big
   images, verbose handoffs permanently enlarge every future step.

Rules that follow: **briefs carry paths, not contents; scripts print
verdicts, not logs; returns are compression, not transcripts; fan-out
buys time/breadth, never efficiency; measure cost per accepted
artefact, not per attempt.** Quality guard: a saving that raises
rework/escapes is not a saving (§9).

## 1. Diagnosis — where Eclipsia tokens actually go

| Sink | Evidence | Fix (§) |
|---|---|---|
| Forked transcript inheritance | House solo still 7.88M; first-turn inputs 260–520k observed | §3 fresh workers |
| Long single-agent loops | 52 min house, 3 render passes, 1,599-object script iterations | §5 step caps, batching |
| Whole Playbook reads | Playbooks run 600–1,600 lines (~8–20k tokens each); reading 3 = up to ~60k added to *every* subsequent step | §4 read slices/cards |
| Raw tool output | Build logs, file listings, grep dumps stay in context forever | §6 verdict scripts |
| Images re-sent | Each preview render inspected enters context and is resent; unchanged re-views pay again | §6 contact sheets |
| Handoffs into main chat | Every subagent report lands in coordinator context and is resent for the rest of the session | §7 capped returns |
| Fan-out duplication | Tree 3 variants = 3× context + coordinator; +18% tokens for −50% time vs house [Observed] | §8 fan-out decision |
| Research breadth | 3-track research per Playbook is our default even for narrow questions | §8 effort tiers |

[Sourced] This matches external evidence: agents ≈4× chat tokens,
multi-agent ≈15×; token use alone explained ~80% of BrowseComp
variance in Anthropic's reporting. Context also *degrades* quality as
it grows ("context rot") — lean is not only cheaper, it is sharper.

## 2. The cost equation agents must internalise

```
ticket cost ≈ Σ over agents Σ over steps (system + brief + history + tool results)
```

- Adding 10k tokens of context at step 1 of a 30-step ticket costs
  ~300k input. Adding it at the last step costs ~10k. **Front-load
  decisions, back-load detail; never front-load bulk.**
- One extra agent = one extra full context stream. One extra
  coordinator layer = another stream that mostly re-reads summaries.
  **Layers are taxed; keep depth ≤2** (coordinator → workers) unless
  the middle layer genuinely decomposes disjoint scopes.
- Output tokens are <1% of our observed totals. Do not optimise by
  making agents terse in reasoning/output while feeding them bulk
  input — optimise input first. (Returns to coordinator are the
  exception: they become coordinator *input*, §7.)

## 3. Fresh workers, lean briefs (biggest lever)

### 3.1 Spawn hygiene [Proposal, verify per platform]

- Workers start **fresh/isolated** wherever the platform allows; the
  brief is their whole world. If a spawn path forks the parent
  transcript, do not use it for production workers — route through a
  short-lived coordinator whose context is only the ticket, or accept
  and record the fork tax in the ticket budget.
- Never paste conversation history, canon, or Playbook text into a
  brief. Pass **paths + section anchors + the 3–7 facts that decide
  this ticket**. The worker reads slices (§4) only if needed.
- Shared stable prefix (same instructions/tools/order across workers)
  maximises prompt-cache hits where the backend supports caching
  [Sourced: cached input reads at ~0.05–0.1× price on major
  providers; prefix must match exactly, volatile content last].
  **Verify, don't assume:** check cached-token reporting if exposed;
  until measured in Muse, caching is [Unknown], not a plan.

### 3.2 Lean brief template (target ≤300 words + paths)

```text
TASK <id> · <one-sentence objective + what it enables>
READ FIRST <playbook §sections only, via finder> · <exact file paths>
FACTS <≤7 bullets: locked decisions, numbers, ruled-out approaches>
SCOPE write: <paths> · read-only: <paths> · do-not-touch: <paths>
DONE WHEN <verifiable: command + expected result / capture / counts>
BUDGET agents ≤N · tool steps ≤N · render passes ≤N · return ≤N words
STOP <blocked triggers: report NEEDS_CONTEXT/BLOCKED, don't guess>
RETURN verdict + files + evidence paths + PASS/FAIL/NOT RUN + next step
HANDOFF studio/handoffs/<task-id>.md (detail there, not in brief/return)
```

39 §7 owns the full brief contract; this is its lean form. If a brief
needs more than ~300 words, the missing piece usually belongs in a
file the worker can slice-read, not in the brief.

**Handoff-file pointer (mr-mak adoption, 2026-12-28):** the brief's
only handoff content is the `HANDOFF studio/handoffs/<task-id>.md`
line above (39 §7.1). Worker writes/updates that file; coordinator/QC
slice-read it. Never paste the handoff, a prior report, or transcript
into a brief or return — that re-spends the tokens the file saved.
Portable-skills extraction likewise points to
`129-studio-knowledge-handoffs-portable-skills.md`; briefs name the
pointer, they do not re-teach the method. Gate: NOT RUN until a lean
brief + `studio/handoffs/` file pair is measured under §10.

### 3.3 Worked example — house, lean version

Old shape [Observed]: forked context, solo, open-ended quality-first,
52 min, 7.88M. Lean shape [Proposal]: fresh worker; brief = objective,
reference image path, Playbooks 03 §silhouette + 41 §budgets (slices),
output paths, tri/draw budget, **max 3 render passes, one contact
sheet per pass**, return ≤200 words + preview path. Expected saving
is a hypothesis to A/B (§10), not a promise: target ≥50% fewer input
tokens at equal acceptance.

## 4. Reading discipline — slices, cards, indexes

- **Finder first, then sections.** `find_playbook.py "<task>"`, then
  grep headings (`grep -n '^#' file`) and read only named sections.
  Whole-Playbook reads are banned for production tickets unless the
  ticket *is* editing that Playbook.
- **Search before read:** `grep -rn "symbol" dir` → read ±30 lines.
  [Sourced] Exact-definition reads vs whole matching files measured
  95.4% fewer tokens in one practitioner test; SWE-agent capped file
  views at 100 lines and search at 50 results.
- **Playbook brief-cards [Proposal]:** every Playbook gets a ≤30-line
  card at top (verdict, hard numbers, gates, section map). Agents
  read card + one section. Scout adds cards opportunistically when a
  Playbook is next edited — no big-bang rewrite (that itself burns
  tokens).
- Canon/master: cite section numbers, read that section. Nobody
  re-reads all of canon per ticket; continuity tickets are the
  exception and say so in the brief.
- Re-reading a file already in context is pure waste: note path +
  one-line outcome in the working ledger instead.

## 5. Step discipline — batch, script, cap passes

- **One script, many operations.** A Blender/GDScript/Python script
  that builds + validates + renders + prints a verdict replaces
  10–30 tool calls, each of which resends context. [Sourced]
  Programmatic tool use cut one complex-research eval 43,588 →
  27,297 tokens (−37%) by keeping intermediates out of context.
- **Parallel tool calls** for independent reads/searches in one step.
- **Iteration caps in brief:** default ≤3 visual passes for a model
  (blockout → refine → final), ≤2 fix cycles after QC FAIL, then
  re-scope/escalate (39 repeated-failure rule). Quality-first means
  passes are *decisive* (contact sheet, named defects), not numerous.
- **No polling:** status checks, `ls`/`cat` confirmation loops, and
  re-running passing commands are taxed steps. Trust exit codes +
  verdict lines; verify once at the end.
- **Check-before-make:** search parts library / existing scripts /
  prior artefacts first (03 reuse ladder). Regenerating what exists
  is the most expensive token of all.
- Retry only transient failures, with cap; spec errors return
  BLOCKED (39). A retry re-pays the whole context.

## 6. Tool-output & image discipline

- Commands print **verdicts**: `PASS/FAIL + counts + first failure +
  artefact path`. Full logs to disk; read slices only on failure.
  Use `head/tail/grep -c/--stat/-q` before raw dumps. [Sourced]
  Concise vs detailed tool responses measured 72 vs 206 tokens;
  stale-observation masking halved cost on SWE-bench Verified;
  context editing cut 84% in a 100-turn search eval.
- Truncation must say what was omitted and invite a narrower query —
  silent truncation causes re-reads (double pay).
- **Images:** one contact sheet per pass (iso/front/east/back in a
  single image), smallest legible resolution, crop to the defect.
  [Sourced] Vision cost scales with pixels (~¼ cost at half
  dimensions). Numeric checks first (dims, tri counts, hashes,
  pixel-diff) — vision only for look questions. Never re-send an
  unchanged image.
- File writes: write once, edit surgically; don't cat back what you
  just wrote.

## 7. Returns & coordinator hygiene

- Worker return **≤1–2k tokens** [Sourced: Anthropic distilled-return
  practice], large artefacts in files with paths. Digest to Neonyne
  is one message; per-agent spam also permanently taxes main context.
- Coordinator context holds: decision, ticket map, verdicts, blockers,
  next step — not worker transcripts. Extract decisions to the ledger
  file, then let detail go.
- Long-lived coordinator/main threads: compact at natural boundaries
  (cycle end), preserving decisions/paths/verdicts/open blockers
  [Sourced: compaction ~100k→2–3k in SDK example; lossy — preserve
  list is mandatory]. Short workers: never compact, just finish.
- Handoff format is fixed (39 §7 RETURN) so coordinator never needs
  a follow-up clarification round-trip — each round-trip resends
  both contexts.

## 8. Fan-out decision & effort tiers

Fan out only for **decomposable breadth**: variants, research tracks,
independent QC/tests, disjoint files. Keep single-agent:
sequential/shared-state work, integration, debugging one system,
canon/identity decisions. [Sourced] Matched-budget study: multi-agent
+80.8% on parallelizable tasks, −39…−70% on sequential planning;
returns turn negative once single-agent success >~45%. Parallel
writers on one artefact = incoherence + rework tax (Cognition).

Effort tiers [Proposal — calibrate with §10 data]:

| Tier | Shape | Caps |
|---|---|---|
| Quick check | 1 agent, no spawn | ≤10 tool calls, answer + source |
| Standard ticket | 1 fresh worker | brief ≤300w, return ≤1k tok |
| Model/asset | 1 worker (+QC if substantial) | ≤3 render passes, contact sheets |
| Variants | 2–3 workers, disjoint | shared brief prefix, one synthesis |
| Research Playbook | 2–3 tracks + 1 writer | track returns ≤700w, no recursion |
| Wide sweep | >3 workers | coordinator justification in ticket |

Model tiering [Proposal, if platform exposes choice]: strongest
model for decomposition/canon/integration/final QC; cheaper/faster
for extraction, variants, mechanical edits, first-pass checks;
escalate on verifier failure. [Sourced] Model upgrade beat doubling
token budget in Anthropic's stack; routing retained 95% quality at
large cost cuts on chat benchmarks (not agentic coding — transfer
with care).

## 9. Quality guard — cheaper per accepted, not per attempt

- Metric is **tokens per accepted ticket/asset** (39 §13), with
  first-pass QC rate, rework rate, escaped defects alongside. A lean
  change that drops first-pass acceptance is rejected even if raw
  tokens fall.
- Never save tokens by cutting: independent QC on substantial code,
  deterministic validators, real-renderer captures for visual work,
  citation checks. Save by making each of those *one decisive pass*
  with shaped output.
- Lean briefs must still carry locked facts (canon numbers, colour
  law, budgets) **as pointers to BOUNDARIES/LEDGER D24–D28**, not as
  copied values that go stale: a brief quoting a superseded shard
  count, hard RAM cap, or border rule is a defect even if it is short. Omitting a deciding fact causes a wrong artefact +
  full redo — the most expensive outcome. Lean ≠ vague (39 §7).

## 10. Measurement & gates
**Gates (2026-12-28): NOT RUN;** owner = 74 playbook maker (this file); checker = independent code QC (PB-D14, art = user); unblock = named evidence here.

Record per ticket (ledger): agents, steps/tool calls, input/output
tokens if exposed, wall-clock, verdict, rework. Review per cycle:
cost per accepted ticket by tier; fork tax (first-turn input);
return sizes; render passes per asset.

A/B before standing caps [Proposal]: next comparable prop done lean
(fresh worker, §3.2 brief, §5 caps) vs house/tree baseline
(7.88M solo / ~2.8M per tree worker). Adopt caps only if acceptance
holds.

Gates (all NOT RUN until measured):
- TOK1 fresh-worker spawn path verified (first-turn input ≪ fork)
- TOK2 lean brief template in ticket system + used on a real ticket
- TOK3 A/B prop: ≥50% input reduction at equal acceptance
- TOK4 return-size cap compliance sampled in a cycle digest
- TOK5 cost-per-accepted-ticket reported for one full cycle
- TOK6 Playbook brief-cards on the 10 most-read Playbooks

### 10.1 Vibe-coding B pilot — cost side (Neonyne approved 2026-12-28)

Mechanics owned by 39 §19. Cost rules for the one-cycle pilot:
fresh-context executors with lean brief + exact Playbook sections +
external checklist, never a dumped coordinator context; WIP capped by
review capacity (research ≤4, code 2–3 lanes) because unreviewed
parallel output is spent tokens, not progress; research only to unblock
a named ticket, prevent duplication, or on Neonyne's ask, ending in a
change/no-change/ticket decision; report tokens per **accepted** ticket
plus rework rounds and review-queue age (39 §19.4), never agent/model/
page counts. 10M-token reserve hard rule (§0.1) unchanged. Gates VB1–VB5 NOT RUN. Lean briefs still
carry touch map + playable-by (`studio/07-BEHAVIOUR-TOUCH-MAP.md`) —
cutting them is false economy (rework/escapes, §9).

## 11. Sources

- Anthropic, Effective context engineering for AI agents —
  https://www.anthropic.com/research/effective-context-engineering-for-ai-agents
- Anthropic, How we built our multi-agent research system —
  https://www.anthropic.com/engineering/multi-agent-research-system
- Anthropic, Writing effective tools for agents —
  https://www.anthropic.com/engineering/writing-tools-for-agents
- Anthropic, Context management / context editing —
  https://claude.com/blog/context-management
- Anthropic prompt caching docs —
  https://platform.claude.com/docs/en/build-with-claude/prompt-caching
- Anthropic compaction docs —
  https://platform.claude.com/docs/en/build-with-claude/compaction-threshold
- Cognition, Don't build multi-agents —
  https://cognition.ai/blog/dont-build-multi-agents
- Kim et al., multi-agent matched-budget study —
  https://arxiv.org/html/2512.08296
- MAST failure taxonomy — https://arxiv.org/abs/2503.13657
- SWE-agent — https://arxiv.org/abs/2405.15793
- Observation masking study — https://arxiv.org/pdf/2508.21433
- RouteLLM — https://arxiv.org/abs/2406.18665
- Code-graph token test (practitioner) —
  https://www.im-khang.com/blog/coding-agent-tokens-code-graph/

Honest limits: provider caching/compaction numbers are API-level;
whether Muse exposes/uses them per spawn is [Unknown] until TOK1
measures it. External ratios (15×, 84%, 95%) are other people's
evals — directionally strong, locally unproven. House/tree are
n=2 baselines. No quality claim is made for lean shape until TOK3.
