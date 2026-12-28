# 72 — Weather + Day/Night as a Gameplay System (conditional)

> **Current direction (2026-12-28 lock — wins over older text below):**
> HD-2D detailed 2D cast in an isometric 3D town; Elyra/NPC gameplay
> sprite 256×384, 8 directions guaranteed / 16 stretch; ortho ~9 m,
> 128 px/m town; mobile-only Android; Blazium 0.9.149 + GDScript;
> 12 white crystal shards = separate 2D sprites (not MeshInstance3D).
> Pixel Snapper BANNED; Unfaker allowed (Track B only, 120). QC:
> independent code QC; no independent art-QC gate — Neonyne's look
> verdict decides art. Draw tiers are single-source in
> [BOUNDARIES.md](BOUNDARIES.md) (design ≤120 / target ≤150 /
> ship-block >300) — point there, do not restate as new numbers.
> Renderer: verify-current before quoting (project.godot read
> `gl_compatibility` on 2026-12-28; BOUNDARIES names Mobile primary).
> Local tools only: Blazium + Blender + Git LFS (machine-local
> `~/workspace/tools/blazium|blender`); other tools named below are
> NOT INSTALLED unless a dated record proves otherwise.
> **Owner/precedence:** latest Neonyne direction > canon
> (`../story/gdd-canon.md`) > BOUNDARIES owner Playbook > this file.
> Topics own rules/numbers; roles own RACI/handoffs. Older numbers,
> directions and snapshots below are superseded/historical where
> they conflict with this header. NOT RUN gates: owner is this
> topic's owner (BOUNDARIES) with the companion role; unblock =
> named evidence (in-engine capture / device run / Neonyne verdict
> as the gate states), never intention.
> **Overlap-cluster boundary:** renderer cost/budgets → 52 (+41 asset budgets, 08 device proof, 29 tiers; draw tiers in BOUNDARIES).
> **Summary card:** Weather + day/night as a system (clock/phases/couplings) — conditional on Neonyne adopting gameplay weather/time. 24 owns look.
> **NOT RUN owner:** roles/03 + roles/04. **Unblock:** Neonyne adopt/reject decision, then capture + device cost proof.

> **Boundary header**
> **Owns:** weather and time-of-day *as a system* — clock model, state
> machine, transition/lock rules, and the gameplay couplings (NPC
> routines, enemies, quests, combat, sanctuary rest, save state, audio
> state) *if and only if* Neonyne adopts gameplay weather/time. Also
> owns the decision options and their costs, because that decision is
> still open.
> **Does not own (summarise + link only):** shader/lighting *look*,
> day/night keyframes, emissive/lamp look, fog look →
> `24-shader-lighting-3d-iso.md`; VFX *construction* (rain particles,
> splash, lightning flash, fog cards, wet-ground shader) →
> `15-vfx.md` §10; NPC routines/schedules/companion →
> `47-ambient-npc-town-life-companion.md`; vegetation wind shader →
> `45-vegetation-nature-foliage-performance.md` §7; terrain/water/
> puddle surfaces → `53-terrain-ground-roads-water.md`; renderer/frame
> cost proof → `52-rendering-godot-mobile.md` (+ `08` device gate);
> audio/music design → `14-audio-music.md`; save/streaming
> implementation → `20-save-streaming.md`; combat rules/telegraph
> floor → `07-combat-design.md`; quest/writing content →
> `13-game-writing-story-dialogue-lore-quests.md`; research method →
> `44-how-to-research-game-dev.md`.
> **Supersedes:** nothing. `24` §7 (one clock, keyframed states) and
> `47` §5.1/§10/§18 (phase-based routines, clock model open) remain
> the owners of look and routines; this file is the missing system
> layer between them. BOUNDARIES ownership row present;
> README/ROUTER/studio/finder sync is integrator-owned — verify there.
> **Status:** conditional research + decision proposal, 2026-12-27.
> **No weather/time system has been built, measured, or adopted.**
> Every gate in §15 is **NOT RUN**.

**Number labelling (per 44):** `[Canon]` Neonyne/canon/master-directive/BOUNDARIES lock · `[Sourced]` external
source, §19, URL verbatim · `[Proposal]` Eclipsia starting value/option to test, not truth · `[Verify]` must be
measured in Blazium 0.9.149 / on device before it is believed. Untagged numbers are counts of list items.

---

## 0. Verdict in one page — and the decision that is NOT made

**Decision question (44, decision-first):** *Should weather and day/night in Eclipsia be (a) mood only — light, fog,
rain, lamps, sound, no gameplay consequence; (b) mood plus town-life consequence — phases move NPCs and open/close the
town's day, but combat/quests never depend on the sky; or (c) a real gameplay system — weather/time change enemies,
quests, combat, travel, or resources — and what does each choice cost a Chapter-1-first, Android-only, 3D-isometric
ARPG [Canon] that must hold ≤120 draw calls design target / target ≤150 (BOUNDARIES tiers) / >300 ship-block, ≤250k visible tris, 1
shadow-casting directional + ≤2 dynamic lights, 60 FPS design target [Canon, provisional via BOUNDARIES]?*

> ⚠️ **OPEN DECISION — Neonyne has NOT decided gameplay weather vs
> mood-only.** Nothing in this file canonises either. §3 prices the
> options; the recommendation below is a studio `[Proposal]` for
> Neonyne to accept, change, or reject. Until Neonyne decides, build
> only the parts every option shares (§14, Tier 0) and author nothing
> that assumes weather/time can block, gate, or reward the player.

**Recommended route `[Proposal]`: Option B for Chapter 1 — authored phases + mood weather, sanctuary-rest-advanced,
with one narrow gameplay hook kept deliberately small (NPC/town-life phase behaviour via 47), and the data model
shaped so Option C can be switched on later without a rewrite.** Concretely:

1. **Clock = phases, not minutes.** `dawn / day / dusk / night` (+ scripted locks: eclipse, corruption surge,
  interior) `[Proposal, aligned with 24 §7.1 and 47 §5.1]`. Phases advance on story beats and sanctuary rest; an
  optional slow timer is a later, separate decision (§4.4). No clock UI in Ch1.
2. **Weather = authored/mood states in Ch1.** `clear / overcast / drizzle / rain / fog` as blended presets `[Proposal,
  construction in 15 §10]`; story beats may force a state; free-roam weather, if any, is cosmetic and can never make a
  fight unreadable (combat veto, §10).
3. **One state machine, one source of truth** (§5). Look (24), effects (15), routines (47), wind (45), water/wetness
  (53), audio (14) all *read* it; none keeps a private clock or private weather.
4. **Sanctuary rest is the player's time control** (§9): rest → dawn, town repopulated `[Canon-adjacent: death/rest
  returns to sanctuary; phase rule itself is Proposal via 47 §5.1]`. This teaches day/night with no waiting and no
  clock-watching, and it fits the canon motif that Elyra learns rest.
5. **Gameplay weather (Option C) is designed-for but not built:** condition vocabulary, save fields, and quest/enemy
  hooks are reserved in the data model (§5.4, §8) so adopting it later is content + tuning, not architecture surgery.
  Reserving a hook is not adopting the feature.

Why not full gameplay weather now: every reference game that makes weather *matter* pays for it everywhere —
schedules, spawns, quests, combat balance, save state, QA matrix (§2). Eclipsia Ch1 has one town, one chapter, no
proven frame budget on device yet, and a combat readability contract (telegraph ≥0.45 s, ≤6 enemies, ≤3 telegraphs
`[Canon]`) that weather must never break. Mood + town life buys most of the *felt* aliveness at a fraction of the
cost; gameplay weather buys systemic depth Ch1 cannot yet spend well. Why not mood-only forever: the sanctuary/rest
motif, 47's phase routines, and an open world that will grow regions all point at time meaning something eventually;
designing the seam now is cheap, retrofitting it after quests/NPCs/saves hard-code "always day" is not.

---

## 1. Scope, inputs, and hard constraints

### 1.1 What "system, not look" means here

- **Look** (24 owns): sun/moon angle and colour, ambient, sky, fog colour/density, emissive/lamp ramp, shadow tint,
  `night_factor` global uniform. This file never re-specifies a colour or energy.
- **Construction** (15 owns): how rain streaks, splashes, fog cards, lightning flashes, wet-ground darkening are built
  and pooled.
- **System** (this file): what states exist, what may cause a transition, what is allowed to *depend* on a state, what
  happens on rest/death/fast-travel/load/interior entry, and what it costs.
- Test for ownership: "what colour is dusk?" → 24. "How many rain particles?" → 15 (cost proof 52). "Can a quest
  require rain, and what if the player rests through it?" → here, with 13 for content.

### 1.2 Canon / locked inputs `[Canon]`

- Blazium 0.9.149 / GDScript, 3D isometric, **mobile-only Android, no desktop**, pixel textures, Chapter 1 (Briarford)
  first.
- Budgets via BOUNDARIES win over any number here: draw calls ≤120 design / target ≤150 (BOUNDARIES tiers) / >300 block; ≤250k visible
  tris pre-shadow; shadow lights 1 directional + ≤2 dynamic; 60 FPS design target (90 optional, 120 gated opt-in,
  never design around 120).
- Combat locks weather/time may never violate: telegraph ≥0.45 s, ≤6 enemies, ≤3 simultaneous telegraphs, input buffer
  200 ms, ultimate damages Elyra (floor 1 HP), shards assemble (never solid weapons), white crystal = Elyra/sanctuary
  only, purple = corruption + Elyra scarf, corruption never in Briarford plaza.
- Sanctuary: death returns Elyra to last sanctuary; fast travel is sanctuary→sanctuary until Neonyne signs a change.
  Rest at sanctuary is the established recovery motif; Elyra learning to enjoy food/rest is a story beat —
  time-advance-by-rest must serve that motif, not turn rest into a spreadsheet button.
- Base art is neutral midday upper-left light with runtime tint/lights; normal + emissive per asset planned.
  Consequence: day/night is a *runtime* transformation of one art set — there is no budget for per-phase texture
  variants, and any state that needs repainted assets is out of scope by construction.
- Excluded, never re-propose: localization, accessibility, marketing, monetization `[Canon via BOUNDARIES]`.
  (Flash-rate safety for lightning is a construction constraint in 15, not a re-opening of the excluded scope.)

### 1.3 Existing owner positions this file must not contradict

- `24 §7`: one clock, keyframed Dawn/Day/Dusk/Night + scripted states; sun stays in a readable arc (no 360° sweep, no
  under-ground light, no blue midnight sky); gameplay areas may lock a state; clock state is saved state; four-state
  capture gate G4.
- `15 §10`: weather/time are "mood systems with a combat veto"; preset state machine blended over 5–15 s `[Proposal
  there]`; story may force weather; storm ducks during a boss fight if QC fails; rain ≤400/900/1,800 particles
  Low/Med/High `[Proposal there, cost proof 52]`.
- `47 §5.1/§10/§18`: Ch1 routines are phase-based (2–4 entries per T1/T2 NPC, not 24 hourly); resolver stack quest
  override > stimulus (incl. rain-shelter) > phase routine > default; phase ≥6–10 min real time *if* timer-driven;
  rest → dawn; clock model and weather scope explicitly open decisions there too.
- `45 §7`: one wind system, global uniforms, weather/story scale strength (storm ×2–3 `[Proposal there]`);
  trees/grass/banners/ reeds must agree on direction; wind is never gameplay information, so quality-scaling it is
  always safe.
- `53`: ground/water production; wet ground, puddles, ford are surfaces this system may *parameterise* (wetness 0–1)
  but not rebuild; arena/telegraph ground contract must hold wet or dry.
- `52`: Mobile (Vulkan) renderer primary, Forward+ never; volumetric fog is Forward+-only `[Sourced §19]` — Mobile
  atmosphere is depth + height fog + cards; transparency/overdraw is the cost centre for rain/fog; thermal/battery =
  design for minute 20.

### 1.4 Non-goals `[Proposal]`

Seasons as a calendar system; temperature/survival meters; farming or crop weather; real-world weather/clock sync;
per-region climate simulation in Ch1; snow as a Ch1 state (ash/petals are 15's ambient variants, not weather states);
weather affecting Elyra's movement speed or dash in Ch1 under any option (§8.3 explains why).

---

## 2. Reference games — take / adapt / reject

Method per 44: ≥3 references, each read for *system cost*, not just feel. All four below make time/weather matter; the
lesson is mostly what they had to build around it. None is isometric-mobile-ARPG, so every take is an adaptation,
never a copy.

### 2.1 Breath of the Wild — weather as traversal + NPC stimulus `[Sourced §19]`

- Weather is regional and probabilistic: map areas belong to climate types with odds for clear/cloudy/rain/storm,
  re-rolled on a multi-hour in-game cadence `[Sourced]`. Rain makes climbing slip, puts out fires, and NPCs run for
  shelter / cover their heads; thunderstorms make equipped metal draw lightning; some places have fixed/scripted
  weather tied to a quest (perpetual rain that only the main mission ends) `[Sourced]`.
- **Take:** (1) NPC shelter reaction — one stimulus entry in 47's resolver buys more "alive" than any particle count.
  (2) Scripted weather as story state: a place *is* its weather until the story changes it — fits corruption/sanctuary
  geography. (3) Forecast legibility: the player can see weather coming and plan.
- **Adapt:** shelter = walk to awning/doorway POI (47 owns), not a new AI system. Scripted states = locks in §5.3,
  authored per area.
- **Reject for Eclipsia:** traversal punishment (slippery climbing has no iso equivalent; slippery *movement/dash*
  would fight the 200 ms buffer and telegraph dodging `[Canon]`); lightning targeting the player (Elyra's shards are
  crystal, not metal gear — and random lethal damage with no telegraph violates the combat contract); 94-area climate
  simulation (Ch1 has one town + surroundings).
- **Cost warning:** BotW weather touches climbing, fire, stealth, equipment, NPCs, and quests simultaneously. That
  breadth *is* the feature — and the QA matrix. Eclipsia cannot buy breadth in Ch1; it can buy one coupling done well.

### 2.2 Genshin Impact — mobile proof that time/weather can be light `[Sourced §19]`

- Time passes during exploration; some NPCs/creatures are time-dependent; the player can manually change time of day
  from a menu at any point, and some quests require waiting/skipping to a time `[Sourced]`. Rain/thunderstorms apply
  Wet to characters, enemies, and objects, feeding elemental reactions; thunderstorm lightning can strike
  player/enemies/objects `[Sourced]`.
- **Take:** (1) Player-controlled time skip removes waiting frustration — the single most important agency lesson
  (§4.5). (2) Weather as a *status input* to an existing combat system (Wet → reactions) rather than a parallel
  system.
- **Adapt:** time control lives at the sanctuary (rest), not in a pause menu — Eclipsia's rest motif makes the skip
  diegetic. Status-input idea is reserved for Option C (§8.3): e.g. wet ground interacting with an existing shard
  skill, *if* Neonyne adopts it.
- **Reject:** menu time-scrubbing anywhere (breaks sanctuary meaning and fast-travel economy); random lightning damage
  (see 2.1); time-gated quest waits with no skip (see §8.2 rule).
- **Cost warning:** Genshin can afford Wet because reactions already exist for every element. Eclipsia has three shard
  forms, no elemental reaction matrix — inventing one *for weather* is a combat-system project (07/48/49), not a
  weather ticket.

### 2.3 Stardew Valley — forecast + schedule variants, day granularity `[Sourced §19]`

- Weather is daily and seasonal, forecast one day ahead (TV channel); it affects fish availability, villager dialogue
  and behaviour `[Sourced]`. NPC schedules resolve by priority keys — festival, weekday, rain variants (`rain` /
  `rain2`) — first match wins, and NPCs path to stops rather than teleporting `[Sourced]`.
- **Take:** (1) Forecast = fairness. If weather ever matters, the player must be able to know before committing. (2)
  Priority-key schedule resolution — 47 already adopted this shape; weather is just one more condition in the closed
  vocabulary. (3) Day granularity: weather decided at a boundary (rest/dawn), not re-rolled mid-quest.
- **Adapt:** forecast surface could be diegetic and tiny — shrine attendant line, sky read at dawn, journal note
  (13/16 own surface) `[Proposal]`; only needed under Option C. Boundary decision = rest/dawn roll (§5.5).
- **Reject:** whole-day weather lock-in for an ARPG session shape (a mobile player in a 10-minute session must not be
  stuck in rain they cannot change); schedule authoring at Stardew depth (34+ villagers × variants — 47's 2–4 phase
  entries is the Ch1 scale).
- **Cost warning:** Stardew's weather is cheap *because* the day is the unit of everything (energy, crops, shops,
  saves). Eclipsia's unit is the quest leg / combat arena; importing day-granularity consequences without
  day-granularity structure creates waits.

### 2.4 Elden Ring — rest-point time control + night content `[Sourced §19]`

- Full day/night cycle (~1 real hour per cycle `[Sourced]`) plus "Pass time" at Sites of Grace to
  morning/noon/nightfall; night reduces enemy vision (stealth easier), some bosses/NPCs exist only at night, patrols
  and spawns change `[Sourced]`.
- **Take:** (1) Rest point as the time-control surface — the closest analogue to sanctuary rest in any reference. (2)
  Night as *content* (different spawns/patrols), not just darker day. (3) Coarse choices (morning/noon/nightfall), not
  an hour dial — matches phases.
- **Adapt:** sanctuary rest offering dawn (default) and, only under Option C, dusk/night choices (§9.3). Night-content
  idea reserved: one Ch1 night variant encounter *if* adopted, authored, not simulated.
- **Reject:** night-only *required* content in Ch1 (a player who always rests to dawn must still finish the chapter);
  stealth-vision simulation (Eclipsia has no stealth system to modulate — 17 owns perception; do not invent one for
  night); hour-long cycle (mobile sessions would rarely see a transition).
- **Cost warning:** night-only bosses are cheap to *list* and expensive to *balance, telegraph-test at night, and
  support* when players cannot find them. Discoverability is a design cost, not a wiki problem.

### 2.5 Cross-cutting lessons `[Proposal synthesis]`

1. **Agency beats simulation.** Every reference that gates content on time/weather also gives a skip/rest/forecast. A
  system the player can only wait out will be resented on mobile first.
2. **One coupling, done visibly, beats five couplings done invisibly.** NPCs sheltering (BotW) is remembered; ±10%
  numbers are not.
3. **Weather/time is a multiplier on QA**, not an additive feature: every arena, quest, NPC, and capture must be
  checked in each state it can occur in. State count is therefore a budget (§6.1).
4. **Scripted > simulated for story games.** Fixed weather/phase for authored beats (BotW's perpetual rain, 24's
  locks) gives the memory; simulation gives variety between beats. Ch1 needs the memory first.

---

## 3. Decision options for Neonyne — with costs

Costs are relative authoring/QA load `[Proposal estimates, Verify by ticketing]` — S/M/L/XL per discipline, not
invented hours. "Frame cost" is bounded by §13 under every option; options differ mainly in *content and testing*
cost, which is where weather systems actually bankrupt small teams.

### Option A — Mood only

Phases/weather change look, sound, lamps, ambience. NPCs may have phase flavour lines but routines/quests/combat never
depend on state; no state can block or reward anything.

- **Player gets:** a Briarford that feels different at dusk/night/in rain; sanctuary rest still heals/respawns; story
  beats can force a mood (storm over a confrontation).
- **Costs:** look keyframes (24) M · VFX presets (15) M · audio states (14) S–M · NPC authoring S (flavour only) ·
  quest/combat authoring ~0 · QA matrix M (captures per state, §15) · save S.
- **Risks:** players ask "does night matter?" and the honest answer is no; 47's phase routines would be under-used;
  later upgrade to C still possible if §5 seams are built, painful if not.
- **Choose A if:** Ch1 speed/quality elsewhere matters more than town-life depth, or device proof shows no frame
  headroom.

### Option B — Mood + town-life phases (RECOMMENDED for Ch1) `[Proposal]`

Everything in A, plus: phases move NPCs (47 routines), stalls open/close, lamps/wardens/shrine attendant follow phase,
rain sends townsfolk to shelter POIs, rest → dawn repopulates the town. Combat, quests, enemies, economy never
*require* a state; a quest may *prefer* a phase for staging but must be completable in any phase or must itself
advance/lock the phase (§8.2).

- **Player gets:** a town with a day shape; rest feels like sleep; dusk/night Briarford is a place, not a filter; rain
  visibly changes street life.
- **Costs:** A costs, plus NPC phase entries M (2–4 per T1/T2 NPC, 47) · shelter POIs S–M (level dressing, 06/47) ·
  bark/line variants S–M (13) · QA M–L (routine + capture matrix) · save S–M. No combat/balance cost. No new
  enemy/quest authoring.
- **Risks:** phase-advance triggers must be authored so the town never feels stuck at one phase for a whole session
  (§4.3); night must stay readable and populated enough not to feel empty (47 §10 table is the contract).
- **Choose B if:** town aliveness and the rest motif matter (they are canon-adjacent), without betting Ch1
  combat/quest scope.

### Option C — Gameplay weather/time (light, authored)

Everything in B, plus a *small, authored* set of gameplay couplings chosen from §8 menu — e.g. one night-variant
encounter, rain changing one enemy behaviour, a quest beat that is *better* (not only possible) in fog, wet-ground
interaction with one shard skill. Each coupling is individually adopted, forecast/legible, and skippable via rest. No
random lethal weather, no movement penalty.

- **Player gets:** reasons to notice the sky, plan a rest, revisit a place at another phase; systemic stories ("fought
  it in the rain") that mood alone cannot produce.
- **Costs:** B costs, plus per coupling: design+balance M (07/48) · enemy/quest authoring M each (17/13) ·
  forecast/legibility surface S–M (13/16) · QA L (every coupling × states × tiers) · save M · support/discoverability
  cost ongoing. Three couplings ≈ a chapter-feature budget, not a polish ticket `[Proposal]`.
- **Risks:** waiting frustration if any coupling is required and rest cannot reach its state; balance drift (a
  coupling that is optimal becomes mandatory); telegraph readability in worst state becomes a ship gate.
- **Choose C if:** Neonyne wants weather/time as a named pillar and accepts trading other Ch1/Ch2 content for it.
  Adopt per coupling, never as a blanket "weather affects gameplay" switch.

### Option D — Full simulation (free clock + regional weather sim)

Continuous clock, per-region climate rolls, NPC hourly schedules, weather-driven spawns/economy/combat modifiers. The
BotW/Stardew shape at Eclipsia scale.

- **Costs:** XL across authoring, balance, save, streaming, QA; invalidates 47's phase economy and 24's keyframe
  economy; needs forecast UI, clock UI, and a support burden Ch1 cannot carry.
- **Verdict `[Proposal]`:** reject for Ch1; revisit only post-Ch1 with device proof, a shipped chapter, and an
  explicit Neonyne pillar decision. Listed so the rejection is recorded, not assumed.

### 3.1 Decision matrix

| Question | A mood | B town-life | C gameplay-light | D sim |
|---|---|---|---|---|
| Town feels alive across a day | partly | **yes** | yes | yes |
| Rest = meaningful time control | heal only | **yes** | yes + planning | yes |
| Combat/quest scope risk | none | none | **per coupling** | high |
| Waiting-frustration risk | none | low | managed by rest/forecast | high |
| QA state matrix | captures | + routines | + couplings | everything |
| Reversible later | upgrade path if §5 built | **upgrade path** | can drop couplings | hard to remove |
| Ch1 fit `[Proposal]` | safe | **recommended** | only by trade | reject |

**What Neonyne is being asked to decide (one question, §17.1):** A, B, or C-for-Ch1 (and if C, which couplings from
§8)? Everything else in this file is written so any of A/B/C can be built on the same §5 machine; D is the only option
that would force a rewrite.

---

## 4. Clock models

### 4.1 Model 1 — Authored phases, event-advanced `[Proposal, recommended Ch1]`

State = one of dawn/day/dusk/night. Transitions happen only on: story beat, sanctuary rest (→ dawn), quest
lock/unlock, interior/ area lock entry-exit. Between events the phase is stable — a fight, a dialogue, a market scene
never has the light change under it unless authored.

- Pros: every scene is lit/routined as authored; QA states are enumerable; mobile sessions always see intentional
  states; matches 24 keyframes + 47 routines exactly.
- Cons: long free-roam in one phase can feel static; needs enough authored beats (or §4.4 timer) to show dusk/night at
  all.
- Mitigation `[Proposal]`: Ch1 quest chain deliberately walks the phases (arrive day → dusk vignette → night beat →
  rest → dawn), so a story player sees the full cycle once by construction (13).

### 4.2 Model 2 — Rest-advanced only

Phases advance *only* at sanctuary rest (rest → next phase or → dawn). Purest form of the rest motif; town day is
player-paced.

- Pros: zero surprise, zero waiting, rest is the whole system.
- Cons: story beats cannot force dusk for a scene without a rest; night content (Option C) requires the player to
  choose it.
- Verdict `[Proposal]`: fold into Model 1 (rest is one trigger among authored ones), do not make it the only trigger.

### 4.3 Model 3 — Slow real-time cycle

Continuous clock (e.g. full cycle 24–60 real minutes `[Proposal range; Genshin ~24 min and Elden Ring ~60 min are
Sourced reference points, §19]`), phases derived from clock value, look interpolated continuously (24).

- Pros: world feels autonomous; transitions are beautiful; night arrives without authoring.
- Cons: scenes play in un-authored light; NPC routines need time-of-day entries, not phase entries (authoring ↑);
  quest givers walk away mid-objective unless frozen (47 already requires quest freeze); players wait or rest-skip —
  so rest-skip must exist anyway; capture/QA must sample the continuum, not 4 states; battery/thermal: constant
  interpolation is cheap, but constant *state churn* (lamps, routines, spawns) is not free `[Verify]`.
- Verdict `[Proposal]`: not Ch1. If adopted later, cycle must be slow enough that a quest leg fits inside a phase (47:
  ≥6–10 min per phase in towns `[Proposal there]`) and rest-skip is mandatory.

### 4.4 Hybrid (the likely end-state, decide later) `[Proposal]`

Authored phases + very slow timer that only advances phase when the player is in free-roam, never during
combat/dialogue/quest-lock, with rest always able to jump to dawn. This is Model 1 with a heartbeat. Adopt only after
playtest evidence that Model 1 feels static — evidence, not speculation (44).

### 4.5 Agency rules (any model) `[Proposal]`

1. The player can always reach dawn by resting at a sanctuary.
2. No required content waits on a timer with no skip.
3. No clock UI unless a gameplay coupling needs planning (Option C); phase is read from sky/lamps/town, taught
  diegetically.
4. Real-world clock never drives game time (no "play at night IRL" gating); session length never punishes (no
  Stardew-style pass-out) — Eclipsia is a story ARPG, not a life sim.
5. Pause/background: game time does not advance while the app is backgrounded or paused `[Verify lifecycle handling,
  20/29]`.

---

## 5. State machine — one machine, many readers

### 5.1 Shape `[Proposal]`

Two orthogonal axes, one controller. Orthogonality is the point: rain at dawn and rain at night are one weather state
× two phases, not eight bespoke states.

```text
Phase axis:    dawn ──► day ──► dusk ──► night ──► dawn
                 ▲        (event-advanced, §4.1; locks §5.3)
                 └── sanctuary rest (always legal, §9)

Weather axis:  clear ⇄ overcast ⇄ drizzle ⇄ rain
                    ↘        ↘           ↘
                      fog      (storm = rain + wind/lightning
                                dressing, Option C only §6)
               transitions blend 5–15 s [15 §10 Proposal];
               no direct clear→rain snap in free-roam
```

Scripted overrides sit *above* both axes: `eclipse`, `corruption_surge`, `interior`, `cutscene_lock` — a lock pins
phase and/or weather for an area/scene and releases back to the underlying state (24's scripted states). Locks are how
story beats get their sky without touching the player's underlying day.

### 5.2 Controller contract `[Proposal]`

- One `WorldState` controller (autoload or level node per 40's allowlist — architecture owner decides; 47 §4 already
  anticipates a director owning phase input). It owns: current phase, current weather, blend progress, active locks,
  day counter.
- It publishes, never polls: `phase_changed(old,new,cause)`, `weather_changed(old,new,cause)`, `lock_pushed/popped`.
  Readers: 24 look rig, 15 VFX presets, 47 director, 45 wind uniforms, 53 wetness parameter, 14 audio state, 16 UI
  chip (if any). No reader keeps a private copy that can drift; on stream-in/load, readers *query current state once*
  then subscribe.
- Causes are an enum, not free text: `story, rest, quest_lock, area_lock, timer, load, debug`. Cause matters:
  rest→dawn repopulates town; load→night must restore lamps without replaying transition theatre (24 §7.3).
- Transitions are data presets (15 §10 shape): particle `amount_ratio`, fog density/colour targets, light targets,
  wetness target, wind strength, audio state — blended by the controller, constructed by owners. This file owns *when*
  and *how fast*; owners own *what it looks/sounds like*.
- Determinism: any random weather roll uses a seeded RNG stored in save (§12), so reload does not re-roll the sky and
  bug reports are reproducible `[Proposal]`.

### 5.3 Locks and precedence `[Proposal]`

Precedence, highest first: **cutscene/story lock > area lock (interior, shrine, corruption zone) > quest lock > player
rest > timer/free-roam weather**. Rules:

- A lock declares: pinned phase and/or weather (either may be "inherit"), blend-in time, whether NPC routines follow
  the lock or the underlying phase (default: follow lock indoors, underlying outdoors — 47 decides per settlement),
  release behaviour.
- Locks nest by stack, never by overwriting: entering an interior at rainy dusk and leaving returns to rainy dusk (or
  its natural successor if rest/story advanced it meanwhile — define per lock, test §15).
- Combat veto is a lock-like override (§10): entering a boss arena may duck weather intensity without changing the
  weather state.
- Debug/cheat state forcing exists from day one (QA cannot test night rain by playing for an hour) and is
  stripped/gated in release builds per 57 `[Verify]`.

### 5.4 Condition vocabulary (reserved hooks) `[Proposal]`

Closed vocabulary, shared with 47 §5.2 — new condition types need director support + a test, no arbitrary expressions
in data (56 owns schema/validation):

`phase ==`, `weather ==`, `weather_intensity >=`, `is_night`, `lock_active ==`, `days_rested >=`, plus existing
`quest_flag`, `town_state`, `companion_present`, `talked_today`.

Reserving `weather ==` in the vocabulary under Option A/B costs nothing and is what makes Option C a content decision
later. Authoring a *required* quest condition on weather before Neonyne adopts C is forbidden by §3 — the hook
existing is not permission.

### 5.5 When weather may change `[Proposal]`

- Story/area locks: any time, blended, authored.
- Free-roam (if adopted at all in Ch1): only at phase boundaries or rest/dawn roll (Stardew lesson §2.3), weighted by
  area table (Briarford mostly clear/overcast; rain is an event, not the default), never mid-combat, never during
  dialogue/cutscene.
- Minimum dwell: a weather state holds long enough to be a place mood, not a flicker — `[Proposal: ≥1 phase or ≥8 real
  minutes, whichever the adopted clock model makes meaningful; Verify in playtest]`.
- The player must be able to *read* an incoming change (sky darkening, wind rising, distant thunder — 14/15/24
  construct it) before any gameplay consequence lands. No ambush weather.

---

## 6. Weather states and scope tiers

### 6.1 State count is a budget `[Proposal]`

Every state multiplies captures (24 G4 × weather), routine variants (47), audio states (14), and worst-case frame
tests (52). Ch1 cap: **4 phases × 5 weather states, but only authored combinations are QA'd as combinations** — the
matrix is pruned by locks/area tables (e.g. no fog+storm in Briarford plaza), and the pruning table is a reviewed
artefact, not an accident.

### 6.2 Tiers (scope, not quality settings)

Quality tiers (Low/Med/High device scaling) are 52/15's; these are *content* tiers — what exists at all.

| Tier | States | Gameplay coupling | Mobile cost driver |
|---|---|---|---|
| **W0 mood-minimal** | clear, overcast; dawn/day/dusk/night look | none (Option A) | look interpolation only; ~0 particles; cheapest thermal profile |
| **W1 mood-full (Ch1 target)** `[Proposal]` | + drizzle, rain, fog | NPC shelter + phase routines (Option B) | rain particles ≤400/900/1,800 Low/Med/High `[15 Proposal]`; fog = depth/height fog + cards, no volumetric `[Sourced]`; wetness parameter; overdraw is the cost, not tris |
| **W2 authored gameplay** | W1 + storm dressing (wind ×2–3 `[45]`, lightning flash/thunder `[15]`) | chosen §8 couplings only (Option C) | storm = W1 cost + flash frames + audio; cost is QA/balance, not frame |
| **W3 simulated climate** | regional rolls, seasons, snow, temperature | systemic (Option D) | rejected Ch1 (§3) |

### 6.3 Per-state scope notes `[Proposal]`

- **Clear/overcast:** the default Briarford read; overcast is the cheapest mood lever (light/ambient shift, 24) and
  should carry most "weather" beats before rain is spent.
- **Drizzle:** low particle count, high audio share (15: "rain sound carries half the effect"); NPCs notice (lines,
  hoods/awning drift) but routines mostly hold — drizzle is texture, rain is event.
- **Rain:** shelter stimulus fires (47), wetness → 1 over minutes, puddle/ripple dressing (53/15), lamps read stronger
  (24). Rain alpha stays low so telegraphs punch through (15).
- **Fog:** depth+height fog + bank cards in hollows/streets (15/24); fog must never swallow telegraph edges at arena
  distance — fog density cap is a readability number, set by §10 test, not by mood. Fog is the strongest
  "corruption-adjacent" mood tool; keep its colour family distinct from corruption purple `[Canon colour law]`.
- **Storm (W2 only):** rain + wind + lightning *dressing*; flash rate/intensity capped, never during a lethal
  telegraph's final moments (15); thunder delayed after flash (14). No player-targeted strikes under any Ch1 option.
- **Ash/petals/snow:** ambient variants (15), not weather states; ash = corruption-adjacent grey-purple dim, petals =
  sanctuary/town pale warm — never confuse ash with danger purple at full saturation (15 §10).

### 6.4 What weather never does in Ch1 `[Proposal guardrails]`

No movement/dash penalty, no stamina/HP drain, no equipment corrosion, no random damage, no visibility so low that
navigation needs a minimap (46: no live minimap in Ch1 `[Proposal there]`), no state that makes Elyra's white shards
read as weather or weather read as shards/telegraphs.

---

## 7. NPC schedule coupling (47 owns routines)

This section is the contract *to* 47, not a second routine system.

- **Input contract:** 47's director receives `phase_changed` / `weather_changed` with cause; re-evaluation is
  staggered, never per-frame, never whole-town in one frame (47 §5.3). Departure jitter 0–20 s `[47 Proposal]` so
  phase change reads as a town stirring, not a synchronised march.
- **Resolver position:** weather is a *stimulus* variant below quest override, above phase routine (47 §5.2):
  rain-shelter beats market post, but a quest escort does not abandon Elyra for an awning. Night is normally expressed
  *through* phase entries, not as a separate stimulus.
- **Shelter authoring `[Proposal]`:** each outdoor POI cluster gets a shelter POI group (awning, doorway, shrine
  terrace, stall canopy — level dressing 06, mechanism 47). Shelter behaviour = walk there, idle/talk/bark variant,
  resume on clear/drizzle. T3 ambient may simply thin out (head indoors) — density is a budget (47 §8.1), rain is a
  legitimate reason to spend less of it.
- **Phase table:** 47 §10 (dawn waking / day market / dusk social / night quiet + warden) is the Ch1 contract. This
  file adds only: transitions are walks not despawns; essential services degrade gracefully (door line / "at dawn"
  refusal, never a missing quest giver with a live marker); lamps lighting is a phase *event* other systems may key
  off (audio, barks), look owned by 24.
- **Companion (Nia):** phase/weather barks and shelter behaviour follow 47 §9 pillars; weather never separates Nia
  from Elyra, blocks dash/doors/combat lanes, or triggers warp outside 47 §9.4 rules. A companion who gets lost in fog
  is a bug, not atmosphere.
- **Authoring cost control:** weather variants are authored only where visible — T1/T2 shelter + line variants; T3
  density change only. If every NPC needs a rain entry, scope has crept to D.

---

## 8. Enemy / quest / combat effects — options menu (Option C only)

Nothing in this section is adopted. Each item is a separately priced coupling Neonyne may pick under Option C (§3);
under A/B the answer to all of them is "no, mood/town-life only".

### 8.1 Enemy couplings

| Coupling `[Proposal]` | Player read | Cost / risk |
|---|---|---|
| Night patrol/spawn variant (one authored encounter) | "This road is different at night" | enemy authoring + night telegraph capture; discoverability — must be hinted, never required |
| Rain/fog reduces enemy aggro *range* slightly (17 perception) | approach in weather feels safer | perception tuning × states; invisible numbers risk (§2.5.2) — only if visibly taught |
| Corrupted enemies stronger/more present at night or in ash-fall | corruption owns the dark | balance (48) + colour-law care; never in Briarford plaza `[Canon]` |
| Weather-reactive enemy behaviour (shelter, dormant in day) | world logic, BotW-like | AI states (17) + animation; expensive per enemy type |

Guardrails: enemy count/telegraph caps `[Canon]` never rise with weather; no enemy becomes unreadable in its favoured
state; a coupling that makes one phase strictly optimal for farming is a balance defect (48), not depth.

### 8.2 Quest couplings

Rules first, menu second `[Proposal]`:

1. **No required wait.** A quest may not require a phase/weather the player cannot reach by resting (dawn) or by an
  authored lock the quest itself sets. "Come back at night" is legal only if rest can choose night (§9.3) or the quest
  advances time.
2. **Forecast or lock.** If weather matters to a quest, either the quest locks the weather (authored sky) or the game
  forecasts it (diegetic surface, §2.3). Random-gated quest progress is banned.
3. **Fail-soft:** if the state changes mid-quest (rest, death, fast travel), the quest continues, re-locks, or
  explicitly pauses with a journal line (13) — never soft-locks (47 §14 spirit, 42 charter).
4. Menu: phase-staged scene (dusk festival beat), weather as *advantage* (fog approach optional route), weather as
  *cost* (rain makes the ford route harder, bridge route open — route choice, not block), night-only *optional*
  vignette/reward.

### 8.3 Combat couplings

- **Banned in Ch1 `[Proposal]`:** movement/dash slow, input-buffer change, telegraph duration change, random lightning
  damage, shard-form lockout by weather. These fight canon combat feel (07/25) and punish the player for the sky.
- **Allowed menu (pick ≤1 for Ch1 if C):** wet ground amplifies one existing shard skill's area/chain (Genshin Wet
  lesson §2.2, adapted — needs 07/48 design, visible ground read via 53 wetness); fog/rain ducks *ambient* VFX so
  combat reads cleaner (already 15's veto, not a coupling); night raises shard/emissive read (24 global uniform —
  look, not power).
- Any combat coupling ships with: worst-state capture (ultimate + 3 telegraphs + rain + night, 15 §13), balance note
  (48), and a plain-words player explanation in-game (13/33) — hidden modifiers are banned.

### 8.4 Economy / travel couplings

Deferred beyond Ch1 `[Proposal]`: weather-priced goods, rain-only resources, storm-closed fast travel. Fast travel is
sanctuary→sanctuary `[Canon]`; weather may dress the journey, never strand the player. If a later chapter adopts
these, forecast + rest agency (§4.5) are prerequisites, not polish.

---

## 9. Sanctuary rest advancing time

### 9.1 The rule `[Proposal, on Canon rest motif]`

Resting at a sanctuary: heals/recovers per existing rules, sets phase → **dawn**, rolls/authorises next weather
(§5.5), increments day counter, repopulates town routines (47), autosaves (20). Death-respawn at sanctuary does
**not** advance phase by itself `[Proposal]` — death is failure recovery, rest is chosen sleep; conflating them
teaches players that dying is a time skip. (If playtest shows respawn-at-night loops frustrating, revisit with
evidence — §17.)

### 9.2 Presentation `[Proposal]`

Rest is a beat, not a loading screen with a clock: fade through sanctuary white/gold `[Canon colour]`, ambient audio
crossfade (14), wake at dawn with town sounds; optional short Elyra/Nia line pool keyed to rest count/phase slept
through (13) — this is where "Elyra learns rest" is *played*, repeatedly and quietly. Rest duration is skippable after
first viewing; never a real-time wait.

### 9.3 Rest choices (only if Option C needs them) `[Proposal]`

Default Ch1: one choice — rest until dawn. If Neonyne adopts a night coupling, rest gains coarse choices in the Elden
Ring shape (§2.4): *until dawn / until dusk / until nightfall* — three buttons, no hour dial, each stating what it
means in plain words. Adding choices before content needs them is UI scope without payoff (16 owns surface).

### 9.4 Edge cases `[Proposal — each needs a test, §15]`

Rest during quest lock (lock wins or rest is refused in-fiction); rest with weather lock active (area weather
persists, phase still advances — or explicitly not, per lock definition §5.3); rest spamming (no resource farm resets
beyond designed respawns — 19/48 own respawn economy; day counter must not become a currency exploit); fast travel
arrival phase (destination inherits global phase — one world, one sky, unless area lock); interior rest points, if
any, follow the same rule or are not rest points.

---

## 10. Readability in isometric view — the combat veto

Weather/time are mood systems with a combat veto (15 §10). In iso, the veto is stricter than in third-person: the
camera looks *down* through weather at ground telegraphs, roofs occlude (43), and the whole arena is one screen —
there is no looking away from rain.

Hard rules `[Proposal, enforcing Canon combat locks]`:

1. **Telegraphs never obscured.** Edge + fill + progress read at gameplay zoom in every state the fight can occur in,
  including worst case together: ultimate + 3 telegraphs + rain + night (15 §13 capture). If a state fails, the state
  ducks in combat (particle `amount_ratio` ↓, fog density ↓, flash suppressed) — the telegraph never "tries harder" to
  compete.
2. **Value before colour** (15 §1.1): night/fog compress value range, so Elyra, enemies, and danger must separate by
  value + silhouette + motion, verified desaturated + shrunk. Purple = corruption/danger, white/gold = Elyra/sanctuary
  `[Canon]` in every state; fog/ash colour families stay clear of both.
3. **Ground truth wet or dry:** wetness darkening (53/15) must not move the apparent telegraph edge; puddle
  reflections/ripples never mimic telegraph rings; rain splash rings are smaller, dimmer, and shorter-lived than any
  gameplay ring.
4. **Shadow direction stays readable** at every phase (24 §7.1): dusk/night shadows ground objects and reveal streets;
  a phase whose shadows hide lane/telegraph reads is re-keyframed (24), not excused as atmosphere.
5. **Occlusion compounds:** rain + roof fade (43/24 §10) + night is a named capture case; Elyra behind a building in
  night rain is the readability boss fight.
6. **Lamp/emissive discipline:** night lamps (fake pools/halos, pooled real lights ≤2 dynamic `[Canon budget]`) must
  not create false sanctuary reads — white/gold vertical light means safety; amber lamp glow means town. Windows lit
  at noon = broken (24).
7. **No information only in weather:** anything the player must act on (incoming storm consequence, phase-gated
  objective) also has a line, icon, or journal entry (13/16). Sky-reading is flavour, never the sole tutorial.

---

## 11. Audio coupling (14 owns design)

Contract to 14 `[Proposal]`: the state machine publishes phase/ weather/lock; 14 maps them to music/ambience states.
This file owns *when audio state may change*; 14 owns what it sounds like, loudness, buses, ducking, voice budget.

- Ambience layers per weather (rain bed, wind, distant thunder, dawn birds, night insects) crossfade with the same
  blend clock as visuals (§5.2) — sound arriving 10 s after rain looks broken; thunder *delayed after flash* is the
  one authored offset (15).
- Music state table (14 §3.2) gains phase/weather as *inputs*, not new tracks per combination: e.g. night = sparser
  stem mix, rain = muted high layer. Combination explosion is banned here too (§6.1).
- Combat ducking wins over weather: rain bed ducks under telegraph audio cues; weather never masks a combat tell (14
  priority, §10 veto in audio form).
- Interior lock = muffled exterior weather (low-pass + level), the cheapest "shelter feels safe" cue in the game;
  sanctuary rest crossfade §9.2.
- Listening gate: Neonyne verdict on audio identity is a gate `[Canon process]`; weather audio is not final on
  internal checks.

---

## 12. Save state, streaming, lifecycle (20 owns implementation)

Fields this system asks 20 to persist `[Proposal schema, 20/56 own format/validation]` — small, versioned,
migration-safe:

```text
world_state: {
  phase: dawn|day|dusk|night,
  weather: clear|overcast|drizzle|rain|fog|storm,
  day_counter: int,              # rests taken / dawns seen
  weather_seed: int,             # deterministic rolls (§5.2)
  active_locks: [lock_id...],    # only locks that survive load;
                                 # cutscene locks never persist
  phase_cause_last: enum         # debug/support, optional
}
```

Rules `[Proposal]`:

- Load restores the *state*, not the transition: loading into night rain gives night rain immediately, lamps/emissives
  correct (24 §7.3), NPCs resolved to phase entries without a visible march (47 stream-in placement).
- Autosave triggers include rest and phase/story transitions (20 owns atomicity/backups); a crash must not resurrect
  yesterday's sky over today's quest flags — world state and quest flags commit in the same save transaction (20 §4
  spirit).
- Streaming cells (20) read global state on activation; there is no per-cell weather in Ch1. Area locks are the only
  local exception, defined in area data, re-derived on stream-in rather than saved per cell.
- Fast travel / death / interior transitions preserve underlying phase/weather unless a lock or rest rule says
  otherwise (§5.3, §9.4) — enumerated in §15 tests, not left to emergence.
- App background/kill: no time advance while away (§4.5.5); on resume, state is exactly as saved. No "while you were
  gone" weather unless a future design adopts it explicitly.

---

## 13. Mobile cost per tier — budgets and proof

BOUNDARIES budgets win; 52 owns frame-cost proof, 15 owns effect construction counts, 08 owns device gate. This
section only states what this system is allowed to spend and how it will be proven.

| Spend | W0 | W1 (Ch1 target) | W2 | Proof |
|---|---|---|---|---|
| Draw calls (weather/time share) | ~0 (uniforms) | rain 1–2 systems + fog cards few `[Verify]` | + flash quad | worst-view count ≤120 target `[Canon]` |
| Tris | 0 | particle quads negligible vs 250k `[Canon]` | same | 52 capture |
| Dynamic lights | lamps pooled ≤2 total `[Canon]` | same — rain adds **no** lights | lightning = directional/ambient flash, no new shadow light | light count audit |
| Particles | ambient ≤80/180/350 L/M/H `[15]` | rain ≤400/900/1,800 `[15]` | storm = rain cap, not rain+extra | overdraw view (15 §13) |
| Fill/overdraw | baseline | **the real cost**: rain streaks + fog cards + wet ground over full iso screen | + flash frames | overdraw debug + frame time on device `[Verify]` |
| CPU | controller idle | state change = staggered NPC re-resolve (47); per-frame = blend math only | same | profiler, phase-change frame `[Verify]` |
| Battery/thermal | baseline | sustained rain = sustained fill; design for minute 20 (52) | storm dwell capped (§5.5) | 20-min soak on POCO-class device `[Verify]` |

Cost rules `[Proposal]`:

- Weather scales by `amount_ratio` → fog cards/shafts off → ambient counts → resolution scale last (15 §11 order, 52
  owns presets). Telegraphs/shard forms never scale (15).
- Low tier is the same game plainer: if rain is gameplay-relevant (Option C), its *read* (shelter, wet ground,
  forecast) survives at Low even when streak count drops — fairness is not a preset.
- No volumetric fog, no Forward+ anything `[Sourced: volumetric fog Forward+-only]`; no per-drop collision; no
  reflection probes for puddles (fake ripple/specular only, 53/15).
- First-use hitch: weather presets/materials prewarmed/pooled like combat VFX (15 §12); a storm arriving must not
  compile shaders mid-fight `[Verify in Blazium 0.9.149]`.
- Every number above is `[Proposal]` until device-measured; a state that misses frame budget at Medium is cut or
  ducked, not shipped on hope (52/08 gates).

---

## 14. Chapter 1 minimal viable scope `[Proposal]`

Build in this order; stop at the tier Neonyne's §3 decision funds. Tiers 0–1 are needed under every option except "no
day/night at all" (not proposed by anyone — 24/47 already assume phases).

**Tier 0 — machine + look hooks (A/B/C all need it)**
1. `WorldState` controller: phase + weather axes, locks, causes, signals, debug forcing (§5). No gameplay reads yet.
2. 24 four-phase keyframes + G4 capture set; `night_factor` / emissive / lamp ramp proven in Briarford plaza.
3. Save fields (§12) + load-restore test; rest → dawn (§9.1) without rest choices.
4. Audio state inputs stubbed to 14 (phase/weather → ambience).

**Tier 1 — mood weather + town life (Option B, recommended)**
5. Weather presets clear/overcast/drizzle/rain/fog (15 construction, §6 caps), story/area locks, boundary-only
  free-roam change if adopted (§5.5) — or fully authored weather if Neonyne prefers.
6. 47 phase routines + rain shelter POIs + phase barks (13 lines); lamp-lighting event; night warden/shrine presence.
7. Wetness parameter → 53 ground + 45 wind strength per weather; interior muffle (14) + interior lock.
8. Worst-case capture + device frame proof (§15) at Medium/Low.

**Tier 2 — gameplay couplings (Option C, per-coupling tickets)**
9. Only the couplings Neonyne picks from §8, each with forecast/ legibility, balance note, worst-state capture,
  plain-words in-game explanation. Rest choices (§9.3) only if a coupling needs night access.

Explicitly not in Ch1 MVP: free-running clock, storm gameplay, seasons, snow state, per-region climate, weather
economy, clock UI, forecast UI (unless Tier 2), temperature/survival anything.

Sequencing note: Tier 0.2 (look) gates Tier 1 authoring — do not author night routines for a night look that has not
passed capture. Tier 1.6 gates any Tier 2 night content — a night encounter in an empty-feeling town reads as a bug,
not a feature.

---

## 15. QC gates — all NOT RUN

Independent code QC (58): maker never self-QCs code; no independent art-QC gate (Neonyne look verdict decides art); visual evidence uses real Blazium-renderer captures at gameplay zoom, phone
aspect (15 §13, 24 G4). Verdicts: PASS / FAIL / BLOCKED / **NOT RUN** (current).

| # | Gate | Pass condition |
|---|---|---|
| W-Q1 | Four-phase capture (24 G4) | Dawn/Day/Dusk/Night same plaza camera; Elyra/NPC/telegraph readable all four; no under-ground light, no blue midnight |
| W-Q2 | Worst-case combat | Ultimate + 3 telegraphs + rain + night (15 §13): fresh viewer finds Elyra, danger, hit result <1 s; desaturated+shrunk read holds |
| W-Q3 | Fog cap | Arena-distance telegraph edge exact in max fog; edge-stand test wet and dry |
| W-Q4 | Occlusion compound | Elyra behind roof/wall in night rain: silhouette/indicator read holds (43/24) |
| W-Q5 | Phase transition | Story/rest/lock transitions blend clean; no lamp/emissive pop; NPCs walk, jitter, no synchronised march, no teleport-in-view |
| W-Q6 | Rain shelter | Rain onset → T1/T2 reach shelter POIs, quest NPCs unaffected, resume on clear; no stuck/blocking Elyra (47 §14) |
| W-Q7 | Rest loop | Rest → dawn + repopulate + autosave; death-respawn does not advance phase; rest-spam no exploit (§9.4) |
| W-Q8 | Save/load | Save in each phase × rain/fog; load restores state/lamps/routines instantly, no transition replay, no quest-flag/sky mismatch |
| W-Q9 | Lock stack | Interior/cutscene/area locks nest and release to correct underlying state (§5.3 cases enumerated) |
| W-Q10 | Frame/thermal | Worst view (rain+night+combat) holds 60 FPS design target at Medium on test device; 20-min soak no thermal collapse (52/08) `[Verify]` |
| W-Q11 | Low tier fairness | Low = same reads, plainer: telegraphs, shelter read, wet-ground read unchanged (15) |
| W-Q12 | Audio state | Phase/weather crossfades sync with visuals; combat tells never masked; interior muffle; Neonyne listening gate separate |
| W-Q13 | Option-C only | Each adopted coupling: forecast/legibility, rest-skip reachability, fail-soft on state change, balance note (48) |

No gate may be marked PASS from editor view, mock, or concept capture `[Canon process]`. Until W-Q1/W-Q2/W-Q10 pass on
device, weather/time scope may not grow beyond Tier 1.

---

## 16. Anti-patterns (instant review flags)

- Private clocks: a material, NPC, or quest keeping its own time/weather copy instead of reading `WorldState` (§5.2).
- Weather that punishes movement/dash/buffer, or random lethal lightning (§6.4, §8.3) — canon combat feel is not
  weather's toy.
- Required content behind an unskippable wait, un-forecast random weather, or night-only gating in Ch1 (§8.2).
- State-count creep: adding a weather state/phase without pruning the QA combination matrix (§6.1) or naming its
  coupling.
- Fog/rain tuned in an empty street, never in a fight (15 §10); night tuned on editor monitor, never on phone (24 §8).
- NPCs despawning at dusk, quest givers vanishing at night, town emptying instead of changing (47 §10).
- Rest as spreadsheet: hour dials, optimal-rest farming, day counter as currency (§9.4); rest cutscene unskippable
  forever.
- Per-phase repainted assets or per-weather texture variants — base art is one neutral set, runtime-transformed
  (§1.2).
- Volumetric fog / Forward+ dependency, per-drop collision, new shadow lights for lamps/lightning (§13) — budget
  breaches dressed as atmosphere.
- Hidden modifiers: weather changing numbers the player was never told about (§8.3); forecast existing in a wiki
  instead of game.
- Canonising by stealth: authoring required weather/phase quest conditions, night-only rewards, or clock UI before
  Neonyne's §3 decision — hooks reserved (§5.4) ≠ feature adopted.
- Copying a reference's breadth (BotW traversal+fire+stealth+ equipment) without its team size (§2.1 cost warning).

---

## 17. Open decisions

### 17.1 For Neonyne (the decision this file exists to support)

1. **Gameplay weather vs mood-only — A, B, or C for Chapter 1?** (§3 matrix.) Recommendation: **B** (mood + town-life
  phases, rest-advanced, hooks reserved). If C: which §8 couplings, and what Ch1/Ch2 content trades for them?
2. **Clock feel:** authored phases only (recommended), or slow timer heartbeat (§4.4) — and if timer, how fast may
  night fall on a story scene? (Playtest evidence can decide later; Ch1 build assumes phases.)
3. **Rest choices:** dawn-only (recommended Ch1) vs dawn/dusk/nightfall choices (§9.3) — only needed if night content
  is adopted.
4. **Night identity:** is Briarford-at-night cosy-safe (lamps, warden, shrine) or uneasy (corruption presses closer)?
  Look (24) + writing (13) follow this; it is an identity gate, not a tuning knob. Corruption never in plaza `[Canon]`
  either way.

### 17.2 For studio (within Neonyne's §17.1 answer)

5. Free-roam weather in Ch1 at all, or fully authored/locked weather per beat/area? (§5.5 — authored is cheaper and
  more memorable; free-roam is variety.)
6. Death-respawn phase rule (§9.1) after playtest; phase dwell / weather dwell numbers (§5.5) after playtest.
7. Fog density cap and rain `amount_ratio` per tier — set by W-Q2/W-Q3/W-Q10 device captures, not by mood preference.
8. Forecast surface shape *if* Option C (shrine line vs journal vs sky-read) — 13/16 own, this file only requires
  existence.
9. `WorldState` placement in architecture (autoload vs level node) per 40 allowlist; debug-forcing gating per 57.

---

## 18. Checklist (copy into tickets)

**Before building**
- [ ] Neonyne §17.1 decision recorded (A/B/C + couplings if C); ticket scope matches it — no stealth canonisation
  (§16).
- [ ] Owner check: look→24, construction→15, routines→47, wind→45, ground/wetness→53, cost→52, audio→14, save→20.
- [ ] State list + pruned QA combination matrix reviewed (§6.1).

**Machine (Tier 0)**
- [ ] `WorldState`: phase/weather axes, locks, causes, signals, seeded rolls, debug forcing (§5).
- [ ] Readers subscribe/query; no private clocks (grep review).
- [ ] Save fields + load-restore + autosave-on-rest (§12).
- [ ] Rest → dawn; death does not advance phase (§9.1).

**Content (Tier 1, if B/C)**
- [ ] Weather presets within §13 caps; boundary/lock transitions only; incoming change is readable (§5.5).
- [ ] Phase routines + shelter POIs + barks; essential services degrade gracefully (47 §10).
- [ ] Wetness/wind/audio inputs wired; interior lock + muffle.

**Proof (independent QC, §15)**
- [ ] W-Q1–W-Q12 captures/tests on device, real renderer, gameplay zoom; worst-case together, not one state at a time.
- [ ] Frame/thermal proof at Medium + Low fairness (52/08).
- [ ] Any FAIL ducks/cuts the state — telegraphs never negotiate.

---

## 19. Sources

Accessed 2026-12-27. Own-wording synthesis; URLs verbatim from search results (44 citation rule). Reference-game facts
are `[Sourced]` to these; all Eclipsia applications are `[Proposal]`.

### 19.1 Reference games

- Breath of the Wild weather/NPC shelter/lightning/scripted rain:
  https://www.thegamer.com/breath-of-the-wild-best-designed-open-world-game/ ·
  https://screenrant.com/zelda-botw-weather-mechanics-difficulty-op-ed/ ·
  https://compendium.tallmove.com/systems/dynamic-weather ·
  https://www.shacknews.com/article/102601/shacknews-game-of-the-year-2017-the-legend-of-zelda-breath-of-the-wild
- Genshin Impact time skip, time-dependent NPCs/quests, rain Wet + thunderstorm lightning:
  https://genshin-impact.fandom.com/wiki/Exploration
- Stardew Valley daily weather, forecast, fish/dialogue/behaviour effects, storm lightning:
  https://stardewvalleywiki.com/mediawiki/index.php?title=Weather&oldid=190190&mobileaction=toggle_view_mobile ·
  schedule priority keys incl. rain variants:
  https://teemo.dev/game-design/stardew-valley/systems/villager-schedules-and-shop-hours/
- Elden Ring pass-time at Sites of Grace, night vision/stealth, night-only bosses/NPCs, ~1 h cycle:
  https://screenrant.com/elden-ring-locations-passing-time-unlock-content-guide/ ·
  https://rankedboost.com/elden-ring/day-and-night-cycle/ · https://www.gosunoob.com/elden-ring/change-time-of-day/
- Clock-as-mechanic framing (scarcity/rhythm/authored change; architecture trade-offs):
  https://gamedesignerx.com/blog/clocks-calendars-and-countdowns-designing-time-as-a-mechanic

### 19.2 Engine (Godot docs — Blazium 0.9.149 behaviour `[Verify]`)

- Volumetric fog Forward+-only; depth/height fog in Mobile:
  https://docs.godotengine.org/en/latest/tutorials/rendering/renderers.html ·
  https://docs.godotengine.org/en/4.6/classes/class_environment.html ·
  https://docs.godotengine.org/en/4.3/tutorials/3d/environment_and_post_processing.html

### 19.3 Internal cross-references

`BOUNDARIES.md` (budgets/precedence) · `15-vfx.md` §10–§13 · `24-shader-lighting-3d-iso.md` §7–§9 ·
`45-vegetation-nature-foliage-performance.md` §7 · `47-ambient-npc-town-life-companion.md` §5/§10/§18 ·
`52-rendering-godot-mobile.md` · `53-terrain-ground-roads-water.md` · `14-audio-music.md` · `20-save-streaming.md` ·
`44-how-to-research-game-dev.md`.
