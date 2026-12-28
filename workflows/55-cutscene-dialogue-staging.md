# 55 — Cutscene & Dialogue Staging (in-engine cinematics)

> **Current direction (2026-12-28, supersedes older wording below):** HD-2D detailed 2D cast; Elyra/NPC gameplay sprite **256×384**; **8 directions guaranteed / 16 stretch**; isometric 3D town (ortho **~9 m**, **128 px/m**); **mobile-only Android**; **Blazium 0.9.149 + GDScript**; **12 white crystal shards as separate 2D sprites**. **Pixel Snapper is banned — do not use; Track B fake-pixel cleanup = Unfaker only.** QC: independent code QC; **no independent art-QC gate** — the user's look verdict decides art. Draw calls: single source in `workflows/BOUNDARIES.md` (design ≤120 / target ≤150 / ship-block >300) — do not restate a second budget.
>
> **Owner/precedence:** `studio/OPERATING-CONTRACT.md` = process authority; `workflows/BOUNDARIES.md` = playbook ownership/tie-breaker; this file owns only its BOUNDARIES-assigned subject (restatements are pointers, not second sources). **Tool-status truth:** local tools present are **Blazium + Blender + Git LFS only** — any other tool named below as installed/KEEP/primary (incl. Krita) is **NOT INSTALLED locally** / historical-research mention until re-verified. **NOT RUN default:** owner = this playbook's BOUNDARIES owner; unblock = run the named gate/proof and record evidence (engine/device proof where stated); NOT RUN is never a pass.
>
> **Summary card (long file, >800 lines):** covers — 0. Decision question (per `44`, written before the answer); 1. Where Eclipsia actually is [Verify before building]; 2. Scene taxonomy — five tiers, pick the cheapest that lands; 3. When NOT to cutscene [Proposal — review flags]; 4. Reference games — take / adapt / reject; 5. Iso blocking grammar; 6. Camera during scenes (within the `50`/`01` contract); 7. Dialogue presentation timing (staging slice; `16` owns layout); 8. Skip, fast-forward, replay, recap [Proposal — non-negotiable set]; 9. Scene state machine, transitions, interruption. Read the BOUNDARIES-owned sections for your ticket first; gates marked NOT RUN: owner = this playbook's BOUNDARIES owner, unblock = run the named proof and record evidence.


> **Boundary header.** **Owns:** staging only — scene taxonomy, iso
> blocking/marks/facing/eyelines, camera behaviour during scenes,
> letterbox/prompt timing, typewriter/advance timing as staged,
> skip/fast-forward/replay/recap behaviour, scene state machine,
> gameplay↔scene transitions, interruption/death/save fail-safes,
> staging-cue data format, soft-lock matrix for scenes.
> **Does not own:** words/quests/lore (`13`), interaction selection/
> prompts (`42`), tutorial (`33`), UI/HUD layout (`16`), iso design/
> camera contract (`50`), camera rig implementation (`01`), ambient
> NPC/companion life (`47`), audio/music (`14`), VFX construction
> (`15`), coding architecture (`40`), interiors/occlusion (`43`),
> save/streaming implementation (`20`), boss design (`18`).
> **Supersedes:** nothing. On conflict `BOUNDARIES.md`, canon and
> Neonyne's latest direction win; the owner file wins its numbers.
> Coordinator to add the BOUNDARIES/ROUTER row — not done here.
>
> **Scope [Canon]:** Eclipsia, dark-fantasy story action RPG, story
> is a pillar; 3D isometric, mobile-only Android landscape touch,
> Blazium 0.9.149 + GDScript, pixel textures, **text dialogue only,
> no voice acting**. Chapter 1 dialogue authorised; later chapters
> not yet — staging for them is pattern only, no new scenes/lines.
> Cast anchors: Elyra (white bob, red eyes, gold halo, black cloak,
> purple lining, shards separate), Nia companion (dies end Ch.3 —
> staging must never foreshadow by accident), Maren Holt healer,
> Selene, Seraphine. Ch.1: Second Bowl opens, Dawnbrand wakes via
> sanctuary/relic, church minimal in Ch.1, Tomas quarantined Ch.2+.
> White crystal = Elyra/sanctuary only; purple = corruption (+Elyra
> scarf/lining). Input buffer 200 ms [Canon]. Camera pitch undecided
> −30° vs −35.264°, fixed rotation [Canon/50]. No live minimap Ch.1
> is a `46` proposal, not re-decided here.
> **Excluded [Canon]:** localization, accessibility, marketing,
> monetization — not researched, not re-proposed. Text-only is noted
> because it changes staging, not as a localization topic.
>
> **Labels (per `44`):** `[Sourced]` cited external source ·
> `[Canon]` locked Eclipsia truth · `[Proposal]` Eclipsia rule/budget
> to adopt then validate on device · `[Verify]` must be checked in
> Blazium/on device before anyone relies on it. Never quote a
> `[Proposal]` number as a standard. All gates below are **NOT RUN**
> unless a dated build/device result is recorded in the ticket.

---

## 0. Decision question (per `44`, written before the answer)

> In Eclipsia Ch.1 on a landscape phone, which staging system —
> (A) talk-in-place everywhere, (B) a tiered taxonomy from bark to
> setpiece with authored marks and a scene director, or (C) filmic
> cutscenes with free camera — lets a story-pillar game land Second
> Bowl and the Dawnbrand waking with text only, without soft-locks,
> unskippable-text resentment, or a per-scene bespoke code cost the
> agent studio cannot repeat for 12 chapters?
> **Primary outcome:** player can always say who is speaking, where
> they stand, what changed, and how to leave/skip; no scene can
> strand Elyra, an NPC, a flag, or the camera.
> **Kill threshold:** any staging tier that needs a second camera
> contract, per-scene code, or unskippable repetition after death
> is rejected however good it looks in a capture.

**Verdict [Proposal]: B, tiered and boring on purpose.** One scene
director, five tiers (§2), authored marks, fixed-rotation iso camera
that only pans/zooms within the `50` contract, every scene skippable
or fast-forwardable, every exit transactional. C is rejected: free
camera breaks the fixed-rotation contract, doubles façade/occlusion
cost (`50` §5), and phones have no spare thumb for it. A alone is
rejected: Dawnbrand/boss beats need composition talk-in-place
cannot guarantee. The interesting work is not cinematics; it is
*repeatable, interruptible staging*.

## 1. Where Eclipsia actually is [Verify before building]

Facts below were read from the project on 2026-12-27; re-check, do
not trust this file over the tree.

- `scripts/dialogue.gd` (614 lines): `DialogueBox extends
  CanvasLayer`, text-only, data in `data/dialogue_ch1_main.json`
  (15 sequences: `ch1_wake`, `ch1_first_fight`, `ch1_found`,
  `ch1_sanctuary`, `ch1_naming`, `ch1_boss_intro`, `ch1_boss_outro`,
  `ch1_briarford`, `ch1_close`, + early solo/escort variants) and
  `data/dialogue_sq_west_second_bowl.json` (7 sequences:
  offer/progress/Millow/ford/cart/complete/abandon-reaccept, plus
  objectives/barks/journal/reward). Signals: `dialogue_started`,
  `line_shown`, `choice_made`, `dialogue_finished(id, skipped)`.
  Flags/quest state stay with the integrator — good separation,
  keep it. Typewriter 55 chars/s, first tap completes reveal,
  second advances; Skip button ends sequence at once; choices are
  large buttons, flavour only. `pause_game := true` freezes the
  tree and restores prior pause state. Portrait slot exists,
  shown only if a portrait resolves (no placeholder box); Elyra
  neutral/smile/determined/hurt files are claimed in the header
  comment `[Verify on disk + independent QC]`.
- `scripts/quest_second_bowl.gd`, `scripts/ui/
  portrait_dialogue_overlay.gd`, `npc_dialogue_trigger.gd`,
  `dialogue_trigger_registry.gd`, `journal_codex.gd` exist —
  reusable dialogue + story JSON + Second Bowl quest logic are
  real inputs, not greenfield. Audit before replacing anything.
- Dialogue Manager 4.3.0 addon: smoke PASS in Blazium, **not
  integrated**, autoload is manual `[per brief; Verify]`. It is
  not in `project.godot` as read here. §13 decides its role;
  do not silently adopt or discard it.
- `inklecate` NOT INSTALLED locally (historical `[per brief]` claim). Ink is a writer format,
  not a staging system (§13.3).
- **Gaps this playbook must close:** no scene director/marks, no
  camera staging states, no skip-to-state transaction, no
  interruption matrix, `pause_game` freeze conflicts with staged
  movement/animation (§9.2), skip currently ends the sequence —
  who applies end-state flags on skip is integrator convention,
  not yet a contract.

## 2. Scene taxonomy — five tiers, pick the cheapest that lands

Classify before writing or blocking. Tier decides control lock,
camera, skip, cost, and QC. Upgrading a tier needs a named reason
in the ticket ("reveal needs composition"), never "more cinematic".

| Tier | Name | Player control | Camera | Text surface | Skip |
|---|---|---|---|---|---|
| T0 | Ambient bark | Full | Gameplay | Bubble/edge chip, no box | n/a, walks away |
| T1 | Talk-in-place | Locked move, free exit | Gameplay, slight bias | Dialogue box | Exit anytime |
| T2 | Staged dialogue | Locked | Authored pan/zoom to marks | Box + portraits? (§19) | Fast-forward + skip |
| T3 | Setpiece | Locked, scripted moves | Authored moves in iso contract | Box, sparse; action carries | Skip to end-state |
| T4 | Boss intro/outro | Locked, then arena handover | Zoom-out authored | Box, 2–6 boxes max | Skip; never on retry in full |

### T0 Ambient bark
- Overheard pairs, companion remarks, town reaction (`47` owns
  life/schedules; `13` owns words; 55 owns only *staging rules*:
  distance, facing, bubble anchor, collision with prompts).
- `[Sourced]` CrossCode's Xeno Dialogues: NPCs talk to each other,
  bubbles appear in proximity, player may chime in at a marked
  line, converting to regular dialogue (§4.2). Adopt the shape.
- Rules [Proposal]: trigger radius > talk radius so it starts
  before the prompt competes; one bark conversation audible per
  screen; bubbles never cover the Interact prompt or a telegraph;
  walking away ends it with no flag debt; never carry quest-critical
  information only in T0 (a player who never stands still must
  still understand the quest — `13` critical-path rule).

### T1 Talk-in-place
- Default for NPC topics, shop/healer talk, repeat visits. Elyra
  and NPC turn to face each other (`42` §8.2 TURNING), nobody
  walks to a mark, camera stays gameplay with optional small bias
  toward the midpoint. Exit is a first-class choice, always.
- This is where most Ch.1 lines should live. If a T1 scene feels
  flat, fix facing/distance/backdrop (`50` staging: doorway light,
  banner backdrop, silhouette separation) before promoting tier.

### T2 Staged dialogue
- Story beats with 2–4 speakers where *who stands where* is part
  of meaning: naming, a refusal, a shared meal decision, Maren
  suspecting. Actors walk to marks (or fade-cut if >~6 m [Proposal]),
  camera pans/zooms to an authored framing, letterbox optional
  (§6.3), companion placed, bystanders frozen or cleared.
- Budget [Proposal, from `13`]: ≤12 boxes main, ≤6 side. A T2
  scene needing more is two scenes or a writing problem.

### T3 Setpiece
- Something *happens* in the world: Dawnbrand wakes, a seal breaks,
  corruption takes a bridge. Dialogue is sparse; shards, light,
  sound and movement carry it (`15`/`14` own construction; 55 owns
  cue order and fail-safes). One T3 per chapter beat, not per quest.
- Every T3 must be describable as a cue list (§13) with an
  end-state snapshot. If it cannot be skipped to that snapshot,
  it is not shippable.

### T4 Boss intro/outro
- `18` owns the boss; 55 owns the handover: arena lock visible
  before dialogue, boss and Elyra on marks with escape lane
  readable, intro ≤6 boxes, outro never delays loot/sanctuary
  relief. **Retry rule [Proposal]:** after first view, intro
  collapses to a 1-line bark or nothing; death must never buy a
  full re-watch. This is the single most resented pattern in the
  genre (§4.5 failure case).

## 3. When NOT to cutscene [Proposal — review flags]

Do not stage (use T0/T1, environment, or gameplay) when:

1. The information is a direction, price, or tutorial step —
   objective chip/journal (`46`/`33`) beats a locked scene.
2. The player just did the thing being explained. Show consequence
   in world (gate open, NPCs react, journal updates), not a scene
   saying it happened.
3. It repeats: rest, fast travel, shop, sanctuary menu, respawn.
   Repetition + lock = resentment; T0 bark at most.
4. Combat is live or could start: never lock control with a
   telegraph pending, an enemy mid-attack, or Elyra at low HP
   near hostiles. Clear/freeze hostiles first or defer the scene.
5. The beat is lore-deep (ring 3, `13` §5): codex/environment.
   Staging deep lore makes it feel mandatory and spoils pacing.
6. Only one character emotes at the camera. If nobody's position,
   choice, or relationship changes, it is a bark with delusions.
7. The scene exists to hide loading/streaming. Fix streaming
   (`20`); a cutscene used as a loading screen will be skipped
   into an unloaded room — a soft-lock generator.
8. First-time control teaching (`33`): teach by doing in T1 at
   most; never lock the player to watch the verb they must learn.

**Frequency budget [Proposal]:** Ch.1 target — T3/T4 beats are
countable on one hand (wake/found, sanctuary Dawnbrand, boss
in/out, close); T2 for named story turns; everything else T0/T1.
If a quest needs two T2s, merge or demote one. Record tier counts
in the chapter ticket; tier inflation is scope creep with a camera.

## 4. Reference games — take / adapt / reject

### 4.1 Hades (Supergiant) — portraits over a live iso world
- `[Sourced]` Boss dialogue: large portrait fills left third,
  small in-world figure stands in the dimmed live chamber behind
  the box, nameplate tab on the box, two short lines; no cut to a
  separate conversation screen (§20). Delivery is conversational
  barks in hub/mid-run, no cutscenes gating runs, no unskippable
  scenes; >22,000 lines from <20 people, reactive to last death/
  weapon/god (§20).
- **Take:** portrait + live world behind, nameplate discipline,
  short boxes, story that survives interruption/re-entry, reactive
  one-liners instead of long scenes.
- **Adapt:** Hades is fully voiced; Eclipsia is text-only [Canon],
  so portraits/typewriter/pauses carry performance (`13` §3.3) and
  line counts must be far smaller. Portrait size must shrink for
  phone landscape thumbs (`16`/`29` own layout; 55 owns that the
  in-world speaker stays visible and identifiable).
- **Reject:** volume as a strategy. Agent-written 22k lines is a
  continuity/QC liability, not a pillar.

### 4.2 CrossCode / Alabaster Dawn (Radical Fish) — overheard life
- `[Sourced]` Xeno Dialogues play automatically in proximity,
  NPCs talk to each other, player chimes in at a specific sentence
  converting to regular dialogue; regular dialogue = explicit
  interact, best for single NPCs; NPC dialogue kept short
  (~10 sentences max in their contest guidance) (§20). Cutscenes
  presented via dialogues + animations + facial expressions.
- **Take:** T0 overheard pairs, chime-in conversion, expression
  changes as staging, short NPC scenes.
- **Adapt:** bubbles on a phone must anchor above heads with a
  tail/offset that survives iso depth sorting and never sits under
  thumbs; cap simultaneous bubbles at 2 [Proposal].
- **Reject:** side-message log as primary story surface; fine for
  barks, fatal for reveals a player can miss while fighting.

### 4.3 Death's Door / Children of Morta — economy and home
- `[Sourced]` Death's Door: mostly fixed iso camera, economically
  written dialogue that never slows momentum, text-led NPCs with
  non-verbal vocal texture, boss-as-person beats before/after
  fights (§20). Children of Morta is cited in `50` for home-as-heart.
- **Take:** few lines, placed well; meet the boss as a person
  before the arena (T1/T2), eulogy after (short T2/T4 outro);
  sanctuary/home staging where rest/food scenes repeat cheaply
  (Second Bowl's shared table is Eclipsia's version [Canon theme]).
- **Adapt:** Death's Door protagonist is mute; Elyra speaks and
  arcs toward enjoying food/rest [Canon] — her lines must change
  staging over chapters (sits, eats, stays), not just text.
- **Reject:** lore dumps at the end; if Ch.1 needs a dump, the
  reveal ledger (`13`) was not staged early enough.

### 4.4 Octopath Traveler — HD-2D dialogue, absent party warning
- `[Sourced]` Story plays largely in dialogue boxes over diorama
  scenes, no pre-rendered extravagance; but cutscenes treat the
  chapter hero as alone, party barely interacts outside optional
  banter (§20).
- **Take:** in-engine diorama staging is enough; do not buy FMV.
- **Adapt/Reject:** the absent-companion failure is exactly what
  Eclipsia must not copy — Nia present in world must be present,
  placed, and acknowledged in T2+ scenes, or visibly sent away
  with a reason. A companion who vanishes for scenes teaches the
  player she is furniture, which would poison Ch.3 [Canon].

### 4.5 Genshin Impact — systems only, and the failure case
- `[Sourced]` Long-standing player demand for a dialogue skip;
  dialogue historically unskippable, advance gated on voice/
  animation finishing, choices converging to the same outcome;
  later faster pacing + log re-read, still no full scene skip in
  reports (§20). Treat exact current behaviour as `[Verify]` —
  the *pattern* is the lesson, not the version.
- **Take (systems):** auto-play toggle, dialogue log/history,
  fast text advance, summary after skip.
- **Reject:** unskippable scenes, animation-gated advance (player
  waits for a character to finish walking to read the next line),
  fake choices that only delay. **Failure case for Eclipsia:**
  a player dies to the Ch.1 boss, respawns at sanctuary, re-enters,
  and must re-watch intro + walk-to-marks at fixed speed while
  text reveals slower than they read. That one loop, repeated,
  converts story pillar into story tax. §8 exists to prevent it.

### 4.6 Bastion — the contrast: never interrupt
- `[Sourced]` Supergiant's constraint: never interrupt play for
  story — no cutscenes, no dialogue trees, no press-to-advance;
  reactive narration responds to input in real time (§20).
- **Take:** the question every T2+ must answer — "why must play
  stop for this?" Reactive T0 barks for Elyra/shard/sanctuary
  moments borrow the spirit.
- **Reject:** narration itself. No voice acting [Canon]; a text
  narrator would fight Elyra's own voice and the reveal ledger.


## 5. Iso blocking grammar

Fixed rotation is a gift: composition is authored once and true
for every player (`50` §5). Blocking exploits it; it never fights
it. All distances [Proposal], tune vs Elyra height on device.

### 5.1 Marks, not coordinates in dialogue data
- A **mark** is a named `Marker3D` in the area scene:
  `mark_<scene>_<actor>_<beat>` with authored facing. Dialogue data
  references mark ids; it never contains raw positions (§13).
  Moving a mark in the editor must not require editing lines.
- Every T2+ scene defines: entry marks, speaking marks, exit/
  return marks, camera framing (§6), clear zone (where bystanders/
  hostiles must not be), and a fallback if an actor cannot path
  (fade-cut to mark after timeout — never wait forever, §9).
- Separation: speakers 1.2–2.0 m apart for T1/T2 intimacy;
  confrontations 2.5–4 m with the contested object/door/shrine
  between or behind; group scenes in a shallow arc facing
  camera-side, never a circle (backs to camera hide faces and
  nameplates must then do all the work).
- Depth staging: put the power figure north/far (higher on
  screen, smaller claim on foreground), Elyra south/near unless
  the beat is her dominance; steps/terraces (`50` height bands)
  are free status — sanctuary steps, shrine plinth, doorway.
  Never stage key dialogue where roof/tree fade toggles (`50`).

### 5.2 Facing and eyelines in iso
- Actors face each other along the conversation axis; cheat
  facing 15–30° toward camera so faces/halo/scarf read [Proposal].
  Pure profile and pure back-to-camera are both forbidden for a
  speaking line unless the line is *about* turning away.
- Eyeline = head/shard direction, not eye tracking. Elyra's
  shards are her eyeline amplifier: shards drift toward what she
  attends to, still when she listens, assemble only when the beat
  is threat/choice [Canon: shards assemble into forms; staging
  must not spend that signal on idle chat].
- Halo: thin gold ring reads at phone size only against dark/
  plain backdrop; do not stage Elyra's key lines against bright
  sky/water/marble where halo + white bob vanish. Backdrop check
  is part of blocking QC (§17), with `30` colour law.
- Speaker identification must survive muted colour: nameplate +
  portrait (if adopted) + facing + bubble/box position agree.
  Never identify speaker by colour alone.

### 5.3 Occlusion during scenes
- `43`/`24` own fade implementation; 55 owns the rule: during
  T2+, no foreground roof/tree/banner may cross a speaker's face
  or the dialogue box safe zone. Pre-clear by framing; fade is
  the fallback, not the plan. Bystanders crossing between camera
  and speakers are frozen, rerouted, or cleared (§10) — a town
  NPC wandering through Dawnbrand's waking is a staging bug.
- South/foreground space is thumb + dialogue box territory
  (`50` §10). Keep speakers in the middle band of the screen;
  a speaker behind the box is not staged, however correct the mark.

### 5.4 Shard/halo acting (Elyra's performance budget)
Text-only means Elyra acts with body, shards, halo, cloak.
Reusable acting states [Proposal], built once, cued by id:
`shards_idle_orbit`, `shards_attend` (toward speaker/object),
`shards_still` (grief/refusal), `shards_scatter` (shock, brief),
`shards_assemble_<form>` (threat/choice only), `halo_dim/bright`
(sanctuary/relic resonance only — white crystal law [Canon]).
No per-scene bespoke shard choreography below T3. If a line needs
a new acting state, it is an animation ticket (`05`/`25`), not a
dialogue-data hack.

## 6. Camera during scenes (within the `50`/`01` contract)

### 6.1 Allowed moves [Proposal]
- **Pan** (translate rig on ground plane) to authored framing;
  **zoom** by ortho `size` between authored states (`50`: dialogue/
  sanctuary close, exploration default, boss out); **bias** toward
  speaker midpoint; **hold** with micro-drift off. Ease in/out,
  0.6–1.2 s for T2 entry, never a snap except fade-cut setpieces.
- Speaker-change reframing: small pan (≤1.5 m) only when the new
  speaker would otherwise leave the middle band. Reframing on
  every line is seasickness; Hades holds the chamber and lets
  portraits change (§4.1).

### 6.2 Forbidden
- Yaw/pitch change, orbit, dolly-zoom tricks, FOV language (ortho
  has no FOV zoom, `50`), camera collision solving, shake during
  dialogue (shake is combat feedback, `25`), framing that requires
  the widest aspect ratio to see a speaker (balance narrowest,
  `50`). Pitch −30 vs −35.264 undecided [Canon] — staging must
  pass at both until the A/B verdict; marks/framing recorded in
  metres, not screen pixels, so the verdict does not restage Ch.1.

### 6.3 Letterbox [Proposal — open decision §19]
- Letterbox bars signal "control taken" honestly, but on landscape
  phones they steal vertical metres already taxed by dialogue box
  + thumbs. Recommendation: **no letterbox T0–T2**; T3/T4 may use
  slim bars (≤6% height each) *only* if dialogue box sits inside
  the lower bar zone without covering speakers. Bars animate with
  camera move, never pop. If playtest reads bars as "movie, put
  phone down", cut them — the box + control lock already signal.
- Prompt timing: Interact prompt hides the frame control locks;
  dialogue box appears after camera settles or 250 ms, whichever
  first [Proposal] — text arriving while world still slides is
  unreadable, text waiting for a long walk is Genshin (§4.5).

## 7. Dialogue presentation timing (staging slice; `16` owns layout)

### 7.1 Typewriter and advance
- Current: 55 chars/s, tap completes, tap advances (§1).
  `[Proposal]` Keep two-tap logic; make speed a setting with
  instant option; add punctuation pauses (`. ? ! …` +120–250 ms)
  only if they do not gate advance — tap always completes instantly.
  `[Sourced]` Dialogue Manager's `DialogueLabel` types with
  `seconds_per_step`, emits spoke/started/skipped signals, and
  supports timed pauses (§20) — whichever runner wins (§13),
  these behaviours are the contract.
- Reading floor: a box must not auto-advance. Auto-play is opt-in
  (§8), advances after reveal + max(1.2 s, chars/18 s) [Proposal],
  pauses on choice, and any tap disables it for that scene.
- Choice timing: choices appear only after line fully revealed
  or tap-completed; choice buttons never under the advancing tap
  zone; a choice cannot be selected by the tap that revealed it
  (fall-through guard §7.2 applies inside dialogue too).

### 7.2 Tap-to-advance and the fall-through guard [Canon-adjacent]
- `42` §7.1 is law: input modes own the tap; on mode exit swallow
  gameplay input 200–300 ms or until all fingers lift, whichever
  later; buffered dialogue-advance never buffers into Attack.
  55 adds staging cases: tap that skips a walk-to-mark, tap that
  ends T3, tap on Skip, tap during fade — all are dialogue-mode
  taps and die in dialogue mode. Test each (§17).
- Advance zone = dialogue box + generous margin; Skip/Log/Auto
  are separate targets (`16` sizes) that never advance. Joystick
  thumb resting during scene must not advance or move Elyra on exit.
- Input buffer 200 ms [Canon] does not apply across mode changes:
  intents are dropped on scene entry/exit (`42` §7.3 revalidation).

### 7.3 Readability on phone [Proposal, validate on device]
- Speaker name always visible; stage directions visually distinct
  and portrait-free (current code does this — keep).
- Max ~90 chars/box, ≤3 lines at dialogue zoom (`13` budget);
  if a line needs scrolling inside the box, it is two boxes.
- Contrast check against brightest/darkest scene backdrop, not
  against editor grey. Portrait (if adopted) must not shrink text
  below `16` floor; shrink portrait first.
- No live minimap in Ch.1 (`46` proposal) means scenes must end
  with orientation intact: exit framing shows where Elyra is and
  the next objective direction is restated by journal/chip, not
  by hoping the player remembers pre-scene facing.

## 8. Skip, fast-forward, replay, recap [Proposal — non-negotiable set]

Every T1+ scene ships all four; missing one is a QC fail.

1. **Fast-forward:** hold or toggle advances boxes at reveal-instant
   speed, stops at choices and at lines not yet seen (read-flag
   per line id). This is the re-reader's tool.
2. **Skip scene:** visible from scene start (not after 5 s, not
   hidden in pause). First-view skip allowed — story pillar means
   *offering* story well, not imprisoning. Skip = apply end-state
   transaction (§9.3) + show recap. Hold-to-skip (600 ms, `42`
   hold rules) only if accidental-skip data demands it; default
   is press with recap safety net.
3. **Replay:** journal/codex entry per completed T2+ scene
   (`journal_codex.gd` exists) replays text + portraits in a
   reader, not by restaging actors in world. World restaging
   replay is a T3-only luxury, post-Ch.1, if ever.
4. **Recap:** 1–3 line journal summary in Elyra's voice (`13`
   §4.5) written at authoring time, shown on skip and stored.
   "Skipped" must never mean "lost": objective, flags, rewards,
   and who-knows-what are identical skipped or watched. Any
   difference is a bug, however intentional it felt.

- Seen/read flags are per line id, saved (`20` owns format).
  Conditional bundles (current code: progress/abandon sequences
  are `start_line` only, never whole-sequence) must mark only
  lines actually shown.
- Boss retry collapse (§2 T4) and death-return (§9.4) are skip
  system cases, not special-case code.

## 9. Scene state machine, transitions, interruption

### 9.1 Director FSM [Proposal, per `40` small-FSM rule]
```text
IDLE ──request(tier,scene_id)──▶ GATHERING (actors→marks, clear zone)
GATHERING ──all placed/timeout-fade──▶ FRAMING (camera→authored)
FRAMING ──settled/250ms──▶ PLAYING (lines/cues)
PLAYING ──choice──▶ PLAYING (branch)   PLAYING ──skip──▶ RESOLVING
PLAYING ──last cue──▶ RESOLVING (apply end-state transaction)
RESOLVING ──actors released──▶ RETURNING (camera→gameplay, NPCs→life)
RETURNING ──locks zero──▶ IDLE
any ──interrupt(death/combat/app-kill/load)──▶ ABORTING ──▶ IDLE
```
- One director owns mode (`42` modes: DIALOGUE/CUTSCENE are its
  states), movement-lock counted tokens (`42` §8.1), camera
  staging state, and actor claims. Dialogue runner owns lines;
  quest/integrator owns flags; director owns *bodies and camera*.
  No scene script reaches into another's domain.
- Every state has a timeout and a defined abort. GATHERING actor
  stuck >3 s → fade-cut. FRAMING camera blocked → play anyway at
  gameplay framing. PLAYING cue missing actor → skip cue, log,
  continue. A scene that can wait forever will, on a player's phone.

### 9.2 Freeze vs live world
- Current `pause_game=true` tree-freeze is correct for T1 box
  dialogue and wrong for T2+ (actors must walk, shards act, water/
  banners live). [Proposal] Replace global freeze with selective
  simulation: hostiles frozen/cleared, claimed actors director-
  driven, ambient life continues at reduced rate or frozen per
  tier (`47` interface), Elyra input locked by token. `[Verify]`
  process-mode behaviour in Blazium for every claimed node class.
- Time scale tricks are forbidden for staging (they desync
  typewriter, audio ducking, and buffer timing).

### 9.3 End-state transaction (skip = watched)
Scene definition declares: flags set, items/rewards, quest stage,
actor end marks/facings, camera return, journal recap id, audio
state. RESOLVING applies it atomically whether PLAYING finished,
skipped, or aborted-after-commit-point. Commit point is authored
per scene (usually scene start for story beats; choice scenes
commit choice only when chosen — skip before choice applies the
authored default and recap says so honestly, never silently).
Grant-then-flag ordering and idempotency follow `42` §11.

### 9.4 Interruption matrix [Proposal]
| Interrupt | T0/T1 | T2 | T3/T4 |
|---|---|---|---|
| Combat starts | Bark dies; T1 exits, NPC flees (`47`) | Prevent: clear/freeze hostiles pre-scene; if forced, abort to safe marks, scene re-offerable | Arena-locked by design; adds never spawn mid-intro |
| Elyra death | n/a (no damage in T1) | No damage sources allowed in scene zone | Death only after handover; retry = collapsed intro |
| Player pause/app background | Box persists, typewriter halted | Same; timers use unpaused clock | Same; never advance cues while backgrounded |
| App kill / load | Re-offer talk, no flag debt | Restart scene from GATHERING or apply transaction if commit passed — never mid-line restore | Same; boss intro collapsed if seen |
| Save during scene | Save stores pre-scene state + scene id pending | Same; no mid-scene save slot | Same; sanctuary save only (`20`) |
| Fast travel / door | Blocked while locked, prompt explains | Blocked | Blocked until RETURNING |
| Companion absent/stuck | Bark skipped | Fade-cut companion to mark or authored absent-variant line | Same; never block scene on follower pathing (`47` §9.4 warp rules) |
| NPC claimed by another system | Talk refused with reason (`42`) | Director claim wins or scene defers with bark | Claim at GATHERING, release at RETURNING |

- Death-to-sanctuary is gameplay only [Canon]; staging must not
  imply Elyra died in story. Respawn framing = sanctuary, calm,
  no scene auto-replay.

## 10. NPC/companion placement and return-to-life

- Claim → mark → release is a lease with owner + timeout (`47`
  owns schedules; director borrows bodies). On release NPC resumes
  schedule from current position, not teleport-home, unless the
  scene authored a new home (e.g. Second Bowl table becomes a
  place people return to — town-state change, `13`/`47`).
- Nia: default mark is Elyra's shoulder-side, camera-side, never
  between Elyra and interlocutor, never behind dialogue box.
  She reacts (facing, emote) at authored beats; silent statue
  Nia in T2+ is a QC fail (§4.4). Combat presence rules are
  `47` §9.5; staging never spawns/despawns her visibly.
- Bystanders: freeze in place T2 if outside clear zone; clear
  (walk off / fade at edge) if inside; never despawn in view.
  Children/animals/props with loops: keep looping, they sell life.
- Return-to-life beat: 0.5–1 s where actors turn back, camera
  returns, prompt reappears — control returns *after* prompt is
  honest (`42` invariant), not before.

## 11. Animation/emote budget and reuse

- `[Proposal]` Shared emote set per cast family, built once
  (`05` craft, `25` feel): idle, talk-loop (subtle), nod, shake,
  turn-away, sit, eat/drink, kneel, reach, recoil, laugh-shoulders.
  Elyra adds shard/halo states (§5.4). NPCs share rig emotes;
  named cast get 1–2 signature emotes max in Ch.1.
- Cues reference emote ids with blend times; dialogue data never
  names animation files. Missing emote = idle + log, never crash.
- Walk-to-mark uses normal locomotion; no sliding, no moonwalk
  facing. If walk >4 s, fade-cut or start closer — watching
  people commute is not staging.
- Portrait expressions (if adopted §19): neutral + 3 per named
  speaker Ch.1 [Proposal] (e.g. Elyra smile/determined/hurt
  already claimed); expression changes on line, not mid-typewriter
  except authored shock beat. Portrait art is `31`/`30` gated;
  staging must work portrait-less (current code does) so art
  delay never blocks story.

## 12. Audio interface (to `14`, not audio design)

Director emits cue events only: `scene_start(tier)`, `line_start
(speaker)`, `choice_presented`, `setpiece_beat(id)`, `scene_end
(skipped?)`. `14` owns ducking amounts, music states, blips.
Staging requirements [Proposal]: music ducks under T2+ (text has
no voice to protect, but reading needs calm), typewriter blip is
optional/off by default and never per-character at 55 chars/s,
sanctuary/Dawnbrand resonance is a `14` setpiece cue with a
visual equivalent (halo/shard) so muted play still reads, skip
cuts audio with 150 ms fade, never hard-stop mid-note. Listening
verdicts are Neonyne-gated [Canon]; no audio claim here is PASS.

## 13. Data format for staging cues (interface, not a new engine)

### 13.1 Principle
Words, staging, and quest state are three layers with stable ids
joining them. Current JSON already separates lines/choices/flags
via integrator signals — extend, do not replace, until a spike
proves replacement cheaper.

```jsonc
// scene definition (staging layer; one per T2+ scene)
{ "scene_id": "ch1_sanctuary_dawnbrand", "tier": "T3",
  "dialogue_sequence": "ch1_sanctuary",       // words layer (13)
  "marks": {"elyra":"mark_sanct_elyra","nia":"mark_sanct_nia"},
  "camera": {"framing":"frame_sanctuary_steps","zoom":"dialogue"},
  "cues": [ {"at_line":"dlg_..._03","do":"emote","actor":"elyra",
             "emote":"kneel"}, {"at_line":"dlg_..._05",
             "do":"shards","state":"shards_attend"},
            {"do":"audio","event":"dawnbrand_resonance"} ],
  "commit": "start", "recap_journal": "journal_ch1_sanctuary",
  "end_state": {"flags":["dawnbrand_awake"],"actors":"return"} }
```
- Cue verbs are a closed list: `emote, face, walk_to, shards,
  halo, camera, audio, vfx, wait_beat, clear_zone`. New verb =
  director feature + validator + QC case, not a data invention.
- Validator [Proposal, headless]: every mark/framing/line/emote/
  recap id resolves; every T2+ has skip/recap/end-state; no cue
  references Tomas/church content in Ch.1 beyond canon allowance;
  line ids unique, never renumbered (`13` §6).

### 13.2 Dialogue Manager 4.3.0 — decision, not drift
- `[Sourced]` Stateless branching runtime/editor, `.dialogue`
  script format, conditions/mutations, balloon UI, `DialogueLabel`
  typewriter signals, mutation behaviours Wait/DoNoWait/Skip
  (§20). Smoke PASS in Blazium, not integrated, manual autoload
  `[per brief; Verify]`.
- [Proposal] **Do not integrate mid-Ch.1.** Current JSON runner
  already passes the shapes Ch.1 needs (sequences, choices,
  conditional bundles, skip signal). Revisit at chapter boundary
  with a spike: convert one sequence, compare authoring diff,
  validator, skip/read-flag hooks, Blazium export behaviour.
  Adoption criteria written before spike (`44`): branching depth
  actually needed, writer ergonomics, no autoload/export risk.
  If adopted, staging cues ride mutations/signals — director
  contract (§9) unchanged. If rejected, record why; delete the
  addon rather than leaving a second dialogue truth in tree.

### 13.3 Ink / inklecate
- `[Sourced]` Ink is prose-first interactive script: knots,
  choices, diverts, tags (§20). A compiler (NOT INSTALLED locally) would be a tool,
  not a decision. [Proposal] Ink suits branching prose; Eclipsia
  Ch.1 is linear-with-flavour choices, so Ink adds a compile
  step without buying staging. Keep as chapter-boundary option
  alongside Dialogue Manager; never author Ch.1 in two formats.

## 14. Authoring workflow for agents

1. **Tier + beat sheet** (`13` §8): tier, speakers, marks sketch
   (top-down), camera framing name, commit point, recap draft,
   skip end-state. Continuity checks reveal ledger/chapter gating
   (no Tomas, church minimal, Nia alive and un-foreshadowed).
2. **Block greybox:** marks + framing in area scene, placeholder
   emotes, capture at both pitches [Verify] — internal real-
   renderer capture mandatory for visual work [Canon process];
   sent to Neonyne only on ask.
3. **Wire data:** lines (`13`), scene def (§13), validator green.
4. **Interrupt pass:** run §17 matrix cases for this scene before
   polish. Polish on a soft-locking scene is waste.
5. **Independent QC** (maker never self-QCs): staging, readability
   at phone size, skip equivalence, companion presence.
6. **Record:** tier counts, decisions, NOT RUN gates in ticket;
   canon/docs update only via writers/continuity route.

Parallelism: scenes are disjoint if marks/framing names are
namespaced per scene; director/cue-verb changes are serialised
through one owner. Two agents editing one scene def = merge debt.


## 15. Chapter 1 application [Proposal staging; words are `13`/canon]

Existing sequences (§1) mapped to tiers. No new lines invented
here; if a sequence's content disagrees with its tier, writers +
continuity decide, staging follows.

| Sequence / beat | Tier | Staging notes |
|---|---|---|
| `ch1_wake` | T3-lite / T2 | Elyra alone; shards/halo acting carries; camera close dialogue zoom; skip = awake end-state + recap. No companion to place — do not fake one. |
| `ch1_first_fight` | T1→gameplay | Pre-fight lines talk-in-place, then handover with fall-through guard; never lock during telegraph. Tutorial verbs by doing (`33`). |
| `ch1_found` | T2 | First meeting composition: who approaches whom is character. Nia/Maren placement per canon beat; bystander clear zone. |
| Second Bowl offer (`sq_..._offer`) | T2 | Shared-table staging: sit/eat emotes, bowl as centre object, camera framing includes table + speakers. Opens Ch.1 [Canon] — warmth is the hook, stage it like it matters. |
| Second Bowl progress/Millow/ford/cart | T1 (+T0 barks) | Talk-in-place at each stop; conditional bundles via `start_line`; cart beat may walk-to-mark ≤4 s or fade-cut. |
| Second Bowl complete | T2 | Return to table framing (visual rhyme with offer), town-state change: people return to table in ambient life (`47`). Recap + journal. |
| Abandon/reaccept | T1 | No punishment staging, no guilt camera. Exit always honest. |
| `ch1_sanctuary` Dawnbrand wakes | T3 | The Ch.1 setpiece. Sanctuary steps, white crystal only [Canon], halo/shard resonance, sparse boxes, audio cue (§12), skip-to-awake transaction. Church minimal — no church staging language borrowed. |
| `ch1_naming` | T2 | Intimate two/three-shot, cheat facing, backdrop plain for halo. Nameplate discipline carries identity. |
| Early Briarford/Millow/Veywatch solo vs escort | T0/T1 | Variants must stage differently: escort = Nia placed/reacting; solo = barks only. Same lines, different bodies = continuity check. |
| `ch1_boss_intro/outro` | T4 | §2 rules; retry collapse; outro short, relief first. |
| `ch1_briarford` / `ch1_close` | T2 | Town framing wider, banner backdrop (navy + small red cross [Canon]), corruption never in plaza [Canon] — staging must not place purple set dressing there. Close ends oriented toward next objective. |

Ch.1 staging deliverables [Proposal]: director FSM + marks for
table/sanctuary/boss, cue validator, skip/recap for every T2+,
retry collapse, interruption harness cases. Everything else is
T0/T1 polish. If schedule squeezes, demote T2s to T1 before
cutting skip/recap/fail-safes — safety is not the polish layer.

## 16. Production cost tiers [Proposal — relative, validate by timing one scene]

| Tier | Authoring cost | New assets | Repeat cost |
|---|---|---|---|
| T0 bark pair | Lines + trigger; no marks | None | Cheap; volume risk is QC |
| T1 talk-in-place | Lines + facing; existing box | None | Cheap |
| T2 staged | Beat sheet + marks + framing + cues + recap + interrupt pass | Emotes/portraits shared | Medium; first T2 builds the kit |
| T3 setpiece | T2 + bespoke cues/VFX/audio beats + end-state snapshot | Possibly bespoke | Expensive; ration per chapter |
| T4 boss | T2 + arena handover + retry variant | Boss assets (`18`) | Medium once handover kit exists |

Cost law: the first scene of each tier pays for the system; every
later scene must be data + marks only. A scene needing new code
is either a system ticket (director feature, all scenes benefit)
or a demotion candidate. Track actual agent-hours per tier in
tickets; replace this table with measured costs after Ch.1.

## 17. QC gates and soft-lock matrix (all NOT RUN until recorded)

### 17.1 Gates
| Gate | Pass condition | Status |
|---|---|---|
| G1 Tier discipline | Every Ch.1 sequence tiered; T3/T4 count within §3 budget | NOT RUN |
| G2 Blocking capture | Real-renderer captures both pitches, phone size, speakers middle-band, halo readable | NOT RUN |
| G3 Skip equivalence | Watched vs skipped vs fast-forwarded: flags/quest/rewards/journal identical | NOT RUN |
| G4 Fall-through | Exit/skip/choice-reveal taps never attack/dash/move; fingers-lift rule held | NOT RUN |
| G5 Interruption | §9.4 matrix executed per T2+ scene incl. app-kill/load | NOT RUN |
| G6 Companion | Nia placed/reacting or authored-absent in every T2+; no visible spawn/despawn | NOT RUN |
| G7 Readability | ≤90 chars/box, nameplate, contrast on real backdrops, narrowest aspect | NOT RUN |
| G8 Retry | Boss death → collapsed intro; sanctuary return oriented, no auto-replay | NOT RUN |
| G9 Validator | Marks/lines/emotes/recaps resolve; chapter gating (Tomas/church) checked | NOT RUN |
| G10 Device | POCO-class + low-end floor: typewriter, camera ease, no hitches at scene entry | NOT RUN |

Device/listening/visual verdicts need Neonyne gates where canon
requires; internal PASS never becomes "Chapter 1 ready" [Canon].

### 17.2 Soft-lock matrix (test each row; `42` §11 is sibling)
| # | Trap | Required behaviour |
|---|---|---|
| S1 | Actor cannot path to mark | Timeout → fade-cut; scene proceeds |
| S2 | Companion stuck/absent | Warp/fade-cut or absent-variant; never block |
| S3 | Skip before choice | Authored default + honest recap |
| S4 | Skip during walk/camera move | RESOLVING from any state; locks released |
| S5 | App kill mid-scene | Pre-commit: re-offer; post-commit: transaction applied |
| S6 | Death immediately after handover | Retry collapsed; flags not double-applied |
| S7 | Talk spam / double trigger | One director request; second refused, no stacked boxes |
| S8 | NPC claimed by schedule/quest | Claim lease or defer with bark; no body stealing mid-line |
| S9 | Scene trigger re-entered after completion | Seen-state variant/bark, never full replay by accident |
| S10 | Dialogue data missing line/mark | Validator catches pre-ship; runtime skips cue, logs, exits clean |
| S11 | Pause/background during typewriter/cue | No advance while backgrounded; resume same line |
| S12 | Exit into combat prompt overlap | Prompt rebuilds after RETURNING; one current target (`42`) |
| S13 | Save/load around commit point | Exactly one application of end-state (idempotent) |
| S14 | Wide/narrow aspect reframing | Speakers visible at narrowest; extra width is scenery only |

## 18. Checklists and anti-patterns

### Per-scene checklist (ticket items)
- [ ] Tier named + reason if T2+; box count within `13` budget
- [ ] Marks/framing named, namespaced, captured both pitches
- [ ] Speakers middle-band, cheat facing, halo/backdrop checked
- [ ] Nia placed/reacting or authored-absent; bystanders cleared
- [ ] Commit point, end-state, recap, journal entry authored
- [ ] Skip/fast-forward/replay verified equivalent (G3)
- [ ] Fall-through taps tested (G4); prompt honest on exit
- [ ] Interruption rows for this tier executed (§9.4)
- [ ] Audio cues emitted; muted play still reads
- [ ] Validator green; chapter gating checked; independent QC

### Anti-patterns (instant review flags)
- Unskippable or animation-gated advance; skip hidden/late.
- Free-camera/orbit "cinematic" breaking iso contract.
- Companion vanishing for scenes (Octopath failure, §4.4).
- Walk-to-mark commutes; camera reframing every line.
- Letterbox + box covering speakers; portrait shrinking text.
- Scene as loading screen; scene explaining what player just did.
- Per-scene code, raw coordinates in dialogue data, new cue verbs
  invented in data, second dialogue format mid-chapter.
- Purple corruption dressing in Briarford plaza; white crystal
  used as generic magic [Canon colour law].
- Fake choices that only delay; skip that loses flags/recap.
- Logic waiting on animation-finished with no timeout (`42`).

## 19. Open decisions (studio/Neonyne — not assumed)

1. **Portraits adopted?** Code supports optional portraits; Elyra
   expressions claimed. Adopt for named cast T1+ (Hades lesson),
   T2+ only, or none? Cost = expression set per speaker + QC.
   Recommendation [Proposal]: named cast, T1+, portrait-less
   fallback always. Identity/look gate = Neonyne.
2. **Letterbox?** Recommendation §6.3: none T0–T2, slim T3/T4
   only if box integration works. Needs phone capture A/B.
3. **Camera freedom in scenes?** Recommendation: none beyond
   pan/zoom/bias in contract. Any orbit = new contract (`50`/`01`)
   + façade cost — explicit Neonyne/studio decision, not a scene
   ticket's call.
4. **Dialogue Manager vs current JSON vs Ink** at chapter
   boundary (§13.2/13.3 spike criteria). Not mid-Ch.1.
5. **Auto-play default** off [Proposal]; fast-forward hold vs
   toggle; hold-to-skip only on accidental-skip evidence.
6. **Replay depth:** journal reader (recommended) vs world
   restaging for T3. Post-Ch.1.
7. **Typewriter default speed** 55 chars/s current — keep, tune,
   or instant-default? Device readability test decides.
8. **Bark bubbles vs edge chips** for T0 on phone; cap and anchor
   rules need capture proof with thumbs present.

## 20. Sources (accessed 2026-12-27, own-wording synthesis)

Primary/tool:
- Dialogue Manager API (signals, balloon, mutations, DialogueLabel
  typewriter): https://dialogue.nathanhoad.net/v4.x/api-dialoguemanager
- Dialogue Manager store/changelog v4.3.0:
  https://store.godotengine.org/asset/nathanhoad/dialogue-manager/
- Ink documentation (knots/choices/diverts/tags):
  https://github.com/inkle/ink/blob/0.7.2/Documentation/WritingWithInk.md
- Godot cutscene camera practice (Tween vs AnimationPlayer,
  separate cutscene camera): https://forum.godotengine.org/t/how-to-move-the-players-vision-in-a-fps-during-a-cutscene/101278

Reference games:
- Hades narrative systems (bark delivery, no gating cutscenes,
  reactive lines, volume): https://teemo.dev/game-design/hades/systems/narrative-theme-and-worldbuilding/
- Hades boss dialogue staging (portrait + live chamber):
  https://playcraft.space/gallery/hades/dialogue-megaera-first-furies/
- CrossCode Xeno Dialogues (proximity, chime-in):
  https://www.radicalfishgames.com/?p=3378
- CrossCode dialogue types/length guidance:
  https://www.radicalfishgames.com/?p=6542
- Death's Door economical dialogue/fixed iso:
  https://screenrant.com/deaths-door-game-review
- Octopath dialogue-box story, absent party:
  https://checkpointgaming.net/reviews/2018/07/octopath-traveler-review/
- Genshin skip demand / animation-gated advance (failure case):
  https://www.dexerto.com/genshin-impact/genshin-impact-players-demand-skip-button-for-tedious-dialogue-1707328/
- Genshin faster pacing/log, still no full skip (verify current):
  https://esports.gg/news/genshin-impact/dialogue-skip-system/
- Bastion reactive narration, never-interrupt constraint:
  https://www.supergiantgames.com/blog/in-depth-writing-bastion/

Internal: `BOUNDARIES.md`, `13` writing/quests, `42` interaction
(modes, fall-through, talk FSM, soft-locks), `50` iso contract
(zoom states, fixed rotation, staging), `47` ambient/companion,
`44` research method; project `scripts/dialogue.gd`,
`data/dialogue_ch1_main.json`,
`data/dialogue_sq_west_second_bowl.json` (read 2026-12-27).
