# Eclipsia Ch1 audio audit — 2026-12-26 (audio team)

Status: **production candidate, NOT final.** 0 audio files are final:
Neonyne listening verdict, POCO speaker/headphone mix test, and
in-context fatigue/telegraph-blind-listen checks are still pending.
Agents cannot hear; everything below is measurement + wiring proof.
No publish. Skills: `eclipsia_game_dev` (soundtrack-deep-merge,
atmosphere-input-audio-merge), `game_making_workflow/teams.md` audio
team. SPEC: `ruinlight-design/chapter1-assets/SPEC.md` §6 (G-01,
H-01..H-12, H-13 folded). Prior QC: `QC-UI-AUDIO.md` (PASS candidate).

## Inventory vs SPEC (111 files, 12 MB)

| Set | Files | SPEC | Note |
|---|---|---|---|
| G-01 West track | 5 stems | 1 track, stems | explore/combat/boss/sanctuary/close, 72 BPM, 8 bars, 26.667 s each |
| H-01 UI | 7 + save + unlock | move/confirm/cancel/advance/choice/skip/unlock/save/denied | complete |
| H-02 Movement | 22 | 6 surfaces ×3, dash ×2, landing/skid | complete |
| H-03 Dual Blades | 9 | swing×4 hit×4 finisher | step-in sound missing (deviation) |
| H-04 Dawnbrand | 4 | cast/arc/impact/ready | complete |
| H-05 Feedback | 12 | 12 named | complete |
| H-06 Enemies | 20 | 4 roles ×5 | complete |
| H-07 Boss | 8 | rise/3 telegraphs/slam/sweep/stagger/defeat | banner-shroud cloth missing (deviation) |
| H-08 Sanctuary | 9 | hum/resonance/assembly/heal/cleanse/menu×2/secured/repair-confirm | candles folded into hum |
| H-09 World | 7 | pool/gate×2/pickup/level-up/interact×2 | complete |
| H-10 Battlefield | 1 × 60 s | 60–120 s + boss-arena variant | boss variant missing (deviation) |
| H-11 Briarford | 3 × 40 s | day/hearth/night | complete |
| H-12 Road/ruins | 2 × 40 s | road, ruins/graves, approach | graves/ruins combined into road loop (deviation) |

Original numpy synth, seeds/triggers/visual twins/licence in
`Assets/Audio/audio_registry.json`. No samples, no voices (text
dialogue only), no FMOD/Wwise, free/local only. Timbeaux SFX /
Music For Your RPG packs: listed in `Docs/THIRD_PARTY.md`, **not
downloaded, not used** — licence/fit unverified until downloaded
and checked; current set needs neither.

## Loudness / loops (ffmpeg ebur128, all 13 loops, 2026-12-26)

Music target −18 ±2 LUFS, −1 dBTP: explore −18.2/−5.9, combat
−17.0/−3.3, boss −18.1/−4.4, sanctuary −18.1/−6.0, close
**−18.0/−9.4 after fix** (was −14.0 LUFS, 4 LU over target — would
jump on crossfade; −4.0 dB re-export, registry updated).
Ambience: battlefield −23.1, Briarford day −22.5, hearth −24.2,
night −26.7, road/ruins −23.0, Aldenmere approach −27.5,
sanctuary hum −27.8, corruption pool −25.3 LUFS (≈5–9 LU under
music; approach/hum may be inaudible on POCO speaker — device check).
Summed stems at unity clip (explore+boss TP +0.7); at in-game music
volume 0.45 worst triple-sum TP −4.8 dBFS, plus priority duck to
35% — safe by construction. **No DSP limiter exists or is claimed.**
Loop seams: worst −33.1 dBFS sample delta (validator, all 13).
Formats: 48 kHz; loops stereo Vorbis 160 kbps streaming import;
one-shots mono WAV, decompress-on-load PCM import.

## Wiring (ProductionAudio)

Found: only 10/111 clips copied to `Resources/Production/Audio`
(the only path ProductionAudio loads) and 6 call sites — 101 clips
could never play. Fixed:

- All 111 clips byte-copied to Resources with fresh GUIDs
  (validator-enforced byte-identical). Cost: +12 MB in build
  (5.6 MB WAV PCM + 5.3 MB OGG); Addressables migration is the
  later fix, not done here.
- Import `normalize: 1 → 0` on all 222 audio metas so authored
  loudness tiers survive import (unverified in-editor).
- `ProductionAudio` v2: 12-voice pool with 3 priority-reserved
  voices (telegraphs can't be stolen by footsteps/UI), pitch-jitter
  variant rotation, 1-bar (3.333 s) equal-power music crossfade,
  2 s ambience crossfade, priority duck 35%, dialogue duck 55%,
  perceptual Music/SFX/Ambience volume API (no settings UI yet),
  pause handling, honest candidate labelling (was "[FINAL]").
- New hooks in GreyboxBootstrap: battlefield ambience at start,
  dialogue duck, dash variants, blade-hit variants (was fixed
  hit_1), enemy defeat, player hit / heavy hit (priority), death
  transition (priority), boss defeat + sanctuary-stem crossfade,
  sanctuary secured tone. **19/111 clips now wired.**

Still unwired (candidate, needs owner events — not faked):
combat/boss/close stems + zone ambience switching (no music-state
machine), footsteps (no surface/step event), swing whiff (no
swing-started event in CombatTickResult), enemy role telegraphs
beyond frontline (SyncEnemyViews hardcodes frontline), boss
telegraph/attack SFX, UI/dialogue SFX (DialogueBox/HUD hooks),
repair/low-HP/level-up/pickup/interact/gate, sanctuary hum/pool
proximity loops, volume sliders UI, DSP limiter.

## Proof

- `python3 Tools/validate_audio.py` — 15/15 PASS (registry/files/
  WAV peaks/OGG seams/Resources byte-identity/meta/GUIDs/call-site
  keys/LUFS record). Wired into `run_validators.py`:
  **80/80 checks, 5 validators PASS**.
- `bash Tools/run_self_tests.sh` — all assemblies compile
  (Gameplay + Presentation incl. new audio code), **20/20 suites
  PASS, ALL GREEN**.
- Not proven: audibility/taste/motif, telegraph distinctness,
  fatigue, POCO speaker vs headphones, in-game mix under combat,
  import-normalize behaviour in editor. Those close candidate →
  final, with Neonyne's ears.

## Update — 2026-12-26 (audio team, second pass)

Status unchanged: **production candidate, NOT final, 0 final.**
Listening owed: Neonyne verdict on motif/timbre/fatigue, POCO
speaker + headphone mix, telegraph blind-listen distinctness
(enemy roles + boss), ambience audibility (approach −27.5 /
hum −27.8 LUFS may vanish on speaker). No voices, no APK/publish.

Fresh measurement (ffmpeg, all 111 shipping files): 48 kHz all;
no peak above −1.5 dBFS (hottest: boss slam −1.5, boss telegraphs
−2.0/−2.5, mean ≈−8 dB — loudest tier by design, priority-ducked);
footsteps −18 peak / ≈−34 mean (quietest, fatigue-safe, may need
+gain on speaker — device check, not guessed here). Loops
re-measured ebur128: stems explore −18.2, combat −17.0, boss
−18.1, sanctuary −18.1, close −18.0 LUFS (target −18±2 ✓, TP
≤−3.3); ambience −22.5..−27.8 LUFS. Registry values exact.

Wiring now **63/111 reachable** (validator recount: direct calls
incl. ternaries, variant bases incl. surface footsteps, zone/feel
mapping tables, combat-layer hook; claim arrays not counted) —
up from 19/111 at first audit via CandidateIntegration zone
loops/stems/footsteps, DialogueBox UI, GameFeelDirector boss
telegraphs/intro/phase/refusal/Dawnbrand-ready. 48 unwired, all
awaiting owner events (not faked): swing whiff ×4 + finisher,
Dawnbrand cast/impact, enemy alert/attack/hit + non-frontline
telegraph/defeat ×15, boss slam/sweep impact, feedback
(weakness/resist/stagger/shield/low-HP/analysis/repair ×3),
sanctuary menu/cleanse/repair-confirm/assembly, gate ×2,
pickup/level-up, landing/skid.

ProductionAudio fixes/hooks this pass (audio-owned files only):
priority voices are now truly reserved 9..11 (before: priority
round-robined 0..11, so a footstep could cut a telegraph — the
doc claim was false); per-base variant cursors; same-key
retrigger cooldown 45/30 ms anti-stack; optional stereo pan
(±0.7 clamp) on Play/PlayVariant for directional telegraphs
(callers to pass sign of source−player x); `SetCombatLayer(0..1)`
adaptive hook — combat stem sample-synced over explore, 1-bar
fade in / 2-bar out, auto-off on boss/sanctuary/close, inactive
stem stopped (caller owns aggro hysteresis; no caller yet);
StopMusic/StopAmbience zero volumes. Still no DSP limiter
(protected by construction: voice cap, 0.9 cap, ducking,
cooldowns) and no settings UI for the volume API.

Proof: `python3 Tools/validate_audio.py --lufs` **21/21 PASS**
(63/111 wired, peak ceiling, LUFS re-measure exact);
`bash Tools/run_self_tests.sh` **26/26 suites, ALL GREEN**
(Gameplay assembly incl. ProductionAudio compiles). Not proven:
anything audible — see listening owed above.

## Update — 2026-12-26 (story+audio team, dialogue-owned hooks)

Status unchanged: **production candidate, NOT final, 0 final.**
Agents cannot hear; measurement + wiring proof only. No voices.

Wiring now **65/111 reachable** (was 63/111; 46 unwired, all still
awaiting owner gameplay events — swing whiff/finisher, Dawnbrand
cast/impact, enemy alert/attack/hit + non-frontline cues, boss
slam/sweep impact, feedback/repair/low-HP, sanctuary menu/cleanse/
repair-confirm, gate ×2, pickup/level-up, landing/skid — none
faked). Two clips wired from existing dialogue events in
`DialogueBox` only (no new/invented events, no combat/level edits):

- `sfx_dual_blades_assembly` (H-08, registry trigger "Dual Blades
  assembly", visual twin "shards divide into two blade lines")
  plays priority 0.8 when stage line `ch1_sanc_009` is shown;
  skipping the scene before that line keeps it silent.
- `sfx_ui_tap` (H-01 "UI navigate/tap") plays 0.4 on
  tap-to-complete-typewriter, distinct from `sfx_dialogue_advance`
  on actual advance.

Loudness unchanged (no clip re-exports): stems re-measured
explore −18.2, combat −17.0, boss −18.1, sanctuary −18.1,
close −18.0 LUFS (target −18±2 ✓, TP ≤−3.3 dBTP).

Proof: `python3 Tools/validate_audio.py --lufs` **21/21 PASS**
(65/111 wired); `python3 Tools/validate_dialogue.py` **14/14
PASS**. Self-tests at run time: DialogueSelfTests recovery checks
pass; 2 shrine-unlock checks + 3 CandidateIntegration placement
checks failing in concurrent teams' in-progress work, not audio.
Not proven: anything audible — Neonyne listening + POCO speaker/
headphone mix still owed for candidate → final.

## Update — 2026-12-26 (audio+story team, cleanse cue + staging audit)

Status unchanged: **production candidate, NOT final, 0 final.**
Listening owed: Neonyne verdict, POCO speaker/headphone mix,
telegraph blind-listen. No voices; Ch1 dialogue only.

Wiring now **66/111 reachable** (was 65/111; 45 unwired, all
awaiting owner gameplay events — none faked). One clip wired
from an existing dialogue event in `DialogueBox` only:
`sfx_sanctuary_cleanse` (H-08 "cleanse/secured steady tone",
visual twin "secured steady light") plays priority 0.7 on stage
line `ch1_boss_006` ("the shrine light steadies, and stays");
distinct from the sanctuary-rest `sfx_sanctuary_secured`, and
skipping the outro keeps it silent. Rejected as faking: gate,
level-up/pickup, sanctuary-menu, analysis cues on dialogue lines.

Story staging continuity audit (103 lines × Chapter1Staging
gates/anchors × canon): spine, speaker placement and guardrails
pass; three open presentation notes (meal/close interior vs
exterior anchors, boss-intro voice distance, naming interrupt
vs causeway threat timing) in `Docs/CH1-STORY-STAGING-AUDIT.md`.

Proof: `python3 Tools/validate_audio.py` **16/16 PASS**
(66/111 wired, stems −18.2/−17.0/−18.1/−18.1/−18.0 LUFS,
target −18±2 ✓); `python3 Tools/validate_dialogue.py`
**14/14 PASS**; `bash Tools/run_self_tests.sh` **27/27 suites, ALL GREEN** (incl. DialogueSelfTests; Presentation incl. DialogueBox compiles). Not proven: anything audible.

## Update — 2026-12-26 (audio+story team, real-event wiring pass)

Status unchanged: **production candidate, NOT final, 0 final.**
Agents cannot hear; measurement + wiring proof only. No voices,
no APK/publish/GitHub/delete. Wiring **98/111 reachable** (was
66/111; validator recount), +32 clips, every hook a real existing
sim/HUD/presentation state edge in `GreyboxBootstrap` only — no
invented gameplay events, no combat/level/art/VFX/validator edits:

- Dual Blades swing whiff ×4 at swing start (`Chain.SwingId`/
  `HitIndex`, Dual Blades form only) + finisher ring on the 4th
  chain hit's open window (was generic blade-hit for all sources).
- Dawnbrand sequencing fixed: cast cue at `CastStarted`, arc on
  `CastResolved`, impact only when the resolve lands hits (was:
  arc at cast start, blade-hit on impact). Non-Dawnbrand casts
  have no clips and no longer borrow Dawnbrand's voice.
- Enemy role identity ×18: alert (Idle/Return→Alert edge, once
  per aggro), attack (strike resolve, hit or dodged), hit and
  defeat (HP-drop / HP-to-zero edge, burn kills included;
  generic frontline defeat on kill count removed), telegraph
  (was frontline for every role) — swarm/frontline/rusher/shield,
  panned in iso render space. Caster/Bruiser have no authored
  takes and fall back to the frontline voice so no damaging
  attack is silent; their own takes are owed.
- Boss slam/sweep impact at strike resolve (pool: no impact
  clip authored, telegraph cue only); gate-resonance-open on
  the tick the Aldenmere checkpoint gate actually opens.
- Combat stem now has its caller: `SetCombatLayer` layers over
  explore while any pack enemy is Alert/Combat, 4 s hold after
  aggro clears, off under dialogue/boss/non-explore stems
  (previously counted wired as a hook with no caller — now true).
- Low-HP warn on entering HUD `LowHp` (≤30%, LOW label/pulse
  twin), re-armed above 35%; repair-complete on the unique
  repair-pool-spend + HP-gain tick signature; repair-denied on
  the two repair refusal strings (generic denied no longer
  stacks under it); landing on the dash-end edge.

Still unwired (13, each missing its owner event — not faked):
weakness/resist/stagger-break/shield-block (hit-outcome/affinity
not surfaced to presentation; needs a combat-owned result flag),
analysis-complete (no analysis system), repair-start (repair is
instant, no channel to start), sanctuary menu open/close +
sanctuary repair-confirm (no sanctuary menu/service), gate-denied
(gates block silently, no denied event), pickup/level-up (no
pickup system, level fixed in Gate 1A), skid (no skid state).

Loudness unchanged (no clip re-exports): stems re-measured
explore −18.2, combat −17.0, boss −18.1, sanctuary −18.1,
close −18.0 LUFS (target −18±2 ✓, TP ≤−3.3 dBTP).

Proof: `python3 Tools/validate_audio.py --lufs` **21/21 PASS**
(98/111 wired, LUFS re-measure exact); `python3
Tools/validate_dialogue.py` **14/14 PASS** (103 lines unchanged);
`bash Tools/run_self_tests.sh` **27/27 suites, ALL GREEN**
(Presentation incl. bootstrap compiles; DialogueSelfTests incl.
new staging-gate checks, mutation-checked). Not proven: anything
audible — Neonyne listening + POCO speaker/headphone mix,
telegraph/alert blind-listen distinctness per role, swing/hit/
enemy-body layer balance and fatigue still owed for final.

## Update — 2026-12-26 (audio team, wiring verification pass)

Status unchanged: **production candidate, NOT final, 0 final.**
Agents cannot hear; measurement + wiring proof only. No voices,
no FMOD/Wwise, no APK/publish/push/delete.

Wiring **102/111 reachable** (validator recount after fixing its
blind spot: dynamic `EnemyAudioKey(role, ev)` keys were not
expanded, so it under-reported 82/111; Caster/Bruiser pairs are
not counted because those 10 clips do not exist). Since the
98/111 pass, parallel wiring added weakness/resist affinity
layers, shield-block (enemy + boss shield absorb) and
stagger-break (interrupt edge). Verified reachable by event:
Dual Blades swing ×4/hit ×4/finisher, Dawnbrand
cast/arc/impact/ready, dash ×2 + landing, footsteps 6 surfaces
×3 (zone surface + ford stones, variant rotation + pitch
jitter), enemy alert/telegraph/attack/hit/defeat ×4 roles
(panned, telegraph priority), boss rise/telegraph ×3/slam/
sweep/stagger(phase)/defeat, sanctuary
resonance/heal/secured/cleanse/hum/assembly, gate-open, UI +
dialogue + map + interact prompt/confirm, meal interact +
close unlock/save stingers, low-HP, repair complete/denied,
player hit/heavy, death. Adaptive music: explore + combat
layer (aggro, 4 s hold), boss, sanctuary (rest/meal/boss
clear), close (night); branch ambience battlefield/road-ruins/
Briarford day/hearth/night/Aldenmere approach/sanctuary hum/
corruption pool by zone. `ProductionAudio` fix: combat layer
now truly gated to the explore stem (a caller re-asserting
intensity under boss/sanctuary/close could resurrect it;
target asserted there now starts when explore returns).
Ducking verified in code: priority cues reserved voices 9..11,
music+ambience to 35% for cue length (≤2.5 s, fast attack),
dialogue 55%, combined = minimum; same-key 45/30 ms anti-stack.

Still unwired (9, each missing its owner event — not faked):
analysis-complete (no analysis system), repair-start (repair
instant, no channel), sanctuary menu open/close +
sanctuary repair-confirm (no sanctuary menu/service),
gate-resonance-denied (gates block silently, no denied event),
pickup-material + level-up (no pickup system, level fixed in
Gate 1A), skid (no skid state). Missing clips (not in the 111):
Caster/Bruiser enemy takes ×10, form-switch morph, non-Dawnbrand
skill/ultimate cues (locked in Ch.1), boss pool impact.

Measurements (ffmpeg ebur128, shipping Resources copies): stems
explore −18.2/TP −5.9, combat −17.0/−3.3, boss −18.1/−4.4,
sanctuary −18.1/−6.0, close −18.0/−9.4 LUFS (target −18±2 ✓);
ambience battlefield −23.1, Briarford day −22.5, hearth −24.2,
night −26.7, road/ruins −23.0, Aldenmere approach −27.5,
sanctuary hum −27.8, corruption pool −25.3 LUFS. All 111:
48 kHz, WAV mono one-shots / OGG stereo loops, worst loop seam
−33.1 dBFS, no peak above −1.5 dBFS, 11.1 MB, licence
"original synth, project-owned" ×111 (registry seeds/triggers).

Proof: `python3 Tools/validate_audio.py --lufs` **21/21 PASS**
(102/111 wired, LUFS re-measure exact); `bash
Tools/run_self_tests.sh` all 8 assemblies compile (incl.
Gameplay/ProductionAudio + Presentation), **26/27 suites PASS**
— 2 VisualKeySelfTests lane-tile failures in the level team's
in-progress map work, not audio. Not proven: anything audible —
Neonyne listening + POCO speaker/headphone mix, telegraph
blind-listen, fatigue and approach/hum audibility still owed.

## Integrator ticket C update (2026-12-26): gaps closed, 123 clips

Missing clips authored by original numpy synth
(`Tools/make_ch1_audio_gaps.py`, deterministic seeds, no samples/
voices): Caster ×5 (glassy detuned chirps) + Bruiser ×5 (low
armour thumps/clank) enemy takes, `sfx_crystal_morph` (0.35 s
white-shard arpeggio = morph time), `sfx_boss_pool` (pool resolve
impact). Registry 111 → 123; masters + byte-identical Resources
copies + metas. Wiring: EnemyAudioKey now resolves for all six
roles, morph plays on FormSwitchStarted, boss pool impact on pool
strike resolve, sanctuary menu open/close play from PauseMenu at
a sanctuary. Wiring now **116/123 reachable**; still unwired (7,
no owner event, not faked): analysis-complete, repair-start,
sanctuary repair-confirm, gate-resonance-denied, pickup-material,
level-up, skid. Proof: `python3 Tools/validate_audio.py` 16/16
PASS (116/123 wired); self-tests 29/29. Listening/POCO mix proof
still owed — candidate, not final.

## Update — 2026-12-27 (audio+story team, 7-clip re-audit)

Status unchanged: **production candidate, NOT final, 0 final.**
Agents cannot hear; measurement + wiring proof only. No voices,
no APK/publish/GitHub/delete/canon change. Wiring stays
**116/123** — all 7 unwired clips re-checked against current
code, none has gained a real owner event, none faked:

- `sfx_analysis_complete` — no analysis system; bootstrap
  JournalFacts comment: "Analysis/herb-bundle have no runtime
  system yet", `AnalysisDone` never set true at runtime.
- `sfx_repair_start` — repair still instant in CombatLoop
  (spend+heal same tick, complete/denied cues wired); a start
  cue would fake a channel and stack under complete.
- `sfx_sanctuary_repair_confirm` — PauseMenu sanctuary rest row
  is informational only (`Row(...) { }`, no action/service);
  no repair service to confirm.
- `sfx_gate_resonance_denied` — gates still block silently;
  no denied event and no locked-motif/reason visual twin.
  Push-detection would be a new level/presentation feature,
  not an existing owner event.
- `sfx_pickup_material` — no pickup/collect system; herb
  bundle journal entry stays locked for the same reason.
- `sfx_level_up` — `CombatLoop.Level` set once at construction,
  no XP/gain path in Chapter 1.
- `sfx_skid` — no skid/slide state; movement is direct-velocity,
  dash-end already plays `sfx_landing`.

Dialogue drift fixed (story-owned): shipped
`Resources/Dialogue/chapter1.json.txt` was the stale 103-line
compile, missing `ch1_meal_000` ("Inside Alba's kitchen…"), so
the meal interior framing line never played in-game. Synced
byte-identical from the current 104-line compiled
`chapter1.json`. Staging notes re-verified in code: meal/close
companion-presence gate, boss-intro companion radius 5.0,
naming sim-pause — all present (see CH1-STORY-STAGING-AUDIT).

Proof: `validate_dialogue.py` 14/14 PASS (104 lines);
`validate_world_text.py` 8/8 PASS (41 strings);
`validate_audio.py --lufs` re-run this pass (see report).
Listening owed unchanged: Neonyne verdict, POCO
speaker/headphone mix, telegraph blind-listen, fatigue,
approach/hum audibility. Volume sliders UI for the
ProductionAudio Music/SFX/Ambience API still does not exist
(PauseMenu has shake/flash/mirror/text only) — UI-owned,
not added unverified here.

## Update — 2026-12-27 (agent 10/16: volume sliders)

Volume UI now exists: pause/sanctuary menu -> Audio page with
Master/Music/SFX/Ambience sliders wired to the real
ProductionAudio group gains (no AudioMixer asset; group gains
are the mixer), perceptual squared curve, master multiplies
every group (0 = silence), persisted in PlayerPrefs
(`eclipsia.audio.*`, flushed on slider release/menu close),
music/ambience react live, SFX from next cue + Test sound row.
7 unwired clips re-audited again: still no honest owner event
(analysis/repair-start/sanctuary-repair-confirm/
gate-resonance-denied/pickup-material/level-up/skid), none
faked; wiring stays 116/123. Proof: Roslyn compile all
assemblies + self-tests 30/30 ALL GREEN on the unfrozen tree.
Note: `validate_audio.py` currently crashes on missing
`Assets/Audio/SFX/UI/sfx_ui_tap.wav` — a parallel dedupe pass
removed the Assets/Audio master copies (Resources runtime
copies intact, 123 clips); validator/registry update owed by
that ticket/integrator. Listening/device mix still owed;
candidate, not final.
