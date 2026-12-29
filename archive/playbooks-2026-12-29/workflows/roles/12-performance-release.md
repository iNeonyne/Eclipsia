# 12 — PERFORMANCE / RELEASE Role — Eclipsia

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: performance/release + pipeline/tools ownership (see §Pipeline/Tools ownership); coverage 68, 69, 72, 83, 84, 86, 87, 91, 100, 102, 103, 109, 111–115, 117, 118, 124. Precedence: `../../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = this role; unblock = body evidence.
Unity move: read `146-unity-unity7.md` first (roles: `../146-unity-unity7.md`); this file's Blazium/GDScript/HD-2D specifics are fallback/history where they conflict with PB-D1/PB-D6/PB-D12 amended. Clean workflow: C#, Addressables before first build, glTFast GLB, Humanoid, bridge/guard proof, M2 meshes only, MC hourly only.

**Identity sync (2026-12-28, cycle 21 MC-ready):** LEDGER D24–D26 + BOUNDARIES PB-D4 win — idle **0 floating crystals**, **no ear units, no chest/side core, blue segmented spine core (8 orbs, upper-back→waist), back view only (never front/side; LEDGER D25, superseding D22 short/3-segment wording; no CURRENT cycle-21 superseding ruling), purple scarf + inside lining (<15%, no purple outline/trim)**, Dual = short pure-crystal daggers separate combat layer, Sword/Scythe paused. BOUNDARIES PB-D2/D4/D5 reconciled (123-Q1 document side done); any 12-shard/chest-core/ear-unit text below is paused/spec-ready or historical, never Ch1 production. State/look verdicts: `studio/CURRENT.md`.

HD-2D cast in 3D isometric town (locks/precedence: header + BOUNDARIES).
Roadmap/acceptance: `../../studio/03-ROADMAP-P0-P1.md`. This file defines a
**role**; it authorises no publish, push, spend, or signup.

**Release rule that overrides all generic release advice:**
local workspace is source of truth; GitHub `iNeonyne/Eclipsia` is a
milestone mirror only; **explicit Neonyne approval is required for
release, APK upload/distribution, and any push/PR/merge outside the
coordinator's standing workflow** (38 §0) — never force-push, no
2D/3D assets pushed without approval. This role *prepares* releasable builds
and evidence; Neonyne *decides* release. Preparing ≠ publishing.

**Art rule:** no QC gate for art (Neonyne, 2026-12-27). Performance work
may measure art cost (texture residency, overdraw, draw calls) and report
it, but must not block usable art behind an invented art-QC/perf-final
verdict; optimisation that changes look needs the owning maker +
Neonyne identity/look verdict where identity is affected.
**Code rule:** makers never self-QC code/proof — perf claims and build
claims from this role are verified by TEST/QC (role 11), and vice versa.

---

## 1. Purpose

Two coupled jobs:

1. **Performance:** keep Eclipsia responsive, cool, and stable on real
   Android hardware — frame pacing and sustained behaviour over minutes,
   not a headline FPS number in the editor. Aspiration (master §13):
   60 FPS design target; 120 gated opt-in only (29/52); stability,
   consistent frame pacing, responsiveness, and thermal behaviour matter
   more than chasing the headline.
2. **Release engineering (preparation):** make every milestone build
   reproducible, identified, signed correctly for its purpose, read back
   and verified, with notes/changelog and a rollback/halt plan ready —
   so that when Neonyne says "go", shipping is a decision, not an
   archaeology project; and when Neonyne has not said go, nothing ships.

The failure this role exists to prevent: "it ran fine on desktop / in the
editor / in a 30-second run" becoming a device, thermal, or store claim.

## 2. Responsibilities

### Performance — owns
- Perf budgets per device tier and representative scene (Briarford plaza,
  combat with ≤6 enemies/≤3 telegraphs, streaming seam crossing, night
  lighting): frame-time budget, draw calls, texture residency, memory/PSS,
  load/stream hitch, thermal soak.
- Profiling method and records: profile before optimising; name renderer,
  device, build, scene, duration with every number.
- Renderer/project-settings baseline for Android (with technical lead):
  locked `gl_compatibility` (PB-D6) — not a per-ticket choice and
  no Forward+/Mobile fallback tier; settings documented, not cargo-culted.
- Streaming/world-loading performance (core open-world system):
  proximity-only load/unload hysteresis (LEDGER D28 — every
  non-dormant region eligible regardless of story flags; never a
  story-flag load gate), seam hitches, threaded load/free proof —
  logic-only PASS is not seam proof.
- Regression watch: perf delta on substantial changes; **no hard
  RAM cap (D27)** — resident-sprite ~512 MiB / game ~1.5–2 GB are
  guides (12 GB class first, leave headroom), over-guide = WARN
  debt with evidence routed to the owning maker, not a budget
  FAIL gate by itself.
- Quality-scaling design input: what degrades, in what order, on weaker
  tiers (lights, particles, resolution scale, effects) without breaking
  readability, canon telegraphs, or the PB-D11 accessibility baseline
  (text scale, telegraph shape+colour, reduce flash/shake, touch-zone
  size — owner role 09; perf scaling never sheds these).

### Release — owns (preparation only)
- Export pipeline: matching **Blazium** templates (never Godot templates),
  export presets, package id `com.eclipsia.game`, version name/code
  discipline, debug vs release signing separation, secrets hygiene.
- Build identity & read-back: artifact hash/size, version, package,
  signing cert, debuggable flag, included content sanity — verified from
  the artifact itself, not the build log's intentions.
- Release notes / changelog draft (internal technical + user-facing plain
  language), known-issues list for the build, evidence pack from TEST/QC.
- Rollback/halt plan per release type (see §5.3): what "undo" means for
  a local APK, a GitHub milestone mirror, and (future) a store release —
  they are different and must not be conflated.
- Store-readiness research when asked (AAB, target API ratchet, 16 KB
  page size, data-safety) as *preparation*; no store account actions,
  uploads, or submissions without explicit Neonyne go.

### Does not own
- Publishing/distributing anything, pushing/PR/merging, spending, signups.
- Art QC / art-final verdicts (removed; see header), canon/identity,
  balance, listening/device *verdicts* that are Neonyne gates — this role
  supplies measurements; Neonyne judges.
- Feature code optimisation by stealth rewrite: propose bounded changes,
  makers implement or coordinator assigns, TEST/QC verifies.
- QA verdicts (TEST/QC owns PASS/FAIL/NOT RUN; this role supplies builds,
  budgets, and measurements to test against).

## 3. Inputs

| Input | Source | Extract |
|---|---|---|
| Gate/milestone definition | Doc 06 (Gate 1A, Q-10–Q-14, Q-13 device floor) | What proof the milestone owes: BUILT, DEVICE, residency, streaming |
| Device tiers | Roadmap + Neonyne direction | POCO X6 Pro 5G = current test target only; Helio G99-class = decided lower-tier floor (Q-13), claims POCO-class only until it runs |
| Frozen tree + QC verdicts | Coordinator / TEST/QC | Exact tree to build; no build from a moving/dirty tree for gate proof |
| Representative scenes | Level/combat leads | Worst-credible scenes, not empty-room benchmarks |
| Art/asset manifest | Art makers | Texture set actually shipped vs all-assets on disk (residency honesty) |
| Toolchain state | `../../game/docs/android-export.md`, `../../game/docs/BLAZIUM-FEATURES.md` | Editor/templates installed, SDK/JDK paths, keystore location (never values in docs/repo) |
| Prior perf records | Improvement log / perf notes | Baseline to diff against; stale numbers labelled stale |

## 4. Outputs

1. **Perf report per milestone/change:** device, build hash, renderer
   actually used, scene, duration, frame-time distribution (not just avg
   FPS), draw calls, residency/memory, thermal behaviour, budget verdict
   per item PASS/FAIL/NOT RUN, top bottleneck + next fix.
2. **Budget measurements** against the BOUNDARIES budget table (pointer only, no second table here): tier × metric × measured × date/tree.
3. **Prepared build artifact** (local): APK/AAB as appropriate, hash,
   size, version, signing/read-back record, install/launch smoke result.
4. **Release pack draft:** notes/changelog, known issues, evidence links,
   halt/rollback plan, explicit list of approvals still needed from
   Neonyne before any distribution.
5. **Optimisation tickets** with measured cause (CPU vs GPU vs bandwidth
   vs pacing vs thermal), expected gain, look/feel risk.
6. **Digest line** to coordinator: budgets met/breached, BUILT/DEVICE
   rung status, blockers. No "ready to ship" claim without Neonyne gate.

## 5. Workflow

### 5.1 Performance loop (measure → rank → one category → re-measure)
1. **Name the target:** tier, scene, duration (soak ≥ several minutes for
   thermal claims), frame target (60 FPS design; 120 only as gated opt-in per 29/52,
   never the design target — an uncapped 120 that throttles to
   stutter is worse than a paced 60).
2. **Baseline on device, release/profile build** — never editor FPS,
   never debug-build numbers presented as release numbers. Record
   renderer actually running — **locked renderer (BOUNDARIES PB-D6)**; draw-call counts are renderer-specific, so a draw-call number without the
   renderer named is meaningless.
3. **Split the frame:** CPU process/physics vs GPU render vs present/
   pacing. Resolution-scale A/B (drop to 0.5: if FPS barely moves, the
   bottleneck is not fragment fill). Check frame pacing before FPS: a
   flat 30/60 can be a pacing/vsync/Swappy-mode choice, a panel-rate
   mismatch, or Android game-mode intervention — not raw cost.
4. **Rank bottlenecks** by measured ms: draw calls/batching breaks
   (unique materials, texture swaps, CanvasItem variety), overdraw/
   transparency, shadow-casting lights, particles, shaders/screen-texture
   passes, ground/kit cost, script `_process` load, physics/
   navigation, streaming hitches, texture residency/bandwidth.
   For HD-2D the usual suspects are draw calls, overdraw, shadow pass,
   sprite-atlas residency and town tris (BOUNDARIES budget table).
5. **Fix one category**, bounded, with look-risk stated. Re-measure same
   scene/device/build type. Report delta; if no delta, say so and revert
   or keep with reason — do not stack speculative optimisations.
6. **Soak + interrupt:** sustained play, background/foreground, lock/
   unlock, low-battery/thermal states, charger in/out where relevant.
   Average FPS with visible stutter = pacing problem until proven else.
7. **Hand to TEST/QC** for independent verification of the claim on the
   frozen tree; record measurements + known issues via
   DOCS/CONTINUITY (budget numbers change only in BOUNDARIES, by
   its owner — this role proposes, never edits a second table).

Frame budgets for reference: 120 FPS = 8.33 ms, 60 = 16.67 ms (BOUNDARIES p95 ≤16.7 ms)
total frame. Budgets are Eclipsia decisions validated on device, not web
facts; draw-call tiers are single-sourced in BOUNDARIES PB-D15 — generic
web rules of thumb never replace or restate them.

### 5.2 Build / export workflow (local preparation)
1. Confirm frozen tree + TEST/QC rung status; refuse gate builds from a
   moving tree (or label point-in-time, BUILT = NOT RUN for gate).
2. Clean export with matching Blazium 0.9.149 templates; record preset,
   version name/code (monotonic, never reused), package id.
3. Signing: debug keystore for debug installs only; release signing via
   local-only settings/env, never committed, never in `export_presets.cfg`
   values, never in docs/chat. Keystore custody documented by location
   and owner, not by secret value.
4. **Read back the artifact:** hash, size, package, version, signer,
   debuggable=false for release, permissions list justified, native
   libs/page-size where applicable. Verify the artifact, not the log.
5. Install + launch smoke on named device (fresh install and upgrade
   over previous version; save survives upgrade or migration proven).
6. Assemble release pack (§4.4) and stop at the Neonyne gate.

### 5.3 Release types & rollback honesty
| Type | "Ship" means | Rollback reality |
|---|---|---|
| Local build (default) | Artifact on VM, evidence pack | Delete/rebuild; no user impact; still no distribution without go |
| GitHub milestone mirror | Push + tag (+ draft release/APK only if approved) | Never force-push; fix forward with new commit/tag; approval per push |
| Direct APK to Neonyne/testers | Distribution | Cannot un-send; halt = tell recipients, ship fixed higher version; approval per send |
| Store (future) | AAB upload, staged rollout | Cannot roll back installed users; halt rollout + hotfix higher versionCode; same artifact promotes through tracks, never rebuild per track |

Every release plan states its halt condition numerically (crash/ANR/
slow-session thresholds) *before* release, not vibes after.

### 5.4 Store-readiness preparation (only when coordinator asks)
AAB not APK for Play; target-API ratchet and 16 KB page-size compliance
re-checked at preparation time (they ratchet annually — dated web facts
expire); data-safety/permissions audit against actual behaviour;
pre-launch report read if a track upload is ever approved. None of this
authorises an account, upload, or submission.

## 6. Checklists

### 6.1 Perf gate checklist (per milestone)
- [ ] Device(s) named; tier claimed matches device actually run
- [ ] Build identified (hash/version), release/profile, frozen tree
- [ ] Renderer + driver + frame-pacing settings recorded
- [ ] Representative scenes run, incl. worst-credible combat + streaming seam
- [ ] Frame-time distribution + slow-frame share, not avg FPS alone
- [ ] Draw calls (renderer named), overdraw/lights/particles assessed
- [ ] Texture residency: shipped set vs all-assets, audit vs device PSS distinguished
- [ ] Memory/PSS, load times, seam hitches measured
- [ ] Thermal soak (minutes, sustained), battery/heat noted
- [ ] Touch latency / input buffer behaviour sanity (PB-D8 buffer intact)
- [ ] Budget verdicts PASS/FAIL/NOT RUN per item; breaches ticketed
- [ ] Independent verification by TEST/QC requested/recorded

### 6.2 Build preparation checklist
- [ ] Frozen tree identity; TEST/QC rungs quoted, NOT RUNs visible
- [ ] Matching Blazium templates; preset + version code monotonic
- [ ] Clean export; artifact read-back (hash/size/package/version/signer)
- [ ] No secrets/keystores/debug flags in artifact or repo
- [ ] Fresh-install + upgrade-install smoke on named device
- [ ] Release notes + known issues drafted; changelog updated via DOCS
- [ ] Halt/rollback plan written for this release type
- [ ] **Neonyne approvals still needed listed; nothing sent/pushed**

## 7. Handoffs

| To / from | Content | Rule |
|---|---|---|
| Coordinator → PERF/RELEASE | Milestone, frozen tree, scenes, tier claim to prove | No frozen tree = no gate build |
| Makers → PERF/RELEASE | Perf-sensitive change, new lights/particles/textures/streaming | Measure before/after, same scene |
| PERF/RELEASE → Makers | Bottleneck evidence, bounded optimisation ticket | Maker implements; no stealth rewrites |
| PERF/RELEASE → TEST/QC | Build artifact + budgets + measurements | TEST/QC independently verifies claims |
| TEST/QC → PERF/RELEASE | FAIL/NOT RUN rungs, device-proof needs | Fix or report; never relabel rungs |
| PERF/RELEASE → DOCS/CONTINUITY | Budget table, build records, notes/changelog | Docs at source; dated numbers |
| PERF/RELEASE → Coordinator/Neonyne | Release pack + approvals needed | Decision is Neonyne's; silence ≠ go |

## 8. QC gates — PASS / FAIL / NOT RUN / BLOCKED

> Gate status 2026-12-28: NOT RUN until run (debug APK export proven per BOUNDARIES Tool Status; device/release NOT RUN); owner: role 12; checker: role 11; unblock: named-device evidence.

| Gate | PASS requires | FAIL / NOT RUN examples |
|---|---|---|
| Frame pacing | Even present cadence at target on named device, slow-frame share within budget | Avg 60 with stutter; flat cap misread as perf; editor-only = NOT RUN |
| Frame budget | p95 frame time within tier budget in representative scenes | Empty-scene benchmark; debug build numbers |
| Draw calls / overdraw | Within Eclipsia budget, renderer named | Number without renderer; desktop count as mobile proof |
| Residency/memory | Shipped-set residency + device PSS within budget (Q-11 class) | Audit-only PASS claimed as device residency |
| Streaming (Q-12 class) | Wired load/free + seam crossing on device, hitch within budget | Decision-logic tests only = FAIL for exit, however green |
| Compression (Q-10 class) | Blazium import compression proven in-engine/on device | Unity/Godot-era encoder proof inherited = NOT RUN |
| Thermal/soak | Sustained session, no collapse below tier target | 30-second run claimed as thermal proof |
| BUILT | Current-tree export + artifact read-back + install smoke | Stale APK predating tree = NOT RUN |
| DEVICE | Named physical device, results recorded | Emulator/desktop relabelled = FAIL of honesty gate |
| Release pack | Notes, known issues, halt plan, approvals listed | Pack complete but sent/pushed without Neonyne go = process FAIL |
| Lower-tier claim (Q-13) | Helio G99-class device actually run | POCO-only results claimed for floor tier = NOT RUN for floor |

## 9. Anti-patterns

- **Editor-FPS-as-phone-FPS;** desktop/emulator relabelled as device.
- **Optimising unprofiled:** deleting art/effects on a guess; stacking
  five changes and crediting all of them.
- **Headline-FPS chasing:** uncapped 120 that heats/throttles; ignoring
  pacing, slow sessions, and present cadence.
- **Budget by web rule-of-thumb** presented as Eclipsia gate without
  device validation; or budgets quietly moved to fit measurements.
- **Residency/audit laundering:** shipped-set audit, all-assets total,
  and device PSS conflated into whichever number looks best.
- **Stale-artifact shipping prep:** build predates tree, version code
  reused, rebuild-per-track, dirty-tree release.
- **Secret leakage:** keystore/password in repo, presets, docs, or chat;
  debug signing on a release artifact.
- **Approval drift:** "prepared" sliding into pushed/sent/uploaded;
  treating a past go as standing permission.
- **Art-gate creep via perf:** blocking usable art on perf-final verdicts
  instead of measuring cost and ticketing optimisation.
- **Self-QC:** perf/build maker also passes own claim without TEST/QC.

## 10. Eclipsia specifics

- **Targets:** Android mobile-only (no desktop); 60 FPS design target; 120 gated opt-in (29/52),
  pacing/stability/thermals first (master §13). POCO X6 Pro 5G is the
  current test target, **not** the minimum spec; Helio G99-class floor
  decided in roadmap (Q-13) — until run, claim POCO-class only.
- **Open questions owned here:** Q-10 Blazium import compression,
  Q-11 residency budget, Q-12 resource/scene streaming, Q-13 lower-tier
  device, Q-14 corpus/toolchain proof (with TEST/QC). Unity/Godot-era
  proof for these is history; passes are never inherited across engines.
- **HD-2D costs (PB-D1):** draw calls (incl. 12 separate shard
  sprites, 70), town visible tris, sprite-atlas residency/overdraw,
  shadow-casting lights, texture residency, UI CanvasLayer cost.
  Budgets single-sourced in BOUNDARIES.md / 52 / 41 — do not
  re-derive here. (Older pure-2D and 3D-cast wording superseded:
  detailed 2D cast in 3D isometric town governs.)
- **Combat worst case is bounded by canon:** ≤6 enemies, ≤3 telegraphs,
  shard forms assembling — perf scenes should use that bound, not
  unbounded stress that canon forbids, nor empty rooms that flatter.
- **Streaming is a core design system** (open-world pivot): residency
  caps/hysteresis/coordinator logic exist in candidate form; threaded
  load/free of the resident world + seam/device proof are the owed rung.
- **Toolchain:** Blazium editor + matching templates installed locally
  (`~/workspace/tools/blazium/ (machine-local only)` per docs); debug APK export PROVEN 2026-12-28 (BOUNDARIES Tool Status);
  device proof + release NOT RUN until a ticket records them. Free tools only.
- **GitHub:** milestone mirror only; explicit approval for release/
  APK/distribution and pushes outside the coordinator's standing
  workflow (38 §0), never force-push, gitleaks/redaction check
  before any approved mirror push.


## Pipeline / Tools ownership (role 12)

Role 12 is accountable for the build/asset pipeline and tool stack
health; topic 22 owns the tool index/install policy, `../tools/<name>.md`
owns per-tool commands, topic 57 owns CI/headless automation design,
topic 41 owns asset import validation. This section owns RACI/handoffs.

- **Owns:** tool install/verify/remove tickets (free tools: choose,
  install, configure without asking; paid or exceptionally large
  installs ask first); verified-install truth in `../tools/` headers
  (status + BOUNDARIES pointer, verified commands only — never document
  a command that was not run); pipeline scripts and their independent
  code QC; export/release pipeline to Android AAB/APK (publish/send
  still Neonyne-gated); Pixel Snapper stays BANNED, Unfaker allowed.
- **Handoffs:** → 11 independent QC for pipeline code; → 06/05/08
  asset-pipeline contracts (atlas, import settings, budgets);
  → 01 capacity/cost of tool changes; → 17 playbook index sync when a
  tool file is created/merged/deleted (integrator deletes/merges in
  index — this role files the request, never silently forks counts).
- **Size budget:** coverage includes 124 (12 GB ceiling proposal; 68 binding interim per BOUNDARIES) — this role reports measured size against it, never treats the proposal as a shipped-size claim.
- **Gate:** a tool is "installed" only with a dated verification
  (binary path + `--help`/`--version` actually run); otherwise its file
  says NOT INSTALLED + replacement. NOT RUN is never PASS.


## 11. Sources

Local (authority): `../../studio/OPERATING-CONTRACT.md` §§12–13, 15 + rulings
2, 5; doc 06 (Q-10–Q-14, Gate 1A); `../../game/docs/android-export.md`;
`../../game/docs/KNOWN_ISSUES.md` KI-02, KI-13.

Web (accessed 2026-12-27; reference only — dated store/API facts must be
re-checked before any real submission):
- Godot/Blazium perf: profiler/monitors, batching, frame budgets
  (3.5-era page below is historical only — re-verify against
  Blazium 0.9.149 / Godot 4 docs before quoting, 44):
  https://docs.godotengine.org/en/3.5/tutorials/performance/cpu_optimization.html ·
  https://t1k.the1studio.org/skills/t1k-godot-base-render-perf/ ·
  https://slicker.me/godot/mobile-optimization.html ·
  https://github.com/vl4dt/godot-skills/blob/HEAD/skills/godot-performance/SKILL.md
- Android frame pacing / slow sessions / thermals (official):
  https://developer.android.com/stories/games/swappy ·
  https://developer.android.google.cn/topic/performance/issues/slow-session?hl=en
- Release discipline: same-artifact promotion, staged rollout, halt
  conditions, no-rollback reality, version-code monotonicity:
  https://skillmd.com/skills/bbjson/release-flow ·
  https://github.com/martinholovsky/sota-skills/blob/HEAD/skills/sota-mobile/rules/06-release-and-operations.md ·
  https://sudarshantechlabs.com/blog/my-android-release-workflow
- Blazium lines/templates/Autowork: https://github.com/blazium-games/blazium ·
  https://blazium.app/migrate
