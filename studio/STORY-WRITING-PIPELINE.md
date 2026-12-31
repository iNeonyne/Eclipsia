# Story / Writing pipeline stage (2026-12-31)

Stage inside **Game Design** (pipeline 4 of 8), not a ninth pipeline.
Goal: **good story, deep unique characters. No generic designs,
characters, or story.** Mue1 owns writing/canon integration and merges
PRs without waiting for owner (owner 2026-12-31); owner direction/
canon verdict still final when given. Mue3 research + independent QC.
Mue2 receives approved briefs only (environment dressing, no canon).
Progress = locked playable minutes (`studio/ROADMAP.md`), never pages.

## Skills that inspire the writers (read before drafting)

- `character-design-narrative`: every character wants something;
  flaw/contradiction; distinct voice identifiable without names;
  relationship web (hostile/friendly, submissive/dominant, status);
  NPC routines/goals independent of Elyra; show in action, not
  exposition; no walking exposition / personality-free quest givers.
- `story-structure-game`: string-of-pearls (fixed scenes / free play);
  hook then first real choice; consequences shown soon **and** again
  later via carried flags; fake choices FAIL; core spine vs optional
  peripheral (lore/side never gates core comprehension/rewards);
  every beat changes play (verb/space/enemy/resource/relationship).
- `dialogue-systems`: choice -> flag with setter+reader+save field;
  costs on transition once; line IDs from day one; graph-walk every
  path, dead end/softlock = FAIL.
- `story-to-concept`: story character sheet -> concept brief -> QC
  85+85 -> owner art gate -> build. Visual identity must carry story.
- Stale skill text (creator leaks in Ch.1 dialogue, old gates/bars)
  never overrides current canon/decisions; flag conflicts, don't copy.

## The 3 writers (blind, parallel, same brief)

Same Canon+Beat Brief packet, same entry/must-hit/exit states, blind
to each other. Only the route through the middle is free.

| Writer | Angle | Must prove |
|---|---|---|
| W1 Character | want vs wound, contradiction, subtext, voice | each major character wants something specific here and pays/reveals |
| W2 Plot/Playable | causality, hook, verbs, choice consequence | each beat causes next; player does the story; objective clear |
| W3 World/Mystery | place, ritual, objects, reveal order | scene could only happen here, with these people; hints not lectures |

Brief packet (missing item = not ready): canon locks; character
sheets (want/need/wound/lie/contradiction/voice fingerprint/never-
says/relationship friction/only-they-would-do); beat (place, minutes,
verbs, entry, 3-5 must-hits, exit, flag, show-not-tell, word cap);
forbidden list; open slots writers may invent.
Output per writer: intent (2 lines), scene 600-900 words with verbs
marked `[WALK][FIGHT][CHOOSE][INSPECT][USE]`, choice/flag, exit hook,
self-tags (3 strongest unique elements, canon risks taken).

## Reviewer team (independent, blind, aspect-scored)

No writer reviews/edits/tie-breaks own round. Drafts anonymised,
scores locked before discussion, every deduction cites line/beat +
concrete fix ("feels generic" is invalid).

| Reviewer | Aspect | Fatal flaw |
|---|---|---|
| R1 Character/Dialogue | depth, contradiction, blind voice attribution | interchangeable voices; acts only for plot |
| R2 Structure/Playable/Canon | causality, pacing/minutes, verbs, canon | coincidence plot; canon break; dead cutscene |
| R3 Anti-Generic/World | originality, place specificity, emotion | swap-test fail; generic fantasy reskin |

Weights/floors: character 20% (>=80), dialogue 15% (>=80), causality/
choice 15% (>=80), canon/world 15% (>=85), originality 15% (>=85),
emotion 10% (>=75), pacing/playable 10% (>=75).
**Gate: weighted >=85 AND canon >=85 AND originality >=85 AND no
aspect below floor AND zero S1.** Below = FAIL, text defects/fixes.
S1 canon/continuity, S2 generic/voice/fake choice, S3 pacing/clarity,
S4 polish. Spread >15: evidence + one blind re-score, median stands.
Tie-break: canon, character, originality, fewer S1/S2, clearer goal.
Max 3 rounds; same defect/no gain (<5) = stop, change approach
(new trio/angles/structure/conflict, research pass, cut/merge scene).

## Best-of synthesis (include the best, no Frankenstein)

One editor (not a writer that round) rewrites in one voice:
1. **One spine:** strongest causality+character draft is the base.
2. **Max 3 transplants:** whole modules only (beat/exchange/image/
   mechanism), never single lines stitched into foreign dialogue.
3. Compatibility per transplant: motivation, voice, canon, minutes.
4. Seam pass x3: causality, blind voice, verb/choice at least /90s.
5. Ledger: spine, kept/rejected + why; rejected good material to
   variants, not forced in.
6. Composite re-reviewed blind as a new draft; cherry-picks inherit
   no pass. If no draft >=70 character+story, re-brief, don't rescue.

## Deep unique characters / anti-generic gate

Named character spec before concept approval: function, want, need,
wound (causes repeatable behaviour), contradiction, flaw/coping,
secret (who must not know + consequence), cost, relationship web
(>=2, history/asymmetry/tension/tell/break condition), voice (rhythm,
vocabulary, avoided topics, stress change, never-says), visual
identity (element -> cause -> behaviour -> consequence), gameplay
expression, arc decision, >=3 non-transferable details.
Uniqueness proof: fingerprint (want+contradiction+cost), nearest
similar character + why cannot swap, scene proving contradiction,
what they make worse, what only they make possible.

Mandatory tests: swap, silhouette+motivation, remove-the-gimmick,
blind dialogue, pressure, relationship specificity, cost (defining
trait sometimes hurts), visual cause, scene proof, opposite choice,
no-adjective, consequence. Banned unless transformed by specific
cause+contradiction+cost+consequence proven in scene: chosen one,
amnesia-as-exposition-delay, mysterious stranger, flawless mentor,
kind-only healer, stoic-only warrior, comic-relief-only, tragic past
with no present behaviour, secret identity as development, power/
destruction-only villain, prophecy removing choice, fetch-three,
exposition elder, NPCs who only give directions.
Anti-generic gate FAIL (originality capped 69) on any critical flag:
stock swap works unchanged; motivation only save-world/find-truth/
get-stronger; dialogue any JRPG character could say; outcome
predictable from first beat; world details reskinnable generic names.

## Chapter shape (playable minutes)

Hook 0-5 (verb + mystery, no lore dump), Town, Field, Boss,
Reward/Exit; exactly 2 authored Ch.1 rewards, no tree/grind, writers
invent no extra progression. Dialogue: short mobile lines, one idea
per box, every line wants/hides/bargains/wounds, none only informs.
Flags `ch<N>_<beat>_<state>`, setter+reader+save. Handoffs: character
concept brief, coding dialogue/flags, env dressing, audio motif,
UI journal, QC walkthrough + comprehension questions.

First run: `studio/CHAPTER1-BEGINNING-STORY.md` (3 writers, reviewer
team, synthesis). Chapter 1 NOT READY, Slice NOT PASSED, final
art 0, POCO/fresh-player NOT RUN. Candidate is not locked minutes.
