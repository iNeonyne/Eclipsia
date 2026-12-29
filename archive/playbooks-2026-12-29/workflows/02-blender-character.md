# 02 — Sprite-Cast Production: Detailed 2D Cast for the 3D Iso Town (Eclipsia)

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: 02 — sprite-cast production. Blender town/props stay 03/12; look/identity 31; pixel craft 04; rig/animation 05. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = this file; unblock = body evidence.

**Identity sync (2026-12-28, cycle 19):** LEDGER D24–D28 win — idle **0 floating crystals**, **no ear units, no chest/side core, blue segmented spine core on back (8 orbs as drawn, D25), purple scarf + inside lining (<15%)**, Dual = short pure-crystal daggers separate combat layer, Sword/Scythe paused. BOUNDARIES PB-D2/D4/D5 reconciled (123-Q1 document side done); any 12-shard/chest-core/ear-unit text below is paused/spec-ready or historical, never Ch1 production. **No hard RAM cap (D27):** ~512 MiB resident-sprite / ~1.5–2 GB game are guides, 12 GB class first, leave headroom, over = WARN debt. **D28 checked:** sprite production restates no region-gating rule; cast/NPC placement never gates access (06/21 own soft gating). State/look verdicts: `studio/CURRENT.md`.

## Purpose

Produce Elyra, NPCs and enemies as **detailed 2D sprites** that read inside
the isometric 3D town (ortho ~9 m, pitch −35.264°/yaw 45°, 128 px/m).
There is no 3D cast: no character meshes, no skinning, no tri budgets for
people. Blender is used only for town/props (03/12/69) and, optionally, as a
proportion/blockout reference that is then redrawn as sprites — never shipped
as a character.

This file owns the production route (how); contract/spec (canvas/directions/layers/palette) is owned by `121-hd2d-sprite-cast-contract.md` and wins on conflict. Layer stack,
palette law, per-direction drawing order, variant economy, cleanup/atlas
pipeline with installed tools, and the conformance checks a maker runs before
the user's look verdict. Identity/look decisions belong to 31/30; this file
executes them repeatably.

## Locks applied in this body

- **Canvas:** Elyra/NPC gameplay sprite **256×384**; **8 directions
  guaranteed, 16 stretch**. Enemies use the same canvas family unless 61
  records a deliberate exception.
- **Dual crystal daggers = separate combat-only layer (D26); idle 0
  floating crystals (D24).** One node/sprite per dagger, own origin,
  never merged into the body sheet. Sword/Scythe + 12-shard assembly
  paused/spec-ready (70; 123 production, 05 body gesture + sync).
- **Black cloth gloves with gold trim, KEPT.** Gloves intact at full health;
  **damage tears/cracks gloves, revealing robotics, LOCKED** — the damaged state is a separate
  layer/variant showing robotic internals, swapped by damage state, not a
  permanent mechanical look.
- **Colour law:** white = sanctuary/Elyra; purple = corruption + Elyra's
  scarf/lining only; red = danger, RED telegraphs, Elyra's eyes/gems only;
  blue = Elyra's blue segmented spine core on back (no chest core); blue/navy allowed elsewhere too (PB-D4), never as a reserved-meaning substitute.
  Dark UI/world cloth is purple-black (`#14101C` family, chosen token).
  Heraldic cloth is #14101C purple-black field + small red cross only (chosen heraldry, single spec, 30 §4.1).
- **Residency (D27):** no hard RAM cap — ~512 MiB resident-sprite /
  ~1.5–2 GB game guides, 12 GB class first, masters (512×768) never
  ship resident; over-guide = WARN debt to record, not an identity or
  production failure by itself (121/124 own the numbers).
- **Portraits are 2D** (67 owns portrait art; 16 owns dialogue layout).
- **Renderer:** `gl_compatibility`; sprites are alpha-scissor in the opaque
  pass for exact depth vs town (01 §11–§12 owns presentation/sorting).
- **QC:** independent code QC for scripts/pipeline; **no art-QC gate** —
  the user's look verdict decides art. Maker conformance checks below are
  not a substitute verdict.

## Tools (installed truth)

Tool status truth = BOUNDARIES Tool Status (single source; do not
restate the installed list here). This file uses: Unfaker, Python+Pillow,
ImageMagick, `~/workspace/tools/bin/godot_universal_spritepacker`, Blazium capture.

- **Drawing/cleanup:** generated or hand-authored source art cleaned with
  **Unfaker** (fake-pixel cleanup; **Pixel Snapper is BANNED — mention only
  as banned, never run it**) + Python/Pillow scripts (palette quantize,
  selout, layer compositing, contact sheets) + ImageMagick (trim, montage,
  compare).
- **Atlas/pack:** `~/workspace/tools/bin/godot_universal_spritepacker`; lossless PNG, oxipng/pngquant
  only where palette/alpha checks still pass.
- **Preview/proof:** Blazium real-renderer capture at gameplay zoom in the
  town scene (01 §11), phone aspects. No mock/PIL composite as visual proof.
- **NOT installed** (BOUNDARIES list): never claim them; routes below use
  only the installed set. A missing free tool is a tools ticket, not a
  reason to invent a command.

## Canvas and direction contract

| Item | Contract |
|---|---|
| Canvas | 256×384 per direction frame, transparent background |
| Directions | 8 guaranteed (N, NE, E, SE, S, SW, W, NW); 16 stretch adds the interleaved headings only after 8-dir passes look verdict |
| Origin | Feet centre, same pixel row in every direction/frame; origin recorded in the manifest, not eyeballed per export |
| Ground contact | Feet row + blob shadow anchor identical across cast family; H-ratio vs doors/stalls judged by 04 EF6 |
| Scale | One `pixel_size` family for the cast (01 §11); a taller NPC is drawn taller inside the canvas, never scaled by node |
| Naming | `char_<name>_<dir>_<state>_<frame>.png`; Dual daggers on their own combat-only layer/sheet (idle hidden, 0 floating crystals, D24/D26) |
| Atlas | One atlas per character family where practical; padding ≥4 px, edge dilation for mip bleed (04) |

Direction economy: draw S, SE, E, NE, N as authored directions; mirror
SE→SW, E→W, NE→NW **only** where asymmetry survives mirroring. Elyra is
asymmetric (scarf, cloak tear, hair parting; no ear units): mirrored Elyra
directions are candidates, not assumed — each mirrored direction is checked
against the identity sheet (31) and redrawn if the asymmetry reads wrong.
NPCs with symmetric kits may mirror freely; named NPCs follow the Elyra rule.

16-direction stretch: interleaved headings are new drawings, not rotations
of the 8. Sector hysteresis + lean/cloak lag hide direction pops (05 §16D).
Do not start 16 until the 8-dir set is in-engine and user-approved.

## Layer stack (per direction)

Author and keep these layers separate in source; flatten only at export,
and never flatten Dual daggers or damage state into the body:

1. **Body/outfit** — light-armour fighting outfit (less arm armour) with blue segmented spine core on the back (no chest core), boots
   (mechanical boots are fine), cloak base.
2. **Cloak/scarf** — tattered black cloak, purple lining/scarf (purple's
   only friendly use). Separate layer so 05 can lag/swap it per direction.
3. **Head/hair** — short white bob, red eyes/gems, no ear units.
4. **Halo** — thin gold halo, own layer/sprite, follows head anchor (01).
5. **Black cloth gloves with gold trim** — readable gloved fingers at 256×384.
6. **Damage robotics** — robotic internals revealed when damaged (LOCKED),
   swapped in by damage state; authored per direction, not a tint.
7. **Dual daggers** — short pure-crystal blades, separate combat-only layer/sheet, own origins, idle hidden (0 floating crystals, D24/D26; Sword/Scythe paused).
8. **Effects masks** (optional) — material-ID/height passes for sprite
   lighting (04 SL1–SL8), derived by Pillow scripts, never hand-waved.

Silhouette first: at ortho ~9 m on a phone, bob + halo + cloak triangle +
scarf tail + halo must identify Elyra with colour removed. Detail
(embroidery, gem facets, cloak tears) is spent inside that silhouette;
if a detail disappears at gameplay zoom it is texture noise — cut it or
enlarge it into a shape.

## Palette and value rules

- Palette per character is a named ramp set (04 owns density/ramps):
  24–40 colours including outline as a starting proposal, recorded as
  palette JSON + swatch PNG. Off-palette colours from generation/cleanup
  are quantized back by script, then hand-checked — dither only where
  deliberate.
- Shadows hue-shift toward plum/violet, never to pure black and never to
  a cool-dark family. Cloak black is lifted purple-black so folds survive
  phone screens and night lighting.
- Reserved colours are not decoration: no white scenery masses (white =
  sanctuary/Elyra), no purple town decoration (purple = corruption +
  scarf), no red awnings/dresses (red = danger/eyes/gems), no corruption
  in Briarford plaza.
- Selout (selective outline) against town edges per 04: outline value is
  chosen against the ground/wall the character stands on, not one global
  black outline.

## Production route (per character)

1. **Brief from registry:** identity sheet + kit from 31, role/composition
   from 61 (enemies) or 47 (NPC behaviour), states needed from 05/07.
   No brief = no drawing.
2. **Silhouette pass:** 8 direction silhouettes at final canvas size,
   checked shrunk to phone width in a town capture frame. Fix proportions
   here; detail cannot rescue a wrong silhouette.
3. **Value pass:** 3–4 value bands per material; Elyra must pop on plaza
   stone, grass, interior floor and night street (capture each).
4. **Colour pass:** palette ramps only; reserved-colour audit by script
   (count white/purple/red pixels outside allowed layers).
5. **Layer split:** body/cloak-scarf/head/halo/hands/damage/daggers as
   above; check each layer alone and composited.
6. **Direction completion:** authored directions first, mirrors checked
   against asymmetry, interleaved 16 only as stretch.
7. **Cleanup:** Unfaker for fake-pixel sources; Pillow quantize/selout;
   ImageMagick trim/compare. Pixel Snapper banned at every step.
8. **Atlas + manifest:** godot_universal_spritepacker atlas, manifest row per frame
   (name, direction, state, origin, layer set, source, licence if any).
9. **In-engine proof:** Blazium capture in town at gameplay zoom, day +
   night, behind-roof occlusion case (01/43), combat telegraph overlap.
   Internal capture always; send to user only when asked.
10. **Verdict:** user look verdict decides art. Maker reports conformance
    (canvas/directions/layers/palette) + capture evidence, honestly:
    PASS / FAIL / NOT RUN per gate below.

NPC/enemy economy: one cast family, shared canvas/origin/palette discipline.
Variants change silhouette accent, hair, kit colours inside the law, and
props — never canvas, origin, or reserved-colour meaning. A new body plan
is a 31/61 decision, not a production shortcut. Counted Chapter 1 cast
bill lives with 31/61; this file prices a unit: one 8-dir character =
5 authored directions + checked mirrors + layer split + atlas + capture set.

## Damage and state variants

- Damage robotics layer per direction, revealed by damage state (LOCKED);
  the transition must read at gameplay zoom (intact gloves → torn gloves → exposed internals),
  not as a recolour.
- Hurt/death/respawn states are 05 animation states using these layers;
  death/respawn colour language stays white/sanctuary (15).
- Corruption stages on enemies (61/73): purple grows on the body; the
  telegraph marker stays RED (15 §2). Never recolour the marker purple
  to match a corrupted enemy.

## Conformance checks (maker, before verdict)

- [ ] Canvas 256×384, feet origin identical, 8 directions present
      (16 only if stretch approved), naming per contract.
- [ ] Dual daggers separate combat layer, countable in combat capture, 0 crystals in idle capture, own origins.
- [ ] Black cloth gloves with gold trim + blue segmented spine core on the back (no chest core) visible; damage robotics layer present and swappable.
- [ ] Reserved-colour audit clean (script counts attached).
- [ ] Palette JSON + swatch kept with source layers (commit/push of art/source assets only with Neonyne asset approval); atlas padding
      and dilation checked; lossless export.
- [ ] In-engine captures: plaza day/night, interior, occlusion, combat
      with RED telegraphs; phone aspects.
- [ ] No banned tool used (Pixel Snapper); cleanup route recorded
      (Unfaker/Pillow/ImageMagick) with script + seed where applicable.

## Gates — PASS / FAIL / NOT RUN
> Gate status 2026-12-28: NOT RUN until run; owner: 02 (this file); unblock: named evidence in this section (independent code QC; art = Neonyne look verdict).

> Gate owner: 02 (sprite-cast production). NOT RUN = not a pass; unblock = run the named proof, record evidence. Code QC is independent (maker never self-QCs); no art-QC gate — user look verdict decides art.

| Gate | Measure | Evidence | Status |
|---|---|---|---|
| G02-1 Canvas/directions | 256×384, 8 dirs, origin row constant (script) | Manifest + audit output | NOT RUN |
| G02-2 Shard layer | 12 separate shard sprites, countable, own origins | Atlas + town capture | NOT RUN |
| G02-3 Hands/damage | Black cloth gloves with gold trim; torn-glove robotics layer swaps by damage state | Layer sheet + capture | NOT RUN |
| G02-4 Colour law | Reserved-colour audit zero violations | Script report | NOT RUN |
| G02-5 Town read | Silhouette/value read at ortho ~9 m, day+night, phone width | Real-renderer captures | NOT RUN |
| G02-6 Look verdict | User approves look | User verdict recorded | NOT RUN |

Duplicate/unmeasurable gates from the superseded 3D route (tri budgets,
topology/weight gates for Elyra) are removed, not carried as NOT RUN noise.

## Pitfalls

- **Painting Dual daggers into the body sheet** — breaks sorting and the
  idle-hidden state (0 floating crystals). Separate combat layer, always.
- **Mechanical hand shells / uncovered hands** — superseded identity. Black
  cloth gloves with gold trim; robotics only as damage reveal through glove tears.
- **Mirroring asymmetric Elyra without checking** — scarf/cloak asymmetry flips (no ear units) and identity breaks.
- **Detail at canvas zoom that dies at town zoom** — judge at ortho ~9 m
  on phone width, not at 400% in an editor.
- **Off-palette generation colours shipped raw** — quantize + audit.
- **Claiming uninstalled tools** (Krita/LibreSprite/Material Maker) as the
  route — installed route above only.
- **Art self-verdict** — maker conformance ≠ look approval.

## Historical appendix — superseded 3D-Elyra craft (short, do not execute for cast)

Kept only so old tickets are intelligible: Elyra was once modelled in
Blender (box/sculpt-retopo routes, 8–12k tri budgets, UV/bake, rig/weights,
GLB export). That route is **superseded for the cast** by the HD-2D lock.
Transferable craft that survives: silhouette-first proportion checks,
value-band discipline, palette ramps, and judging at gameplay camera
instead of close-up. Blender remains current for the isometric 3D
town/props/buildings (03/12/69), where modelling/topology/UV/export craft
in 12 governs. Do not reopen a 3D Elyra/NPC without a recorded user decision
reversing the HD-2D lock in BOUNDARIES.

## Sources

- Ownership/locks: `workflows/BOUNDARIES.md`; presentation/sorting
  `01-godot-3d-isometric.md` §11–§12; pixel craft/cohesion
  `04-pixel-textures-3d.md`; rig/animation `05-rig-animation.md` §16D–§16E;
  identity `31-character-design.md`; Dual daggers `70-elyra-shard-forms-production.md` + 123;
  portraits `67-dialogue-portraits-expression-art.md`.
- Historical 3D-character sources from the superseded route are in git
  history for this file; they no longer govern cast production.
