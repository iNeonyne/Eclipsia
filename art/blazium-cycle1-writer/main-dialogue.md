# Eclipsia Blazium Cycle 1 — Chapter 1 Main Dialogue Audit

**Role:** MAIN story+dialogue writer (audit only; no canon edits made)
**Scope read:** `eclipsia_game_dev` skill; canon §31/§32/§34 (plus §25.7/§27 where they govern Dawnbrand/naming); handoff doc 02; voice cards (Elyra/Nia/Maren/Alba); `~/workspace/Eclipsia-Godot/data/dialogue_ch1_main.json`, `dialogue_index.json`, `data/README.md`; `scripts/main.gd`, `scripts/dialogue.gd`, `scripts/autotest.gd`, `scripts/shard_forms.gd`.

## Verdict

| Layer | Verdict |
|---|---|
| Main dialogue **text** (canon, voice, Dawnbrand, shard wording) | **PASS — candidate**, with 4 minor line fixes proposed below. Not final: independent QC + blind attribution on *this* text still owed. |
| Main dialogue **trigger wiring / playability** | **FAIL** — 1 of 15 main sequences is wired (`ch1_wake`); 14 main sequences (and all 7 side sequences, 22 total) have trigger *labels* only, no call sites, no NPC/place staging, no story flags. |
| Runtime / device / blind-voice proof | **NOT RUN** in this audit. Per canon §34.6, NOT RUN ≠ PASS; data validation ≠ trigger proof ≠ device proof. Gate 1A stays 0/2, Chapter 1 not done. |

Counts verified by parsing the JSON: 15 main sequences, 122 text lines + 1 choice entry (123 entries, all IDs unique); index claims 15 main + 7 side = 22 sequences (`data/dialogue_index.json`), matching the autotest's `sequences == 22` check (`scripts/autotest.gd:95-97`).

---

## 1. Canon consistency — PASS

- **Beat order matches doc 02 Ch.1** (wake → Nia/Maren find her on the Millow herb run → first sanctuary → Dawnbrand by resonance → naming → remnant boss → first meal at Alba's → close): sequences in `dialogue_ch1_main.json:18,65,107,234,326,395,427,459,561`. Naming precedes the meal, as §31.4 requires; Alba enters "Just Elyra" in the register beside ordinary names (`ch1_meal_012-016`), per §25.7.
- **Knowledge tiers held.** No Aevon, creator, entity, purpose, or respawn reference anywhere in the 122 lines (scanned). Maren only suspects: "Dawnbrand. A word from old songs. It may not fit." / "Old songs. Half wrong. I do not know which half." (`ch1_sanc_012/014`, json:296) — hint tier, self-labelled as possibly wrong, exactly the doc 02 suspicion bound. His close-scene evasion ("Old songs. Rest first.", `ch1_close_006`) keeps the silence arc intact without lying about knowing.
- **Dawnbrand wake is resonance, not protection.** Shrine light answers untouched, cracked shards brighten "edge first, like dawn on glass," Elyra: "Something is turning. Inside. It fits." (`ch1_sanc_001-006`). Nia is never the cause; Elyra's protective line ("Behind me is better", `ch1_sanc_017`) comes *after* the unlock. Correct per skill invariant and §27.2 (Dual Blades/Radiance, Ch.1, Dawnbrand resonance at first sanctuary).
- **Ordinary-life want planted:** soup, "More, please," "Teach me the soup… So I remember it correctly," roof/door/bed (`ch1_meal_007-018`, `ch1_close_001-003`) — doc 02's first-meal/recipe beat and Elyra learning to enjoy food/rest.
- **Seraphine clue at correct tier:** closing stage line "the sanctuary light is still lit" (`ch1_close_009`, json:608) is the §25.10 Ch.1 deniable trace — stage direction only, nobody confirms anything.
- **Speaking ledger:** main speakers are only Elyra/Nia/Maren/Alba + stage; no ambient speakers, Captain Vey and Tomas Reed neither speak nor are named (Veywatch is a place name only, `ch1_early_veywatch_*`). Consistent with §31.2 (2/2 full, the two new speakers are side-quest-only). `play_window: ch1`, `text_only: true`, `status: candidate` declared at file level (json:2-7) per §31.3.
- **Fixed story, no branching:** the single choice is one acceptance verb, "Accept the name" (`ch1_naming_choice`, json:356-365) — the §25.7 player-verb acceptance, no outcome branch. Line lengths all ≤78 chars / ≤15 words, inside the ≤100 chars / ≤18 words box rule (doc 02).

## 2. Voice — PASS (candidate; blind test NOT RUN on this text)

Measured averages vs voice-card targets: Elyra 5.9 words/line (card ~6–7; prior ink v1 was 5.3), Nia 9.3 (card ~9), Maren 10.2 (card ~13 — see defect T3), Alba 9.1 (card 7–10). The doc 02 blind attribution 17/20 was for the older ink v1, **not** this 122-line set; it must not be cited as proof for the current text.

- **Elyra:** short declaratives, sensation before interpretation ("It is warm." ×2, soup/bed), explicit unknowns ("I do not know why"), no contractions, exact full names ("Maren Holt" throughout, never shortened — correct pre-trust address), protective action over speech. Wake sequence (helmet set down exactly where it was, "No survivors. …Including me?") is her grief-before-vocabulary in miniature.
- **Nia:** care as bossiness and imperatives ("Sit down anyway", "Eat later, questions later. Walk.", "Breakfast is not optional"), concrete body/food/road nouns, naming habit load-bearing ("not-birds", naming Elyra herself), humour at the situation not at Elyra. Full "Elyra" throughout is **correct for Ch.1** — §25.7 establishes "El" later, Nia's alone; the voice card's "El intimate default" applies after Ch.1. Do not "fix" this.
- **Maren:** triage procedure as care ("Cold, shock, or damage. If damage, show me where"), conditional/self-correcting syntax ("If you have not eaten in— small spoonfuls"), hedged inference, symptom questions ("check the shaking at breakfast"). He/him, healer, escort-from-Millow, Alba's-words dynamic all correct.
- **Alba:** hunger before identity ("A person first, herbs second. Sit, child."), domestic vocabulary, deflects destiny with soup/register, no Seraphine exposition. One address drift — defect T4.

## 3. Shard-weapon wording (§32 identity law) — PASS in text

- Sanctuary formation is explicitly segmented: "The shards divide — two lines of white segments, gaps between them." (`ch1_sanc_009`, json:281); Nia: "Two blades, in pieces. Yours, though." (`ch1_sanc_011`) — "blades" names the silhouette of an arrangement, per §32.1/§32.4, never a solid object.
- Boss: "The shards hold their shape." / "Her shards sing white, in formation. The purple in it does not." (`ch1_boss_002/005`) — white shards vs corruption purple kept distinct; corruption never Elyra's element.
- No sword/scythe/grip/hilt/handle/sheath/loot/forge wording anywhere (scanned). Shards orbit/rest as body parts ("Shards wherever they rest." / "They do not sleep.", `ch1_close_002-003`), never a weapon sitting in her hand.
- **Caveat (gameplay, defect W2):** the text passes §32, but Dual Blades + Dawnbrand Arc are unlocked from spawn in code, so the *played* first fight contradicts the *written* unlock beat.

## 4. Text defects — minor, proposed fixes (no canon change)

- **T1 — `ch1_boss_010` logic slip:** "I had a name to shout. It helped." (json:454). Elyra never shouts her own name; Nia needed "a name to shout at" (`ch1_name_001`) and Maren is the one who shouts "Elyra —" in the boss intro (`ch1_boss_003`). Also slightly abstract for early Elyra. **Propose:** "Maren Holt shouted it. I answered." (literal, exact-name habit, same beat.)
- **T2 — `ch1_found_003` corruption-pool implication:** "She is standing in it, Maren. Standing." (json:124) reads as Elyra standing unharmed in a corruption pool, implying immunity; canon is absorption at terrible cost / violent body reaction, and Maren never addresses contamination before walking her to the sanctuary. Her shaking partly covers cost, but staging should not sell immunity. **Propose:** clarify edge + cost, e.g. Nia: "She is standing in the edge of it, Maren. Look at her hands — look at the shards." and let the existing shaking/cracked-shard lines carry the cost. (Integrator: do not stage her ankle-deep in a pool.)
- **T3 — Maren clipped in early-arrival/boss lines:** escort and boss lines ("Road first. Then Alba…", "Remnants. …Behind the shrine, Nia.") drop his conditional/self-correcting marker, pulling his average to 10.2 vs card ~13 and toward Nia's imperative register. Stress-clipping is card-legal under pressure, but the calm escort lines are not pressure. **Propose:** restore one hedge/condition in each escort line, e.g. `ch1_early_briarford_escort_002`: "Road first, Nia. Then Alba — when we can stay at the table, not before." Re-run blind attribution after.
- **T4 — Alba address drift:** card fixes Alba's address for Elyra as "child", always. She uses it once (`ch1_meal_002`) then vocative "Elyra, then. Eat first." (`ch1_meal_004`, json:486). Register-subject uses of "Elyra" (`ch1_meal_012-014`) are fine. **Propose:** `ch1_meal_004` → "Elyra, then. Eat first, child. The road waits outside." (keeps name acceptance + fixed address).
- **T5 — staging contradiction to resolve at wiring, not in text:** Maren orders Nia "Behind the shrine" (`ch1_sanc_016`), Elyra overrides "Behind me is better" (`ch1_sanc_017`), then naming happens "Before fighting" (`ch1_name_001`) while remnants wait on the causeway. Blocking must show Nia actually moving behind Elyra and the causeway threat holding during naming, or the scene reads as talking through an attack. No line change needed if staged as a held-breath beat.

## 5. Trigger wiring — FAIL (the real defect)

Only one call site exists in the whole project: `dialogue.start_sequence.call_deferred("ch1_wake")` on fresh/unseen start (`scripts/main.gd:188-190`), with `seen_dialogue` replay gating, touch disabled while open, finish marks seen + saves (`main.gd:230-243`). That one is correctly shaped.

Everything else is a label, not a trigger. `trigger` strings exist on each sequence and its first line, but no code reads them: `DialogueBox` only plays what `start_sequence(id)` is handed (`scripts/dialogue.gd:173`), and nothing hands it the other 14 main ids (grep: zero call sites). Concretely:

| Sequence | Trigger label | Wired? | Missing staging/state |
|---|---|---|---|
| `ch1_wake` | game_start | **YES** | — |
| `ch1_first_fight` | first_combat | NO | No first-combat hook; combat already fully unlocked (W2) |
| `ch1_found` | meet_nia_maren | NO | Nia/Maren NPCs do not exist in scene |
| `ch1_sanctuary` | sanctuary_resonance | NO | Sanctuary rest exists (`main.gd:703` `rest_at_sanctuary`) but fires no dialogue/unlock |
| `ch1_naming` | name_accept | NO | Choice has no `sets`; no `flag_name_accepted` anywhere |
| `ch1_boss_intro/outro` | remnant_boss_* | NO | Boss death sets only `flag_region_west_open` (`main.gd:670`); no intro/outro hook |
| `ch1_briarford` | first_meal | NO | No Alba/interior; **`flag_first_meal_done` is never set by any code** — so §31 Second Bowl (opens after `flag_first_meal_done` + `flag_region_west_open`) can never open from play |
| `ch1_close` | chapter1_close | NO | No chapter-close state; `play_window: ch1` retirement (§31.3) unenforced |
| 6× `ch1_early_*` | early_*_solo/escort | NO | Millow/Veywatch places don't exist in the greybox map (battlefield→Briarford only); no solo-vs-escort state, no phase gate |

- **W1 — No prerequisites/flags in data.** Sequences carry no `requires`/`sets`; the naming choice option has no `sets` despite the integrator supporting them (`main.gd:246-284`, `data/README.md` format note). Ordered main-quest chain (§30: beats must not skip/reorder/fire early) is currently unenforceable from data — a future trigger could fire meal before naming and nothing would object. **Propose (integrator ticket):** add per-sequence `requires`/`sets` (found→sanctuary→naming→boss→meal→close; `flag_name_accepted`, `flag_dawnbrand_unlocked`, `flag_first_meal_done`, `flag_ch1_closed`) and validate them in `validate_data()`.
- **W2 — Dawnbrand unlock beat contradicted by code.** `unlocked_forms = [Form.DUAL]` from spawn (`scripts/shard_forms.gd:123`), Dawnbrand Arc available immediately, test asserts Dual unlocked in Ch.1. So the player fights the first remnant — and can reach the boss — with the form the sanctuary scene says she gains there ("They changed. I did not tell them to."). The first-fight text carefully avoids "blades" ("snap into formation… Not enough light. I need more."), but gameplay sells the finished form. **Propose:** pre-sanctuary, shards strike/scatter without holding shape (no Dual basic chain, no Dawnbrand Arc — deflect/flee tutorial or locked-form basic), sanctuary resonance grants Dual + Dawnbrand Arc and sets the flag; or, if design wants combat from spawn, that is a canon-beat change needing a recorded decision, not a silent code default. Writer recommendation: lock until resonance — the scene is the chapter's hinge.
- **W3 — Skip bypasses story state.** `_on_dialogue_finished(sequence_id, _skipped)` ignores `skipped` (`main.gd:236`) and marks seen regardless. Once sequences set flags (W1), skipping naming/meal must still apply their `sets`, or save state diverges from story state. **Propose:** apply sequence `sets` on finish whether skipped or not; choice-skip defaults to the acceptance verb.
- **W4 — Early-arrival sequences have no phase definition.** Solo lines correctly assume nameless/pre-found ("I have no name to give at a door. Not yet."); escort lines assume post-found/pre-meal (herbs still in basket, Alba deferred). Nothing defines or enforces those windows: fired after the boss, Briarford-escort "Home. Later." would defer the meal the story now wants; fired after naming, solo lines are false. **Propose:** gate solo = before `ch1_found` seen; escort = after found, before `flag_first_meal_done`; retire all six at meal/close per §31.3. Also needs Millow/Veywatch to exist as places (level ticket, open-world §30 wandering support).
- **W5 — Validator proves structure only.** `validate_data()` (`scripts/dialogue.gd:120-160`) checks duplicate IDs, speaker ledger, empty text, choice/next targets. It does not check `play_window`, trigger uniqueness, prerequisites, line length, or forbidden terms (creator/entity/respawn/solid-weapon wording). The autotest checks `sequences == 22` and simulates wake started/finished handlers directly (`scripts/autotest.gd:95-113`) — it never plays a sequence or fires a trigger. **Propose:** extend validator with the checks above + a trigger-coverage test asserting every sequence id has a call site or an explicit NOT-WIRED allowlist, so "22 sequences" can never again read as "22 sequences wired."
- **W6 — `play_window` is file-level only.** §31.3 says all Ch.1 dialogue *carry* `play_window: ch1`; data carries it once per file and `data/README.md` overclaims "Every string carries `play_window: ch1`." Harmless today, but retirement enforcement (W1/W4) needs it per sequence at minimum. **Propose:** per-sequence `play_window` + fix README wording.

## 6. NOT RUN / owed proof

- Blazium runtime playthrough of any sequence (including wake in real play): **NOT RUN** this audit.
- Blind voice attribution on the current 122 lines: **NOT RUN** (17/20 figure is ink v1 history).
- Independent QC promotion: owed; text stays **candidate**, not final, per §34.6/skill status words.
- Device proof: **NOT RUN** (§34.6). No APK/publish implication from this audit.

## Bottom line for the coordinator

Keep the text (apply T1–T4 as a writer fix ticket, then blind-test). Do not call Chapter 1 dialogue "wired" or "integrated" beyond `ch1_wake`: the next ticket is integrator wiring W1–W5 (NPCs/places, trigger hooks in beat order, flags incl. `flag_first_meal_done`, Dawnbrand lock-until-resonance, skip-safe state, validator coverage), after which trigger proof must be re-earned in Blazium rung by rung.
