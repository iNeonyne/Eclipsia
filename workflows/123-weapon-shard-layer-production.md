# 123 — Weapon Layer Production (Short Dual Crystal Daggers; PB Shard Route Paused/Flagged)

> Locks: BOUNDARIES PB-D1–PB-D15 (HD-2D 256×384, RED telegraphs, gl_compatibility, Android-only).
> Owner: weapon layer production — short dual crystal daggers (no floating crystals), anchors, depth bands, atlas, validator needs; PB 12-shard machinery below is paused/spec-ready conflict-side material. Cast contract = 121 §5, identity = 31, VFX construction = 15. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = roles/04 + roles/08; unblock = body evidence.

**Identity sync (2026-12-28, cycle 19):** LEDGER D24–D26 win — idle **0 floating crystals**, **no ear units, no chest/side core, blue segmented spine core on back (8 orbs as drawn, D25), purple scarf + inside lining (<15%)**, Dual = short pure-crystal daggers separate combat layer, Sword/Scythe paused. BOUNDARIES PB-D2/D4/D5 reconciled (123-Q1 document side done); any 12-shard/chest-core/ear-unit text below is paused/spec-ready or historical, never Ch1 production. State/look verdicts: `studio/CURRENT.md`.

**Latest locks (2026-12-28, LEDGER D24–D28; BOUNDARIES PB-D1–PB-D15):** blue/navy allowed; Elyra — **no ear units, no chest/side core, blue segmented spine core back upper-back→waist (8 orbs as drawn), purple scarf + inside lining (<15%), gloves kept, 0 floating idle crystals, Dual short pure-crystal daggers separate combat layer, Sword/Scythe paused**; **512×768 master → 256×384 cell, masters never resident**; **D27 no hard RAM cap (~512 MiB sprite / ~1.5–2 GB game guides, 12 GB class first)**; **residency adoption EXECUTED cycle 18, audit FAIL/G6 NOT PASS** (CURRENT); **D28 no borders/open soft gating**; Elyra merged candidate validator PASS, look NOT RUN/not final. Gates below stay NOT RUN until evidence runs.

How the separate weapon layer is actually *made* under the latest
locks: **no floating crystals** (idle = 0 shown), **short dual crystal
daggers** on a separate combat layer, **gloves kept, no ear units, no
chest core, blue segmented spine core on the back only (upper-back→waist, 8 orbs as drawn), purple scarf + inside lining (<15%), normal palette (blue/navy allowed), 512×768 master →
256×384 cell, no borders, residency adoption = GO, fix cast art
authorized, Elyra direction approved** (gates still NOT RUN). The
extensive 12-shard anchor/assembly machinery retained below is the
PB-D2 side: **paused/spec-ready, flagged in the D24/D25 vs PB-D2/PB-D4
conflict (123-Q1), not Ch1 production and not settled** by recording
the latest locks. `121` §5 owns count/cell/layering law; this file
owns the production delta. Where a number below is new it is
`[Proposal]` until a gate in §14 runs.

## 0. Status gate — read before producing anything

The Playbooks this file builds on and the studio LEDGER currently
disagree, and producing from either side alone would bake the
wrong asset. Recorded here so no maker has to rediscover it:

- **Playbook side (70 / 121 §5 / 31 §6, PB-D2):** 12 white crystal
  shards on a separate 2D layer, assembling into Dual Blades /
  Sword / Scythe, orbiting in idle, hands guiding never gripping,
  blue segmented spine core on the back (no chest core) (PB-D4).
- **LEDGER side (studio/LEDGER.md D24–D26, cycle 14–15,
  2026-12-28, Neonyne):** crystal companion ditched/paused —
  **0 floating crystals in idle** (both sprite validators enforce
  idle-0); blue core is a **blue segmented spine core on the back only (upper-back→waist, 8 orbs as drawn)**,
  no chest core, no ear units (D25); purple scarf + inside lining (<15%), gloves kept; Dual weapon = short
  pure-crystal daggers with glowing white cracks on a separate
  combat-only layer, idle hidden (D26); **Sword/Scythe paused**,
  weapon-form shard assembly otherwise OPEN. LEDGER itself notes
  `workflows/` sync is owed to the Playbook loop.

Production rule until the integrator reconciles BOUNDARIES/70/121
with D24–D26 (123-Q1, §16):

1. **Producible now, Ch1 (latest lock):** a separate combat-only
   weapon layer for **short dual crystal daggers + Dawnbrand (S1)
   only** (§9), idle = no floating crystals, no baked weapon in the
   body sprite. The 12-assembled-shard (70/PB-D2) route is paused/
   spec-ready conflict-side material; whether BOUNDARIES/70/121/31
   documents are amended to match is the still-flagged 123-Q1
   reconciliation — recording the latest user locks here does not
   invent that document resolution. Anchor/depth/atlas/validator
   machinery in §3–§9 and §12 is reused for the dagger pair; §4's
   12-shard allocation tables are PB-route-specific and paused.
2. **Paused, spec-ready:** Sword and Scythe assembly, ultimate
   enhancement spacing, and any idle orbit. §4/§5 specify them so
   re-approval is a data authoring job, not a redesign — but no
   Sword/Scythe/orbit art is authored, integrated or claimed as
   Ch1 content while paused (DEFERRED gates, §14).
3. **Never producible:** weapons baked into the body cell, ear units,
   a chest core, purple beyond scarf + inside lining, skin hands (gloves
   kept), purple/blue-tinted dagger crystals, borders baked into
   master/cell/sheet, a bigger body cell to fit weapon reach (121 §1),
   or floating crystals in idle presented as conforming.
4. Existing candidates do not settle this: the baked per-action
   shard sheets under `game/assets/characters/elyra_ch1/shards/`
   (`elyra_*_shards.png`, one coplanar sheet per action) and the
   376-entry `elyra_shard_forms.json` are prototype/candidate
   material, non-conforming for idle under D24 and not the
   separate per-shard layer of §2. The per-crystal code prep
   (`game/scripts/hd2d/per_crystal_shard_layer.gd`,
   `shard_metadata.gd`) is likewise unendorsed final design
   pending the weapon decision; §5/§12 build on its schema
   because it is the only anchor data shape on disk, not because
   it has passed a look verdict (NOT RUN).

## 1. The gap this file owns

`70` (PB side) choreographs shard allocations but is paused/flagged;
`121` §5 locks no floating crystals + short dual crystal daggers,
separate combat layer, authored/mirrored anchors and behind→body→front
order, but does not say how a maker authors, names, packs or validates
that layer. Identity locks (no ear units, no chest core, short blue
spine core back only, purple scarf + inside lining (<15%), gloves kept, halo)
need a production route. `15` builds trails,
arcs and glow around daggers it does not produce. Nobody owned:
the dagger sheet itself, variant/identity mapping, the anchor
schema per direction × state, depth-band values and sorting
implementation, trail/emissive attachment per dagger, atlas
contents, or the validator checks that prove a handoff. That
production layer is this file. Ownership conflicts resolve per
BOUNDARIES: 70 wins on form/beat, 121 on cell/count/layer law,
31 on identity, 15 on VFX construction, 41 on import budgets,
52 on renderer cost; this file wins only on how the layer is
authored and handed over.

## 2. Layer model — short dual crystal daggers, separate combat layer, never baked (PB 12-shard model paused below)

Latest-lock route (121 §5): **short dual crystal daggers** as separate
combat-layer sprites (2 dagger draws + 1 batched trail draw, §7),
one shared atlas + one shared material, idle hidden / 0 floating
crystals. The PB-D2 model retained in the diagram/tables below —
12 separate shard nodes, worst case 12 draws — is **paused/spec-ready
conflict-side machinery (123-Q1 flagged, not settled)**, not the Ch1
production count. Budget pointer: BOUNDARIES PB-D15.

```text
Elyra (CharacterBody3D; 60 owns body/capsule)
├── BodySprite          # 256×384, 8-dir (121); DMG overlays + core on body layer
├── WeaponLayer         # Node3D sibling of body, NOT a body child
│   ├── Dagger_L/Dagger_R  # Ch1: 2 Sprite3D, own pivot/transform/depth band each
│   ├── Shard_00..11    # PAUSED PB route only: 12 Sprite3D (123-Q1)
│   ├── TrailRibbons    # 1 batched ribbon surface (15 builds, §7)
│   └── ArcPool         # pooled swing arcs (15 builds, §7)
├── HitboxComponent     # one per attack, never per shard (60/70)
└── HurtboxComponent
```

- Daggers (paused route: shards) are siblings of the body sprite under a director pivot
  at the feet origin, never children of the sprite: parenting
  would snap daggers to body frame changes and inherit sprite
  accidents (70 §13.1). Hand/facing anchors are *read* from the
  current body direction/frame (§5.4); there is no bone
  attachment for the HD-2D cast.
- Each dagger/shard is visual only: no collision, no per-dagger Area,
  no damage (70 §0.6). A shard visually touching an enemy
  outside the active window deals nothing; arc/hitbox agreement
  is 70 SH5.
- Opaque, alpha-scissor crystal bodies (70 §11.2, 121 §6):
  translucency over telegraphs is an occlusion and sorting
  failure. Blended material exists only on the separate
  glow/aura layer (§7).
- Visibility accounting: on the 70 route every shard is in
  exactly one named state and the 12 always sum (70 §4.2;
  hidden/despawned/inside-hilt are banned states). D24/D26
  idle-hidden contradicts that invariant for Ch1. Until 123-Q1
  reconciles it, Ch1 production treats out-of-combat as
  layer-hidden with all 12 (or both daggers) accounted in data
  and restored visibly on assemble — and records that as a
  D24/D26 deviation from 70 §4.2, never as silent compliance.
  A future "stowed" state, if Neonyne wants one, is authored
  into 70 first; makers do not invent it in anchor data.

## 3. The dagger sheet — drawings, variants, identity (PB shard sheet paused)

> **PB-side status:** 12-shard counts/tables in this section are paused/spec-ready conflict-side material (123-Q1 flagged, not settled). Ch1 production applies the same machinery to the **short dual crystal daggers** only, idle = **no floating crystals**.

### 3.1 Cell, pivot, drawing count

- Dagger cell **64×96** `[Proposal]` (paused shard cell: same) (121 §7/§8), pivot at shard centre
  (32, 48), long axis vertical in the drawing; runtime in-plane
  rotation (`rot_deg`, §5) orients the tip. Weapons/shards that
  exceed the body cell are separate sprites, never a bigger
  body cell (121 §1) — form reach comes from anchor spread,
  not from enlarging drawings.
- Identity classes are 70 §4.1: anchors A1–A2, mediums M1–M4,
  smalls S1–S6. Production drawings are **variants, not
  instances**: `[Proposal]` 3 silhouettes (A/M/S) × up to 2
  facet variants = **≤6 unique crystal drawings**, reused by
  the 12 instances via per-instance scale/rotation/depth/
  emissive. Twelve unique drawings are waste; one drawing for
  all 12 (the current prototype's uniform variant) flattens
  the A/M/S size read and is a candidate shortcut, not the
  production target. Scale bands per class are anchor data
  (§5), tuned so small shards stay ≥6 px long-axis on screen
  and inter-shard gaps ≥2 px in Ready (70 §7.1).
- Each variant ships as a pair: **albedo** (white crystal,
  dark facet plane + pale-gold edge so white reads on white
  marble, 70 §11.3; D26 dagger route: pure crystal, no gold)
  and **emissive mask** (same cell/pivot, edge/crack lines
  white on black) so §7 can drive glint/enhancement without
  repainting. Glow sprite (soft radial) is a third, shared
  drawing. No blue, purple or red pixels in any of the three
  (§8); crack glow on the D26 route is white, per D26.
- Alpha: clean points — cleanup contraction must not blunt
  tips (120 §6.4); semi-transparent share and padding follow
  121 §9 check 2 / 120 §8; transparent corners; ≥4 px padding
  design inside the 64×96 cell so rotation never clips a tip
  against the cell edge. Light direction identical across
  variants (top, slightly camera-side, 121 §2); mirroring a
  variant must not move its highlight — repaint or use the
  soft-light drawing, never flip-and-hope.
- Facet language is one family across the set (120 §6.4):
  flat painted value steps, no smooth glass/refraction
  (gl_compatibility cost + style, 70 §11.2), no per-shard
  unique materials or lights (15 §8.1).

### 3.2 Naming and manifest

File names are API for the validator and atlas (§10/§12):

```text
elyra_dagger_l.png  elyra_dagger_r.png        # Ch1 operative pair (+ _emissive each)
elyra_dagger_glow.png  elyra_dagger_manifest.json
# PAUSED PB route only:
elyra_shard_variant_a1.png        elyra_shard_variant_a1_emissive.png
elyra_shard_variant_a2.png        elyra_shard_variant_a2_emissive.png
elyra_shard_variant_m1.png  ...   elyra_shard_glow.png
elyra_shard_manifest.json         # instance map + anchor tables (§5)
```

`[Proposal]` The manifest, not the file count, is the count
contract: Ch1 it maps exactly the dual-dagger IDs `dagger_l dagger_r`
→ variant file, scale band, and carries the anchor tables.
(Paused PB route only: instance IDs `A1 A2 M1..M4 S1..S6` → variant)
file, class, scale band, and carries the anchor tables. This
matters because the current validator counts *files* matching
shard/crystal (`--expect-shards 12`, 121 §9 check 6): six
variant files + masks would false-FAIL a correct set, and
twelve copies of one drawing would false-PASS a lazy one.
§12 specifies the manifest-aware replacement; until it lands,
makers must not gate a Ch1 dual-dagger batch on `--expect-shards 12`
(121 §5/§9: that requirement is stale/PB-side); record the
validator caveat in the ticket instead.

## 4. Assembly production — Dual / Sword / Scythe

> **PB-side status:** 12-shard counts/tables in this section are paused/spec-ready conflict-side material (123-Q1 flagged, not settled). Ch1 production applies the same machinery to the **short dual crystal daggers** only, idle = **no floating crystals**.

Allocations, silhouettes, beats and timings are 70 §4.3/§6–§10;
this section is how a maker authors them as data. Summary
pointer only: Dual 6+6, Sword 10 blade + 2 counterweight,
Scythe 9 crescent + 3 inner counter-arc — always summing to
12, anchors at cluster bases, tips are small shards, no line
through the body, hands guide with a visible air gap and never
grip (70 §7.2; D26 held-dagger grip poses belong to the dagger
route only and must not leak into 12-shard body frames).

Authoring order per form `[Proposal]`:

1. **Ready key pose first**, per authored direction (§5.2), in
   screen space at locked pitch −35.264° and phone zoom:
   silhouette nameable greyscale, gaps per 70 §7.1, face/torso
   centre unoccluded, front sector respected. A form that only
   reads in editor zoom or front view is rejected here, cheap.
2. **Gather and Strike key poses** per basic-combo hit and per
   skill beat (70 §8/§9): slot positions at contact frame,
   class/side tags preserved so assignment (70 §4.4) is
   deterministic and side-preserving, never re-solved
   mid-flight. First-hit-from-orbit poses place the lead
   cluster by contact; the rest complete during active/recovery
   (70 §8) — anchor data must encode that partial arrival, not
   demand all 12 before contact.
3. **Transit paths** are director curves between key poses
   (curved, outward-bowing, stagger 12–25 ms, overshoot ≤4 cm —
   70 §6.2), not per-frame anchor tables. Makers author keys +
   curve/stagger parameters; baking every transit frame into
   the manifest bloats data and breaks interruption
   re-targeting (70 §6.2: re-target from current transforms,
   never snap to a transition start).
4. **Return/Disperse keys** end in Ready allocation or the
   out-of-combat state of §2 — a beat may never end with a
   shard unaccounted (70 §4.3).
5. **Dawnbrand (Ch1 S1)** is authored as a Dual skill beat set
   (gather → strike → return keys + arc/trail ids, §7) inside
   49/25 data; working-beat labels in 70 §9 are presentation
   shorthand, not canon names. S2/S3 beats are not authored
   for Ch1 (§9).

Switch/assemble/disperse/recall/ultimate timings, cancel
matrix and transformation beats: 70 §6/§10A, staged inside 25
frame data. This file adds no timings; anchor keys that cannot
be reached inside those windows are authoring defects.

## 5. Anchors per direction and state

> **PB-side status:** 12-shard counts/tables in this section are paused/spec-ready conflict-side material (123-Q1 flagged, not settled). Ch1 production applies the same machinery to the **short dual crystal daggers** only, idle = **no floating crystals**.

### 5.1 Schema

One anchor record per dagger (paused route: per shard instance) per key pose
`[Proposal, extends the on-disk v1/v2 shape in
shard_metadata.gd]`:

```json
{ "id": "dagger_l", "class": "dagger", "variant": "l",
  "x": 0.0, "y": 0.0, "rot_deg": 0.0, "scale": 1.0,
  "depth_band": "front", "alpha": 1.0, "emissive": 0.0,
  "mirror_of": null }
```

- `x, y`: cell px relative to the feet origin (128, 368) in
  the 256×384 body cell (121 §1/§5) — negative x = screen-left
  of the feet axis, y measured down from the origin line, so
  shoulder-height anchors carry large negative y. World
  placement maps cell px along the locked camera's screen-right
  axis and world up at 128 px/m (121 §1): right offset
  `x/128 m`, up offset `−y/128 m`, plus the depth-band offset
  (§6.1) along the camera normal. Anchor data authored in any
  other space (world metres, sprite-local, Blender front view)
  is converted at intake and the conversion recorded — mixed
  spaces in one manifest are a handoff FAIL.
- `rot_deg`: in-plane rotation, tip direction; `scale`:
  class band multiplier on the 64×96 drawing. `depth_band`:
  `behind | beside | front` (121 §5). `alpha`/`emissive`:
  per-dagger state values (hurt scatter, death fade, lock
  glint, ultimate edge — 70 §11.3 tiers), defaulting 1.0/0.0;
  sustained alpha <1 on crystal bodies needs a 70 beat that
  asks for it (death/field), never a style choice.
- `mirror_of`: provenance for derived directions (§5.2);
  authored records carry `null`. A derived record without
  provenance, or an authored record claiming derivation, fails
  §12 — mirror honesty is the shard-layer twin of 121 §2's
  identical-hash rule.
- Key poses are addressed `state/dir/frame` (e.g.
  `attack_dual/se/2`), matching the on-disk JSON key shape so
  existing tooling keeps parsing. Every key pose contains
  exactly **2 dagger records** (`dagger_l`, `dagger_r`) in Ch1;
  exactly 12 records (class counts 2A/4M/6S) only on the paused PB route.

### 5.2 Directions — authored, mirrored, stretch

Per 121 §5: anchor tables authored for `s se e ne`, authored
for `n` (shards mostly behind the silhouette), derived for
`sw w nw` by negating x about the feet origin (`x' = −x`, y
unchanged, left–right shard order reversed, depth class
unchanged). Production additions `[Proposal]`:

- Mirrored rotation negates too (`rot' = −rot`) and side tags
  swap L↔R; class and variant follow the instance, so A1's
  mirror is still A1 — identity is choreography, not screen
  side (70 §4.4 assignment then re-solves travel, not identity).
- Depth class flips only at `e/w` (121 §5): a shard authored
  `front` in `se` stays `front` in `sw`; the `e→ne→n`
  progression is where front shards move `beside→behind`, and
  that transition is authored, never interpolated through the
  body. Diagonal facings are the collapse case (70 §7.1) and
  get hero attention; `n` must still read as Elyra + form with
  shards behind hair/cloak, not as a second hair arc (70 §7.1).
- 16-dir stretch interpolates anchors between neighbouring
  8-dir tables (121 §5) only after the 8-dir set validates;
  partial 16 (some states 16, others 8) is forbidden (121 §2).
  Interpolation is linear in x/y/rot/scale with depth class
  taken from the nearer authored neighbour — a depth flip
  mid-interpolation pops a shard through the body plane.
- Turn behaviour: direction art quantises with hysteresis
  (121 §2); shard slots spring toward the new direction's
  targets in world space (70 §5.2) — anchors never teleport
  with the facing flip, and the manifest stores targets, not
  turn paths.

### 5.3 States — body clip × dagger state matrix (PB shard states paused)

Body states are 121 §3; Ch1 dagger states are below (paused PB shard states: 70 §4.2). The maker
authors the intersection, not two independent sets:

| Body state (121 §3) | Dagger layer (Ch1) | Anchor keys owed |
|---|---|---|
| idle / walk / run | Hidden, 0 floating (D24); 70 orbit paused (§0) | None Ch1; orbit keys DEFERRED |
| talk / interact | Hidden; Elyra reads without daggers (31 §6) | None |
| attack-light / attack-heavy (Dual) | Ready → Strike → Ready (§4) | Per hit, per authored dir |
| cast/form-swap | Ch1: Dawnbrand gather keys only; assemble/switch transit is paused PB route (70 §6) | Dawnbrand gather keys |
| hurt | Scatter/droop from current transforms; no snap | Hurt key per dir, alpha/emissive per 70 §5.2 |
| death/down (`s` only, 121 §3) | Both daggers dim/drop, accounted (paused route: scatter, all 12, 70 §5.2) | `s` keys only, matching body subset |
| dash (70 §5.2; not a 121 body row) | Tuck behind cloak line, trail streak | Tuck key per dir; dash-attack lead key |

Frame counts per direction follow the body clip (121 §3
`[Proposal]` counts); dagger keys register to body frames so
contact frame, lock glint and hitstop share one timeline
(70 §10.2). Loops (Ready idle micro-motion, 70 §7.3) are
parameterised bob/sway/precession in data, not extra key
frames. Damage stages DMG0–DMG4 add **no** dagger drawings:
droop/dim/wobble are anchor/emissive parameters (31 §6A.4,
121 §4), crystals stay white and countable at every stage,
and DMG4 pulse touches the core/seams, not dagger tint (§8).

### 5.4 Hand anchors

`[Proposal]` The manifest also carries, per authored
direction/state/frame, `hand_l` / `hand_r` cell-px positions
read from the body drawing (gloved hands, 31 §6). Anchor
authoring checks against them: dagger-to-gloved-hand registration
visible at phone zoom (verify in capture), no dagger slot inside the
body capsule or across the face/torso centre in idle/Ready (idle:
daggers hidden, 0 floating crystals). PB guide-never-grip shard
wording is paused conflict-side material. Hand anchors are read-only
references; body-frame changes re-issue them with the body
batch, and stale hand anchors after a body redraw are a
known defect class (§13).

## 6. Z-order and sorting — body, telegraphs, town

Layer order inside the character is 121 §5: **behind-body dagger →
body → front dagger → glow/aura** (PB behind/front-shard wording paused). Production implementation:

### 6.1 Depth bands, not render priority

- Bands are real geometry: each dagger node (paused: shard node) offsets along the
  camera normal from Elyra's body plane — starting values
  `[Proposal, matches on-disk prototype constants, verify in
  capture]` front +0.05 m, behind −0.05 m, beside 0 m with
  screen-x separation doing the read. Alpha-scissor depth test
  then occludes correctly against body, props and enemies.
- `sorting_offset` / render priority is a tie-break *inside* a
  band only. Using it to jump a dagger over a roof, a building
  or a telegraph is banned: town geometry occludes cast by
  real depth (121 §6), and a front dagger that renders through
  an unfaded roof or wall is a sorting defect, not a style.
- Cast sorting key vs props/NPCs/enemies is the feet-origin
  ground-axis projection (121 §6) — never sprite centre, head
  height, or highest dagger. A Scythe crescent (paused) or dagger
  reaching toward camera does not pull Elyra's sort
  key forward; only the depth band moves, within ±0.05 m.
- Band changes during a beat (strike crossing the body plane)
  happen at authored key frames with the dagger at screen-x
  clear of the torso silhouette, or during transit speed that
  masks the pop; a slow band flip across the face is a FAIL
  in capture review (§13).

### 6.2 Against telegraphs, shadow, text, HUD

Back-to-front contract (121 §6, 70 §12, 15 §2):

```text
town ground/floor → contact shadow blob → RED telegraph
(ground plane, exact edge) → behind-body dagger → body (+DMG
overlays, spine core back only) → front dagger → trails/arcs/sparks
(depth-test on) → glow/aura (blended, capped) → floating
combat text (106) → HUD
```

- Telegraphs draw after ground + shadow, before cast bodies,
  depth-tested against terrain only; dagger glow, trails and
  arcs never white-out or cover a telegraph edge, enemy
  wind-up or Elyra's body centre in the worst frame
  (ultimate/skill + 6 enemies + 3 telegraphs — 70 §12 fix
  order: arc opacity → trail length → spark count → spacing;
  never dim the telegraph).
- Elyra's layer never paints a filled ground shape: player
  areas are the discrete dual daggers, thin etched lines, air arcs, or
  aim indicators that die at commit (70 §12.1). The shard
  layer's ground presence is its contact-shadow contribution
  only; per-dagger shadow casting is an open decision (70-Q6
  on the paused route) — default off `[Proposal]` until capture
  proof, since moving weapon shadows spend telegraph attention.
- Roofs/interiors: roof fade is 43; when a roof fades, daggers
  inside render above floor, below remaining roof edge, with
  the body — the layer inherits the body's interior state,
  never its own fade schedule. Fog/sky layers (102/108) must
  not hide telegraphs behind dagger glow (121 §6).

## 7. Trails, arcs, emissive — layer attachment

> **PB-side status:** 12-shard counts/tables in this section are paused/spec-ready conflict-side material (123-Q1 flagged, not settled). Ch1 production applies the same machinery to the **short dual crystal daggers** only, idle = **no floating crystals**.

Construction and budgets are 15 §6/§11/§16; tiers are
70 §11.3. What production must attach correctly:

- **Trails:** one batched ribbon surface for both daggers (paused route: all 12 shards)
  (1 draw, 70 §13.4), history ring-buffered **per instance
  ID** so assignment changes never splice one dagger's trail
  onto another. Lifetime 0.12–0.25 s dagger streaks, ≤~0.35 s
  Scythe residue (15 §6.2, paused leg); taper + fade; white
  core → pale-gold edge; never brighter than the dagger head;
  width ≤ dagger length or the pair fuses into a ribbon weapon
  (70 §11.1). History clears on hide/show (§2), teleport,
  respawn, recall and form switch discontinuity — a trail line
  across the arena is a defect (15 §6.2). Particle trails are
  unavailable in gl_compatibility; custom ribbons only (15 §6).
- **Swing arcs:** authored arc meshes matching hitbox sweep,
  pooled ≤2 alive (70 §11.1), UV wipe per 15 §6.1. Arcs
  contain no crystal shapes (count law, 70 §9.2) and no
  filled ground disc. Dawnbrand's arc is a Ch1 deliverable;
  Sword/Scythe arcs are paused with their forms.
- **Emissive:** per-instance value (§5.1) driving the emissive
  mask through the shared material — per-dagger sprite/instance
  data, never per-dagger materials/lights (paused route: never
  12 materials or per-shard lights, 70 §11.2,
  15 §8.1). `[Verify]` the per-instance uniform route for
  `Sprite3D` in Blazium 0.9.149 before authoring values
  against it; if instance data is unavailable, the fallback is
  modulate/alpha per node, recorded as a deviation with its
  capture cost. Tiers E0–E4 and ceilings: 70 §11.3; glow
  construction (fake halo first, radius 1.25–1.5× crystal
  width, caps, post-glow only if device-measured): 15 §16.2.
  Readability must survive glow fully off (15 GL1).
- **Lock glint / contact flash** are emissive-mask peaks
  (E3, ≤120 ms) synced to the 70 §10.2 timeline, not extra
  drawings. Ultimate gold edge (E4) is mask-driven sustained
  edge, core stays E2 — paused with the ultimate (§9).

## 8. blue segmented spine core (back only, 8 orbs as drawn) vs dagger crystal — colour separation

Colour law pointer: BOUNDARIES PB-D4/PB-D5, 31 §6, 15 §16.4.
The production separation this layer must enforce:

- **Blue identity belongs to Elyra's short spine core (back only)
  and damage seams, never to dagger crystals; no chest core, no ear
  units.** (PB-D4 chest-core wording is the flagged conflict side,
  123-Q1 not settled.) Blue core pixels live on the **body layer**
  (back-view spine drawing + DMG seam overlays, 121 §4) and the
  dagger layer carries **zero blue-dominant pixels** — albedo,
  emissive mask, glow and trails included. A blue-tinted
  crystal, blue trail or blue lock glint is a colour-law FAIL,
  however pretty; blue/navy elsewhere in the scene is allowed
  (PB-D4) and is not this layer's business.
- **Crystals stay white** (white core, pale-gold edge on the
  70 route; pure white crystal + white crack glow on the D26
  dagger route), never purple at any damage stage, form,
  skill or ultimate (31 §6A.4). Purple is corruption + scarf/inside lining (<15%);
  red is danger/telegraphs/eyes/gems and the ruled
  ultimate-cost beat (70 §10.4 dark-red; the older purple-dark
  wording in 15 §8.1 is superseded by that ruling and must not
  be produced). Form identity is silhouette + rhythm + audio,
  never a form tint (70 §16).
- Separation is mechanical, not eyeball-only: body and dagger
  layers are separate files with separate colour checks (§12),
  so a core repaint cannot tint daggers and a dagger repaint
  cannot move the core. Capture check: back view (`n`) shows
  blue segmented spine core (back, 8 orbs as drawn) (back only; front views show no core) with the dual daggers
  behind the silhouette — if blue reads as part of the dagger
  pair, spacing/depth is wrong, not the palette.
- White-on-white: dark facet plane + gold/white edge + contact
  shadow carry separation on marble/sanctuary/snow (70 §11.3);
  night raises dagger emission only inside the value order
  telegraph edge > contact flash > dagger core > trails
  (70 §12.3). The blue core is small and never a glowing
  weak-point target (31 §6A.4); dagger emissive must not
  outrank it into invisibility or merge with it into one blob.

## 9. Chapter 1 scope — Dual + Dawnbrand only

Latest-lock Ch1 scope: **short dual crystal daggers +
Dawnbrand (S1) only, no floating crystals in idle**; Sword/Cinder Halo Ch2, Scythe/Umbral
Lance Ch4, ultimate/Eclipse Requiem Ch8; S2/S3 stay locked
throughout Ch1 (grant nodes unnamed, LEDGER D12). Staging a
form in a dev build never grants it early.

Ch1 production deliverable `[Proposal checklist]`:

- Dual-dagger sheet per §3 (PB shard sheet paused) (variants + emissive masks + glow),
  manifest with instance map (§3.2).
- Dual Ready + basic-combo Strike keys + Dawnbrand
  gather/strike/return keys, authored `s se e ne n`, derived
  `sw w nw` (§5.2); hurt scatter + death (`s`) + dash tuck
  keys (§5.3); hand anchors per key (§5.4).
- Depth bands + sorting proven in Briarford capture (§6),
  including roof-fade interior and worst-frame telegraph
  coexistence with Ch1 enemies.
- Trail ribbon + Dual/Dawnbrand arcs attached per §7;
  emissive tiers E0–E3 (E4 ultimate deferred).
- Atlas + import per §10; validator green per §12; evidence
  pack per §11. No Sword/Scythe/ultimate/orbit art, no S2/S3
  beats, no placeholder solid weapon at any stage (70 Q5).

Cut order if time squeezes: Dawnbrand presentation complexity
first (simpler allocation, same job), then Ready micro-motion
— never the count discipline, depth bands, or telegraph
coexistence. A Dual layer that exists only as a menu icon is
not "in"; say so in the digest (70 §15).

## 10. Sheet, atlas, residency

- Pack dagger variants + emissive masks + glow into **one dagger
  atlas** (PB shard atlas paused) with the installed `godot_universal_spritepacker`
  (`--sprite_padding 4 --disable_trimming`, 121 §7): 64×96
  cells at 72×104 pitch hold 532 per 2048² atlas, so the
  whole layer (≤6 variants ×2 + glow) is one small page —
  record actual pitch/occupancy in the manifest and recompute
  if the packer differs (121 §7). No rotation for dagger frames
  (pivot maths); trim only with recorded pivot offset.
- 4 px padding each side + 2 px alpha dilation (120 §5) so
  rotation/scale never bleeds a neighbouring variant's edge
  into a crystal. Mipmaps per 04/41 sampling decision; alpha
  coverage must not collapse at 50%/25% screen size (120 §8).
  pngquant never on cast/dagger sprites; oxipng lossless only
  for repo copies (121 §7). Import settings/budgets: 41.
- **Residency adoption = GO:** the dagger atlas is resident with Elyra
  under the adopted per-state-group residency model (measured proof
  still NOT RUN, WL7); PB shard-atlas wording below is paused-side.
  (combat can start anywhere); it is not streamed per state.
  This is the residency argument for the separate dagger-layer route over
  baked per-action sheets: one small page + anchor data vs a
  full 256×384 sheet per action. Actual bytes/VRAM recorded
  in the manifest against 41/113 budgets (cast residency
  ≤80 MiB budget / 64 target, 121 §7) — claimed from measurement,
  not from this paragraph.
- Overdraw (latest lock): 2 dagger scissor sprites + 1 trail + ≤2
  arcs + capped glow (121 §7 overdraw budget, 15 §11).
  Quality scaling cuts spark counts → trail points → arc
  residue → glow → render scale; never dagger count / idle-0 discipline,
  silhouette, telegraphs or hit-flash. Low tier = same read,
  plainer, glow-off capture is the proof (15 GL1).

## 11. Production workflow — intake to handoff

1. **Brief check:** route = short dual crystal daggers (PB 12-shard route paused/flagged), Ch1 scope
   (§9), direction set (8), state matrix (§5.3) confirmed
   against §0 status. A brief asking for orbit/Sword/Scythe
   art while paused is escalated, not executed.
2. **Greybox slots:** Ready/Strike keys authored as plain
   markers over body frames; greyscale phone-size silhouette
   + gap + occlusion check (70 §7.1) before any crystal
   drawing is finalised. Arrangement fixes are free here,
   expensive after the sheet.
3. **Sheet:** variants + masks + glow per §3, cleanup route
   120 (Track A default), colour separation per §8.
4. **Anchors:** manifest authored per §5, mirrored directions
   derived by script (never hand-copied), hand anchors read
   from the current body batch.
5. **In-engine assembly:** layer built per §2/§6 in Blazium,
   real-renderer captures: 8 directions × Ready/Strike,
   diagonal collapse cases, bright plaza + night, interior
   roof-fade, worst frame with telegraphs. Editor-zoom or
   beauty captures are not proof (70 §16).
6. **Validator + evidence:** §12 checks green or waivers
   recorded; capture set + manifest + atlas actuals in the
   ticket; gate rows claimed honestly PASS/FAIL/NOT RUN.
   Independent code QC for validator/director code; art look
   verdict is Neonyne's (PB-D14) — no independent art-QC gate.
7. **Handoff:** BOUNDARIES/ROUTER/index sync is the
   integrator's same-change duty (BOUNDARIES standing rule);
   this file landing alone is not "synced", and §0
   reconciliation (123-Q1) rides that sync.

## 12. Validator needs — `tools/studio/sprite_validator.py`

> **PB-side status:** 12-shard counts/tables in this section are paused/spec-ready conflict-side material (123-Q1 flagged, not settled). Ch1 production applies the same machinery to the **short dual crystal daggers** only, idle = **no floating crystals**.

Existing (121 §9): dagger tier cell 64×96 `[Proposal]`, white-family
dominant check, idle-crystal FAIL (D24); legacy `--expect-shards 12`
file count is stale/PB-side and must not gate Ch1 (121 §5). Needed before this layer can gate a handoff
`[Proposal]`; implementation is code — independent QC, maker
never self-QCs (PB-D14), known-bad fixtures for every check:

1. **Manifest count, not file count:** parse
   the dagger manifest; exactly **2 daggers**, IDs
   `dagger_l dagger_r` unique, each variant + emissive file
   exists, idle keys absent/0 floating crystals. (Paused PB
   route only: exactly 12 instances `A1 A2 M1..M4 S1..S6`,
   class counts 2/4/6.) `--expect-shards` file counting
   retires for manifest batches (§3.2) and never gates Ch1.
2. **Anchor completeness:** every declared `state/dir/frame`
   key has 2 dagger records with all §5.1 fields (paused route: 12); direction set
   complete per §5.3 matrix (death `s`-only subset honoured,
   talk/interact owed no keys); missing key = FAIL, extra
   undeclared key = WARN.
3. **Mirror provenance:** derived dirs (`sw w nw`) carry
   `mirror_of` and satisfy `x' = −x`, `rot' = −rot`, order
   reversed, depth unchanged within tolerance; authored dirs
   carry `mirror_of: null`. Hand-copied "mirrors" that drift
   from the derivation FAIL.
4. **Geometry sanity:** no anchor inside body capsule/face
   box in Ready keys; min pairwise dagger-centre distance
   WARN below the countability floor (on-disk prototype warns
   at 8 cell px — adopt or replace with capture evidence);
   anchor-to-hand gap inside the §5.4 band WARN outside;
   scale inside class band; depth_band in the closed set.
5. **Colour separation (§8):** dagger albedo/mask/glow files:
   blue-dominant and purple-dominant pixel share FAIL above a
   near-zero cap `[Proposal: >0.5% of opaque px]`, red share
   FAIL likewise outside ruled beats; white-family dominant
   stays. Body-layer blue core must not false-FAIL (PB-D4;
   121 §9 check 4 status) — checks are per-layer by manifest
   role, never by filename guess.
6. **Sheet/atlas:** variant cell exact 64×96, pivot-centre
   alpha bbox, padding/tip rules (§3.1), identical-hash
   variants FAIL (copy, not variant), atlas manifest pitch/
   occupancy/bytes recorded and matching the packed page.
7. **Idle-0 stays:** idle dagger/crystal layer files and idle
   manifest keys FAIL while D24 stands (existing check);
   combat keys (`attack_dual`, Dawnbrand) are not idle and
   must not false-FAIL. If 123-Q1 restores orbit, this check
   flips by decision record, not by maker edit.

Until 1–6 land, handoff evidence is validator output for what
exists + scripted manifest checks in the ticket + capture
review; nobody cites the validator as dagger-layer-aware beyond
its actual checks (twin of 121 §9 check 5 honesty rule).

## 13. Failure modes

| Failure | Detection / fix order |
|---|---|
| Solid weapon read | Freeze-frame count → widen gaps → narrow trails → cut arc opacity/glow (70 §14) |
| Baked sheet shipped as "layer" | One coplanar sheet per action = non-conforming (§0/§2); per-dagger nodes or it is not this layer |
| Idle crystals reappear | Validator idle-0 FAIL (D24); remove from idle, keep combat keys |
| Blue/purple crystal tint | §12 check 5; repaint variant, never recolour core to match |
| Dagger covers face/telegraph edge | Worst-frame capture → spacing/depth band → trail/arc cuts; never dim telegraph (70 §12) |
| Depth pop through body/roof | Band flip authored at clear screen-x (§6.1); sorting_offset abuse removed |
| Mirror drift / wrong hand side | §12 check 3; re-derive by script, check hand anchors |
| Stale hand anchors after body redraw | Re-issue §5.4 anchors with body batch; gap check WARNs |
| Trail spliced across daggers / arena line | Per-ID history (§7); clear on hide/teleport/switch |
| Both daggers flash together | Shared uniform instead of per-instance data (§7) |
| Count lies (echo/wave crystals) | Freeze count = exactly dual daggers in combat, 0 floating in idle; cut echo shapes |
| Atlas bleed at rotation | Padding/dilation (§10); repack, check pitch record |
| Sword/Scythe/orbit art authored while paused | §0 status gate; escalate brief, DEFERRED gates stay DEFERRED |

## 14. Gates — all NOT RUN
**Gates (2026-12-28): NOT RUN;** owner = roles/04 + roles/08;
checker = independent code QC (PB-D14, art = Neonyne look
verdict); unblock = named evidence here. BLOCKED/DEFERRED tags
per BOUNDARIES tie-break rule 8; a mixed gate keeps its Ch1 leg
NOT RUN and tags only the future leg.

| Gate | Criterion | Status |
|---|---|---|
| WL1 Sheet | ≤6 variants + masks + glow, 64×96, centre pivot, clean tips, §8 colour separation, validator §12 checks 5–6 green | NOT RUN |
| WL2 Count/identity | Freeze-frames (Ready, mid-assemble, Dawnbrand strike, hurt, death): short dual crystal daggers countable in combat, 0 floating crystals in idle (PB 12-crystal count is paused/flagged, 123-Q1), manifest instance map matches capture | NOT RUN (123-Q1 document reconciliation flagged, not settled) |
| WL3 Anchors | 8-dir Dual/Dawnbrand keys complete, mirror derivation + hand-gap checks (§12.2–12.4) green, diagonal facings nameable greyscale at phone zoom, face/torso unoccluded | NOT RUN |
| WL4 Sorting | Briarford capture: behind/body/front order, prop/building occlusion, roof-fade interior, enemy/NPC sort by feet key; no sorting_offset jumps | NOT RUN |
| WL5 Telegraph coexistence | Worst Ch1 frame (Dawnbrand + enemies + ≤3 RED telegraphs): no edge/wind-up/body-centre covered; value order holds; glow-off read survives | NOT RUN |
| WL6 Trails/emissive | Per-ID trails clear on hide/teleport/switch; lock glint/contact sync on data timeline; per-instance emissive proven (no all-flash) | NOT RUN |
| WL7 Atlas/residency | One dagger atlas, pitch/occupancy/bytes in manifest, residency (adoption GO) measured inside 41/113 budgets; draw count = 2 daggers + 1 trail in combat capture, 0 floating crystals in idle capture | NOT RUN |
| WL8 Validator | §12 checks 1–7 implemented with known-bad fixtures, independently code-QC'd; idle-0 and combat-key behaviour both proven | NOT RUN |
| WL9 Sword/Scythe/ultimate/orbit | Assembly keys + captures per §4/§5 for paused forms | DEFERRED (D24/D26 pause; Ch2/Ch4/Ch8 canon) |
| WL10 Device | On-device worst-fight frame time + thermal with layer live (08 method); first-assemble no hitch (prewarmed pools/shaders) | NOT RUN |

## 15. Checklist (copy into the ticket)

- [ ] Route + Ch1 scope confirmed against §0 (Dual + Dawnbrand
      only; idle 0; Sword/Scythe/orbit paused)
- [ ] Sheet: variants/masks/glow 64×96, centre pivot, clean
      tips, white-family dagger crystal, zero blue/purple/red in dagger layer, no borders (§3/§8)
- [ ] Manifest: dual daggers mapped (PB 12-instance map only if that paused route is ever unpaused), anchor keys complete per
      §5.3 matrix, mirrors derived + provenance recorded
- [ ] Silhouette nameable greyscale, phone zoom, locked pitch,
      diagonal facings; gaps + hand gap hold; face unoccluded
- [ ] Depth bands real geometry; sorting vs body/telegraphs/
      town/roofs proven in capture; no priority jumps (§6)
- [ ] Trails per-ID, clear on hide/teleport; arcs crystal-free,
      edge = hitbox edge; emissive per-instance, tiers held
- [ ] Atlas one page, pitch/bytes recorded; residency measured
- [ ] Validator output attached (actual checks only, §12);
      gate rows PASS/FAIL/NOT RUN honest; look verdict routed
      to Neonyne, code QC independent

## 16. Open decisions

> Namespace: local decisions are **123-Q<n>**; **PB-D<n>** =
> BOUNDARIES locks; bare **D<n>** = studio LEDGER queue.

| # | Decision | Owner / needed by |
|---|---|---|
| 123-Q1 | Reconcile PB-D2/70/121/31 (12-shard assembly, idle orbit, chest core, guide-never-grip) with LEDGER D24–D26 (idle 0, spine core, Dual crystal daggers, Sword/Scythe paused): latest user locks are recorded in the header (dual daggers, no floating crystals, spine back only) — do BOUNDARIES/70/121/31 amend to match, or does the LEDGER entry supersede per-topic? Flagged, not settled; no resolution invented here. | Coordinator/integrator + Neonyne weapon decision; before WL2 and any sheet final |
| 123-Q2 | Out-of-combat accounting if 12-shard route stands: hidden (D24) vs orbit (70) vs authored stowed state in 70 | Neonyne via 123-Q1 |
| 123-Q3 | Per-instance emissive route in Blazium 0.9.149 (`Sprite3D` instance data vs modulate fallback, §7) | roles/08 + capture; before emissive values authored |
| 123-Q4 | Depth-band offsets (±0.05 m start) and per-shard shadow on/off (70-Q6) | 24/15 + WL4 capture |
| 123-Q5 | Variant count (≤6 start) and class scale bands vs countability floor | Maker + Neonyne look verdict, WL1/WL3 |

## 17. Sources

Internal only; no external research claimed. `70` PB shard forms
(paused/flagged conflict side), `121` §5–§9 (dagger layering, sorting, atlas, validator),
`31` §6/§6A (identity/damage, subject to flagged conflict), `15`
§2/§6/§8/§16 (telegraphs, trails/arcs, glow), `120` §6.4
(dual-dagger cleanup), BOUNDARIES PB-D1–PB-D15 + header spec,
studio LEDGER D12/D24/D25/D26 (status gate §0), on-disk
prototype schema `game/scripts/hd2d/shard_metadata.gd` +
`per_crystal_shard_layer.gd` (candidate code, §0.4).
