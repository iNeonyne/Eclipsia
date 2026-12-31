# Chapter 1 beginning story — Hook candidate (2026-12-31)

Status: **candidate, NOT locked minutes.** First run of the 3-writer +
reviewer-team system (`studio/STORY-WRITING-PIPELINE.md`). Skills read
for inspiration: character-design-narrative, story-structure-game,
dialogue-systems, story-to-concept. No generic characters/story.

## Scores (independent reviewers, aspect-rated)

| Draft | Character/dialogue | Structure/playable | Canon | Originality/world |
|---|---:|---:|---:|---:|
| A playable | 86 | 78 (playable 84) | 72 | 72/68 |
| B character | 68 | 49 | 45 S1 | 64/73 |
| C mystery | 84 | 86 | 92 | 88/91 |

Composite QC round 1: character 84, structure 83, canon 91,
originality 87, composite 86 — **FAIL gate** (aspects below 85).
Fixes applied below: Elyra authored choices early, bell consequence
defined/recoverable, mystery hooks reduced, hound exit + bucket rules
defined, Nia grounded on a known route, visual canon in staging.
Re-review owed before any lock claim; playable proof NOT RUN.

Synthesis ledger — spine: **C** (chapel/bell debts, bucket naming,
shrines, husk-hound, ford reflection). Transplants (3): A Maren
treats distrusted enemy + wipes shard marks + dodge teaching;
B permission-before-touch + 3-day cut + food care; A bell objective
with defined consequence. Rejected: winter-star naming (prophecy-
adjacent), soldier recognises Elyra (generic amnesia reveal), adult
Nia (S1 canon), goat name, body-remembers-grip, ash circle.

## Character fingerprints in this scene

- **Elyra:** wants the next useful action, not answers; flinches at
  thanks, apologises to the dead; chooses whether to answer to a name
  someone else gave her. Only she would carry water before asking who
  she was. Visual: lavender-white bob, crimson eyes, broken segmented
  gold halo, purple scarf (second knot tied by other fingers), black
  bodysuit/gloves gold trim, flame cape. One crystal blade, shards
  only on attack, no idle crystals.
- **Nia (young girl):** care as bossiness; names things to make them
  manageable; notices hands/boots/food first; brave past her size,
  fear shows as orders. Only she would name a stranger mid-errand and
  refuse to drop it.
- **Maren Holt (man, he/him):** healer who asks permission, treats
  whoever is bleeding, records debts he will never collect; guilt
  seed = he recognises shard marks and hides them. Only he would
  stitch an enemy while arguing about eggs.

## Hook script (0–5 min, iso 35/45, verbs marked)

### 0:00 Wake — ruined Aldenmere watch-chapel, west ruins
Rain on stone. Elyra wakes face-down in wet ash. `[INSPECT scarf]`
a knot, then a second tighter knot tied by different fingers.
"Someone… finished dressing me?" `[INSPECT bell]` split bell,
names scratched at child-height — debts, not prayers: *M. Holt —
2 loaves. For S. — don't ring.* (Human detail, no Elyra link.)
Briarford's ford bell sounds far off. Objective: **reach Briarford
before the bell stops** — when it stops the ford watch bars the
gate; recoverable, Maren can vouch, extra dialogue, no fail state.

Nia arrives on her known route — bucket for Maren, mud to knees,
stick like a spear. "Don't. It remembers being rung."
Elyra: "What's my name?" Nia, deciding this is a job for her:
"You didn't have one on you. Elyra. El for short — short enough
you won't drop it." `[CHOOSE]` "El?" / "I had a name." / silence.
Flag `ch1_hook_name_answer`; Nia uses El regardless, Elyra's answer
changes her first town line. Elyra kneels by a dead soldier on the
path, closes his eyes. "Sorry." She does not know why.

### 1:30 Field — walk to Maren
`[WALK]` barley through a collapsed shield-wall, scarecrows in
Aldenmere blue one side, undyed wool the other. Optional
`[INSPECT shrines]` back-to-back: Seraphine ribbon swept clean;
other turned to ditch, chalk *WE PUSHED.* Nia: "Gran says the gods
scattered because we got loud. I say somebody owes us a bell."
Exodus/gods = inherited argument, never lecture, nothing confirmed.

### 2:15 Maren
Lean-to: Maren stitching a distrusted enemy soldier's hand, arguing
payment in eggs. "He is currently bleeding. That outranks
embroidery." To Elyra: "May I look at your foot?" `[CHOOSE]` yes /
not yet — if not yet, he sits, waits, Nia feeds Elyra bread and
salted cheese first ("Small bites."). Flag `ch1_hook_maren_touch`.
Cut is three days old. "I woke today." "Then your body has been
busy without you." Ledger open: names, who paid, who couldn't.
Her page: *Found west ruins. Halo broken. Cape burns, patient
doesn't. Watch.*

### 3:30 First fight — husk-hound
War-construct of rib-bone and harness, still clearing a perimeter
nobody alive ordered. First lunge `[DODGE]` (attacking first also
works, harder). `[ATK]` one crystal blade forms in hand; shards
break only from the strike, cutting harness straps. Hound collapses
into bone and harness, harmless; in its chest pack, packed in straw
where a core should be, a child's wooden horse — someone retired it
kindly, someone woke it anyway. Blade and shards gone; palm bleeding
from gripping what isn't there. Maren wipes the shard marks in mud
away with his boot. Wounded soldier whispers: "That cut—" then
sleeps. Nobody explains. Nia: "El stopped it." Maren: "Say it
right in Briarford or they will make it bigger."

### 4:30 Carry + ford — exit to Town
`[CARRY bucket]` real carry state: slower, no attack, set down with
USE; route runs forward to the ford, no backtracking. Hands shake;
Nia steadies it, pretends not to see. Maren: "Stay in the ruins and
be a mystery. Or come down and be a person first. People ask
follow-up questions." Nia: "Also soup." `[WALK ford]` cold water,
reflection: lavender bob, crimson eyes, broken halo — a stranger
Nia already named. Elyra answers to "El" before she decides to.
"El, then. For now." Nia: "For now is how most names start."
**Chapter 1 opens in Briarford** (Market Green, Alba's Hearth).

Flags: `ch1_hook_name_answer`, `ch1_hook_maren_touch`,
`ch1_hook_bell_gate` (open/vouched), `ch1_hook_hound_stopped`.
Each needs setter+reader+save in coding handoff; dialogue line IDs
from day one. No creator/Aevon/entity/prophecy/respawn lines.
Exactly 2 authored rewards remain later in Ch.1, none here.

Next: composite re-review, wire Hook playable (wake→fight→exit flag)
at iso 35/45, fresh-player comprehension. Chapter 1 NOT READY,
Slice NOT PASSED, locked 0/45 min, POCO NOT RUN.
