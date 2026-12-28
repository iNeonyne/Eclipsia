# Cycle 6 — Chapter 1 main dialogue, polished text (candidate)

Base: Cycle 4 `02-main-dialogue-polish.md` (122 lines / 30 changed IDs,
carried from Cycle 3 PASS candidate) + Cycle 5 main deltas (3) +
Cycle 6 §32 shard-law deltas (5). Complete drop-in ink below: knot
names, triggers, speakers, IDs, order, line count and the one
`[Accept the name]` choice unchanged. `ch1_briarford` (Alba) is
reproduced verbatim, out of Cycle 6 scope, so the set stays complete.
Text only, no VO. Not integrated, not final.

## Cycle 6 deltas (5 new; 3 carried from Cycle 5)

| ID | Before (Cycle 4/5 base) | Cycle 6 | Why |
|---|---|---|---|
| `ch1_sanc_009` stage | The shards divide, two lines of white crystal, blade-shaped. | The shards divide — two lines of white segments, gaps between them. | §32.3/§32.6: discrete segments with visible gaps must be countable in a still; "two lines of crystal" could stage as solid blades. Stage direction now instructs the forming/gaps read. |
| `ch1_sanc_011` Nia | Two blades. Yours, though. They still look like yours. | Two blades, in pieces. Yours, though. They still look like yours. | Nia names the silhouette (§32.1 allows "Dual Blades" as silhouette name) but notices the pieces — her concrete, body-first naming habit; player hears gaps from a character, not only stage text. |
| `ch1_boss_002` Elyra | It is bigger. The blades hold. | It is bigger. The shards hold their shape. | Elyra reports her own body, not owned weapons (§32.1: she equips/owns none); "hold their shape" = formation holding under strain, still capped power, answers "Not enough light" without claiming full power. |
| `ch1_boss_005` stage | The blades sing white. The purple in it does not. | Her shards sing white, in formation. The purple in it does not. | §32.2 forming/formation read at boss lead-in; white vs purple palette law unchanged. |
| `ch1_close_005` Elyra | Maren Holt. You looked at the blades like a song. | Maren Holt. You looked at my shards like a song. | "My shards" is the §32 truth and the more personal accusation; ties Maren's look to Dawnbrand-as-song (sanc_012/014) without naming knowledge he does not confirm. |

Carried Cycle 5 deltas, applied: `ch1_wake_003` "Memory... I cannot
find it."; `ch1_found_016` "I carried them the whole way. Alone would
have been fine."; `ch1_found_020` "Nia. That is Maren Holt. Healer.
Worrying is his work." All other 114 lines retained verbatim —
anchors, unsaid-sentence leaks and knowledge limits from Cycle 4
§§1–9 stand. Deliberately kept: Nia's `ch1_boss_009` "Blades.
Whatever." (silhouette naming, habit updating — §32.1, not an owned
weapon claim); `ch1_fight_003` "The shards snap into formation."
(already §32-exact anchor); Dawnbrand named by Maren as a fallible
old-song word after sanctuary resonance, never by protecting Nia;
naming after resonance, before meal; no "El".

## Ink (complete, drop-in)

```ink
=== ch1_wake ===
White light. Wind. Banners that do not move. #speaker:stage #id:ch1_wake_001 #trigger:game_start
Damage. I am still standing. #speaker:elyra #id:ch1_wake_002
Memory... I cannot find it. #speaker:elyra #id:ch1_wake_003
Her white shards rise with her, uneven. Some are cracked through. #speaker:stage #id:ch1_wake_004
No survivors. #speaker:elyra #id:ch1_wake_005
...Including me? #speaker:elyra #id:ch1_wake_006
She sets a fallen helmet down exactly where it was. #speaker:stage #id:ch1_wake_007
Grass grows through it. A long time, then. #speaker:elyra #id:ch1_wake_008
-> DONE

=== ch1_first_fight ===
Armour stands up wrong among the remains. #speaker:stage #id:ch1_fight_001 #trigger:first_combat
Hostile. #speaker:elyra #id:ch1_fight_002
The shards snap into formation. Her body remembers first. #speaker:stage #id:ch1_fight_003
I know how to do that. #speaker:elyra #id:ch1_fight_004
Why do I know how to do that? #speaker:elyra #id:ch1_fight_005
A shard dims. Something in her chest pulls, then stops. #speaker:stage #id:ch1_fight_006
Not enough light. I need more. #speaker:elyra #id:ch1_fight_007
-> DONE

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
I carried them the whole way. Alone would have been fine. #speaker:nia #id:ch1_found_016
Alone is not fine, Nia. Alba will have words. #speaker:maren #id:ch1_found_017
Aunt Alba says everything at length. Then she feeds you. Come on. #speaker:nia #id:ch1_found_018
Who are you? #speaker:elyra #id:ch1_found_019
Nia. That is Maren Holt. Healer. Worrying is his work. #speaker:nia #id:ch1_found_020
Maren Holt. #speaker:elyra #id:ch1_found_021
Mostly. If it worsens, tell me before you fall, not after. #speaker:maren #id:ch1_found_022
Why help me? #speaker:elyra #id:ch1_found_023
You are hurt and the road is ours. Eat later, questions later. Walk. #speaker:nia #id:ch1_found_024
-> DONE

=== ch1_sanctuary ===
The shrine light answers before anyone touches it. #speaker:stage #id:ch1_sanc_001 #trigger:sanctuary_resonance
It does that for travellers. Usually slower. Usually... less. #speaker:maren #id:ch1_sanc_002
It is warm. The pulling stopped. #speaker:elyra #id:ch1_sanc_003
Sit. Breathe. If the light is mending you, let it finish. Do not stand yet. #speaker:maren #id:ch1_sanc_004
The cracked shards brighten, edge first, like dawn on glass. #speaker:stage #id:ch1_sanc_005
Something is turning. Inside. It fits. #speaker:elyra #id:ch1_sanc_006
Maren, her not-birds are doing a thing. #speaker:nia #id:ch1_sanc_007
I see it. Nobody touch her — if this is resonance, interrupting it could— #speaker:maren #id:ch1_sanc_008
The shards divide — two lines of white segments, gaps between them. #speaker:stage #id:ch1_sanc_009
They changed. I did not tell them to. #speaker:elyra #id:ch1_sanc_010
Two blades, in pieces. Yours, though. They still look like yours. #speaker:nia #id:ch1_sanc_011
Dawnbrand. A word from old songs. It may not fit. #speaker:maren #id:ch1_sanc_012
May not fit what, Maren Holt? #speaker:elyra #id:ch1_sanc_013
Old songs. Half wrong. I do not know which half. #speaker:maren #id:ch1_sanc_014
Songs later. Something is waiting on the causeway. Hear it? #speaker:nia #id:ch1_sanc_015
Remnants. The light called them, or the noise did. Behind the shrine, Nia. #speaker:maren #id:ch1_sanc_016
Behind me is better. Nothing reaches her there. #speaker:elyra #id:ch1_sanc_017
-> DONE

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

=== ch1_boss_intro ===
The remnant wears a banner for a shroud. Maren stops at the clearing edge. #speaker:stage #id:ch1_boss_001 #trigger:remnant_boss_intro
It is bigger. The shards hold their shape. #speaker:elyra #id:ch1_boss_002
Elyra — its left side drags. Cut where the corruption gathers! #speaker:maren #id:ch1_boss_003
Where it gathers. Understood. #speaker:elyra #id:ch1_boss_004
Her shards sing white, in formation. The purple in it does not. #speaker:stage #id:ch1_boss_005
-> DONE

=== ch1_boss_outro ===
It falls. The shrine light steadies, and stays. #speaker:stage #id:ch1_boss_006 #trigger:remnant_boss_outro
It is quiet now. The light is staying. #speaker:elyra #id:ch1_boss_007
Graves stay. The road to Briarford is ours again. Breathe, both of you. #speaker:maren #id:ch1_boss_008
You did that. With the not-birds. Blades. Whatever. #speaker:nia #id:ch1_boss_009
I had a name to shout. It helped. #speaker:elyra #id:ch1_boss_010
-> DONE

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

=== ch1_close ===
A roof. A door that closes from inside. #speaker:elyra #id:ch1_close_001 #trigger:chapter1_close
Bed is there. Boots off. Shards wherever they rest. #speaker:nia #id:ch1_close_002
They do not sleep. I think I do. #speaker:elyra #id:ch1_close_003
Then sleep, Elyra. We are downstairs if the shaking starts. #speaker:maren #id:ch1_close_004
Maren Holt. You looked at my shards like a song. #speaker:elyra #id:ch1_close_005
Old songs. Rest first. I will check the shaking at breakfast. #speaker:maren #id:ch1_close_006
Good night, Nia. Good night, Maren Holt. #speaker:elyra #id:ch1_close_007
Night, Elyra. Breakfast is not optional. #speaker:nia #id:ch1_close_008
Far behind them, the sanctuary light is still lit. #speaker:stage #id:ch1_close_009
-> DONE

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
