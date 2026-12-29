# Cycle 3 — story world wiring + combat integration (town candidate)

Candidate only. Chapter 1 NOT READY, Gate 1A 0/18, strictly-final
art 0, nothing 100% done. Device/FPS/touch feel/fresh-player
playtest/listening/user look+story verdict: **NOT RUN**.
Independent QC: **NOT RUN** (maker lane; QC owed).
No delete, no publish/push/APK/spend. Raw store PNGs untouched in
`arena-blazium/local_assets/` (gitignored).

Visual proof (contains local store art — **DO NOT PUSH to public
repo**, same containment as cycle2 Lane A blocker):
`~/workspace/your_files/cycle3-integration/01_town_story_combat_1280x720.png`
(1280x720 game-size: objective "Face the Remnant", Elyra/Remnant HP
quiet staging, drawn touch joystick/ATK/USE/DODGE, gate opened;
Remnant dummy at right edge). Reproduce:
`xvfb-run blazium --path arena-blazium --resolution 1280x720 res://maps/briarford_cainos_proof.tscn -- --shot=story --out=/abs.png`

## What was wired

`arena-blazium/maps/story_world.gd` (new) + additive hooks in
`briarford_cainos_proof.gd` (shot game/overview stay story-free):

- **Interact triggers/staging** (8, mirroring
  `game/data/dialogue/triggers_ch1.json` guards/choices/objectives):
  banner shrine, roadside graves, corruption pocket, resonance
  gate (east soft gate stand-in, geography not canon-final), boss
  arena auto-entry, Alba kitchen (meal/Second Bowl), Alba rest,
  early-Briarford zone (solo/escort). Prompt `[E]`, choice pending
  lands nothing until picked (Esc skip retryable), exclusive choice
  pairs clear siblings, objective HUD follows story state.
- **Staging honesty**: Nia/Maren/Alba labelled placeholder markers
  stage only near a fireable trigger listing them; pre-found,
  companions never stage (no teleporting speakers). Second Bowl
  complete refuses until cart-home + staged flags. Canon dialogue
  text is NOT duplicated/invented here — game/ runner owns text;
  candidate records sequence/flags/readers. Meal plays branch
  readers in authored order (graves/Alba, banner/Maren, gate/Nia).
- **World swaps**: banner raised/left, grave flowers, pocket
  crystal colour by state, gate barrier+collider+BFS rect removed
  on open, shared table on complete.
- **Combat arena in town**: Lane B blade (A-114 one blade, shards
  attack-only), player health/hurtbox, Remnant dummy in east arena
  pocket, corruption pocket dummy west, shared attack-token pool,
  drawn responsive touch controls (now own town touch movement;
  town drag disabled when story is live), dash, HP/objective HUD.
  Boss entry hard-requires gate-open **in this candidate** (gate
  trigger exists before arena); alerted (resonance) / quiet
  (crank) staging. Corruption: mark/engage, loss clears engaged
  only + retry, win cleanses. Player death = retry-in-place.
- Bug found by integration test: auto boss trigger re-fired every
  tick and reset dummy HP — once-only guard added.
- `triggers_ch1.json` pending notes updated: arena candidate wired;
  game/ main gate trigger still owed, so boss_intro still does not
  hard-require in game/ data (anti-soft-lock).

## 55 failing asserts baseline -> 0

Baseline (cycle2 Lane C log): 746 tests / 46,146 passing / **55
failing**. Categorised and fixed at root, no test weakened to hide
a live behaviour:

| Root cause | Asserts | Fix |
|---|---:|---|
| 3D Briarford/greybox/west-route scenes deleted in Cainos pivot `d451b2ce`, tests pinned them | ~40 | Tests pin retirement + remaining live legs (catalog, composition fallback, chunk logic); Gate1A G3/A-104 legs explicitly NOT RUN, not upgraded |
| Enemy damage tier stale under only-3D placeholders (no sprite layer) | 9 | Production: `remnant_dummy._sync_damage_tier` computes tier/status without sprite layer; sprite-contract test uses `use_sprite_visual` seam |
| Chunk tick test loaded deleted greybox scene | 8 | Test registers own auto chunk on existing scene; production coordinator fails missing scenes cleanly (`scene_missing`, no engine-error cascade) |
| NPC shadow discs 8 -> 14 (6 detailed placeholders) | 1 | Pin 8 staged + 6 placeholder, discs = 14 |
| Main-chain id through unified trigger gate (cycle2 Lane C) | 1 | Test pins contract gate (wake startable fresh, refused once done) |
| (overlap in counts: engine-error asserts counted per cascade) | 55 total | — |

## Proof (maker, headless)

- `logs/01_cycle3_integration_test.log` — **PASS 34/34**
  (`arena-blazium/tests/test_cycle3_integration.gd`): guards,
  staging, choices, pocket mark/engage/loss/cleanse by live blade,
  gate crank->BFS open, boss quiet auto-enter, RED telegraph hits
  player in town (hp 88->76), blade kills boss, meal+readers,
  Second Bowl offer/unstaged-refusal/complete+table, rest, touch.
- `logs/02_town_selftest.log` — town selftest **PASS 14/14**
  (districts/BFS/golden walk/collision/camera/Y-sort unchanged).
- `logs/03_game_full_autotest.log` — full game suite via
  `tools/run_blazium.sh autotest` (import enforced):
  **746 tests / 46,220 passing asserts / 0 failing**, exit 0.
  Orphaned Objects 499 (was 1,391 in baseline log; still open).
- Targeted: all 13 previously-failing game test files PASS
  individually; arena town test updated to cycle2 town reality
  (60x34, 10 houses, Shop) PASS; combat candidate 38/38, cycle2
  Lane B 39/39, blade suite PASS (unchanged counts).
- gdlint PASS on new/changed arena files; game files keep
  pre-existing definition-order/max-returns classes (not new).
- Story validator PASS (27 seqs/rules, writers 28, readers 26).

## NOT RUN / owed

Independent QC, user look/story verdict, POCO device/FPS/touch/
thermal, fresh-player playtest, listening, canon dialogue text
playback in the 2D town, save persistence for candidate flags,
cast art for staging markers (placeholders), game/ main gate
trigger + 2D town landing in game/, Gate 1A criteria (0/18).
