# Eclipsia Ch1 story staging + dialogue-audio audit — 2026-12-26

Status: **candidate, NOT final.** Text dialogue only, no voice
acting (Neonyne, 2026-12-26); Chapter 1 dialogue only authorised,
no later-chapter dialogue drafted or touched. Audio remains
production candidate at −18 LUFS stems; Neonyne listening + POCO
speaker/headphone mix still owed. No APK/publish/GitHub/delete.
Skill: `eclipsia_game_dev` (canon invariants, dialogue scope).

## Audio wired this pass (DialogueBox only, no other code touched)

Wiring **66/111** (was 65/111; validator recount). One clip wired
from an existing dialogue event, no invented gameplay event, no
combat/level/HUD files touched (other teams' code avoided):

- `sfx_sanctuary_cleanse` (H-08, registry trigger "cleanse/secured
  steady tone", visual twin "secured steady light", 1.1 s, peak
  −8 dBFS) plays priority 0.7 when stage line `ch1_boss_006` is
  shown ("It falls. The shrine light steadies, and stays.").
  Distinct from `sfx_sanctuary_secured`, which fires on sanctuary
  rest in the bootstrap — no double cue. Skipping the outro scene
  before that line keeps it silent, same as the existing
  `ch1_sanc_009` → `sfx_dual_blades_assembly` cue.

Rejected as faking (left unwired, awaiting owner events): gate
open/denied (no gate event in dialogue), level-up/pickup (naming
and herbs are not those systems), sanctuary menu open/close
(dialogue box is not the sanctuary menu), analysis-complete
(Maren's boss hint is spoken advice, not the analysis system),
Dawnbrand cast/impact, swing/finisher, enemy/boss impacts,
feedback/repair/low-HP, landing/skid. 45 clips remain unwired.

## Staging continuity audit (chapter1.ink × Chapter1Staging)

103 lines, 9 knots, speakers elyra=40 nia=24 maren=19 alba=7
stage=13. Spine and speaker placement checked line-by-line
against `Chapter1Staging` gates/anchors and canon invariants:

| Beat | Trigger | Speakers staged where lines require | Verdict |
|---|---|---|---|
| Wake | game_start | Elyra alone, crater; no companion lines | ✓ |
| First fight | first_combat | Elyra alone; shards snap (white) | ✓ |
| Found | meet_nia_maren | Road anchors (approach, south of stairs); lines send party TO sanctuary; gate requires first_combat seen + approach zone + radius | ✓ |
| Sanctuary | sanctuary_resonance | Shrine markers after escort; resonance/Dawnbrand by shrine, not protecting Nia; Maren hints only ("old songs", retracts) | ✓ |
| Naming | name_accept | Same shrine markers, after resonance, before meal; "El" not used; single accept choice, no branching | ✓ |
| Boss intro | remnant_boss_intro | Clearing south edge; gate requires naming seen (Maren says "Elyra"), boss alive/unengaged, Elyra ≤9.5; purple = corruption only, blades white | ✓ |
| Boss outro | remnant_boss_outro | Companions walk to Elyra (≤4.0 gate); never after meal; cleanse cue on light-steadies line | ✓ |
| Meal | first_meal | Beside Alba anchor, Briarford; register beside ordinary names; first food | ✓ with note below |
| Close | chapter1_close | Beside Alba; "downstairs" line vs exterior anchors | ⚠ note below |

Canon guardrails hold throughout: no creator/purpose/entity
reveal (hint tier only), no respawn reference, Maren suspects
only and says nothing confirmatory, Dawnbrand by sanctuary
resonance, naming before meal, white crystals / purple
corruption only, death-to-sanctuary never mentioned.

### Open staging notes (not fixed here — level/presentation owned)

1. **Meal/close interior vs exterior anchors.** Lines are interior
   (soup, register, bed, "we are downstairs"), but companions wait
   at exterior Briarford anchors beside Alba's house. The bootstrap
   has an "Alba interior cutaway + night close" presentation note,
   so this may already read correctly in-engine — needs a real
   screenshot check at phone size, not assumed. If the cutaway does
   not cover the close scene, "downstairs" will mismatch sprites.
2. **Boss-intro voice distance.** Maren speaks from the clearing
   south edge while Elyra may be up to 9.5 units from the boss;
   acceptable as a shouted warning, but verify on screenshot that
   Maren is on-screen when the line plays.
3. **Remnant warning → naming interrupt.** Sanctuary scene ends
   "behind me is better", then naming delays the fight ("Wait.
   Before fighting"). Intentional and in character for Nia, but
   the causeway threat must not visibly arrive during naming —
   encounter timing is level/combat owned, verify in playtest.

## Proof

- `python3 Tools/validate_dialogue.py` — 14/14 PASS (103 lines,
  9 knots/triggers, box fit, choices, compiled tags).
- `python3 Tools/validate_audio.py` — PASS, 66/111 wired
  (see CH1-AUDIO-AUDIT.md update for counts/LUFS record).
- `bash Tools/run_self_tests.sh` — 27/27 suites, ALL GREEN
  (DialogueSelfTests pass; Presentation incl. DialogueBox compiles).
- Not proven: audibility/taste of the new cue in mix, interior
  cutaway read, on-screen speaker framing. Those need listening
  (Neonyne/POCO) and real in-game screenshots.

## Update — 2026-12-26 (audio+story team, presentation notes addressed)

Status unchanged: **candidate, NOT final.** No canon or dialogue
text changed (103 lines, validator 14/14); staging/presentation
code + docs only. The three open notes above:

1. **Meal/close interior framing — fixed gate, framing measured.**
   The cutaway alcove already stages at marker_alba for
   first_meal (hearth) / chapter1_close (night), and the
   Briarford companion anchors sit inside its 7×5 floor
   footprint; Elyra triggers within 1.4 of Alba, so all speakers
   are within ~2.9 ground units of her and the alcove's render
   footprint (~10×5) fits the landscape view (~21×12 at ortho
   half-height 6) even with deadzone offset. The real gap was
   timing: the meal could fire while Nia/Maren were still
   walking the follow escort. `QueueAlbaDialogue` now also
   requires `Chapter1Staging.CompanionsPresentForAlbaScene`
   (both within 4.0 of Elyra, outro radius; follow catch-up
   guarantees arrival, chained close inherits presence).
   Screenshot at phone size still owed to confirm the read.
2. **Boss-intro voice distance — fixed gate.** Intro previously
   required only Elyra ≤9.5 from the boss; on a side entry Maren
   at the clearing edge could be ~10 ground units away, off-screen
   in iso render x. `ShouldFireBossIntro` now also requires both
   companions ≤5.0 (`BossIntroCompanionRadius`) from Elyra —
   worst render offset plus deadzone/lookahead stays inside the
   16:9 half-view, and the authored stair-crest entry (2.5/3.6
   from anchors) passes naturally. Rushing past them engages the
   boss and the outro supersedes the intro; nothing soft-locks.
3. **Naming interrupt vs causeway threat — verified safe, no
   change.** Naming chains directly behind resonance and dialogue
   pauses the sim (`GreyboxBootstrap.Update` returns while a
   scene is open; enemies/boss tick only in `TickSim`, companion
   escort starts only on naming finish), so no threat can visibly
   arrive during the naming scene. After it, the boss intro
   additionally waits for companions at the clearing edge.

Proof: `python3 Tools/validate_dialogue.py` **14/14 PASS**;
`bash Tools/run_self_tests.sh` **27/27 ALL GREEN** incl. three
new DialogueSelfTests checks (boss intro held far from
companions, meal presence held/open); mutation check — disabling
both new gates fails exactly those checks, then reverted.
Not proven: interior cutaway read and speaker framing on a real
phone-size screenshot; listening/POCO mix (see audio audit,
now 98/111 wired).

## Update — 2026-12-27 (audio+story team, re-verification)

104 lines now (meal stage line `ch1_meal_000` added since the
103-line audit). Found + fixed drift: shipped
`Resources/Dialogue/chapter1.json.txt` was still the 103-line
compile, so the interior meal framing line never played
in-game; synced byte-identical to the current compiled JSON.
Canon guardrails re-checked in the ink: no creator/purpose/
entity reveal, Maren suspects only ("old songs", retracts),
white shards / purple corruption only, naming before meal,
no "El", no respawn reference, text only/no voices.
Presentation notes re-verified against current code:
(1) meal/close — `CompanionsPresentForAlbaScene` gate present
in bootstrap QueueAlbaDialogue, interior stage line now
actually shipped; phone-size screenshot still owed.
(2) boss-intro voice distance — `BossIntroCompanionRadius`
5.0 gate present in `ShouldFireBossIntro`.
(3) naming interrupt — dialogue pauses sim, escort starts on
naming finish; threat cannot arrive mid-scene.
Proof: `validate_dialogue.py` 14/14 PASS (104 lines, 9
knots/triggers); `validate_world_text.py` 8/8 (41 strings).
Not proven: interior cutaway read / speaker framing on a
real phone-size screenshot; any listening (Neonyne/POCO).
