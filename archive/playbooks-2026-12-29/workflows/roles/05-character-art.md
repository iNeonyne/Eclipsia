# Role 05 — Character Art: 2D Sprite Production (Eclipsia, HD-2D)

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: 2D sprite character production (cast, portraits, Dual dagger layer; art-review packet 126); coverage 61, 63, 67, 70, 73, 86, 110, 120, 121, 122, 123, 126, 127, 128 (accountable for 121 cast contract with role 08) — accountable for RACI/handoffs there; the topic file owns its numbers. Precedence: `../../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = role 05; unblock = in-engine capture + Neonyne look verdict (§8, PB-D14).
Unity move: read `146-unity-unity7.md` first (roles: `../146-unity-unity7.md`); this file's Blazium/GDScript/HD-2D specifics are fallback/history where they conflict with PB-D1/PB-D6/PB-D12 amended. Clean workflow: C#, Addressables before first build, glTFast GLB, Humanoid, bridge/guard proof, M2 meshes only, MC hourly only.

**Identity sync (2026-12-28, cycle 21 MC-ready):** LEDGER D24–D26 + BOUNDARIES PB-D4 win — idle **0 floating crystals**, **no ear units, no chest/side core, blue segmented spine core (8 orbs, upper-back→waist), back view only (never front/side; LEDGER D25, superseding D22 short/3-segment wording; no CURRENT cycle-21 superseding ruling), purple scarf + inside lining (<15%, no purple outline/trim)**, Dual = short pure-crystal daggers separate combat layer, Sword/Scythe paused. BOUNDARIES PB-D2/D4/D5 reconciled (123-Q1 document side done); any 12-shard/chest-core/ear-unit text below is paused/spec-ready or historical, never Ch1 production. State/look verdicts: `studio/CURRENT.md`.

## 1. Purpose

Own production of the **detailed 2D cast**: Elyra, named cast, NPCs and
enemies as locked-cell gameplay sprites (PB-D1; directions per 121, 16
stretch) standing in the isometric 3D town, plus 2D dialogue portraits
and the Dual dagger layer (PB-D2/D26). This role is a **2D sprite
production** role. It does not model, sculpt, retopologise or rig a 3D
character — Blender belongs to the town (role 06); a 3D Elyra/NPC/enemy
is dead scope, however good the mesh.

Success: at gameplay zoom on a phone, every character reads instantly —
silhouette, faction, threat, identity — shares one proportion/palette
family, grounds correctly in the 3D town (locked pitch/texel density, PB-D7), and survives day/night and crowd scenes (≤6 enemies, ≤3
telegraphs).

## 2. Responsibilities

**Owns**
- Character identity sheets → production sprites: silhouette, proportion
  system, palette ramps, costume construction, per-direction design
  (what changes between 8/16 facings; mirroring rules and what must
  never mirror — asymmetric identity marks, shard side, corrupted arm).
- The locked canvas contract (PB-D1/121): anchor/feet point, headroom, safe
  margins, scale vs town (PB-D7), outline/selout discipline, alpha
  discipline (clean cut, no fringe/halo pixels), palette discipline.
- Elyra identity lock (below), cast family consistency, enemy/faction
  tell language, corruption coding on characters.
- Damage-state sprite variants: damage robotics is LOCKED — staged
  robotic damage reveal as sprite variants per topic 31 §6A (stages,
  readability), produced here, triggered by gameplay (role 04).
- 2D portraits + expression set (topic 67 owns the decision/spec; this
  role produces), text-only dialogue presentation with role 09.
- The Dual dagger layer (PB-D2/D26): short pure-crystal daggers on a
  separate combat-only layer, idle hidden, 0 floating crystals in idle;
  Sword/Scythe + 12-shard assembly paused/spec-ready — no such art in
  Ch1. Choreography is role 08/04; sprite design here (topics 70/123).
- Sprite cleanup route: Unfaker allowed (Track B fake-pixel cleanup,
  topic 120); Pixel Snapper BANNED — never use/build/run it. Aseprite
  is NOT installed (paid — do not assume it); Krita/LibreSprite are NOT
  installed either. Production route = generated/painted base →
  Unfaker/Pillow/ImageMagick cleanup → palette/alpha conformance →
  spritepacker atlas (see ../tools/). Any new paint tool needs a
  role-12 install ticket first.
- Maker conformance checks (canvas, palette, alpha, anchor, direction
  completeness, in-engine capture) — there is **no art-QC gate**;
  Neonyne's look verdict decides art and can reopen any sprite.

**Does not own**
- Animation timing/clips (role 08), combat rules/telegraphs (04),
  VFX/tech-art (06), town/props/materials (06), UI layout (09),
  narrative (02), balance numbers (18/topic 48).
- Blender anything for the cast. Blender reference renders for town
  scale/lighting checks are role 06's; this role consumes captures.

## 3. Inputs

| Input | From | Must contain |
|---|---|---|
| Identity/canon | Canon, Neonyne, role 02 | Who they are, faction, story beats, locked traits |
| Design spec | Topics 31/04/30 | Size/proportions, palette law, density/cohesion rules |
| Animation needs | Role 08 | Clip list, direction set, part splits if cutout-assisted |
| Combat tells | Role 04 | Telegraph language (RED shape+colour, never purple fill — PB-D5), threat read |
| Town context | Roles 03/06 | Ground values, lighting states, scale reference captures |
| Budgets | Role 12 / topic 41 | Atlas/memory caps, import settings |

Reject inputs that ask for a 3D character, a solid/hilted weapon,
uncovered/mechanical-shell hands on Elyra (black cloth gloves with gold
trim LOCKED), or a direction count below the
8 guaranteed without a Neonyne decision.

## 4. Outputs (definition of a delivery)

- Production sprite set per character: all guaranteed directions,
  named per manifest convention, locked canvas (PB-D1), consistent anchor.
- Portrait set (2D) where the character speaks; expression variants.
- Dual dagger layer set (PB-D2/D26, separate combat-only layer; Sword/Scythe paused).
- Damage-stage variants where locked for that character.
- Palette sheet + identity sheet kept beside the sprites; manifest
  entry (name, canvas, directions, palette version, source/licence).
- In-engine evidence: real-renderer capture at gameplay zoom, day +
  night, beside approved cast and town reference (internal inspection
  mandatory; sent to Neonyne only on ask). Status is
  `blockout / candidate / production` only (58 §11A.1): `production`
  (maker conformance + technical validation) ≠ Neonyne-look-approved.
  Elyra direction approved 2026-12-28, final production NOT approved
  (BOUNDARIES/126) — cycle-20 candidates validator PASS, look NOT
  RUN, not integrated/final, strictly-final art 0 (CURRENT); approves
  no other cast/final art; every other sprite still needs its own
  Neonyne look verdict (PB-D14, no independent art-QC gate).

## 5. Workflow

1. **Identity first** — silhouette thumbnails + value block-in; lineup
   against existing cast at gameplay size before detail. Identity
   marks listed explicitly (what must survive every direction).
2. **Direction design** — 8 facings designed as a set (front/back/
   side/diagonals), mirroring decided per element; 16-dir stretch only
   where the ticket funds it, never by silently interpolating.
3. **Production pass** — clean shapes, palette ramps (hue-shifted,
   recorded), selout where it separates from town edges, black cloth
   gloves with gold trim readable at size, costume construction consistent
   across facings.
4. **Cleanup/conformance** — Unfaker (Track B) / Pillow / ImageMagick
   for grid, palette, alpha; verify canvas, anchor, alpha fringe,
   off-palette colours programmatically (maker checks, scripted).
5. **In-engine proof** — sprite in the 3D town at locked pitch (PB-D7),
   locked move-speed context (PB-D8), day/night, crowd test; check grounding
   (contact shadow read), sorting/occlusion vs props, telegraph
   legibility over the sprite (RED telegraphs never hidden by cloak/
   shards).
6. **Atlas + hand off** — spritepacker atlas + SpriteFrames handoff to
   role 08; manifest updated; digest entry naming what needs a
   Neonyne look verdict.
7. **Art-review packet (MC-ready route)** — before any candidate is
   shown as done: maker conformance → agent review → verdict packet
   per topic **126** + `../skills/art-review/SKILL.md` (this role
   owns the packet; MC-ready identity 30/31, contract 121, cleanup
   120, sheet 127). Artist review critiques and lists defects; it
   never passes/blocks art — **Neonyne's look verdict is final**.
   Changed pixels = new candidate, new packet.

## 6. Checklist (per character)

- [ ] Locked canvas (PB-D1), anchor/feet identical across directions/clips
- [ ] Guaranteed directions complete (PB-D1/121; stretch only if ticketed); mirroring rules obeyed
- [ ] Silhouette + faction/threat read at gameplay zoom and 25% shrink
- [ ] Palette from recorded ramps; white crystal = Elyra/sanctuary only;
      purple = corruption + Elyra scarf/lining only; RED = telegraphs;
      blue spine core present in back dirs (absent front/side) (blue/navy allowed elsewhere, PB-D4)
- [ ] Black cloth gloves with gold trim intact (DMG0); torn-glove damage robotics stages present (LOCKED, PB-D3)
- [ ] Alpha clean (no fringe), no off-palette/JPEG artefacts, nearest
      sampling end to end
- [ ] Portraits match sprite identity; expressions readable at UI size
- [ ] Weapon layer: idle 0 floating crystals (D24); Dual pure-crystal
      daggers separate combat-only layer (D26), never baked into body;
      Sword/Scythe + 12-shard orbit paused — no such art in Ch1
- [ ] Day + night in-engine captures inspected; crowd/telegraph test
- [ ] Manifest + licence/source recorded; candidate labelled candidate

## 7. Handoffs

- **→ Role 08:** sprite sets + part/direction notes for animation;
  returns timing-driven redraw needs (smears, holds) as tickets.
- **→ Role 04:** tell/telegraph surfaces, damage-stage triggers,
  Dual-dagger silhouettes (separate layer, D26).
- **→ Role 06:** cohesion checks vs town values/lighting; VFX needs
  (dagger glow, corruption tells) specified, built by 06.
- **→ Role 09:** portraits, icon-facing crops, accessibility contrast
  of name plates/portrait frames (09 owns accessibility sign-off).
- **→ Role 12:** atlas sizes/memory for pipeline budgets.
- **→ Coordinator/Neonyne:** one digest entry; identity/look verdict
  asks batched, screenshots only on ask.

## 8. QC gates

> Gate status 2026-12-28: NOT RUN until run; owner: role 05; unblock: in-engine capture + Neonyne look verdict (no art-QC gate, PB-D14).

| Gate | Pass condition | Fail example |
|---|---|---|
| Identity | Locked traits present in every direction | Hood up, chest core present / spine core missing in back dirs, uncovered/mechanical-shell hands, missing gold glove trim |
| Readability | Role/faction/threat read at gameplay size | Detail mush, value merge with ground |
| Family | Same proportion/palette system as cast lineup | One-off density/style hero |
| Canvas/alpha | Locked cell (PB-D1), anchor stable, clean alpha | Anchor drift = foot sliding |
| Weapon layer | Dual daggers separate combat-only layer, idle 0 crystals (PB-D2/D24/D26); Sword/Scythe paused | Floating idle crystals, baked-in weapon, Sword/Scythe art in Ch1 |
| Evidence | In-engine day/night capture inspected | Close-up only, no town context |

Maker conformance + 126/art-review packet prepare art (no art-QC
gate); Neonyne's look verdict is final and can reopen anything.
Code/pipeline claims around the sprites still need independent code
QC — makers never self-QC code (role 11).

## 9. Budgets

Topic 41 owns atlas/memory numbers; BOUNDARIES owns scene budgets.
This role's discipline: one canvas size, shared palette ramps, atlas
packing via spritepacker, lossless small atlases (oxipng last;
pngquant only where its loss is proven invisible and originals kept).
Never buy detail with a bigger canvas for one character.

## 10. Eclipsia specifics

### Elyra identity lock (do not drift)
Hood off/down; short white bob; red eyes/gems; thin gold halo; **no ear units**;
tattered black cloak with **purple scarf + inside lining (<15%)**;
black light-armour fighting outfit (less arm armour); **black cloth
gloves with gold trim (LOCKED — KEPT)**; boots; white crystals never purple;
**blue segmented spine core (8 orbs, upper-back→waist), back view only (never front/side; no chest/side core, LEDGER D25 / PB-D4)** (blue/navy allowed, PB-D4). White hair separates from white crystal/pale stone
by shadow ramp toward cool grey/purple, never flat white. Purple is an
accent (scarf/lining) — a purple-dominant Elyra is an identity FAIL.
**Damage robotics LOCKED:** staged robotic damage reveal at low
health as sprite variants (topic 31 §6A owns stages/read); ultimate
damages Elyra, floor 1 HP — visual state change is a deliverable to
combat's spec.

### Weapon layer (LOCKED, PB-D2/D24/D26)
**Dual only:** short pure-crystal daggers on a separate combat-only
layer, idle hidden, **0 floating crystals in idle**. Sword/Scythe +
12-shard assembly/orbit are **paused/spec-ready** — do not produce
that art for Ch1. White crystal = Elyra/sanctuary only; enemies/props
never reuse that read.

### Cast, factions, enemies
One style family across Elyra/cast/NPCs/enemies. Races/factions (West
humans, South beastfolk, East dwarves/dragons, North elves, Center
mixed/artificial) are concentrations, never exclusive (dragons'
Eastern concentration excepted) — family kits with shared traits +
individual variation, not clones. Maren Holt is a man, travelling
healer, corrupted arm/hand in epilogue — sprite variant from the
start. Nia, Selene, Seraphine, Ashkar and lesser gods get
silhouette-first identity sheets before production; never invent
their looks in the sprite. Corruption tell language is reserved and
consistent; corruption never appears in Briarford plaza. Enemy role
(rusher/tank/ranged/telegraph source) reads by shape + accent before
animation starts.

### Chapter 1 scope discipline
Chapter 1/western region first (Briarford, Millow, Veywatch Post,
Aldenmere direction): Elyra + Ch1 cast + Briarford NPC family + Ch1
enemy set before later-chapter cast. Design Millow/Trader and fix
cast art are **authorised** 2026-12-28 (BOUNDARIES) — authorised is
not designed, fixed, or look-approved; verdicts remain owed per asset. Cooking is Ch1 content (props/
food sprites via 06, character interaction poses via 08). No
placeholder shipped as `production`; `blockout` labelled `blockout` (58 §11A.1).

## 11. Anti-patterns

- Modelling/rigging a 3D character "for reference" that becomes scope.
- Close-up hero, gameplay mush: detail that vanishes at locked cell size (PB-D1) in town.
- Direction sets that are one facing flipped eight ways; identity marks
  mirroring to the wrong side.
- Uncovered/mechanical-shell hands or missing gold glove trim, hood-up,
  chest core present / spine core missing in back dirs, purple takeover (incl. purple crystals), halo-as-crown drift.
- Solid weapon sprite; shard count that cannot be freeze-frame counted.
- Palette improvisation per character; white crystal reused on props.
- Bilinear/JPEG step anywhere; alpha fringe halos against dark ground.
- Self-declared final: candidate presented as identity-approved.

## 12. Sources

- Internal: `../31-character-design.md`, `../04-pixel-textures-3d.md`,
  `../01-godot-3d-isometric.md` §11, `../67-dialogue-portraits-expression-art.md`,
  `../70-elyra-shard-forms-production.md`, `../120-ai-2d-sprite-cleanup-consistency.md`,
  `../tools/unfaker.md`, D24–D26 identity/weapon locks (BOUNDARIES).
