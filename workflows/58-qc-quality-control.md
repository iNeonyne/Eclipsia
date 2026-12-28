# 58 — QC: Quality Control (Independent Inspection + Acceptance Gates)

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.
>
> **Summary card (long file, >800 lines):** covers — 1. Verdict in one page; 2. QA vs QC vs testing — why this file exists beside 27; 3. Independence: maker–checker and the LLM-judge problem; 4. QC entry: frozen subject, criteria, acceptance vs done; 5. Inspection method: Fagan, size caps, perspectives, checklists; 6. Automated QC: validators, lint, and their limits; 7. Visual QC: goldens, capture matrix, contact sheets; 8. Build QC: BVT + last known good; 9. Defects: severity, priority, triage, lifecycle; 10. Coverage: 100% inspection vs sampling. Read the BOUNDARIES-owned sections for your ticket first; gates marked NOT RUN: owner = this playbook's BOUNDARIES owner, unblock = run the named proof and record evidence.


Researched 2026-12-27, three parallel tracks (QC theory/inspection science ·
game-industry QC practice · automated + agent/AI + visual/asset QC),
synthesised by one writer. Direction: Eclipsia is a **3D isometric,
pixel-textured, dark-fantasy action RPG, mobile-only Android** (Neonyne
locks 2026-12-27), Blazium 0.9.149 (Godot 4.8 line), agent studio — AI
agents make code/art/models, **makers never self-QC substantial work**,
verdicts are **PASS / FAIL / NOT RUN / BLOCKED**, Neonyne gates
publish/identity/device/listening. Canon/master directive win on conflict.
Excluded, never researched here: localization, accessibility, marketing,
monetization.

**Labels:** `[Sourced]` supported by a cited source in §19 ·
`[Proposal]` Eclipsia recommendation/starting threshold, **not measured** ·
`[Verify]` must be confirmed in Blazium 0.9.149 / on device before being
claimed. Several game-QC and multi-agent sources are vendor/practitioner
summaries of primary research; where a number arrives via a summary this
file says so, and the number is directional until the primary is checked.

**Boundaries — who owns what.** This Playbook owns the **QC decision
system**: what enters QC, who may judge it, what evidence counts, how
defects are classified/triaged, when work PASSes/FAILs/is BLOCKED, and how
escapes change future gates. It does **not** re-own: QA/playtest method +
proof ladder (27), test-writing craft (40), asset budgets/import contract
(41), CI/headless automation mechanics (57), release steps (35), balance
numbers (48), art direction (30). §11A owns the art-QC decision system
(maker conformance + proof-claim QC + Neonyne look verdict; no art-QC
gate) — model/validator catalogue stays in 41 §16. Role 11 (test/QC) is the *who*; this file
is the *how*. Where a gate below needs a budget, the budget owner wins.

---

> **Environment-fit pointer (2026-12-28):** 04 §"Making the 3D environment
> fit the detailed 2D cast" owns environment↔cast cohesion (gates EF1–EF9,
> all NOT RUN, proposals until A/B + Neonyne verdict). This file owns verdict method; EF9 A/B evidence (locate/silhouette/perimeter ΔL*/blind belongs-vs-pasted) is recorded here, but art has no QC gate — maker conformance + Neonyne look verdict decide.


## 1. Verdict in one page

QC is not "test more." QC is the discipline that stops the studio lying to
itself at speed. The famous broken launches (Cyberpunk 2077, Batman:
Arkham Knight PC, Anthem — §11.4) were **not detection failures**: the
bugs/state were known internally and governance overrode the signal, fake
slices substituted for pipeline proof, and the weakest shipping
configuration was under-tested or hidden `[Sourced]`. An agent studio has
the same failure mode with different pressure: cycle speed instead of a
ship date, a mock/concept/editor-only capture instead of a fake E3 demo.
This Playbook exists to make that override impossible to do silently.

**The twelve QC rules** (each developed below):

1. `[Sourced]` **Maker never gives the QC verdict** on substantial work.
   Maker self-checks and declares known limitations; an independent
   checker judges the frozen subject (§3).
2. `[Sourced+Proposal]` **No QC entry without a frozen subject +
   pre-written criteria.** Missing entry evidence = **BLOCKED**, not
   informal review (§4).
3. `[Sourced]` **Deterministic first, judge last.** Anything code can
   check is checked by code; agent judgement only for what code cannot
   judge (§6).
4. `[Sourced+Proposal]` **Cap QC unit size.** Code ≤200–400 changed
   lines per review; hero/unique assets judged individually; batch caps
   for props/screenshots/criteria (§5).
5. `[Sourced]` **Preparation first, adjudication second.** Independent
   findings recorded before seeing maker's conclusion or other verdicts
   (§5).
6. `[Sourced+Proposal]` **Assign perspectives, not generic review** —
   player / adversarial-tester / integrator / performance / continuity
   (§5).
7. `[Sourced]` **BVT gates everything; QC stays on last known good.**
   A build that fails build-verification is rejected; no feature QC or
   milestone claim from it (§8).
8. `[Sourced+Proposal]` **PASS is bounded.** Subject/version, criteria,
   evidence, defects, NOT RUN items — always stated. PASS never implies
   uninspected areas, device feel, listening, identity, or publish
   readiness (§13).
9. `[Sourced]` **Severity ≠ priority, always separate fields** (§9).
10. `[Sourced+Proposal]` **Coverage follows risk + homogeneity.**
    100% of critical checks; sampling only for large homogeneous batches
    from a proven pipeline; failed sample = containment, never resample
    until pass (§10).
11. `[Sourced]` **Verify every fix independently**, including adjacent
    regression. Maker's "fixed" is not closure (§9).
12. `[Sourced+Proposal]` **Track escapes; change the process when
    defects repeat; don't tamper after single points** (§15).

**Evidence strength order** `[Sourced]`: (1) deterministic
validators/tests that cannot be talked into passing, (2) fixed-condition
captures vs independently approved goldens, (3) independent QC agent
briefed to falsify against binary criteria with evidence it generates
itself, (4) taste judgement last, never alone, and identity/look verdicts
stay Neonyne's.

---

## 2. QA vs QC vs testing — why this file exists beside 27

ISO 9000:2015, as cited by ASQ: **quality assurance** = "part of quality
management focused on providing confidence that quality requirements will
be fulfilled"; **quality control** = "part of quality management focused
on fulfilling quality requirements" `[Sourced]`. The working split: QA
examines whether the **system of work** deserves confidence (preventive,
process); QC examines whether a **specific output** meets its
requirements (detective, product). ASQ treats QC as a subset of the wider
QA system. **Testing** is one QC evidence-gathering method — executing the
product under specified conditions — not a synonym for QC; inspection can
examine requirements, designs, code, scenes, models, and documents before
anything runs `[Sourced]`.

| Function | Question | Eclipsia home |
|---|---|---|
| QA | Will our way of working reliably produce acceptable work? | Playbooks, ticket templates, maker/QC separation, pipelines (27 + studio) |
| QC | Does **this** build/scene/model/batch meet its stated requirements? | **This file (58)**: inspection, acceptance gates, verdicts |
| Testing/playtest | What happens when it runs / a fresh player plays? | 27 (proof ladder, playtest protocol), 40 (test craft) |

Game-industry vocabulary worth adopting `[Sourced]`: **FQA** (functional
QA — "does the game work as intended?", against design) vs **CQA**
(compliance QA — "will the platform holder accept it?", against platform
requirements). For Eclipsia: FQA = works as designed; CQA = Google
Play/Android accepts and keeps it (§11.3). "Plays fine on the POCO" is an
FQA statement, never a store-ready statement. The embedded-vs-central
split at named studios (e.g. Paradox: embedded testers in the dev team,
central QA bringing long-term + fresh perspective) maps onto maker checks
vs independent QC — an embedded checker who helped design the feature is a
maker for QC purposes, however labelled `[Sourced]`. Quality ownership,
metrics, risk, and release readiness stay inside the studio
(coordinator/QC lead) even when inspection capacity scales by spawning
agents: outsourcing execution is fine, outsourcing the verdict is not.

**Does not transfer:** ISO certification/audit bureaucracy. Eclipsia needs
confidence for Neonyne and future agents, not regulator evidence.

---

## 3. Independence: maker–checker and the LLM-judge problem

### 3.1 Why separation works, and when it is theatre

Fagan inspection's reader is not the author because the author reads what
was meant, not what is present, and searches for confirmation `[Sourced]`.
The same applies with more force to agents: a QC agent that inherits the
maker's reasoning inherits the maker's blind spots. Maker–checker value
lives in the **independence details**, not headcount `[Sourced]`:

- **Fresh context** — artifacts/diff/evidence, not the maker conversation.
- **Different instructions** — find what's wrong / falsify the claim, not
  finish or improve the task.
- **No maker rationale/report/self-assessment** in the QC brief (see
  verbosity/sycophancy below). If provided, QC ignores and flags it.
- **External evidence the checker generates itself** — re-runs validators,
  renders its own captures. Self-correction without external feedback
  frequently degrades performance (Huang et al., ICLR 2024, via summary);
  a generator paired with a sound external verifier vastly outperformed
  LLM self-critique in reported plan-verification work `[Sourced, via
  summary]`.
- **Blocking authority** — advisory QC has no teeth. Proposer ≠ approver
  enforced by process, not handbook.
- **Ideally different model family.** Correlated error is measured: when
  two models both err, they land on the **same wrong answer ~60%** of the
  time vs ~33% random baseline (ICML 2025, 350+ models, via summary)
  `[Sourced, via summary]`. **Unanimity of same-model agents is one
  correlated prior wearing several badges, not proof.** Debate rounds add
  little beyond majority voting (Choi et al. 2025, via summary); spend
  agents on independent evidence + one strong checker, not sequential
  debate where later agents anchor on earlier verdicts.
- A practitioner A/B (single team, 100 tickets — weak evidence, direction
  only): adversarial checker in fresh context, required to open external
  evidence, caught 34/100 defects at gate vs 11/100 intrinsic self-review
  `[Sourced, weak]`.

A second agent **helps** when it brings new information (runs code, opens
files, renders capture), checks written criteria, is briefed
adversarially, and can block. It **rubber-stamps** when: same context,
sees maker's confident rationale, asked "is this good?", advisory only,
or same-model votes are read as verification.

### 3.2 LLM-judge biases QC must design around

A QC agent is an LLM judge and inherits measured biases `[Sourced]`:

- **Position bias:** same-quality pairs swapped — judge consistency was
  GPT-4 65.0%, GPT-3.5 46.2%, Claude-v1 23.8% (Zheng et al. MT-Bench
  2023, via summaries). Newer frontier judges show much smaller bias on
  natural pairs, but not proven on same-quality pairs where bias hides.
  **Rule:** variant comparisons are pairwise with **order swapped**;
  win counts only if both orders agree; inconsistency = tie. Variants
  blind-labelled, order randomised per judge.
- **Verbosity bias:** a padded zero-information answer fooled weaker
  judges 91.3%, GPT-4 8.7%. **Rule:** maker's report length/confidence/
  formatting earns nothing; exclude it from the brief.
- **Self-preference:** judges favour own-family outputs (~10% GPT-4,
  ~25% Claude-v1 higher win rate in MT-Bench, inconclusive there; later
  work shows models recognise own outputs and preference tracks
  recognition, via summaries). **Rule:** same-family maker+checker =
  stated lower confidence; criteria/evidence carry the verdict, not
  taste.
- **Style/sycophancy:** formatted/confident output preferred; verdicts
  flip when given detailed (even wrong) reasoning. **Rule:** evidence
  first, structured verdict after; no maker reasoning upstream.

**Making judges reliable** `[Sourced]`: decompose into **3–7 binary/
ternary criteria** with pass/fail/borderline examples instead of 1–10
scores (higher agreement, debuggable failures); pairwise beats absolute
scoring for A-vs-B; **reference-guided** judging (golden/spec attached)
is far more reliable than reference-free; calibrate against a labelled
golden set before gating; beware raw agreement when one label dominates
(an always-pass judge: 90% agreement, κ=0, catches nothing). Pin judge
model+prompt/rubric version; recalibrate on change.

`[Proposal]` **Seeded-defect calibration:** maintain a small golden set of
known-good and known-bad subjects (flipped normals, wrong pivot/scale,
off-palette, broken quest flag, invariant break). Every QC
brief/model/rubric change must catch the seeded defects at a stated rate
before its PASS gates real work; catch-rate is reported alongside
verdicts. Planted defects must be as hard as real ones or calibration
flatters.

**Limit:** MT-Bench agreement (GPT-4 judge 85% vs human–human 81%) is for
chat helpfulness, not 3D art or game feel. No sourced evidence LLM judges
agree with humans on isometric art direction. QC judges **conformance to
written spec/rubric**; beauty/identity/fun stay playtest (27) + Neonyne.

---

## 4. QC entry: frozen subject, criteria, acceptance vs done

- **Acceptance criteria** = item-specific ("does this ticket do the right
  thing?"); **Definition of Done** = shared quality bar ("built
  properly?"); **Definition of Ready** = entry conditions for starting
  work. A ticket finishes only when it meets acceptance criteria **and**
  DoD `[Sourced]`. Criteria must be binary enough that a non-maker can
  answer yes/no from evidence. "Looks good / feels polished / matches
  style" are not criteria unless paired with references, measurable
  bounds, or a named owner verdict.
- **Entry criteria** (conditions to officially start QC) and **exit
  criteria** (conditions to officially complete it) are ISTQB-standard
  practice; running out of time is an exit condition only if stakeholders
  explicitly accept the risk `[Sourced]`.

`[Proposal]` **Eclipsia QC entry checklist** (all required, else BLOCKED):

1. **Frozen subject:** exact files + version/hash/build identity. QC
   judges that subject; if it changes mid-QC, verdict resets.
2. **Pre-written criteria:** acceptance criteria + applicable DoD items +
   budget/spec version cited (41 for assets, 48 for balance, etc.).
3. **References/goldens attached** where judgement is comparative.
4. **Evidence route named:** which validators/tests/captures/device runs
   decide which criteria.
5. **Maker self-check done + known limitations declared**, including
   maker's own NOT RUN list. (Self-check is entry hygiene, not QC.)
6. **Scope boundary:** what is explicitly not being judged.

`[Proposal]` **Four gates, kept distinct:** QC entry → QC exit
(independent verdict, defects logged, NOT RUN explicit) → integration
entry (PASS or accepted pass-with-required-fix, no unresolved S1) →
owner/release exit (Neonyne device/listening/identity/publish gates where
applicable). **BLOCKED** = cannot judge (entry evidence/access missing).
**NOT RUN** = required check not performed. Neither converts silently to
PASS, and adjacent PASSes never upgrade them (desktop PASS ≠ device;
visual PASS ≠ budget; spec-compliant audio ≠ listening).

**Milestone acceptance** borrows publisher-gate machinery `[Sourced]`:
written deliverables before the milestone starts (features, content
counts, performance thresholds, defect ceilings — not "alpha quality"), a
named non-maker reviewer, **rejection with reasons** (FAIL cites the
criterion), cure/resubmission with stated regression scope, partial
acceptance carrying missing items explicitly. Alpha/beta/RC have no
industry-standard criteria — Eclipsia publishes its own per chapter.
**Deemed acceptance does not transfer:** Neonyne's silence is never a
publish/identity/device/listening go.

---

## 5. Inspection method: Fagan, size caps, perspectives, checklists

### 5.1 What inspection evidence actually says

Fagan (IBM, 1976): planning/entry check → overview → **individual
preparation** → inspection meeting → rework → follow-up; roles moderator/
author/reader/tester; meeting logs defects, does not redesign `[Sourced]`.
Later research: **90–95% of defects are found in individual preparation**;
the meeting adds ~5–10% and mainly removes false positives. For an agent
studio: **parallel independent preparation is the engine; discussion is
adjudication.** Follow-up matters because roughly **one fix in six** may
be wrong or introduce a new defect `[Sourced]`.

Effectiveness, honestly `[Sourced]`: published inspection detection is
often quoted 60–90%, but single-company reports occupy the high end. A
fitted distribution (Briand et al.) gives most-likely **~57%** for both
design and code inspection (wide ranges: design 25–84%, code 19–70%), at
lower effort per defect than testing (~1.5 vs ~6 staff-hours most-likely)
but ~15% of project cost in historical settings. Informal PR review is
far weaker as pure defect removal (~15–30% in one synthesis; denominators
differ across studies — directional only). Modern review also does
knowledge transfer/design discussion (Bacchelli & Bird: only ~14% of 570
Microsoft review comments were defect comments) — valuable, but do not
count it as defect removal.

**Size/speed cliff** `[Sourced]`: SmartBear/Cisco (~2,500 reviews, 3.2M
lines): detection drops sharply beyond **~200–400 lines** per review and
~300–500 lines/hour; sessions ≤60–90 min. Caveat: SmartBear sold review
tooling and its 70–90% yield claim conflicts with the 15–30% informal
range — use it for the **cliff**, not the yield. Fagan's historical rates
(~100–125 statements/hour preparation) say the same thing slower.

`[Proposal]` **Eclipsia translation:** "lines/hour" becomes **subject
size per QC assignment** — changed lines/files, asset count, scene
complexity, captures to inspect, criteria count. Defaults: code review
≤400 changed lines (split larger work; architecture/save/progression/
combat-system changes get Fagan-like multi-perspective inspection
regardless of size); hero/unique assets individual; prop batches capped
with item-by-item verdicts for sampled items (§10). Agent analogues of
fatigue are context overload, priming, batch blindness (later items
inspected shallower), and thumbnail-only evidence — cap batch size,
require full-size/in-context evidence.

### 5.2 Directed reading beats undirected reading

Checklist-based, scenario/defect-based, and perspective-based reading
(PBR) all beat ad hoc review; exact rankings vary by experiment (PBR
+21–30% individual detection in NASA-context studies; ~35% more defects
for scenario-based in some experiments; one UML study found PBR ≈
checklist individually) `[Sourced]`. The robust conclusion: **assign
different defect-seeking directions**, don't ask everyone to "review
generally."

`[Proposal]` **Eclipsia QC perspectives** (substantial work gets ≥2):

- **Player:** understand, navigate, fight, recover, progress?
- **Adversarial tester:** break it — soft-lock, duplicate, disappear,
  corrupt state, illegal transitions, boundary values (§12).
- **Integrator:** scene fit, naming, scale, streaming, collision,
  animation, dependency rules.
- **Performance:** cost on target Android tier (budgets owned by
  08/29/41/52; QC checks conformance + evidence).
- **Continuity/identity:** canon, colour law, cast/style family
  (conformance only; identity verdict is Neonyne's).

### 5.3 Checklist science

Expert failures are often skipped known steps, not ignorance (Gawande).
Good checklists: short (aviation guidance ~5–9 items, <1 minute),
precise, tested in real conditions, focused on "killer items," used at
defined pause points, revised from escapes, with someone authorised to
stop the line `[Sourced]`. Evidence is mixed in an instructive way (WHO
surgical checklist complications 11%→7% before/after; Ontario mandate
across 200k+ operations ~no improvement) — a checklist nobody pauses for
does nothing. Inspection checklists: keep ~10–20 most-violated items,
add for recurring escapes, prune stale, automate what's mechanical
(Cohen's rules via SQRBOK) `[Sourced]`.

`[Proposal]` Agent-specific rule: **evidence pointers, not bare ticks.**
Killer items cite file/hash, capture, test output, scene path, device
result, or explicit NOT RUN. An agent fluently claiming every box is the
checklist failure mode. Style items a linter can check never belong on a
human/agent checklist.

---

## 6. Automated QC: validators, lint, and their limits

**Two-stage asset gate** `[Sourced]`: Stage 1 spec conformance — Khronos
glTF-Validator on every GLB (JSON report archived as QC evidence;
`numErrors > 0` fails; specific warnings may be escalated). Stage 2
studio budgets — tris, draw calls/materials, texture size/VRAM, UV
integrity, bones/influences, naming/manifest — because a spec-valid file
can still carry 150k polygons. Budgets are per asset class from 41 +
device profiling, **never copied from web examples**. Blender-side
validators follow the same rule-id pattern (stable IDs, severity per
project, global→type→asset rules) catching naming, non-manifold,
over-skinning before engine entry `[Sourced]`.

Rules `[Sourced+Proposal]`:

- **QC re-runs validators independently**; maker's report is not evidence.
- **Verify the gate itself:** known-bad fixtures per rule, run when the
  validator changes; pin validator version. A validator that has never
  failed on a fixture is NOT RUN, not PASS.
- **Tiering:** fast tier (seconds–minutes: lint, unit, validators,
  diff-scoped checks) gates every change; deep tier (capture matrix,
  fuzz soak, device) at milestone gates, off the critical path.
  Pre-commit hooks must be fast or they get bypassed; enforcement lives
  in the pipeline/CI (57), hooks are convenience.
- **Lint earns its place** (Google Tricorder logic): blocking rules need
  near-zero effective false positives; review-level checks tolerate ≤10%
  "not useful"; track per-rule acted-on vs ignored — ignored >10% →
  fix, demote, or delete `[Sourced]`. GDScript: `gdlint`/`gdformat
  --check`/`gdparse` + typed GDScript + engine check-only/import are
  static gates (40 owns craft). **Suppression comments are QC findings**
  — silencing a sensor instead of fixing is a defect class.
- **Limit, stated plainly:** validators check the file against
  spec/budget, "not against your intentions." A valid, in-budget,
  wrong-in-context asset passes validators and must still fail capture/
  integration QC. Automated PASS + visual FAIL and visual PASS + budget
  FAIL are both real verdicts; neither half waives the other.

## 7. Visual QC: goldens, capture matrix, contact sheets

Visual regression = capture → pixel-compare vs approved baseline → fail
beyond tolerance → diff image. Two tolerances: per-pixel colour threshold
(pixelmatch default 0.2) and how many pixels may differ (ratio commonly
0.01) `[Sourced]`. Hard lessons `[Sourced]`:

- **Determinism is the whole game:** freeze animation/time/data/seed,
  mask dynamic regions. "The hard part is making two screenshots of an
  unchanged page come out identical."
- **A loose budget hides real change:** a missing 24×24 icon is 0.063%
  of a 921,600-px frame — invisible under a 1% budget. Threshold 0 is
  noise (1-step colour change flagged 9,516 px). A 1-px global shift
  out-diffs a real regression: **neither pixel-diff nor SSIM knows what
  matters** (strict SSIM 0.99 flagged 20.8% of unchanged pages in one
  benchmark).
- **Diff = change detector + review**, never quality verdict: "The tool
  cannot tell whether a change is good."
- Anti-patterns: visual-testing everything (pick few key views), unmasked
  dynamics, **blind baseline update** (overwrites goldens with bugs
  included), visual tests instead of functional assertions.

`[Proposal]` **Eclipsia visual QC contract:**

- **Deterministic capture or NOT RUN:** fixed camera matrix, seed,
  time-of-day/weather, animation frame, resolution, renderer/settings,
  masked dynamics (particles, counters, damage numbers), and a **capture
  manifest** (scene, camera transform, seed, frame, renderer/driver,
  build/commit). A capture without manifest is not QC evidence. Goldens
  are per-renderer/per-device-class; desktop capture never clears device
  visual verdict.
- **Region/component goldens over full-world frames:** character at fixed
  pose, prop contact sheet, UI screen, one plaza vista. Few, key,
  maintained. Tight per-region thresholds; **diff clusters reviewed
  regardless of global ratio** (concentrated small diff = missing part).
  Report changed-pixel count/ratio at stated threshold + SSIM + diff
  image.
- **Maker never updates own golden.** Golden update = QC approval with
  before/after/diff attached. Diff failure = "changed, needs independent
  review," never auto-FAIL of quality and never auto-update.
- **No single beauty shot.** Asset evidence = validator report +
  **true-scale contact sheet** beside reference figure (framed-to-fill
  hides scale errors; true-scale exposes them) + **silhouette sheet**
  judged at small tile size + turntable frames for hero/character (the
  back is "where problems live"; neutral clay pass separates geometry
  from texture) + in-context isometric capture at gameplay angle
  `[Sourced practice, Proposal adoption]`. Maker-chosen angle/lighting
  is a known hiding place; QC renders/inspects from the fixed matrix
  itself.
- Headless capture behaviour (dummy renderer vs Xvfb/real renderer,
  settle frames + `frame_post_draw`, shipped-renderer match, non-zero
  exit on failure) must be **verified once on Blazium 0.9.149 and
  recorded** `[Verify]` — Godot blog results do not transfer across
  fork/version/driver by assumption (57 owns mechanics).

Asset checklist split `[Sourced+Proposal]`: **validator checks**
(budgets, applied transforms scale=1/rotation=0, pivot vs class rule,
bbox vs spec, n-gons/non-manifold/zero-area/loose/flipped, UV presence/
overlap, texture size/format, naming regex, LOD presence/ratios,
collision presence/cap, manifest) vs **capture QC** (silhouette at
gameplay size, scale vs reference, palette/style consistency vs set
sheet, in-engine shading artefacts, back/underside, in-context fit,
day/night readability) vs **Neonyne-gated** (identity, art direction,
final look). Mark imported checklist items applies/does-not-apply with
reason, or agents cargo-cult checks and miss real ones.

---

## 8. Build QC: BVT + last known good

**Build Verification Test (BVT)** = fixed, small, deliberately shallow
checks run on **every** candidate build to decide whether it is stable
enough to hand to testers at all; failing BVT rejects the build before
anyone spends deep effort on it (ISTQB: validates integrity, core
functionality, stability, testability of each new build) `[Sourced]`.
Even Xbox certification runs BVTs first to confirm the submission is "in
a sufficiently testable state." Known BVT failure mode is growth — a
check added per embarrassment until it rivals the regression suite and
nobody waits for it. Keep it small and **identical for every build**; it
hunts a broken *build*, not a broken *feature*.

`[Proposal]` **Eclipsia BVT** (automated where possible, 57 owns
mechanics): import/parse clean → headless boot + scene smoke → new game
→ core loop minutes (move, fight, dash, form swap) → save/load
round-trip → sanctuary respawn → no script errors in log (scrape stderr;
never trust a single exit code as proof) → no immediately visible
blockers in fixed captures. Manual game BVT guidance is ≤20–45 min;
automated core should be minutes.

**Last Known Good (LKG) discipline** `[Sourced]`: if a build fails BVT,
QC does not move to it and remains on LKG; downstream work never bases on
unvalidated code+data. For an agent studio this is the highest-value
import in this file: agents burn large work on broken builds.
`[Proposal]` Rules: BVT fail = build rejected, **no feature QC, no
verdict screenshots, no milestone claim from that build**; failing check
narrows cause to changes since LKG; **every QC verdict names build/commit
identity + device tier (or "desktop only") + spec/criteria version +
evidence. A verdict about an unnamed build is void.**

Test-type naming `[Sourced]`: "tested" without a type is meaningless.
Each gate names required types from: smoke/BVT (every build), functional
(per feature), regression (adjacent systems + fixed-defect retest),
destructive/boundary (per system, §12), compatibility (device tiers,
§11), performance/soak (sustained session, §11), compliance (Play/
Android checklist, §11). Types that don't apply (multiplayer load,
anti-cheat) are recorded N/A with reason — pretending coverage is the
defect. Automation boundary: automate repetitive/deterministic (BVT,
menu nav, save/load cycles, perf capture per build); judgement stays
with inspection/playtest.

## 9. Defects: severity, priority, triage, lifecycle

**Severity ≠ priority** — the single most repeated rule in game QC
`[Sourced]`. Severity = how bad for the player (reporter/QC assigns,
near-objective). Priority = fix order (triage decision: severity ×
frequency × exposure × milestone risk × fix cost/risk). Rare unreachable
crash = high severity, low priority; title-screen typo before a demo =
low severity, highest priority.

`[Proposal]` **Eclipsia severity anchors** (S1–S4; five tiers max, use
consistently):

- **S1 blocker:** crash/hang, soft-lock, save corruption/loss,
  main-quest progression block, Play-rejection defect,
  identity-breaking defect in hero content. **Blocks acceptance; makers
  cannot waive.**
- **S2 major:** major feature/form/scene broken, no reasonable workaround
  (e.g. weapon form broken, sanctuary respawn broken).
- **S3 moderate:** partial failure or visible quality defect, workaround
  exists, bounded impact.
- **S4 minor/cosmetic:** small visual/audio/polish defect, no gameplay
  effect.

Add **frequency** (always/often/sometimes/once) as its own field.
**Every defect gets severity, frequency, owner, and target build/gate —
unowned defects are untriaged, not backlog** `[Sourced]`.

**Triage is a decision process, not a fixing/voting session**
`[Sourced]`: four questions only — reproduces? how severe? how urgent
vs everything else? who owns it? Pre-sort so clear cases aren't
re-litigated; QC lead validates + sets severity, coordinator sets
priority against milestone; nobody debugs in triage. Agent-studio form:
coordinator/QC triage pass per cycle, same questions, same outputs.
**Ship policy written before it's needed:** severity/priority
definitions, triage owner, filing template, known-shippable list (§13).

**Filing standard** `[Sourced]`: build identity, device/tier, numbered
repro from known state, expected vs actual, frequency, severity,
regression flag, evidence (capture/clip/log/save). Keep required fields
few or filing quality collapses. Lifecycle: Open → Confirmed → In
Progress → Fixed in build → **Verified** → Closed. **"Fixed" is not
"verified"** — maker fixing and QC verifying on a named build (including
adjacent regression) are separate states; this is makers-never-self-QC at
defect level. QC assigns severity + recommends priority; coordinator/
owner decides final fix order where schedule/identity/release is at
stake.

**Defect record for prevention** `[Sourced+Proposal]` (ODC-lite): subject
+ frozen version, finder + QC perspective, severity/priority/frequency,
class (missing / incorrect / extraneous), **introduced-in** (design/
code/model/texture/rig/scene/data/build), **found-in** (maker check/QC/
integration/playtest/device/owner), trigger/evidence, fix + follow-up
verification, prevention action (validator/checklist/template/ticket-rule
change, or "isolated — no process change"). Without introduced-in/
found-in, escape metrics (§15) cannot be computed honestly. (Do not cite
the untraceable "ODC reduces escapes 25–40%" claim.)

---

## 10. Coverage: 100% inspection vs sampling

Factory acceptance sampling (ISO 2859-1/AQL) is **lot sentencing** for
identical units from a stable process: it accepts/rejects a batch, it
does not improve the process, and AQL is not permission to ship known
defects `[Sourced]`. **AQL tables do not transfer** — 40 props are not 40
identical pins; each fails differently and one hero asset outweighs 30
background props. Also: manual 100% inspection detects only ~80–90% in
industrial settings (fatigue/error) — **100% inspection ≠ 100%
detection** `[Sourced]`.

What transfers is the decision logic `[Sourced+Proposal]`:

| Subject | Coverage |
|---|---|
| Save/load, progression blockers, crash paths, identity-critical assets, release build | 100% of defined critical checks, automated where possible |
| Large homogeneous batch, proven pipeline | Automated validators on 100% + stratified sample for judgement checks |
| New maker/pipeline/style family | 100% or enlarged sample until process proven |
| Batch that failed sampling | Stop, classify cause, 100% sort or remake — **never resample until pass** |
| Minor cosmetic variation, background props | Sample with explicit minor-defect tolerance |
| Unique boss/hero/major scene | Individual inspection; sampling logic N/A |

Sample must be random or stratified across maker/type/scene/production
order; **maker-selected "best examples" are not a sample.**

## 11. Game-specific QC gates

### 11.1 Asset + audio acceptance is spec-first and two-part

Budgets/conventions defined **before** production (LOD/tri/texture/
naming/pivot/collision per class; collision is a separate authored
artefact, never the render mesh), validation scripted and blocking at
import/check-in, visual QC separate `[Sourced]` (41 owns Eclipsia
budgets; §7 owns evidence form). Asset verdicts cite spec version;
accepted-against-v1 ≠ accepted when spec changes. Candidate vs
accepted/final states are explicit; art-final promotion follows standing
studio rules (maker checks + Neonyne look verdict; QC still tests code
that loads/places/animates art and spec conformance) — full art-QC
system in §11A.

Audio `[Sourced]`: defects are conditional (missing cue under a
condition, pop when voices compete, desync), so criteria must be
measurable — format/sample-rate/channels, loudness + true-peak targets,
loop-boundary, latency for feedback sounds — not "audio should be
clear." Scriptable QC: file-spec validation, per-file loudness/peak/
clipping report, missing/unused reference scan, loop click + silence
checks. Inspection QC: worst-case combat scene voice-count/CPU,
interruption behaviour (call, backgrounding, headset unplug,
mute-on-focus-loss), phone-speaker vs headphone pass (phone speaker
clips mixes fine on headphones). **QC proves spec compliance; listening
verdict remains Neonyne's gate** (14 owns audio craft/targets).

### 11.2 Mobile/Android: weakest supported device is the product

`[Sourced]` Android fragmentation spans resolutions/RAM/SoC/OS/vendor
layers; vendor layers change background/resume, battery throttling, and
dialog timing — two handsets on the same Android version from different
makers are two matrix entries. Strategy is tiered (comprehensive /
smoke / spot-check / explicitly unsupported floor), with a small real-
device spread covering weakest supported, small screen, tall/notched.
Emulators replicate neither thermal throttling, memory pressure,
multitouch/thumb occlusion, nor real performance.

`[Proposal]` Milestone QC requires: declared device tiers + unsupported
floor **before** chapter acceptance; verdicts name the tier covered (PASS
on the strong test phone = Tier-1 PASS only); **sustained 20–30+ minute
session** on weakest supported tier (frame rate at minute 2 ≠ minute 25;
repeated loads, worst-case combat, memory/thermal observed); full
**interruption suite** — call/notification during combat and during
save, background 30 s/5 min/long, lock/unlock, battery saver, low
storage, headset unplug, process death + relaunch into save,
quit-mid-save, old-save-after-update (save compatibility across updates
is cert-level on console; treat it so here). Desktop/editor PASS never
clears device NOT RUN; device verdict is Neonyne-gated.

### 11.3 Compliance (CQA): cert discipline without console cert

Console regimes (Sony TRC, Microsoft XR, Nintendo Lotcheck) validate
behaviour when the **system** interrupts the game — save integrity,
suspend/resume, account/network errors, disconnects, storage-full —
and failing builds are fixed + resubmitted; waivers/exceptions are
explicit, justified, and granted by the platform, never assumed
`[Sourced]`. Eclipsia has no console cert; the transferable discipline
is the interruption checklist (§11.2), explicit waivers (§13), and a
**pre-submission checklist run by QC before Neonyne is asked for a
publish go** (35 owns release steps): AAB, 64-bit, current target API,
16 KB page support, minimal justified permissions, privacy/Data-safety/
content-rating declarations consistent, release signing, no debuggable
build, Play pre-launch report reviewed. **Re-verify every date/version
against official Google documentation at submission time** — secondary
sources move annually `[Sourced warning]`. Android vitals bad-behaviour
thresholds (user-perceived crash/ANR rates) become post-release QC
alarms with pre-agreed response (halt rollout / hotfix triage), treated
as cliff edges, not targets.

### 11.4 Failure cases: governance, not detection

- **Cyberpunk 2077:** staff reported management knew last-gen state and
  released anyway; E3 demo "almost entirely fake"; weakest platforms
  unshown; Sony delisted + refunds `[Sourced reporting]`. Lesson: slice
  not built through real pipeline is not evidence; weakest supported
  device is the product; hiding it is itself a FAIL signal.
- **Batman: Arkham Knight PC:** known-for-months PC state, "literally
  thousands" of PC bugs filed, ~10% of QA on PC, tested at unrepresentative
  resolution/hardware; sales suspended, returned 4+ months later
  `[Sourced reporting]`. Lesson: defect **count/age/trend on the shipping
  configuration is a gate input**; unrepresentative test conditions
  produce a verdict about a game nobody will play.
- **Anthem:** unsettled design, mandated engine without needed tooling,
  fake E3 slice, bulk built in final ~12–18 months `[Sourced reporting]`.
  Lesson: slice must prove pipeline/budgets/tools on target hardware
  before mass production, or production is uninspected risk.

`[Proposal]` Eclipsia equivalents are banned as gate evidence: mock/PIL/
concept images, editor-only captures, strongest-device-only proof,
maker-chosen beauty shots — labelled as what they are, they may inform;
they cannot clear a gate.

### 11.5 Indie scarcity ordering

"The workflow matters more than the headcount" `[Sourced]`. Under
scarcity: crash → progression block → data loss → everything else;
critical path start-to-finish on every milestone candidate; highest-risk
stateful systems (save/load, quest/progression, persistent data) + most
common player actions tested relentlessly; **automated smoke is the
highest-leverage QC investment**; adjacent-system regression is the phase
small teams skip and "the one that kills you"; written scope per build
(what changed = where new bugs hide); structured defect reports are QC's
product. Playtesters ≠ QA testers (fun/clarity vs methodical breakage);
external humans, when Neonyne approves, cover what agents cannot prove
(device feel, fresh-eyes comprehension, hardware spread) and supplement
— never replace — acceptance gates. Test scenes/arenas for combat,
save/load, state machines are QC infrastructure: reproducible defects,
cheap regression.

---

## 11A. Art QC: maker conformance, proof-claim QC, Neonyne look verdict

Researched 2026-12-27, three parallel tracks (studio art-review practice ·
technical/automated art validation · Eclipsia grounding audit). This section
owns the **art-QC decision system**: who may judge what, what evidence a
maker must produce, how art defects/escapes are governed. It does not
re-own look rules (30), model/validator checks and budgets (41, incl. its
§16 model-QC catalogue), texture craft (54), icon protocol (51), Elyra/cast
design (31), vegetation (45), occlusion/lighting mechanisms (43/24), or
capture automation mechanics (57).

### 11A.1 Authority: there is no art-QC gate — and that is not "no QC"

Standing Neonyne ruling, canonical wording in studio `04-GATES-AND-QC.md`
§5: **"there is no independent QC gate for art.** Candidate art that passes
the *maker's* quality / consistency / scale / budget checks is usable
without an art-QC verdict; Neonyne's identity/look verdict can still
reject/reopen any asset. QC must not re-impose a 'strictly-final by
independent QC' art gate — and must not use the exception as a reason to
skip testing **code** that loads/places/animates art, collisions,
occlusion, streaming, save flags and rendered behaviour. That is
code/proof, and it is QC'd."

Art-gate creep and its opposite (refusing to test art-loading code because
"art has no QC") are both named gate failures. Research does not overturn
this: studio practice elsewhere uses approvers and stage gates
`[Sourced]` (§19, art QC), but the transferable core is **staging,
measurable criteria, set-level evidence and consolidated feedback** — all
of which work as maker duties plus a clearer evidence pack for the
verdict-holder. The closest structural analogue is Pixar's Braintrust:
candid, specific critique of unfinished work by peers with **no authority
to block**; the director decides `[Sourced]`. Eclipsia mapping
`[Proposal]`: maker self-critique and any peer-agent critique are notes
with evidence, explicitly non-blocking; Neonyne holds look/identity;
code QC independence (§3) is a separate rule, neither weakened by art's
no-gate model nor imported into art.

**Decision-rights matrix** `[Proposal]` — four different judgements that
must never be blended into one verdict:

| Judgement | Who runs it | Who can block | PASS means |
|---|---|---|---|
| Deterministic/spec checks (validator, budgets, naming, density report) | Maker runs; **independent agent re-runs** (proof claim, makers never self-QC proof) | FAIL blocks "production" status until fixed/waived | File conforms to spec version named |
| Code that places/animates/collides art | Independent QC (§§3–8) | Yes, normal QC gate | Behaviour proven on named build |
| Maker look conformance (family invariants, colour law, silhouette, line-up) | Maker, with evidence pack (§11A.3) | No independent blocker; maker must fix or declare NOT RUN/known limitation | Maker's evidenced claim, ready for verdict |
| Identity / look / "is this Eclipsia?" | **Neonyne only** | Yes — can reject/reopen any asset any time | Look approved; still not device/publish proof |

**Status vocabulary** `[Proposal]`: adopt 41's
`blockout / candidate / production` as the single art status system.
`production` = maker checks + technical validation passed, placeable in
game. Retire "final / strictly-final" for art, or redefine it explicitly
as Neonyne-look-approved — never as independent-QC-approved. Known
contradictions to reconcile in a sync change (Scout/Lead E own, per
BOUNDARIES standing rule; not silently edited here): 54 §17/§21.2 and
51 §11.3 impose independent art verdicts under their own no-gate headers;
studio `STATUS.md` headline still says final-asset status is independent
QC. Until reconciled, the ruling above wins on conflict.

Status **expires** `[Proposal]`: palette, texel-density lock, camera
pitch, renderer flavour, lighting preset or family-invariant changes
re-open affected assets to `candidate` until maker checks re-run against
the new version (§11.1 spec-version logic applied to art). A status with
no spec/palette/density version recorded is not a status.

### 11A.2 Staged maker self-check: direction → structure → finish → integration

`[Sourced]` Staged review, cheapest decisions first, is the dominant
studio pattern: direction sketch (silhouette/proportion/composition) →
clean structure (part separation, consistency with accepted assets) →
colour/surface (palette, value, detail density *beside accepted work*) →
in-context integration; late feedback is expensive because it reopens
decisions later stages built on. One practitioner ordering: Direction
(does it belong in the world?) → Structure (proportions, shape language,
hierarchy) → Finish (lighting, material, edge, colour, detail) →
Integration (reads/behaves in context). Not every asset needs every
stage — an icon does not follow the hero-character sequence.

`[Proposal]` Maker duty: run the stage questions in order and record
evidence per stage; do not polish finish past an unresolved direction or
structure problem ("detail as rescue" is already banned in 30). Technical
vs look questions stay split: technical hard-fails are maker-verifiable
facts reported PASS/FAIL; look is Neonyne's call, judged last, against
the gold standard — "never a mechanical check" `[Sourced]`.

**Checkability rule** `[Sourced+Proposal]`: bible conformance by the maker
only works if rules are checkable — palette/value ranges, density target
± tolerance, do/don't pairs, annotated references naming the exact
quality wanted (and negative references: what must not be there),
material treatment per family. A beautiful bible with no rule for how a
material is painted in *this* game is "visual bureaucracy"
`[Sourced practitioner]`. Any conformance item the maker cannot answer
yes/no from evidence is either rewritten as a measurable rule (30 owns)
or escalated to Neonyne as a look question. Adjective acceptance lines
("hero quality, in line with the bible") cost a revision round; measurable
lines (matches gold-standard prop under named lighting, colour inside
agreed range, density within tolerance, tris under target) do not
`[Sourced]`.

**Hard-fail vs warning** `[Sourced practice, Proposal adoption]`: agree
the split in advance. Hard fails break build/import/budget: scale needing
engine rescaling, naming/path breaks, tris above maximum, texture
dimension violations, normal/tangent convention mismatch, missing
LOD/collision where the class requires them (41 §16 owns the catalogue).
Warnings travel as notes: above target but under maximum, slight density
drift on a background prop (hard fail on hero/modular pieces beside
others), material-slot overage on a one-off (hard fail on frequently
placed pieces). Severity follows placement frequency and neighbour
visibility, not the maker's effort.

### 11A.3 Evidence pack: the set is the unit, not the asset

`[Sourced]` The canonical consistency failure: every prop passed review
individually; lined up in a row, one brass lamp read as painted plastic
beside the others. "The question isn't whether a partner can make one
beautiful asset… It's whether the hundredth asset still matches the
first." Anti-drift rule: compare every new delivery against a **fixed
approved benchmark**, never only against the last delivery — small
changes accumulate predecessor-to-predecessor. For an agent studio drift
risk is higher, not lower: different maker agents have different habits
exactly as human artists do.

`[Proposal]` **Gold-standard asset per class** (one hero prop, one
character, one environment piece, finished to shipping quality, in
engine); every asset of that class is evidenced beside it **and** beside
the earliest accepted member of the class. **Calibration batch** per new
asset class or new maker route: a small representative set through all
maker checks in-engine before volume; record revision rounds and time —
rising rounds signal a brief/bible problem upstream, not maker failure.
Volume grows one class at a time.

One **art evidence pack** per asset/batch, reconciling 58 §7, 30 §9.3
line-up, 54 §14 proof set, 41 capture gates `[Proposal]`:

- Manifest header: asset name/version/hash, class, status claimed,
  spec/palette/trim-sheet/density versions, camera pitch + zoom,
  renderer flavour + render scale, lighting state(s), build/commit,
  maker, known limitations, NOT RUN list. A pack without provenance is
  not reviewable evidence.
- Deterministic captures (§7 contract): true-scale line-up (new asset +
  Elyra + accepted family members, gameplay zoom), silhouette black-fill,
  greyscale, in-context isometric at gameplay angle, day + night states,
  min/default/max zoom (minification artefacts only appear zoomed out;
  texel defects only zoomed in). Hero/character adds turntable frames +
  neutral clay (back/underside is where inferred/generated geometry
  fails).
- Validator report (41) + density report + palette sample (§11A.4).
- Two-light check `[Sourced]`: neutral conditions for material/value
  judgement, then the game's own lighting presets for fit. Passing only
  one is not finished. (Eclipsia albedo stays neutral per 54; the neutral
  capture is a judgement condition, not baked light.)

**Bootstrap problem** `[Proposal]`: line-ups require accepted references
and strictly-final is currently 0 — nothing is accepted yet. First
references are approved by Neonyne look verdict on a calibration batch
and then versioned like goldens (§7: maker never updates own golden;
golden/proof-sheet update is a reviewed change with before/after/diff,
approved by coordinator + Neonyne where look changes). Until a class has
a gold standard, its assets stay `candidate` and the pack says so.

### 11A.4 Measurable conformance: colour, value, density, readability

Rules exist in 30/41/54; this subsection owns only the measurement
discipline and honest thresholds. All numbers `[Proposal]` until
calibrated on real Briarford batches.

- **Colour law sampling:** "zero reserved violations" (30 G30-3) needs a
  procedure: sample the albedo/trim sheet (not the lit capture) for
  reserved hues above declared saturation/value cut-offs; report
  off-palette **area fraction**, not just presence — a tiny accent is not
  an off-palette roof. Colour distance ΔE00 bands are sourced
  (<1 imperceptible, ≤2 identity colours, >3.5 obvious) `[Sourced]`;
  proposed enforcement: identity colours within ΔE00 ≤2 of approved
  swatch, environment ≤3.5, emissive/identity accents excluded by
  declaration. Night-grade captures are checked separately: colour law
  must survive the grade, not just the albedo.
- **Value before hue** `[Sourced]`: silhouette and internal value
  patterns carry identification across lighting (Valve TF2); value/
  saturation bands per layer (world / characters / VFX / UI) keep layers
  distinguishable in combat; VFX extent must match mechanical extent —
  under/over-representing AoE art required corrective redesigns in
  Riot's guide `[Sourced, secondary]`. Maker evidence: greyscale busy-
  combat capture where Elyra, enemies, telegraphs, interactables are
  findable at a glance; five-second test (30 §10.3) run by someone other
  than the maker where possible — maker self-testing own scene is the
  weakest form, so record who viewed it.
- **Density:** consistency bands in practice ≈ within 15% uniform,
  15–30% moderate, >30% non-uniform `[Sourced]`; proposed Eclipsia rule
  at the 64 px/m [superseded → 128 px/m town] candidate: per-asset median within ±15% PASS, 15–30%
  warning with screen-space justification, >30% FAIL — with per-face
  histogram, because a correct median can hide one stretched hero face.
  Density tools do not know screen-space contribution; background vs hero
  legitimately differ, by declared tier (30 §9.2), not by accident.
  Until density/pitch/renderer locks land (P0), density PASS is recorded
  as "against candidate 64 px/m [superseded → 128 px/m town]" and expires on lock change (§11A.1).
  Record whether 64 px/m [superseded → 128 px/m town] is world-space or screen-space; isometric
  foreshortening makes equal world density read unequal on roofs vs
  walls `[Proposal]`.
- **Phone-size readability:** judge at phone frame + render scale, never
  Blender close-up (30 anti-pattern). Silhouette-fill line-up of
  cast/enemy/prop classes at gameplay distance; worst pose and busiest
  background, not idle on empty ground; HUD/thumb occlusion over the
  world considered; moving-camera shimmer pass. Mobile readability is
  "merciless": instant who/what/danger/where; detail that dies at game
  size is not detail, it is noise `[Sourced practitioner]`. Icon
  protocol and pass bars stay in 51; world art adopts the same
  guess/5-second/silhouette/greyscale/blur family, bars to calibrate.
- **Day/night/interior acceptance** `[Proposal]`: named lighting states
  captured (24 owns preset values); night value floor for navigation/
  combat read; emissive dominance order crystal > corruption > lamp >
  window; AO double-darkening check; interior↔exterior transition
  capture. A detail failing only in rare lighting is a noted follow-up;
  silhouette failing in main play view is a blocker `[Sourced]`.
- **Occlusion proof matrix** `[Proposal]`: subjects (Elyra / enemy /
  telegraph) × occluders (house, roof, tree, wall, interior) × fade
  behaviour, captured at locked pitch. Mechanism belongs to 43/24,
  collision to 41/60; the proof matrix is code/proof and independent QC
  applies to it.

### 11A.5 Automated and AI-assisted art checks: what machines may claim

Deterministic validators first (§6, 41 §16 catalogue). Beyond that:

- **Perceptual metrics are change detectors, not quality scores.**
  SSIM/LPIPS/FLIP compare against a reference; a new asset has no ground
  truth, and similarity to a concept image measures neither correctness
  nor style fit nor readability. A 283-study review found metric–human
  agreement varies with content/artefact/alignment and scores "should
  not automatically be interpreted as measures of perceived quality"
  `[Sourced]`. SSIM's window averages across 1–3 px pixel features;
  LPIPS features are natural-image trained and it is a common training
  loss (circularity) — weakest fit for isometric pixel texture.
  `[Proposal]` Primary: FLIP (rendering-native, viewing-condition
  aware, localisable error map) at phone presentation parameters,
  reporting mean + p95 + % pixels above perceptibility; plus exact
  pixel-diff count (a 1-texel shift *is* the defect in pixel art).
  LPIPS advisory telemetry only, never PASS/FAIL. Determinism contract
  (§7) before any threshold; mask dynamic regions instead of loosening
  globally; every loosening justified in writing on the golden.
- **AI-generated art:** generator output arrives with high tri counts,
  non-manifold/internal geometry, absent or density-blind UVs, baked
  colour ignoring material conventions; topology follows the generation
  volume, not deformation `[Sourced]`. Raw output enters as
  sculpt/reference, never as shipped class; shipped GLB passes the same
  validator gates as hand-made — no AI exemption. Provenance is recorded
  at creation (tool/model+version, date, prompt/seed or source, licence
  snapshot, edits, retopo/UV/texture steps) because detectors cannot
  prove a negative and metadata strips trivially; signed credentials
  (C2PA) confirm origin when present, absence proves nothing
  `[Sourced]`. No manifest entry = not production, regardless of look.
  Set-level drift checks: cross-asset palette ΔE, density medians plotted
  across the set, proportion audit vs reference figure, repeated-motif/
  pseudo-text audit, back/underside inspection.
- **Vision-model judging:** documented biases — position (slot),
  verbosity, self-preference, prompt sensitivity `[Sourced]`; vision
  models show perception bias (rate *what* is depicted over *how well*
  rendered); aesthetic scalar scores align poorly with experts, pairwise
  comparison agrees better, and even frontier models identified best+
  worst across order permutations far below human experts in one
  benchmark `[Sourced]`. `[Proposal]` Role limit: defect flagger and
  pairwise comparator, never final authority; may flag for review, may
  not PASS art into production alone — and under the no-gate ruling it
  certainly may not become a stealth art-QC gate. Protocol: one
  criterion per call, binary/anchored rubric with pass/fail/borderline
  example images and a "cannot determine" option; pairwise vs reference
  set, both orders, only order-consistent verdicts count; randomised
  sides/names, maker metadata stripped, different model family from the
  generator where avoidable; judge sees the standard evidence pack with
  zoomed crops, not a beauty shot. Calibration before any blocking use:
  ≥50 human-labelled cases per criterion incl. known failures, held-out
  split, report Cohen's κ + failure-recall + false-fail rate (raw
  agreement misleads when one class dominates); recalibrate on
  model/prompt/rubric change; record judge model+version+prompt hash per
  verdict. Disagreement rate is data: rising disagreement means rubric
  drift or a new asset class.

### 11A.6 Feedback, defects, escapes, batch governance

- **Feedback item format** `[Sourced]`: exact asset/file; observation
  (visible fact); requirement (brief/bible clause it conflicts with);
  requested change (specific action); priority (blocker / required this
  round / optional / later). If no requirement can be named, it is a
  preference — label it and route it as a look question, not a defect.
  Good feedback states what is wrong, why it matters, where to move
  next, tied to goal ("silhouette too similar to another enemy; player
  will confuse them"); feeling-stream feedback ("more epic") makes the
  maker guess. Must-fix separated from optional; optional never silently
  promoted later. One consolidated note per round — scattered
  contradictory notes are a decision-process failure, and "most wasted
  rounds are not caused by weak art" `[Sourced]`. A Neonyne verdict
  ("all bad") is decomposed by the maker into this format for the next
  pass without arguing taste.
- **Outcomes are three** `[Sourced]`: accepted (production), accepted
  with noted follow-ups, returned for a specific revision. Anything else
  is an unfinished round. For Eclipsia "accepted" splits per §11A.1
  matrix — maker conformance + proof re-run + Neonyne look where
  identity/appeal is in question; routine props do not each need a
  Neonyne verdict, batches present one consolidated pack in one digest.
- **Scope change ≠ defect** `[Sourced]`: a request contradicting approved
  direction, adding an asset/state, or changing a technical target is a
  dated change decision listing affected assets and whether approved
  work reopens. If the requirement was in the brief and delivery
  contradicts it, maker corrects; if never written, it is a new decision,
  not a failure.
- **Art defect taxonomy** `[Proposal]`, mapped to §9 severity: colour-law
  leakage, family-invariant break, scale/proportion, density drift,
  seam/stretch, repetition/collage, silhouette confusion, value-band
  violation, emissive dominance, occlusion trap, baked light, filter/
  material drift, identity-element error (Elyra/cast non-borrowing),
  provenance/licence missing. Anchors: identity-breaking hero defect,
  corruption in Briarford plaza, telegraph/hitbox extent mismatch = S1;
  family drift visible in line-up, density >30% on neighbour-visible
  piece = S2; background drift, rare-lighting failure = S3/S4.
- **Escapes:** art found wrong by Neonyne's look verdict after maker
  PASS is an **owner escape** (§15) — the most valuable signal in this
  system, because it measures maker-check quality without a gate.
  Record escape class; repeated class → checklist/bible/brief fix, not
  maker blame. Revision rounds per asset/class tracked likewise:
  clustering at one stage diagnoses the upstream cause (brief, bible,
  handover spec).
- **Batch governance:** family line-ups re-run on a cadence (new class,
  palette/density change, chapter milestone); art batch caps/sampling
  per §10 (100% hero/identity/unique, sampling only homogeneous proven
  batches, failed sample = containment); exception register for
  "exceptional" family members (30 §9.1 — named, rare, reasoned);
  drift trigger → unification pass cheapest-first (30 §9.4: light/grade
  → palette remap → shared materials → density → silhouette), never
  remodel-first. Review/decision log kept: asset, stage, date, decision,
  note, rejected directions + why — or a future agent re-suggests them
  and the studio pays twice `[Sourced]`.
- **Milestone set review** `[Proposal]`: at area/chapter completion,
  set-level evidence (line-ups vs gold standards, fixed-scene captures
  day/night, greyscale/silhouette sheets, hard-fail summary, log +
  round counts, escape classes) presented for Neonyne's verdict. It
  informs the next brief; it blocks nothing by itself. Vertical-slice
  logic applies: one representative section through every discipline at
  near-final quality proves the pipeline before volume `[Sourced]`.

### 11A.7 Worked acceptance shape: house and tree

`[Proposal]` House (kit + assembled + street): module snap gaps/overlaps,
roof/front-wall fade behaviour (43), doorway/nav walk, interior read,
repetition across a street of variants (family invariants vs variable),
skyline height bands, window emissive day/night, wear-level story marks,
line-up vs gold-standard cottage. Tree (45 owns craft): canopy silhouette
vs cast/enemies, trunk/root ground contact, geometry-vs-card read at
phone size, occlusion of Elyra/enemies under canopy, LOD transition,
wind/motion shimmer, regional variant invariants. Each ends in the
§11A.1 matrix with honest PASS/FAIL/NOT RUN/BLOCKED per judgement type —
currently NOT RUN for both (house texture-less test in progress, tree
variants in progress, no in-engine import/device proof).

### 11A.8 Art-QC anti-patterns

- Art-gate creep: independent agent PASS/FAIL on look, "strictly-final
  by QC", vision judge as stealth gate. Opposite creep: no validator
  re-run, no code QC, because "art has no QC".
- Solo beauty-shot evidence; predecessor-anchored comparison; Blender
  close-up approval; maker-chosen angle/lighting as only capture.
- Single quality score (validator %, SSIM/LPIPS, judge 1–10) gating
  status — scores hide which criterion failed.
- Perceptual metric vs concept image claimed as quality/readability
  proof; AI detector claimed as provenance proof; uncalibrated judge
  PASS claimed as measurement.
- Adjective briefs/bible rules; unannotated reference folders; feedback
  without requirement clause; optional notes promoted silently.
- Status without version; production status surviving palette/density/
  pitch/renderer change unexamined; golden/proof-sheet self-update.

Open art-QC decisions are listed in §18.

---

## 12. Flaky tests, invariants, fuzzing

**Flaky tests poison agent loops worse than human ones** `[Sourced]`:
agents "fix" non-bugs, churn code, and learn to ignore red — trust
collapse. Scale evidence (via summaries): Google ~16% of 4.2M tests show
some flakiness, 84% of pass→fail transitions flaky not regressions;
Microsoft ~4.6% flaky, most cloud-build failures irreproducible locally;
1,000 tests at 0.1% flake each → ~2/3 of PRs hit a spurious failure.
Transferable mechanism, not Eclipsia's predicted rate: most reds become
noise → red ignored. **Determinism is a QC requirement** (seed, fixed
timestep, no wall-clock/unseeded RNG in tests).

`[Sourced+Proposal]` **Quarantine policy:** flaky test leaves the
blocking gate but keeps running as advisory in every digest; register
entry with test id, first-seen, owner, **expiry** (30-day max commonly
cited), flakiness evidence (pass+fail on same code), re-entry bar (N
consecutive green). Expired quarantine = **BLOCKED** for that area, not
silent PASS — "a quarantined test is a disabled safety control." Rerun
policy: one automatic rerun of the failing test only; pass-on-rerun =
flaky-suspect logged, not clean PASS; **never rerun-until-green**.
Agents never receive unlabelled flaky reds. Small suites: fix flakes
immediately rather than build machinery.

**Property-based / invariant testing** `[Sourced]`: assert invariants
over generated input sequences, shrink failures to minimal cases; game
invariants catch sequence-dependent bugs no human test writes. Open-world
fuzzing needs state-aware generation (valid actions/keypoints), not
coverage-guided byte mutation. `[Proposal]` Eclipsia invariant set per
system, e.g.: HP/shard/energy within bounds; damage never negative/heals
unintentionally; quest FSM never reaches illegal state; save/load
round-trip preserves state; counts conserved; enemy never stuck (no
progress N seconds); player never leaves playable bounds under random
inputs; same seed+inputs = same outcome hash. Seeded random-input soak
in fixed arena/scene at milestone gates; every fuzz failure becomes a
regression test with its seed. **Boundary/destructive pass per system:**
0 HP, max shards, full inventory, spam during dialogue/cutscene,
force-quit mid-save, illegal state transitions, at-and-just-beyond each
edge where off-by-one clusters `[Sourced]`.

**Mutation spot-checks** `[Sourced]`: coverage proves a line ran;
mutation proves the suite would notice a regression — especially against
LLM-generated tests clustering around the model's own blind spots.
`[Proposal]` Periodic spot-check on critical logic (combat math, quest
flags): flipping `>=` to `<` surviving the suite = QC FAIL for test
quality. Costs are real; spot-check, don't blanket-mutate.

## 13. Verdict taxonomy, waivers, debt register

Borrow cert reporting granularity without new top-level verdicts
`[Sourced model, Proposal mapping]` (Xbox: CFR = must fix before
resubmission; pass-with-required-fix; issues of note):

- **PASS** — criteria met on named build/device/spec version, evidence
  cited. Optional sub-state **PASS with required fix**: accepted for
  this gate, named defects mandatory before next gate, recorded as debt
  with owner + target. **Never for S1.**
- **FAIL** — named acceptance criterion failed; rejection cites criterion
  + evidence. FAIL is a successful QC outcome, not a studio failure.
- **BLOCKED** — inspection cannot proceed (BVT fail, no build/device,
  missing spec/criteria). Names the unblocker + owner. BVT-failing build
  is BLOCKED for feature QC; QC stays on LKG.
- **NOT RUN** — explicitly not inspected, with reason + risk. Never
  silently upgraded by adjacent PASSes.
- **Waiver/exception** — only the gate owner grants it (coordinator for
  internal gates; Neonyne for publish/identity/device/listening), in
  writing, scoped to build/milestone, with expiry. **Makers cannot waive
  their own defects.**

`[Proposal]` **One visible debt register:** pass-with-required-fix items,
waivers, NOT RUN risks, quarantined tests — owner, target build/gate,
expiry each. Expired debt automatically blocks the next gate until
re-triaged. **Defect count/age/trend are gate inputs:** a candidate with
large/ageing S1/S2 backlog or worsening bug curve cannot PASS on feature
completeness alone; report the curve in every gate verdict.

**Cost honesty** `[Sourced]`: the famous 1:10:100 late-fix ladder has no
traceable published dataset — do not cite it. Boehm & Basili: post-
delivery fix often ~100× requirements/design on large projects, ~5:1 on
small non-critical; a 171-project study found no consistent phase rise
in fix effort (excluding user harm/rework). Justify early QC by
**dependency + irreversibility** (identity, scale, rig conventions, save
format, scene layout, combat architecture — things later work builds on),
not by multiplier. Prevention/Appraisal/Failure accounting still
transfers: prevention = clear tickets/templates/validators/small
batches; appraisal = independent QC/playtest/device proof; internal
failure = rework/rejected assets; external failure = defects reaching
Neonyne as if finished, or players. Eclipsia's scarce currencies are
agent time/context, rebuild cycles, and **Neonyne's attention**.

## 14. Independent QC agent brief (copy-paste)

`[Proposal, assembled from §3/§5 mechanisms]`

```text
ROLE: You are the independent QC checker. You did not make this work.
Your job is to FALSIFY the claim "this meets spec", not to finish,
improve, or praise it. You can BLOCK. Advisory praise is worthless.

YOU RECEIVE: spec/rubric (binary criteria with pass/fail/borderline
examples), artifact paths, budget table, golden captures, frozen
subject identity (files/hash/build).
YOU DO NOT RECEIVE: maker's rationale, maker's report, maker's
self-assessment, prior agents' verdicts. If provided, ignore and flag.

YOU MUST GENERATE YOUR OWN EVIDENCE:
- Re-run validators/tests yourself; report command + exit code + key output.
- Render/inspect captures yourself from the fixed camera matrix;
  do not judge from maker's chosen screenshot alone.
- For each criterion, cite the evidence (file:line, report field,
  capture name, diff cluster) that decides it.

VERDICT per criterion: PASS / FAIL / NOT RUN / BLOCKED.
- PASS requires positive evidence you produced.
- Missing evidence = NOT RUN. Ambiguous spec = BLOCKED (name it).
- Overall PASS only if every blocking criterion PASSes.
- FAIL cites the criterion + evidence. Log defects severity/frequency/
  introduced-in/found-in.

ANTI-RUBBER-STAMP:
- List >=3 specific defect hypotheses you actively tested for and how
  each was ruled in/out.
- Comparing variants: pairwise, both orders, blind labels;
  inconsistency = tie.
- Do not reward length, formatting, or confidence of any document.
- State what you did NOT check. Unchecked = NOT RUN.
- If everything passes, state strongest remaining risk + cheapest test
  that would expose it.

ESCALATE, don't decide: identity/art-direction, publish, device,
listening -> BLOCKED for Neonyne gate, evidence attached.
Rounds: max 2 maker-fix cycles, then escalate to coordinator.
```

---

## 15. Metrics, escapes, process improvement without tampering

**Escape rate** = defects found after release ÷ all defects found
(before + after) × 100; **defect removal efficiency** ≈ 100 − escape
rate, same window `[Sourced]`. No standards body sets a universal
target; Capers Jones US averages ~85% removal (2011) / ~92.5% (2016),
best-in-class >99% — historical context, **not Eclipsia targets**.
Traps: denominator is only defects eventually found; window choice
moves the number; severity matters (ten cosmetic escapes ≠ one save-
corruption escape); better detection can make QC look worse; small
numbers are unstable (1/4 = 25% is not a process measure).

`[Proposal]` Pre-release Eclipsia escape definitions: **QC escape**
(found after a PASS by integration/playtest/device/Neonyne/later QC),
**phase escape** (introduced in one phase, first found later), **owner
escape** (first exposed to Neonyne in work presented as ready/final —
tracked separately; Neonyne's attention is a scarce gate, not a free
test phase). Report **counts by severity + class before percentages**;
percentages only after enough comparable batches. Capture–recapture
remaining-defect estimates need ≥4 genuinely independent inspectors and
still underestimate — warning signal for major systems at most, never a
count for art/fun or correlated same-model agents `[Sourced]`.

**SPC thinking without fake charts** `[Sourced]`: distinguish common-
cause noise from special-cause disturbance; control limits describe what
the process does, specifications what is required — never confuse them.
Deming's funnel: compensating for every common-cause deviation
(**tampering**) doubles variance. `[Proposal]` Track first-pass yield,
escapes, rework cycles, defect classes by batch. One failed asset ≠
rewrite the pipeline. A cluster (same maker/prompt/template/material/
scene/tool version) = investigate the process. Repeated class → create
validator/checklist/template/ticket-rule change; isolated defect → fix
only. No control-chart limits or capability claims from tiny samples;
creative variation is not manufacturing noise.

## 16. QC gates QC1–QC8 (checklist)

`[Proposal]` Every substantial deliverable passes, in order; any gate
FAIL/BLOCKED stops downstream claims:

- **QC1 Entry:** frozen subject + criteria + references + evidence route
  + maker limitations declared (§4). Else BLOCKED.
- **QC2 Deterministic:** validators/lint/unit/invariant checks re-run by
  QC, reports archived, fixtures prove gates can fail (§6).
- **QC3 Build:** BVT green on named build; LKG recorded; verdict names
  build/device/spec (§8).
- **QC4 Independent inspection:** non-maker checker, fresh context,
  falsification brief, ≥2 perspectives for substantial work, size caps
  respected, evidence generated by checker (§3/§5/§14).
- **QC5 Visual/golden:** deterministic capture matrix + manifest,
  contact/silhouette/turntable/in-context evidence, diff clusters
  reviewed, goldens untouched by maker (§7). Art evidence pack + decision-rights
  matrix per §11A (no independent look verdict). N/A only with reason.
- **QC6 Defects governed:** severity/frequency/owner/target on every
  defect; zero open S1; S2 within published ceiling; fixes verified
  independently + adjacent regression (§9).
- **QC7 Risk coverage:** critical checks 100%; sampling only per §10;
  interruption/device/compliance checks per gate type (§11); flaky/
  quarantine register clean or BLOCKED (§12).
- **QC8 Bounded verdict + debt:** PASS/FAIL/NOT RUN/BLOCKED with evidence
  + NOT RUN list; pass-with-required-fix/waivers/NOT RUN risks in debt
  register with owner + expiry; owner gates escalated, never assumed
  (§13).

## 17. Anti-patterns / banned claims

- "Defect costs 100× if found late" as universal law (§13).
- "Review catches 90% of defects" without review type + denominator (§5).
- "100% inspection = zero escapes" (§10). "AQL 2.5 is our standard" (§10).
- "Escape rate must be <5%" before a measured Eclipsia baseline (§15).
- "Three agents agreed = independently verified" with shared context/
  prompt/model/maker summary (§3).
- "Checklist complete = QC passed" without inspected evidence (§5).
- "No defects found = no defects remain." PASS is bounded evidence (§13).
- Maker updates own golden / verifies own fix / waives own defect.
- Rerun-until-green; quarantined test with no owner/expiry (§12).
- Resampling a failed batch until it passes (§10).
- Mock/concept/editor-only/strongest-device evidence clearing a gate (§11).
- Severity collapsed into priority ("critical" meaning both) (§9).
- Art-gate creep or its opposite (§11A.8); single art quality score;
  perceptual-metric/judge PASS claimed as art quality proof.
- Tampering: rewriting prompts/thresholds/style rules after every single
  verdict (§15). QC theatre: long generic checklists, ISO paperwork,
  four-person ceremony for trivial work.

## 18. Open decisions

- `[Proposal]` Exact batch caps (props/captures/criteria per QC
  assignment) and code-review line ceiling enforcement — set after first
  vertical-slice QC cycle measures catch vs cost.
- Seeded-defect calibration set contents + required catch-rate per
  subject class (§3).
- Whether a different model family is available for checker role; if
  not, confidence labelling convention (§3).
- Device tier definitions + unsupported floor (with 29/08) before
  Chapter 1 acceptance (§11).
- Debt-register home/format in studio ticket system; bug-curve reporting
  cadence per gate (§13).
- Golden-capture set: which views/regions, thresholds per region,
  per-renderer baselines (with 27/52/57) (§7).
- Art QC (§11A): reconcile 54 §17/§21.2, 51 §11.3, STATUS headline with
  no-art-QC-gate ruling; retire/redefine art "final"; first gold-standard
  references per class (Neonyne verdict on calibration batch);
  colour-law sampling cut-offs + ΔE enforcement; five-second/readability
  pass bars + viewer; density world-vs-screen-space + lock; vision-judge
  calibration ownership + κ/false-pass bars; FLIP parameters at phone
  presentation.

## 19. Sources

Theory/inspection: ASQ QA vs QC https://asq.org/quality-resources/quality-assurance-vs-control ·
https://www.quality-standard.com/blog/quality-assurance-vs-quality-control/ ·
https://katalon.com/resources-center/blog/quality-assurance-vs-quality-control ·
SQRBOK inspection https://sqrbok.github.io/content/material/qam/SN_A05_Inspection.html ·
Fagan process https://sqrbok.github.io/content/verif/inspection/fagan-process.html ·
effectiveness https://sqrbok.github.io/content/verif/inspection/effectiveness.html ·
reading techniques https://sqrbok.github.io/content/verif/inspection/reading-techniques.html ·
capture–recapture https://sqrbok.github.io/content/verif/inspection/capture-recapture.html ·
classification https://sqrbok.github.io/content/organization/01-coq/04-classification-schemes.html ·
PR review synthesis https://autotomy.dev/blog/pr-reviews-catch-15-to-30-percent-defects/ ·
Bacchelli & Bird https://www.ifi.uzh.ch/dam/jcr:4d711d23-ce10-4069-8214-eae91797e44b/icse2013.pdf ·
SmartBear/Cisco https://www.drivehq.com/file/df.aspx/publish/pranaslu/WordPressFiles/BestPracticesForPeerCodeReview.pdf ·
cost-of-change https://budgetoverrun.com/cost-of-change-curve ·
escape rate https://defectescaperate.com/ · https://reworkcost.com/defect-escape-rate ·
AQL/sampling https://syrio.co/aql-pre-shipment-inspection-vs-100-sorting-china/ ·
https://minatavn.com/en/blog/quality-06-sampling-inspection-aql ·
https://www.openstemlibrary.com/industrial-and-official-statistics-chapter-5 ·
SPC https://www.jmp.com/en/statistics-knowledge-portal/quality-and-reliability-methods/control-charts ·
Deming funnel https://qmbench.com/education/deming-funnel/ ·
checklists https://gtask.co/articles/checklist-manifesto-summary ·
entry/exit https://testchimp.io/guides/qa-in-the-age-of-ai/entry-and-exit-criteria/ ·
severity/priority https://betterqa.co/bug-priority-vs-severity-levels/

Game industry: Paradox embedded/central https://store.steampowered.com/news/posts/?appids=394360&enddate=1464341990 ·
FQA/CQA https://www.lynxbytegames.com/blog/fqa-cqa-lqa-game-qa-compared ·
https://altagram.com/solution/functional-quality-assurance-fqa/ ·
cert regimes https://playproof.studio/blog/console-certification-trc-xr-lotcheck ·
Xbox cert/BVT/CFR https://docs.xbox.com/publishing/game-publishing/publishing-processes/managed-creators/publishing-processes-submitting-to-certification ·
test types https://www.testscenario.com/types-of-game-testing/ ·
triage https://github.com/peacoat-sites/gamedevproducer/blob/HEAD/content/posts/bug-triage-process-for-game-development-teams.md ·
BVT https://www.notarus.ai/glossary/build-verification-test ·
milestones https://gamegrowthadvisor.com/blog/2026-11-12-game-publishing-advance-milestone-payments-explained-2026/ ·
https://gamedevproducer.com/posts/game-production-glossary-terms-every-producer-should-know/ ·
asset pipeline https://www.artstation.com/blogs/retrostyle-games1/wBAb4/game-asset-art-pipeline-a-complete-production-guide ·
https://3dmodelingservice.com/aaa-game-asset-creation-workflow/ ·
audio QA https://audioscene.org/article/best-practices-for-testing-and-quality-assurance-in-interactive-audio-development/ ·
Cyberpunk https://www.nme.com/news/cyberpunk-2077-developers-knew-extent-of-issues-were-before-launch-says-new-report-2858026 ·
Arkham Knight https://kotaku.com/sources-warner-bros-knew-that-arkham-knight-pc-was-a-1714915219 ·
Anthem https://kotaku.com/anthem-the-promise-vs-the-reality-1833156436 ·
mobile https://bootcamp.resync.nz/specialised/mobile-testing/ ·
https://kobiton.com/mobile-testing-guide/mobile-testing/device-compatibility-in-mobile-game-testing/ ·
https://getplaytests.dev/guides/mobile-game-playtest ·
indie QA https://bugnet.io/blog/indie-game-qa-on-a-budget ·
https://github.com/peacoat-sites/gamedevproducer/blob/HEAD/content/posts/qa-testing-workflow-for-indie-games-explained.md

Automated/agent/visual: glTF-Validator https://github.com/KhronosGroup/glTF-Validator ·
asset QA pipeline https://docs.mint.gg/guides/automated-3d-asset-qa-pipelines-gltf-transform-cli-budgets-and-ci-guide ·
Blender validation https://dousen.io/docs/validation.html ·
visual regression https://curlshot.com/blog/visual-regression-testing-guide ·
https://sdetrole.com/learn/advanced-quality-engineering/visual-regression-testing ·
https://renderscreenshot.com/glossary/pixel-diff ·
https://thepixelhouse.co.uk/blog/how-visual-diffing-works ·
https://raw.githubusercontent.com/testdino-hq/playwright-skill/27b3ed58126bf875cb8cf0a5a39561c7824b65fc/core/visual-regression.md ·
flaky https://tianpan.co/blog/2026/07/02/flaky-tests-poison-agent-loops ·
https://dev.to/qapilot/flaky-tests-persist-because-everyone-is-ignoring-them-rationally-4m4h ·
LLM judge https://ai-eng.handbook.academy/curriculum/evaluation-and-observability/judge-failure-modes/ ·
https://www.llms.blog/posts/the-referee-needs-a-referee-what-five-years-of-research-says-about-llm-as-a-judge-bias ·
https://vidyal.ai/blog/trustworthy-llm-as-a-judge/ ·
maker–checker https://amjid.au/insights/maker-checker-ai-agents/ ·
https://www.satyan.com/writing/maker-checker-between-agents ·
correlated error https://log.niranexus.com/the-rubber-stamp ·
adversarial checker https://www.professionaldev.dev/ideas/different-critic/ ·
property testing https://luckymachines.io/en/blog/post-32 ·
static analysis https://www.aipatternbook.com/static-analysis ·
gdtoolkit https://github.com/Scony/godot-gdscript-toolkit ·
capture https://www.openredsoftware.com/blog/godot-screenshot-command-line/ ·
https://www.nanlives.com/blog/headless-godot-screenshots-for-agents ·
contact sheets https://meshyflix.com/team-asset-review/ ·
asset checklist https://tachyonstudio.net/blog/game-ready-3d-model-checklist

Art QC (§11A): Valve TF2 illustrative rendering https://media.steampowered.com/apps/valve/2007/NPAR07_IllustrativeRenderingInTeamFortress2.pdf ·
Riot clarity https://www.riotgames.com/en/news/valorant-shaders-and-gameplay-clarity ·
LoL VFX guide (secondary) https://gdad.wiki/wiki/sources/source-lol-vfx-style-guide ·
0 A.D. art design document https://trac.wildfiregames.com/wiki/ArtDesignDocument?version=21&format=txt ·
Lemon Sky outsourcing/gold standard https://www.lemonskystudios.com/insights/aaa-game-art-outsourcing ·
NextMars review/feedback https://nextmars.com/post/how-to-review-art-deliverables ·
Vlasov art direction https://vsquad.art/blog/expert-interviews/danila-vlasov-art-direction-interview/ ·
El Toukhy review/feedback https://ziadeltoukhy.com/blog/outsourced-game-art-review ·
https://ziadeltoukhy.com/blog/give-art-feedback-that-clarifies-the-next-revision ·
Braintrust (secondary) https://julesmorrisphd.com/teaching/case-studies/pixar-the-braintrust/ ·
readability tests https://pixeli.pebbly.space/knowledge/rules/14-readability-and-scale ·
texel density https://www.eqlabs.studio/modeling/uv-texel-suite/ ·
https://medalhellway.itch.io/tdt-texeldensitytool-v10 ·
ΔE bands https://www.chromaindex.app/library/science/delta-e-demystified ·
metric review https://pmc.ncbi.nlm.nih.gov/articles/PMC13706470 ·
FLIP https://developer.nvidia.com/blog/flip-a-difference-evaluator-for-alternating-images/ ·
LPIPS/SSIM https://wanzhoulei.github.io/notes/evaluation-metrics.html ·
AI mesh QC https://www.strayspark.studio/blog/blender-to-game-engine-pipeline-2026 ·
https://appliedmanifold.com/mesh/retopology-ai-generated-model/ ·
AI detection/provenance https://verblum.com/blog/how-ai-image-detection-works ·
C2PA https://spec.c2pa.org/specifications/specifications/1.4/specs/C2PA_Specification.html ·
LLM judge biases https://arxiv.org/pdf/2306.05685 ·
vision perception bias https://arxiv.org/html/2411.12791v1 ·
aesthetic judging https://arxiv.org/html/2605.12684v1 ·
judge calibration https://providia.app/learn/llm-evaluation-fundamentals/llm-as-judge-design-and-calibration ·
contact sheets https://www.therookies.co/blog/education/present-3d-props ·
https://3dai.in/guides/what-is-a-turntable-render

**Honest limits:** candidate status — no independent verifier pass has
attacked these citations yet; game-QC public sources are heavily
vendor/SEO (vocabulary, not proof of universal standard); multi-agent
numbers via secondary summaries need primary checks before being quoted
as settled; every Eclipsia threshold above is `[Proposal]` until QC
cycles on real Chapter 1 work measure catch-rate, escape-rate, and cost.
QC proves conformance/regression/budget compliance — never fun, beauty,
identity, device feel, or audio quality.
