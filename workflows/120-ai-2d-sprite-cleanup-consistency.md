# 120 — AI 2D Sprite Cleanup & Consistency (Eclipsia)

> Locks: BOUNDARIES PB-D1–PB-D15 (HD-2D 256×384, RED telegraphs, gl_compatibility, Android-only).
> Owner: AI 2D sprite cleanup + batch consistency conformance (Track A detailed default; Track B fake-pixel via Unfaker only). Cast contract/sizes/states = 121. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 120 maker; unblock = body evidence.

**Identity sync (2026-12-28, cycle 19):** LEDGER D24–D26 win — idle **0 floating crystals**, **no ear units, no chest/side core, blue segmented spine core on back (8 orbs as drawn, D25), purple scarf + inside lining (<15%)**, Dual = short pure-crystal daggers separate combat layer, Sword/Scythe paused. BOUNDARIES PB-D2/D4/D5 reconciled (123-Q1 document side done); any 12-shard/chest-core/ear-unit text below is paused/spec-ready or historical, never Ch1 production. State/look verdicts: `studio/CURRENT.md`.

**Latest locks (2026-12-28, LEDGER D24–D28; BOUNDARIES PB-D1–PB-D15):** blue/navy allowed; Elyra — **no ear units, no chest/side core, blue segmented spine core back upper-back→waist (8 orbs as drawn), purple scarf + inside lining (<15%), gloves kept, 0 floating idle crystals, Dual short pure-crystal daggers separate combat layer, Sword/Scythe paused**; **512×768 master → 256×384 cell, masters never resident**; **D27 no hard RAM cap (~512 MiB sprite / ~1.5–2 GB game guides, 12 GB class first)**; **residency adoption EXECUTED cycle 18, audit FAIL/G6 NOT PASS** (CURRENT); **D28 no borders/open soft gating**; Elyra merged candidate validator PASS, look NOT RUN/not final. Gates below stay NOT RUN until evidence runs.

## 1. Purpose — the one gap this file owns

AI/concept-derived 2D cast art arrives **not game-ready**: fake or
drifting pixel grid, thousands of near-duplicate colours, soft/fringed
alpha, baked background/checkerboard, identity drift between
directions/frames, wrong scale/pivot, reserved-colour violations.
Owners already decide *what it should look like* and *how it presents*;
nobody owned the **deterministic cleanup + batch consistency
conformance** between "generated image" and "candidate sprite the
maker can honestly hand to 01/41". That conversion, its metrics, its
rejection rules, and its tool verdicts are this file.

**Core rule:** raw generation is never the shipped sprite (04).
Cleanup never invents identity: if cleanup would have to redraw the
face, costume, or silhouette to pass, the source is **rejected**, not
rescued (§11). A clean wrong character is still wrong.

### 1.1 Ownership — BOUNDARIES pointer

Ownership is single-sourced in `BOUNDARIES.md` (ownership table:
120 = AI 2D sprite cleanup/consistency/rejection codes; 121 =
cast contract cell/pivot/directions/states/atlas/validator spec,
which wins on any spec conflict; 04 pixel craft, 30 colour law,
31 identity, 41 pipeline/budgets, 67 portraits, 123 dual-dagger layer (PB shard forms = paused/spec-ready side)).
This file does not restate that map; it only owns the cleanup
route and conformance metrics below.

## 2. Eclipsia context the pipeline must serve `[Canon/Proposal]`

- **Engine/target:** Blazium 0.9.149 / GDScript, mobile-only Android,
  isometric HD-2D (2D cast in 3D world), POCO X6 Pro 5G test target.
  60 FPS design target. Device proof is NOT RUN until run on device.
- **Elyra gameplay:** detailed **256×384 cell** (04, supersedes the
  128×160 hero proposal for Elyra [superseded — current cell 256×384]), visible body 300–364 px (121 §1), 8 directions guaranteed / 16 stretch, **512×768 master → 256×384 cell**, **no borders** baked into master/cell, **no floating crystals**; weapon = **short dual crystal daggers** on a separate combat layer, never baked into the body, idle = none shown.
- **Portrait:** **android-flat with softening**, detailed 2D, **locked** (PB-D10, never
  3D-render), **no border/frame** around the portrait; detailed v3 portrait is a separate, larger asset
  (67 owns the system); never upscale the field head, never downscale
  the portrait into the gameplay cell and call it done (31).
- **NPCs:** same scale family as Elyra — one landmark grid, one
  baseline/pivot rule, no mixed character scales in one town (31
  §7.12). NPC/enemy cell tiers + state sets = 121 §3/§8 (contract).
- **Elyra identity (locked base, Neonyne verdict can still reject):**
  short **white bob**, **red eyes/gems**, thin **gold halo**, **no ear units**, **black cloak + light-armour fighting outfit (less arm
  armour)**, **purple scarf + inside lining (<15%)** (no saturated
  purple beyond scarf + inside lining (<15%)), **no chest core** — **blue segmented spine core on the back only (upper-back→waist, 8 orbs as drawn)**, hood off/down,
  **black cloth gloves with gold trim** intact at full health; glove
  tears reveal more robotic parts when damaged — full-health version first.
- **Normal palette / reserved colours (30 §4):** normal palette is allowed — do not force a restricted palette or posterise Track A; white = sanctuary/Elyra hair/dagger crystal;
  saturated purple = corruption + Elyra **scarf + inside lining (<15%)**; red =
  danger/eyes/gems; blue = Elyra's segmented spine core (upper-back→waist, 8 orbs as drawn) (back only) where identity is concerned. **Blue/navy
  allowed** on every tier (§9 M15 / 121 §9); blue alone is never a violation;
  any validator navy/blue FAIL is superseded/stale (studio-owned
  update pending — it will false-FAIL blue until then).
  Reserved colour in the wrong place is a FAIL, however pretty.
- **Flatness warning (04):** detailed 256×384 Elyra is *painterly
  illustration, not chunky pixel art*. Cleanup must preserve that
  medium. Forcing her through a chunky grid-snapper destroys the
  approved detail — see the two-track rule in §3, the single most
  important decision in this file.

## 3. Two tracks — pick before touching pixels

Every source is classified at intake (§5 step 0). Wrong track =
automatic FAIL; reclassify, do not force.

### Track A — Detailed illustration cleanup (DEFAULT for Eclipsia cast)

For Elyra (512×768 master → 256×384 cell), named NPCs at same scale, android-flat softened portraits, dual crystal daggers as
detailed sprites. The source is continuous-tone/detailed art with
soft internal shading. Cleanup = alpha hygiene, colour discipline
(soft palette lock, §7), identity/direction conformance, scale/pivot
registration, hand-fix. **No grid snapping, no aggressive
quantization.** Internal AA/gradients that read at phone size are
kept; only edge alpha, fringe, noise, and drift are removed.

### Track B — True fake-pixel cleanup (SPECIAL CASE only)

For sources that *pretend* to be pixel art: visible chunky cells with
inconsistent size/position, drifting grid, colour bleeding between
cells — e.g. small icons (51), retro-style props, or a deliberately
pixel-grid crystal/enemy variant **if** 04/30 choose that medium.
Cleanup = scale detection → grid snap → dominant/median downscale to
native 1× → palette quantization → alpha binarization. Tools:
Unfaker only (§4) — Pixel Snapper is BANNED. Output resolution is a property
of the source grid, not a free parameter — fighting it produces
mixels (mixed pixel sizes), the named failure of this track.

**Track test `[Proposal]`:** zoom 400%. If you can name one cell size
that explains ≥90% of flat colour regions, it is Track B. If shading
is continuous and detail lives below any plausible cell, Track A.
Elyra/NPC/portrait sources are Track A unless Neonyne/04/30
explicitly change the medium. When unsure, Track A + hand-fix is the
reversible error; Track B quantization is destructive.

## 4. Tool route — installed tools only

Installed truth (lock header): **Unfaker `unfake-cli 1.4.0`**
(`~/workspace/tools/unfaker/unfake`), **Python+Pillow**,
**ImageMagick**, `godot_universal_spritepacker`/oxipng in
`~/workspace/tools/bin` (exact binary name; tool file
`workflows/tools/spritepacker.md`).
Pixel Snapper is BANNED — no command, cross-check, or gate may
use it; its former command blocks are deleted, not archived here.
Krita/LibreSprite/laigter etc. are NOT installed — never command
them; there is no installed paint editor, so hand-fix = scripted
PIL/ImageMagick pixel ops or source regeneration (Neonyne look
verdict decides). pngquant is installed but **never on
sprites/tiles/UI** (lossy); oxipng lossless shrink only, never a
quality step. Never upload unreleased cast art to a hosted tool.

Track B route (real CLI, verified `--help` 2026-12-28):

```bash
UNFAKE=~/workspace/tools/unfaker/unfake
$UNFAKE detect --method tiled --manifest batch.json in.png
$UNFAKE snap --scale <detected> -o snapped.png in.png
$UNFAKE downscale --scale <detected> --method dominant -o native.png snapped.png
$UNFAKE quantize --palette palette.txt --manifest batch.json -o quant.png native.png
```

`quantize` copies alpha through untouched — alpha binarisation,
despill, dilation, registration and all Track A work are
PIL/ImageMagick steps (§5), scripted and repeatable, never
hand-waved. Record tool version + exact flags in the manifest.
Tool honesty: a snapper/quantizer cleans grid/colour; it cannot
fix identity/anatomy/costume. Output is a candidate, never final.

## 5. Pipeline — intake to handoff (both tracks)

One batch = one character × one clip/direction set (or one portrait
set, or the dual-dagger set). Never batch-mix characters: palette,
identity, and rejection decisions are per character (31 anti-clone).

### Step 0 — Intake & classification (reject early, cheap)

Record in the batch manifest stub (41 §10 fields): source file +
SHA-256, origin (generator/model/version or painter, prompt/reference
IDs — never paste secrets/keys), date, licence/provenance of any
reference, intended tier (Elyra/NPC/portrait/dagger/icon), track
A/B (§3 test), cell size, direction/clip list. **Intake FAIL =
stop:** no provenance; copyrighted character used as base (visual
reference/general study only — standing rule); baked checkerboard
pretending to be alpha; JPEG source for a sprite (compression
invents colours, breaks palette — 04); source smaller than target
cell (upscaling invents nothing); identity already wrong at intake
(§6 checklist) beyond hand-fix scope (§11).

Source hygiene for generation/painting briefs (30 §8A owns process):
flat matte background in a colour absent from the character (never
green/purple/red/white — reserved + fringe risk; mid neutral grey or
magenta only if absent from costume), full body + margin inside
frame, locked camera/pose language per direction set, master
reference image driving every direction/frame (identity anchor),
one action per generation. Fake transparency, busy backgrounds, and
per-frame re-rolls without the master reference are intake defects.

### Step 1 — Background removal / alpha extraction

Order of preference: (1) real alpha from source; (2) flat-matte
chroma key with border-connected flood in PIL (keeps same-colour
interior regions); (3) scripted PIL/ImageMagick mask repair.
No segmentation-matting tool is installed — a source needing it
is rejected/regenerated (§11). Then, both tracks:

- **Despill/decontaminate** edge pixels: semi-transparent edge RGB is
  a blend of foreground + matte; clamp matte hue out of edge RGB
  before any downscale (premultiply-aware: downscale RGBA
  premultiplied, or fringe colours bleed inward).
- **Contract** alpha by ≤1 px at final cell size only if fringe
  survives despill — record it; contraction eats hair/scarf tips and
  dagger-crystal points, so it is a measured trade, not a default.
- **Alpha-bleed / colour dilation:** dilate opaque edge RGB 1–2 px
  outward into `alpha=0` pixels (alpha stays 0) so filtering/mips
  blend character colour with character colour, not transparent
  black. Godot/Blazium import `Fix Alpha Border` does the equivalent
  at import — use one, verify which, record it (41); doing both
  blindly is harmless, doing neither is the dark-fringe bug.
- **Stray alpha sweep:** delete isolated alpha islands and
  `alpha 1–16` noise outside the silhouette; fill interior alpha
  holes that are not designed negative space (31).

### Step 2 — Registration: cell, baseline, pivot, scale

Place every direction/frame on the **same cell** (Elyra 256×384)
with feet-centre pivot and shared baseline (04/31); cloak/scarf/
halo overhang inside cell padding; **no borders**; daggers separate combat layer, no floating crystals in idle.
Never normalise by per-frame alpha bounding box — that is foot-slide
and height bob by construction. Scale is set by the landmark grid
(head top/chin/shoulder/waist/hip/knee/ankle/sole, 31), not by
"looks about right": body height, head height, and baseline Y are
measured numbers in the manifest (§9). NPCs register to the same
grid beside Elyra (line-up, 04 PX8 / 31 G31-10).

### Step 3 — Track B only: grid snap + native downscale

Detect scale with Unfaker's real methods only — `detect
--method runs|acpeak|tiled|auto` (default `tiled`; cross-check
`auto`/`runs` when `tiled` disagrees with canvas maths, per
`workflows/tools/unfaker.md`; Pixel Snapper BANNED) — sanity-check
against the §3 cell test, override manually when detection disagrees
with the visible grid. Downscale with a real method —
`downscale --method nearest|median|mode|dominant|qvote`
(default `dominant`; there is no mean/content-adaptive method). Slice sheets into frames **before** snapping;
snap per frame; verify every frame returns the same cell width.
Record detected cell size, method, and output size per frame —
mixed output sizes in one clip = FAIL (§11).

### Step 4 — Palette discipline (§7) 

Track A: soft lock. Track B: hard lock to the approved palette file.
Both: reserved-colour scan, off-palette report, ΔE budget.

### Step 5 — Alpha finalisation (§8)

Track A: controlled soft edge. Track B: binary alpha. Both: fringe
audit on black/white/checker/town backgrounds.

### Step 6 — Identity & direction conformance (§6)

Checklist per direction + turn test. Mirroring audit: Elyra mirrored
only if asymmetric identity (scarf side, parting, damage side) stays
on separate unmirrored layers or Neonyne verdict accepts the flip
(04/31); daggers separate so dagger side survives mirroring.

### Step 7 — Hand-fix (maker, scripted PIL/ImageMagick + Pixelorama 1.2.5 installed, 127)

Cluster-by-cluster: silhouette breaks, face/eyes, hands, costume
masses, selout continuity (04: 2–3 authored px on detailed Elyra,
material-darkened, lit side lighter, bottom darkest, pure black
rare), stray pixels, banding/pillow-shading breaks. Hand-fix budget
is a rejection signal: if >~25% of silhouette/face pixels need
redrawing `[Proposal]`, the source was wrong — reject and
regenerate/repaint (§11), do not heroically repaint an AI mistake
into a different character and call it cleanup.

### Step 8 — Batch audit (§9 metrics, scripted)

Run the audit script over the whole batch; attach numbers to the
manifest. Any FAIL metric = batch does not hand off.

### Step 9 — Handoff to 01/41

Deliver: cleaned PNGs (lossless, straight alpha unless 41 records
otherwise), palette file used, manifest (source hash, track, tool +
version + settings, metrics, gate results), contact sheet (all
directions, silhouette row, greyscale row, black/white/town
background rows), and known defects. Import settings are 41/01's:
lossless compression, Nearest/Nearest-mipmap per 04 sampling
decision, mipmaps per 04, alpha-scissor preferred over blend for
body (52 cost), `Fix Alpha Border` state recorded, premultiplied
alpha **off** unless a material/blend mode pair is deliberately
chosen and recorded — mismatched premultiplication is a fringe bug,
not a style. VRAM/block compression on cast sprites
only if a ticket proves no quality loss (`../tools/APPS.md`
historical note; tool-status truth = BOUNDARIES, budgets = 41);
block artefacts on flat colour + hard alpha are a known failure.

## 6. Identity & direction consistency

### 6.1 Elyra checklist (every direction, every clip) `[Canon + 31]`

FAIL if any item is wrong and not hand-fixable within §5 step 7
budget: white bob shape/length (not blonde/grey/tinted, not
long hair); **no ear units; no chest core; blue segmented spine core on the back only (upper-back→waist, 8 orbs as drawn)** (absent from front/side chest read, present only in back views); red eyes (both, correct spacing/height — Track A detail
must survive at phone size, not just zoomed); gold halo present,
thin, correct position; black cloak + black light-armour
fighting outfit masses (less arm armour); purple **scarf + inside lining (<15%)**; blue/navy allowed, normal palette;
**gloves kept** — black cloth gloves with gold trim intact at full health, never skin hands (robotic showing
through glove tears = damaged state only,
separate variant, never mixed by accident); **no floating crystals** (idle = 0 shown); **short dual crystal daggers** on separate combat layer, none baked into body/cloak;
hood off/down; no borders; 512×768 master registered to 256×384 cell; proportions inside 31 head-count band for the tier;
silhouette reads as Elyra in pure black at gameplay size (bob, halo,
scarf, cloak triangle — 04).

### 6.2 Direction set rules (contract = 121 §2; identity 31 §7.12)

- Fixed order **S/SE/E/NE/N/NW/W/SW**; subset states are the
  121 §3 exception only (death/down `s`, interact/talk
  `s/se/sw`, work authored dirs) — every other state full set;
  cardinals approved before
  diagonals; diagonals get hero attention (iso screen time); back
  view must still name the character (hair/cloak/scarf/posture).
- Identical body height, head size, baseline, pivot, centre of mass
  every direction (§9 tolerances) or she bobs and changes identity
  turning. Light direction identical every direction (top, slightly
  camera-side, 04) — mirroring must not move a highlight; soft
  top/front baked light is the mirror-safe choice (31).
- Asymmetry log per character (weapon hand, scarf side, parting,
  scars, damaged side; mirroring allowed/forbidden) travels with
  the batch; a mirrored frame that flips a logged asymmetry without
  a separate-layer fix = FAIL.
- NPCs: anti-clone matrix (31: differ clearly in ≥3 of body mass,
  head silhouette, costume outline, value pattern, posture/prop;
  recolour is not a fix). Cleanup must not *create* clones by
  quantizing two NPCs into the same value pattern — audit the
  line-up, not just individuals.
- Animation frames: foot contact + head height registration per
  loop (no random jitter), one pivot for the whole clip, frame
  order/timing recorded; duplicate-frame and edge-contact checks
  (bbox touching cell edge = clipping risk in atlas/engine).

### 6.3 Portrait track (67 owns system; detailed 2D locked PB-D10)

Detailed v3 portrait (never 3D-render): Track A, larger canvas, true concept
proportions (31), expression swaps as layered parts where 67
decides. Cleanup adds: face identity must match gameplay Elyra
(same bob/eyes/halo, no ear units, no chest core, purple scarf + inside lining (<15%), gloves kept — android-flat with softening, no border; portrait is the identity reference, so
drift here poisons everything downstream), skin/hair gradient
banding/softening audit, alpha edge on the borderless cut-out (no framed/bordered portrait variant). Portrait PASS never
implies gameplay PASS; separate gates.

### 6.4 Dual crystal daggers (anchors/layer = 121 §5; production = 123)

**No floating crystals** — idle shows none. Weapon = **short dual
crystal daggers** (exactly the pair, combat layer only), consistent
facet/value language (one light direction, dagger crystal white-family,
never purple; blue is Elyra's segmented spine core (upper-back→waist, 8 orbs as drawn) on the back only, not
dagger tint); clean points (alpha contraction must not blunt tips —
§5 step 1 warning); separate sprites/layer, never baked into the body.
Glow/aura on a separate blended layer; dagger body alpha follows §8.
The PB-D2 12-shard route is the paused/spec-ready side (D24/D26), not a
cleanup target here.

## 7. Palette locking — hard vs soft (30 owns colour law)

**Hard lock** = every opaque pixel is exactly a palette entry.
Correct for Track B / true pixel art / icons. Tool: Unfaker
`quantize --palette <file>` (§4), then PIL audit (§9/121).
**Soft lock** = colours are *governed* by approved ramps: hue family,
value steps, saturation ceiling, reserved-colour rules — exact hex
may vary inside a ramp step. Correct for Track A detailed cast.
Hard-locking detailed Elyra to 64 colours posterises her and
destroys the approved medium; soft-locking
true pixel art leaves thousands of muddy near-duplicates. Wrong lock
type = FAIL.

Rules both tracks:

1. Palette/ramps come from 30 (cast ramps in 04: hair lavender-grey→
   white, skin, void-black cloak lifted blacks + violet shadow,
   deep-violet scarf + inside lining (<15%), bone ceramic, gold, red gem/eyes, white
   dagger crystal, blue segmented spine-core glow (back only, 8 orbs as drawn); normal palette, 3–5-step hue-shifted ramps, shadows toward violet (blue/navy allowed, PB-D4),
   highlights toward warm key). Cleanup never invents a ramp.
2. **Batch palette, not per-frame palette.** Quantizing each frame
   independently makes colours crawl between frames/directions.
   Derive/approve one palette (Track B) or ramp set (Track A) for
   the whole batch, apply identically, record palette file + hash.
3. Dithering: **off** by default in quantization (Floyd–Steinberg
   noise crawls on moving cloth, 04); deliberate sparse dither only
   where 04 allows (large cloak/scarf gradients) and hand-placed.
4. Colour count is a report, not a target to game: Track B hero
   24–40 colours incl. outline `[Proposal, 04]`; Track A report
   unique colours + near-duplicate clusters (colours within ΔE76
   ≤2 of each other `[Proposal]`) — a detailed sprite with 40k
   unique colours is uncleaned noise; one with 200 is posterised.
   Starting band to validate at gate C2: **800–6,000 unique opaque
   colours** for 256×384 Elyra `[Proposal — measure the approved
   v3/detail reference first, then lock the band around it]`.
5. Reserved-colour scan is mechanical: saturated purple outside
   inside-lining/corruption masks, large near-white masses outside
   hair/dagger-crystal, red masses outside eyes/gems/danger, any saturated
   blue/navy mass is allowed on any tier (normal palette; Elyra's spine core glows
   blue, back only — §9 M15). Masks come from
   the batch (hand-tagged regions), not from hue guessing alone.
6. Value before hue (30 P1): greyscale contact sheet must read —
   Elyra separates from darkest interior and brightest plaza stone
   by value/edge in both (04 EF3 numbers are the town-side gate).

## 8. Alpha cleanup — edge contract

- **Track B body: binary alpha** (`0` or `255` only). Semi-transparent
  edge pixels + alpha-scissor + mip erosion = disappearing outline
  (04). Unfake alpha binarization threshold recorded per batch
  (start 128 `[Proposal]`, tune on hair/scarf/crystal tips, never
  per-frame).
- **Track A body: controlled soft edge** — AA band ≤2 authored px at
  256×384 `[Proposal]`, alpha monotonic across the band (no
  halo step), edge RGB despilled (§5 step 1) and belonging to the
  neighbouring material/selout, never matte colour, never pure
  white/black rim unless selout design says so (04 EF5). Interior
  fully opaque except designed translucency on separate layers
  (glow, aura, veil — blended, 52 cost noted).
- **Transparent-pixel RGB:** after dilation (§5), `alpha=0` pixels
  carry dilated edge colour, not transparent black/matte. Audit
  samples the 2-px transparent ring (§9).
- **Fringe audit backgrounds:** pure black, pure white, checker,
  and a real Briarford capture (01). A sprite clean only on checker
  is not clean. Check at 100% and at phone gameplay size, and in
  motion (turn + walk) — static zoom hides crawl/shimmer.
- **Mip behaviour:** if mipmaps are on (04 sampling decision),
  alpha coverage must not collapse at distance: test the sprite at
  50%/25% screen size in-engine; selout erosion or halo growth =
  FAIL back to 04/01 sampling, not a per-sprite hack.

## 9. Metrics & thresholds — scripted batch audit `[Proposal until C-gates]`
Run `tools/studio/sprite_validator.py` (PIL-only; NumPy is
present on this machine but is **not** a BOUNDARIES-listed
dependency and no metric may require it) for the metrics it
enforces (M1, M6, M8, M18, M19, feet/padding
bands per 121 §9); remaining metrics are batch-audit script /
contact-sheet checks recorded in the manifest. Attach JSON to
manifest (41). Validator and this table must not drift: same
thresholds, same PASS/WARN/FAIL.
`FAIL` = batch blocked. `WARN` = maker fixes or records waiver with
reason (58 evidence). Thresholds marked † must be calibrated against
the approved Elyra detail reference at gate C2 before first
production batch — proposals, not locks.

| # | Metric | PASS | WARN | FAIL |
|---|---|---|---|---|
| M1 | Cell size every frame | exact tier cell (Elyra 256×384) | — | any deviation |
| M2 | Baseline Y (sole contact) spread across directions/clip | ≤1 px | 2 px | ≥3 px |
| M3 | Body height spread (same pose class) | ≤2 px / ≤1% | ≤4 px | >4 px |
| M4 | Head height spread | ≤2 px | ≤3 px | >3 px |
| M5 | Pivot offset from feet-centre spec | 0 px | — | ≥1 px unrecorded |
| M6 | Edge contact / padding left/right/top | ≥4 px padding | 2–3 px padding | <2 px / touching / clipped |
| M7 | Track B alpha values | only {0,255} | — | any 1–254 |
| M8 | Track A semi-transparent pixels (alpha 1–254 ÷ alpha >0) | ≤3%†, all within 2 px of silhouette | ≤5%† | >5% or interior soft alpha |
| M9 | Stray alpha islands / interior holes | 0 | — | ≥1 undesigned |
| M10 | Fringe: edge-band pixels whose hue matches matte / reserved-wrong colour | 0 | ≤0.1% of edge px, hand-fixed | visible rim on black or white audit |
| M11 | Transparent-ring RGB = dilated edge colour (sampled) | ≥95% of ring px | 85–95% | transparent-black/matte ring |
| M12 | Track B unique opaque colours | ≤ palette size, 100% on-palette | — | any off-palette px |
| M13 | Track A unique opaque colours | inside C2-locked band† (start 800–6,000) | within 2× band | outside 2× (noise or posterised) |
| M14 | Near-duplicate colour clusters (ΔE76 ≤2) share | reported, trending down per batch† | — | speckled flat areas visible at phone size |
| M15 | Reserved-colour violations (§7.5) | 0 px outside masks (blue/navy allowed, normal palette — purple scarf + inside lining (<15%); spine core back only) | — | reserved mass ≥20 connected px† outside masks, **every tier** (121 §9); blue/navy alone never FAILs (any validator navy/blue FAIL is stale, studio update pending) |
| M16 | Palette/ramp drift vs batch reference (median ΔE76 of matched material samples) | ≤3† | ≤5† | >5 (identity colour drift) |
| M17 | Silhouette IoU vs approved direction reference (same pose) | ≥0.92† | 0.88–0.92 | <0.88 (shape drift) |
| M18 | Duplicate frames (exact hash) | 0 unless held pose by design (recorded) | same-direction duplicate (held pose?) | identical bytes across direction tokens (copy, not mirror) or unrecorded accidental duplicates |
| M19 | Floating crystals / daggers | idle 0 floating; combat exactly short dual crystal daggers, separate layer | — | any idle floating crystal, ≠2 daggers in combat set, or baked into body |
| M20 | File hygiene | PNG lossless, straight alpha, naming §10, manifest complete | — | JPEG, missing provenance/manifest |

Metrics never override the look verdict: a batch can pass M1–M20 and
still be rejected by Neonyne on identity/look, and a WARN batch
cannot be waved through on metrics alone (58 §11A).

## 10. Batch naming, folders, manifest

Naming contract is 41 §3 — this section only instantiates it for
cleanup batches; on conflict 41 wins. Lowercase snake_case, no
version numbers in asset names (version lives in git/manifest, 41).

```text
<character>_<clip>_<dir>_<frame>.png        elyra_walk_se_03.png
<character>_<state>_<dir>.png               elyra_idle_s.png
<character>_portrait_<expression>.png       elyra_portrait_neutral.png
elyra_dagger_<l|r>_<state>_<frame>.png      elyra_dagger_l_attack_01.png
npc_<name>_<clip>_<dir>_<frame>.png         npc_maren_walk_n_02.png
```

Directions exactly `s se e ne n nw w sw`; frames zero-padded 2-digit
(3-digit only if clip >99 frames, recorded). Mirrored frames keep
the direction they *serve* plus `mirror_of` in manifest — never a
second file pretending to be authored. Rejected sources keep their
intake name under the batch `rejected/` folder with reason code
(§11); deletion of non-needed material follows master ruling 3
(hash/reference-verified, reported) — rejected *unique* sources are
kept until the batch is accepted, then deletable per that ruling.

Batch folder (working area, not shipped tree — 41 owns shipped
layout): `intake/ cleaned/ handfix/ audit/ contact-sheets/
rejected/ manifest.json`. Manifest per batch: character, tier,
track, cell, palette file+hash, source hashes+provenance, tool
names+versions+settings (exact flags/thresholds), metrics JSON,
gate results, asymmetry log, mirror map, hand-fix notes, known
defects, maker, date. A batch without a manifest does not exist
for handoff purposes (41 §10).

## 11. Rejection rules — when cleanup must stop

Reject the **source** (regenerate/repaint; do not clean harder) when:
identity checklist (§6.1) fails beyond hand-fix budget; anatomy/
hands/face melted or duplicated; costume design differs from 31
sheet (extra armour, purple beyond scarf + inside lining, ear units present, chest core present, spine core not back-only, skin hands/gloves missing); direction is
actually a different camera angle than labelled; scale/proportions
outside 31 band (shrunk-adult child, chibi drift); baked background
that cannot separate without eating hair/cloak/dagger tips;
Track B grid so irregular that snap output changes cell size per
frame; reserved-colour mass baked into design (purple cloak, white
dress). Reason codes: `R-ID` identity, `R-ANAT` anatomy, `R-DIR`
direction/camera, `R-SCALE`, `R-ALPHA` inseparable background,
`R-GRID` fake-pixel grid unrecoverable, `R-COLOUR` reserved/palette,
`R-PROV` provenance/licence. Record code + one-line evidence in
manifest; rejection rate per generator/prompt set is tracked —
a source route rejecting >50% of frames `[Proposal]` is a broken
route: fix the brief/reference (30 §8A) instead of cleaning harder.

Reject the **batch** (back to maker, sources may survive) when: any
M-metric FAIL, mixed cell/baseline/palette across frames, mirrored
asymmetry flip, floating crystals / dagger count wrong, contact sheet missing, or
in-engine capture shows fringe/flatness/clipping the editor hid.

## 12. Failure modes catalogue

| Failure | Tell | Root cause | Fix / owner |
|---|---|---|---|
| Mixels | mixed cell sizes, shimmer in motion | Track B source snapped at wrong scale, or Track A forced through snapper | reclassify §3; manual Unfaker `--scale` override + `detect --method auto` cross-check; 04 |
| Posterised heroine | banded skin/hair, lost detail | hard palette lock on Track A | soft lock §7; reject batch |
| Colour crawl | costume hue shifts frame to frame | per-frame quantization/palette | batch palette §7.2 |
| Dark/white/green fringe | rim on opposite background | matte baked in edge RGB; transparent-black ring; premultiply mismatch | despill + dilation + import audit §5/§8; 41 |
| Vanishing outline | selout erodes at distance | semi alpha + scissor + mips | binary/controlled edge §8; sampling 04/01 |
| Foot-slide / bob | baseline jumps in loop/turn | per-frame bbox normalisation | registration §5 step 2, M2–M5 |
| Identity drift | bob length/eye spacing/scarf changes per direction | per-frame generation without master reference | intake brief 30 §8A; reject R-ID |
| Mirror flip | scarf/parting/damage side swaps | blind mirroring | asymmetry log §6.2; separate layers; 31 |
| Clone NPCs | line-up reads as recolours | quantization collapsed value patterns; weak 31 matrix | line-up audit §6.2; 31 |
| Flat pasted look | sprite ignores town light/ground | unshaded sprite, no contact grounding, density mismatch | not a cleanup fix — 04 EF1–EF9, 24, 01 §11 |
| Dagger mush / floating crystals | pair unreadable, tips blunted, tint drift, idle crystals appear | baked into body; alpha contraction; glow merged; PB shard route used as target | separate combat layer §6.4; idle 0 |
| Atlas bleed | neighbour colours at cell edge | no padding/dilation; block compression | 41 padding; lossless import §5 step 9 |
| Tool-rescued wrong art | clean grid, wrong character | snapper/quantizer treated as art director | §4 honesty rule; reject §11 |

## 13. Gates — NOT RUN
NOT RUN as of 2026-12-28; owner = 120 maker (bullets below); unblock = evidence named below.

Maker conformance + Neonyne look verdict; no art-QC gate.
Evidence: contact sheets + metrics JSON (121 validator) +
in-engine capture (real Blazium renderer).

- C1 Track + alpha: Elyra+NPC+icon classified §3; direction set
  clean on black/white/checker/town at 100% + phone size
  (M7–M11 PASS). Owner: 120 maker. NOT RUN.
- C2 Palette + identity: Track A colour band locked from approved
  reference; Elyra 8-dir idle+walk §6.1 all directions, idle 0 floating crystals + short dual crystal daggers separate in combat (M15/M19), Neonyne look verdict. Elyra direction approved does not pass C2. Owner: 120
  maker + 30 palette. NOT RUN.
- C3 Batch + engine: §9/121 validator run on a real batch blocks
  handoff on FAIL; cleaned batch in Briarford capture, no
  fringe/flatness/clipping at gameplay size. Owner: 120 maker,
  independent code QC for validator. NOT RUN.

Chapter 1 / Gate 1A status is unchanged by this file.

## 14. Worked routing examples

- **Generated Elyra SE walk frame, detailed, grey matte:** Track A.
  Intake hash/provenance → chroma key + despill → register 256×384
  baseline → normal-palette/soft-lock audit (purple scarf + inside lining (<15%), blue allowed) → controlled alpha
  → §6.1 checklist → hand-fix selout/eyes → M-audit → contact sheet
  with other 7 directions → handoff 01/41. Track B tools never touch it.
- **Generated "pixel art" icon, chunky drifting cells:** Track B
  (51 design). Unfake detect → dominant downscale → fixed palette
  hard lock → binary alpha → hand-fix 1-px details morph ate →
  M7/M12 audit.
- **NPC set, each frame different coat colour:** batch palette
  violation + identity drift. Reject batch; if sources themselves
  drift, R-ID reject + fix master reference brief (30 §8A) — do not
  quantize them into agreement.
- **Portrait with banded hair gradient:** Track A portrait (§6.3),
  PIL banding audit + source regeneration under 67 (no paint
  editor installed); gameplay cell untouched.

## 15. Sources

Local: `04-pixel-textures-3d.md`, `30-art-direction-bible.md`,
`31-character-design.md`, `41-asset-pipeline-import-validation.md`,
`22-tools-needed-3d-iso.md`, `BOUNDARIES.md`, `121-hd2d-sprite-cast-contract.md`.
Unfaker CLI surface verified locally via `--help` (2026-12-28).

*End of Playbook 120.*
