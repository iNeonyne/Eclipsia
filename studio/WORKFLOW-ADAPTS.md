# Workflow adapts — mr-pak (owner adopted 2026-12-30 13:54)

Adapted (rewritten, not copied) from undercooked-dev/mr-pak-workspace
(MIT), diff in `~/workspace/your_files/mr-pak-diff/README.md`.
Rejected from same source: no-tests rule, paid generation skills,
desktop/voice/Tailscale, plan-before-everything hard gate.
Quality > tokens (owner 13:49); caps are guardrails, not walls.

## 1. Stage-brief + report contract

Use for big stages / lane briefs, not every small task (autonomy +
provisional picks still move fast). Planner (coordinator) writes the
brief; executor follows it; reviewer is independent (maker ≠ QC).

Brief template:

```
Stage: <name> · Owner: <Mue1/Mue2/Mue3/subagent> · Budget: <est cap>
Goal: <one outcome, slice/decision it serves>
Decisions already made: <locks, verdicts, provisional picks>
Inputs: <files/packs + SHA where it matters>
Do: <bounded steps>
Do not: <out of scope, parked, no old-rule work>
Acceptance check: <one verifiable check + evidence required>
```

Report contract — every lane report uses these sections, ≤800 words,
one line per lane in batch reports, token est labelled:

```
Result: PASS / FAIL / NOT RUN + headline
Changes: files/packs created or changed (paths, SHA)
Verification: what was actually run/checked, evidence location
Not done: owed, blocked, NOT RUN items named honestly
Decisions: picks made, verdicts needed, next step
```

Reviewer rule: check disk/evidence, not the report. Re-open files,
recompute hashes/counts, view proofs at game size (HQ + 640).
Findings severe-first; separate confirmed facts from inference.
Candidate ≠ done; QC ≥75 + style ≥75 to lock, 70–74 usable only,
<70 redo; owner look verdict final.

## 2. Paid-job receipt rule

Applies to any credit/paid job (Tripo, Hyper3D, Meshy, image/video
generation). Spend still needs owner approval first — this rule never
authorizes spend.

1. Cost first: check balance + job cost before submitting; report
   cost per output in the lane report.
2. Receipt before waiting: immediately save model/service, inputs,
   parameters, job ID, timestamp, expected cost to the lane folder
   (e.g. `receipt.json`) before polling/waiting.
3. Recover, never resubmit: on timeout/disconnect, look up the saved
   job ID and recover its result. Resubmitting the same job (double
   charge) is forbidden unless recovery proves it never ran.
4. Never overwrite: version-suffix outputs (`_v2`), keep prior takes
   as variants.
5. Free-tier/public terms checked before relying on a service;
   raw purchased/store art never enters the public repo.

## 3. Routing table — work → owner → how

One table, current lanes only (anti-sprawl: no lane without a named
slice/decision need; max 5 critical lanes per Muse).

| Work | Owner | How |
|---|---|---|
| Orchestration, provisional picks, QC gates | Mue1 | Stage briefs (§1), Space Needs-you for genuine locks only |
| Code, pipeline, engine/integration, self-test, perf | Mue1 (+subagents) | Blazium/GDScript, gdUnit4 tests, golden/bot/perf harness |
| Art, environment, Elyra/cast/mobs models | Mue2 (+subagents) | Concept-first, owner pick, model matches concept, IQC once |
| Research, tool/skill acquisition, independent QC | Mue3 (+subagents) | Evidence or NOT RUN, maker ≠ QC, licence/cost check first |
| Space hub, hourly refresh, Needs-you pics | Mue1 | Ready-to-judge only, pics inline, ping owner when popped |
| GitHub hourly lean upload | Mue1 | Manifests/hashes/docs; GLBs local (LFS exceeded), no secrets/raw store/Unity/workflow-path |
| Paid/credit generation jobs | Lane owner | §2 receipt rule; owner approval before spend |
| Device proof, look/feel verdicts | Owner | POCO install at Slice Proof; verdict final over QC |

Repo rules (`studio/TRUTH.md`, CURRENT.md) win where more specific.
Owner accepts visual/playable results; nobody self-accepts.

## 4. Space revision-conflict guard (spec + gap)

Pattern adapted from mr-pak page-data: a save names the revision it
based on; a conflict is refused, never a silent overwrite; prior
versions kept; writes atomic.

Current Space (slug eclipsia-roadmap) already has: undo/version
history (snapshot-before-change + restore), backup JSON export,
audit trail, data guards, missing-pic guard, hourly refresh that
must never overwrite owner answers/ideas. Verified in the 18-idea
build 2026-12-30 13:41.

Gap: refresh/seed writes carry no expected-revision token, so an
hourly refresh racing an owner answer relies on refresh discipline,
not a hard conflict refusal. Owner answers could in principle be
clobbered by a stale snapshot write; history/restore is the safety
net, not prevention.

Smallest fix (Space edit, not done here — needs builder pass):
- Add a board `revision` counter bumped on every mutation.
- `refreshstudio`/`savestudiosnapshot` accept `expectedRevision`;
  on mismatch, refuse with conflict status and re-read, never write.
- Decision answer/idea writes always win over refresh writes:
  refresh must skip any decision/idea row changed since its read.
- Keep last 5 history snapshots minimum (already have history;
  verify retention in the same pass).
- Verify: simulate refresh with stale revision → refused, owner
  answer intact; audit log records the refusal.

Until then: hourly refresh re-reads immediately before writing and
never writes decision answers/ideas fields.

## 5. Temporal proof (owner adopted 2026-12-30 16:11)

Source: video check `~/workspace/your_files/video-fM-HKRK9nJE/README.md`
("Agentic Coding, but I Respect Your Time", A Sologamedev) — adopted
gap, rewritten in own words. A single 640 still cannot catch flicker,
z-fighting, popping, or broken motion; anything that moves or
shimmers over time needs time-based evidence.

Required for: animation (walk/attack/cape/halo springs), shaders
(water, grass wind, lamp pools/godrays, day/night transitions),
weather, camera movement, LOD swaps, and the Slice Proof gate.
Static-only candidates keep the single in-engine 640 still.

Contract:
- Capture in-engine at 640×360 (owner engine-look rule: non-engine
  proofs are not shown), fixed camera/seed/light unless the motion
  under test is the camera/transition itself — then state the path.
- Minimum: 1 second sequence — 30 frames at 30 fps (or the clip's
  full loop if shorter/longer; state fps + frame count). Deliver a
  playable clip (GIF/MP4/WebP) **plus** a contact sheet (≥6 frames)
  so it can be judged without playing video, plus first/last stills.
- Deterministic where possible: drive shader/animation time from a
  stepped clock, not wall time, so re-runs are comparable and
  frame-diff numbers mean something.
- Report frame-diff evidence: consecutive-frame differing-pixel %
  (mean/max) via odiff/golden_compare. Motion regions should change;
  supposedly-static regions changing = flicker/z-fight suspect —
  name it, don't average it away. Diff% is evidence, never a
  quality score (VISUAL-REGRESSION.md contract still applies).
- Reviewer watches/steps the sequence, not just the contact sheet,
  and states PASS/FAIL/NOT RUN for: flicker, z-fighting, popping/
  LOD swap, loop seam, motion readability at 640.
- POCO temporal proof (real FPS/thermal) stays NOT RUN until device;
  Xvfb/llvmpipe sequence proves look/motion only, never performance.

## 6. Stuck-loop breaker (owner adopted 2026-12-30 16:11)

Same source as §5. Adversarial fix loops (maker → reviewers → fix)
are capped: **max 3 rounds**. A round = one fix pass + independent
re-QC of the changed axes. Track round count + score per round in
the lane report; scores are the independent reviewers', never the
maker's, and never inflated to reach a target (e.g. 90/100).

Breaker triggers — stop fixing, do not start another identical round:
- Same defect survives 2 rounds, **or**
- Round-over-round score gain is ≤2 points (no-progress), **or**
- 3 rounds complete without reaching the bar.

On trigger, in order:
1. Fresh agent root-causes (method/tool/skill gap, wrong approach,
   bad reference) — not the maker defending the current approach.
2. Change approach (different technique/tool/reference/style) or
   escalate to owner with: scores per round, surviving defects,
   root-cause finding, options + cost. Owner verdict final.
3. Park the candidate as a variant; never delete, never keep
   looping silently, never report the target score as reached.

This tightens, not replaces, the independent-QC fix loop (max 2
identical redo cycles, then escalate): a 3rd round is allowed only
with a changed approach or measured score gain. Quality > tokens
still stands — the breaker stops *no-progress* spend, not quality
work that is measurably improving.

## 7. Game-studio prompt, Blazium version (owner adopted 2026-12-30 19:18)

The r/ClaudeGameDev "prompt turns your PC into a game studio" idea,
adapted in own words for Blazium/Eclipsia — no Unreal, no Windows/
RTX/150 GB setup, no unshown-demo claims. Full doc + paste-ready
bootstrap prompt: `studio/GAME-STUDIO-BLAZIUM.md`; skill mirror:
`studio/skills/blazium-game-studio/` (source
`~/workspace/custom-skills/blazium-game-studio/`). It restates
standing machinery (roles §3, brief/report §1, paid receipts §2,
temporal §5, breaker §6) as one demo-first loop; TRUTH/CURRENT/
owner word outrank the prompt. Moves no gate by itself.
