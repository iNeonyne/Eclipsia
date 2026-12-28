# 10 — Audio Role: Eclipsia

> **Current direction (2026-12-28 lock — wins over older text below):**
> HD-2D detailed 2D cast in an isometric 3D town; Elyra/NPC gameplay
> sprite 256×384, 8 directions guaranteed / 16 stretch; ortho ~9 m,
> 128 px/m town; mobile-only Android; Blazium 0.9.149 + GDScript;
> 12 white crystal shards = separate 2D sprites (not MeshInstance3D).
> Pixel Snapper BANNED; Unfaker allowed (Track B only, ../120).
> QC: independent code QC; no independent art-QC gate — Neonyne's
> look verdict decides art. Draw tiers are single-source in
> [../BOUNDARIES.md](../BOUNDARIES.md) (design ≤120 / target ≤150 /
> ship-block >300) — point there, do not restate as new numbers.
> Renderer: verify-current before quoting (project.godot read
> `gl_compatibility` on 2026-12-28; BOUNDARIES names Mobile primary).
> Local tools only: Blazium + Blender + Git LFS (machine-local
> `~/workspace/tools/blazium|blender`); other tools named below are
> NOT INSTALLED unless a dated record proves otherwise.
> **Owner/precedence:** latest Neonyne direction > canon
> (`../../story/gdd-canon.md`) > BOUNDARIES owner Playbook > this
> role file. Roles own RACI/handoffs; topics own rules/numbers — a
> number here that differs from its topic is wrong by definition.
> Older numbers, directions and snapshots below are
> superseded/historical where they conflict with this header.
> NOT RUN gates: owner is this role; unblock = named evidence
> (in-engine capture / device run / Neonyne verdict as stated).
> **Companion topics (61–120):** 64, 67, 72, 73, 78, 79, 87, 89, 92, 95, 99, 102, 105, 106, 108, 109.
> Topic files own the rules/numbers; this role owns RACI/handoffs for them.

> **Project:** Eclipsia — HD-2D detailed 2D cast in an isometric 3D
> town, mobile-only Android, Blazium 0.9.149 / GDScript (2026-12-28
> lock; the former "2D isometric pixel art, Android + desktop" text is
> superseded/historical — see §11.1). Audio design below is
> renderer-agnostic; positional-audio deltas are flagged where they
> differ.
> **Identity anchors:** navy/gold UI (UI sounds must feel like that
> world — §11.3), **text dialogue, no voice acting** (L).
> **Status of numbers:** **(L)** locked Eclipsia rule, **(S)** sourced
> starting point, **(T)** to-tune placeholder. Never present (S)/(T)
> as locked canon.
> **Process authority:** master directive (canon §35); core loop
> Inspect → Research → Design → Prototype → Implement → Test →
> Capture → Review → Improve. **Listening/device verdicts need
> Neonyne's explicit go (L)** — the role prepares evidence, it does
> not declare its own mix final.

---

## 1. Purpose

Audio in Eclipsia has three jobs, in priority order:

1. **Gameplay information.** Telegraph charge cues, hit confirmation,
   form-switch assembly, ultimate self-damage warning, sanctuary
   attunement, quest completion — the player must be able to play
   *better* with sound on, and never be *unable* to play with sound
   off (every essential audio cue has a visual partner; §6.5).
2. **Emotion and place.** A dark-fantasy world of crystal shards,
   sanctuaries, five cultures, and a dead god: music and ambience
   carry grief, wonder, and danger that pixel/iso visuals alone
   cannot, especially on a small phone screen.
3. **Feel.** Shard chimes, dash whoosh, UI confirm — the tactile
   layer that makes taps feel like actions. On mobile, where there
   is no controller rumble by default, sound + haptics *are* the
   controller feel.

One-sentence charter:

> **Every state change the player should notice has a sound; no sound
> plays without a reason; the mix survives a phone speaker in a noisy
> room and still rewards headphones.**

Success looks like: combat readable by ear (who is charging, did I
hit, did I get hit), exploration music that can loop for 20 minutes
without fatigue, dialogue scenes where music ducks and text blips
(if any) never annoy, and a settings screen where every slider
audibly does what its label says.

The role is **not**: voice acting/casting (text dialogue, L — no VO
pipeline), trailer/marketing audio, or licensing negotiation
(any spend/licence needs explicit Neonyne go, L).

---

## 2. Responsibilities

The Audio role is one accountable owner wearing four hats; on a
larger team these split, but the deliverables and gates stay the same.

### 2.1 Composer (music)
- Sonic identity + main theme/motifs (Elyra, sanctuary, corruption,
  regions/cultures), chapter cues, boss music.
- Adaptive structure: states, layers/stems, transitions, stingers —
  designed *before* composition (§5.3), not retrofitted to finished
  tracks (S).
- Loop craft: seamless loops, intro/loop/outro segments, fatigue
  management (variation, sparse arrangements for long exploration).

### 2.2 Sound designer (SFX + ambience)
- Full SFX taxonomy (§6.3): player/shards, enemies, world, UI,
  rewards, ambience beds + spot emitters per region/interior.
- Variation systems: sample pools + pitch/volume randomisation so
  nothing repeated sounds identical twice (S).
- Foley/synthesis/library work within free/licence-clean limits (L);
  provenance recorded for every non-original sound.

### 2.3 Technical audio / implementation
- Bus architecture, event naming, parameters (intensity, surface,
  health…), voice limits + stealing rules, ducking, settings-slider
  contract with UI.
- Engine integration in Blazium/GDScript (native first — §6.1),
  positional audio rules, streaming/memory/CPU budget with
  Performance role.
- Audio debug tooling: event log overlay / test scene where every
  event can be fired on demand for QC.

### 2.4 Mixer / mastering (final balance)
- Loudness target, headroom, per-bus balance, phone-speaker vs
  headphone checks, interruption behaviour (call, app switch,
  silent mode), loudness measurement evidence (ffmpeg analysis, S).

### 2.5 Shares
- **With UI/UX:** UI sound trigger list, haptics policy, slider
  labels/ranges, audio-cue captions, dialogue ducking + text-blip policy.
- **With Combat:** telegraph/hit/hurt cue language, form/skill/
  ultimate sound identities, hit-stop/feedback bundle timing.
- **With Level/World:** ambience zones, reverb spaces, region sonic
  identity, sanctuary/door/chest emitters, music state triggers.
- **With Writers:** scene mood briefs, stinger moments, silence as a
  deliberate choice in story beats.
- **With Engineering/Performance:** voice/CPU/memory budgets, asset
  formats/compression, save of audio settings, platform audio focus.
- **With QA:** listening-test protocol, device matrix, regression
  captures (audio + video) of key moments.

---

## 3. Inputs

1. **Canon/design truth:** master directive + `gdd-canon.md` facts
   that shape sound: crystal-shard forms (Dual Blades/Sword/Scythe,
   3 skills + ultimate, ultimate self-damage), dash, soft auto-aim,
   sanctuaries (respawn/fast travel), corruption vs radiance,
   five regions/cultures, text dialogue, ≤6 enemies / ≤3 telegraphs,
   0.45 s telegraph floor (all L). A telegraph cue that starts after
   the visual is already late — audio timing is a fairness input.
2. **The audible-moments list:** walk one minute of gameplay second
   by second and list every state change the player should hear (S).
   This list, with frequency per sound, drives variation counts and
   budget — it comes before any file is made.
3. **Mood briefs per chapter/region/scene** from Writers/Level:
   3 adjectives per space + reference tracks (reference = direction,
   never copy; no unlicensed temp music left in builds).
4. **UI trigger list** from UI/UX (event names + priority) and
   **combat event list** from Combat (windup/active/recovery per
   attack class).
5. **Technical constraints:** target devices (POCO X6 Pro 5G current
   test target, L; 60 FPS design target (120 gated opt-in) ⇒ audio CPU
   budget is small), APK size budget, free-tools-only rule (LMMS/Audacity/ffmpeg are NOT INSTALLED locally — local: Blazium + Blender + Git LFS only), no paid APIs/
   libraries without explicit go (L).
6. **Benchmarks:** ≥3 reference games for substantial work (L) —
   listen specifically for adaptive structure, UI sound palette,
   and mix hierarchy, and record findings in the ticket.
7. **Prior listening verdicts:** Neonyne listening/device verdicts
   are gates (L); previous feedback is an input, not a suggestion.

**Missing-input rule:** if a scene/region mood or a combat event list
doesn't exist yet, deliver the *system* (buses, events, placeholder-
free test tones are internal-only) and log the missing brief —
never compose final music for an undesigned space and hope.

---

## 4. Outputs

| # | Output | Format / where |
|---|---|---|
| 1 | Audio design doc / "audio bible" | Sonic identity (3 adjectives), music state table, SFX taxonomy, bus layout, loudness target, naming convention, budgets — settled *before* asset production (S) |
| 2 | Music deliverables | Stems/layers per state (same tempo/key/length within a set), loop points documented, stingers, intro/outro segments; project files (LMMS) + exported WAV masters |
| 3 | SFX deliverables | WAV masters (48 kHz/24-bit archive, S), variation pools per event, provenance/licence note per non-original sound |
| 4 | Ambience deliverables | Beds (looping, crossfade-safe) + spot emitters per zone, zone/trigger map handed back to Level |
| 5 | Implementation | Bus layout in project, `Audio` autoload/singleton API (`play_sfx(id)`, `set_music_state(name)`, `set_volume(bus, linear)` pattern, S), event table mapping code events → sounds, parameters |
| 6 | Mix evidence | Loudness measurement (integrated LUFS, true peak), phone-speaker + headphone check notes, busiest-moment capture |
| 7 | QC packet | Test scene/event list, captures of key moments, known issues, (T) items awaiting playtest/listening verdict |
| 8 | Handoff note | What changed, what to listen for, what is NOT RUN, rollback (previous mix/stems retained until verdict) |

Standing outputs: audio bible, event registry (every event name,
owner, bus, voice limit, variations), licence/provenance log,
loudness log per milestone.

**Naming convention (S pattern, T exact form):**
`event:/Category/Subcategory/EventName` as the registry key even on
native engine audio (e.g. `sfx/shard/form_switch`, `ui/confirm`,
`music/briarford/explore`) — code posts events, audio decides what
they sound like; gameplay code never hard-codes file paths.

---

## 5. Workflow

### 5.1 Inspect
Play current build muted, then unmuted. List: information only audio
carries, information audio *should* carry but doesn't, sounds that
fatigue, moments that feel weightless. Inventory every existing
player/node and its bus — anything on Master bypasses sliders (S).

### 5.2 Research
Benchmark ≥3 references (L) for the specific problem (adaptive
combat music, UI palette, ambience layering). Decide native vs
middleware with the table in §6.1 *before* production; record the
decision and toolchain versions in the repo (S).

### 5.3 Design (spec before sounds)
1. **State table first** (S): music states the game actually
   distinguishes — ruthlessly few (4–6). For each: trigger, layers
   active, entry transition, **exit hold** (hysteresis: how long the
   state persists after its condition ends; 4–6 s hold stops music
   flapping between explore/combat, S).
2. **Audible-moments + frequency table** (S): every sound, how often
   it fires, variation count + pitch randomisation derived from
   frequency (footstep every 0.4 s ⇒ 4–6 variations/surface, ±2
   semitones; rare stinger ⇒ 1–2, S starting points).
3. **Bus + voice-limit + priority spec** (§6.2) before importing assets.
4. **Sonic identity per faction/region/form** — shard forms must be
   distinguishable by ear alone (§11.2).

### 5.4 Prototype
Temp implementation with final *structure* and draft sounds in a
test scene + one real area (Briarford/Ch1 slice). Structure is
expensive to change later; timbre is cheap. Never leave unlicensed
temp music in a build that leaves the studio.

### 5.5 Produce
- Compose to the state table: stems share tempo/key/length; every
  layer combination must mix cleanly (vertical layering constraint, S).
- Design SFX in layers for important hits: **transient** (5–20 ms,
  timing) + **body** (100–400 ms, material) + **tail** (300 ms–2 s,
  size/space) (S). Trim leading silence to zero — 25 ms of dead air
  makes actions feel sluggish (S).
- Clean in Audacity, compose/sequence in LMMS [both NOT INSTALLED locally — install is a 22-governed ticket];
  masters archived as WAV; engine imports compressed (Ogg Vorbis
  starting point for music/ambience, short SFX kept light — §6.4).

### 5.6 Implement
- All playback through the event/bus system; no direct file playback
  scattered in gameplay code (S).
- Parameters set by game systems (intensity, surface, HP band);
  audio logic (randomisation, layering, ducking) lives in audio
  layer, not gameplay scripts (S).
- Music transitions quantised to bar/phrase boundaries for state
  changes; layer fades for intensity; stingers for one-off events (S).

### 5.7 Test / Capture
- Busiest-moment test: max enemies (6, L) + telegraphs (3, L) +
  ultimate + UI — are priority cues still audible? Does ducking pump?
- Quiet test: exploration loop 10+ minutes — fatigue, loop seam,
  ambience repetition.
- Device test: phone speaker (mono-ish, no bass), cheap earbuds,
  headphones; noisy-room intelligibility of telegraph/UI cues.
- Interruption test: call/app-switch/silent mode/Bluetooth route
  change; resume without doubled music or stuck loops.
- Capture audio+video of key moments for review; measure loudness
  with ffmpeg (S); report PASS/FAIL/NOT RUN honestly.

### 5.8 Review
Independent listening review (maker ≠ sign-off, L) + Neonyne
listening verdict gate for identity/final mix (L). Reviewer listens
cold, on device where possible, against the audio bible — not
against personal taste alone.

### 5.9 Improve
Tune (T) values (hold times, duck amounts, variation counts, bus
levels) from playtest; log changes in audio bible + loudness log.
Delete replaced/non-needed audio material per master ruling
(hash/reference-verified, reported; licence-provenance records kept
labelled historical, L).

---

## 6. Design & technical standards

### 6.1 Native engine audio vs middleware (decision, S)
| Question | Native (Blazium/Godot-family) | FMOD / Wwise |
|---|---|---|
| Music states ≤~4–6, simple SFX | Sufficient: buses, `AudioStreamInteractive/Synchronized/Randomizer`-style tools (verify exact Blazium 0.9.149 equivalents before relying) | Overkill |
| Dedicated audio designer iterating weekly without code | Limiting | Pays off: events, RTPCs/parameters, live profiling (S) |
| Godot-family integration | Built in | Community extensions/integrations; version-match risk, check support first (S) |
| Licence/cost | Free | Indie tiers exist under budget thresholds, but thresholds/terms are volatile — verify; any spend needs Neonyne go (L) |
| Team skill | GDScript autoload pattern is proven route (headless CLI, L) | New toolchain + bank builds in CI |

**Eclipsia default (T, coordinator confirms): native first.** The
event-registry discipline (§4) keeps a later middleware migration
possible without renaming gameplay events. Revisit only if adaptive
complexity or iteration speed demonstrably exceeds native tools —
with a written decision, not drift.

### 6.2 Buses, sliders, ducking, voice limits (S)
```
Master
├── Music        (adaptive layers; duckable)
├── SFX          (combat/world; sub-buses only if needed: Player, Enemy, World)
├── Ambience     (beds + emitters)
├── UI           (never ducked, never in-world reverb)
└── Voice        (reserved: no VO (L) — creature barks/text-blips only if approved)
```
- Settings sliders map to bus gain in decibels: square the 0..1
  slider, `linear_to_db`, mute at 0 (S). Nobody hand-sets per-clip
  volumes to fix a bus problem.
- Duck music (and ambience) under dialogue scenes and big impacts:
  dedicated duck bus or sidechain; amount/hold tuned so it breathes,
  never pumps (S). Text dialogue still ducks — reading needs quiet.
- Voice limits + stealing per category, starting points (S/T):
  footsteps max 6 steal-oldest; impacts max 8 steal-quietest; enemy
  vocals max 3 reject-new; UI max 2 always-play; ambience beds max 4
  crossfade ~500 ms. Priority when pool is full:
  player damage > dialogue/barks > player actions > enemy actions >
  world ambience > distant enemies (S).
- Define voice/CPU/memory budgets *before* production (S); unmanaged
  voices cause hitches on low-end phones.

### 6.3 SFX taxonomy (Eclipsia starting set, T)
| Category | Events (examples) | Notes |
|---|---|---|
| Elyra / shards | shard idle hum (subtle), form-switch assembly (per form), skill casts ×3/form, ultimate charge/release + self-damage sting, dash, hurt, low-HP warning, death | Forms distinguishable by ear; assembly = multiple small chimes converging (§11.2) |
| Combat feedback | swing whiff, hit flesh/armour/crystal, block/parry, enemy windup/telegraph charge (per class), enemy death, boss phase sting | Telegraph cue starts *with* visual, resolves at active frame |
| Enemies | idle/aggro barks (non-verbal), attack, hurt, death, corruption effects | ≤6 alive (L) bounds density; cap simultaneous barks |
| World | footsteps per surface (grass/stone/wood/water…), door, chest, breakable, pickup, sanctuary attune/heal/fast-travel, region transition | Surface via parameter/switch, not separate code paths |
| UI | confirm, cancel, error/disabled, open, close, tab, quest complete, level up, unlock card, save | Short (30–200 ms interactions), quieter than SFX (~−18 to −24 dB relative starting point, S); navy/gold palette §11.3 |
| Dialogue | text blip per speaker class (optional, mutable, off-able), choice select, page advance | Blips fatigue fast: very quiet, pitch-varied, setting to disable |
| Ambience | region beds (West fields, village, interior, cave, sanctuary), weather, water, wildlife spots, corruption zones | Beds loop seamlessly; spots randomised, never metronomic |

### 6.4 Formats & budgets (S/T)
- Masters: WAV 48 kHz/24-bit archived; shipped: Ogg Vorbis (music/
  ambience streaming) + light compression for SFX; verify Blazium
  import options on 0.9.149 before locking.
- Positional/diegetic SFX mono (pans cleanly); music, UI, ambience
  beds stereo (S). In iso view, positional range is short — pan by
  screen position, attenuate gently; UI/dialogue sounds never positional.
- Trim silence, normalise by *perceived* loudness within category,
  leave headroom: true peak ≤ **−1 dBTP** master (S); UI clicks
  gentler (≈−3 dBTP ceiling starting point, S).
- Budget table (T, set with Performance): total audio MB in APK,
  music streaming vs RAM, max simultaneous voices, audio CPU ms.
  Numbers recorded in audio bible; exceeding budget is a design
  change, not an import accident.

### 6.5 Loudness & mix hierarchy (S)
- Integrated loudness target ≈ **−18 LUFS (±2) for handheld/mobile**
  (−24 LUFS is console/PC-TV territory; −14 LUFS streaming-music
  target is *not* a game target) (S). Measure, don't guess (ffmpeg).
- Headroom budget: rarest events own the loudest moments. Starting
  hierarchy, quiet→loud: ambience < footsteps/UI < exploration music
  < player actions < enemy telegraphs < player hurt < boss/ultimate
  stingers (S pattern). If footsteps equal a boss roar, nothing can
  feel big.
- Mix at fixed monitoring level against a reference; check on phone
  speaker (bass disappears — shard chimes and telegraph cues must
  live in midrange, not sub-bass) and headphones (harshness check).
- No essential information by sound alone (S accessibility): telegraph,
  low-HP, quest-complete, and error all have visual partners (with UI).

### 6.6 Adaptive music system (S)
- **Vertical layering** for moment-to-moment intensity: synced stems
  (bed / tension / combat / lead) faded in/out; instant, never breaks
  phrase. **Horizontal re-sequencing** for mode changes (explore →
  boss, overworld → interior, alive → death): switch at bar/phrase
  boundary, bigger emotional jump, some latency. Hybrid is the
  shipped norm: re-sequence between states, layer within them (S).
- State table (starting set T): `Explore`, `Alert/Tension`,
  `Combat`, `Boss`, `Sanctuary/Safe`, `Dialogue/Story`, `Death/
  Respawn`, plus stingers (victory resolve, unlock, quest complete).
  Each row: trigger, layers, entry transition, exit hold (§5.3).
- Shared tempo/key across frequently-transitioning states so switches
  land musically; equal-power crossfades for layer blends (S).
- Silence/sparseness is a state too: sanctuary and story beats may
  drop to bed-only or near-silence — decided with Writers, not by
  missing files.

### 6.7 Haptics (with UI, T)
Short, meaningful only: hit taken, ultimate release, sanctuary
attune, UI error. Behind a setting, throttled, never per-footstep.
Visual > audio > haptic feedback priority; never skip visual (S).

---

## 7. Checklist (per feature / per milestone)

**Design**
- [ ] Audible-moments list updated; every new state change has a sound or a stated silence
- [ ] Music state table updated (trigger/layers/entry/exit-hold); no orphan states
- [ ] Benchmarks (≥3) noted for substantial work; references are direction, not copies
- [ ] Sonic identity check: could this cue belong to another game? If yes, redo

**Production**
- [ ] Variation pools sized by frequency; pitch/volume randomisation set
- [ ] Important hits layered transient/body/tail; leading silence trimmed
- [ ] Loops seamless (10-min listen); stems same tempo/key/length; all layer combos auditioned
- [ ] WAV masters archived; provenance/licence logged for every non-original sound; free-only rule honoured

**Implementation**
- [ ] Events registered (name/bus/voice limit/priority); no direct file playback in gameplay code
- [ ] Buses correct; sliders audibly work; mute at zero; settings persist
- [ ] Ducking under dialogue/impacts; UI bus never ducked/reverbed
- [ ] Positional rules correct (mono diegetic, stereo UI/music); iso pan/attenuation checked
- [ ] Interruption behaviour tested (call/switch/silent/Bluetooth)

**Mix & proof**
- [ ] Loudness measured: integrated LUFS + true peak recorded vs target
- [ ] Busiest-moment + quiet-loop tests passed; priority cues audible
- [ ] Phone speaker + earbuds + headphones checked (or NOT RUN, named)
- [ ] Captures attached; independent listening review done; Neonyne verdict gate respected
- [ ] Budgets checked (voices/CPU/memory/APK MB) with Performance

---

## 8. Handoffs

| Direction | Partner | What crosses the boundary | Form |
|---|---|---|---|
| In | Game Design / Combat | Event list (windup/active/recovery, form/skill/ultimate rules), telegraph timing (0.45 s floor L) | Ticket + event table; Audio returns cue-timing feasibility |
| In | Writers | Scene/chapter mood briefs, stinger/silence moments, speaker classes for blips | Mood brief (3 adjectives + references) |
| In | Level/World | Region/interior list, ambience zones, emitter placements, sanctuary locations | Zone map; Audio returns zone/trigger requirements |
| In | UI/UX | UI trigger list + priorities, slider contract, caption needs | Event-name table (see 09-ui-ux.md §8) |
| In | Art | Visual identity (navy/gold, crystal, corruption) for sonic palette matching | Style reference; Audio returns palette description |
| Out | Engineering | Bus layout, `Audio` API, event registry, parameter list, format/budget spec | In-repo docs + implemented singleton |
| Out | UI/UX | Implemented UI sounds + levels, haptic triggers, caption text for audio cues | Trigger table marked done + capture |
| Out | QA / independent QC | Test scene, event list, captures, loudness log, known issues | Listening packet; verdict PASS/FAIL/NOT RUN |
| Out | Coordinator | Digest status: Done / Proof / Visual(n/a→Audio) / Review / Blocked / Next | One digest (L) |
| Gate | Neonyne | Listening/device verdicts, identity (theme), any spend/licence | Via coordinator; explicit go required (L) |

**Handoff quality bar:** receiver can trigger every sound from the
test scene and knows what "correct" sounds like from the bible/
capture — without the maker in the room.

---

## 9. QC gates

Makers never self-QC proof claims; listening/device verdicts are
Neonyne gates (L).

| Gate | Question | Evidence required | Who signs |
|---|---|---|---|
| **G0 Spec** | Are states/events/budgets defined before production? | Audio bible draft, state table, audible-moments list | Coordinator / Game Design |
| **G1 Prototype** | Does structure work in a real area (transitions, ducking, priorities)? | Capture from test area, event log | Independent reviewer |
| **G2 Implementation** | All events wired, buses/sliders/voice limits correct, no direct playback? | Event registry audit, settings test, interruption test | Independent QC |
| **G3 Mix** | Loudness/headroom/hierarchy within target, busiest moment readable? | LUFS/true-peak measurement, busiest + quiet captures | Independent listening review |
| **G4 Device** | Phone speaker + earbuds + headphones, noisy room, real interruptions? | Named device (POCO X6 Pro 5G current target L) notes; NOT RUN if not run | QA / device holder |
| **G5 Playtest** | Can players read telegraphs/hits by ear, no fatigue over a session? | Playtest notes, session length, fatigue reports | Playtest lead (not maker) |
| **Listening/identity** | Theme/mix direction is Eclipsia? | Capture set + bible | **Neonyne explicit verdict (L)** |
| **Release** | Licences clean, budgets met, no temp/unlicensed audio, settings persist | Provenance log, budget table, placeholder sweep | Coordinator; publish needs explicit Neonyne go (L) |

FAIL returns with evidence to the owning step; NOT RUN is reported
as NOT RUN — a headphone mix check is never presented as device proof.

---

## 10. Anti-patterns (refuse these)

1. **Audio as final polish** — implementation left to the end;
   states/events/budgets then cannot be retrofitted (S).
2. **Finished tracks, no system** — composer delivers stereo songs;
   adaptive states impossible without re-composition (S).
3. **One sample, no variation** — identical footstep/swing/coin;
   repetition fatigue within minutes (S).
4. **Everything loud** — clips slammed to 0 dBFS, no headroom,
   limiter pumping, boss roar = footstep volume (S).
5. **Streaming loudness target** — mixing game to −14 LUFS because
   music platforms do (S).
6. **Sound-alone information** — telegraph only audible; muted or
   deaf players punished. Pair every essential cue visually (S).
7. **UI sounds as SFX** — long, loud, reverbed clicks; menu fatigue,
   dialogue blips that annoy into muting the whole game.
8. **Music flapping** — explore/combat toggling every few seconds;
   missing exit-hold/hysteresis (S).
9. **Bass-dependent design** — cues/motifs living below phone-speaker
   range; invisible on the target device.
10. **Direct file playback in gameplay code** — bypasses buses,
    sliders, limits, and any future middleware migration (S).
11. **Unlicensed temp/library audio shipped** — provenance unknown;
    free-only + licence log rule (L) exists precisely for this.
12. **Voice-acting scope creep** — recording VO/barks pipeline for a
    text-dialogue game (L) without a canon decision.
13. **Middleware by default** — adopting FMOD/Wwise (licence,
    integration risk on Blazium) before native limits are proven (§6.1).
14. **Ambience as one loud loop** — no beds/spots layering, obvious
    seam, same birdsong metronome in every region.
15. **Maker-declared final mix** — skipping independent listening
    review and Neonyne listening verdict gate (L).

---

## 11. Eclipsia specifics

### 11.1 Engine/renderer note (flagged discrepancy)
Current lock (2026-12-28): HD-2D detailed 2D cast in an isometric 3D
town, mobile-only Android, Blazium 0.9.149/GDScript; former 2D-pixel /
Android+desktop text is superseded. Audio impact is small:
positional audio in 3D iso vs screen-space pan in 2D iso, and reverb
zone implementation. Event/bus/music design is identical. Confirm
reading with coordinator before positional implementation; verify
exact Blazium audio node/stream names on 0.9.149 rather than assuming
Godot 4.x API parity. (Flagged for parent digest, same as UI file.)

### 11.2 Crystal-shard sonic identity (canon L → design T)
- Shards are Elyra's flying white crystals visibly assembling into
  Dual Blades / Sword / Scythe (canon §32) — sound must sell
  *assembly*: multiple small glass/crystal chimes converging into a
  form tone, never a conventional sword-draw/hilt sound.
- Per-form ear identity (T starting points): Dual Blades = bright,
  fast, paired ticks; Sword = single clear bell-like strike;
  Scythe = lower, sweeping, wider arc. Skills inherit form timbre;
  ultimate = form timbre + radiance swell + self-damage sting
  (player must hear the cost, L mechanic).
- Corruption vs radiance: corruption = detuned, granular, reversed
  textures; radiance/sanctuary = pure tones, sparse piano/strings,
  air. White crystal is Elyra/sanctuary only (L art rule) — keep its
  chime motif exclusive so players learn "crystal sound = safety/Elyra".
- Elyra is an artificial being (canon): subtle mechanical/servo
  layer under movement/hurt sounds is available as identity —
  tasteful, optional, Neonyne identity verdict applies.

### 11.3 Navy/gold UI palette (brief L → design T)
UI sounds: soft gold-metal ticks, muted crystal confirms, deep navy
"thock" cancels — short, quiet, consistent family (one palette, like
one button family). Error = dull, low, non-punishing. Quest complete
/ level up / sanctuary attune share a motif family at escalating
scale. No casino/gacha sparkle language.

### 11.4 World & story (canon L)
- Five regions/cultures (West human/battlefield, South beastfolk,
  East dwarves/dragons, North elves, Center mixed/ruined capital):
  ambience + instrumentation tint per region within one score
  identity; Briarford (Ch1) is the first full audio slice.
- Sanctuaries: safest sound in the game — bed thins, motif resolves,
  fast-travel = shard-chime transit, respawn = gentle return, never
  a harsh death sting loop.
- Story beats (Second Bowl opening, Dawnbrand waking Ch1, Cinder
  Halo Ch2 — L beats): stinger/silence moments agreed with Writers;
  dialogue ducking always on; text blips per speaker class only if
  they survive fatigue testing.
- Boss/corrupted-god encounters: dedicated horizontal re-sequence +
  layered intensity; phase changes (66%/33% pattern from combat
  workflow) get musical markers players can learn.

### 11.5 Chapter 1 priority order (T, within L priorities)
1. Bus layout + `Audio` API + event registry + settings sliders.
2. Combat core: telegraphs, hits, hurt, dash, form-switch, skills,
   ultimate (+self-damage), enemy death.
3. UI palette + dialogue ducking/blip policy.
4. Briarford ambience + Explore/Combat/Sanctuary music states.
5. Sanctuary attune/travel/respawn, quest/level/unlock stingers.
6. Region ambience variants, boss system, polish layers.
Chapter readiness follows master directive gates — audio internal
pass ≠ chapter ready, listening verdict still required (L).

### 11.6 Tools & constraints (L)
LMMS (music), Audacity (clean/edit), ffmpeg (capture/loudness) — all NOT INSTALLED locally (local: Blazium + Blender + Git LFS only); install via 22 policy. Free assets/tools only, CC0 only
if it fits theme and is reworked, no paid APIs, no signup/spend
without explicit Neonyne go. Headless CLI route for engine work;
network editor services off without security review + go.

---

## 12. Sources

Web research for this file (accessed 2026-12-27; no signup/spend).
(S) numbers trace to these; licence thresholds are volatile — verify.

- Native vs FMOD/Wwise decision, Godot middleware routes, bank/event recipes:
  https://www.claudepluginhub.com/skills/samsamurai301-arcosian-audio-plugins-arcosian-audio/audio-middleware
- Godot bus layout, spatial zones, adaptive layers, UI sound levels:
  https://lobehub.com/skills/viniciuscs84-sdd-toolkit-godot-audio
- Audio runtime/middleware concepts, events vs assets, loudness reference:
  https://andrewaltimit.github.io/Documentation/docs/gamedev/audio-design.html
- Audio production workflow: audio bible, pre/production/post, implementation throughout:
  https://www.gamedevoutsourcing.com/answers/game-audio-outsourcing
- Adaptive music plan for small teams: state table, entry transition, exit hold:
  https://gamedesignerx.com/blog/three-layers-and-a-stinger-an-adaptive-music-plan-small-teams-can-ship
- Vertical layering vs horizontal re-sequencing, hybrid pattern:
  https://mowjera.com/blog/vertical-layering-vs-horizontal-resequencing
  and https://gamescorecraft.com/adaptive-music-in-video-games/
  and https://erikammann.com/articles/game-audio-interactive-scoring-adaptive-music-design
- Bus layout, dB sliders, ducking, loudness targets (−18 LUFS mobile, −1 dBTP), SFX variation:
  https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/HEAD/skills/disciplines/audio-design/SKILL.md
- Sound spec: audible moments, frequency→variations, voice limits/priorities,
  transient/body/tail layering, headroom hierarchy:
  https://gamedesignerx.com/blog/audio-is-design-not-polish-a-sound-spec-your-small-team-can-actually-ship
- Delivery specs: WAV masters, mono diegetic vs stereo UI/music, true-peak ceilings, trim silence:
  https://sfxgen.site/sfx-specs
- Accessibility: no essential information by sound alone:
  https://satyajiit.dev/writing/accessible-mobile-games/

Project-internal sources: master directive + reconciliation rulings
(`../../studio/OPERATING-CONTRACT.md`),
canon facts via AGENTS.md/MEMORY.md summaries (marked L).
