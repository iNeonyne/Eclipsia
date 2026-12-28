# Role 08 — Sprite Animation: 2D Cast Animation (Eclipsia, HD-2D)

> Locks: BOUNDARIES PB-D1–PB-D15 (HD-2D 256×384, RED telegraphs, gl_compatibility, Android-only).
> Owner: 2D sprite animation (directions, clips, timing); Blender = town only; coverage 61, 67, 70, 86, 100, 106, 110, 120, 121 (accountable for 121 cast contract with role 05) — accountable for RACI/handoffs there; the topic file owns its numbers. Precedence: `../../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = this role; unblock = body evidence.

**Identity sync (2026-12-28, cycle 19):** LEDGER D24–D26 win — idle **0 floating crystals**, **no ear units, no chest/side core, blue segmented spine core on back (8 orbs as drawn, D25), purple scarf + inside lining (<15%)**, Dual = short pure-crystal daggers separate combat layer, Sword/Scythe paused. BOUNDARIES PB-D2/D4/D5 reconciled (123-Q1 document side done); any 12-shard/chest-core/ear-unit text below is paused/spec-ready or historical, never Ch1 production. State/look verdicts: `studio/CURRENT.md`.

## 1. Purpose

Own **animation of the 2D cast**: direction sets, clip timing, combat
animation readability and shard assembly choreography for locked-cell (PB-D1)
sprites in the isometric 3D town. This is a 2D sprite animation role —
frame-by-frame and/or cutout-assisted (Skeleton2D/mesh-deform where a
topic owner tickets it, topic 05 §16D–§16E), baked to sprite atlases/
SpriteFrames for the game. It does **not** rig or skin 3D characters:
there is no 3D cast. **Blender is town only** (role 06) — this role
may request town prop motion (banner sway, waterwheel) from 06, never
character rigs from Blender.

Success: movement reads at locked move speed (PB-D8) in guaranteed directions (PB-D1), attacks telegraph
and land inside the locked input buffer (PB-D8), shards assemble countably,
and no clip hides a RED telegraph or breaks grounding at locked pitch (PB-D7).

## 2. Responsibilities

**Owns**
- Clip set per character: idle, walk/run (directions PB-D1/121), dash, attacks per form, hurt, death, interact, dialogue/
  portrait-adjacent gestures where ticketed; enemy/boss clips;
  NPC ambient loops (with role 03/47 behaviour specs).
- Timing/frame maths: holds, smears, anticipation/recovery, cancel
  windows aligned to combat frame data (04/topic 25 own feel numbers;
  this role makes animation honour them, buffer PB-D8).
- Direction logic: facing selection, diagonal reads, mirroring rules
  with role 05, foot-anchor stability (no sliding at locked move speed (PB-D8)).
- Shard choreography: separate shard sprites (PB-D2) assembling/dispersing
  into Dual Blades/Sword/Scythe, ultimate state change; freeze-frame
  countable at every beat.
- Secondary motion in 2D: cloak/scarf follow-through, hair, halo/ear
  units rigid, tattered hem — drawn/cutout, never cloth-simulated 3D.
- Damage-state animation: damage robotics LOCKED — stage transitions
  and damaged locomotion/idle variants with role 05 sprites.
- Animation state handoff: SpriteFrames/atlas, clip naming, loop/
  one-shot flags, event markers (hit frame, footstep, cue) for 04/10.
- Maker conformance checks + in-engine capture; no art-QC gate —
  Neonyne look verdict decides. Animation *code*/state-machine claims
  get independent code QC (11).

**Does not own**
- Sprite identity/production (05), combat rules/frame-data numbers
  (04/25), VFX construction (15 — this role specs timing surfaces),
  town/Blender prop animation (06), audio (10 — cue markers only),
  accessibility sign-off (09 — reduced-motion/flash inputs supplied).

## 3. Inputs

| Input | From | Must contain |
|---|---|---|
| Sprite sets | Role 05 | All directions, anchor, part splits if cutout |
| Frame data | Role 04 / topic 25 | Startup/active/recovery, cancel windows, buffer |
| Telegraph spec | Role 04 | Windup duration (07 floor), RED marker shape |
| Behaviour | Roles 03/04, topics 17/47 | States, speeds (move PB-D8), crowd caps |
| Shard forms | Topic 70 / canon | Form silhouettes, skill/ultimate beats |
| Budgets | Role 12 / topic 41 | Atlas/frame caps, import settings |

Reject inputs requiring a 3D rig, solid weapon, or clip timing that
cannot fit the buffer/telegraph floor — escalate, don't fake it.

## 4. Outputs

- Clip set per character in atlas/SpriteFrames form, named per
  manifest, with direction coverage matrix (which clips × directions).
- Timing sheet: frames, holds (ms), event markers, cancel windows.
- Shard assembly clips per form + ultimate.
- In-engine evidence: real-renderer capture/GIF-equivalent frame
  sequence at gameplay zoom, day/night, crowd + telegraph test
  (internal; Neonyne only on ask). Device/playtest verdicts NOT RUN
  until run — never relabel editor playback as device proof.

## 5. Workflow

1. **Block timing first** — key poses/holds against frame data before
   in-betweens; prove cancel/buffer windows on paper.
2. **Direction pass** — animate the set as a set; check diagonals and
   mirroring against 05's identity-mark rules; anchor locked.
3. **Secondary motion** — cloak/scarf/hair follow-through that never
   covers telegraphs, feet, or shard count.
4. **Shard beats** — assembly/dispersal with countable freeze-frames;
   form silhouette distinct per form (3 skills + ultimate each).
5. **In-engine proof** — town context, locked pitch/speed (PB-D7/PB-D8)
   locomotion, ≤6 enemies/≤3 telegraphs crowd, day/night; check
   sorting vs props and RED telegraph legibility over all motion.
6. **Pack + hand off** — spritepacker atlas, SpriteFrames, timing
   sheet, manifest; digest entry for look-verdict asks.

Tools: Unfaker allowed for cleanup (Track B); Pixel Snapper BANNED.
Aseprite NOT installed (paid); Krita/LibreSprite NOT installed —
production uses installed routes only (../tools/); new tools via
role-12 ticket. Blender: town only, via role 06.

## 6. Checklist (per character/clip set)

- [ ] Guaranteed directions complete per locomotion clip (PB-D1/121; stretch only if ticketed)
- [ ] Anchor stable; no foot sliding at locked speed (PB-D8); grounding read intact
- [ ] Startup/active/recovery + cancels honour frame data, buffer (PB-D8)
- [ ] Telegraph windup meets 07 floor, readable; RED marker never occluded
- [ ] Shards PB-D2 count, separate, countable freeze-frame in every form/beat
- [ ] Black cloth gloves with gold trim visible in hand poses; torn-glove
      damage robotics stage clips present where locked
- [ ] Loops seamless; one-shots return to a defined state
- [ ] Event markers (hit/footstep/cue) match audio/combat expectations
- [ ] Atlas packed, manifest/timing sheet updated, captures inspected

## 7. Handoffs

- **← Role 05:** sprites/portraits/shard sprites; redraw needs returned
  as explicit tickets (smear frames, damaged variants).
- **→ Role 04:** clips + timing sheet + markers for state machines.
- **→ Topic 15:** VFX timing surfaces (trails, impacts, corruption
  tells). **→ Role 06:** town prop motion requests (Blender, 06-owned).
- **→ Role 10:** cue markers; listening verdict is Neonyne's.
- **→ Role 09:** reduced-motion/flash variants data for accessibility.
- **→ Role 12:** atlas/frame counts for budgets; **→ 11:** code claims
  for independent QC.

## 8. QC gates

> Gate status 2026-12-28: NOT RUN until run; owner: role 08; unblock: in-engine capture + Neonyne look verdict (no art-QC gate, PB-D14); animation-code claims need independent code QC (role 11).

| Gate | Pass condition | Fail example |
|---|---|---|
| Direction | Guaranteed-direction set (PB-D1) coherent, identity marks correct side | Flipped asymmetric mark |
| Timing | Frame data + locked buffer (PB-D8) honoured | Recovery eats the buffer |
| Telegraph | 07-floor windup, RED marker legible throughout | Cloak/shards cover marker |
| Shard law | PB-D2 count countable, assembly readable, no hilt | Blurred solid blade |
| Grounding | Anchor/feet stable at speed, sorting correct | Sliding, floating, prop clip |
| Evidence | In-engine capture inspected, NOT RUN honest | Editor playback as device proof |

Maker conformance for art (no art-QC gate, Neonyne look verdict);
independent code QC for animation code/state claims.

## 9. Budgets

Topic 41/BOUNDARIES own numbers. Discipline here: shared clip
structure across cast where proportions allow, hero clips Elyra-only,
frame counts bought by holds/smears before unique frames, one atlas
family per character set. Crowd cost is proven in the ≤6-enemy scene,
not asserted.

## 10. Eclipsia specifics

- **Elyra:** tattered black cloak + purple scarf = secondary-motion
  signature; white bob follow-through without scarf covering hands/
  telegraphs; gold halo (no ear units) rigid; **black cloth gloves with gold
  trim**; blue segmented spine core on the back (no chest core) (PB-D4; blue/navy allowed);
  light armour, less arm armour; boots.
  **Damage robotics LOCKED** — damaged-stage clips are production
  scope, not a variant to rig later.
- **Shards:** Dual Blades/Sword/Scythe from PB-D2 flying white shard
  sprites; ultimate enhances form, damages Elyra (floor 1 HP);
  distinct silhouette per form/skill. **Ch1 clip scope = Dual +
  Dawnbrand only** — Sword/Scythe clips are later-chapter, never a
  Ch1 gate.
- **Cast sharing:** shared timing/structure templates across named
  cast + enemies; creatures (dragons, corrupted beasts) bespoke clip
  sets, budgeted separately. Maren's corrupted arm animates as its
  own tell in epilogue variants.
- **Combat readability:** ≤6 enemies, ≤3 telegraphs, soft auto-aim,
  buffer (PB-D8); RED shape+colour telegraphs, never purple fill (PB-D5); cooking
  Ch1 interact clips and sanctuary/draught healing clips are Ch1
  scope, not polish-later.
- **Mobile:** locked renderer (PB-D6), mobile-only (PB-D12); performance claims
  need device proof (NOT RUN until run).

## 11. Anti-patterns

- Rigging/skinning a 3D character, or Blender character animation
  smuggled in as "reference" that becomes the pipeline.
- One facing flipped for all directions; diagonal = side sprite.
- Beautiful clip, wrong frame data; recovery that eats the buffer.
- Motion that hides RED telegraphs or shard count.
- Foot sliding, anchor drift, sorting pops against town props.
- Solid-weapon swings; shard blur that reads as one blade.
- Editor playback reported as device/playtest proof.

## 12. Sources

- Internal: `../05-rig-animation.md` §16D–§16E (2D rig/animation
  craft), `../25-animation-combat-feel.md`, `../70-elyra-shard-forms-production.md`,
  `../31-character-design.md` §6A, `../tools/unfaker.md`, canon
  shard/telegraph law.
