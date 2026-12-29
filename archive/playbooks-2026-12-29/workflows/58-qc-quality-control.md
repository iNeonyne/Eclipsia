# 58 — QC: Quality Control (Independent Inspection + Acceptance Gates)

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: 58 — QC: Quality Control. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = this file; unblock = body evidence.
Unity move: read `146-unity-unity7.md` first (roles: `../146-unity-unity7.md`); this file's Blazium/GDScript/HD-2D specifics are fallback/history where they conflict with PB-D1/PB-D6/PB-D12 amended. Clean workflow: C#, Addressables before first build, glTFast GLB, Humanoid, bridge/guard proof, M2 meshes only, MC hourly only.

**D24–D28 audit sync (2026-12-28):** QC criteria must encode current locks, not superseded ones — idle **0 floating crystals** (D24, validators enforce idle-0), Dual pure-crystal daggers separate combat layer / Sword+Scythe paused (D26), D25 identity (no ear/chest/side core, 8-orb spine core, purple scarf); residency over the D27 ~512 MiB guide is **WARN debt, not a budget FAIL gate** (no hard RAM cap); border/wall-ring absence is D28 design, never a FAIL leg (vista fallback = G3 collision debt). 'Form swap'/'max shards' text below is paused-form material, not a Ch1 gate.

> Summary: 1. Verdict in one page; 2. QA vs QC vs testing — why this file exists beside 27; 3. Independence: maker–checker and the LLM-judge problem; 4. QC entry: frozen subject, criteria, acceptance vs done; 5. Inspection method: Fagan, size caps, perspectives, checklists; 6. Automated QC: validators, lint, and their limits; 7. Visual QC: goldens, capture matrix, contact sheets; 8. Build QC: BVT + last known good; 9. Defects: severity, priority, triage, lifecycle; 10. Coverage: 100% inspection vs sampling; 11. Game-specific QC gates (NOT RUN until run); 11A. Art QC: maker conformance, proof-claim QC, Neonyne look verdict; 12. Flaky tests, invariants, fuzzing; 13. Verdict taxonomy, waivers, debt register; 14. Independent QC agent brief (copy-paste); 15. Metrics, escapes, process improvement without tampering; 16. QC gates QC1–QC8 (checklist; NOT RUN until run); 17. Anti-patterns / banned claims; 18. Open decisions; 19. Sources.

**Gate ownership:** owner = 58 playbook maker; checker = independent agent for code/technical proof
(maker ≠ checker), user look verdict for art (no art-QC gate, PB-D14); every gate measurable
(count/threshold/capture/device rung) with evidence path, else **NOT RUN** with unblock condition.
Budgets = BOUNDARIES.md pointer. Researched 2026-12-27 (QC theory/inspection science · game-industry
practice · automated/agent/visual QC). Direction per header locks (HD-2D, BOUNDARIES PB-D1–PB-D15;
supersedes the pre-lock "3D isometric" wording) — Blazium 0.9.149 (Godot 4.8 line), agent studio,
**makers never self-QC code/proof** (PB-D14; art = maker conformance + Neonyne look verdict, §11A), verdicts **PASS / FAIL / NOT RUN / BLOCKED**, Neonyne
gates publish/identity/device/listening. Accessibility IN SCOPE (2026-12-28 lock); see header.
Excluded: localization, marketing, monetization.

**Labels:** `[Sourced]` cited in §19 · `[Proposal]` Eclipsia recommendation/starting threshold,
**not measured** · `[Verify]` confirm in Blazium 0.9.149 / on device before claiming. Several
game-QC/multi-agent sources are vendor/practitioner summaries; numbers via summary are directional
until primary checked.

**Boundaries:** this Playbook owns the **QC decision system** (entry, who judges, evidence, defect
classification/triage, PASS/FAIL/BLOCKED, escapes changing gates). Not re-owned: QA/playtest + proof
ladder (27), test craft (40), asset budgets/import (41), CI/headless mechanics (57), release (35),
balance (48), art direction (30). §11A owns art-QC decision system (maker conformance + proof-claim
QC + Neonyne look verdict; no art-QC gate); model/validator catalogue stays 41 §16. Role 11 is the
*who*, this file the *how*. Budget needed → budget owner wins.

> **Environment-fit pointer (2026-12-28):** 04 owns environment↔cast cohesion (EF1–EF9, all NOT RUN,
> proposals until A/B + Neonyne verdict). This file owns verdict method; EF9 A/B evidence
> (locate/silhouette/perimeter ΔL*/blind belongs-vs-pasted) recorded here, but no art-QC gate —
> maker conformance + Neonyne look verdict decide.

## 1. Verdict in one page

QC stops the studio lying to itself at speed. Famous broken launches (Cyberpunk 2077, Batman: Arkham
Knight PC, Anthem — §11.4) were **not detection failures**: state was known, governance overrode
signal, fake slices substituted for pipeline proof, weakest configuration under-tested/hidden
`[Sourced]`. Agent-studio analogue: cycle speed for ship date, mock/concept/editor-only capture for
fake E3 demo. This Playbook makes that override impossible to do silently.

**The twelve QC rules** (developed below): **1** maker never gives QC verdict on substantial work;
maker self-checks + declares limitations, independent checker judges frozen subject (§3)
`[Sourced]`. **2** no QC entry without frozen subject + pre-written criteria; missing entry evidence
= **BLOCKED** (§4). **3** deterministic first, judge last (§6) `[Sourced]`. **4** cap QC unit size:
code ≤200–400 changed lines/review, hero assets individually, batch caps props/screenshots/criteria
(§5). **5** preparation first, adjudication second; independent findings before maker's
conclusion/other verdicts (§5) `[Sourced]`. **6** assign perspectives, not generic review —
player/adversarial/integrator/performance/continuity (§5). **7** BVT gates everything; QC stays on
last known good (§8) `[Sourced]`. **8** PASS is bounded (subject/version, criteria, evidence,
defects, NOT RUN); never implies uninspected areas, device feel, listening, identity, publish
readiness (§13). **9** severity ≠ priority, separate fields (§9) `[Sourced]`. **10** coverage
follows risk + homogeneity: 100% critical; sampling only large homogeneous proven batches; failed
sample = containment, never resample until pass (§10). **11** verify every fix independently incl.
adjacent regression (§9) `[Sourced]`. **12** track escapes, change process on repeats, don't tamper
after single points (§15).

**Evidence strength** `[Sourced]`: (1) deterministic validators/tests, (2) fixed-condition captures
vs independently approved goldens, (3) independent QC agent briefed to falsify against binary
criteria with self-generated evidence, (4) taste last, never alone; identity/look stays Neonyne's.

## 2. QA vs QC vs testing — why this file exists beside 27

ISO 9000:2015 via ASQ: **QA** = confidence requirements *will* be fulfilled (system, preventive);
**QC** = fulfilling requirements (specific output, detective); QC is a subset of QA. **Testing** is
one QC evidence method, not a synonym; inspection can examine
requirements/designs/code/scenes/models/docs before anything runs `[Sourced]`.

| Function | Question | Eclipsia home |
|---|---|---|
| QA | Will our way of working reliably produce acceptable work? | Playbooks, templates, maker/QC separation, pipelines (27 + studio) |
| QC | Does **this** build/scene/model/batch meet its requirements? | **This file (58)** |
| Testing/playtest | What happens when it runs / a fresh player plays? | 27 (proof ladder, playtest), 40 (test craft) |

Adopt **FQA** (works as intended, vs design) vs **CQA** (platform accepts it, vs platform
requirements) `[Sourced]`: here FQA = works as designed, CQA = Google Play/Android accepts and keeps
it (§11.3); "plays fine on the POCO" is FQA, never store-ready. Embedded-vs-central split (e.g.
Paradox) maps to maker checks vs independent QC — an embedded checker who helped design is a maker
for QC purposes `[Sourced]`. Quality ownership/metrics/risk/release readiness stay in-studio:
outsource execution, never the verdict. **Does not transfer:** ISO certification/audit bureaucracy.

## 3. Independence: maker–checker and the LLM-judge problem

### 3.1 Why separation works, and when it is theatre

Author reads what was meant, not what is present (Fagan) `[Sourced]`; a QC agent inheriting maker
reasoning inherits blind spots. Value lives in **independence details**, not headcount `[Sourced]`:

- **Fresh context** (artifacts/diff/evidence, not maker conversation); **different instructions**
  (falsify, not finish/improve); **no maker rationale/report/self-assessment** in brief (ignore +
  flag if provided).
- **External evidence checker generates itself** (re-runs validators, renders captures).
  Self-correction without external feedback frequently degrades (Huang et al., ICLR 2024, via
  summary); generator + sound external verifier vastly outperformed self-critique in reported
  plan-verification `[Sourced, via summary]`.
- **Blocking authority** (advisory QC has no teeth); proposer ≠ approver by process.
- **Ideally different model family:** correlated error — when two models both err, same wrong answer
  ~60% vs ~33% random (ICML 2025, 350+ models, via summary) `[Sourced, via summary]`. **Same-model
  unanimity is one correlated prior, not proof.** Debate adds little beyond majority voting (Choi et
  al. 2025, via summary); spend on independent evidence + one strong checker.
- Weak practitioner A/B (100 tickets, direction only): adversarial fresh-context checker caught
  34/100 defects vs 11/100 self-review `[Sourced, weak]`.

Second agent **helps** with new information, written criteria, adversarial brief, blocking power;
**rubber-stamps** with same context, maker's rationale, "is this good?", advisory only, same-model
votes as verification.

### 3.2 LLM-judge biases QC must design around

A QC agent is an LLM judge with measured biases `[Sourced]`:

- **Position:** same-quality swapped pairs — consistency GPT-4 65.0%, GPT-3.5 46.2%, Claude-v1 23.8%
  (Zheng et al. MT-Bench 2023, via summaries); newer judges smaller bias on natural pairs, unproven
  on same-quality. **Rule:** pairwise, **order swapped**, blind labels, randomised order; win only
  if both orders agree, else tie.
- **Verbosity:** padded zero-information answer fooled weaker judges 91.3%, GPT-4 8.7%. **Rule:**
  maker report length/confidence earns nothing; exclude from brief.
- **Self-preference:** ~10% GPT-4, ~25% Claude-v1 higher own-family win rate (MT-Bench,
  inconclusive; later work: preference tracks recognition, via summaries). **Rule:** same-family
  maker+checker = stated lower confidence; criteria/evidence carry verdict.
- **Style/sycophancy:** confident/formatted preferred; verdicts flip on detailed (even wrong)
  reasoning. **Rule:** evidence first, structured verdict after, no maker reasoning upstream.

**Reliability** `[Sourced]`: **3–7 binary/ternary criteria** with pass/fail/borderline examples, not
1–10 scores; pairwise > absolute for A-vs-B; **reference-guided** (golden/spec) >> reference-free;
calibrate on labelled golden set before gating; beware raw agreement (always-pass judge: 90%
agreement, κ=0). Pin judge model+prompt/rubric version; recalibrate on change. `[Proposal]`
**Seeded-defect calibration:** golden set of known-good/bad (flipped normals, wrong pivot/scale,
off-palette, broken quest flag, invariant break); every brief/model/rubric change must catch seeded
defects at stated rate before PASS gates real work; catch-rate reported with verdicts; planted
defects as hard as real ones.

**Limit:** MT-Bench agreement (GPT-4 85% vs human–human 81%) is chat helpfulness, not art/game feel;
no sourced evidence LLM judges agree with humans on isometric art direction. QC judges **conformance
to spec/rubric**; beauty/identity/fun = playtest (27) + Neonyne.

## 4. QC entry: frozen subject, criteria, acceptance vs done

- **Acceptance criteria** (item-specific) + **Definition of Done** (shared bar) both required to
  finish; **Definition of Ready** = entry conditions `[Sourced]`. Criteria binary enough for
  non-maker yes/no from evidence; "looks good/polished/matches style" are not criteria without
  references, measurable bounds, or named owner verdict.
- **Entry/exit criteria** ISTQB-standard; running out of time is an exit condition only if
  stakeholders explicitly accept risk `[Sourced]`.

`[Proposal]` **QC entry checklist** (all required, else BLOCKED): **1 frozen subject** (exact files
+ version/hash/build; change mid-QC resets verdict); **2 pre-written criteria** (acceptance + DoD +
budget/spec version, 41 assets / 48 balance); **3 references/goldens** for comparative judgement;
**4 evidence route** (which validators/tests/captures/device decide which criteria); **5 maker
self-check + declared limitations** incl. NOT RUN list (hygiene, not QC); **6 scope boundary**
(explicitly not judged).

`[Proposal]` **Four distinct gates:** QC entry → QC exit (independent verdict, defects, NOT RUN
explicit) → integration entry (PASS or accepted pass-with-required-fix, no unresolved S1) →
owner/release exit (Neonyne device/listening/identity/publish). **BLOCKED** = cannot judge; **NOT
RUN** = required check not performed; neither converts to PASS, adjacent PASSes never upgrade them
(desktop ≠ device; visual ≠ budget; spec audio ≠ listening).

**Milestone acceptance** `[Sourced]`: written deliverables before milestone (features, counts,
thresholds, defect ceilings — not "alpha quality"), named non-maker reviewer, **rejection with
reasons**, cure/resubmission with regression scope, partial acceptance carrying missing items.
Alpha/beta/RC have no standard criteria — Eclipsia publishes its own per chapter. **Deemed
acceptance does not transfer:** Neonyne's silence is never a publish/identity/device/listening go.

## 5. Inspection method: Fagan, size caps, perspectives, checklists

### 5.1 What inspection evidence actually says

Fagan (IBM, 1976): planning/entry → overview → **individual preparation** → meeting → rework →
follow-up; meeting logs defects, does not redesign `[Sourced]`. **90–95% of defects found in
individual preparation**; meeting adds ~5–10%, mainly removes false positives — **parallel
independent preparation is the engine, discussion is adjudication.** Roughly **one fix in six** may
be wrong/introduce a defect `[Sourced]`.

Effectiveness honestly `[Sourced]`: quoted 60–90% detection is single-company high end; fitted
most-likely **~57%** design and code inspection (design 25–84%, code 19–70%), ~1.5 vs ~6
staff-hours/defect vs testing, ~15% of project cost historically. Informal PR review ~15–30% defect
removal (synthesis; denominators differ, directional). Modern review also transfers knowledge
(Bacchelli & Bird: ~14% of 570 Microsoft comments were defect comments) — don't count as defect
removal.

**Size/speed cliff** `[Sourced]`: SmartBear/Cisco (~2,500 reviews, 3.2M lines) detection drops
beyond **~200–400 lines**/review, ~300–500 lines/hour, sessions ≤60–90 min. Caveat: vendor tooling,
70–90% yield claim conflicts with 15–30% — use for **cliff**, not yield. Fagan ~100–125
statements/hour preparation agrees.

`[Proposal]` **Translation:** subject size per QC assignment (changed lines/files, asset count,
scene complexity, captures, criteria). Defaults: code ≤400 changed lines (split larger;
architecture/save/progression/combat get multi-perspective inspection regardless); hero/unique
assets individual; prop batches capped, item verdicts for sampled items (§10). Agent fatigue
analogues: context overload, priming, batch blindness, thumbnail-only evidence — cap batch, require
full-size/in-context evidence.

### 5.2 Directed reading beats undirected reading

Checklist/scenario/perspective-based reading (PBR) beat ad hoc; rankings vary (PBR +21–30%
individual detection NASA-context; ~35% scenario-based in some experiments; one UML study PBR ≈
checklist) `[Sourced]`. Robust conclusion: **assign defect-seeking directions.**

`[Proposal]` **Perspectives** (substantial work ≥2): **player**
(understand/navigate/fight/recover/progress); **adversarial tester** (soft-lock, duplicate,
disappear, corrupt, illegal transitions, boundaries §12); **integrator** (scene fit, naming, scale,
streaming, collision, animation, dependencies); **performance** (target Android tier; budgets
08/29/41/52, QC checks conformance + evidence); **continuity/identity** (canon, colour law,
cast/style family — conformance only, verdict Neonyne's).

### 5.3 Checklist science

Expert failures are skipped known steps, not ignorance (Gawande). Good checklists: short (~5–9 items
aviation, <1 minute), precise, tested, "killer items", defined pause points, revised from escapes,
someone authorised to stop the line `[Sourced]`. Mixed evidence instructive (WHO surgical 11%→7%
before/after; Ontario mandate 200k+ operations ~no improvement) — a checklist nobody pauses for does
nothing. Inspection checklists ~10–20 most-violated items, add for escapes, prune stale, automate
mechanical (Cohen via SQRBOK) `[Sourced]`. `[Proposal]` **Evidence pointers, not bare ticks:**
killer items cite file/hash, capture, test output, scene path, device result, or explicit NOT RUN.
Style items a linter can check never belong on agent checklists.

## 6. Automated QC: validators, lint, and their limits

**Two-stage asset gate** `[Sourced]`: Stage 1 spec conformance —
`~/workspace/tools/bin/gltf-transform validate` every GLB (Khronos glTF-Validator NOT INSTALLED —
never invoke; report archived; errors fail, warnings may escalate). Stage 2 studio budgets (tris,
draw calls/materials, texture/VRAM, UV, bones/influences, naming/manifest) — spec-valid can still
carry 150k polygons. Budgets per class from 41 + device profiling, **never copied from web
examples**. Blender validators same rule-id pattern (stable IDs, severity, global→type→asset)
`[Sourced]`.

Rules `[Sourced+Proposal]`: **QC re-runs validators independently** (maker report ≠ evidence);
**verify the gate** (known-bad fixtures per rule on validator change; pin version; never-failed
validator = NOT RUN, not PASS); **tiering** (fast seconds–minutes lint/unit/validators/diff-scoped
gates every change; deep capture matrix/fuzz/device at milestones; pre-commit hooks fast or
bypassed, enforcement in pipeline/CI 57); **lint earns its place** (Google Tricorder: blocking rules
near-zero false positives, review-level ≤10% "not useful", track acted-on vs ignored — ignored >10%
→ fix/demote/delete `[Sourced]`; GDScript `gdlint`/`gdformat --check`/`gdparse` + typed GDScript +
engine check-only/import, 40 owns craft; **suppression comments are QC findings**). **Limit:**
validators check spec/budget, "not against your intentions" — valid in-budget wrong-in-context must
fail capture/integration QC; automated PASS + visual FAIL and vice versa are both real, neither
waives the other.

## 7. Visual QC: goldens, capture matrix, contact sheets

Visual regression = capture → pixel-compare vs approved baseline → fail beyond tolerance → diff
image. Two tolerances: per-pixel threshold (pixelmatch default 0.2), differing-pixel ratio (commonly
0.01) `[Sourced]`. Hard lessons `[Sourced]`: **determinism is the whole game** (freeze
animation/time/data/seed, mask dynamics); **loose budget hides change** (missing 24×24 icon = 0.063%
of 921,600-px frame, invisible under 1%; threshold 0 flags 9,516 px on 1-step change; 1-px shift
out-diffs real regression; strict SSIM 0.99 flagged 20.8% unchanged pages); **diff = change detector
+ review**, never quality verdict. Anti-patterns: visual-testing everything, unmasked dynamics,
**blind baseline update**, visual tests instead of functional assertions.

`[Proposal]` **Visual QC contract:** **deterministic capture or NOT RUN** (fixed camera matrix,
seed, time/weather, animation frame, resolution, renderer/settings, masked dynamics, **capture
manifest** — scene, camera, seed, frame, renderer/driver, build/commit; no manifest = not evidence;
goldens per preset/device-class under `gl_compatibility`, desktop never clears device). **Region/component goldens** over
full-world frames (character pose, prop contact sheet, UI screen, one plaza vista), tight per-region
thresholds, **diff clusters reviewed regardless of global ratio**; report changed count/ratio + SSIM
+ diff image. **Maker never updates own golden** (QC approval, before/after/diff); diff failure =
"changed, needs review", never auto-FAIL quality or auto-update. **No single beauty shot:**
validator report + **true-scale contact sheet** beside reference + **silhouette sheet** at small
tile + turntable for hero/character (back, neutral clay) + in-context iso capture `[Sourced
practice, Proposal adoption]`; QC renders from fixed matrix itself. Headless capture behaviour
(dummy vs Xvfb/real renderer, settle frames + `frame_post_draw`, shipped-renderer match, nonzero
exit) **verified once on Blazium 0.9.149 and recorded** `[Verify]` (57 owns mechanics; Godot blog
results don't transfer by assumption).

Asset checklist split `[Sourced+Proposal]`: **validator** (budgets, transforms scale=1/rotation=0,
pivot, bbox, n-gons/non-manifold/zero-area/loose/flipped, UV, texture, naming regex, LOD, collision,
manifest) vs **capture QC** (silhouette at gameplay size, scale vs reference, palette/style vs set
sheet, shading artefacts, back/underside, in-context fit, day/night) vs **Neonyne-gated** (identity,
art direction, final look). Mark imported items applies/does-not-apply with reason.

## 8. Build QC: BVT + last known good

**BVT** = fixed, small, deliberately shallow checks on **every** candidate build deciding if
testable at all; failure rejects build before deep effort (ISTQB
integrity/core/stability/testability) `[Sourced]`; even Xbox cert runs BVTs first. Failure mode is
growth — keep small, **identical every build**; hunts broken *build*, not *feature*.

`[Proposal]` **Eclipsia BVT** (automated where possible, 57 mechanics): import/parse clean →
headless boot + scene smoke → new game → core loop minutes (move, fight, dash; Dual dagger layer only, D26 — no form-swap leg while Sword/Scythe paused) →
save/load round-trip → sanctuary respawn → no script errors in log (scrape stderr; never trust
single exit code) → no visible blockers in fixed captures. Manual guidance ≤20–45 min; automated
core minutes.

**Last Known Good** `[Sourced]`: BVT fail → QC stays on LKG; downstream never bases on unvalidated
code+data (highest-value import for an agent studio). `[Proposal]` BVT fail = **no feature QC, no
verdict screenshots, no milestone claim from that build**; failure narrows cause to changes since
LKG; **every verdict names build/commit + device tier (or "desktop only") + spec/criteria version +
evidence — unnamed-build verdict is void.**

Test-type naming `[Sourced]`: each gate names types — smoke/BVT (every build), functional (per
feature), regression (adjacent + fixed-defect retest), destructive/boundary (per system §12),
compatibility (device tiers §11), performance/soak (sustained §11), compliance (Play/Android §11).
N/A types (multiplayer load, anti-cheat) recorded with reason. Automate repetitive/deterministic;
judgement stays inspection/playtest.

## 9. Defects: severity, priority, triage, lifecycle

**Severity ≠ priority** `[Sourced]`: severity = player harm (reporter/QC, near-objective); priority
= fix order (severity × frequency × exposure × milestone risk × fix cost/risk). Rare unreachable
crash = high severity, low priority; title typo before demo = low severity, highest priority.

`[Proposal]` **Severity anchors S1–S4** (five tiers max): **S1 blocker** crash/hang, soft-lock, save
corruption/loss, main-quest block, Play-rejection, identity-breaking hero defect — **blocks
acceptance, makers cannot waive**; **S2 major** major feature/form/scene broken, no reasonable
workaround; **S3 moderate** partial failure/visible quality defect, workaround, bounded; **S4
minor/cosmetic** small visual/audio/polish, no gameplay effect. **Frequency**
(always/often/sometimes/once) separate field. **Every defect: severity, frequency, owner, target
build/gate — unowned = untriaged** `[Sourced]`.

**Triage is decision, not fixing/voting** `[Sourced]`: reproduces? how severe? how urgent vs
everything? who owns? Pre-sort clear cases; QC lead validates + severity, coordinator priority vs
milestone; nobody debugs in triage. Agent form: coordinator/QC pass per cycle. **Ship policy written
before needed** (definitions, triage owner, filing template, known-shippable list §13).

**Filing** `[Sourced]`: build identity, device/tier, numbered repro from known state, expected vs
actual, frequency, severity, regression flag, evidence (capture/clip/log/save); required fields few
or quality collapses. Lifecycle Open → Confirmed → In Progress → Fixed in build → **Verified** →
Closed; **"fixed" ≠ "verified"** (maker fix vs QC verify on named build + adjacent regression). QC
assigns severity + recommends priority; coordinator/owner decides final order where
schedule/identity/release at stake.

**Prevention record** `[Sourced+Proposal]` (ODC-lite): subject + frozen version, finder +
perspective, severity/priority/frequency, class (missing/incorrect/extraneous), **introduced-in**
(design/code/model/texture/rig/scene/data/build), **found-in** (maker
check/QC/integration/playtest/device/owner), trigger/evidence, fix + verification, prevention action
(validator/checklist/template/ticket-rule, or "isolated"). Without introduced/found-in, escape
metrics (§15) can't be computed. (Do not cite untraceable "ODC reduces escapes 25–40%".)

## 10. Coverage: 100% inspection vs sampling

Factory acceptance sampling (ISO 2859-1/AQL) is **lot sentencing** for identical units from stable
process — accepts/rejects batch, doesn't improve process, AQL is not permission to ship known
defects `[Sourced]`. **AQL tables do not transfer** (40 props fail differently; one hero outweighs
30 background). Manual 100% inspection detects ~80–90% industrially — **100% inspection ≠ 100%
detection** `[Sourced]`.

Decision logic `[Sourced+Proposal]`:

| Subject | Coverage |
|---|---|
| Save/load, progression blockers, crash paths, identity-critical, release build | 100% defined critical checks, automated where possible |
| Large homogeneous batch, proven pipeline | Validators 100% + stratified sample for judgement |
| New maker/pipeline/style family | 100% or enlarged sample until proven |
| Batch failed sampling | Stop, classify cause, 100% sort or remake — **never resample until pass** |
| Minor cosmetic / background props | Sample, explicit minor-defect tolerance |
| Unique boss/hero/major scene | Individual; sampling N/A |

Sample random/stratified across maker/type/scene/order; **maker-selected "best examples" are not a
sample.**

## 11. Game-specific QC gates (owner/checker: header; NOT RUN until run with named evidence)

### 11.1 Asset + audio acceptance is spec-first and two-part

Budgets/conventions defined **before** production (LOD/tri/texture/naming/pivot/collision per class;
collision separate authored artefact, never render mesh), validation scripted/blocking at
import/check-in, visual QC separate `[Sourced]` (41 budgets; §7 evidence form). Verdicts cite spec
version; accepted-against-v1 ≠ accepted when spec changes. Art status is §11A.1 only
(`blockout / candidate / production`): `production` = maker conformance + technical
validation passed, placeable/production-usable, **not** look-approved and not held at
`candidate` awaiting Neonyne; "final" is retired for art (or means Neonyne-look-approved
only). No art-QC gate (PB-D14); QC still tests art-loading code + spec conformance.

Audio `[Sourced]`: defects conditional (missing cue, pop under voice competition, desync) →
measurable criteria (format/sample-rate/channels, loudness + true-peak, loop boundary, feedback
latency), not "clear". Scriptable: file-spec, loudness/peak/clipping report, missing/unused scan,
loop click + silence. Inspection: worst-case combat voice-count/CPU, interruptions (call,
backgrounding, headset unplug, mute-on-focus-loss), phone-speaker vs headphone. **QC proves spec
compliance; listening verdict is Neonyne's** (14 owns craft/targets).

### 11.2 Mobile/Android: weakest supported device is the product

Android fragmentation (resolutions/RAM/SoC/OS/vendor layers changing background/resume, throttling,
dialog timing — same Android version, different makers = two matrix entries) `[Sourced]`. Tiered
strategy (comprehensive/smoke/spot-check/unsupported floor), small real-device spread (weakest
supported, small screen, tall/notched). Emulators replicate neither thermals, memory pressure,
multitouch/thumb occlusion, nor performance.

`[Proposal]` Milestone QC: declared tiers + unsupported floor **before** chapter acceptance;
verdicts name tier (strong-phone PASS = Tier-1 only); **sustained 20–30+ min** on weakest tier
(minute 2 ≠ minute 25; repeated loads, worst combat, memory/thermal); **interruption suite**
(call/notification in combat and save, background 30 s/5 min/long, lock/unlock, battery saver, low
storage, headset unplug, process death + relaunch into save, quit-mid-save, old-save-after-update).
Desktop/editor PASS never clears device NOT RUN; device verdict Neonyne-gated.

### 11.3 Compliance (CQA): cert discipline without console cert

Console regimes (Sony TRC, Microsoft XR, Nintendo Lotcheck) validate system-interruption behaviour
(save integrity, suspend/resume, account/network, disconnects, storage-full); failures fixed +
resubmitted, waivers explicit/granted, never assumed `[Sourced]`. No console cert here; transferable
= interruption checklist (§11.2), explicit waivers (§13), **pre-submission checklist by QC before
Neonyne publish go** (35 release steps): AAB, 64-bit, current target API, 16 KB page support,
minimal justified permissions, privacy/Data-safety/content-rating consistent, release signing, no
debuggable build, Play pre-launch report reviewed. **Re-verify dates/versions against official
Google docs at submission** `[Sourced warning]`. Android vitals thresholds (crash/ANR) =
post-release alarms with pre-agreed response (halt rollout/hotfix), cliff edges not targets.

### 11.4 Failure cases: governance, not detection

- **Cyberpunk 2077:** management knew last-gen state, released anyway; E3 demo "almost entirely
  fake"; weakest platforms unshown; delisted + refunds `[Sourced reporting]`. Slice not through real
  pipeline ≠ evidence; weakest device is the product; hiding it is a FAIL signal.
- **Batman: Arkham Knight PC:** known-for-months state, thousands of PC bugs, ~10% QA on PC,
  unrepresentative testing; sales suspended, returned 4+ months later `[Sourced reporting]`. Defect
  count/age/trend on shipping configuration is a gate input.
- **Anthem:** unsettled design, mandated engine without tooling, fake E3 slice, bulk built final
  ~12–18 months `[Sourced reporting]`. Slice must prove pipeline/budgets/tools on target hardware
  before mass production.

`[Proposal]` Banned as gate evidence: mock/PIL/concept images, editor-only captures,
strongest-device-only proof, maker beauty shots — labelled, they may inform; they cannot clear a
gate.

### 11.5 Indie scarcity ordering

"The workflow matters more than the headcount" `[Sourced]`. Under scarcity: crash → progression
block → data loss → everything else; critical path start-to-finish every milestone candidate;
highest-risk stateful systems (save/load, quest/progression, persistent data) + common actions
relentlessly; **automated smoke = highest-leverage QC investment**; adjacent-system regression is
the skipped phase that "kills you"; written scope per build; structured defect reports are QC's
product. Playtesters ≠ QA testers (fun/clarity vs methodical breakage); external humans
(Neonyne-approved) cover device feel/fresh-eyes/hardware spread, supplement never replace gates.
Test scenes/arenas (combat, save/load, state machines) are QC infrastructure.

## 11A. Art QC: maker conformance, proof-claim QC, Neonyne look verdict

Owns the **art-QC decision system** (who judges what, maker evidence, art defect/escape governance).
Not re-owned: look rules (30), model/validator checks + budgets (41 §16), texture craft (54), icon
protocol (51), Elyra/cast design (31), vegetation (45), occlusion/lighting (43/24), capture
automation (57).

### 11A.1 Authority: there is no art-QC gate — and that is not "no QC"

Standing ruling, canonical in `../studio/04-GATES-AND-QC.md` §5: **"there is no independent QC gate for
art.** Candidate art passing the *maker's* quality/consistency/scale/budget checks is usable without
an art-QC verdict; Neonyne's identity/look verdict can reject/reopen any asset. QC must not
re-impose a 'strictly-final by independent QC' art gate — and must not skip testing **code** that
loads/places/animates art, collisions, occlusion, streaming, save flags, rendered behaviour. That is
code/proof, and it is QC'd."

Art-gate creep and its opposite (refusing art-loading code QC) are both gate failures. Studio
approvers/stage gates elsewhere `[Sourced]` don't overturn this; transferable core = **staging,
measurable criteria, set-level evidence, consolidated feedback** as maker duties + clearer evidence
pack. Analogue: Pixar Braintrust — candid critique, **no authority to block**, director decides
`[Sourced]`. Mapping `[Proposal]`: maker/peer critique = non-blocking notes with evidence; Neonyne
holds look/identity; code QC independence (§3) neither weakened by art's no-gate model nor imported
into art.

**Decision-rights matrix** `[Proposal]` — four judgements, never blended:

| Judgement | Who runs it | Who can block | PASS means |
|---|---|---|---|
| Deterministic/spec checks (validator, budgets, naming, density report) | Maker runs; **independent agent re-runs** (proof claim, makers never self-QC proof) | FAIL blocks "production" status until fixed/waived | File conforms to spec version named |
| Code that places/animates/collides art | Independent QC (§§3–8) | Yes, normal QC gate | Behaviour proven on named build |
| Maker look conformance (family invariants, colour law, silhouette, line-up) | Maker, with evidence pack (§11A.3) | No independent blocker; maker must fix or declare NOT RUN/known limitation | Maker's evidenced claim, ready for verdict |
| Identity / look / "is this Eclipsia?" | **Neonyne only** | Yes — can reject/reopen any asset any time | Look approved; still not device/publish proof |

**Status vocabulary** `[Proposal]`: 41's `blockout / candidate / production` is the single art
status system; `production` = maker conformance + technical validation passed, placeable —
and is the only term for production-usable (not a separate status, and not
candidate-until-Neonyne-approves: awaiting her verdict does not hold art at `candidate`,
subject only to the §11A.3 no-gold-standard bootstrap). Retire
"final/strictly-final" for art, or redefine as Neonyne-look-approved — never
independent-QC-approved, and never a precondition for `production` use. Former contradictions in 54/51 are reconciled (both now state
no independent art-QC gate, PB-D14; re-verified cycle 14).
Any studio-side headline wording is the studio coordinator's
to sync; until then the ruling above wins in `workflows/`. Status **expires** `[Proposal]` on
palette/texel-density/camera-pitch/renderer/lighting/family-invariant change (re-open to `candidate`
until maker checks re-run, §11.1 logic); status without spec/palette/density version is not a
status.

### 11A.2 Staged maker self-check: direction → structure → finish → integration

Staged review, cheapest decisions first `[Sourced]`: direction (silhouette/proportion/composition) →
structure (part separation, consistency) → colour/surface (palette, value, detail density *beside
accepted work*) → in-context integration. Ordering: Direction → Structure → Finish → Integration;
not every asset needs every stage (icon ≠ hero character). `[Proposal]` Maker runs stage questions
in order, records evidence per stage; do not polish finish past unresolved direction/structure
("detail as rescue" banned in 30). Technical hard-fails = maker PASS/FAIL facts; look = Neonyne,
judged last vs gold standard, "never a mechanical check" `[Sourced]`.

**Checkability rule** `[Sourced+Proposal]`: bible rules must be checkable (palette/value ranges,
density ± tolerance, do/don't pairs, annotated references + negative references, material treatment
per family) or it is "visual bureaucracy" `[Sourced practitioner]`. Item maker cannot answer yes/no
from evidence → rewrite as measurable rule (30) or escalate as look question. Adjective acceptance
("hero quality") costs a revision round; measurable lines don't `[Sourced]`.

**Hard-fail vs warning** `[Sourced practice, Proposal adoption]`, agreed in advance: hard fails
break build/import/budget (engine rescaling, naming/path breaks, tris over maximum, texture
dimension violations, normal/tangent mismatch, missing required LOD/collision; catalogue 41 §16).
Warnings travel as notes (above target under maximum, slight density drift background — hard fail
hero/modular, material overage one-off — hard fail frequently placed). Severity follows placement
frequency + neighbour visibility, not maker effort.

### 11A.3 Evidence pack: the set is the unit, not the asset

Canonical failure `[Sourced]`: every prop passed individually; lined up, one brass lamp read as
painted plastic. Compare against **fixed approved benchmark**, never only last delivery
(predecessor-to-predecessor drift; agent makers differ like human artists).

`[Proposal]` **Gold-standard asset per class** (hero prop, character, environment piece, shipping
quality, in engine); evidence beside it **and** earliest accepted class member. **Calibration
batch** per new class/maker route before volume; record revision rounds/time (rising rounds =
brief/bible problem). Volume one class at a time.

**Art evidence pack** per asset/batch (reconciles §7, 30 §9.3, 54 §14, 41 capture gates)
`[Proposal]`: manifest header (name/version/hash, class, status claimed, spec/palette/trim/density
versions, camera pitch + zoom, renderer + render scale, lighting states, build/commit, maker, known
limitations, NOT RUN — no provenance = not reviewable); deterministic captures (§7: true-scale
line-up with Elyra + family, silhouette black-fill, greyscale, in-context iso, day + night,
min/default/max zoom; hero/character turntable + neutral clay); validator report (41) + density +
palette sample (§11A.4); **two-light check** `[Sourced]` (neutral for material/value, game lighting
for fit; one alone unfinished; albedo stays neutral per 54).

**Bootstrap** `[Proposal]`: no Neonyne-look-approved gold standard yet (not a
Neonyne-look-approved/`production` count) — first references approved by
Neonyne on calibration batch, then versioned like goldens (§7 maker never updates own golden; update
= reviewed before/after/diff, coordinator + Neonyne where look changes). Until a class has a gold
standard, assets stay `candidate` (not `production`), pack says so.

### 11A.4 Measurable conformance: colour, value, density, readability

Rules in 30/41/54; this owns measurement discipline + honest thresholds. Numbers `[Proposal]` until
calibrated on Briarford batches.

- **Colour law (30 G30-3):** sample albedo/trim sheet (not lit capture) for reserved hues above declared
  saturation/value cut-offs; report off-palette **area fraction**. ΔE00 bands sourced (<1
  imperceptible, ≤2 identity, >3.5 obvious) `[Sourced]`; proposed identity ≤2, environment ≤3.5,
  emissive/identity accents excluded by declaration. Night-grade captures checked separately.
- **Value before hue** `[Sourced]`: silhouette/internal value carries identification (Valve TF2);
  value/saturation bands per layer (world/characters/VFX/UI); VFX extent must match mechanical
  extent (Riot corrective redesigns `[Sourced, secondary]`). Evidence: greyscale busy-combat capture
  (Elyra/enemies/telegraphs/interactables findable at a glance); five-second test (30 §10.3) by
  non-maker where possible, record viewer.
- **Density:** practice bands ≈ within 15% uniform, 15–30% moderate, >30% non-uniform `[Sourced]`;
  proposed at 128 px/m town lock: median ±15% PASS, 15–30% warning with screen-space justification,
  >30% FAIL, per-face histogram (correct median can hide stretched hero face); declared tier (30
  §9.2) for background vs hero. Record world- vs screen-space (iso foreshortening: roofs vs walls
  read unequal) `[Proposal]`; density PASS expires on lock change (§11A.1).
- **Phone readability:** phone frame + render scale, never Blender close-up; silhouette-fill line-up
  at gameplay distance, worst pose/busiest background, HUD/thumb occlusion, moving-camera shimmer.
  "Merciless": instant who/what/danger/where; detail dying at game size is noise `[Sourced
  practitioner]`. Icon bars stay 51; world art adopts guess/5-second/silhouette/greyscale/blur
  family, bars to calibrate.
- **Day/night/interior** `[Proposal]`: named lighting states (24 presets), night value floor,
  emissive order crystal > corruption > lamp > window, AO double-darkening, interior↔exterior
  transition. Rare-lighting-only failure = follow-up; main-view silhouette failure = blocker
  `[Sourced]`.
- **Occlusion proof matrix** `[Proposal]`: subjects (Elyra/enemy/telegraph) × occluders (house,
  roof, tree, wall, interior) × fade, locked pitch. Mechanism 43/24, collision 41/60; matrix is
  code/proof, independent QC applies.

### 11A.5 Automated and AI-assisted art checks: what machines may claim

Deterministic validators first (§6, 41 §16). Beyond that:

- **Perceptual metrics are change detectors, not quality scores.** SSIM/LPIPS/FLIP need a reference;
  new asset has no ground truth, concept similarity ≠ correctness/style/readability. 283-study
  review: metric–human agreement varies, scores "should not automatically be interpreted as measures
  of perceived quality" `[Sourced]`. SSIM window averages 1–3 px pixel features; LPIPS natural-image
  trained, common training loss (circularity) — weakest for iso pixel texture. `[Proposal]` Primary
  FLIP (rendering-native, localisable) at phone parameters, mean + p95 + % above perceptibility,
  plus exact pixel-diff count (1-texel shift *is* the defect); LPIPS advisory telemetry only, never
  PASS/FAIL. Determinism (§7) before thresholds; mask dynamics, don't loosen globally; loosenings
  justified in writing on golden.
- **AI-generated art:** high tris, non-manifold/internal geometry, absent/density-blind UVs, baked
  colour ignoring conventions; topology follows generation volume `[Sourced]`. Raw output =
  sculpt/reference, never shipped class; shipped GLB passes same validator gates, no AI exemption.
  Provenance recorded at creation (tool/model+version, date, prompt/seed/source, licence snapshot,
  edits, retopo/UV/texture) — detectors can't prove a negative, metadata strips; C2PA confirms
  origin when present, absence proves nothing `[Sourced]`. No manifest = not production. Set-level
  drift: palette ΔE, density medians across set, proportion vs reference,
  repeated-motif/pseudo-text, back/underside.
- **Vision-model judging:** position/verbosity/self-preference/prompt biases `[Sourced]`; perception
  bias (what depicted over how well rendered); aesthetic scalars align poorly with experts, pairwise
  better, frontier best+worst across permutations far below experts in one benchmark `[Sourced]`.
  `[Proposal]` Defect flagger + pairwise comparator only, never final authority or stealth art-QC
  gate. Protocol: one criterion/call, binary/anchored rubric with examples + "cannot determine",
  pairwise both orders (only consistent counts), randomised sides/names, maker metadata stripped,
  different model family from generator where avoidable, evidence pack with zoomed crops not beauty
  shot. Calibration before blocking use: ≥50 human-labelled cases/criterion incl. known failures,
  held-out split, Cohen's κ + failure-recall + false-fail rate; recalibrate on model/prompt/rubric
  change; record model+version+prompt hash. Rising disagreement = rubric drift/new class.

### 11A.6 Feedback, defects, escapes, batch governance

- **Feedback format** `[Sourced]`: exact asset/file; observation (visible fact); requirement
  (brief/bible clause); requested change; priority (blocker/required/optional/later). No requirement
  nameable = preference, route as look question. Must-fix separated from optional (optional never
  silently promoted); one consolidated note per round ("most wasted rounds are not caused by weak
  art" `[Sourced]`). Neonyne verdict decomposed into this format by maker without arguing taste.
- **Outcomes:** `production` (production-usable; not look-approved), `production` with
  follow-ups, returned for specific revision
  `[Sourced]`; here "accepted" splits per §11A.1 matrix — never use it unqualified for art. Routine props don't each need Neonyne
  verdict; batches present one consolidated pack in one digest.
- **Scope change ≠ defect** `[Sourced]`: contradicting approved direction/adding
  asset/state/changing technical target = dated change decision listing affected assets + reopening.
  In brief and contradicted = maker corrects; never written = new decision, not failure.
- **Art defect taxonomy** `[Proposal]` (§9 severity): colour-law leakage, family-invariant break,
  scale/proportion, density drift, seam/stretch, repetition/collage, silhouette confusion,
  value-band violation, emissive dominance, occlusion trap, baked light, filter/material drift,
  identity-element error, provenance/licence missing. Anchors: identity-breaking hero, corruption in
  Briarford plaza, telegraph/hitbox mismatch = S1; line-up family drift, density >30%
  neighbour-visible = S2; background drift, rare-lighting = S3/S4.
- **Escapes:** Neonyne rejection after maker PASS = **owner escape** (§15), most valuable signal
  (measures maker-check quality without a gate). Repeated class → checklist/bible/brief fix, not
  maker blame. Revision rounds per asset/class tracked (stage clustering diagnoses upstream cause).
- **Batch governance:** line-ups re-run on cadence (new class, palette/density change, chapter
  milestone); caps/sampling §10 (100% hero/identity/unique, homogeneous proven sampling, failed
  sample = containment); exception register (30 §9.1, named/rare/reasoned); drift → unification
  cheapest-first (30 §9.4 light/grade → palette remap → shared materials → density → silhouette),
  never remodel-first. Review/decision log kept (asset, stage, date, decision, rejected directions +
  why) `[Sourced]`.
- **Milestone set review** `[Proposal]`: line-ups vs gold standards, fixed-scene day/night,
  greyscale/silhouette sheets, hard-fail summary, log + round counts, escape classes → Neonyne
  verdict. Informs next brief, blocks nothing itself. Vertical slice: one representative section,
  every discipline, near-final quality, before volume `[Sourced]`.

### 11A.7 Worked acceptance shape: house and tree

`[Proposal]` House: module snap gaps/overlaps, roof/front-wall fade (43), doorway/nav walk, interior
read, street repetition (invariants vs variable), skyline bands, window emissive day/night, wear
story marks, line-up vs gold-standard cottage. Tree (45 craft): canopy silhouette vs cast/enemies,
trunk/root contact, geometry-vs-card at phone size, occlusion under canopy, LOD transition, wind
shimmer, regional invariants. Each ends in §11A.1 matrix, honest PASS/FAIL/NOT RUN/BLOCKED per
judgement — currently NOT RUN for both (house texture-less test in progress, tree variants in
progress, no import/device proof).

### 11A.8 Art-QC anti-patterns

Art-gate creep (independent look PASS/FAIL, "strictly-final by QC", vision judge as stealth gate)
and opposite creep (no validator re-run/code QC) · solo beauty-shot, predecessor-anchored
comparison, Blender close-up approval, maker angle/lighting as only capture · single quality score
gating status · perceptual-metric-vs-concept or AI-detector or uncalibrated-judge PASS as proof ·
adjective briefs/bible rules, unannotated references, feedback without requirement clause, silently
promoted optional notes · status without version, production surviving
palette/density/pitch/renderer change, golden self-update. Open art-QC decisions §18.

## 12. Flaky tests, invariants, fuzzing

**Flaky tests poison agent loops worse than human ones** `[Sourced]`: agents "fix" non-bugs, churn,
learn to ignore red. Scale (via summaries): Google ~16% of 4.2M tests some flakiness, 84% pass→fail
transitions flaky; Microsoft ~4.6% flaky, most cloud failures irreproducible locally; 1,000 tests at
0.1% flake → ~2/3 PRs spurious failure. Mechanism transfers, not the rate. **Determinism is a QC
requirement** (seed, fixed timestep, no wall-clock/unseeded RNG).

`[Sourced+Proposal]` **Quarantine:** flaky test leaves blocking gate, runs advisory in every digest;
register id, first-seen, owner, **expiry** (30-day max commonly cited), flakiness evidence
(pass+fail same code), re-entry bar (N consecutive green). Expired quarantine = **BLOCKED** for that
area ("a quarantined test is a disabled safety control"). Rerun: one automatic rerun of failing test
only; pass-on-rerun = flaky-suspect logged, not clean PASS; **never rerun-until-green**. Agents
never receive unlabelled flaky reds. Small suites: fix flakes immediately, no machinery.

**Property/invariant testing** `[Sourced]`: invariants over generated sequences, shrink to minimal
cases; open-world fuzzing needs state-aware generation (valid actions/keypoints), not byte mutation.
`[Proposal]` Invariants per system: HP/energy in bounds, idle crystal count = 0 (D24); damage never negative/heals
unintentionally; quest FSM never illegal; save/load round-trip preserves state; counts conserved;
enemy never stuck (no progress N seconds); player never leaves playable bounds under random inputs;
same seed+inputs = same outcome hash. Seeded soak in fixed arena at milestones; every fuzz failure
becomes regression test with seed. **Boundary/destructive per system:** 0 HP, idle crystals >0 must FAIL validation (D24), full
inventory, spam during dialogue/cutscene, force-quit mid-save, illegal transitions,
at-and-just-beyond edges `[Sourced]`.

**Mutation spot-checks** `[Sourced]`: coverage proves line ran, mutation proves suite would notice
(esp. LLM tests clustering on model blind spots). `[Proposal]` Periodic spot-check on critical logic
(combat math, quest flags): flipping `>=` to `<` surviving = QC FAIL for test quality. Spot-check,
don't blanket-mutate.

## 13. Verdict taxonomy, waivers, debt register

Cert granularity without new top-level verdicts `[Sourced model, Proposal mapping]` (Xbox CFR /
pass-with-required-fix / issues of note):

- **PASS** — criteria met on named build/device/spec, evidence cited. Optional **PASS with required
  fix**: accepted this gate, named defects mandatory before next, debt with owner + target. **Never
  S1.**
- **FAIL** — named criterion failed; cites criterion + evidence. Successful QC outcome, not studio
  failure.
- **BLOCKED** — cannot proceed (BVT fail, no build/device, missing spec/criteria); names unblocker +
  owner. BVT-failing build BLOCKED for feature QC; QC on LKG.
- **NOT RUN** — explicitly not inspected, reason + risk; never upgraded by adjacent PASSes.
- **Waiver** — gate owner only (coordinator internal; Neonyne publish/identity/device/listening),
  written, scoped to build/milestone, expiry. **Makers cannot waive own defects.**

`[Proposal]` **One visible debt register:** pass-with-required-fix, waivers, NOT RUN risks,
quarantined tests — owner, target, expiry each; expired debt blocks next gate until re-triaged.
**Defect count/age/trend are gate inputs:** large/ageing S1/S2 or worsening curve cannot PASS on
feature completeness; report curve every gate verdict.

**Cost honesty** `[Sourced]`: 1:10:100 ladder has no traceable dataset — do not cite. Boehm &
Basili: post-delivery fix often ~100× requirements/design large projects, ~5:1 small non-critical;
171-project study found no consistent phase rise (excluding user harm/rework). Justify early QC by
**dependency + irreversibility** (identity, scale, rig conventions, save format, layout, combat
architecture), not multiplier. Prevention/Appraisal/Failure transfers: prevention =
tickets/templates/validators/small batches; appraisal = independent QC/playtest/device; internal
failure = rework/rejected assets; external = defects reaching Neonyne as finished, or players.
Scarce currencies: agent time/context, rebuild cycles, **Neonyne's attention**.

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

**Escape rate** = defects found after release ÷ all found × 100; **defect removal efficiency** ≈ 100
− escape rate, same window `[Sourced]`. No universal target; Capers Jones ~85% removal (2011) /
~92.5% (2016), best-in-class >99% — historical context, **not Eclipsia targets**. Traps: denominator
only eventually-found defects; window moves number; severity matters; better detection can look
worse; small numbers unstable (1/4 = 25% is not a process measure).

`[Proposal]` Pre-release definitions: **QC escape** (found after PASS by
integration/playtest/device/Neonyne/later QC), **phase escape** (introduced one phase, found later),
**owner escape** (first exposed to Neonyne as ready/final — tracked separately; Neonyne's attention
is a scarce gate, not free test phase). Report **counts by severity + class before percentages**,
percentages only after enough comparable batches. Capture–recapture needs ≥4 genuinely independent
inspectors, still underestimates — warning signal for major systems at most, never art/fun or
correlated same-model agents `[Sourced]`.

**SPC without fake charts** `[Sourced]`: common-cause noise vs special-cause disturbance; control
limits (what process does) ≠ specifications (what is required). Deming's funnel: compensating for
common-cause deviation (**tampering**) doubles variance. `[Proposal]` Track first-pass yield,
escapes, rework cycles, defect classes by batch. One failed asset ≠ rewrite pipeline; cluster (same
maker/prompt/template/material/scene/tool version) = investigate process; repeated class →
validator/checklist/template/ticket-rule change; isolated → fix only. No control-limit/capability
claims from tiny samples; creative variation is not manufacturing noise.

## 16. QC gates QC1–QC8 (checklist; owner/checker: header; NOT RUN until run)

`[Proposal]` Every substantial deliverable, in order; any FAIL/BLOCKED stops downstream claims:
**QC1 Entry** frozen subject + criteria + references + evidence route + maker limitations (§4), else
BLOCKED. **QC2 Deterministic** validators/lint/unit/invariant re-run by QC, reports archived,
fixtures prove gates can fail (§6). **QC3 Build** BVT green on named build, LKG recorded, verdict
names build/device/spec (§8). **QC4 Independent inspection** non-maker, fresh context, falsification
brief, ≥2 perspectives substantial work, size caps, checker-generated evidence (§3/§5/§14). **QC5
Visual/golden** deterministic matrix + manifest, contact/silhouette/turntable/in-context, diff
clusters reviewed, goldens untouched by maker (§7); art pack + decision-rights §11A (no independent
look verdict); N/A only with reason. **QC6 Defects governed** severity/frequency/owner/target every
defect, zero open S1, S2 within ceiling, fixes verified + adjacent regression (§9). **QC7 Risk
coverage** critical 100%, sampling §10 only, interruption/device/compliance per gate type (§11),
flaky/quarantine register clean or BLOCKED (§12). **QC8 Bounded verdict + debt** PASS/FAIL/NOT
RUN/BLOCKED with evidence + NOT RUN list; pass-with-required-fix/waivers/risks in debt register with
owner + expiry; owner gates escalated, never assumed (§13).

## 17. Anti-patterns / banned claims

"100× late-fix cost" as law (§13) · "review catches 90%" without type + denominator (§5) · "100%
inspection = zero escapes", "AQL 2.5 is our standard" (§10) · "escape rate <5%" before measured
baseline (§15) · "three agents agreed = verified" with shared context/prompt/model/summary (§3) ·
"checklist complete = QC passed" without evidence (§5) · "no defects found = none remain" · maker
updates own golden / verifies own fix / waives own defect · rerun-until-green, quarantine without
owner/expiry (§12) · resampling failed batch until pass (§10) ·
mock/concept/editor-only/strongest-device evidence clearing a gate (§11) · severity collapsed into
priority · art-gate creep or opposite (§11A.8), single art score, perceptual/judge PASS as art proof
· tampering after every single verdict (§15) · QC theatre (long generic checklists, ISO paperwork,
ceremony for trivial work).

## 18. Open decisions

- `[Proposal]` Batch caps (props/captures/criteria per assignment) + code-review ceiling enforcement
  — after first vertical-slice QC cycle measures catch vs cost.
- Seeded-defect set contents + required catch-rate per class (§3); different model family for
  checker availability, else confidence labelling (§3).
- Device tiers + unsupported floor (with 29/08) before Chapter 1 acceptance (§11).
- Debt-register home/format in ticket system; bug-curve cadence per gate (§13).
- Golden-capture set: views/regions, thresholds, `gl_compatibility` baselines per preset (with 27/52/57) (§7).
- Art QC (§11A): studio-side headline sync with no-art-QC-gate ruling (54/51 reconciled, cycle 14);
  sync remaining "final/production-usable" wording outside 58/roles-14 to §11A.1
  (`production` = maker + technical validation; look verdict separate); first gold
  standards per class (Neonyne calibration verdict);
  colour-law cut-offs + ΔE enforcement; five-second/readability bars + viewer; density
  world-vs-screen-space + lock; vision-judge calibration ownership + κ/false-pass bars; FLIP phone
  parameters.

## 19. Sources

Theory/inspection: ASQ QA vs QC https://asq.org/quality-resources/quality-assurance-vs-control · https://www.quality-standard.com/blog/quality-assurance-vs-quality-control/ · https://katalon.com/resources-center/blog/quality-assurance-vs-quality-control · SQRBOK inspection https://sqrbok.github.io/content/material/qam/SN_A05_Inspection.html · Fagan process https://sqrbok.github.io/content/verif/inspection/fagan-process.html · effectiveness https://sqrbok.github.io/content/verif/inspection/effectiveness.html · reading techniques https://sqrbok.github.io/content/verif/inspection/reading-techniques.html · capture–recapture https://sqrbok.github.io/content/verif/inspection/capture-recapture.html · classification https://sqrbok.github.io/content/organization/01-coq/04-classification-schemes.html · PR review synthesis https://autotomy.dev/blog/pr-reviews-catch-15-to-30-percent-defects/ · Bacchelli & Bird https://www.ifi.uzh.ch/dam/jcr:4d711d23-ce10-4069-8214-eae91797e44b/icse2013.pdf · SmartBear/Cisco https://www.drivehq.com/file/df.aspx/publish/pranaslu/WordPressFiles/BestPracticesForPeerCodeReview.pdf · cost-of-change https://budgetoverrun.com/cost-of-change-curve · escape rate https://defectescaperate.com/ · https://reworkcost.com/defect-escape-rate · AQL/sampling https://syrio.co/aql-pre-shipment-inspection-vs-100-sorting-china/ · https://minatavn.com/en/blog/quality-06-sampling-inspection-aql · https://www.openstemlibrary.com/industrial-and-official-statistics-chapter-5 · SPC https://www.jmp.com/en/statistics-knowledge-portal/quality-and-reliability-methods/control-charts · Deming funnel https://qmbench.com/education/deming-funnel/ · checklists https://gtask.co/articles/checklist-manifesto-summary · entry/exit https://testchimp.io/guides/qa-in-the-age-of-ai/entry-and-exit-criteria/ · severity/priority https://betterqa.co/bug-priority-vs-severity-levels/

Game industry: Paradox embedded/central https://store.steampowered.com/news/posts/?appids=394360&enddate=1464341990 · FQA/CQA https://www.lynxbytegames.com/blog/fqa-cqa-lqa-game-qa-compared · https://altagram.com/solution/functional-quality-assurance-fqa/ · cert regimes https://playproof.studio/blog/console-certification-trc-xr-lotcheck · Xbox cert/BVT/CFR https://docs.xbox.com/publishing/game-publishing/publishing-processes/managed-creators/publishing-processes-submitting-to-certification · test types https://www.testscenario.com/types-of-game-testing/ · triage https://github.com/peacoat-sites/gamedevproducer/blob/HEAD/content/posts/bug-triage-process-for-game-development-teams.md · BVT https://www.notarus.ai/glossary/build-verification-test · milestones https://gamegrowthadvisor.com/blog/2026-11-12-game-publishing-advance-milestone-payments-explained-2026/ · https://gamedevproducer.com/posts/game-production-glossary-terms-every-producer-should-know/ · asset pipeline https://www.artstation.com/blogs/retrostyle-games1/wBAb4/game-asset-art-pipeline-a-complete-production-guide · https://3dmodelingservice.com/aaa-game-asset-creation-workflow/ · audio QA https://audioscene.org/article/best-practices-for-testing-and-quality-assurance-in-interactive-audio-development/ · Cyberpunk https://www.nme.com/news/cyberpunk-2077-developers-knew-extent-of-issues-were-before-launch-says-new-report-2858026 · Arkham Knight https://kotaku.com/sources-warner-bros-knew-that-arkham-knight-pc-was-a-1714915219 · Anthem https://kotaku.com/anthem-the-promise-vs-the-reality-1833156436 · mobile https://bootcamp.resync.nz/specialised/mobile-testing/ · https://kobiton.com/mobile-testing-guide/mobile-testing/device-compatibility-in-mobile-game-testing/ · https://getplaytests.dev/guides/mobile-game-playtest · indie QA https://bugnet.io/blog/indie-game-qa-on-a-budget · https://github.com/peacoat-sites/gamedevproducer/blob/HEAD/content/posts/qa-testing-workflow-for-indie-games-explained.md

Automated/agent/visual: glTF-Validator https://github.com/KhronosGroup/glTF-Validator · asset QA pipeline https://docs.mint.gg/guides/automated-3d-asset-qa-pipelines-gltf-transform-cli-budgets-and-ci-guide · Blender validation https://dousen.io/docs/validation.html · visual regression https://curlshot.com/blog/visual-regression-testing-guide · https://sdetrole.com/learn/advanced-quality-engineering/visual-regression-testing · https://renderscreenshot.com/glossary/pixel-diff · https://thepixelhouse.co.uk/blog/how-visual-diffing-works · https://raw.githubusercontent.com/testdino-hq/playwright-skill/27b3ed58126bf875cb8cf0a5a39561c7824b65fc/core/visual-regression.md · flaky https://tianpan.co/blog/2026/07/02/flaky-tests-poison-agent-loops · https://dev.to/qapilot/flaky-tests-persist-because-everyone-is-ignoring-them-rationally-4m4h · LLM judge https://ai-eng.handbook.academy/curriculum/evaluation-and-observability/judge-failure-modes/ · https://www.llms.blog/posts/the-referee-needs-a-referee-what-five-years-of-research-says-about-llm-as-a-judge-bias · https://vidyal.ai/blog/trustworthy-llm-as-a-judge/ · maker–checker https://amjid.au/insights/maker-checker-ai-agents/ · https://www.satyan.com/writing/maker-checker-between-agents · correlated error https://log.niranexus.com/the-rubber-stamp · adversarial checker https://www.professionaldev.dev/ideas/different-critic/ · property testing https://luckymachines.io/en/blog/post-32 · static analysis https://www.aipatternbook.com/static-analysis · gdtoolkit https://github.com/Scony/godot-gdscript-toolkit · capture https://www.openredsoftware.com/blog/godot-screenshot-command-line/ · https://www.nanlives.com/blog/headless-godot-screenshots-for-agents · contact sheets https://meshyflix.com/team-asset-review/ · asset checklist https://tachyonstudio.net/blog/game-ready-3d-model-checklist

Art QC (§11A): Valve TF2 illustrative rendering https://media.steampowered.com/apps/valve/2007/NPAR07_IllustrativeRenderingInTeamFortress2.pdf · Riot clarity https://www.riotgames.com/en/news/valorant-shaders-and-gameplay-clarity · LoL VFX guide (secondary) https://gdad.wiki/wiki/sources/source-lol-vfx-style-guide · 0 A.D. art design document https://trac.wildfiregames.com/wiki/ArtDesignDocument?version=21&format=txt · Lemon Sky outsourcing/gold standard https://www.lemonskystudios.com/insights/aaa-game-art-outsourcing · NextMars review/feedback https://nextmars.com/post/how-to-review-art-deliverables · Vlasov art direction https://vsquad.art/blog/expert-interviews/danila-vlasov-art-direction-interview/ · El Toukhy review/feedback https://ziadeltoukhy.com/blog/outsourced-game-art-review · https://ziadeltoukhy.com/blog/give-art-feedback-that-clarifies-the-next-revision · Braintrust (secondary) https://julesmorrisphd.com/teaching/case-studies/pixar-the-braintrust/ · readability tests https://pixeli.pebbly.space/knowledge/rules/14-readability-and-scale · texel density https://www.eqlabs.studio/modeling/uv-texel-suite/ · https://medalhellway.itch.io/tdt-texeldensitytool-v10 · ΔE bands https://www.chromaindex.app/library/science/delta-e-demystified · metric review https://pmc.ncbi.nlm.nih.gov/articles/PMC13706470 · FLIP https://developer.nvidia.com/blog/flip-a-difference-evaluator-for-alternating-images/ · LPIPS/SSIM https://wanzhoulei.github.io/notes/evaluation-metrics.html · AI mesh QC https://www.strayspark.studio/blog/blender-to-game-engine-pipeline-2026 · https://appliedmanifold.com/mesh/retopology-ai-generated-model/ · AI detection/provenance https://verblum.com/blog/how-ai-image-detection-works · C2PA https://spec.c2pa.org/specifications/specifications/1.4/specs/C2PA_Specification.html · LLM judge biases https://arxiv.org/pdf/2306.05685 · vision perception bias https://arxiv.org/html/2411.12791v1 · aesthetic judging https://arxiv.org/html/2605.12684v1 · judge calibration https://providia.app/learn/llm-evaluation-fundamentals/llm-as-judge-design-and-calibration · contact sheets https://www.therookies.co/blog/education/present-3d-props · https://3dai.in/guides/what-is-a-turntable-render

**Honest limits:** candidate status — no independent verifier pass has attacked these citations yet;
game-QC public sources are heavily vendor/SEO (vocabulary, not proof of universal standard);
multi-agent numbers via secondary summaries need primary checks before being quoted as settled;
every Eclipsia threshold above is `[Proposal]` until QC cycles on real Chapter 1 work measure
catch-rate, escape-rate, and cost. QC proves conformance/regression/budget compliance — never fun,
beauty, identity, device feel, or audio quality.
