# 23 — Analytics, Telemetry, Privacy & Playtest Metrics

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.


> **Project lock:** Eclipsia — story-driven dark-fantasy isometric action RPG,
> Blazium 0.9.149 (Godot 4 line) / GDScript, Android mobile-only (no desktop), Chapter 1 first.
> The brief for this file says **3D isometric**; the master directive's art lock
> governs rendering, and nothing in this workflow depends on 2D vs 3D.
>
> **Business-model assumption `[assumption]`:** premium / paid-up-front, **no ads,
> no IAP, no battle pass, no account** unless Neonyne explicitly changes it.
> Therefore there are no ad, attribution, store-funnel, ARPDAU, or whale metrics
> in the default plan. If monetisation changes, this file must be revised before
> any SDK is added — that is a spend/publish/identity-adjacent gate, not a
> telemetry detail.
>
> **How to read labels:** `[Sourced]` = supported by a source listed at the end.
> `[Proposal]` = a starting choice/budget to validate, not a web fact
> and not canon. `[assumption]` = stated in the brief or inferred and flagged.
> Vendor prices/limits are as reported in Dec 2026 sources and **must be
> re-checked before any signup**; this research did **no signup and no spend**.
>
> **Authority note:** workflow proposal only. Canon + master directive win on
> conflict. Publishing, sending builds to testers, spending, signing up for a
> vendor, and collecting real player data each need the relevant Neonyne gate.

## Purpose

Answer, with evidence instead of vibes, five Chapter 1 questions:

1. **Do new players understand the game?** (first input, movement, shard combat,
   sanctuary, quest objective — without a developer explaining it)
2. **Where do players stop, die, get lost, or quit?** (exact quest stage,
   encounter, boss phase, dialogue, load/stream point)
3. **Is combat fair and readable?** (attempts, deaths by cause, damage taken,
   form/skill use, time-to-kill — split by difficulty and input type)
4. **Does it run well on real phones?** (frame-time percentiles, hitches, load
   times, crashes/ANRs by device tier and build — not editor FPS)
5. **Do players come back and finish Chapter 1?** (return sessions, chapter
   completion among starters, optional-content uptake)

Telemetry is **not** a substitute for watching a human play. Numbers say *what*
happened and *where*; observation and interviews say *why* `[Sourced]`.
A premium story game also must not optimise like a free-to-play retention
machine: a player who finishes Chapter 1 in two long, satisfied sessions and
never returns until Chapter 2 is a success, not a D7-retention failure.

## When to use

- Designing any event, dashboard, playtest form, crash/performance report, or
  privacy notice; choosing/evaluating an analytics or crash vendor.
- Before a playtest round, closed beta, demo, or launch (gates in §13).
- Triaging "players quit at X / boss too hard / tutorial confusing / phone hot".
- **Not** for: ad attribution, user acquisition, pricing experiments, or
  anti-cheat. None are assumed; each needs its own decision first.

## 1. Decision summary `[Proposal]`

| Stage | Recommendation | Why |
|---|---|---|
| Now → Chapter 1 internal builds | **Local-only telemetry**: events written to a local JSONL file in `user://`, exported manually with a bug/playtest report. No network, no vendor, no account. | Zero privacy surface, zero cost, works offline, and playtest samples are too small for population analytics anyway. |
| External playtests (small, known testers) | Local log + **explicit tester consent** to share the file; join to observation notes by a tester code, not a name/email in the log. | Rich qualitative data; tester can inspect/delete the file before sending. |
| Closed beta / demo (strangers, dozens+) | Only then evaluate **opt-in remote** collection behind a consent screen, default off, using the facade in §3 so the vendor is swappable. | Remote data earns its privacy cost only when you cannot watch players and n is large enough to read a funnel. |
| Launch | Opt-in, minimised, aggregate-first reporting; crash/performance may be a separate opt-in. Re-check store declarations. | Premium trust is part of the product; "we collect nothing unless you say yes" is a feature. |

**Hard rules**

- No analytics SDK, endpoint, or account is added on agent initiative. Vendor
  signup/spend = Neonyne gate. This file evaluates options; it authorises none.
- Nothing is sent before consent, including "just a session ping", crash SDK
  auto-init, or a vendor's default device ID. SDKs that cannot be fully dormant
  pre-consent are disqualified `[Proposal]`.
- No advertising ID, no `OS.get_unique_id()`, no fingerprinting, no precise
  location, no contacts, no free-text chat/dialogue input, no save-file upload.
- Gameplay never blocks on telemetry: no awaits, no frame spikes, queue drops
  oldest events rather than growing without bound.
- Every event must name the decision it informs. "Log everything, decide later"
  fails data minimisation and creates unanswerable privacy debt `[Sourced]`.

## 2. Principles

1. **Questions first, events second.** Write the question, the metric, the
   denominator, and the action threshold before adding an event `[Sourced]`.
2. **Small taxonomy, stable names.** ~20–35 well-chosen events beat 200 ad-hoc
   ones `[Sourced]`. Parameters carry IDs; event names never embed IDs
   (`quest_completed` + `quest_id`, never `quest_second_bowl_completed`).
3. **Denominators are sacred.** Every rate states its base: installs, first
   launches, consenters, chapter starters, encounter starters. Consenters are a
   self-selected subset — never present their funnel as "all players".
4. **Median and percentiles, not just means.** Session length, load time, and
   boss attempts are skewed; report median + p75/p90.
5. **Segment before concluding.** Build version, platform, input (touch /
   gamepad / keyboard-mouse), difficulty, device tier, new vs returning.
   A blended rate can hide a broken version or phone model `[Sourced]`.
6. **Counts before percentages at small n.** Below ~20 testers report "4 of 6",
   not "67%" `[Sourced]`.
7. **Data-informed, not data-driven.** Beware Goodhart's law (optimising the
   metric instead of the game), survivorship bias (only finishers answer
   surveys), and Simpson's paradox (segment mix flips the conclusion)
   `[Sourced]`.
8. **Privacy by design and default.** Minimise, pseudonymise, expire, and make
   "off" a first-class state the game fully respects `[Sourced]`.

## 3. Architecture `[Proposal]`

### 3.1 One facade, swappable sinks

```
Gameplay code ──► Analytics.track(event, params)   (autoload, typed helpers)
                       │
                       ├─► Sink: NullSink        (consent off / editor default)
                       ├─► Sink: LocalFileSink   (JSONL in user://, playtests)
                       └─► Sink: RemoteSink      (only after beta gate; vendor or own HTTPS endpoint)
```

- Gameplay calls **typed helpers** (`Analytics.quest_completed(id, duration)`),
  never raw dictionaries scattered through scenes. One place validates names,
  parameter types, and cardinality.
- The facade owns: consent state, session/install IDs, queue, batching,
  sampling, schema version, and the kill switch. Vendors are an implementation
  detail behind `RemoteSink`; swapping vendors must not touch gameplay code.
- Editor/dev builds default to `NullSink` + an on-screen debug log. A separate
  `environment` field (`dev` / `playtest` / `beta` / `production`) prevents
  developer sessions polluting player data `[Sourced practice]`.

### 3.2 Queue, batching, offline behaviour

Remote analytics in Godot is, under the hood, batched events sent over HTTP;
a robust client batches, persists the queue to `user://`, retries with backoff,
and drops server-rejected batches so one bad event cannot block the queue
forever `[Sourced]`. Godot ships no analytics service of its own `[Sourced]`.

- Batch: flush every 15–30 s, at 20–50 queued events, on session end, and on
  app pause — whichever comes first `[Proposal]`.
- One `HTTPRequest` node handles one request at a time (a second call returns
  `ERR_BUSY`); its default `timeout = 0` means *never* — set 5–10 s for
  telemetry POSTs `[Sourced]`. Verify exact behaviour in Blazium 0.9.149.
- Persist queue to `user://analytics_queue.jsonl`, capped (e.g. 1,000 events /
  512 KB, drop oldest, count drops in a local counter) `[Proposal]`.
  Vendor SDKs use similar caps (e.g. 1,000 queued, 7-day expiry) `[Sourced]`.
- Retry: exponential backoff with jitter (30 s → 5 min → 30 min), stop after
  24–72 h; HTTP 4xx (except 429) = drop batch, do not retry poison events.
- Never retry during gameplay-critical moments in a way that competes for
  bandwidth/CPU with streaming; telemetry yields to the game, always.
- On consent withdrawal: stop collection immediately, delete the local queue
  and install ID, and (remote) send/queue a deletion request per §8.

### 3.3 Performance budget `[Eclipsia proposal — validate on device]`

| Budget | Target |
|---|---|
| `track()` call cost | < 0.05 ms, no allocation-heavy work on the hot path; no per-frame events ever |
| Event volume | ≤ 300 events per player-hour typical; hard cap enforced in facade |
| Network | ≤ 100 KB/hour typical, batched, HTTPS only, no wake locks |
| Disk | queue + logs ≤ 2 MB total in `user://` |
| Battery/thermal | no timers waking the CPU more than the flush cadence; no location/radio scans |

Frame-time and hitch sampling (§6.4) aggregates **locally** into histograms and
emits one summary event per scene/session — never a stream of frame times.

### 3.4 Local analysis without a vendor

- Local sink writes JSONL (one event per line). Analysis: a small Python script
  (stdlib only) or spreadsheet pivot that reads exported logs and prints the
  funnels in §5. Keep the script + a synthetic fixture log in the repo so the
  pipeline is testable without real player data.
- A debug overlay (dev builds) shows last 20 events, queue depth, consent
  state, and drop counter — the fastest way to catch double-firing events.

## 4. Identity model `[Proposal]`

| ID | How created | Lifetime | Notes |
|---|---|---|---|
| `install_id` | Random UUID v4, generated **only after consent** (remote) or on first local-log enable (playtest) | Until consent withdrawn / data deleted / app data cleared | Pseudonymous, still personal data in the EU `[Sourced]`. Never derived from hardware. |
| `session_id` | Random UUID per session | One session (see definition below) | Links events within a sitting without long-term tracking if `install_id` is absent. |
| `tester_code` | Assigned by coordinator, e.g. `PT-07` | One playtest round | Joins log ↔ observation notes. No name/email inside the log. |

- **Banned identifiers:** advertising ID (GAID/IDFA), `OS.get_unique_id()`
  (device-unique on Android/iOS `[Sourced]`), IMEI/serial, MAC, IP-derived IDs,
  fingerprint hashes, Steam/Play account IDs, email. If a vendor SDK collects
  any of these by default and cannot disable it, disqualify the vendor.
- **IP address:** any HTTPS endpoint sees the client IP. Requirement for a
  remote sink: IP not stored, or truncated/hashed with a rotating salt and
  deleted within days; never used for location beyond coarse country, and only
  if a question needs country (e.g. localisation) `[Proposal]`.
- **Session definition:** starts at first interactive frame after launch; ends
  on quit, or after 30 min backgrounded/inactive (next activity starts a new
  session) `[Sourced pattern]`. Record `end_reason`: `quit`, `background_timeout`,
  `crash_suspected` (previous session had no end event), `unknown`.
- **No cross-device identity.** No account = no merging a phone and a desktop
  player. Accept it; premium single-player does not need it.

## 5. Event taxonomy

### 5.1 Naming and envelope

- Names: `snake_case`, `object_action` (`quest_completed`, `boss_attempt_ended`)
  `[Sourced]`. Past tense for completed facts. One style everywhere.
- Every event carries the envelope; gameplay supplies only its parameters.

| Envelope field | Type | Notes |
|---|---|---|
| `event` | string | From the registry below; unknown names rejected in dev |
| `schema_version` | int | Bump on breaking parameter changes; additive fields don't bump |
| `event_id` | UUID | Idempotency/dedup on retry |
| `ts_client` | int (unix s) | Client clock can lie; server adds receipt time; analyse durations from monotonic session clock, not wall clock |
| `session_id`, `install_id` | UUID / null | `install_id` null pre-consent (local playtest logs use `tester_code` instead) |
| `app_version`, `build_number` | string | Every analysis segments by this first |
| `platform`, `os_version_major` | enum / int | `android` / `windows` / `linux` / `macos`; no exact device model in gameplay events (device tier bucket instead, §6.4) |
| `environment` | enum | `dev` / `playtest` / `beta` / `production` |
| `input_type` | enum | `touch` / `gamepad` / `keyboard_mouse` (current, can change mid-session) |
| `difficulty` | enum | Current difficulty setting |
| `chapter_id`, `region_id` | string / null | Where relevant; stable registry IDs, never scene paths |
| `playtime_sec_total` | int | Cumulative across sessions (from save), enables "at hour 3" analysis |
| `consent_version` | int | Which consent text the player accepted |

**Cardinality rule:** parameter values come from registries (quest IDs, enemy
archetypes, sanctuary IDs). Free-text, exact coordinates, and unbounded numbers
as *dimensions* are banned; coordinates are bucketed to cell/area IDs.
High-cardinality event-ID combinations are also a vendor-limit risk (e.g.
GameAnalytics caps unique design-event combinations per day) `[Sourced]`.

**Forbidden in any event:** player name, email, free text, exact GPS, IP,
advertising/device IDs, save contents, dialogue choices that reveal… (choices
are fine as registry IDs; they are gameplay, not personal data beyond the
pseudonymous profile — still minimise), screenshots, audio, file paths with
usernames.

### 5.2 Core event registry `[Proposal]`

Starter set — add only with a question (§2.1). "When" must be unambiguous
enough that two implementers fire it at the same moment.

**Session & lifecycle**

| Event | Fires when | Key parameters |
|---|---|---|
| `session_started` | First interactive frame | `is_first_session`, `days_since_first_session` (bucket), `returning_after_chapter_complete` |
| `session_ended` | Clean quit / background timeout | `duration_sec`, `end_reason`, `last_area_id`, `last_quest_stage_id` |
| `consent_changed` | Player accepts/declines/withdraws | `state`, `consent_version`, `surface` (first_run/settings) — counts only, no ID if declined |
| `save_loaded` / `save_failed` | Slot load attempt resolves | `slot_type`, `schema_version`, `failure_reason` (enum) |
| `settings_changed` | Player changes a setting | `setting_id`, `value_bucket` (never free text) — esp. difficulty, text size, camera, accessibility toggles |

**Onboarding / FTUE**

| Event | Fires when | Key parameters |
|---|---|---|
| `tutorial_step_completed` | Each taught action first performed (move, dash, shard attack, form switch, interact, sanctuary rest) | `step_id`, `sec_since_session_start`, `attempts_before_success` |
| `first_meaningful_action` | First of: quest accepted, enemy defeated, sanctuary discovered | `action_id`, `sec_since_first_launch` |

**Progression / story**

| Event | Fires when | Key parameters |
|---|---|---|
| `chapter_started` / `chapter_completed` | Chapter flag set / final stage resolved | `chapter_id`, `playtime_sec_at_event`, `deaths_in_chapter` |
| `quest_started` / `quest_stage_reached` / `quest_completed` / `quest_failed` | Quest state machine transitions | `quest_id`, `stage_id`, `sec_in_quest`, `optional` (bool) |
| `dialogue_started` / `dialogue_ended` | Conversation opens/closes | `dialogue_id`, `duration_sec`, `lines_shown`, `lines_skipped`, `choice_id` (if any) |
| `sanctuary_discovered` / `sanctuary_rested` | First discovery / rest completes | `sanctuary_id`, `fast_travel_used` |
| `area_entered` | Region/area ID changes (debounced) | `area_id`, `from_area_id`, `sec_in_previous_area` |
| `unlock_acquired` | Weapon form / skill / crystal upgrade gained | `unlock_id`, `source_id` |
| `level_up` | Elyra level increases | `new_level`, `playtime_sec_at_event` |

**Combat**

| Event | Fires when | Key parameters |
|---|---|---|
| `encounter_started` / `encounter_ended` | Aggro group engaged / resolved | `encounter_id` or `area_id`+`enemy_mix_id`, `result` (won/fled/died), `duration_sec`, `damage_taken`, `damage_dealt`, `form_used_primary`, `skills_used` (counts by ID, capped) |
| `player_died` | Death confirmed | `cause_id` (enemy archetype/ability/hazard/fall), `area_id`, `encounter_id`, `boss_id`+`boss_phase` if boss, `hp_before_last_hit_bucket`, `sec_since_sanctuary` |
| `boss_attempt_started` / `boss_attempt_ended` | Boss arena locks / attempt resolves | `boss_id`, `attempt_number_for_player`, `result`, `duration_sec`, `boss_hp_remaining_pct_bucket`, `phase_reached`, `damage_taken` |
| `ultimate_used` | Ultimate fires | `form_id`, `hp_cost_paid`, `enemies_hit_bucket` — validates the self-damage design, not vanity |

Do **not** log every hit, dodge, or shard throw. Aggregate inside the encounter
and emit once. Per-hit logging is volume, battery, and privacy cost for no
decision.

**Economy / progression resources** (no IAP; in-game currency/crystals only)

| Event | Fires when | Key parameters |
|---|---|---|
| `resource_changed` | Currency/crystal balance changes by a meaningful amount (batch small pickups per area/session) | `resource_id`, `delta`, `source_or_sink_id`, `balance_after_bucket` |

Purpose: detect grind walls and dead currencies (workflow 19), not monetisation.

**Technical health** (see §6.4 for aggregation)

| Event | Fires when | Key parameters |
|---|---|---|
| `perf_summary` | Per area visit or per 5 min, aggregated locally | `area_id`, `fps_median_bucket`, `frame_ms_p95_bucket`, `hitches_over_50ms`, `device_tier`, `thermal_state_bucket` if available |
| `load_completed` | Scene/cell-stream load finishes | `load_id`, `duration_ms_bucket`, `cold_or_warm` |
| `error_occurred` | Handled error worth counting | `error_id` (registry), `area_id` — **no stack traces in gameplay analytics**; crashes go to the crash pipeline (§9.3) with its own consent |
| `quit_point` | Derived at session end | `last_quest_stage_id`, `last_area_id`, `in_combat`, `in_dialogue` — the single most useful "where did they stop" signal |

### 5.3 Tracking-plan discipline

Keep a registry table (this file is v1) with one row per event: name, trigger,
parameters + types, question answered, owner, added-in version, status
(active/deprecated). Rules `[Sourced practice]`:

- Renaming an event or changing a parameter's meaning = new schema version +
  migration note; old data keeps its old meaning forever.
- Deprecated events stop firing but stay documented; dashboards note the break.
- A dev-build validator rejects unknown events/parameters and logs loudly.
- Every release: diff the registry; update privacy notice + store declarations
  if anything material changed (§8, §10).


## 6. Funnels and metrics

### 6.1 Funnel method `[Sourced]`

A funnel is an ordered step sequence; count unique players reaching each step,
report cumulative % of the starting base **and** step-to-step drop-off. The
largest single-step cliff is the first thing to investigate; a gradual taper is
normal, especially in a long story game. Always state: base population, time
window (e.g. within 14 days of first session), build versions included, and
whether the base is all launchers or only consenters.

### 6.2 Chapter 1 funnels `[Proposal]`

**F1 — First-session (FTUE) funnel.** Base: first `session_started`.

`first launch → first input → moved → first dialogue ended → first combat won →
sanctuary discovered/rested → first quest completed → session 2 started`

Watch: time-to-first-input, time-to-first-meaningful-action (mobile guidance
often cites <30 s to first meaningful action and >80% tutorial completion as
healthy, <60% as broken `[Sourced]` — treat as *investigation triggers*, not
pass/fail for a story RPG whose opening is deliberately atmospheric; a long
opening dialogue is a design choice whose cost this funnel merely prices).

**F2 — Chapter 1 main-quest funnel.** Base: `chapter_started(ch1)`.
One step per main-quest stage, in order, plus `chapter_completed`. This is the
headline premium funnel. Report median playtime at each stage and deaths since
previous stage. A cliff at one stage = blocker (difficulty, navigation,
comprehension, bug, or boredom — telemetry locates it, playtests explain it).

**F3 — Boss funnel.** Base: players reaching the boss area.
`area entered → attempt 1 → phase 2 reached → boss defeated → next quest stage`.
Report attempts-to-kill distribution (median, p90, % needing >10 attempts),
deaths by phase/cause, and quit-after-attempt rate. Cross-check workflow 18
thresholds before nerfing: some deaths are the design working.

**F4 — Optional-content funnel.** Base: chapter starters.
`side quest offered → accepted → completed`; sanctuary discovery %; optional
area visits. Low uptake with high chapter completion may mean poor signposting
*or* healthy main-path focus — decide with qualitative data, not the rate alone.

**F5 — Return funnel (premium-adjusted).** Base: first-session players.
`session 2 within 7 d → session 3 / chapter resumed → chapter completed within
30/60 d`. Do **not** import free-to-play D1/D7/D30 targets (commonly quoted
mobile ranges like D1 35–50% `[Sourced]`) as goals for a paid story game;
report return behaviour descriptively and judge it against completion and
satisfaction, not daily habit.

### 6.3 Metric dictionary (headline set)

| Metric | Definition (numerator / denominator) | Read it as |
|---|---|---|
| Chapter completion rate | `chapter_completed` players / `chapter_started` players, 60-day window | The premium north-star for Ch1. Context: across 100 selected Steam story games the median finish rate was ~33%, RPGs ~20% in that sample `[Sourced]` — a whole-game, all-owners figure; Ch1 completion among starters should be far higher, but set the target from playtests, not this benchmark. |
| Stage conversion | players reaching stage n+1 / stage n | Cliff-finder (F2) |
| Time to first meaningful action | median sec, first launch → `first_meaningful_action` | Opening friction |
| Tutorial step completion | per `step_id`, completers / players shown the step | Which taught action fails |
| Deaths per encounter / boss attempts | distributions, split by difficulty + input | Fairness spikes; compare touch vs gamepad before tuning globally |
| Quit-point concentration | top `last_quest_stage_id` / `area_id` at session end, esp. final session | Where players silently leave |
| Dialogue skip rate | `lines_skipped / lines_shown` per dialogue | Possible pacing/clarity signal — **not** proof dialogue is bad; replays and fast readers skip too |
| Optional uptake | side-quest completion / chapter starters | Signposting vs focus (§6.2 F4) |
| Session length | median + p90 minutes, split first vs later sessions | Fit for mobile play contexts; very short first sessions = early exit |
| Return rate | session 2 within 7 d / first-session players | Descriptive only (F5) |
| Crash-free sessions / users | 1 − crashed sessions/sessions; 1 − crashed users/users | Denominators differ and tools disagree; always name which `[Sourced]` (§6.4) |
| Consent rate | accept / (accept+decline) at first-run prompt | Sizes the bias in every remote metric; a low rate is information, not a problem to dark-pattern away |

**Anti-metrics (do not optimise):** DAU/MAU stickiness, session count per day,
time-in-game maximisation, dialogue time, death count minimisation. Each would
push a premium story game toward grind, padding, or trivial difficulty.

### 6.4 Performance & stability telemetry

- **Frame time:** aggregate locally per area/session into buckets; report
  median FPS and p95 frame-ms by `device_tier` (low/mid/high, defined by
  GPU/RAM class in workflow 08 — not exact model in gameplay events; exact
  model only in crash reports, §9.3) and by area. Averages hide hitches;
  count hitches >50 ms and >100 ms separately `[Proposal]`.
- **Loads/streaming:** `load_completed` duration buckets, cold vs warm, plus
  hitch count while crossing cell boundaries (workflow 20).
- **Memory/thermal:** peak memory bucket per session if the engine exposes it;
  thermal throttling state bucket on Android where available. Validate what
  Blazium 0.9.149 actually exposes before promising fields.
- **Crashes/ANRs:** Google Play Android vitals bad-behaviour thresholds are
  1.09% user-perceived crash rate and 0.47% user-perceived ANR rate overall
  (8% per phone model), evaluated over 28 days `[Sourced]`. These are
  store-visibility lines, not quality goals — Eclipsia's internal goal should
  be far below them `[Eclipsia proposal: <0.2% crash, <0.1% ANR before launch
  gate]`. Vitals data is OS-collected and free in Play Console; it sees
  crashes an SDK misses (e.g. before SDK init) `[Sourced]`. Desktop has no
  equivalent — crash reporting there is opt-in SDK or manual logs.
- **Slow sessions:** Play also reports slow-session rates for games at 20/30 FPS
  `[Sourced]`; use as a cross-check on `perf_summary`, segmented by model.

## 7. Playtest metrics & protocol

Telemetry earns its keep in playtests only when joined to observation.
Sample-size guidance `[Sourced]`: ~5–8 players per round surfaces most
qualitative usability/comprehension problems for one audience segment; iterate
between rounds (3 rounds of 6 beats 1 round of 18). Preference/balance/
completion-rate claims need dozens+; quantitative usability metrics need ≥20,
and tight margins need far more. Games break the web "5-user rule" for
long-form progression — use ~10–15 over longer/repeated sessions there, ~20
for appeal/viability reads `[Sourced]`.

### 7.1 Round design `[Proposal]`

1. **Write 3–5 observable questions** before recruiting (e.g. "Can a new player
   reach and rest at the first sanctuary unaided?", "Do players understand
   ultimate self-damage before first use?"). Each question: positive signal,
   negative signal, observation window, decision it changes.
2. **Screen on behaviour:** genre familiarity (action RPG / isometric), platform
   (touch-first vs gamepad), prior exposure to Eclipsia (fresh eyes for FTUE;
   returning testers only for regression checks). Team members never count as
   playtesters.
3. **Consent first:** what is logged, that the log file is theirs to inspect,
   whether screen/voice is recorded (default: **no recording**; notes only),
   how long notes/logs are kept, right to stop and have data deleted.
4. **Observe silently.** No helping, no explaining. Note timestamps for:
   confusion pauses >10 s, wrong-path backtracking, repeated failed inputs,
   deaths, dialogue skips, "what do I do now?" moments, delight moments.
5. **Post-session:** 3–5 scaled questions max (e.g. clarity, combat fairness,
   desire to continue; 1–7) + "what was the most confusing moment?" +
   "what would you do next if you kept playing?" Behaviour outranks words:
   a player who says "easy" but died 6 times is telling you two things.
6. **Join data:** `tester_code` links notes ↔ local event log. Verify log
   events match observed moments (this also QAs the taxonomy itself).
7. **Report counts, not percentages** at small n; classify findings
   (blocker / major / minor), state n per finding, and compare against the
   previous round: fixed / improved / unchanged / regressed.

### 7.2 Playtest scorecard (per round)

| Area | Measures |
|---|---|
| Comprehension | unaided objective completion (x of n), tutorial steps needing prompts, wrong-objective excursions |
| Combat | deaths by encounter/cause, attempts at boss, form/skill variety used, ultimate self-damage understood (observed + asked) |
| Navigation | time area→objective, backtracks, map/journal opens, sanctuary found unaided |
| Story | dialogue skip behaviour, recall check ("who is Maren? what are you doing next?"), choice comprehension |
| Feel | scaled clarity/fairness/continue scores, verbatim best/worst moment |
| Technical | crashes, hitches noticed, load waits, device + build, input type |
| Telemetry QA | events fired as registered? duplicates? missing quit point? queue/file size sane? |

### 7.3 What playtests cannot prove

Completion rates, retention, balance across the population, or that a change
"improved" a rate by a few points. Those need beta-scale telemetry (§6) — or
accepting uncertainty. Never A/B test on playtest-sized samples; with premium
traffic, most A/B tests will be underpowered for months, so prefer sequential
before/after reads with version segmentation and qualitative confirmation, and
say so honestly in reports `[Proposal]`.

## 8. Privacy, consent & player rights

> **Not legal advice.** Rules differ by country and change; the summary below is
> for design decisions and for asking the right questions. A commercial release
> needs a proper privacy review for the actual launch regions, entity, and
> vendor setup `[Sourced guidance]`.

### 8.1 The legal shape (EU/UK/US, design-level)

- **Pseudonymous ≠ anonymous.** A random install ID tied to one device's
  gameplay history is personal data under GDPR; per-player event logs are
  rarely anonymous `[Sourced]`. Design as if data-protection law applies,
  because it does.
- **Two separate questions in Europe:** (1) GDPR lawful basis for processing
  (consent Art. 6(1)(a) or legitimate interests Art. 6(1)(f) with a documented
  balancing test + right to object); (2) ePrivacy Art. 5(3) consent for
  *storing/reading information on the device* (the analytics ID), unless
  strictly necessary for a service the player requested — saving progress
  usually fits, an analytics-only ID usually doesn't `[Sourced]`. This is why
  many EU studios ask consent anyway.
- **UK divergence:** UK PECR now has a narrow statistical-purposes exception
  (in force Feb 2026 per sources): collecting statistics about service use to
  improve it, with clear information and an easy, free opt-out; it does not
  cover advertising/secondary uses `[Sourced]`. Do not build one flow that
  assumes the UK exception covers the EU.
- **France/CNIL-style exemptions** for audience measurement exist under strict
  conditions (own use, anonymous statistics only, retention limits) `[Sourced]`
  — too narrow and jurisdiction-specific to be Eclipsia's default design.
- **Children:** COPPA (US) covers services directed to under-13s or with actual
  knowledge of collecting from them; persistent identifiers are personal
  information, with a narrow internal-operations exception (analytics solely
  for internal operations, no profiling/contact) and otherwise verifiable
  parental consent `[Sourced]`. Eclipsia is dark fantasy — set the age rating
  honestly, do not market to children, never ask age in-game to "check"
  (that creates data + actual-knowledge problems), and keep analytics
  minimised/opt-in so the residual risk stays low. GDPR child-consent ages
  (13–16 by member state) and the UK Children's Code point the same way:
  default-off, no profiling, no dark patterns `[Sourced]`.
- **US state laws (e.g. California):** with no sale/sharing, no ads, and opt-in
  analytics, exposure is small; still honour access/deletion requests and a
  "do not sell/share" statement that is simply true `[Proposal]`.
- **GDPR principles as engineering requirements:** purpose limitation, data
  minimisation, storage limitation, security, accountability `[Sourced]`.
  Each maps to a concrete feature below — if a principle has no feature, the
  design is unfinished.

### 8.2 Consent UX `[Proposal]`

- **When:** after first launch reaches a calm moment (title screen), before any
  remote collection or ID creation. Never mid-dialogue/combat. Declining must
  not block, delay, or degrade the game in any way.
- **Copy (plain words, localised):** what is collected (gameplay events like
  quest progress, deaths, performance summaries), why (find confusing/hard/
  broken parts), what is **never** collected (name, location, ads ID, save
  files), who receives it (named vendor or "only us"), retention period, and
  how to change/delete. Link the full privacy notice. No pre-ticked box, no
  "Accept" bigger/brighter than "No thanks", no repeated nagging (re-ask at
  most on a major version with materially changed collection, with fresh
  consent for the change).
- **Granularity:** two toggles — (1) gameplay analytics, (2) crash/performance
  reports. Both default off in EU/UK flow; a single global default-off flow is
  simpler and safer than geo-detecting players (geo-detection itself processes
  location/IP). `[Eclipsia proposal: one global opt-in flow.]`
- **Settings parity:** Settings → Privacy shows current state, both toggles,
  "Delete my analytics data" (local queue + ID erased immediately; remote
  deletion requested and confirmed), and "Export my analytics data" (the local
  JSONL / a request route). Withdrawing must be as easy as giving `[Sourced]`.
- **Proof:** store consent state + version + timestamp locally; send
  `consent_version` in the envelope. Declines are counted in aggregate only
  (a counter with no ID) so consent rate (§6.3) is measurable without tracking
  decliners.
- **Playtest consent** is separate, explicit, and per-round (§7.1) — a tester
  agreeing to share a log file is not consent to remote analytics.

### 8.3 Retention, rights, security `[Proposal]`

| Data | Retention proposal | Notes |
|---|---|---|
| Raw remote events | 13 months max, then delete or irreversibly aggregate | Aligns with common tracker-lifetime guidance `[Sourced]`; shorter (6 mo) if beta-only |
| Aggregates (funnels by version) | Indefinite | No IDs, small-cell suppression (hide groups <10 players) |
| Crash reports | 90 days | Stack traces + device model; delete symbols mapping separately |
| Playtest logs/notes | Delete after round report + fixes verified, ≤6 months | Tester codes, not names, in stored notes |
| Consent records | Life of install + proof period | Minimal: state, version, timestamp |

- **Rights handling:** access/export, deletion, objection/withdrawal via
  in-game controls (§8.2) plus a contact route in the privacy notice. With no
  accounts, the install ID shown in Settings → Privacy is the lookup key the
  player can quote. Deletion must propagate to the vendor (contractual DPA
  requirement, §9) and be verifiable.
- **Security:** HTTPS/TLS only, no secrets in the client (publishable/write-only
  keys only; a shipped key must be unable to read data `[Sourced pattern]`),
  least-privilege dashboard access, 2FA on vendor accounts, no player data in
  chat/docs/screenshots. Event payloads are untrusted input server-side:
  validate schema, cap sizes, rate-limit per install ID.
- **Privacy notice contents:** controller identity + contact, purposes + lawful
  basis, data categories (mirror §5), recipients/processors + countries,
  retention, rights + how to exercise them, children statement, changes log.
  One notice, versioned, linked in-game and on store pages.

## 9. Vendor & build-vs-buy evaluation (no signup, no spend)

Evaluate only when the closed-beta gate (§13) approaches. Re-check every price,
limit, SDK version, and privacy claim at that time — the figures below are
Dec 2026 source reports, not commitments.

### 9.1 Options

| Option | Fit for Eclipsia | Reported cost/limits `[Sourced]` | Watch-outs |
|---|---|---|---|
| **Local-only (build)** | Default through Ch1 + playtests (§1) | Free; our code only | No population data; manual export; analysis script is ours to maintain |
| **Own HTTPS endpoint + storage** | Full control, data stays ours; viable at beta scale | Server/hosting cost + ops time; spend gate | We become the security/retention/deletion operator; dashboard work; abuse/rate-limiting. Only if someone owns ops. |
| **GameAnalytics** | Game-native funnels/retention/progression dashboards; free tier with no MAU cap, soft limit ~500 events/DAU/day and unique-event-ID caps; raw-data export is a paid tier (PipelineIQ from ~$499/mo) `[Sourced]` | Free tier; Pro ~$29–49/mo | Godot SDK reported to need Godot 4.5+ `[Sourced]` — **Blazium 0.9.149 compatibility unverified**; consent-off behaviour must be proven (sending on by default in some SDKs `[Sourced]`); exit/export on free tier limited |
| **PostHog** | Product analytics, funnels/cohorts/SQL; generous free cloud tier (~1M events/mo, 1-yr retention); MIT core, self-host officially unsupported and heavy (~4 vCPU/16 GB) `[Sourced]` | Free tier; pay-as-you-go above | Godot support reported as beta GDScript SDK (4.5+) or DIY HTTP `[Sourced]`; identified vs anonymous event pricing; session-replay features must stay off; self-host is not a free escape hatch |
| **Sentry** (crash only) | Native crash minidumps + Godot script errors; official Godot SDK `[Sourced]` | Free Developer: 1 user, 5K errors/mo, 30-day lookback; Team ~$26–29/mo `[Sourced]` | Crash data ≠ gameplay analytics; symbol upload pipeline needed or stacks are unreadable; Android native coverage must be verified in Blazium exports |
| **Firebase Analytics/Crashlytics** | Mature mobile crash + analytics | Free tiers | Google ecosystem data practices + Play declarations; Godot integration is via community plugins (verify maintenance); advertising-ID adjacency — only with explicit decision |
| **Small Godot-native tools** (e.g. Talo, Quiver, Tweakpanel-class) | Godot-first plugins, some open-source/self-hostable, some EU-hosted `[Sourced]` | Varies; some free | Longevity/maintenance risk (one listed plugin last updated 2024 `[Sourced]`); audit source before trusting; smaller = easier exit if export is clean |

### 9.2 Vendor disqualifiers & scorecard

Score each candidate PASS/FAIL on disqualifiers first; any FAIL = out,
regardless of dashboards.

- [ ] Fully dormant before consent: no network, no ID creation, no crash
      auto-init; proven by packet capture / airplane-mode + proxy test, not docs.
- [ ] No advertising ID, device ID, fingerprinting, or location collection;
      IP not stored (or truncated + short retention) — in writing (DPA).
- [ ] Data export (raw events, CSV/JSON) and deletion API on the tier we would
      actually use; exit tested with synthetic data before real players.
- [ ] DPA available, sub-processor list, data-residency options, retention
      controls, breach-notification terms.
- [ ] SDK works in **Blazium 0.9.149** Android mobile-only (no desktop) exports (not just
      upstream Godot), adds acceptable size/startup cost, no required
      permissions beyond INTERNET, no wake locks.
- [ ] Store-declaration guidance published (Play Data safety / Apple privacy)
      and consistent with observed behaviour.
- [ ] Pricing cliff modelled at 10× expected beta volume; no card required to
      start; hard spend cap or drop-on-limit behaviour (never surprise bills).
- [ ] Company/product longevity signals; open-source or export path if it dies.

### 9.3 Crash pipeline is separate

Gameplay analytics and crash reporting have different data (stack traces,
device model, OS build), different consent toggle (§8.2), and possibly
different vendors. Never put stack traces in gameplay events; never put
quest/dialogue history in crash breadcrumbs beyond area/build context.
Symbol/debug-file upload is part of the release checklist if Sentry-class
tooling is adopted; without symbols, native stacks are near-useless `[Sourced]`.

## 10. Store & platform declarations

- **Google Play Data safety:** every published app completes it, including
  closed/open/production tracks and apps collecting nothing (privacy policy
  link still required); internal-testing-only is exempt `[Sourced]`.
  "Collected" = data transmitted off device, including by SDKs; on-device-only
  processing is not collection `[Sourced]`. Local-only telemetry therefore
  declares no collection — one more reason it is the Ch1 default. If remote
  opt-in ships: declare app interactions + device/other IDs (the install ID)
  for analytics, crash logs/diagnostics if crash reporting ships, encryption
  in transit, deletion route, optional (not required) collection `[Sourced
  categories]`. The form must cover all versions/countries/ages and match the
  privacy notice; SDK behaviour is the developer's responsibility `[Sourced]`.
- **Apple (only if iOS/macOS store release happens):** App Privacy labels
  (data linked/not linked to identity, purposes incl. analytics), privacy
  manifests for SDKs, and ATT permission **only** if tracking as Apple defines
  it (linking with other companies' data for ads/measurement, or data-broker
  sharing) `[Sourced]`. Eclipsia's opt-in first-party analytics with no ads
  should not need ATT — do not show the prompt "just in case", and ensure no
  SDK triggers it.
- **Steam/desktop [superseded — mobile-only Android, dead scope]:** disclose telemetry in the store description + privacy
  notice; Steam achievement stats are a free, aggregate cross-check on
  completion funnels if achievements mirror chapter milestones (mind spoilers
  in achievement names) `[Proposal]`.
- **Age ratings:** answer content/data questionnaires consistently with §8;
  "collects no data" claims must remain literally true for the shipped build.

## 11. Analysis cadence & reporting

| Cadence | Report | Audience |
|---|---|---|
| Per playtest round | Scorecard (§7.2) + findings with n, severity, owner | Studio digest |
| Weekly in beta | F1/F2 funnels by build, quit points, crash/ANR, perf by device tier, consent rate | Studio digest |
| Per release | Version-over-version funnel + stability comparison, registry diff, declaration check | Release gate |
| Monthly post-launch | Chapter completion (60-d window), optional uptake, return behaviour, retention/deletion audit | Roadmap input |

Report template: base population + window + versions → funnel table (counts,
cumulative %, step drop) → top cliff + hypothesis → qualitative evidence →
decision/action → what would change our mind. Never report a rate without its
denominator and n. Flag consent bias and small-n noise explicitly.

**Bias checklist before acting on any metric:** consenters vs all players;
survivors vs quitters; version/device/input mix shift; holiday/launch-week
cohorts; duplicate events from retries; clock skew; a bug that *is* the metric
(e.g. quest stage never fires). Verify with a second signal (observation,
store vitals, achievements, support reports) before tuning design on one chart.

## 12. Data-quality QA

- [ ] Synthetic fixture: scripted playthrough (or event simulator) produces the
      exact expected event sequence; CI/headless test asserts names/params.
- [ ] Double-fire audit: scene reloads, death/respawn, fast travel, save/load,
      and app pause/resume do not duplicate progression events (idempotent
      stage transitions; `event_id` dedup server-side).
- [ ] Offline test: airplane mode session → queue persists → reconnect flushes
      once, in order, no loss beyond cap; cap overflow drops oldest + counts.
- [ ] Consent test: fresh install sends zero packets pre-consent (proxy/log
      proof); decline = zero forever; withdraw = queue + ID deleted, deletion
      request sent; re-consent creates a *new* install ID.
- [ ] Clock test: device clock ±1 day does not corrupt durations/funnels.
- [ ] Volume test: worst-case combat hour stays within §3.3 budgets; `track()`
      never spikes frame time (profile on low-tier device).
- [ ] Privacy test: payload inspection confirms no banned fields (§5.1);
      log files contain no username paths; export/delete flows work end-to-end.
- [ ] Reconciliation: funnel step counts vs save-flag counts vs achievements
      roughly agree; investigate gaps before trusting either.

## 13. Gates

| Gate | Entry criteria | Approver |
|---|---|---|
| **G0 Local telemetry in dev builds** | Facade + local sink + debug overlay + registry (§5) + QA §12 (local parts) | Coordinator |
| **G1 External playtest round** | Playtest consent text, tester codes, scorecard template, log-export/delete path, build distribution approved | Neonyne (sending builds) |
| **G2 Remote collection (closed beta/demo)** | Vendor scorecard (§9.2) all PASS *or* own-endpoint ops owner named; privacy notice + consent UX (§8) implemented and packet-tested; retention/deletion proven with synthetic data; Play Data safety drafted; spend/signup explicitly approved | **Neonyne** |
| **G3 Launch** | G2 + crash/ANR below internal goals (§6.4) on beta data, store declarations final and matching build, rights/deletion contact staffed, incident plan (kill switch tested: remote config or build flag that stops collection within one release) | **Neonyne** |
| **Any change** to monetisation, accounts, ads, or data categories | This file revised + fresh consent design + declaration updates **before** code | **Neonyne** |

Kill switch `[Proposal]`: a remotely fetched (or store-update-delivered)
flag that disables remote collection without a full content update; tested at
G2, not invented during an incident.

## 14. Checklists

### 14.1 Adding an event
- [ ] Question + metric + denominator + action threshold written down
- [ ] Registry row added (trigger, params, types, owner, version)
- [ ] Parameter values from ID registries; no free text / banned fields
- [ ] Volume estimated; aggregation used instead of per-action logging
- [ ] Dev validator + fixture updated; debug-overlay verified in scene
- [ ] Privacy notice / store declaration impact checked

### 14.2 Before a playtest round
- [ ] 3–5 questions with signals; screening criteria; n sized to question type
- [ ] Consent text (logging, recording default off, retention, deletion)
- [ ] Tester codes issued; build + environment tag verified; log export tested
- [ ] Observation sheet + post-session questions ready; silent-observer rule briefed

### 14.3 Before enabling remote collection
- [ ] §9.2 scorecard PASS; Blazium export proof on Android mobile-only (no desktop)
- [ ] Consent flow packet-tested (zero pre-consent traffic); withdraw/delete proven
- [ ] Privacy notice published + linked in-game/store; Data safety form matches
- [ ] Retention timers + small-cell suppression configured; dashboard access locked
- [ ] Spend cap / drop-on-limit set; Neonyne signup/spend approval recorded

### 14.4 Incident (wrong data collected / vendor breach / declaration mismatch)
- [ ] Kill switch on; stop collection first, investigate second
- [ ] Scope: what fields, which versions, how many installs, since when
- [ ] Delete affected data (ours + vendor, written confirmation)
- [ ] Correct privacy notice + store declarations; assess regulator/user
      notification duties with proper advice
- [ ] Post-mortem into registry/QA so the class of error cannot recur

## 15. Worked example — reading a Chapter 1 funnel `[hypothetical]`

Beta, build 0.9, 14-day window, consenters only (consent rate 62%, so treat as
engaged-player funnel, not all buyers): 1,000 chapter starters → 940 first
combat won (94%) → 880 sanctuary rested (88%) → 760 quest 2 complete (76%) →
512 boss attempt 1 (51%) → 430 boss defeated (43%) → 405 chapter complete
(41%). Largest step cliff: quest 2 → boss attempt (−33% step drop) while boss
attempt → defeated is −16%. Hypothesis order: navigation/comprehension gap
before the boss (check quit points + area-entered paths + playtest observation)
before boss difficulty. Median attempts-to-kill 3, p90 9, touch players p90 14
→ input-specific fairness issue, not global nerf. Decision: signposting fix +
touch dodge-window review, re-measure next build; do not touch boss HP yet.
*All numbers invented to show method; they are not targets.*

## 16. Risks & open decisions

| # | Item | Needed from |
|---|---|---|
| 1 | Confirm premium/no-ads/no-IAP/no-account assumption, or revise this file | Neonyne |
| 2 | Launch regions + legal entity → privacy review scope (EU representative question if targeting EU from outside `[Sourced]`) | Neonyne + adviser |
| 3 | Age rating target (dark fantasy) → children-privacy posture (§8.1) | Neonyne / design |
| 4 | Blazium 0.9.149: HTTPRequest, UUID, thermal/memory APIs, SDK compatibility — verify in-engine, Godot docs may drift | Engineering spike (G0) |
| 5 | Chapter 1 quest-stage registry IDs finalised so F2 steps are stable | Design (workflows 13/19/20) |
| 6 | Device-tier definitions for perf segmentation | Workflow 08 |
| 7 | Whether crash reporting ships at beta or launch; vendor vs Play-vitals-only | G2 decision |
| 8 | Own-endpoint vs vendor if remote collection approved; ops owner if own | G2 decision |

## 17. Sources

Game analytics & funnels
- GameAnalytics, "What events should you track first" — KPI-anchored taxonomy,
  progression start/fail/complete for funnels: https://www.gameanalytics.com/blog/what-events-should-you-track-first-game-analytics
- "Game Analytics: The Events Every Mobile Game Should Track" — ~20-event
  starter set, first-launch funnel, naming/tracking-plan rules: https://dev.to/aplusgamesstudio/game-analytics-the-events-every-mobile-game-should-track-3bkn
- Data-driven design skill (taxonomy, funnel/cohort, Goodhart/Simpson/
  survivorship traps): https://github.com/mikechy/dark-matter-marketplace/blob/HEAD/plugins/game-dev/skills/data-driven-design/SKILL.md
- GameAnalytics pricing (free tier, event/ID caps, PipelineIQ): https://www.gameanalytics.com/pricing

Godot implementation & vendors
- Tweakpanel, "Godot analytics" + GDPR guide (batching/queue/backoff,
  HTTPRequest limits, Godot SDK landscape, consent-by-default): https://tweakpanel.com/guides/godot-analytics and https://tweakpanel.com/guides/gdpr-game-analytics
- Godot docs, HTTPRequest (timeout default 0, 1–10 s guidance): https://docs.godotengine.org/en/4.4/classes/class_httprequest.html
- Sentry Godot/crash comparisons + free-tier reports: https://manalens.dev/blog/best-crash-reporting-tools-indie-games and http://blazium.games/blog/crash-reporting-godot-unreal-indies-compared
- PostHog free tier / self-host limits (secondary reports): https://www.opensourcedrop.com/tools/PostHog/posthog and https://shortlisted.tools/products/posthog

Privacy & platform rules
- ICO, PECR storage/access technologies: rules + exceptions (incl. UK
  statistical-purposes exception): https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guidance-on-the-use-of-storage-and-access-technologies/what-are-the-pecr-rules and https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guidance-on-the-use-of-storage-and-access-technologies/what-are-the-exceptions
- GDAD wiki, "Telemetry, Privacy and Consent" (lawful basis, device-access
  rule, children's code): https://gdad.wiki/wiki/production/telemetry-privacy-and-consent
- Google Play Data safety (collected vs shared, SDK responsibility):
  https://support.google.com/googleplay/answer/11416267?hl=en-IN&co=GENIE.Platform%3DAndroid
- Apple, User Privacy and Data Use (labels, manifests, ATT definition):
  https://developer.apple.com/app-store/user-privacy-and-data-use/
- COPPA persistent-identifier / internal-operations exception (secondary
  summary of 16 CFR 312): https://tapcub.com/glossary/coppa

Benchmarks & playtesting
- Steam story-game finish rates (median ~33%, RPG ~20%, selected sample):
  https://ragequit.gg/news/steam-players-finish-rates-study/
- Steam achievement completion context: https://gaugedb.com/insights/steam-achievement-completion
- Android vitals thresholds (1.09% crash / 0.47% ANR, 8% per model, 28-day):
  https://bugnet.io/blog/android-vitals-crash-rate-and-anr-thresholds-for-games
- Crash-free users vs sessions definitions: https://tapcub.com/blog/mobile-app-crash-analytics
- Playtest sample sizes by question type: https://www.gotestify.com/resources/how-many-playtesters-do-you-actually-need and https://gamedesign.gg/articles/playtesting-methods/

*Vendor prices/limits and platform rules change; re-verify at G2/G3. Legal
summaries are design guidance, not legal advice.*
