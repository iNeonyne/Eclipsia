# 122 — Portrait & Dialogue Expression Production

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: portrait/expression production pipeline — making, layering, atlas/sheet, naming/manifest, dialogue runtime states, lip/eye/blink policy. 67 owns portrait decision + expression counts; 31 look/identity, 16 layout/accessibility implementation, 64 scene craft, 121 sprite cast. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 122 maker; unblock = body evidence.

**MC-ready sync (2026-12-28, cycle 21; aligns 120/121):** **adult** Elyra, white bob, crimson eyes, full thin gold halo (interior transparent, damages over the story); **no ear units, no chest/side core; blue segmented spine core (8 orbs, upper-back→waist), back view only** (never front/side — LEDGER D25 locked refs, superseding D22 short/3-segment wording; no CURRENT cycle-21 superseding ruling); **purple scarf + inside lining only (<15%, no purple outlines/trim); black dress minimal gold, bare upper arms where cropped, black gloves with gold trim**; idle **0 floating crystals**, short dual crystal daggers separate combat layer, Sword/Scythe paused; **android-flat expressions early, softening later**; normal palette, blue allowed; 512×768 sprite master in 256×384 cell, 8-dir guaranteed (121; portrait cell proof-locked §2.3). Any 12-shard/chest-core/ear-unit text below is paused/spec-ready or historical, never Ch1 production. State/look verdicts: `studio/CURRENT.md` (cycle 20: portrait candidates validator PASS, look/integration NOT RUN, not final).

**Latest locks (2026-12-28, LEDGER D24–D28; BOUNDARIES PB-D1–PB-D15):** blue/navy allowed; Elyra — **no ear units, no chest/side core, blue segmented spine core (8 orbs, upper-back→waist) back view only, purple scarf + inside lining only (<15%, no purple outlines/trim), black dress minimal gold, bare upper arms, gloves kept, 0 floating idle crystals, Dual short pure-crystal daggers separate combat layer, Sword/Scythe paused**; **512×768 master → 256×384 cell, masters never resident**; **D27 no hard RAM cap (~512 MiB sprite / ~1.5–2 GB game guides, 12 GB class first)**; **residency adoption EXECUTED cycle 18; cycle-20 audit 15/15 hard PASS, duplicate fixed, static WARN vs ~512 MiB guide, G6 still NOT PASS** (CURRENT); **D28 no borders/open soft gating**; Elyra cycle-20 8-dir/portrait/weapon candidates validator PASS, look/integration NOT RUN, not final. **Pixel Snapper banned (PB-D13); Unfaker allowed.** Gates below stay NOT RUN until evidence runs.

**100% done candidate packet (126 §7.3; all three legs, no exceptions):** an Elyra/MC asset or set is a **100% done candidate packet — shown to Neonyne only then — only when (1) validator PASS on the exact files, (2) artist review PASS (production axis; maker conformance + artist critique, no standing artist FAIL / uncleared LOCK defect — PB-D14, no independent art-QC gate), and (3) integrated in-engine in the real scene/dialogue (not an evidence folder, contact sheet or offline composite).** Any missing leg = <100% candidate, not shown as a verdict ask; report which leg is missing (PASS/FAIL/NOT RUN per leg). **100% done ≠ final/approved: final = user (Neonyne) verdict PASS on that shown integrated packet.** Validator PASS alone, artist PASS alone, integration alone, or an earlier direction approval never equals 100% or final. Cycle-20 Elyra candidates are validator-PASS candidates, look/integration NOT RUN, not final (`studio/CURRENT.md`).

67 decided *that* portraits exist and *how many* expressions each
class gets; this file owns *how a set is produced, packed, wired
into dialogue, and proven* without drift, count creep, or a second
art family. Where this file and 67 disagree on decision/counts,
67 wins and this file is the defect. Where they disagree on
production mechanics, this file wins and 67 §7 is corrected by the
coordinator. Portraits are **detailed 2D, never 3D-render**
(PB-D10): no portrait is rendered, traced, or repainted from a 3D
model, a live `SubViewport`, or a gameplay sprite upscale.

## 0. Ownership boundary (read first)

| Question | Owner | This file |
|---|---|---|
| Portraits exist? 2D vs 3D? Expression vocabulary + counts per class? | 67 (§0, §4, §5) | Consumes; never re-decides, never re-tables |
| What does the character look like? Elyra identity/protection, DMG stages? | 31 (§6, §6A) | Applies at bust crop; flags drift, never redesigns |
| Box geometry, type size, touch, text scale, accessibility floor? | 16 (+ role 09, PB-D11) | States portrait-side requirements only (§9) |
| Which expression a line carries, silence/reaction beats? | 64 authors, 13 owns words/IDs | Defines the tag interface + fallback (§8) |
| Gameplay sprite cell/directions/damage overlays/daggers? | 121 | Portrait is a separate asset family; shares identity, not cell (512×768 master → 256×384 gameplay cell) |
| Cleanup of AI/concept-derived 2D art? | 120 | Portrait sources pass through it (§3.2) |
| **Making, layering, exporting, packing, naming, manifest, runtime swap, blink policy, production QC evidence** | **122 (this file)** | — |

Summary of 67 inputs this pipeline consumes (pointer, not a second
table): closed vocabulary `neutral warm hurt determined afraid sad
angry unique unique-2`; hero 8 / companion-major 7 / chapter-named
5 / boss-god 5–6 / functional 2 / crowd+narrator 0; neutral is the
default; expression ≠ outfit/state; still faces swapped on line
change. Full rationale and counts: 67 §5. Any production ticket
that needs a face outside that vocabulary stops and goes back to
67 as a decision with cost recorded — it is never solved by
quietly drawing one more frame.

## 1. Identity invariants at bust crop

A portrait is the closest the player ever gets to a character, so
identity law binds harder here than on the 256×384 sprite (121),
where faces are Read-3 accents (31 §4.2). The bust must be the
same person as the sprite, drawn at portrait detail — not a
prettier stranger, not the sprite enlarged.

- **Elyra, every expression, every state:** **adult** woman (never child/chibi proportions), short white bob mass,
  both eyes present and uncovered with **crimson ring irises readable
  at portrait close-up** (ring structure, crimson — not magenta, not
  a flat red dot), thin gold halo at its story stage **H0–H4**
  (H0 full early → cracks as she becomes more human → broken/absent
  at the end; story-permanent, never heal/rest-repaired, LEDGER
  D17), **halo interior transparent** (alpha 0 inside the ring,
  never a filled disc), **no ear units, no chest core, purple scarf
  + inside lining only (<15%, no purple outlines/trim)**, **black dress with minimal gold, bare upper arms**
  where the crop reaches them.
- **Style — android-flat early, softens human later:** early Elyra
  portraits read **android-flat** (flat modelling, subtle seams,
  ring irises, restrained affect); as she becomes more human the
  portrait rendering **softens toward human** (warmer modelling,
  fuller expression range) in step with the halo arc. Do not soften
  the early set into a fully human adult, and do not keep the late set
  doll-flat; arc-stage sets are versioned by stage, each needing
  its own verdict. **Normal palette**, blue/navy allowed; purple
  only scarf + inside lining; **no borders** — no border/frame/plate
  baked into or drawn around the portrait. Exact softening look is
  Neonyne's verdict; gates NOT RUN.
- **True layers:** base / expression / halo H0–H4 / scarf-costume /
  state overlay are independently editable layers (§3.3/§5.1);
  toggling or replacing one (e.g. advancing halo stage) never
  requires repainting the others, and registration anchors
  (eye line/chin/shoulder, §2) do not drift between layers,
  expressions or arc stages (cycle-21 MC checks).
- **Gloves kept:** if hands/forearms enter the crop, they are **black
  cloth gloves with gold trim** — never skin hands, never
  bare metal at DMG0. Glove damage progresses only via the DMG
  overlay layer (§5.3): torn cloth, gold joints showing through,
  gold-trim scraps remaining. A crop that excludes hands is legal
  (67 §11 proof decides crop); a crop that includes hands and
  omits gloves is an identity defect.
- **Blue core:** **no chest core** in any portrait. Elyra's **blue segmented
  spine core (8 orbs, upper-back→waist) is on the back only**, so a front/three-quarter bust
  shows no core at the sternum; only a genuine back view (not a dialogue
  bust) may show it. Blue/navy elsewhere is allowed colour (normal
  palette), not a violation; the spine core is Elyra-only.
- **Crystals/daggers:** **no floating crystals** in portraits or idle.
  The **short dual crystal daggers** are a separate combat layer in the
  world (121 §5, 123) and are **not baked into the bust**; no crystal/
  dagger edge as a motif prop crowding the expression read.
- **Protection rule (31 §6):** no other character combines white
  bob + purple inside lining + red eyes; no NPC/enemy wears Elyra's halo
  shape or spine core as costume; saturated purple outside corruption/
  Elyra's scarf + inside lining is nobody else's. Check at parade (§3.6), not
  per-file.
- **Damage identity floor:** at every DMG stage ≥80% of Elyra's
  face stays intact, eyes never dim/flicker/close from damage,
  inside lining stays intact, halo damage is story-stage only
  (never HP/heal-driven), no ear units/chest core appear at any stage (31 §6A). Portrait damage
  is cheek/neck/shoulder/hair-muss overlay only (§5.3).

## 2. Template, crop, and frame cell

One template for the whole cast (67 §6.1); per-character templates
are how a cast becomes a collage.

1. **Crop:** head + shoulders (+ motif-prop edge for non-Elyra speakers; Elyra crop carries no dagger/crystal prop, §1), three-quarter
   facing toward screen centre/text, one facing per character.
   Engine-flip for the opposite side only where logged asymmetry
   (lining side, corrupted arm, DMG side) survives the
   flip; otherwise author the second facing and count it.
2. **Anchors, fixed in template pixels:** eye line, chin, shoulder
   line, head-height band per class (hero/major marginally larger
   than chapter-named/functional), safe-crop margin on all sides.
   Expressions move brows/eyes/mouth/head-tilt within ±few px of
   these anchors — skull, hair mass, and costume do not redraw.
3. **Frame cell [Verify at proof]:** 67 §7.1 proposes 128×128
   source displayed at ~192–300 px (non-integer scale, shimmer
   risk) or authoring 256×256. Production rule: Elyra layered master
   is the **512×768 master** (gameplay cell 256×384; portrait export
   cell still proof-locked below, not assumed to be the gameplay cell);
   shipped cell (128 or 256) is locked once, for all characters (**MC blocker: portrait master/cell is not yet proof-locked — 512×768 is the gameplay sprite master, not a portrait-master lock; do not author the full set until PD1 locks it**),
   by the §11 proof capture at real phone dialogue size — never
   mixed per character, never decided from a monitor zoom.
   Memory consequence is priced in §6.2 before the lock.
4. **Alpha / no borders:** controlled soft edge (Track A detailed 2D, 120 §8 — binary alpha is Track B only);
   transparent background, no baked scene, sunset wash, vignette, or
   per-character glow. **No borders:** no frame/plate/border baked into
   or drawn around the bust for any speaker.
5. **Light + ramp:** one key direction matching world logic, one
   shading-ramp step count (3–5 values, hue-shifted shadows),
   colours sampled from the character's 31 cast-matrix slot and
   30 colour law, **normal palette** (blue/navy allowed; purple scarf + inside lining (<15%) for Elyra); android-flat rendering softened per §1. Skin/hair ramps are shared across the cast with
   per-character hue, never invented per portrait.

## 3. Expression production pipeline

Installed tools only (truth: BOUNDARIES Tool Status): Python +
Pillow, ImageMagick, Unfaker (Track B fake-pixel cleanup only),
`godot_universal_spritepacker`, Blazium import, ripgrep/Node for
manifest checks. Krita/Inkscape/Aseprite are NOT installed and are
never prescribed; Pixel Snapper is banned (PB-D13, mention only).
Layered source is therefore a **PNG layer stack + JSON recipe**
(base, expression layers, state overlays, anchor offsets) that
Pillow composites deterministically — no proprietary layered
format is required to rebuild a frame.

### 3.1 Intake (before any drawing)

- Speaker counted in dialogue data; class + set size from 67 §5;
  line count recorded. A named speaker under 3 lines in the
  chapter is nameplate-only that chapter (67 §11) — faces follow
  line weight, not cast-list pride.
- Cast-matrix slot (31 §7), motif prop, faction trait, and any
  recorded exception (god/entity proportion break, corruption
  asymmetry) written on the ticket. Unlisted exceptions found at
  parade are drift, not style.
- Reveal-safety check: portrait/nameplate must not identify a
  withheld identity early (67 §9 guards — secret protector,
  not-yet-met characters, mimicry). If the story withholds the
  face, production does not draw it "ready for later" into a
  shipped atlas.

### 3.2 Source route

Detailed 2D drawn/AI-derived source → 120 cleanup/conformance
(fake-grid, colour-count, alpha-fringe, reserved-colour checks) →
template registration. Cleanup never invents identity: a source
whose face/costume/silhouette must be redrawn to pass is rejected,
not rescued (120 §1). Raw generation is never the shipped frame.

### 3.3 Base first, expressions as layers (the cost lever)

1. **Base:** silhouette → colour block → face construction, judged
   at display size, black-fill identifiable (hair/headwear mass +
   shoulder/dress shape) before detail. Base carries hair,
   costume, shoulders, motif prop, gloves where cropped — never ear units or a chest core.
2. **Base lock:** maker conformance check (§10), then the base is
   frozen. Every expression is drawn *on* the locked base.
   Redrawing an approved base re-triggers parade + Neonyne look
   verdict for that character (67 §6.3) — it is a new identity
   decision wearing a tweak's clothes.
3. **Expression layers:** brows + eyes + mouth + head-tilt marks
   only, one layer set per expression, composited over base.
   Freehand whole-bust-per-expression is prohibited: it doubles
   cost and guarantees drift (67 §15.3).
4. **State overlays** (damage, corruption, bandage) are a further
   layer above expressions (§5.3), never baked per expression.

### 3.4 Expression anatomy — what moves, what must not

Each expression is a *turn*, readable shuffled at display size
without the line text (gate PD6, §10). Intensity is tuned to
personality (a stoic's `angry` is not a hothead's), construction
is not: one eye-shape family, one nose/mouth shorthand, one line
weight/cluster size for the whole cast.

| Expression | Brow | Eyes | Mouth | Head/shoulders |
|---|---|---|---|---|
| `neutral` | Rest | Open, gaze to interlocutor | Closed rest line | Level; the default every untagged line uses |
| `warm` | Softened, slight raise | Slight lower-lid lift | Small asymmetric smile | Micro-tilt toward speaker |
| `hurt` | Inner corners up | Narrowed, gaze breaks down/away | Tight, downturned or parted | Slight recoil/drop |
| `determined` | Lowered, level | Fixed forward gaze | Firm closed line | Chin down a fraction, shoulders set |
| `afraid` | Raised + drawn together | Wide, whites show | Small parted | Recoil; never comic-scream |
| `sad` | Inner corners up, held | Half-lowered, unfocused | Downturned, slack | Head bowed a fraction |
| `angry` | Lowered + angled in | Hard stare | Tight or teeth edge | Forward lean a fraction |
| `unique` / `unique-2` | Per character (§4) | Per character | Per character | The one face only they make |

Rules: `hurt` (struck/flinching now) ≠ `sad` (grieving/held) —
writers tagging both interchangeably is a 64 craft defect, not a
reason to merge frames. `afraid` never borrows `angry` brows.
No expression closes both eyes except an authored `unique` or
the optional blink overlay (§7) — closed-eye "warm" reads as
asleep at phone size. Teeth/tongue detail is banned below proof
readability; mouth is shape + value, not dentistry.

### 3.5 Export

Flattened PNG per frame, scripted from the layer stack + recipe
(Pillow/ImageMagick), deterministic and re-runnable. Exported
PNGs are generated artefacts: never hand-edited after export —
fix the layer or recipe and re-export, so atlas, parade, and
source cannot silently diverge. Export records per frame:
character, expression, cell size, recipe hash, source-layer list.

### 3.6 Parade + in-context proof (before mass production)

Cast parade sheet — neutral row + full expression grid, display
size, greyscale + black-fill variants — updated in the same
change as any new character/expression. No parade, no verdict
request. Proof frames are then captured **inside the real
dialogue UI at phone size** (16 box, nameplate, 3-line text),
because a bust that reads on a sheet can still die next to text.
Maker conformance (§10) runs first; then Neonyne look verdict.
There is **no independent art-QC gate** (PB-D14): art is decided
by maker conformance + Neonyne's verdict, and no checker may
invent an art pass/fail in between.

## 4. Per-character sets — Chapter 1 production roster

Counts and class membership are 67 §5/§11; this section adds only
production specifics: what each `unique` is, crop notes, and
state layers. `unique` definitions are [Proposal] until the proof
verdict — they are the character's signature turn, chosen from
their voice (64), not a spare emotion slot.

| Speaker | Class (67) | Frames | `unique` [Proposal] | Production notes |
|---|---|---|---|---|
| Elyra | Hero | 8 | `unique`: literal-comedy blank — level gaze, one brow a fraction up, mouth flat (the face that makes others react, 64); `unique-2`: soft wonder — gaze lifts off interlocutor, brows up, mouth soft-parted | Gloves kept per crop, no ear units/chest core, purple scarf + inside lining only (<15%) (§1); DMG overlays §5.3; no corrupted-Elyra expression (67 §5/§14 — canon decision, never a production option) |
| Nia | Companion/major | 7 | Dry side-eye — gaze cut sideways, mouth flat-asymmetric | Set retires at her Ch.3 death; never reused for entity mimicry (voice/shape) — manifest marks set `retired_after: ch3`, validator warns on later-chapter references |
| Maren Holt | Companion/major | 7 | Healer-assess — gaze down at the injury not the face, brows knit, mouth tight | Man; Ch.9+ corrupted arm/hand is a canon **state layer** over expressions, never a cure-state swap or a second set |
| Sister Alba | Companion/major | 7 | Sanctuary-stern warmth — warm eyes, unyielding mouth (comfort that does not negotiate) | Church structure trait in silhouette; heraldry colours are chosen tokens (#14101C + red cross), not a blue ban |
| Millow Repairer, ford Trader | Functional/unnamed | 0 in Ch1 | — | Nameplate + motif chip only (67 §9); no separate art batch, no substitute face borrowed from a named set |
| Crowd / narrator / system / stage | — | 0 | — | Portrait-free always; nameplate/bubble/staging carry identity |

Later chapters: chapter-named sets (5) and boss/god sets (5–6)
follow the same pipeline; returning majors gain at most 1–2 new
expressions by decision, never a fresh full set per chapter
(67 §5.6). Boss/god `unique` is the menace/defeat signature;
warmth is usually wrong there and is not drawn to fill a grid.

## 5. State layers over expressions

### 5.1 Layer order (compositing contract)

`base → scarf-costume → expression → halo H0–H4 (interior alpha 0)
→ state overlay(s) → (optional blink, §7)` — each a true,
independently editable layer; a flattened bust with the halo or
expression baked in is not a layered deliverable (cycle-21 check).
State never alters expression choice: neutral/warm/determined/
hurt/afraid/sad all remain available at every state, so dialogue
at low HP shows a person coping, not a health bar with a face
(31 §6A.5). Writers never tag state in dialogue data; state is
read from game state at dialogue entry and updates if a scripted
heal/harm/corruption change lands mid-scene (§8).

### 5.2 Non-Elyra state layers

Corrupted arm (Maren Ch.9+), bandage, chapter costume change:
each is one overlay drawing per state over the whole expression
set, suffix-named (§6.3), canon + identity approved before
production. Default Chapter 1: **no outfit variants**. If a state
cannot register as an overlay (silhouette-changing costume), it
is a second set by explicit decision with full frame count —
never smuggled in as "just a variant".

### 5.3 Elyra DMG portrait overlays (31 §6A.5/§6A.7, 121 §4)

Exactly **4 portrait overlay drawings**: DMG1, DMG2, DMG3
composites + DMG3 hair-muss, over all 8 expressions. Baking
8 × 3 = 24 frames is refused. Portrait read is cheek plate
(DMG2+), neck/shoulder seam, armour edge, hair-muss (DMG3);
glove tears carry the read only if the proof crop includes hands
— do not redraw stages for a wider crop. DMG4 is pulse-only
(faint blue core-seam pulse synced to HUD low-HP pulse, slow, no
strobe; §9 reduced-motion kills it) with **zero drawings**; any
DMG4 portrait file is a defect. Healing reverses overlays in
reverse order to intact gloves at DMG0, no scars/remnants.

## 6. Atlas / sheet, naming, manifest, import

### 6.1 Atlas packing

- **Residency adoption EXECUTED cycle 18 (cycle-20 audit 15/15 hard PASS, static WARN vs ~512 MiB guide, G6 NOT PASS, CURRENT):** one portrait atlas per **chapter cast
  slice**, loaded with the chapter and unloaded after (streaming/
  residency: 20/41); returning majors' frames live in a small
  always-resident core atlas only if residency proof allows — default
  is chapter slice includes them, duplication priced, not assumed
  free. Adoption is decided; measured residency proof is still NOT RUN (PD7).
- Pack with installed `godot_universal_spritepacker`
  (`--sprite_padding 4 --disable_trimming`, as 121 §7): padding
  ≥4 px per side (more if mipmapped/linear filtering is chosen),
  **no rotation** (anchor maths), no trim without recorded anchor
  offset, power-of-two pages ≤2048×2048 unless 41/device proof
  allows larger. Record actual pitch/occupancy in the manifest.
- Parade sheet (§3.6) is a review artefact generated from the
  same frames; it is never the shipped texture and never packed
  into the game atlas.

### 6.2 Memory maths (price the cell lock, §2.3)

Raw RGBA per frame: 128×128 = 64 KiB; 256×256 = 256 KiB.
Chapter 1 production slice = 29 frames (67 §11) + 4 DMG overlays
≈ 33 frames → ≈2.1 MiB raw at 128, ≈8.4 MiB raw at 256, before
padding/mips/compression. Proof slice 16 frames ≈1.0 / 4.0 MiB.
Full-cast planning figure (67 §7.3, ~160 frames) ≈10 MiB at 128,
≈40 MiB at 256 — the 256 cell therefore needs the 16 UI texture
budget (≤32 MB total icons+panels+portraits, 16 §13) re-proven
per chapter slice, since only one slice is resident. Numbers are
raw-frame arithmetic, not measured residency: gate PD7 (§10)
replaces them with build evidence. No ASTC/astcenc (not
installed); lossless PNG atlas, no VRAM compression on small
pixel/detailed atlases unless 41 proof says otherwise.

### 6.3 Naming (canonical; legacy names are migration debt)

Canonical frame name: `portrait_<charid>_<expression>.png`
(67 §7.3), e.g. `portrait_elyra_neutral.png`,
`portrait_maren_warm.png`. State overlay:
`portrait_<charid>_overlay_<state>.png`, e.g.
`portrait_elyra_overlay_dmg2.png`,
`portrait_maren_overlay_corruptarm.png`. Blink overlay if adopted
(§7): `portrait_<charid>_overlay_blink.png`. Rules:

- `<charid>` is the stable dialogue speaker ID (13 ID law):
  lowercase, never renamed, never reused for another person —
  including after a character's death/retirement.
- `<expression>` is exactly the 67 closed vocabulary. Aliases are
  defects in data: current code/data legacy (`smile` for `warm`,
  `<speaker>_portrait_<expression>.png` and `ui_portrait_*.png`
  candidate files, `portrait_elyra_dialogue_v3.png`-style version
  names) is candidate/migration debt, not a second convention.
  Migration is a code+data ticket with independent code QC:
  resolver learns canonical names + manifest (§6.4), `smile`
  data tags are rewritten to `warm`, version-suffixed files are
  renamed or retired — production never adds new legacy names to
  match old code.
- No `final`, `v2`, `new`, dates, or author initials in filenames.
  Version lives in the manifest (`recipe_hash`, `verdict` fields),
  so a redraw never breaks a path.

### 6.4 Manifest (data contract; 56 owns schema generally)

One manifest per chapter slice, generated at pack time, checked
in with the atlas. Minimum shape:

```json
{
  "slice": "ch1",
  "cell": [128, 128],
  "atlas": "portraits_ch1.png",
  "frames": {
    "elyra": {
      "neutral": {"region": [0, 0, 128, 128], "recipe_hash": "…", "verdict": "candidate"},
      "warm":    {"region": [136, 0, 128, 128], "recipe_hash": "…", "verdict": "candidate"}
    }
  },
  "overlays": {
    "elyra": {"dmg1": {"region": [0, 136, 128, 128]}, "dmg2": {}, "dmg3": {}, "dmg3_hair": {}}
  },
  "fallback": ["expression", "neutral", "nameplate_only"]
}
```

Art status is `blockout / candidate / production` only (58 §11A.1):
`production` = maker conformance + technical validation passed (a pipeline status only — never "100% done" without all three header legs, and never "final" without Neonyne's verdict PASS on the shown packet),
placeable, and awaiting Neonyne's look verdict does not by itself hold
a set at `candidate` (58 §11A.3 bootstrap excepted); nothing in
production tooling may write Neonyne-look-approved on its own — the
look verdict is Neonyne's call (PB-D14, no independent art-QC gate). Validator (§10, PD8) must
fail the build on: unknown speaker ID, expression outside the 67
vocabulary, missing `neutral` for any portrait class, region
outside atlas/overlapping, DMG4 file present, retired set
referenced by a later chapter, reveal-guarded speaker present in
an early slice. Untagged line = `neutral`; unknown tag is a data
error caught by validation, never a runtime guess.

### 6.5 Import (Blazium)

Lossless import; mipmaps off or nearest-mipmap per the single
game-wide choice (30 §3.2) `[Verify in Blazium at proof]`;
alpha-edge handling recorded (no portrait border is drawn; engine alpha fix is not a visible border); filter choice (nearest vs linear) locked
with the cell-size decision (§2.3) and recorded in the manifest —
detailed 2D at non-integer display scale is exactly where the
wrong filter shimmers, so this is proven on device, not argued.
Runtime node: `TextureRect`/`AtlasTexture` quad in the dialogue
CanvasLayer (16 §11.4); one quad, texture/region swap on change,
no per-frame allocation, no `SubViewport` (67 §8.7).

## 7. Lip / eye / blink policy

Still faces are the design (67 §5.4): no voice acting exists to
sync to, and animated mouths would imply timing the game does
not have while multiplying frames. This section makes that
production-exact so nobody "helpfully" adds motion later.

- **Lip flap: banned.** No mouth-cycle frames, no typewriter-
  synced mouth toggling, no viseme set. Mouth shape belongs to
  the expression layer (§3.4) and changes only when the
  expression changes. A future voice-acting decision reopens
  this in 67/14 first; production does not pre-draw visemes.
- **Eye direction: not a dimension.** Gaze is authored per
  expression toward the interlocutor (§3.4). No left/right/up
  gaze variants per expression (that multiplies every set by the
  gaze count for a read the nameplate/staging already carries).
  The one authored exception is a character's `unique` gaze
  (e.g. Nia side-eye, Elyra soft wonder) — signature, not system.
- **Blink: default off; overlay-only if adopted.** 67 §14.6 leaves
  blink as an open decision if proof stills feel dead. If
  Neonyne adopts it, production form is fixed now so the cost is
  known: **one closed-eye overlay per character** (not per
  expression), composited above expression+state, shown
  100–140 ms every 2.8–5.5 s randomised, never during the first
  400 ms of a line (the expression read lands first), never on
  `afraid`/`hurt` shock beats, never synchronised across
  speakers, and **fully disabled by reduced-motion** (§9).
  Cost: +1 drawing per portrait character, +0 expressions.
  Blink never closes Elyra's eyes as a damage cue (§1) and is
  not a substitute for an expression the set lacks.
- **Idle motion: none on the bust.** No breathing scale, bob,
  sway, or hair physics on portraits; life comes from staging,
  daggers/floating crystals (none in portrait), and the world behind the box (55). DMG4 core-seam pulse
  (§5.3) is the single sanctioned portrait animation, and it is
  a state signal, not idle decoration.

## 8. Dialogue runtime states

Portrait display is a small state machine driven by dialogue
events (55 tiers, 16 box, 64 authored beats). Current code
(`game/scripts/dialogue.gd` portrait slot +
`game/scripts/ui/portrait_dialogue_overlay.gd` hidden/portrait/
nameplate modes) is the candidate starting point; the states
below are the production contract it must satisfy, including
expression tags it does not yet fully consume. Code changes are
independent-QC'd (PB-D14); this file specifies behaviour, not
implementation.

| State | Enter when | Portrait behaviour | Exit |
|---|---|---|---|
| `hidden` | No dialogue; stage direction; choice prompt; narrator/system line; unknown/withheld speaker | Slot hidden, text reflows full width; no placeholder box, no silhouette face | Named line shown |
| `nameplate_only` | Crowd/functional speaker; missing frame; T0 bark (bubble/chip instead); portrait disabled by layout/accessibility (§9) | Nameplate + motif chip only; layout identical minus bust | Next line re-evaluates |
| `showing` | Named speaker line with resolved frame | Bust + nameplate; expression = line tag or `neutral`; state overlay from game state | Line advance / dialogue end |
| `transition` | Speaker or expression changes between lines | Hard swap or ≤120 ms fade (67 §8.5); lands **with** the new line, never mid-typewriter, except an authored shock beat (64) which may swap on the beat inside a line | Fade end → `showing` |
| `held` | Silence/reaction beat authored by 64; choice deliberation with speaker still present | Last expression held, typewriter idle; blink (if adopted) may run; no expression drift to neutral | Next line / choice made |
| `interrupted` | Pause, log opened, scene skip, save/load mid-dialogue | Portrait freezes with dialogue; log shows speaker-labelled text (thumbnail optional, neutral bust reuse 67 §8.6); resume restores exact speaker/expression/state | Resume → prior state |

Runtime rules:

1. **Resolution order per line:** manifest frame for
   (speaker, tagged expression) → (speaker, `neutral`) →
   `nameplate_only`. A missing non-neutral frame is a production
   bug logged in dev builds, silently neutral in release — never
   a wrong character, never a substitute face, never a crash.
2. **One face at a time** (67 §8.3): current speaker only. No
   two-bust face-off layout; previous speaker lives in nameplate
   history/log.
3. **Tier mapping** (55 owns tiers): T0 = no portrait; T1 named =
   portrait default-on; T2/T3/T4 named = portrait on; crowd/
   functional service talk = nameplate-only at every tier.
4. **Typewriter independence:** expression is set at line start;
   tap-to-complete and text-speed settings (16 §6) never change,
   delay, or replay the expression. Skip/fast-forward still
   records speaker+expression in the log.
5. **State refresh:** DMG/corruption overlay re-read at dialogue
   entry and on scripted mid-scene state change; overlay swap is
   masked by the line transition where possible, never a pop
   mid-line without an authored beat.
6. **No allocation churn:** atlas region swap on the existing
   quad; entering dialogue preloads the chapter slice (§6.1) so
   first-line portrait never hitches or arrives late.

## 9. Accessibility (portrait-side requirements; 16/role 09 own)

Baseline in scope (PB-D11). The portrait is an enhancement layer:
**no story information may exist only in a face.** Every
expression turn is redundantly carried by line text, nameplate,
staging, or log, so a player who cannot see or read the bust
loses flavour, never facts.

- **Nameplate always on** in `showing` and `nameplate_only`
  (67 §9.1) — speaker identity is text, never face-recognition
  homework. Motif chip is shape + colour, greyscale-readable.
- **Colour independence:** expression read must survive greyscale
  (parade check §3.6); emotion is brow/eye/mouth shape, never
  blush colour, eye-glow colour, or background tint alone.
  Colour-blind palettes never move RED danger hue (16 §10.2);
  portraits carry no danger signalling at all.
- **Text wins over face:** at large text scale (16 §9, 85–130%+),
  narrow aspect, or tall-phone ratios, the portrait shrinks then
  hides (`nameplate_only`) before dialogue text drops below its
  floor, line length leaves 45–70 chars, or lines exceed 3
  (67 §8.2). Layout must work portrait-less at every scale —
  that path is tested, not theoretical.
- **Reduced motion / flash:** disables blink (§7), expression
  fade becomes hard swap, DMG4 pulse becomes steady dim; nothing
  on the portrait flashes >3×/s ever (16 §10.2), including core
  glow and seam-light beats.
- **Contrast:** bust + frame against the #14101C-family panel
  meets 16 §10.2 floors for UI components; pale hair/skin against
  pale frame plates is checked on the parade, not discovered on
  device. No text is baked into portrait art.
- **Cognitive:** dialogue log speaker-labelled and complete
  (16 §6); expression changes are not timed, not missable
  content — auto-advance is opt-in with adjustable delay and
  never required to catch a face.
- **Touch:** portrait is never a required touch target; advance/
  choice targets stay ≥48 dp (16 §10.2) with the bust shown,
  hidden, or shrunk.

## 10. QC gates — all NOT RUN

**Gates (2026-12-28): NOT RUN;** owner = 122 maker; checker =
independent code QC for atlas/manifest/runtime code (PB-D14);
**no independent art-QC gate — Neonyne's look verdict decides
art.** Maker conformance checks below are the maker's own
evidence-gathering, not a self-QC pass: code is checked by
someone else, art is judged by Neonyne, and PASS requires named
evidence attached to the ticket (58 verdict system). 67 §13
G1–G9 remain the decision-level gates; PD gates here are the
production-level evidence that feeds them, not a replacement.

| Gate | Check | PASS evidence | Status |
|---|---|---|---|
| PD1 Template/cell | One template, anchors, crop; 128 vs 256 cell + filter locked from phone-size proof capture | Template file + in-box captures at display size | NOT RUN |
| PD2 Base lock + parade | Ch1 bases black-fill/greyscale identifiable; parade neutral+grid current | Parade sheet + maker conformance record | NOT RUN |
| PD3 Identity | Elyra adult, gloves kept, black dress minimal gold + bare upper arms where cropped, no ear units, no chest core, spine core (8 orbs, upper-back→waist) back view only, purple scarf + inside lining only (<15%, no purple outlines/trim), halo H0–H4 by arc stage with transparent interior, crimson ring eyes at close-up, android-flat early → softens human later, normal palette (blue allowed), no borders per crop; protection rule; DMG overlays 4, DMG4 zero files | Parade + Neonyne look verdict (Elyra direction approved ≠ PD3 pass) | NOT RUN |
| PD4 Expression read | Each expression named correctly shuffled at display size, greyscale included | Blind-sort record | NOT RUN |
| PD5 Runtime states | §8 states incl. fallback chain, held/interrupted, tier mapping, legacy-name migration (`smile`→`warm`) | Headless/device dialogue run + independent code QC | NOT RUN |
| PD6 Lip/eye/blink | No lip flap/gaze variants; blink absent or overlay-only per §7, reduced-motion off | Frame inventory + settings capture | NOT RUN |
| PD7 Atlas/import | Padding bleed, filter shimmer, residency vs 16 UI budget, slice load/unload | Build/profiler report on device | NOT RUN |
| PD8 Manifest validation | Unknown speaker/expression fails; neutral present; retired/reveal guards; regions valid | Validator output (validator itself independent code-QC'd) | NOT RUN |
| PD9 Accessibility | Text floor held at scale extremes with portrait shown/shrunk/hidden; nameplate always; motion/flash off-paths | Device captures at extremes | NOT RUN |
| PD10 Cost truth | 67 §10 estimates replaced by timed proof (16 frames) before 29-frame production | Timed proof log | NOT RUN |
| PD11 Cycle-21 + 100% done | True independently editable layers (toggle/recomposite), halo interior alpha 0, registration anchors stable across expressions/stages; set is a 100% done candidate packet only with validator PASS + artist review PASS (no standing artist FAIL) + integrated in real dialogue UI, shown to Neonyne then (header / 126 §7.3); final only on Neonyne verdict PASS on that packet | Layer-toggle evidence + in-box capture + verdict record | NOT RUN |

## 11. Chapter 1 scope (production order)

Chapter 1 does not wait for portraits (67 §11); dialogue works
portrait-less today and must keep working at every step below.

1. **Proof set first:** Elyra + Nia + Maren + Alba ×
   neutral/warm/hurt-or-determined/unique = **16 frames**, full
   pipeline (§3) end to end — template, base+layers, parade,
   in-box phone capture, cell/filter lock (PD1), timed cost
   (PD10). Shown in real scenes (Second Bowl warmth, naming,
   first meal) for Neonyne's look verdict. No production set
   before this verdict; making 29 frames then asking is the
   anti-pattern (67 §15.10).
2. **Production set after verdict:** Elyra 8 + Nia/Maren/Alba 7
   each = **29 frames** + 4 Elyra DMG overlays, T2+ scenes first,
   T1 named second. Repairer/Trader stay nameplate-only.
3. **Wiring in the same slice:** canonical naming + manifest +
   validator (PD8), runtime states (PD5) including legacy
   resolver migration, accessibility extremes (PD9). Art without
   wiring is a folder, not a feature.
4. **Never in Chapter 1:** painted-bust second family, 3D-render
   portraits, outfit/seasonal variants, crowd portraits,
   hero-only set, lip flap, gaze variants, `SubViewport` live
   portraits, portrait-dependent story beats, blink unless the
   proof verdict explicitly adopts it (§7).

## 12. Anti-patterns and checklist

Anti-patterns (review flags): placeholder/greybox faces shipped
as progress; sprite upscale passed off as a portrait; freehand
per-expression busts; state baked into expressions (24-frame
multiplication); `unique` spent on a generic emotion; blink/lip
motion added without the §7 decision; atlas packed per character
with mixed cells/filters; legacy names (`smile`, `v3`,
`ui_portrait_*`) extended instead of migrated; portrait shrinking
the text; face spoiling a withheld reveal; maker declaring art
Neonyne-look-approved without Neonyne's verdict; an invented art-QC gate
blocking or passing art in Neonyne's place.

- [ ] Speaker counted; class/set from 67; reveal-safety checked
- [ ] Template anchors/crop obeyed; black-fill + greyscale ID
- [ ] Base locked before expressions; expressions as layers
- [ ] Identity per §1 (adult, gloves kept, black dress minimal gold, bare upper arms, no ear units, no chest core, spine core (8 orbs, upper-back→waist) back view only, purple scarf + inside lining only (<15%, no purple outlines/trim), halo H0–H4 transparent interior, crimson ring eyes, android-flat early → softens human later, normal palette/blue allowed, no borders)
- [ ] True layers toggled/recomposited; registration anchors stable; 100% candidate packet only with validator + artist + integrated, shown to Neonyne then; final only on user verdict PASS
- [ ] State as overlay; DMG4 zero files; expression ≠ state
- [ ] Parade updated same change; in-box phone capture taken
- [ ] Canonical names; manifest generated; validator clean
- [ ] Runtime fallback expression → neutral → nameplate proven
- [ ] Accessibility extremes captured; reduced-motion path shown
- [ ] Maker conformance recorded; independent code QC for
      atlas/manifest/runtime; Neonyne look verdict requested
- [ ] Timings logged against 67 §10; gates left NOT RUN until
      evidence exists
