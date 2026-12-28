# Eclipsia Cycle 4 — Chapter 1 main dialogue polish (carried forward unchanged from Cycle 3 PASS candidate; no Cycle 4 text change)

**Role:** writer-main-dialogue (maker, Writer/Story lead). **Scope:** Chapter 1
only, the 9 spine triggers (`wake, first_fight, found, sanctuary, naming,
boss_intro, boss_outro, briarford, close`) plus the 6 OW-7 early-arrival
guards. **Status:** candidate replacement text for coordinator integration —
not integrated, not final, independent QC still owed. Text only, no VO.

**Sources read:** `eclipsia_game_dev/SKILL.md` + `lore-dialogue-detail.md`,
relevant canon grepped in `gdd-canon.md` (§25.7 naming, Maren suspects-only,
Dawnbrand by sanctuary resonance, "El" not in Ch.1), voice cards in
`content/voice-cards-core.md` (Elyra/Nia/Maren/Alba), current lines in
`content/dialogue/chapter1-dialogue.md` with IDs/tags verified against
`chapter1.ink`, objectives in `chapter1-world-text.md`, box/localisation
contract in `GAME-FORMAT.md`. No source file was edited.

## How to integrate (read first)

- **Text-only patch.** Every polished knot below keeps the exact knot name,
  `#trigger:`, line count, speaker tags, line IDs, order, the one
  `[Accept the name]` choice, and `-> DONE`. The coordinator replaces line
  *text* in `~/workspace/ruinlight-design/content/dialogue/chapter1.ink`
  only — no code, trigger, flag, or staging change. 30 of 122 lines change;
  the other 92 are retained verbatim deliberately (anchors are named per
  scene) and are included so each block is a complete drop-in replacement.
- After patching: regenerate `chapter1-dialogue.md` from the .ink (it is a
  generated reading copy — never hand-edit it), recompile `chapter1.json`
  with inklecate, then run `python3 ~/workspace/Eclipsia/Tools/validate_dialogue.py`
  and `test_early_arrival_matrix.py` beside the dialogue files. Both must
  PASS before this is called integrated; this pass does not claim either.
- **Localisation:** each changed ID re-flags its translations for review
  (GAME-FORMAT rule). No ID is retired, reused, or renumbered. All polished
  lines stay ≤78 chars / ≤15 words (contract: ≤100 chars, warn >90, ≤18
  words), so +30% expansion lands ≤102 chars inside the reserved 3rd box
  line. No concatenated fragments, no placeholders, no idioms that need a
  cultural footnote (two were removed: "worries professionally",
  "questions keep better than soup"). Elyra's near-zero contractions are a
  voice marker, not stiffness — translators should keep her plain and let
  Nia/Maren carry the warmth.
- **Objectives cross-check** (`chapter1-world-text.md`): each scene now
  hands the player its objective in-fiction — found ends on "Walk"
  (`obj_ch1_03_meet`), naming is the acceptance verb (`obj_ch1_05_name`),
  boss intro names the weak point (`obj_ch1_06_boss`), and boss outro now
  names Briarford so `obj_ch1_07_road` ("Follow the road to Briarford")
  does not appear from nowhere. No objective text needs changing.

## Canon changes

**None.** No new fact, name, place, relationship, or knowledge is added.
Specifically held: Maren suspects only and can be wrong out loud (his
Dawnbrand line is now explicitly fallible, which is *more* canon-true, not
a change); Dawnbrand still comes from sanctuary resonance, never from
protecting Nia; naming still follows resonance and precedes the meal
(§25.7), still no "El" in Chapter 1; Elyra still addresses "Maren Holt" in
full every time (trust-shortening has not been earned yet); crystals stay
white, corruption purple and distinct; no creator, purpose, entity,
Seraphine, Nia's death, or respawn is named, hinted beyond the existing
hint tier (shrine light answering, Maren's slip), or foreshadowed with
knowledge any speaker could not have. Alba still never labels Elyra and
never explains faith. The guard edits only *remove* implied knowledge the
phase matrix never granted (see guards) — alignment with existing canon,
not new canon.

## Voice consistency summary (blind-test logic, lore-dialogue-detail)

Measured on the polished script (diff-verified against the source): Elyra
≈5.8 words/line (card target 6–7, shortest voice), Nia ≈9.3 (target ≈9),
Maren ≈10.4 (target ≈13 — his lines stay the longest-spoken and most
conditional; the gap to Nia stays >10%, so no rhythm merge, but QC may
note he sits under his card average because several deflections were
trimmed to procedure), Alba ≈9.1 (target 7–10). Swap
test: Elyra's lines are sensation-then-fact declaratives with full names
and no contractions; Nia's are care-imperatives with body/food nouns and
self-answered questions; Maren's are differential diagnoses ("cold, shock,
or damage"), procedure, and mid-sentence self-correction; Alba's are short
care imperatives with door/bowl/road nouns. No polished line is swappable
between speakers without breaking a marker. One verbal habit each, evolving
not repeating: Nia's naming ("glass birds" → "not-birds" → by the close she
has learned "shards"); Elyra's literal definition questions ("What is
this?", "May not fit what, Maren Holt?"); Maren's symptom questions and
name-avoidance under guilt (he drops "Elyra" exactly at the naming);
Alba's "child" reduced from 4 of 7 lines to once, in her first line
(`ch1_meal_002`) only (D-M1 wording fixed Cycle 3 resume — it does not
bookend the scene), so it stays address, not catchphrase.

## Subtext / unsaid-sentence check (one per scene)

| Trigger | Unsaid sentence (nobody may say it) | Leak that carries it |
|---|---|---|
| wake | "I should be dead with them." | "No survivors. …Including me?" then she replaces the helmet exactly — care for the dead before self |
| first_fight | "I was made to do this." | "Why do I know how to do that?" — Elyra's one literal blurt near the unsaid; no one answers |
| found | Maren: "I have read about something like you." / Elyra: "Do not leave me here." | Maren asks for a register name before a pulse check result; Elyra asks "Why help me?" instead of asking to stay |
| sanctuary | Maren: "The texts described this shape." | He names Dawnbrand, then immediately downgrades it to a possibly-wrong old word; Elyra presses the exact gap ("May not fit what?") |
| naming | Maren: "That name sounds like the texts too." | He answers Nia's "stop looking like that" with a symptom report and no name — procedure displacing recognition |
| boss_intro | Nia/Maren: "We cannot help her in there." | Maren's only help is a shouted weak point from the clearing edge; Nia is silent (stress crack: jokes stop) |
| boss_outro | "It could have killed her / us." | Maren orders breathing for "both of you"; Elyra credits the name, not the blades |
| briarford | Elyra: "I want to be ordinary and kept." | Displaced onto soup and the register: "Teach me the soup… So I remember it correctly." |
| close | Maren: "I suspect, and I am not telling you." | Elyra's "You looked at the blades like a song" is answered with a breakfast pulse-check — care as avoidance |
| guards | Solo: "I have nowhere to be expected." Escort: Maren at Veywatch: "They must not write her down." | Shut door / no name for a gate; Maren steers clear and gives only the clerical reason |

Review check per the detail file: a reader can state each unsaid sentence
after its scene, and none can be quoted from a line. One leak per exchange;
the two double-register lines polished hardest are Maren's naming-scene
symptom report and Elyra's soup request (surface task and real want both
true).

---

## 1. `ch1_wake` — trigger `game_start`

**Original issues:** (a) "Damage. / Memory… not found." reads as a generic
robot system report; the scene needs one fact about *her*, not her OS.
(b) The helmet line duplicates the `env_ch1_helmet` interact verbatim
("Grass grows through it. Someone was here."), so exploring repeats the
cutscene word for word. **Polish:** line 002 adds the standing fact
(damage vs. still upright is the chapter's first tension); line 008 keeps
the grass image but turns it into a time inference, leaving "Someone was
here" to the interact. Anchors retained: "…Including me?", the helmet
replaced exactly, banners that do not move. Line length: max 54 chars.

```ink
=== ch1_wake ===
White light. Wind. Banners that do not move. #speaker:stage #id:ch1_wake_001 #trigger:game_start
Damage. I am still standing. #speaker:elyra #id:ch1_wake_002
Memory... not found. #speaker:elyra #id:ch1_wake_003
Her white shards rise with her, uneven. Some are cracked through. #speaker:stage #id:ch1_wake_004
No survivors. #speaker:elyra #id:ch1_wake_005
...Including me? #speaker:elyra #id:ch1_wake_006
She sets a fallen helmet down exactly where it was. #speaker:stage #id:ch1_wake_007
Grass grows through it. A long time, then. #speaker:elyra #id:ch1_wake_008
-> DONE
```

## 2. `ch1_first_fight` — trigger `first_combat`

**Original issue:** "Not enough. I need… more." is ambiguous in the wrong
direction — it can read as appetite/power-hunger, which belongs to the
corruption side of the story, not to Elyra's capped output. **Polish:**
anchor "more" to the light the stage line just showed dimming, so the
player reads a limit, and the sanctuary resonance later answers it.
Anchors retained: "Hostile.", "Her body remembers first.", the unanswered
"Why do I know how to do that?" Line length: max 51 chars.

```ink
=== ch1_first_fight ===
Armour stands up wrong among the remains. #speaker:stage #id:ch1_fight_001 #trigger:first_combat
Hostile. #speaker:elyra #id:ch1_fight_002
The shards snap into formation. Her body remembers first. #speaker:stage #id:ch1_fight_003
I know how to do that. #speaker:elyra #id:ch1_fight_004
Why do I know how to do that? #speaker:elyra #id:ch1_fight_005
A shard dims. Something in her chest pulls, then stops. #speaker:stage #id:ch1_fight_006
Not enough light. I need more. #speaker:elyra #id:ch1_fight_007
-> DONE
```

## 3. `ch1_found` — trigger `meet_nia_maren`

**Original issues:** (a) Maren asks for a name "for the register" before
Alba or the register exist for the player — it spends the meal scene's
reveal early and makes Maren sound like a clerk at a casualty. (b) The
"at length" joke is told twice in three lines (Maren, then Nia), so the
second telling lands flat. (c) "Worries professionally" is a modern
sitcom idiom, hard to localise and off-register beside pools and graves.
(d) Maren then re-introduces himself as "Healer, mostly" one line after
Nia already said he checks pulses. **Polish:** Maren's name question now
plants Alba and soup (both pay off at the meal) instead of the register;
the joke is told once, by Nia; Nia's introduction uses concrete work
language; Maren's reply becomes pure procedure. Nia's herb-run pride
(her own want, §28.4) and the "glass birds / not-birds" naming habit are
untouched. Elyra asking "Who are you?" late is deliberate — she asks when
she decides to follow, not when found — retained. Longest scene at the
24-line soft cap; no line added. Line length: max 69 chars.

```ink
=== ch1_found ===
Maren. Maren, stop. There is a girl in the field. #speaker:nia #id:ch1_found_001 #trigger:meet_nia_maren
Nia, stay on the road, the pools here are— #speaker:maren #id:ch1_found_002
She is standing in it, Maren. Standing. Look at her hands. #speaker:nia #id:ch1_found_003
I am not hostile. #speaker:elyra #id:ch1_found_004
Good. Sit down anyway. Your hands are shaking. #speaker:nia #id:ch1_found_005
They shake. I do not know why. #speaker:elyra #id:ch1_found_006
Cold, shock, or damage. If damage, show me where before we walk. #speaker:maren #id:ch1_found_007
The shards. They are cracked. They are... mine. #speaker:elyra #id:ch1_found_008
Yours. Right. Maren, she has glass birds and no pack. #speaker:nia #id:ch1_found_009
They are not birds. #speaker:elyra #id:ch1_found_010
Then they can be not-birds at the sanctuary. Up. Slowly. #speaker:nia #id:ch1_found_011
What is your name? Alba will ask before the soup. #speaker:maren #id:ch1_found_012
I do not have one. #speaker:elyra #id:ch1_found_013
Everyone has one. You just lost yours. Different thing. #speaker:nia #id:ch1_found_014
Nia. The herbs first, then your aunt, then— #speaker:maren #id:ch1_found_015
I carried them the whole way, did I not? Alone would have been fine. #speaker:nia #id:ch1_found_016
Alone is not fine, Nia. Alba will have words. #speaker:maren #id:ch1_found_017
Aunt Alba says everything at length. Then she feeds you. Come on. #speaker:nia #id:ch1_found_018
Who are you? #speaker:elyra #id:ch1_found_019
Nia. That is Maren Holt. Healer. He worries like it is work. #speaker:nia #id:ch1_found_020
Maren Holt. #speaker:elyra #id:ch1_found_021
Mostly. If it worsens, tell me before you fall, not after. #speaker:maren #id:ch1_found_022
Why help me? #speaker:elyra #id:ch1_found_023
You are hurt and the road is ours. Eat later, questions later. Walk. #speaker:nia #id:ch1_found_024
-> DONE
```

## 4. `ch1_sanctuary` — trigger `sanctuary_resonance`

**Original issues:** (a) "…let it finish before pride starts" scolds Elyra
for a trait she has not shown; Maren's care is procedure, not moralising.
(b) "Like a key" is a simile Elyra has no source for — she reports
sensation, then fact. (c) "That shape has a name in the old— no. Forget I
said that." is melodramatic concealment: it makes Maren's suspicion read
as near-confirmation and invites the player to distrust him in chapter 1,
where canon wants a healer who suspects, can be wrong, and does not lie
about knowing. (d) "They heard the light too, or the—" trails into mystery
bait. **Polish:** Maren downgrades his own word in the same breath ("It
may not fit") — honest inference, suspicion tier held; Elyra's literal
follow-up presses exactly the gap he left; the remnant line gives two
concrete causes, his differential habit under pressure. Anchors retained:
"Usually slower. Usually… less.", "Two blades. Yours, though.", and the
closing protective line verbatim (instinct after resonance, so Dawnbrand
is never "by protecting Nia"). The shrine light answering stays unnamed
hint tier. Line length: max 76 chars.

```ink
=== ch1_sanctuary ===
The shrine light answers before anyone touches it. #speaker:stage #id:ch1_sanc_001 #trigger:sanctuary_resonance
It does that for travellers. Usually slower. Usually... less. #speaker:maren #id:ch1_sanc_002
It is warm. The pulling stopped. #speaker:elyra #id:ch1_sanc_003
Sit. Breathe. If the light is mending you, let it finish. Do not stand yet. #speaker:maren #id:ch1_sanc_004
The cracked shards brighten, edge first, like dawn on glass. #speaker:stage #id:ch1_sanc_005
Something is turning. Inside. It fits. #speaker:elyra #id:ch1_sanc_006
Maren, her not-birds are doing a thing. #speaker:nia #id:ch1_sanc_007
I see it. Nobody touch her — if this is resonance, interrupting it could— #speaker:maren #id:ch1_sanc_008
The shards divide, two lines of white crystal, blade-shaped. #speaker:stage #id:ch1_sanc_009
They changed. I did not tell them to. #speaker:elyra #id:ch1_sanc_010
Two blades. Yours, though. They still look like yours. #speaker:nia #id:ch1_sanc_011
Dawnbrand. A word from old songs. It may not fit. #speaker:maren #id:ch1_sanc_012
May not fit what, Maren Holt? #speaker:elyra #id:ch1_sanc_013
Old songs. Half wrong. I do not know which half. #speaker:maren #id:ch1_sanc_014
Songs later. Something is waiting on the causeway. Hear it? #speaker:nia #id:ch1_sanc_015
Remnants. The light called them, or the noise did. Behind the shrine, Nia. #speaker:maren #id:ch1_sanc_016
Behind me is better. Nothing reaches her there. #speaker:elyra #id:ch1_sanc_017
-> DONE
```

## 5. `ch1_naming` — trigger `name_accept`

**Original issues:** (a) "Say it back, so it is yours" pressures the
acceptance the choice is supposed to perform — canon §25.7 makes the
player verb *acceptance*, and Elyra's agency over the name is the seed of
her later choosing it again herself. (b) Maren's "I am counting exits"
steals Elyra's first-detail marker (exits are hers; his are pulse,
breathing, who can be carried) and spends his reaction on a joke where
canon puts silent recognition — he hears a resonance in the name and says
nothing. **Polish:** Nia offers, Elyra may refuse, the choice then means
something; Maren answers with a symptom report and drops her name
entirely, his guilt marker starting exactly where it should. Cycle 3 resume (D-M2): his line no longer opens with "Nothing." — that deflection sat on the suspects-only / does-not-lie line; the symptom report alone carries the displacement, and asserts nothing false. Anchors
retained: "She needs a name to shout at", "I will keep it safe" / "Names
are not kept safe, they are used." No "El" anywhere. Choice text unchanged
(15 chars, inside the 32-char choice budget). Line length: max 51 chars.

```ink
=== ch1_naming ===
Wait. Before fighting. She needs a name to shout at. #speaker:nia #id:ch1_name_001 #trigger:name_accept
That is not how names— Nia, the causeway— #speaker:maren #id:ch1_name_002
Elyra. #speaker:nia #id:ch1_name_003
... #speaker:elyra #id:ch1_name_004
It fits your face. Keep it only if you want it. #speaker:nia #id:ch1_name_005
* [Accept the name]
    Elyra. #speaker:elyra #id:ch1_name_006
- Good. Elyra, the causeway. Maren, stop looking like that. #speaker:nia #id:ch1_name_007
Your hands stopped shaking. Good. #speaker:maren #id:ch1_name_008
Elyra. I will keep it safe. #speaker:elyra #id:ch1_name_009
Names are not kept safe, they are used. Use it. Fight. #speaker:nia #id:ch1_name_010
-> DONE
```

## 6. `ch1_boss_intro` — trigger `remnant_boss_intro`

**Original issue:** "The blades are… ready" personifies the blades in
Elyra's mouth; she reports states, not moods, and "ready" blurs whether
the limit from the first fight is gone. **Polish:** "The blades hold" —
a tested fact, answering "Not enough light" without claiming full power
(canon: her power is incomplete). Everything else retained: Maren's
shouted weak point from the clearing edge matches the bestiary analysis
note ("Cut where the purple gathers") so tutorial, dialogue, and codex
agree; it is also the first time anyone shouts her name, which the outro
pays off. Nia's silence here is her stress crack, not an omission — no
line added. Line length: max 65 chars.

```ink
=== ch1_boss_intro ===
The remnant wears a banner for a shroud. Maren stops at the clearing edge. #speaker:stage #id:ch1_boss_001 #trigger:remnant_boss_intro
It is bigger. The blades hold. #speaker:elyra #id:ch1_boss_002
Elyra — its left side drags. Cut where the corruption gathers! #speaker:maren #id:ch1_boss_003
Where it gathers. Understood. #speaker:elyra #id:ch1_boss_004
The blades sing white. The purple in it does not. #speaker:stage #id:ch1_boss_005
-> DONE
```

## 7. `ch1_boss_outro` — trigger `remnant_boss_outro`

**Original issues:** (a) "Sanctuary secured" is flag/system language in a
healer's mouth. (b) Nobody names the next destination, so the Briarford
objective arrives unexplained. **Polish:** Maren states the road, the
graves, and a breathing order for both girls — relief as procedure — and
Briarford enters the dialogue before the objective does. Anchors retained:
the light staying, Nia's "not-birds. Blades. Whatever." (habit visibly
updating), and "I had a name to shout. It helped." Line length: max 74
chars.

```ink
=== ch1_boss_outro ===
It falls. The shrine light steadies, and stays. #speaker:stage #id:ch1_boss_006 #trigger:remnant_boss_outro
It is quiet now. The light is staying. #speaker:elyra #id:ch1_boss_007
Graves stay. The road to Briarford is ours again. Breathe, both of you. #speaker:maren #id:ch1_boss_008
You did that. With the not-birds. Blades. Whatever. #speaker:nia #id:ch1_boss_009
I had a name to shout. It helped. #speaker:elyra #id:ch1_boss_010
-> DONE
```

## 8. `ch1_briarford` — trigger `first_meal`

**Original issues:** (a) Alba says "child" in 4 of her 7 lines —
catchphrase drift; the card wants it as address, not punctuation.
(b) Alba asks "Name?" for the register seconds after Elyra introduced
herself, reading as forgetfulness instead of ritual. (c) Nia's "She
picked it up today" makes the name a found object, undercutting the
acceptance beat just played. (d) Maren's fasting line spends its length
on a "whenever" joke instead of care. **Polish:** "child" appears once, in Alba's first line (welcome only); Alba asks how to *write* it, which
is the register's real question; Nia reports Elyra's yes; Maren's warning
keeps his self-correction but lands on spoonfuls. Anchors retained: "I am
Elyra." (first self-introduction), "It tastes like… I do not have the
word.", "More, please.", "Ordinary is the point", and the soup-teaching
request that carries Elyra's ordinary want. Alba never labels, explains,
or prophesies. Line length: max 78 chars (meal_008, the chapter's longest
polished line; +30% = 102, still inside the box contract).

```ink
=== ch1_briarford ===
Inside Alba's kitchen: soup steaming, the register by the door. #speaker:stage #id:ch1_meal_000 #trigger:first_meal
Aunt Alba! We brought herbs, and a person. #speaker:nia #id:ch1_meal_001
A person first, herbs second. Sit, child. You look hollow. #speaker:alba #id:ch1_meal_002
I am Elyra. #speaker:elyra #id:ch1_meal_003
Elyra, then. Eat first. The road waits outside. #speaker:alba #id:ch1_meal_004
What is this? #speaker:elyra #id:ch1_meal_005
Soup. Aunt Alba's. Best in Briarford, ask anyone. #speaker:nia #id:ch1_meal_006
It is warm. #speaker:elyra #id:ch1_meal_007
Slowly, Elyra. If you have not eaten in— small spoonfuls. It can come back up. #speaker:maren #id:ch1_meal_008
It tastes like... I do not have the word. #speaker:elyra #id:ch1_meal_009
Good is the word. More? #speaker:alba #id:ch1_meal_010
More, please. #speaker:elyra #id:ch1_meal_011
There. Now the register, while the soup settles. How shall I write it? #speaker:alba #id:ch1_meal_012
Elyra. Just Elyra. She said yes to it today. #speaker:nia #id:ch1_meal_013
Just Elyra is plenty. Between the miller and the midwife. #speaker:alba #id:ch1_meal_014
I am in a book. With ordinary names. #speaker:elyra #id:ch1_meal_015
Ordinary is not small. Ordinary is the point. #speaker:alba #id:ch1_meal_016
Teach me the soup. Please. So I remember it correctly. #speaker:elyra #id:ch1_meal_017
Tomorrow. Tonight you sleep under a roof, like a person. #speaker:alba #id:ch1_meal_018
-> DONE
```

## 9. `ch1_close` — trigger `chapter1_close`

**Original issues:** (a) "Glass birds wherever they sleep" repeats Nia's
first joke unchanged at the chapter's end; her naming habit should show
the day happened. (b) "Questions keep better than soup" is a cute idiom
that lets Maren deflect charmingly — but his deflection should cost
something and read as procedure, because the unsaid sentence of this
scene is his silence. **Polish:** Nia now says "shards" (she learned the
word; Elyra's "They do not sleep" still answers it), and Maren answers
Elyra's near-blurt with a breakfast symptom check — care as avoidance,
warm and evasive at once. Anchors retained: the door that closes from
inside, full-name good nights, "Breakfast is not optional.", and the
final stage line (sanctuary light still lit — hint tier, nobody named).
Line length: max 62 chars.

```ink
=== ch1_close ===
A roof. A door that closes from inside. #speaker:elyra #id:ch1_close_001 #trigger:chapter1_close
Bed is there. Boots off. Shards wherever they rest. #speaker:nia #id:ch1_close_002
They do not sleep. I think I do. #speaker:elyra #id:ch1_close_003
Then sleep, Elyra. We are downstairs if the shaking starts. #speaker:maren #id:ch1_close_004
Maren Holt. You looked at the blades like a song. #speaker:elyra #id:ch1_close_005
Old songs. Rest first. I will check the shaking at breakfast. #speaker:maren #id:ch1_close_006
Good night, Nia. Good night, Maren Holt. #speaker:elyra #id:ch1_close_007
Night, Elyra. Breakfast is not optional. #speaker:nia #id:ch1_close_008
Far behind them, the sanctuary light is still lit. #speaker:stage #id:ch1_close_009
-> DONE
```

---

## Early-arrival guards (OW-7) — consistency pass

Guard contract re-checked against GAME-FORMAT: solo lines name none of
Nia/Maren/Alba/sanctuary/herb run/register; escort lines use neither the
name Elyra, the blades, nor Dawnbrand, so they hold on both sides of
resonance and naming; no guard grants anything or reorders the spine;
Alba/Tomas/Vey never speak; no church/hunt/divine-weapon hint at Veywatch.
Three real defects found and fixed; three knots needed no change and are
reproduced verbatim so the set stays drop-in complete.

**Defect 1 — `ch1_early_briarford_solo`:** "Someone ordinary" spends
Alba's theme word before Elyra has met anyone who could teach it to her;
her vocabulary at this phase is damage, distance, doors. Replaced with a
shut-door fact. (Stage soup/bread smell retained: it names no person, no
meal beat, and no register — sensory foreshadowing inside the contract.)

**Defect 2 — `ch1_early_briarford_escort`:** "The causeway first… with
the road safe behind us" presumes the party already knows a remnant waits
on the causeway, which is only learned in the sanctuary scene — but escort
also fires *before* resonance. "Road first… when we can stay at the table"
is true in both phases and keeps Nia's table logic.

**Defect 3 — `ch1_early_millow_escort`:** the herbs travel Millow →
Briarford and are not delivered until the meal, so "I carried those herbs
the whole way, remember?" plus "we are not carrying them back" muddles
direction and repeats Nia's found-scene line verbatim. Now the basket is
visibly still full, Maren keeps it that way, and Elyra's closer is a body
claim ("I can walk") instead of naming Briarford as a destination nobody
has stated to her yet in this phase.

**No-change knots:** `ch1_early_millow_solo` (work she cannot join yet;
"mine" is a question about herself, not a purpose reveal),
`ch1_early_veywatch_solo` ("Report. I have nothing to report." is the
right hint-tier instinct leak, and refusing to guess for a gate is Elyra's
boundary habit), `ch1_early_veywatch_escort` (Maren gives only the
clerical reason; suspicion stays unspoken; Nia's joke is aimed at Maren,
not at Elyra's strangeness).

```ink
=== ch1_early_briarford_solo ===
A shut door. Soup, somewhere behind it. Warm bread, maybe. #speaker:stage #id:ch1_early_briarford_solo_001 #trigger:early_briarford_solo
Someone lives here. The door is shut. #speaker:elyra #id:ch1_early_briarford_solo_002
I have no name to give at a door. Not yet. #speaker:elyra #id:ch1_early_briarford_solo_003
-> DONE

=== ch1_early_briarford_escort ===
Home. Later. If Aunt Alba gets us at that table, we stay. #speaker:nia #id:ch1_early_briarford_escort_001 #trigger:early_briarford_escort
Road first. Then Alba, when we can stay at the table. #speaker:maren #id:ch1_early_briarford_escort_002
After. I will remember the door. #speaker:elyra #id:ch1_early_briarford_escort_003
-> DONE

=== ch1_early_millow_solo ===
Grain sacks. Herb bundles. A mill wheel turning slow. #speaker:stage #id:ch1_early_millow_solo_001 #trigger:early_millow_solo
Hands here know their work. #speaker:elyra #id:ch1_early_millow_solo_002
I do not know mine yet. The road goes on. #speaker:elyra #id:ch1_early_millow_solo_003
-> DONE

=== ch1_early_millow_escort ===
Millow again. Herbs still in the basket, Maren. #speaker:nia #id:ch1_early_millow_escort_001 #trigger:early_millow_escort
And staying there. Road, Nia. #speaker:maren #id:ch1_early_millow_escort_002
The road, then. I can walk. #speaker:elyra #id:ch1_early_millow_escort_003
-> DONE

=== ch1_early_veywatch_solo ===
A gate, a bell, banners. Eyes on the road. Eyes on her. #speaker:stage #id:ch1_early_veywatch_solo_001 #trigger:early_veywatch_solo
Report. I have nothing to report. #speaker:elyra #id:ch1_early_veywatch_solo_002
I do not know what I am. I will not guess for a gate. #speaker:elyra #id:ch1_early_veywatch_solo_003
-> DONE

=== ch1_early_veywatch_escort ===
Veywatch. Scouts. They write down everyone who passes. #speaker:maren #id:ch1_early_veywatch_escort_001 #trigger:early_veywatch_escort
Everyone. Even Maren. Especially Maren. #speaker:nia #id:ch1_early_veywatch_escort_002
Then we do not stop. #speaker:elyra #id:ch1_early_veywatch_escort_003
-> DONE
```

## Changed line IDs (30, diff-verified) — translation re-flag list

`ch1_wake_002, ch1_wake_008, ch1_fight_007, ch1_found_007, ch1_found_012,
ch1_found_017, ch1_found_020, ch1_found_022, ch1_sanc_004, ch1_sanc_006,
ch1_sanc_012, ch1_sanc_013, ch1_sanc_014, ch1_sanc_016, ch1_name_005,
ch1_name_008, ch1_boss_002, ch1_boss_008, ch1_meal_004, ch1_meal_008,
ch1_meal_012, ch1_meal_013, ch1_meal_016, ch1_close_002, ch1_close_006,
ch1_early_briarford_solo_002, ch1_early_briarford_escort_002,
ch1_early_millow_escort_001, ch1_early_millow_escort_002,
ch1_early_millow_escort_003`.

## Open notes for coordinator / QC (not canon changes)

1. The `env_ch1_helmet` interact now echoes the wake scene instead of
   duplicating it; no world-text edit required, but QC should confirm the
   echo reads as intentional in-game.
2. Boss intro keeps Nia silent by design (stress crack). If playtest reads
   it as a missing-companion bug, that is a staging/presence check (both
   companions in frame at the clearing edge per GAME-FORMAT), not a line
   to add — adding one would need a new ID and a scope decision.
3. Guard runtime wiring remains not-done per GAME-FORMAT; this polish
   changes guard text only and does not claim OW-7 fires in-game.
4. Independent QC still owes: blind attribution spot-check on the changed
   lines, validator + early-arrival matrix PASS after patching, and a
   phone-size box read of `ch1_meal_008` (longest line) before any
   final/promotion claim.
