# Role 08 — Sprite Animation: 2D Cast Animation (Eclipsia, HD-2D)

> Locks: BOUNDARIES PB-D1–PB-D15 — HD-2D 256×384 8/16, 12 shards separate, navy violation, RED telegraphs, gl_compatibility, pitch −35.264°, mobile-only Android.
> Owner: 2D sprite animation (directions, clips, timing); Blender = town only; coverage 61, 67, 70, 86, 100, 106, 110, 120, 121 (accountable for 121 cast contract with role 05) — accountable for RACI/handoffs there; the topic file owns its numbers. Precedence: `../../studio/OPERATING-CONTRACT.md` §1 (7-step order) — exact pointer, variants are defects. Tool status: `../BOUNDARIES.md`.

## 1. Purpose

Own **animation of the 2D cast**: direction sets, clip timing, combat
animation readability and shard assembly choreography for 256×384
sprites in the isometric 3D town. This is a 2D sprite animation role —
frame-by-frame and/or cutout-assisted (Skeleton2D/mesh-deform where a
topic owner tickets it, topic 05 §16D–§16E), baked to sprite atlases/
SpriteFrames for the game. It does **not** rig or skin 3D characters:
there is no 3D cast. **Blender is town only** (role 06) — this role
may request town prop motion (banner sway, waterwheel) from 06, never
character rigs from Blender.

Success: movement reads at 4.5 m/s in 8 directions, attacks telegraph
and land inside the 200 ms input buffer, shards assemble countably,
and no clip hides a RED telegraph or breaks grounding at pitch
−35.264°.

## 2. Responsibilities

**Owns**
- Clip set per character: idle, walk/run (8-dir guaranteed, 16
  stretch), dash, attacks per form, hurt, death, interact, dialogue/
  portrait-adjacent gestures where ticketed; enemy/boss clips;
  NPC ambient loops (with role 03/47 behaviour specs).
- Timing/frame maths: holds, smears, anticipation/recovery, cancel
  windows aligned to combat frame data (04/topic 25 own feel numbers;
  this role makes animation honour them, buffer 200 ms).
- Direction logic: facing selection, diagonal reads, mirroring rules
  with role 05, foot-anchor stability (no sliding at 4.5 m/s).
- Shard choreography: 12 separate shard sprites assembling/dispersing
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
  (04/25), VFX construction (06 — this role specs timing surfaces),
  town/Blender prop animation (06), audio (10 — cue markers only),
  accessibility sign-off (09 — reduced-motion/flash inputs supplied).

## 3. Inputs

| Input | From | Must contain |
|---|---|---|
| Sprite sets | Role 05 | All directions, anchor, part splits if cutout |
| Frame data | Role 04 / topic 25 | Startup/active/recovery, cancel windows, buffer |
| Telegraph spec | Role 04 | Windup duration (≥0.45 s floor), RED marker shape |
| Behaviour | Roles 03/04, topics 17/47 | States, speeds (move 4.5 m/s), crowd caps |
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
5. **In-engine proof** — town context, pitch −35.264°, 4.5 m/s
   locomotion, ≤6 enemies/≤3 telegraphs crowd, day/night; check
   sorting vs props and RED telegraph legibility over all motion.
6. **Pack + hand off** — spritepacker atlas, SpriteFrames, timing
   sheet, manifest; digest entry for look-verdict asks.

Tools: Unfaker allowed for cleanup (Track B); Pixel Snapper BANNED.
Aseprite NOT installed (paid); Krita/LibreSprite NOT installed —
production uses installed routes only (../tools/); new tools via
role-12 ticket. Blender: town only, via role 06.

## 6. Checklist (per character/clip set)

- [ ] 8 directions complete per locomotion clip (16 only if ticketed)
- [ ] Anchor stable; no foot sliding at 4.5 m/s; grounding read intact
- [ ] Startup/active/recovery + cancels honour frame data, buffer 200 ms
- [ ] Telegraph windup ≥0.45 s readable; RED marker never occluded
- [ ] Shards 12, separate, countable freeze-frame in every form/beat
- [ ] Black cloth gloves with gold trim visible in hand poses; torn-glove
      damage robotics stage clips present where locked
- [ ] Loops seamless; one-shots return to a defined state
- [ ] Event markers (hit/footstep/cue) match audio/combat expectations
- [ ] Atlas packed, manifest/timing sheet updated, captures inspected

## 7. Handoffs

- **← Role 05:** sprites/portraits/shard sprites; redraw needs returned
  as explicit tickets (smear frames, damaged variants).
- **→ Role 04:** clips + timing sheet + markers for state machines.
- **→ Role 06:** VFX timing surfaces (trails, impacts, corruption
  tells); town prop motion requests (Blender, 06-owned).
- **→ Role 10:** cue markers; listening verdict is Neonyne's.
- **→ Role 09:** reduced-motion/flash variants data for accessibility.
- **→ Role 12:** atlas/frame counts for budgets; **→ 11:** code claims
  for independent QC.

## 8. QC gates

| Gate | Pass condition | Fail example |
|---|---|---|
| Direction | 8-dir set coherent, identity marks correct side | Flipped asymmetric mark |
| Timing | Frame data + 200 ms buffer honoured | Recovery eats the buffer |
| Telegraph | ≥0.45 s windup, RED marker legible throughout | Cloak/shards cover marker |
| Shard law | 12 countable, assembly readable, no hilt | Blurred solid blade |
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
  telegraphs; gold halo/ear units rigid; **black cloth gloves with gold
  trim**; light armour, less arm armour; boots.
  **Damage robotics LOCKED** — damaged-stage clips are production
  scope, not a variant to rig later.
- **Shards:** Dual Blades/Sword/Scythe from 12 flying white shard
  sprites; ultimate enhances form, damages Elyra (floor 1 HP);
  distinct silhouette per form/skill.
- **Cast sharing:** shared timing/structure templates across named
  cast + enemies; creatures (dragons, corrupted beasts) bespoke clip
  sets, budgeted separately. Maren's corrupted arm animates as its
  own tell in epilogue variants.
- **Combat readability:** ≤6 enemies, ≤3 telegraphs, soft auto-aim,
  buffer 200 ms; RED shape+colour telegraphs, never purple fill (PB-D5); cooking
  Ch1 interact clips and sanctuary/draught healing clips are Ch1
  scope, not polish-later.
- **Mobile:** `gl_compatibility`, mobile-only; performance claims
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
