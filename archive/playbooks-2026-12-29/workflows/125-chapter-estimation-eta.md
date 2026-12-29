# 125 — Chapter Estimation & ETA

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: chapter estimation method — unit counting, velocity from actuals, ETA ranges, confidence, re-estimate cadence, reporting. 10 owns roadmap/milestones/cut order, 62 chapter shape/load, 68 release gates/cadence. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = roles/01 + roles/02; unblock = body evidence.

**Identity sync (2026-12-28, cycle 19):** LEDGER D24–D26 win — idle **0 floating crystals**, **no ear units, no chest/side core, blue segmented spine core on back (8 orbs as drawn, D25), purple scarf + inside lining (<15%)**, Dual = short pure-crystal daggers separate combat layer, Sword/Scythe paused. BOUNDARIES PB-D2/D4/D5 reconciled (123-Q1 document side done); any 12-shard/chest-core/ear-unit text below is paused/spec-ready or historical, never Ch1 production. State/look verdicts: `studio/CURRENT.md`.

**Latest locks (2026-12-28, LEDGER D24–D28; BOUNDARIES PB-D1–PB-D15):** blue/navy allowed; Elyra — **no ear units, no chest/side core, blue segmented spine core back upper-back→waist (8 orbs as drawn), purple scarf + inside lining (<15%), gloves kept, 0 floating idle crystals, Dual short pure-crystal daggers separate combat layer, Sword/Scythe paused**; **512×768 master → 256×384 cell, masters never resident**; **D27 no hard RAM cap (~512 MiB sprite / ~1.5–2 GB game guides, 12 GB class first)**; **residency adoption EXECUTED cycle 18; cycle-20 audit 15/15 hard PASS, duplicate fixed, static WARN vs ~512 MiB guide, G6 still NOT PASS** (CURRENT); **D28 no borders/open soft gating**; Elyra cycle-20 8-dir/portrait/weapon candidates validator PASS, artist/integration/user verdict NOT RUN, not 100%, not final. **Pixel Snapper banned (PB-D13); Unfaker allowed.** Gates below stay NOT RUN until evidence runs.

An ETA is a forecast with stated evidence and uncertainty, never a
date extracted from optimism. This file owns how a chapter estimate
is built and reported; it does not own what is in the chapter (62),
whether the chapter may ship (68), or what gets cut when the range
is too wide (10). No chapter ETA is asserted here: until counted
units and measured actuals exist (§3, §5), every ETA under this
method is **NOT RUN**, and the honest report is the missing evidence,
not a number.

**100% done definition (MC-ready packet, no exceptions):** an Elyra/MC asset or set is **100% done as a candidate packet only when (1) validator PASS on the exact files (no FAIL; WARNs recorded, a waiver never converts a FAIL to PASS), (2) artist review PASS — production-axis review with no standing artist FAIL / uncleared LOCK defect (critique/conformance only, PB-D14: no independent art-QC gate, taste never blocks), and (3) integrated in-engine in the real scene/dialogue (not an evidence folder, contact sheet or offline composite).** Only then is it shown to Neonyne as a verdict ask. **100% done ≠ final: candidates are not final, and the user (Neonyne) look verdict on that integrated result is final** — final/approved only on her PASS for that exact version; changed pixels are a new candidate. Any missing leg = <100% candidate, not shown as a verdict ask; report each leg PASS/FAIL/NOT RUN. Validator PASS alone, artist PASS alone, integration alone, or an earlier direction approval never equals 100% or final.

Estimation consequence: a 100%-done packet is still WIP awaiting Neonyne's final verdict — it earns **zero velocity** and is not a Done chapter unit until her PASS (plus chapter tail); price the verdict queue and rework loops, never assume first-pass approval.

## 0. Verdict in one page

1. **Ranges, not false dates.** Every ETA is reported as a range
   with a confidence level and its basis (§6, §10). A single date
   is a defect unless it names a decision Neonyne has actually made
   (a commitment, §1) — and even then the forecast range rides
   beside it. No public chapter date is promised (68 §11).
2. **Count units before estimating time.** A chapter is first an
   inventory — scenes, sprites, quests, places, systems, audio,
   regression scope (§3) — each unit sized and statused. "About
   70% done" without a unit count is not an estimate input.
3. **Velocity comes from accepted actuals only.** Throughput is
   units that reached Done (code: integrated + independent QC;
   art/MC: validator PASS + artist PASS + integrated = 100%-done
   candidate packet, **then Neonyne look-verdict PASS = final**),
   measured over recent cycles (§5). Started, drafted, candidate,
   and maker-claimed work contributes zero velocity.
4. **The tail is part of the chapter.** Integration, regression
   over all shipped chapters, save-compat proof, device/playtest
   evidence, and release gates (68) are counted units with owners,
   not a percentage sprinkled on at the end. Regression scope grows
   per chapter (68 §8); later chapters are never estimated as
   "same as last chapter" without that growth.
5. **Parallelism is capped by the bottleneck.** Adding lanes helps
   only disjoint scopes; integrator, independent-QC, and
   Neonyne-verdict queues set the real rate (§5.3). Total work ÷
   lanes is a fantasy number when the queue is the constraint.
6. **Re-estimate on evidence, on cadence, and on trigger** (§9).
   An estimate is versioned; scope changes, velocity shifts, and
   QC failure rates move the range in the open. Defending a stale
   ETA is worse than widening it.
7. **When the range exceeds the runway, cut scope — never proof.**
   Options and cut order are 10's; the estimation duty is to show
   which units drive the range so the cut is informed (§11).
   QC, regression, and compatibility units are not the buffer.

## 1. Words that must not be blurred

Following 10 §4, kept distinct in every report:

| Term | Meaning | Who may state it |
|---|---|---|
| **Estimate** | Judgement of remaining work under stated assumptions, before/without measured velocity | Maker + roles/01–02, labelled with assumptions |
| **Forecast / ETA range** | Expected completion window derived from counted remaining units ÷ measured velocity, plus queue and tail (§7) | roles/01 + 02, from the actuals ledger |
| **Commitment** | A date/window someone plans around, with an authority and a change process | Neonyne (publish/identity) or coordinator within delegated scope |
| **Target / ambition** | Desired window used to size scope cuts; carries no evidence | Anyone, labelled as target, never quoted as ETA |

Rules:

- An estimate does not become a forecast by being repeated, and a
  forecast does not become a commitment by being quoted. The label
  travels with the number every time it is copied.
- Internal forecasts are planning instruments. Player-facing
  wording about chapter timing is 35/27 territory and defaults to
  no promised interval (68 §11).
- Chapter 1 is finished before later chapters are built, and one
  chapter is in flight at a time (68 §11). Estimates for later
  chapters are therefore *sequential* forecasts: Ch.N's window
  starts from Ch.N−1's release + post-release watch + escape retro,
  not from today. Summing twelve chapter ranges into a "game done"
  date without that sequencing — and without widening uncertainty
  per chapter — is banned (§15).

## 2. Evidence hierarchy

Strongest first; an estimate cites the highest tier it actually has:

1. **Measured actuals on this chapter** — accepted units of the same
   kind, same pipeline, this cycle or recent cycles (§5).
2. **Measured actuals on a previous chapter** — same unit kind,
   adjusted for known deltas (new system, bigger region, grown
   regression). Chapter 1 actuals are a weak reference for later
   chapters in both directions: Ch.1 carries first-time system and
   pipeline costs later chapters reuse, and later chapters carry
   regression/compat costs Ch.1 never paid.
3. **Slice / spike actuals** — one representative unit built at
   final quality through the full pipeline (10 §3). A spike that
   skipped QC, integration, or device proof measures only the part
   it did.
4. **Reference-class analogy** — a comparable unit in another
   project, with the differences named. Weak; widens the range.
5. **Expert judgement / decomposition alone** — counted units ×
   guessed unit cost. This is an estimate (§1), reported as such,
   with the widest range and lowest confidence (§6.3).

Downgrade rules: evidence older than the last pipeline/tool change
drops a tier; actuals from a heroic one-off (unsustainable hours,
skipped QC later repaid) are excluded or flagged, never averaged in
silently; candidate art without Neonyne's look verdict is not an
actual for sprite/art units, however finished it looks.

## 3. Unit counting — the chapter inventory

### 3.1 What gets counted

Count every unit that must reach Done for the chapter gate (68 G0–G6)
to pass. Minimum inventory; add rows, never merge unlike units into
one line to make the count look small:

| Unit kind | Count rule | Scope owner (input) |
|---|---|---|
| Major scenes (staged) | Per scene, by staging tier; open/close beats counted inside their scene, not extra | 62 §8 (5–7 standard, 6–8 arc climax), 55 |
| Dialogue | Spoken words + lines, main and side separately; barks and journal/codex as their own rows | 13 budgets via 62 §8 |
| Quests | Main-quest stages individually; each side quest one unit + its objective steps if novel objective types | 13, 98 |
| Places | New region/hub, each enterable interior, each streaming cell block needing authored content; reworked shipped places counted as rework units. **No borders (D28):** count soft-gating proof units (`sealed_by_story` locks, quest refusal, band scaling, proximity-only streaming) — never border/wall-ring authoring or story-flag load gates | 06, 21, 43 |
| Sprite cast | Per character × state set (121 tiers): Elyra form/state additions, named NPC, background NPC, enemy, boss. Directions/frames are inside the unit; mirrored directions count only with their manifest/overlay record (121 §2). **Fix cast art** work is counted as explicit rework units per character/set — authorization is not Done. Elyra units use latest locks (no ear units/chest core, blue segmented spine core (back, 8 orbs as drawn) back only, purple scarf + inside lining (<15%), gloves kept, no floating crystals, short dual crystal daggers, normal palette/blue allowed, 512×768 master → 256×384 cell, no borders); **Elyra direction approved** removes direction-choice uncertainty only, not production/verdict/gate work | 121, 31, 61 |
| Portraits / expressions | Per character expression set, **android-flat with softening**, normal palette, **no borders** (122) | 67, 122 |
| Enemies / boss / trial | Per type: behaviour + encounter + balance anchors; boss/trial is its own large unit, never folded into "combat" | 61, 17, 18, 62 |
| Systems / forms | Per new form, verb, or system: design + code + UI + tutorial beat + balance + save/flag wiring as sub-units. **Residency adoption EXECUTED cycle 18 (cycle-20 audit 15/15 hard PASS, static WARN vs ~512 MiB guide, G6 NOT PASS, CURRENT)** is counted implementation + proof work, not assumed free; 12 GB optimization work (optimize target, **no hard RAM/size cap**, optimize/stream, leave headroom, 124/D27) is counted when forecasts pressure it | 49, 70, 33, 124 |
| Props / building kit / dressing | Per authored asset or kit piece that needs modelling/texture/import/QC; bulk scatter by area block, not per instance | 03, 69, 32 |
| Audio | Per music track, ambience bed, SFX set (by event family, not per file) | 14 |
| VFX / UI / icons | Per effect family, screen, icon set | 15, 16, 51 |
| Data / content wiring | Per schema/registry addition batch; flag/quest-ID registration; recap/journal entries | 56, 66, 68 §6–7 |
| Integration | Per merge/integration pass over disjoint lanes; save-schema/migration work if any (68 §5) | 37, 20 |
| Regression & compat | Golden-save corpus run + new goldens, previous-chapter route segments, balance anchors, size report (68 §8) — grows each chapter | 57, 58, 68 |
| Proof | Independent QC passes, playtest rounds, device runs — each a unit with a named checker/owner; NOT RUN proof is remaining work, not zero | 58, 27, 08 |
| Release tail | RC, staged rollout holds, post-release watch, escape retro (68 §10–11) | 35, 68 |

Counting discipline:

- **One unit, one Done definition** (10 §9): in build, at quality,
  QC/verdict passed, docs/manifest updated. For art/MC units Done
  requires all of validator PASS + artist PASS + integrated
  (= 100%-done candidate packet) **and** Neonyne verdict PASS
  (final). "Drafted", "generated", "candidate", "validator-PASS",
  "artist-PASS", "100% packet awaiting verdict", and "maker-done
  awaiting QC" are statuses (§3.3), not Done, and earn no velocity.
- **No double counting, no hiding.** A boss sprite is inside the
  boss unit or its own sprite row — pick one, note it. Work that
  serves two chapters is counted in the chapter that first needs
  it; later chapters count only their delta.
- **Rework is a unit.** QC failures, look-verdict rejections, and
  balance re-tunes observed in actuals become an explicit rework
  allowance (§4, "Rework loops + cause"), not a surprise. A unit that failed QC returns
  to remaining work at its rework size, not its original size.
- **Cut/deferred units leave the count in the open** (§9): scope
  log entry with date and decider (10 §8). Quietly dropping a unit
  to protect the ETA is falsifying the forecast.

### 3.2 Sizing units

Size by reference to completed units of the same kind, in relative
classes — not by guessed hours:

| Class | Meaning | Anchor |
|---|---|---|
| S | Repeat of a proven unit, same pipeline, no new dependency | e.g. background NPC set after the first few |
| M | Standard unit of its kind; known steps, ordinary unknowns | e.g. a standard major scene, a side quest |
| L | Large or partly novel: new dependency, new place/system surface, heavy QC | e.g. boss/trial, new hub interior set |
| XL / novel | First-of-kind: pipeline, system, or quality bar unproven | e.g. first form transformation, first chapter itself |

- Novel (XL) units are not estimated by analogy. They get a
  timeboxed spike/slice first (10 §3, §12 below); until the spike
  lands, their cost is a wide range and they cap the chapter's
  confidence (§6.3).
- Heuristic multipliers from 10 §4 (×1.5 familiar, ×2.5 novel) apply
  to *first estimates without actuals* and are retired per unit kind
  as soon as real actuals exist. Applying both the multiplier and a
  milestone buffer to work already measured at actual velocity is
  double counting — pick the mechanism the evidence supports and
  say which (§7.2).

### 3.3 Status, not percentage

Each unit carries exactly one status; chapter progress is the count
of Done units against the inventory, by kind:

`not-started · in-progress · candidate (validator/artist/integrated
legs PASS/FAIL/NOT RUN named) · 100% packet awaiting Neonyne verdict ·
in-QC · Done (accepted/final) · cut · deferred`

- In-progress units contribute **nothing** to progress until Done.
  A chapter with everything 90% started and nothing accepted has
  velocity zero and an ETA that must say so.
- Work-in-progress is reported as its own number: high WIP with low
  Done rate means the bottleneck is downstream (§5.3), and starting
  more units will not move the ETA.
- Percentage-complete may be quoted only as `Done units / counted
  units` with both numbers shown, never as a feeling, and never
  averaged across unlike kinds into one chapter percentage (68 §13
  principle). Remaining-work weighting (§7) uses size classes, so
  the last L/XL units cannot hide behind many finished S units.

## 4. The actuals ledger

Estimation quality is capped by record quality. One ledger per
chapter (studio-owned; format is a table, tool is not prescribed):

| Field | Rule |
|---|---|
| Unit ID + kind + size class | Matches the inventory (§3); IDs stable across re-estimates |
| Started / maker-done / Done dates | Calendar dates; cycle time = Done − started, queue time visible |
| Lane / maker / checker | Maker ≠ checker for code QC (PB-D14); art verdict = Neonyne |
| Estimate at start | The size/range recorded *before* work began — never edited after |
| Actual outcome | Done as scoped / done with rework (count the loops) / cut / split |
| Rework loops + cause | QC fail, look rejection, balance, dependency surprise, scope change |
| Blocked time + blocker | Named dependency/decision; blocked ≠ slow, and the ETA treats them differently |

Rules:

- Record estimate-vs-actual per unit kind; the ratio, by kind, is
  the calibration factor for the next estimate (§6.2). A kind whose
  actuals run 2× its estimates gets its future sizes corrected —
  the correction is data, not blame.
- Split units keep their parent ID lineage; a unit split three
  times was an XL mislabelled as M, and the ledger says so.
- The ledger is append-only in spirit: corrections are new entries
  with reasons. Rewriting history to make velocity look smooth
  destroys the only evidence the forecast has.

## 5. Velocity from actuals

### 5.1 Definition

**Velocity = accepted (Done) weighted units per cycle**, where a
cycle is the studio's regular reporting interval (state it in the
report; e.g. per week or per studio cycle — pick one and keep it
stable across chapters so chapters are comparable).

- Weight by size class using the chapter's own calibration (e.g.
  S=1, M=2, L=4, XL=8 as a starting proposal, replaced by measured
  cycle-time ratios per kind as actuals accumulate). Unweighted
  counts reward finishing trivia; weights must reflect observed
  cost, reviewed each re-estimate.
- Use a **rolling median of the last 3 cycles** (or all cycles if
  fewer) rather than a mean: one heroic or one blocked cycle should
  not swing the forecast. Report the cycles used and their values.
- Velocity is computed **per bottleneck-relevant stream** when
  streams differ (e.g. sprite units vs quest units vs QC passes).
  A single blended velocity is allowed only when units genuinely
  flow through the same lanes and queues.
- **No Done units yet = no velocity.** The report then gives the
  counted inventory, the spike plan to earn the first actuals, and
  ETA: NOT RUN. Inventing a velocity from effort expended, tokens
  spent, or files touched is banned — activity is not throughput.

### 5.2 Cycle time and queues

- Track median cycle time per kind (started → Done) alongside
  throughput; rising cycle time with flat throughput means WIP or
  queue growth, and the ETA widens even if everyone is busy.
- Queue time (maker-done → QC start; QC pass → integration;
  candidate art → look verdict) is measured separately. If queue
  time exceeds work time, the ETA lever is queue capacity or WIP
  limits (10 §9), not more makers.
- Blocked units leave the velocity denominator's story but stay in
  remaining work, with blocker + owner + unblock condition named —
  the same honesty rule as NOT RUN gates (BOUNDARIES rule 7).

### 5.3 Parallelism and the bottleneck

- Forecast duration is set by the **critical path** (10 §5): the
  longest dependency chain through remaining units, queues, and
  the release tail. Total remaining work ÷ lanes is valid only for
  the disjoint, queue-free portion, and must be labelled as such.
- Named bottleneck candidates, checked every re-estimate:
  independent-QC capacity, integrator/merge capacity, Neonyne
  look-verdict and decision gates, device/playtest access, and any
  single-owner system (save/migration, balance anchors).
- Adding a lane is an ETA change only with evidence the bottleneck
  moves: disjoint scope, checker capacity to match, integration
  slot booked. Otherwise it is reported as WIP growth, not speed.

## 6. Ranges and confidence

### 6.1 Three-point ranges

Every forecast carries three points, derived — not vibes:

| Point | Derivation |
|---|---|
| **Optimistic (P~20)** | Remaining weighted units ÷ best sustained velocity (best of the rolling cycles, not a one-off spike), no new blockers, rework at observed minimum |
| **Likely (P~50)** | Remaining ÷ rolling-median velocity, rework at observed rate, queues at observed medians |
| **Pessimistic (P~80)** | Remaining ÷ slowest sustained velocity, plus named risks materialising (§12), plus tail at full regression scope |

- PERT-style weighting `(O + 4M + P)/6` (10 §4) may summarise the
  three points for internal planning, but the range itself is what
  gets reported; the summary never replaces it.
- The range must widen as the horizon grows: a next-chapter range
  is narrower than a three-chapters-out range, because scope,
  velocity, and regression growth compound. Equal-width ranges for
  near and far chapters are a tell of fabrication.
- If the pessimistic point is unbounded ("depends on X"), say so
  and name X with its unblock condition instead of printing a date
  nobody believes. A bounded likely point + named unbounded risk
  beats a fake P80.

### 6.2 Calibration

- After each chapter (and each cycle with enough Done units),
  compare forecast vs actual: did Done land inside the range, and
  where? Ranges that always miss on the same side get widened or
  shifted by the observed bias — recorded in the ledger (§4).
- Estimate-vs-actual ratio by unit kind feeds size-class weights
  (§5.1) and the familiar/novel multipliers (§3.2). Calibration is
  the mechanism by which chapter N+1's estimate earns narrower
  ranges than chapter N's; without it, ranges stay wide forever.

### 6.3 Confidence rating

Confidence is rated separately from the range — a wide range can be
high-confidence ("we know it is 8–14 cycles") and a narrow one
low-confidence ("3 cycles, if nothing surprises us, which it will").

| Confidence | Evidence required |
|---|---|
| **High** | Inventory counted and frozen for the window; ≥3 cycles of velocity on this chapter; no XL/novel unit remaining unspiked; bottleneck measured; tail units counted |
| **Medium** | Inventory counted; velocity from previous chapter or 1–2 cycles here; XL units spiked; main risks named with triggers |
| **Low** | Inventory partial or scope still moving; velocity borrowed/analogous; unspiked novel work on the critical path |
| **NOT RUN** | No counted inventory or no accepted actuals — no range is issued (§0, §5.1) |

Any single Low factor caps the rating at Low; confidence is a
weakest-link judgement, not an average. The report names the capping
factor — that factor is usually the next spike or decision to chase.

## 7. Building the ETA

### 7.1 Formula

```text
Remaining weighted units (by stream, §3 + §5.1 weights)
  ÷ velocity per stream (rolling median, §5.1)
  → stream durations; chapter duration = critical path through
    streams + queues (§5.2–5.3), not the sum and not the average
  + integration / regression / compat / proof / release tail
    (counted units, §3.1 — if already in streams, do not re-add)
  + milestone buffer (§7.2)
  = ETA range (three points, §6.1) from a stated start date
```

- State the start point: "from today", "from Ch.N−1 release +
  watch", or "from scope freeze". An ETA without a start point and
  a scope-freeze state is uninterpretable.
- Calendar conversion names its capacity assumption: cycles per
  month actually available to this chapter (after other commitments,
  decision latency, and Neonyne-gate waits), not calendar time
  divided by hope. If capacity is part-time or bursty, the range
  says so in cycles first and calendar second.

### 7.2 Buffer policy

One buffer, visible, at milestone level (10 §4): starting proposal
+15–20% on the likely point for familiar-scope chapters, larger —
or an explicitly wider P80 — when novel work remains. Buffer is
owned by roles/01, spent only against named risks (§12), and its
remaining balance is reported each cycle. Task-level padding hidden
inside unit sizes *and* a milestone buffer *and* pessimistic
velocity is triple counting; the report states which single
mechanism carries the uncertainty.

### 7.3 Worked example (illustrative only — not an Eclipsia forecast)

A hypothetical chapter: 46 counted units, 18 Done, remaining
weighted units = 52 across two streams. Sprite stream: 24 weighted
units left, velocity median 6/cycle (cycles: 5, 6, 7) → 4 cycles
likely. Quest/scene stream: 28 left, velocity 7/cycle → 4 cycles.
Critical path runs through scenes → boss (L, in scene stream) →
regression tail (counted, 1 cycle) → release holds (68, ~1 cycle
calendar). Likely ≈ 4 + 1 + 1 = 6 cycles; optimistic at best
sustained velocities ≈ 5; pessimistic at slowest sustained +
one rework loop on the boss ≈ 8. Report: "ETA 5–8 cycles from
scope freeze, likely 6, confidence Medium (velocity from previous
chapter; boss unspiked caps confidence), next re-estimate at cycle
end or on boss spike result." Note what is absent: a date, a
percentage, and any claim about a real chapter.

## 8. Chapter-shape adjustments (inputs from 62 / 68)

- **Standard vs arc-climax vs rest chapters** start from 62 §8
  counts (scenes, words, cast, systems) as the inventory skeleton;
  estimation then prices them. Arc-climax chapters (3/8/12) carry
  more weight-3 beats and L units — their ranges are wider, and
  that is correct, not a planning failure.
- **Chapter 1 is not a template.** It carries first-system,
  first-pipeline, and must-not-paint costs (68 §12) that inflate
  some unit kinds and lacks regression-over-previous-chapters that
  inflates later ones. Using Ch.1 velocity raw for Ch.2+ without
  both adjustments is a named error (§15).
- **Regression growth is priced per chapter** from 68 §8 scope:
  routes, goldens, anchors for every shipped chapter. If regression
  units exceed ~a third of remaining weighted work, flag it —
  the lever is segmentation/automation (68 §8.3), not skipping proof.
- **New-system chapters** (form unlocks, §3.1) carry tutorial,
  balance-anchor, save-flag, and recap units that pure-content
  chapters do not. The inventory must show them or the ETA is
  understated by exactly the work nobody listed.

## 9. Re-estimate cadence and triggers

- **Cadence:** re-estimate every cycle (same interval as velocity,
  §5.1), at every gate (10 §7, 68 §11), and before any commitment
  is made from the forecast. The roadmap update each cycle carries
  the current range or an explicit "unchanged, basis still valid".
- **Triggers (re-estimate immediately, don't wait for cadence):**
  scope change >~10% of remaining weighted units; a unit kind's
  actuals deviate >~50% from its size class twice running; QC
  failure/rework rate shifts materially; a blocker lands on the
  critical path; bottleneck capacity changes (checker, integrator,
  verdict latency); a spike result lands on an XL unit.
- **Versioning:** each forecast is dated and kept: range, confidence,
  inventory count, velocity basis, assumptions. The history is the
  calibration data (§6.2) and the audit trail when a range moves —
  "the ETA slipped" must always be answerable with which input
  changed: scope, velocity, queue, or tail.
- **Burnup, not burndown:** report Done weighted units *and* total
  counted weighted units over time. Burndown alone hides scope
  growth; burnup shows both lines and the gap is the forecast.

## 10. Reporting format

Copy-ready; every field required, `NOT RUN` where evidence is absent:

```text
CHAPTER <n> ETA — <date of estimate> (supersedes <prior date>)
Scope state: frozen / moving (<units added/cut since last estimate>)
Inventory: <total units> counted · <Done> accepted · <WIP> in progress
  Remaining weighted units by stream: <stream: n, stream: n, tail: n>
Velocity basis: <cycles used, values, median per stream>
  (or: NO ACCEPTED ACTUALS — ETA NOT RUN; spike plan: <...>)
ETA range: <optimistic>–<pessimistic> cycles from <start point>,
  likely <n> · calendar equivalent at stated capacity: <window>
Confidence: High/Medium/Low — capped by <factor>
Critical path: <chain of units/queues that sets the range>
Bottleneck: <queue/capacity> · buffer remaining: <n>
Top risks to range: <risk → trigger → effect on range> (max 3)
What would narrow/move this range: <spike, decision, cut options>
Next re-estimate: <cycle/gate/trigger>
Label: forecast (not a commitment; no public date promised, 68 §11)
```

Language rules:

- Quote the range and confidence together; never the likely point
  alone, never the optimistic point as "the ETA".
- Movement is explained by input ("range widened: +6 weighted units
  scope, velocity median 7→6"), never by mood ("feels slower").
- NOT RUN / BLOCKED items inside the chapter (device proof, verdict
  waits) appear in the report with owner + unblock condition; an ETA
  that silently assumes them away is invalid.

## 11. Using the forecast for decisions

- If likely/P80 exceeds the runway or target window, the estimate's
  job is to rank units by range contribution so 10's cut order
  (Could → Should → content quantity → variants) can be applied
  with prices attached. Every promoted unit names what moves down
  (10 §8).
- Levers, in honest order: cut/defer scope; spike the XL unknown to
  narrow the range before cutting blindly; relieve the measured
  bottleneck; sequence work so the critical path starts earlier.
  "Work faster" without a mechanism is not a lever and never
  changes a published range.
- Never balanced by: cutting QC/regression/compat units, assuming
  first-pass art approval, assuming zero rework, or borrowing
  buffer silently. Those moves convert schedule risk into quality
  and save-compat risk, which 68 forbids trading away.
- A commitment made against a Low-confidence range must record that
  fact and the cut list that will be executed if the pessimistic
  point materialises — agreed while calm (10 §7 kill criteria).

## 12. Risks, unknowns, and spikes

- Each material risk gets: statement, trigger (observable),
  range effect if it fires, owner, and response (spike now /
  contingency units held / accept with wider P80) — 10 §6 register
  shape, estimation fields added.
- Unknowns are not risks: an unknown ("how long does a 16-dir
  stretch set take?") needs a timeboxed spike producing one real
  unit through the full pipeline, after which it becomes a sized
  unit kind. Spikes are counted units with their own Done
  definition: a measured actual + a written verdict.
- Assumption log rides with every forecast: capacity, scope freeze,
  dependency dates, verdict latency. An assumption that fails is a
  re-estimate trigger (§9), not a footnote.
- **Identity basis:** D24–D26 reconciled in BOUNDARIES cycle 19.
  Estimates price Dual daggers + 0 idle crystals; Sword/Scythe and
  12-shard route are paused (price only on a future decision).
  Gates remain NOT RUN until evidence.

## 13. Checklists

**Before issuing any ETA:**

- [ ] Inventory counted by kind (§3.1), statuses current, cuts logged
- [ ] Done = accepted/final only (art/MC: 100% packet + Neonyne PASS); 100% packets awaiting verdict are WIP, zero velocity; queues reported separately
- [ ] Velocity from accepted actuals, rolling median, cycles named
- [ ] Tail counted: integration, regression, compat, proof, release
- [ ] Critical path and bottleneck named; parallelism evidence-based
- [ ] Three-point range + confidence + capping factor (§6)
- [ ] Single buffer mechanism, balance stated (§7.2)
- [ ] Start point, capacity assumption, scope-freeze state stated
- [ ] Labelled forecast/estimate/commitment correctly (§1)

**Per cycle:**

- [ ] Ledger updated: Done units, cycle times, rework loops, blockers
- [ ] Burnup updated; scope delta since last estimate explained
- [ ] Triggers checked (§9); re-estimate issued or "unchanged" justified
- [ ] Calibration: last forecast vs actuals recorded (§6.2)

## 14. QC gates — PASS / FAIL / NOT RUN / BLOCKED

**Gates (2026-12-28): NOT RUN;** owner = roles/01 + roles/02;
checker = independent reviewer (maker of the estimate does not
grade it; code QC per PB-D14, art verdict = Neonyne);
unblock = named evidence per row. Cite qualified (`125 EST1`,
BOUNDARIES tie-break rule 8). No gate passes on this document alone.

| Gate | PASS requires | Default today |
|---|---|---|
| EST1 Counted inventory | Current chapter inventory per §3.1 with statuses; independent spot-count agrees | NOT RUN |
| EST2 Actuals ledger | Ledger (§4) live for ≥1 chapter/cycle set; estimate-vs-actual ratios computable by kind | NOT RUN |
| EST3 Velocity evidence | ≥3 cycles of accepted-unit velocity per active stream, or ETA honestly NOT RUN | NOT RUN |
| EST4 Range calibration | ≥1 completed chapter forecast-vs-actual review; bias correction applied or justified | DEFERRED (no completed chapter forecast yet) |
| EST5 Reporting honesty | Last 3 ETA reports match §10 format; no single-date or %-only claims found | NOT RUN |
| EST6 Re-estimate discipline | Cadence + trigger log (§9) shows re-estimates on schedule and on trigger | NOT RUN |
| EST7 Tail priced | Regression/compat/proof/release units present in inventory and growing per 68 §8 | NOT RUN |
| EST8 No false commitment | No public/promised chapter date exists that traces to a forecast (§1, 68 §11) | NOT RUN |

NOT RUN blocks any "chapter ETA" claim beyond the §10 format with
its missing-evidence fields shown. BLOCKED names blocker + owner.
DEFERRED rows do not age as NOT RUN (BOUNDARIES rule 8).

## 15. Anti-patterns / ban list

1. **Single-date ETA.** *Test: a date quoted without range,
   confidence, and basis.* Banned outright outside a recorded
   Neonyne commitment.
2. **Percentage-complete theatre.** "80% done" with no unit count.
   *Test: ask "80% of what counted units?" — no answer, no estimate.*
3. **Velocity from activity.** Hours, tokens, files, or started
   units as throughput. *Test: Done count unchanged while velocity
   claims rise.*
4. **Maker-done = Done.** Candidate art, un-QC'd code, unintegrated
   scenes counted as progress. *Test: status audit vs §3.3.*
5. **Tail-free estimate.** Content units priced, regression/proof/
   release assumed free. *Test: §3.1 tail rows missing or zero.*
6. **Parallelism fantasy.** Remaining ÷ lanes with a saturated QC/
   integrator/verdict queue. *Test: queue time > work time (§5.2).*
7. **Chapter-1 template.** Later chapters priced at raw Ch.1 velocity
   (or Ch.1 priced at later-chapter velocity). *Test: §8 adjustments
   absent.*
8. **Twelve-chapter sum.** Adding chapter ranges into a game-complete
   date without sequencing, watch/retro gaps, and compounding
   uncertainty (§1).
9. **Silent scope absorption.** New units added, range unchanged,
   no log. *Test: burnup total line moved, report didn't mention it.*
10. **Buffer triple-count / buffer theft.** Padding in sizes + buffer
    + pessimistic velocity; or buffer spent without a named risk.
11. **Defending the old range.** Inputs changed, forecast didn't.
    *Test: §9 trigger fired, no new version issued.*
12. **Cutting proof to save the date.** QC/regression/compat units
    removed to narrow the range (§11). Banned outright (68).

## 16. Open decisions

For coordinator / Neonyne; defaults above are `[Proposal]` until
decided. None blocks counting units or starting the ledger now.

1. Cycle definition for velocity (calendar week vs studio cycle)
   and where the ledger + burnup live (studio file vs tool).
2. Starting size-class weights (S/M/L/XL ratios, §5.1) until
   measured cycle-time ratios replace them.
3. Buffer percentage and who may spend it (§7.2), per chapter type.
4. Capacity assumption for calendar conversion: cycles/month
   actually available to chapter work, and how Neonyne-gate latency
   is represented.
5. Sword/Scythe future decision (paused, D26) — estimate impact
   is re-priced only if Neonyne unpauses them, §12.
6. Whether a simple Monte-Carlo over unit ranges replaces the
   three-point method once ≥2 chapters of actuals exist (§6.1) —
   only if it stays explainable in the §10 report.

## 17. Sources and pointers

Method synthesis in own wording from 10 (estimation §4, critical
path §5, risk register §6, gates §7, cut order §8, DoD §9 — source
list lives in 10 §11), chapter scope inputs from 62 (§7–8, §12),
and release/regression/cadence constraints from 68 (§8, §11, §13).
No new external sources are claimed by this file; re-verify any
quoted heuristic under 44 before treating it as measured fact.
