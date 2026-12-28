# 27 — QA + Playtest

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.


> **Project lock:** Eclipsia — story dark-fantasy **3D isometric** action RPG,
> Blazium **0.9.149** / GDScript, Android mobile-only (no desktop), Chapter 1 first,
> Elyra's flying crystal shards assemble into weapon forms. Open connected
> world, ordered main-quest chain, sanctuaries = respawn / save / fast travel.
> Free tools only. POCO X6 Pro is the current test phone, **not** minimum spec.
>
> **How to read labels:** `[Sourced]` = supported by a cited source in §16.
> `[Eclipsia canon/local]` = from Eclipsia canon, master directive, role 11,
> or sibling workflows — verify against current canon before citing as truth.
> `[Proposal]` = a starting threshold/protocol invented here to be
> validated or replaced by coordinator/Neonyne decision; it is **not** a web
> fact and **not** canon. Never quote a proposal number as a proven budget.
>
> **Authority:** this workflow does not change canon, gates, or status.
> Process authority is `game/docs/MASTER_AGENT_INSTRUCTIONS.md`;
> story/design truth is `gdd-canon.md`; roadmap/acceptance is handoff doc 06.
> Role definition: `roles/11-test-qc.md`. This file is the *how*; role 11 is
> the *who*. On conflict, master directive + canon win.
>
> **Standing rules that shape everything below** `[Eclipsia canon/local]`:
> makers never self-QC code/proof claims; no independent QC gate for art
> (maker checks + Neonyne identity/look verdict; QA still tests code that
> loads/places/animates art); internal real-Blazium-renderer capture is
> mandatory for visual work, screenshots go to Neonyne only when asked, never
> mock/PIL/concept substitutes; publish/send/spend, canon/identity,
> listening/device verdicts and resume-after-stop need explicit Neonyne go;
> Chapter 1 fully made and good before later chapters are built (Ch.2 in
> parallel only if waiting on art); tell Neonyne Chapter 1 is truly ready
> only on gate + playthrough + device proof, never on internal checks alone.

## Purpose

QA/playtest answers three different questions, and confusing them is the
root failure this workflow prevents:

1. **Does it work as specified?** (verification — automated tests, smoke,
   regression, against ticket + canon oracles)
2. **Does it work as a game?** (validation — can a fresh player understand,
   navigate, fight, follow the story, and want to continue?)
3. **Did it break anything that worked before?** (regression — including
   old saves, old quest flags, and previously fixed soft-locks)

Games are large, stateful, real-time, often non-deterministic, and judged
on feel as much as correctness; a regression can be a soft-lock, a collision
edge that launches the character out of the level, or a leak that crashes
after hours `[Sourced]`. Effective QA is therefore **layered**: cheap
automated checks run constantly and catch shallow bugs, expensive human
play and long soak tests catch the deep ones `[Sourced]`. No single layer
— green unit tests, a bot run, an agent playthrough, a desktop run —
proves the layers above it.

## When to use

- Every ticket/change (per-change cycle §4), every build (smoke §5),
  every milestone/gate (full pass §13), and before any "ready" claim.
- Designing a playtest round: what question, who plays, what is observed (§8).
- Any "it works / it's fun / it's ready / device is fine" claim: this file
  defines what evidence that sentence requires.
- Triaging bugs, deciding severity vs priority, closing fixes (§11).
- **Not** for: art-final promotion (no art-QC gate, above), canon/balance
  sign-off (QA supplies evidence, owners decide), publishing/APK approval
  (Neonyne gate), or inventing acceptance criteria that a ticket lacks —
  missing criteria = BLOCKED for that verdict, not guesswork
  `[Eclipsia canon/local]`.

## Tools

| Tool | Role | Label |
|---|---|---|
| Blazium **Autowork** (built-in) | Unit/integration/simulation tests in GDScript: assertions, signal watching, doubles/spies, parameterised tests, input simulation, headless CLI with clean exit code, JSON/JUnit output | `[Sourced]` |
| Headless CLI (`--headless`, `--check-only`, `--import`, `--quit-after`, `--fixed-fps`) | Parse/import/smoke gates without a window; unknown CLI args are silently ignored upstream, so verify flags actually took effect | `[Sourced]` |
| Autotest / smoke scene + scripted bot | Boot → new game → first fight → sanctuary → quest gate, with seeded RNG | `[Eclipsia canon/local]` |
| Real Blazium renderer capture | Visual/behavioural evidence at gameplay resolution, internal inspection | `[Eclipsia canon/local]` |
| Debug overlay + event log (dev builds) | Flags/quest state, cell residency, FPS/frame-time, enemy/telegraph counts, save state | `[Proposal]` |
| Blazium Debugger Monitors + Profiler | Draw calls, primitives, VRAM, frame/physics time (see workflow 08) | `[Eclipsia canon/local]` |
| Physical Android device(s) + desktop | Only trustworthy touch/thermal/frame-pacing proof; emulator = breadth, never device proof | `[Sourced]` |
| Screen + voice recording (with consent), note sheet | Playtest observation with timestamps | `[Sourced]` |
| Golden save fixtures | Every shipped schema version, legacy/corrupt saves, migration proof (workflow 20) | `[Eclipsia canon/local]` |

Do **not** add a second test framework (GUT/gdUnit4) beside Autowork, or
enable MCP/network editor services, without a coordinator decision plus
security review and explicit Neonyne go `[Eclipsia canon/local]`. GUT and
gdUnit4 are the widely used upstream Godot options `[Sourced]` — that is
context for reading their docs, not permission to install them here.
Verify every engine API/flag against the actual Blazium 0.9.149 build;
Godot documentation describes the upstream line and signatures can drift
`[Eclipsia canon/local]`. Export templates must be matching Blazium
templates, never Godot's `[Eclipsia canon/local]`.

---

## 1. The proof ladder — never skip a rung in reporting

Each rung is reported separately; no rung implies the next
`[Eclipsia canon/local]`:

```
import → parse/static → Autowork → autotest/smoke → scene/world checks
→ rendered capture inspection → agent playthrough → BUILT (export read-back)
→ DEVICE (named physical hardware) → Neonyne playtest / verdict gates
```

- **PASS** = ran on the identified tree/build and met the stated criterion.
- **FAIL** = ran and did not meet it.
- **NOT RUN** = did not run. Never upgraded by optimism, never counted as
  pass, never silently omitted from a digest.
- **BLOCKED** = cannot run; blocker + unblock condition named.

A `SCRIPT ERROR` in a log is a FAIL even if the exit code is 0
`[Eclipsia canon/local]`. Headless mode uses a dummy renderer/audio driver
upstream `[Sourced]`, so headless PASS proves logic, never pixels, audio,
touch, or frame pacing. Simulated input may not behave headlessly in
upstream frameworks `[Sourced]` — test input logic at the logic layer or
on a display/device, and say which.

**Tree identity:** every verdict names commit/hash or file-hash manifest,
engine version, platform/device, and exact commands. Proof on a tree other
agents are editing in parallel is point-in-time only; gate proof requires
a frozen-tree rerun `[Eclipsia canon/local]`. A verdict expires when the
tree changes — re-verify, don't inherit a PASS.

## 2. Test pyramid — cheapest layer that can catch the failure

Layered testing so most checks run headlessly in seconds: pure logic tests
(milliseconds), scene tests (seconds), human playtest for feel/balance/fun
(minutes) `[Sourced]`. Eclipsia mapping `[Eclipsia canon/local + proposal]`:

| Layer | Catches | Eclipsia examples |
|---|---|---|
| 1. Logic (no Nodes where possible) | Rules, maths, state machines | Damage/HP floors, shard-form state, cooldown/energy, quest-flag set/consume, save round-trip + migration, streaming decisions, telegraph timing maths |
| 2. Scene/integration (Autowork) | Wiring, signals, triggers | Scene loads, dialogue trigger gating, sanctuary respawn wiring, enemy spawn caps, UI binds to state |
| 3. Smoke / bot playthrough | Main path alive end-to-end | Boot → new game → move/interact → first fight → sanctuary resonance → quest gate opens |
| 4. Soak / simulation batches | Rare deadlocks, leaks, balance drift | Seeded combat/quest simulations, scene-transition leak slope, traversal stuck-geometry probes |
| 5. Rendered capture inspection | Visible behaviour | Iso occlusion, camera clipping, telegraph readability, label overlap, black voids |
| 6. Exploratory QA (charter-based) | Unknown unknowns | Soft-lock hunting, skipped/repeated triggers, death mid-quest |
| 7. Playtest (fresh humans) | Comprehension, feel, fun, difficulty | First-30-minutes, no-marker navigation, combat readability |
| 8. Device proof | Touch, thermals, pacing, suspend/resume | Named Android hardware, worst-case scene, long session |

If a rule is buried in a scene script so layer 1 cannot reach it, that is a
testability finding for the maker to refactor incrementally — never a
big-bang rewrite `[Eclipsia canon/local]`.

**Test-quality litmus** `[Eclipsia canon/local]`: would removing the core
logic turn the test red? Tests asserting private internals, sharing state
between tests, using unseeded randomness, or sleeping to wait for timing
are findings, not coverage. Flaky tests are defects: quarantine with a bug
or fix them; never rerun-until-green.

## 3. Risk first — what to test when time is short

Prioritise by risk × frequency × criticality × defect history
`[Sourced]`. For Eclipsia the standing risk order is
`[Eclipsia proposal, grounded in canon/local failure history]`:

1. **Progress loss / soft-lock** — quest flag never set/consumed, gate that
   never opens, dialogue that cannot exit, death/respawn loop, save
   corruption. (The meal-flag/west-open legacy-save soft-lock class is the
   canonical example `[Eclipsia canon/local]`.)
2. **Crash / ANR / hang** — especially on Android, during load/save/stream.
3. **Canon-identity violation in shipped behaviour** — solid weapon instead
   of assembling shards, wrong unlock order, corruption where canon forbids.
4. **Combat unreadability** — telegraphs too short/hidden, iso occlusion
   hiding Elyra or enemies, input dropped outside the buffer window.
5. **Performance collapse on target-tier device** — worst scene, thermal
   soak, streaming hitch.
6. **Comprehension failure** — fresh player cannot find the goal, misreads
   a system, quits in the first session.
7. Cosmetic/polish — real, recorded, never gate-blocking alone.

Write the risk map into the milestone test-plan note, including what is
deliberately **not** tested and why `[Eclipsia canon/local]`.

## 4. Per-change cycle

1. **Read the requirement first, the diff second.** Write expected results
   (the oracle) from ticket + canon before reading maker code/tests. This
   ordering is the independence mechanism `[Eclipsia canon/local]`.
2. **Classify risk** (§3) and assign layers (§2).
3. **Freeze or identify the tree** (§1).
4. **Deterministic gates first:** import → parse → Autowork → autotest/
   smoke → world checks. Count tests/asserts/failures/orphans; scan logs.
5. **Adversarial pass:** boundary values, legacy saves, skipped/repeated
   triggers, death/respawn mid-quest, form-switch mid-skill, ultimate at
   low HP, dialogue re-entry, pause/suspend mid-anything. Seek
   counterexamples, not confirmation `[Eclipsia canon/local]`.
6. **Check the tests themselves** (litmus, §2).
7. **Visual evidence** if the change is visible: real-renderer capture,
   before/after, inspected — internal only unless Neonyne asks.
8. **Verdict per check + bugs + regression pins.** Maker fixes; QA
   re-verifies fix *and neighbours* on the new tree. QA never patches the
   code and then passes its own patch.

### Per-change checklist

- [ ] Oracle written from ticket/canon before reading maker tests
- [ ] Tree identity recorded; moving-tree caveat stated if any
- [ ] Import / parse / static: PASS/FAIL/NOT RUN + command
- [ ] Autowork: tests/asserts/failures/orphans counted, log scanned
- [ ] Autotest/smoke + world checks as applicable, counted
- [ ] Adversarial cases tried (list them; "none" is a finding)
- [ ] Maker tests meaningful (litmus, no shared state, seeded RNG)
- [ ] Save/load + legacy-save path if flags/format touched
- [ ] Canon oracles checked (§6)
- [ ] Rendered capture inspected if visible change (real renderer)
- [ ] Perf-sensitive? → budget check vs workflow 08 requested/reported
- [ ] Docs-vs-behaviour mismatches filed to DOCS/CONTINUITY
- [ ] Verdict per check; NOT RUN/BLOCKED named with unblock condition
- [ ] Art: **no art-QC gate applied** (maker checks + Neonyne look verdict)

## 5. Smoke, sanity, regression — cadence

Smoke = minimal "is the build alive" set; if it fails there is no point
testing deeper. Sanity = narrow check after a focused fix. Regression =
old behaviour still works after changes; large, so automate first
`[Sourced]`. Typical order: smoke → sanity of the new feature → regression
before release `[Sourced]`. Suite tiers by cost — smoke on every deploy,
sanity on every change, broad regression nightly, full before release —
are standard practice `[Sourced]`; exact minute budgets below are
`[Proposal]` to tune once suite runtimes are measured:

| Suite | When | Contents `[Proposal]` |
|---|---|---|
| Smoke (~5 min) | Every build | Launches, new game reaches gameplay, move/interact/combat core, save+load, pause/resume, no `SCRIPT ERROR` |
| Core regression (~30 min) | Daily / per integration | Smoke + Chapter 1 main path bot, all menus, sanctuary loop, dialogue sample, audio present, key-area captures |
| Full regression (hours) | Weekly / per milestone/gate | Core + full chapter playthrough, all forms/skills, save-fixture corpus, device matrix, soak, accessibility pass |

Every escaped bug becomes a regression test **before** the fix is called
done; retesting checks the exact defect, regression checks nearby
behaviour the change might have broken `[Sourced]`. Tag tests
(`smoke`/`regression`/`critical` or Autowork equivalent) so selection is
risk-based, not memory-based `[Sourced]`.

### Smoke checklist (build not ready for deeper QA if any FAIL)

- [ ] Clean import + boot to title, no script errors in log
- [ ] New game → gameplay control within expected time; Elyra moves,
      camera follows, no clipping through first-area geometry
- [ ] Interact prompt fires; one dialogue opens, advances, exits cleanly
- [ ] First fight: attack, dash, take damage, enemy dies, loot/flag result
- [ ] Sanctuary: activate, die or fast-travel, respawn at sanctuary
- [ ] Save → quit → load → same place/flags/forms; autosave slot intact
- [ ] Pause/resume; settings open/close; quit to title and back in
- [ ] Build identity read back (version, package id, hash) matches tree


## 6. Eclipsia canon oracles — pin these in tests

Oracles are expected results derived from canon, not from the maker's
implementation `[Eclipsia canon/local]`. Verify each against current
`gdd-canon.md` before pinning; canon can be revised by writers/continuity
within the dark-fantasy vision, recorded in canon/docs.

- [ ] **Shard identity (§32 law):** weapons are Elyra's flying white shards
      visibly assembling into forms — never a solid/conventional weapon,
      no hilt; freeze-frame test: shards remain countable mid-assembly.
      (Shard count 12 is implementation truth with a Neonyne canon gate
      open — test behaviour, do not cite §32 for the number.)
- [ ] **Forms:** Dual Blades / Sword / Scythe first; each form 3 skills +
      ultimate; ultimate enhances the form and damages Elyra herself,
      **never below 1 HP**; form-switch mid-skill, mid-dash, mid-ultimate
      cannot strand shards or duplicate/lose them.
- [ ] **Unlock order:** Ch.1 Dawnbrand (sanctuary/relic resonance, locked
      before it), Ch.2 Cinder Halo, Ch.4 Umbral Lance, Ch.8 Eclipse
      Requiem — later unlocks unreachable early via sequence break, save
      edit aside; earlier unlocks never revoked by later chapters.
- [ ] **Telegraphs/encounter caps:** telegraph floor **0.45 s**; ≤6 enemies
      active, ≤3 simultaneous telegraphs; caps hold under streaming
      spawn-in, respawn, and fast-travel arrival.
- [ ] **Input:** 200 ms input buffer — inputs inside the window execute,
      outside it do not queue forever; dash + soft auto-aim behave on
      touch and desktop input alike.
- [ ] **Sanctuaries:** death returns to last sanctuary; fast travel
      sanctuary-to-sanctuary, discovered only; arrival only into fully
      loaded, collision-ready space (workflow 20).
- [ ] **Progression:** ordered main-quest chain inside free traversal;
      diegetic soft gating (danger/terrain/story), no invisible-wall
      gating; regional-band scaling does not make Chapter 1 areas
      impossible on return or trivial on first entry beyond design intent.
- [ ] **Story flags:** choices/flags set once, consumed correctly,
      idempotent rewards (crash/reload cannot double-grant or lose);
      dialogue re-entry, skipped dialogue, and death mid-dialogue leave
      quest state legal.
- [ ] **World law examples:** corruption never in Briarford plaza;
      white crystal is Elyra/sanctuary only — verify current canon list
      per area before testing placement.

## 7. Functional test areas — checklists

### 7.1 Combat (Elyra shard forms)

- [ ] Every form × skill × ultimate: cast, hit, whiff, interrupted,
      cancelled by dash/death/pause; cooldown + energy costs exact
- [ ] Shard assembly readable at gameplay camera distance, on bright and
      dark ground, amid VFX; Elyra never hidden by her own effects
- [ ] Hit feedback: damage numbers/feedback, enemy reaction, hit-stop/
      shake if designed — present, not excessive, consistent per form
- [ ] Enemy telegraphs visible in iso view (not occluded by walls/props/
      tall enemies), ≥0.45 s, distinct per attack, colour not sole channel
- [ ] Soft auto-aim: correct target among mixed enemies, no snap to
      behind-wall/unreachable target, manual direction respected
- [ ] Mixed-enemy encounters by place/story; aggro, leash, reset on death/
      fast travel; enemies cannot be kited into sanctuary safe space
      unless designed
- [ ] Boss/elite (when in chapter scope): phase transitions, arena bounds,
      death/retry loop, reward idempotence, no soft-lock on phase skip
- [ ] Balance probes (§9): time-to-kill, damage taken, deaths per encounter
      recorded per form/level — data for design, not QA sign-off

### 7.2 Story, quests, dialogue

- [ ] Chapter main path completable in order, fresh save, no debug tools
- [ ] Every quest: locked → available → active → completed/failed legal
      transitions; objective counters exact; marker (if enabled) points at
      the real objective; marker toggle off still completable by world cues
- [ ] Dialogue: every sequence reachable, exits cleanly, re-entry safe,
      choices record flags, text fits UI at min/max text scale, no
      placeholder/lorem/ID strings shown to player
- [ ] Sequence breaks: arrive early, leave mid-quest, do side content
      first, die at each stage — quest graph still resolves or gates
      diegetically; no branch dead-ends (walk the full flag graph for
      chapter scope `[Sourced pattern: progression validation]`)
- [ ] NPC schedules/positions after fast travel, death, chapter beats;
      prompt gating context correct (no talk prompt through walls/in combat
      unless designed)
- [ ] Lore/continuity spot-check vs canon (names, who knows what when —
      e.g. identity reveals only at canon points); mismatches filed as
      docs/canon defects, QA does not silently rewrite story

### 7.3 World, iso camera, traversal (3D isometric specifics)

- [ ] Camera follows Elyra everywhere; no clipping into walls/terrain,
      no black voids, no view of unloaded/unfinished space at map edges
- [ ] Occlusion: Elyra, enemies, telegraphs, interactables never fully
      hidden behind buildings/trees/cliffs — fade/cutaway/outline solution
      works from every approach angle `[Eclipsia proposal: test matrix =
      each tall prop type × 4 approach directions]`
- [ ] Collision: no clipping through props/walls, no stuck geometry
      (doorframes, stairs, ledges, bridge rails), no falling through
      streamed collision, slopes/stairs traversable both directions
- [ ] Navigation: enemies/NPCs path around obstacles, do not stack/clip,
      do not path through closed gates; navmesh matches final geometry
- [ ] Ground readability: materials/transitions distinct, paths readable,
      no checker/grid artefacts, props contact-grounded (no floating/
      sunk), decoration never blocks intended routes
- [ ] Streaming: boundary crossing without hitch/pop-in in view,
      deterministic return (same scatter/state), fast travel + death
      arrival safe, memory returns toward baseline after unload cycles
- [ ] Landmarks/navigation: no-marker playtest can find sanctuary, town,
      next goal by composition/landmarks (§8); wrong turns recoverable

### 7.4 Save, load, suspend (with workflow 20)

- [ ] Save/load round-trip: position, flags, quests, forms/skills,
      inventory/currency, discovered sanctuaries, world deltas exact
- [ ] Golden fixtures: every shipped schema version loads, migrates,
      validates invariants, re-saves; newer-schema save refused cleanly
      and never overwritten by autosave
- [ ] Corruption: truncated, bit-flipped, wrong-magic, oversized save →
      recover from backup or refuse with clear message; never wipe other
      slots, never soft-lock on title screen
- [ ] Interrupt during save/load/streaming (kill app, battery, suspend):
      last good save survives; no half-old/half-new state
- [ ] Low storage: save fails safely with actionable message `[Sourced]`
- [ ] Android lifecycle: background, incoming call, screen lock, split-
      screen/resize, controller disconnect — session state preserved,
      audio/input recover `[Sourced]`
- [ ] Settings separate from saves: deleting a slot never resets controls/
      audio/display; remaps persist across update

### 7.5 UI, touch, input, accessibility

Accessibility is a design discipline, not a post-launch checklist
`[Sourced]`. Baseline references: Game Accessibility Guidelines and Xbox
Accessibility Guidelines (best-practice prompts, not legal compliance)
`[Sourced]`. QA tests what is implemented; missing features are findings
for design, labelled by tier, not silent passes.

- [ ] Touch: virtual controls reachable, no dead zones, multi-touch
      (move + dash + skill) simultaneous, UI targets large enough,
      safe areas/notch respected, left-handed layout if offered
- [ ] [Superseded — mobile-only Android, no desktop target] Desktop keyboard/mouse + controller playthrough checklist is historical only `[Sourced]`
- [ ] Hold vs toggle alternatives for sustained inputs; input buffer and
      remaps survive restart `[Sourced]`
- [ ] Text: scalable, readable at gameplay distance on phone, contrast
      ≥4.5:1 normal text / 3:1 large UI as a floor `[Sourced]`, dialogue
      + HUD + objective text all scale, not dialogue only
- [ ] Colour never sole channel: telegraphs, enemy states, quest markers,
      shard-form identity also differ by shape/icon/pattern/position
      `[Sourced]`
- [ ] Subtitles/captions: dialogue text is core (text-dialogue game);
      speaker identified, lines fit, background/opacity option if
      implemented, significant non-speech cues have visual equivalents
      `[Sourced]`
- [ ] Photosensitivity/motion: no flashing >3 Hz, screen-shake/flash
      reduction option if implemented, genuine pause (timers/enemies/
      cutscenes actually stop) `[Sourced]`
- [ ] Difficulty/assist options if designed: each selectable, persistent,
      actually changes the stated parameters, changeable mid-chapter
- [ ] Localisation readiness (if/when in scope): no hard-coded strings in
      UI, text expansion fits, RTL/BiDi shaping checked in engine,
      numbers/dates formatted — `[Proposal]` until a language
      list is decided; do not claim localisation PASS before that

### 7.6 Audio (evidence for listening gate, not the verdict)

- [ ] Every designed cue present: combat, telegraph warning, UI, dialogue
      blips if any, ambience, music transitions; no missing/looping-stuck/
      doubled streams after pause/fast travel/death
- [ ] Mix: dialogue/combat cues audible over music on phone speaker and
      headphones; volume sliders work and persist; mute actually mutes
- [ ] Audio-only information has visual equivalent (§7.5); visual-only
      warnings have audio equivalent where designed
- [ ] Device switching (Bluetooth/USB unplug) recovers without crash
      `[Sourced]`
- [ ] Listening verdict itself = Neonyne gate; QA records build/device/
      route so the verdict is reproducible `[Eclipsia canon/local]`

## 8. Playtesting — validation, not bug hunting

Playtesting answers what automation cannot: is the tutorial understood,
is difficulty fair, is the core loop enjoyable, can players find the exit
`[Sourced]`. Kinds, by question `[Sourced]`:

| Type | Question | Who | When |
|---|---|---|---|
| Usability/UX | Controls/UI understood without help? | Fresh players like the audience | Early + continuously |
| Design/fun | Core loop engaging, pacing right? | Target-audience players | Throughout |
| Balance | Difficulty/economy/power tuned? | Mixed skill levels | Mid–late |
| Functional QA | Does it work, where are defects? | Testers/agents | Continuously (§7) |

### 8.1 Protocol `[Sourced]`

- **One question per round**, written at the top of the note sheet, turned
  into one task ("play until you reach the first sanctuary"). A playtest
  without a question produces a pile of opinions.
- **Recruit representative players** — people like future players, not
  friends/team who already know the game. Fresh install, fresh save,
  tutorial on, no debug overlays.
- **Think-aloud observation without assistance** is the standard method:
  representative users, representative tasks, facilitator shuts up and
  lets the user talk; prompt only to keep them talking ("what are you
  looking at / expecting?"), never to explain. Every explanation hides a
  problem players will have at home alone.
- **Watch behaviour, not predictions:** what players do outweighs what
  they say they do or will do; ask open questions only afterwards.
- **Session shape** `[Sourced, exact minutes are proposal]`: ~45–60 min
  total, most of it play; brief + consent to record, silent timestamped
  notes (hesitation, death, misread, smile, quit point, exact words),
  short debrief. One host; observers muted/elsewhere.
- **Stuck rule:** note it first; only then smallest possible nudge to move
  on, and record that help was given — that moment is a finding.
- **Rounds, not one big study:** ~5 testers per round find most usability
  problems in Nielsen's model (~85%), but a single group of five can miss
  a lot (Faulkner caveat: as low as ~55%); run several small rounds,
  fixing between them, with new people each round `[Sourced]`.
- **Separate data from interpretation:** notes record what the player did
  (data) vs what they said/meant (interpretation) in different columns.

### 8.2 Eclipsia playtest rounds `[Proposal]`

| Round | Question | Task / stop point | Watch for |
|---|---|---|---|
| FTUE | Can a fresh player move, fight, understand shards? | Start → first fight won | Time to first action, control confusion, shard-form comprehension |
| Chapter 1 story | Does the opening land, is the goal clear? | Start → first sanctuary + meal/quest gate beat (verify current canon beats) | Dialogue skip/read, goal recall in debrief, where they think they are going |
| Navigation | Can they navigate without markers? | Markers off: town → sanctuary → quest objective | Landmark use, wrong turns, map opening frequency |
| Combat feel | Are telegraphs/forms readable and fair? | Scripted encounter set, each form | Deaths per encounter, dash/buffer use, form switching, "unfair" moments with timestamps |
| Session length | Where do they stop, and why? | Free play, no stop point | Drop-off point, fatigue, save/quit comprehension |
| Device/touch | Does it work in real hands on phone? | Chapter 1 path on named Android device | Thumb reach, occlusion by fingers, heat, interruptions |

Agent playthroughs and Neonyne playtests are **not** substitutes for fresh-
player rounds, and fresh-player rounds do not replace Neonyne's identity/
device/listening verdict gates `[Eclipsia canon/local]`. Until external
testers exist, label every playtest result with exactly who played —
"agent", "Neonyne", or "fresh player" — and never relabel one as another.

### 8.3 Playtest metrics (even qualitative rounds)

Instrument where cheap; the same events later become telemetry
`[Sourced]`: time to first action, time per objective (spikes =
confusion), failure/retry counts per encounter (spikes = difficulty),
drop-off point (strongest retention signal), path taken vs intended route.
Record build/tree, device, input method, prior genre experience, and
whether help was given, or the numbers are not comparable between rounds
`[Proposal]`.

### 8.4 Playtest session checklist

- [ ] Round question + task + stop point written before recruiting
- [ ] Tester profile recorded (fresh/returning, genre experience, device)
- [ ] Fresh install/save, correct build identity, recording + consent
- [ ] Opening script read verbatim (testing the game, not you; think
      aloud; help withheld at first; can stop anytime)
- [ ] Timestamped notes: behaviour column separate from quotes column
- [ ] Help/nudges logged as findings, not hidden
- [ ] Debrief after play only: goal recall, hardest/confusing moment,
      what they think shards/forms do, would they continue and why
- [ ] Findings triaged within the cycle: fix, retest next round with new
      players, or explicitly accept with owner + reason
- [ ] No finding closed on opinion alone — retest behaviour after fix

## 9. Balance, soak, and simulation testing

- **Seeded simulation batches:** headless fixed-step combat/quest
  simulations can run many seeded episodes quickly and catch rare
  deadlocks/soft-locks and win-rate drift that real-time playtests miss;
  they cannot detect shader/visual/VRAM problems, so they complement —
  never replace — engine runs and captures `[Sourced]`.
  `[Proposal]` starting invariants per episode: quest state
  always legal, progression key/flag always reachable, active turn/
  encounter always advances or ends, Elyra HP never below 1 from ultimate
  self-damage, enemy/telegraph caps never exceeded. Report seed of every
  failure so it reproduces exactly.
- **Balance data, not vibes:** per encounter/form/level record TTK, damage
  dealt/taken, deaths, skill/ultimate usage, resource economy in/out.
  A balance change in the early game ripples through later encounters
  where the player has fewer resources/upgrades `[Sourced]` — regression-
  sweep representative encounters after every tuning change, not just the
  tuned one.
- **Soak/endurance:** extended session long enough to expose memory
  growth, overheating, accumulating timers, input degradation, save bloat
  `[Sourced]`; repeated scene/stream transitions with memory/orphan-node
  slope checked across cycles, not a single snapshot `[Sourced pattern]`.
  `[Proposal]` gate soak: ≥30 min continuous Chapter 1 traversal
  + combat on device, plus ≥20 sanctuary fast-travel/death-respawn cycles
  headless/desktop, leak slope flat within noise.
- **Determinism/replay:** seeded RNG everywhere in tests; a recorded
  input/seed replay that diverges is a bug report with a repro attached.


## 10. Performance + device QA (with workflow 08)

Performance budgets are owned by PERFORMANCE/RELEASE; QA tests against
them and reports breaches `[Eclipsia canon/local]`. Principles:

- **Measure frame time, not only FPS:** averages hide spikes; record
  frame-pacing distribution (p50/p95/p99), longest stalls, and what caused
  them (streaming, shader compile, GC/allocation, save) `[Sourced]`.
  Reference arithmetic: 60 FPS = 16.7 ms/frame, 120 FPS = 8.3 ms
  `[Sourced]`; Eclipsia baseline cap and 120 FPS stretch rules live in
  workflow 08 — QA does not invent a new target here.
- **Worst case, sustained:** profile scenes with max enemies, particles,
  physics, NPCs, streaming, simultaneous audio, active save `[Sourced]`;
  a 30-second benchmark misses thermal throttling that a 10–30 minute
  session exposes `[Sourced]`. Record build, settings, battery state,
  device temperature, background apps — compare like with like.
- **Device matrix:** physical hardware at minimum supported spec and
  representative high-end, across OS versions, CPU/GPU/RAM tiers, display
  resolution/aspect/refresh, input and audio routes `[Sourced]`.
  Emulators give breadth but cannot replace real-device thermal, suspend/
  resume, controller, sensor, audio-routing, or storage checks
  `[Sourced]`. `[Proposal]` minimum matrix until min-spec is
  decided: current POCO X6 Pro + one lower-tier/older Android + one
  desktop (integrated GPU if available); every result names its device,
  and "Android PASS" without a device name is NOT RUN.
- **Stability thresholds are product decisions:** no universal frame-rate
  floor, crash-free percentage, or bug count makes every indie game safe
  to release; write thresholds down before the final decision so they are
  not moved to excuse a late defect `[Sourced]`. Platform context only:
  Android vitals bad-behaviour thresholds (user-perceived crash/ANR rates)
  affect Play visibility `[Sourced]` — relevant if/when Play distribution
  is decided, not a Chapter 1 gate by itself.
- **Whole-session checks:** cold start, menu→game, first VFX use, shop/
  inventory open, scene transition, resume after call/lock — stutters
  live outside the main level too `[Sourced]`.
- **Battery/thermal honesty:** a game that holds target FPS only while
  heating rapidly is not stable; record drain + thermal behaviour over
  the soak (§9) `[Sourced]`.

### Device checklist

- [ ] Named device, OS, build hash, settings, renderer recorded
- [ ] Install fresh + update over previous build; saves survive update
- [ ] Cold/warm start times; first-input responsiveness
- [ ] Worst-case Chapter 1 scene: frame-time distribution, not avg FPS
- [ ] ≥30 min soak: thermals, battery drain, memory trend, input feel
- [ ] Touch full path (mobile-only; controller/keyboard desktop path superseded)
- [ ] Suspend/resume, call, lock, low-battery, low-storage behaviour
- [ ] Aspect ratios/safe areas; text/UI readable at arm's length
- [ ] Result labelled DEVICE only if physical hardware; else NOT RUN

## 11. Bugs — report, severity, lifecycle

Severity = impact; priority = urgency. They do not always match, and
conflating them corrupts triage `[Sourced]`. One defect per report,
minimal repro steps, expected vs actual, environment/build, evidence
`[Sourced]`.

```
Title: [system] specific failure in one line
Severity: blocker / major / minor / cosmetic   Priority: now / gate / later
Build/tree: commit or hash, engine 0.9.149, platform/device
Starting state: save/flags/quest stage/forms (attach fixture if possible)
Steps to reproduce: numbered, minimal
Expected (cite ticket/canon): …   Actual: …
Frequency: always / x of y attempts / seed if simulated
Evidence: log excerpt, capture path, recording timestamp, test that should pin it
Regression? last known good tree/check if known
```

| Severity | Definition `[Eclipsia canon/local]` | Examples |
|---|---|---|
| Blocker | Crash, soft-lock, save corruption/loss, gate path impassable, canon-identity violation in shipped behaviour | Meal-flag class soft-lock; ultimate kills Elyra below 1 HP |
| Major | Quest/combat system wrong, progression order broken, device-only failure on target tier, perf budget blown in representative scene | Dawnbrand usable before resonance; telegraph <0.45 s |
| Minor | Wrong feedback/text, edge-case visual defect, non-gating flag error | Wrong objective text after completion |
| Cosmetic | Polish; never blocks a gate alone, never hidden either | 1px UI misalignment |

Lifecycle: report → triage (severity × priority, owner) → maker fix +
regression test → QA verifies fix and neighbours → close with evidence;
reopened bugs keep history `[Eclipsia canon/local + sourced]`. A fix
without a regression pin for a blocker/major is not done. "Cannot
reproduce" requires the attempts/seeds tried to be recorded, and the bug
stays open or is explicitly accepted — never silently closed
`[Proposal]`.

## 12. Exploratory testing charters

Exploratory testing = learning, test design, and execution at once, in a
time-boxed session with a charter (goal) and session notes (tried /
observed / still to investigate) `[Sourced]`. It finds unknown unknowns
that scripted cases cannot. `[Proposal]` charter bank — rotate
per cycle, 45–90 min each:

- "Break Chapter 1 progression": sequence-break, skip triggers, leave
  mid-dialogue/quest, die at every beat — hunt soft-locks.
- "Break Elyra": form-switch/ultimate/dash/pause/death in every
  combination and order — hunt stranded shards, HP-floor violations.
- "Break the world": climb, wedge, clip, kite enemies across cells,
  fast-travel under attack — hunt stuck geometry and streaming holes.
- "Break the save": kill during save/load, corrupt copies, load legacy
  fixtures, fill storage — hunt data loss.
- "Break the phone session": calls, lock, rotation/resize, Bluetooth
  audio, low battery/storage mid-combat — hunt lifecycle failures.
- "Play it wrong": ignore tutorial, never use a form, run past every
  fight, read nothing — hunt comprehension and gating failures.

Charter output is findings + new scripted/regression cases for anything
found, not a vibe summary.

## 13. Gates — PASS / FAIL / NOT RUN / BLOCKED

Gate verdicts count items (pass/fail/blocked/not-run); a single NOT RUN on
a required item downgrades the gate — it is never rounded up
`[Eclipsia canon/local]`. Entry criteria: identified/frozen tree, smoke
PASS, test data/fixtures ready. Exit criteria are written before the run
`[Sourced pattern]`.

| Gate | PASS requires | FAIL examples | NOT RUN / BLOCKED handling |
|---|---|---|---|
| Import/parse | Clean Blazium 0.9.149 headless import, no script errors | Parse error, missing resource | No downstream PASS claims |
| Autowork suite | All tests/asserts pass on identified tree, orphans accounted, log clean | Any failing assert, `SCRIPT ERROR` | Moving-tree counts labelled point-in-time |
| Smoke/autotest | §5 smoke checklist end-to-end | Boot/quest-gate/save failure | Build not ready for deeper QA |
| Independent code review | Reviewer ≠ maker; findings addressed | Shared-assumption tests, unpinned regression risk | Maker self-review = NOT RUN |
| Rendered visual (behaviour) | Real-renderer capture inspected at gameplay res | Occluded Elyra/telegraphs, clipping, black voids | Headless-only = NOT RUN; captures to Neonyne only on ask |
| Agent playthrough | Chapter path completable, no soft-lock, flags proven | Any §7.2 progression failure | Agent play ≠ fresh-player or Neonyne verdict |
| Fresh-player playtest | Round question answered with observed behaviour (§8) | Goal/comprehension failure pattern | No external testers yet = NOT RUN, named as such |
| BUILT | Export from current tree + read-back (package id, version, size/hash) | Stale APK predating tree | Stale build = NOT RUN however good it looks |
| DEVICE | Named physical device, §10 checklist recorded | Touch dead zones, thermal collapse, lifecycle loss | Desktop/emulator never relabelled as device |
| Soak/simulation | §9 invariants hold, leak slope flat, seeds recorded | Deadlock/soft-lock seed, memory growth | Short run ≠ soak PASS |
| Gate 1A / chapter gate | Every required item PASS, counted, frozen tree | Any required FAIL | Any required NOT RUN/BLOCKED ⇒ gate not passed |
| Chapter 1 truly ready | Chapter gate + playthrough + device proof + Neonyne gates | — | Never claimed on internal checks alone |
| Art promotion | **No QA gate** — maker checks pass | n/a (Neonyne look verdict may reject) | QA must not invent an art gate |
| Publish/send/APK | Explicit Neonyne approval for that exact action | — | QA evidence never substitutes for approval |

**Reporting format** `[Eclipsia canon/local]`: Gate 1A and Chapter 1
progress, then Done / Proof (PASS/FAIL/NOT RUN per rung) / Visual /
Review / Blocked / Next. One digest, no per-agent spam. Every percentage
must be a counted checklist fraction with its denominator, or omitted.

## 14. Telemetry + privacy (only when decided)

Pre-launch testing reaches few players; telemetry scales playtest metrics
to consenting live sessions and is only useful when it drives action
(drop-off cliff → pacing fix, outlier form win-rate → balance check,
crash spike on one device → hotfix) `[Sourced]`. For Eclipsia this is
`[Eclipsia proposal / undecided]`: no analytics, accounts, cloud saves, or
crash-reporting service is assumed. If ever adopted it needs a Neonyne
decision, consent, data minimisation (no identifiable player data for
performance work `[Sourced]`), and free-tools compliance. Until then,
local dev-build event logs + playtest metrics (§8.3) are the whole system,
and QA must not add network reporting as a side effect of testing.

## 15. Anti-patterns

- **Self-QC:** maker passes own code/tests/report; "independent" review
  that only re-reads the maker's summary.
- **Green-suite worship:** tests pass but assert internals; removing the
  feature would still pass.
- **Rung-skipping:** import PASS reported as "game works"; desktop as
  Android; emulator as device; stale APK as BUILT; agent play as Neonyne
  or fresh-player playtest; simulation soak as visual/device proof.
- **Moving-tree proof / inherited PASS:** gate claims from a tree edited
  mid-run, or counts copied from an old digest.
- **Silent NOT RUN:** omitting unrun checks so the remainder looks complete.
- **Fixing while testing:** QA patches, then passes its own patch.
- **Art-gate creep:** re-imposing independent art QC after Neonyne removed
  it — or refusing to test art-loading/placement code because "art has
  no QC".
- **Flaky tolerance:** rerun-until-green, unseeded RNG, sleep timing.
- **Checklist theatre:** testing the feature list instead of the risk; no
  adversarial, legacy-save, or lifecycle cases.
- **Playtest theatre:** leading the tester, explaining systems mid-session,
  asking opinions instead of watching behaviour, one round of friends
  reported as validation, findings closed without retest.
- **Average-FPS proof:** peak/average FPS screenshot instead of frame-time
  distribution over a sustained worst-case session.
- **Second-framework / tool sprawl:** GUT/gdUnit4 beside Autowork, MCP
  editor services, paid QA/analytics tools — without decision + review.
- **Threshold drift:** moving a gate threshold after seeing a failure to
  make it pass, instead of recording FAIL and deciding openly.

## 16. Sources

Local authority (read before acting; these win on conflict):
`game/docs/MASTER_AGENT_INSTRUCTIONS.md` (process,
gates, no-art-QC ruling); `story/gdd-canon.md`
(story/design, §32 shard law); handoff `docs/06_ROADMAP_AND_ACCEPTANCE.md`
(gate counting); `workflows/roles/11-test-qc.md` (role, proof ladder);
sibling workflows 07 combat, 08 mobile performance, 16 UI/UX, 20
save/streaming, 21 open world.

Web (accessed 2026-12-27; reference only, Eclipsia rules win on conflict):

- Blazium Autowork (built-in framework, assertions/signals/doubles,
  headless CLI, JSON/JUnit): https://docs.blazium.app/classes/class_autowork.html ·
  https://docs.blazium.app/classes/class_autoworktest.html ·
  https://blazium.app/news/autowork-testing-framework-module/
- Godot upstream CLI/headless (flags, dummy drivers, silent unknown args,
  export): https://docs.godotengine.org/en/latest/tutorials/editor/command_line_tutorial.html
- Godot testing layers, GUT/gdUnit4 context, headless input caveat:
  https://www.riverx.app/skills/affaan-m/ecc/godot-testing
- Layered game QA, playtest kinds/metrics, telemetry, soak thinking:
  https://andrewaltimit.github.io/Documentation/docs/gamedev/testing-qa.html
- Playtest protocol (think-aloud, one question, stuck rule, 5-user rounds
  + Faulkner caveat): https://flockbay.com/blog/how-to-playtest-a-game/ ·
  https://manalens.dev/blog/how-to-playtest-a-game ·
  https://egmatic.com/blog/how-to-run-a-playtest
- Smoke/sanity/regression, severity vs priority, exploratory charters,
  regression-after-fix: https://onlylearning.app/courses/testing/test-manual-qa-bug-reports ·
  https://papertocode.dev/roadmap/qa/test-design ·
  https://github.com/SCSVEL/useful-claude-skills/blob/main/skills/02-qa-manual-istqb/SKILL.md
- Indie release QA, device matrix, worst-case + long-session measurement,
  no universal ship threshold: https://macmyths.com/indie-game-qa-checklist-what-to-test-before-release/
- Frame pacing, frame-time distribution, thermal/battery session checks:
  https://nextfictiongames.com/news/android-unity-frame-pacing-player-first-checklist ·
  https://gametc.org/mobile-and-cloud-qa-latency-battery-thermal-profiling.html
- Android vitals stability context: https://developer.android.com/distribute/aep/aep-req-stability
- Accessibility (Game Accessibility Guidelines / Xbox Accessibility
  Guidelines framing, colour-not-sole-channel, subtitles, remapping,
  contrast floors): https://blog.jiteshprakash.com.np/blog/accessibility-in-game-design/ ·
  https://appscale.blog/en/blog/game-accessibility-subtitles-colourblind-remapping-one-handed-2026 ·
  https://datafield.dev/video-game-design/appendices/appendix-i-accessibility-checklist.html
- Headless simulation/soak pattern and its limits (logic soak ≠ visual/
  device proof): https://gamecrew.ai/techniques/godot/headless-balance-soak-and-leak-autopilot
- Combat/progression QA matrix and early-balance ripple (reference game
  analysis, not Eclipsia canon): https://dravionyxstudios.com/lies-of-p/

> Source-quality note `[Proposal]`: Blazium/Godot/Android docs are
> primary; playtest method traces to Nielsen Norman Group research via the
> cited summaries; several QA checklists are practitioner/skill documents,
> used for structure and cross-checked against each other, not as sole
> authority for any number. Every numeric threshold not in canon is
> labelled `[Proposal]` above and must be validated on the real
> build/device before it becomes a gate.
