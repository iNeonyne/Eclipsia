# 04 — Gates & QC

> **Precedence:** see `OPERATING-CONTRACT.md` §1 (process authority; exact order there — do not restate). `workflows/BOUNDARIES.md` = playbook/subject ownership only.

> **Eclipsia lock (2026-12-28):** **HD-2D (direction lock 2026-12-28):** detailed 2D cast 256x384, 8-dir guaranteed / 16-dir stretch, isometric 3D town, mobile-only Android, Blazium 0.9.149/GDScript, 12 white shards as separate 2D sprites. Pixel Snapper banned; Unfaker allowed. QC: independent code QC, **no independent art-QC gate**, user (Neonyne) look verdict. Tool status: see `workflows/BOUNDARIES.md` Tool Status (single source; do not restate installed/not-installed lists here). Repo layout: `art/ docs/ game/ story/ studio/ tools/ workflows/`. Director: Neonyne.
> This file defines **who may decide what** (Neonyne gates vs internal
> gates), the **proof ladder** every claim must climb, and how
> **independent QC** works. Roadmap phases/gates: `03-ROADMAP-P0-P1.md`.
> Tickets/digest: `05-TICKET-SYSTEM.md`. Playbooks:
> `09-game-design-studio-process.md`, `10-roadmap-studio-process.md`,
> `27-qa-playtest.md`, `29-mobile-only-android.md`,
> `57-ci-headless-build-test-automation.md`, `58-qc-quality-control.md`,
> `39-agents-parallel-work.md` §18 (autonomous loop mechanics)
> (58 owns the QC decision system; 27 keeps test/playtest method); roles
> `01-coordinator-producer.md`, `02-design-roadmap.md`, `11-test-qc.md`,
> `12-performance-release.md`.
>
> This file authorises nothing by itself. In particular it authorises no
> publish, send, spend, signup, push, or distribution.

---

## 1. The one-sentence rule

**Neonyne decides what the game is and whether anything leaves the studio;
the studio decides how to build it and must prove, with independent QC,
that what it built works.** Everything not listed as a Neonyne gate in §2
is an internal gate (§3) — the coordinator decides agent count, roles,
tickets and parallelism without asking Neonyne to control agents, and
reports in one digest. Asking Neonyne to run the studio is a process
failure; bypassing a §2 gate is a worse one.

## 2. Neonyne gates — the complete list

Only these need Neonyne's explicit go. **Each go covers that exact action
only**: an earlier authorisation is not standing permission, silence is
not a go, and "prepared" never slides into "sent". Batch asks at gates
with an evidence pack, clear options, and a "you decide" route where
appropriate — do not drip-block tracks, and do not bury a decision inside
per-agent spam.

| Gate | Covers | Studio prepares | Never without go |
|---|---|---|---|
| **Publish / send / distribute** | Any APK/AAB upload or send (to Neonyne, testers, store), store submission, public post/release | Named build + read-back, release notes, known issues, halt/rollback plan, approvals-still-needed list | Uploading, sending, submitting, announcing |
| **GitHub mirror** | Every push / PR / merge / release / tag on `iNeonyne/Eclipsia` (milestone mirror only; local checkout is authoritative) | Validated tree, redacted secret scan, milestone summary | Routine fetch/push/PR; **never force-push** |
| **Spend / signup** | Paid tools, assets, APIs, accounts, store fees — free tools/assets only by default | What it buys, cost, free alternative tried | Buying, subscribing, signing up |
| **Canon / identity / look** | Story/canon changes beyond writer latitude (writers may revise within the dark-fantasy vision, recorded + reported), Elyra/cast identity, pillar changes, quality-bar / whole-form / whole-area / boss removal, platform or scope identity changes | Options with evidence (captures only when asked — see §6), what each option rules out | Locking a new identity/look, silently rewriting canon, cutting identity to meet a schedule |
| **Listening verdict** | Whether music/SFX/mix are good | Audio evidence pack (cues in context, levels, loop points) | Claiming audio is approved/final; §6 honesty applies |
| **Device verdict** | Whether touch feel / performance / heat on a real phone are acceptable | Device evidence pack in the §6 format | Claiming device proof from editor/emulator/short runs |
| **Resume after stop** | Restarting building after Neonyne said stop / hold / wrap up / don't build | Audit of what actually landed, current gate state, proposed next cycle | Treating planning, research or a skill review as a go-ahead to resume |

Notes:

- **Stop means stop at once** and wait for a new go. The studio loops
  cycles only while authorised: until the chapter is truly ready, a
  genuine blocker needs Neonyne, or Neonyne stops it.
- **Deleting non-needed material** is internal (hash/reference-verified,
  reported in the digest; don't archive clutter), **except** canon/unique
  source, which is deleted only when Neonyne names it.
  Licence-provenance/canon-history records are kept, labelled historical.
- **Asset-final status is not a Neonyne verdict and not an art-QC gate**
  (§5). Identity/look choices remain Neonyne's and can reject/reopen any
  asset at any time.
- If a step seems to need a §2 go and the ticket doesn't carry one, the
  ticket is **BLOCKED** on that step: do the safe internal part, surface
  the exact ask in the digest, and wait.

## 3. Internal gates — decided inside the studio

Internal gates are real gates: written criteria before the phase starts,
evidence at the end, decision recorded. They just don't wait on Neonyne.

| Gate | Owner | PASS requires (summary) | Decision it authorises |
|---|---|---|---|
| Ticket Ready | Coordinator (role 01) | Definition of Ready complete (`05-TICKET-SYSTEM.md` §5) | Ticket may start |
| Ticket Done | Independent QC (role 11) for code/proof; maker checks for art (§5) | Definition of Done complete, evidence attached | Ticket may close |
| Cycle | Coordinator | Cycle goal state demonstrable in the integrated build + review verdict | Next cycle tickets spawn |
| Phase A exit (residency & truth) | Coordinator + performance/release (roles 01/12); QC independent | `03-ROADMAP-P0-P1.md` Phase A exit (D27): no hard RAM cap, 12 GB class first/leave headroom, sprites ~512 MiB + game ~1.5–2 GB guides (over-guide = WARN debt, not FAIL gate solely on budget), streaming/optimization + frozen truth FAILs named/owned, suite recorded in LEDGER | Gate 1A G6 can go green; shipping-set claims |
| Phase F exit (vertical slice) | Coordinator; QC + playtest evidence | Phase F exit: fresh finish + readability + sustained device budget + **measured unit costs** (constrained slice run in parallel with C/D, not after E) + re-forecast | Chapter 1 production, rework, one more constrained iteration, or pivot-shelve |
| Phase B/D exit (Gate 1A-G) | Coordinator; QC verdict independent | GATE-MAP G1A-G 11/11 PASS on frozen tree (fresh playthrough, collision, APK BUILT, touch, placeholder inventory) | Chapter 1 alpha claim; G1A-P (Phase E) proceeds |
| Alpha entry/exit | Coordinator + QC | Feature-complete, start-to-finish playthrough by non-maker, triaged bug list; no new features after entry without change control | Feature lock; content completion |
| Beta entry/exit | Coordinator + QC | Content-complete/locked, zero known blockers, balance/perf evidence on device | RC hardening |
| RC / device-proof preparation | Performance/release (role 12), verified by QC | Named build + hash, device matrix results per criterion, residual risks accepted in writing, halt plan | *Preparation only* — shipping still needs the §2 publish gate |
| Scope change mid-phase | Coordinator (Neonyne if identity/schedule-level) | Change entry: player value, full cost, **offsetting cut named**, dependency impact | Addition enters scope |
| Cut execution | Coordinator per pre-agreed order | Cut list updated with reason + revisit condition | Scope shrinks at same quality |
| Chapter 1 truly ready | Coordinator declares only on evidence | Beta + device proof + full playthrough + Neonyne gates cleared | Telling Neonyne it is ready — never on internal checks alone |

Gate review discipline (every internal gate):

- [ ] Criteria were written **before** the phase; the bar does not move to
  fit whatever got built. Criteria changes go through change control.
- [ ] Evidence is a playable build / capture / test report on target
  conditions — not slides about intent, not agent self-report.
- [ ] Every criterion scored **PASS / FAIL / NOT RUN / BLOCKED** (§4);
  counts shown with denominators; no blended verdicts, no partial-credit
  inflation. A single NOT RUN/BLOCKED on a required item = gate not passed.
- [ ] Independent QC verdict present for code/proof claims (§5).
- [ ] Velocity/unit cost vs plan reviewed; forecast updated; top-3 risks
  and their triggers checked; MoSCoW re-run.
- [ ] Decision recorded (proceed / proceed with rework / repeat constrained
  milestone / pivot / kill-shelve) with owner + rationale; next gate's
  criteria written before work starts.
- [ ] Roadmap/docs updated **before** the digest claims they are (canonical
  roadmap first, mirror second; Docs Space kept current).

**Kill/pivot authority:** internal gates may kill a mechanic, approach or
spike against pre-written criteria (see roadmap Phase F triggers). Killing
early is the system working; sunk cost is not evidence. Killing or
shrinking something identity-level (a form, an area, the boss, the
quality bar) escalates to the §2 canon/identity gate.

## 4. The proof ladder — never skip a rung in reporting

Each rung is reported separately; **no rung implies the next**:

```text
import → parse/static → Autowork → smoke → scene/world checks
(real entry points: `game/tools/run_blazium.sh`, `game/tools/proof_ladder.sh`, `game/.autoworkconfig.json`; `verify.sh` / `validate_content.py` / `autotest.gd` are proposals/historical only, not current commands)
→ rendered capture inspection → agent playthrough → fresh-player playtest
→ BUILT (export read-back) → DEVICE (named physical phone)
→ Neonyne verdict gates (listening / device / identity / publish)
```

- **PASS** = ran on the identified tree/build and met the stated criterion.
- **FAIL** = ran and did not meet it. A `SCRIPT ERROR` in a log is a FAIL
  even if the exit code is 0.
- **NOT RUN** = did not run. Never upgraded by optimism, never counted as
  pass, never silently omitted from a digest.
- **BLOCKED** = cannot run; blocker + unblock condition + owner named.
- **NOT-RUN aging (audit order 1, 2026-12-28):** every NOT RUN carries
  first-seen date, owner, unblock condition, and age in cycles, shown in
  every digest until it runs. Gate/critical-path NOT RUN >1 cycle old, or
  any NOT RUN >3 cycles old, escalates: coordinator must cut, re-scope, or
  send Neonyne a decision packet that cycle — silently carrying it is a
  process FAIL. Dependent ticket Done / gate PASS claims stay blocked
  while their required rung is NOT RUN, however old or green the rest is.
  Research/content may not outrun proof: no new research or content ticket
  in a system whose gate proof is aged NOT RUN, unless it directly unblocks
  that proof or Neonyne directs it (B-pilot slice focus, 02 §11).

Rung honesty rules:

- **Tree identity:** every verdict names commit/hash or file-hash manifest,
  engine version (Blazium 0.9.149 — verify APIs against it; upstream Godot
  docs/plugins are not assumed compatible), platform/device, and exact
  commands. Proof on a tree other agents are editing is point-in-time
  only; gate proof requires a frozen-tree rerun. A verdict **expires**
  when the tree changes — re-verify, don't inherit a PASS. Counts quoted
  from older docs are history, not current proof.
- **Headless proves logic, never pixels/audio/touch/frame pacing**
  (dummy renderer/audio drivers). Headless import PASS ≠ rendered proof.
- **Editor ≠ phone. Emulator ≠ device.** Mouse emulation ≠ touch.
  Agent playthrough ≠ fresh-player playtest ≠ Neonyne verdict.
  A stale APK predating the tree = BUILT **NOT RUN**, however good it looks.
- **Test pyramid** (cheapest layer that can catch the failure): logic
  tests → scene/integration (Autowork, the proven headless CLI route;
  MCP/network editor services stay off without security review + explicit
  Neonyne go) → smoke/bot playthrough → soak/simulation → rendered
  capture inspection → exploratory charters → fresh-player playtest →
  device proof. A rule buried where logic tests can't reach it is a
  testability finding, refactored incrementally — never a big-bang rewrite.
- **Risk-first order** when time is short: progress loss/soft-lock →
  crash/ANR/hang → canon-identity violation in shipped behaviour →
  combat unreadability → performance collapse on target tier →
  comprehension failure → cosmetic. The milestone test-plan note states
  what is deliberately **not** tested and why.
- **Canon oracles are pinned in tests**, e.g.: shards visibly assemble
  into forms (no solid weapon), 3 skills + ultimate per form, ultimate
  self-damage floor, telegraph ≥0.45 s, ≤6 enemies / ≤3 telegraphs,
  unlock/gating order, sanctuary respawn, save round-trip + legacy-save
  path. Missing acceptance criteria or oracle = BLOCKED for that verdict,
  not guesswork.
- **Percentages need denominators** (Gate 1A x/2, content list n/N) or
  they are omitted. Small playtest rounds report counts, not percentages.

## 5. Independent QC — makers never self-QC

- The agent that wrote a system, fix, test, perf claim or build claim
  **cannot be the sole checker who passes it** (TEST/QC, role 11, owns
  code/proof verdicts; performance/release, role 12, owns budgets/builds
  and is verified by QC, and vice versa). Maker self-review = **NOT RUN**
  for the independent-review gate.
- **Independence mechanism:** QC writes the expected result (oracle) from
  ticket + canon **before** reading maker code/tests, then tries to
  produce a concrete failure the maker didn't think of (boundary values,
  legacy saves, skipped/repeated triggers, death mid-quest, form-switch
  mid-skill, dialogue re-entry). Re-reading the maker's summary with a new
  role name is not independent review.
- **Tests are checked too:** would removing the core logic turn the test
  red? Tests asserting private internals, sharing state, using unseeded
  randomness or sleeping for timing are findings. Flaky tests are defects:
  quarantine with a bug or fix — never rerun-until-green. Every escaped
  bug becomes a regression test before the fix is called done.
- **QC does not fix while testing** (that destroys independence): file the
  bug with repro + severity, hand back, re-verify the fix **and its
  neighbours** on the new tree.
- **Art exception (Neonyne ruling): there is no independent QC gate for
  art.** Candidate art that passes the *maker's* quality / consistency /
  scale / budget checks is usable without an art-QC verdict; Neonyne's
  identity/look verdict can still reject/reopen any asset. QC must not
  re-impose a "strictly-final by independent QC" art gate — and must not
  use the exception as a reason to skip testing **code** that
  loads/places/animates art, collisions, occlusion, streaming, save flags
  and rendered behaviour. That is code/proof, and it is QC'd.
  Performance work likewise *measures* art cost (draw calls, overdraw,
  texture residency) and tickets optimisation; it does not block usable
  art behind an invented perf-final verdict, and optimisation that
  changes look needs the owning maker + Neonyne look verdict where
  identity is affected.
- **Visual evidence:** internal real-Blazium-renderer capture/inspection
  is mandatory for visual work, at gameplay resolution, before/after.
  Never mock/PIL/concept substitutes. Captures go to Neonyne **only when
  he asks** (progress screenshots are off by default); the digest's
  Visual line describes what captures show either way.
- **Severity vs priority are separate axes** (impact vs fix order):
  blocker = crash/soft-lock/save corruption/gate path impassable/canon
  violation; major = system wrong, progression broken, device-only
  failure, budget blown; minor = wrong feedback/text, edge visual defect;
  cosmetic = polish, never gate-blocking alone, never hidden either.

## 6. Device & listening honesty — NOT RUN means NOT RUN

Current state for the 3D direction: **device proof NOT RUN, listening
verdict NOT RUN, fresh-player playtest NOT RUN, Gate 1A 0/2, Chapter 1
not ready.** These stay NOT RUN in every digest until the evidence below
exists and, for verdicts, Neonyne has actually judged. The studio prepares
evidence; it never launders a lower rung into a verdict.

**Device evidence (preparation for the Neonyne device gate):**

- Named physical phone(s) only. Report every claim as: device + SoC/GPU +
  RAM + Android version + renderer actually used + preset + render scale +
  route/scene + duration + cold/warm + frame-time median/p95/p99 +
  slow-frame share + battery + memory/PSS + thermal behaviour. Average
  FPS alone, a cold 2-minute run, an empty scene, a debug build, or
  editor numbers are **not** device proof and are labelled as what they are.
- Design target (proposal, playbook 29): Balanced 60 FPS sustained warm
  on the mid tier; 90 optional; 120 opt-in Performance mode on strong
  devices — never the design centre. The POCO X6 Pro is the current test
  phone (upper-mid), **not** the minimum spec; claims are POCO-class only
  until low-tier and Adreno devices actually run. A floor claim without
  the floor device = NOT RUN for the floor.
- Worst-credible scenes, not flattering ones: plaza + full encounter
  (≤6 enemies, ≤3 telegraphs) + ultimate + VFX; streaming seam crossing;
  night lighting. Plus lifecycle: first launch, save/resume,
  backgrounding/call/lock-screen interruption, process death, offline,
  fresh install **and** upgrade-over-previous with save survival.
- Touch proof is two hands on glass: move+dash+skill together, dash out
  of attack on reaction, ultimate under pressure without mis-tap,
  drag-aim + cancel if in scope, fast dialogue without attack on exit,
  Back through every menu, both landscape rotations, gesture + 3-button
  nav, safe-area/cutout checks, a long fatigue/heat session. Mis-tap /
  dropped-input instrumentation where available.
- Build identity: matching Blazium export templates (never Godot's),
  package id `com.eclipsia.game`, monotonic version code, artifact read
  back from the file itself (hash/size/version/signer/debuggable flag),
  no secrets/keystores in repo, presets, docs or chat. Preparing a build
  authorises no distribution (§2).

**Listening evidence (preparation for the Neonyne listening gate):**

- Cues presented **in context** (in-game route, not isolated files only):
  music loop/sting, combat SFX, telegraph audio redundancy, UI, ambience;
  loop points, levels/mix, and what is placeholder vs candidate stated.
- Headless/audio-driver checks prove files load and trigger — they prove
  nothing about how it sounds. Until Neonyne listens and verdicts,
  listening = **NOT RUN**, however green the trigger tests are.

**Playtest honesty (feeds internal gates, never replaces verdicts):**
hypothesis + pass signals written before the round; fresh testers for
first-time questions; facilitator does not help/hint/react; behaviour
over opinion; stuck/death/quit/delight recorded; keep/adjust/cut decision
recorded with owner. Neonyne playtesting is a director verdict (feel,
readability, identity) and does not replace fresh eyes for onboarding —
he already knows the game. Simulated players and agent runs are leads,
never substitutes for a human playing the build.

## 7. Anti-patterns (each is a gate failure, not a style choice)

- **Self-QC / rubber-stamp review**; review after "done" is announced.
- **Rung-skipping:** import PASS reported as "game works"; editor as phone;
  emulator as device; stale APK as BUILT; agent play as Neonyne playtest;
  trigger tests as listening approval.
- **Silent NOT RUN:** omitting unrun checks so the remainder looks complete.
- **Percentage theatre:** progress % without a denominator, or blending
  Gate 1A + phase (A–G) + content counts into one number.
- **Moving-tree proof** presented as gate proof without the caveat + frozen
  rerun; inheriting a PASS across a tree change or an engine change.
- **Art-gate creep** (re-imposing independent art QC) **or** its opposite
  (refusing to test art-loading code because "art has no QC").
- **Approval drift:** prepared → pushed/sent/uploaded; past go treated as
  standing permission; silence treated as go.
- **Cutting proof to save time** (QC, playtest, device) — prohibited;
  cut scope instead, per the pre-agreed order.
- **Green-suite worship:** tests pass but assert internals; removing the
  feature would still pass.

## 8. Vibe-coding B pilot gates (Playbook 39 §19, Neonyne approved 2026-12-28)

- **Promotion gate:** no Vibe Spike output enters production without
  reuse/duplicate check, spec + acceptance, tests/capture, independent
  review, named rollback. Demo-works is not a gate pass.
- **Frozen-tree proof:** integration/QC verdicts name the frozen
  tree/build identity; shared-surface edits during proof or count drift
  invalidate the verdict — re-run, never argue.
- **Independent core tests:** save/quest/combat/streaming/dialogue
  acceptance tests are reviewer-written/approved; makers never weaken
  tests/goldens; escaped bugs become permanent regressions.
- **Pilot exit:** after one cycle, digest reports VB metrics (accepted,
  tokens/accepted, rework, escaped defects, review-queue age, worst-view
  draws/primitives, walked-route verdict, device FPS when run) and
  Neonyne decides keep/tune/drop. Gates VB1–VB5 NOT RUN until then.
  Nothing here adds an art-QC gate or moves a Neonyne gate.
