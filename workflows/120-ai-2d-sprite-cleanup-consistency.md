# 120 — AI 2D Sprite Cleanup & Consistency (Eclipsia)

> **Current direction (2026-12-28 lock — wins over older text below):**
> HD-2D detailed 2D cast in an isometric 3D town; Elyra/NPC gameplay
> sprite 256×384, 8 directions guaranteed / 16 stretch; ortho ~9 m,
> 128 px/m town; mobile-only Android; Blazium 0.9.149 + GDScript;
> 12 white crystal shards = separate 2D sprites (not MeshInstance3D).
> Pixel Snapper BANNED; Unfaker allowed (Track B only, 120). QC:
> independent code QC; no independent art-QC gate — Neonyne's look
> verdict decides art. Draw tiers are single-source in
> [BOUNDARIES.md](BOUNDARIES.md) (design ≤120 / target ≤150 /
> ship-block >300) — point there, do not restate as new numbers.
> Renderer: verify-current before quoting (project.godot read
> `gl_compatibility` on 2026-12-28; BOUNDARIES names Mobile primary).
> Local tools only: Blazium + Blender + Git LFS (machine-local
> `~/workspace/tools/blazium|blender`); other tools named below are
> NOT INSTALLED unless a dated record proves otherwise.
> **Owner/precedence:** latest Neonyne direction > canon
> (`../story/gdd-canon.md`) > BOUNDARIES owner Playbook > this file.
> Topics own rules/numbers; roles own RACI/handoffs. Older numbers,
> directions and snapshots below are superseded/historical where
> they conflict with this header. NOT RUN gates: owner is this
> topic's owner (BOUNDARIES) with the companion role; unblock =
> named evidence (in-engine capture / device run / Neonyne verdict
> as the gate states), never intention.
> **Overlap-cluster boundary:** animation craft/feel → 05/25 + roles/08 (HD-2D direction sets: 8 guaranteed / 16 stretch); renderer cost/budgets → 52 (+41 asset budgets, 08 device proof, 29 tiers; draw tiers in BOUNDARIES).
> **Summary card:** AI 2D sprite cleanup + batch consistency conformance for the detailed HD-2D cast. Track A detailed cleanup is default; Track B fake-pixel via Unfaker only (Pixel Snapper BANNED).
> **NOT RUN owner:** roles/05 + roles/08 + roles/16. **Unblock:** Unfaker obtained under 22 install policy (NOT INSTALLED locally) + C1–C10 evidence + Neonyne look verdict.

> **Status:** NEW Playbook, Playbook Scout approved topic 1 (2026-12-28),
> synced same change: README index, ROUTER/finder route, BOUNDARIES
> ownership, studio counts/STATUS/CHANGELOG. Gates C1–C10 NOT RUN.
> **Precedence:** latest Neonyne direction > canon (`gdd-canon.md`,
> §32 shards, §36 story) > master process directive > owner Playbook
> (BOUNDARIES) > this file. If this file and an owner disagree, the
> owner wins. Labels: `[Canon]` / `[Sourced]` / `[Proposal]` /
> `[Verify in Blazium/device]`. No number here is a style lock until
> its gate passes in the real Blazium renderer + Neonyne look verdict.
> **No art-QC gate** (Neonyne 2026-12-27): maker conformance checks +
> Neonyne look/identity verdict decide. Code QC gates remain (58).
> Nothing here authorises install, spend, publish, push, or spending
> PixelLab generations — each needs its own explicit go (22/41).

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

### 1.1 Ownership map — cite, do not duplicate

| Subject | Owner | This file only… |
|---|---|---|
| Pixel/HD-2D design execution: canvas/grid, clusters, selout, cast ramps, env↔cast cohesion EF1–EF9, PX7–PX11 | **04** | applies 04 numbers as cleanup targets; reports violations back |
| Art direction, colour law, reserved colours, palette construction/governance, concept process §8A/§8B + AI governance | **30** | enforces 30's palette/reserved law mechanically; never invents a palette |
| Character identity, silhouette, cast family, anti-clone, 8-dir model sheet §7.12, NPC identity/kit | **31** | checks a cleaned batch against 31's sheet; never redesigns a character |
| Asset pipeline, naming contract §3, manifest/provenance §10, import validation, budgets | **41** | feeds 41 a manifest-ready batch + audit numbers; 41 accepts/rejects for production |
| Tool stack index / install policy | **22** (+ `tools/APPS.md`, `workflows/tools/<name>.md`) | records tool verdicts for 22 to index; installs nothing |
| HD-2D presentation in 3D scene (billboard, pivot in world, grounding) | **01 §11** | delivers cell/pivot/baseline data 01 consumes |
| 2D rig / cutout parts technique | **05 §16D** | delivers clean parts/overlaps; rigging stays 05 |
| Dialogue portraits & expressions | **67** (decision-blocked) | portrait cleanup track §6.3 only; portrait system stays 67 |
| Elyra 12-shard forms presentation/choreography | **70** | cleans individual crystal sprites; count/forms stay 70 |
| Icons/UI glyphs | **51** | true-pixel cleanup track may be reused; icon design stays 51 |
| Hand-painted texture craft | **54** | — |
| QC verdict system, maker conformance, evidence pack §11A | **58** | supplies PASS/FAIL/NOT RUN evidence in 58's format |
| Renderer cost, alpha-scissor/blend cost | **52** (41 budgets, 08/29 device) | flags blend vs scissor cost; never budgets alone |
| Lighting/shadow integration, flatness fix | **24** (+04 EF gates) | cleanup must not bake light that fights 24 |

Checked before writing (2026-12-28): 04 (763 lines, incl. HD-2D cast
+ EF cohesion), 30, 31 §7.12, 41, 22, plus 01 §11 / 51 / 54 / 67 / 70
boundaries and `tools/` + `tools/hd2d/`. No existing Playbook owns
AI-sprite cleanup/consistency conformance; 04 states the requirement
("downscaled, palette-quantized and hand-fixed cluster by cluster")
without the pipeline, metrics, or rejection system. That is the gap.

## 2. Eclipsia context the pipeline must serve `[Canon/Proposal]`

- **Engine/target:** Blazium 0.9.149 / GDScript, mobile-only Android,
  isometric HD-2D (2D cast in 3D world), POCO X6 Pro 5G test target.
  60 FPS design target. Device proof is NOT RUN until run on device.
- **Elyra gameplay:** detailed **256×384 cell** (04, supersedes the
  128×160 hero proposal for Elyra [superseded — current cell 256×384]), visible body ≈300–368 px, 8 directions guaranteed / 16 stretch, crystals are **12 separate white 2D
  sprites**, never baked into the body (04/31/70).
- **Portrait:** detailed v3 portrait is a separate, larger asset
  (67 owns the system); never upscale the field head, never downscale
  the portrait into the gameplay cell and call it done (31).
- **NPCs:** same scale family as Elyra — one landmark grid, one
  baseline/pivot rule, no mixed character scales in one town (31
  §7.12). NPC cell tiers remain 04 proposals until the size A/B.
- **Elyra identity (locked base, Neonyne verdict can still reject):**
  short **white bob**, **red eyes/gems**, thin **gold halo + gold ear
  units**, **black cloak/armour dress**, **purple scarf/lining only**
  (no blue outfit, no saturated purple elsewhere), white crystals,
  hood off/down. More human with skin hands at full health; more
  robotic parts showing when damaged — full-health version first.
- **Reserved colours (30 §4):** white = crystal/sanctuary/Elyra hair;
  saturated purple = corruption + Elyra scarf/lining only; red =
  danger/eyes/gems/heraldry; navy = heraldry. Cleanup that introduces
  a reserved colour in the wrong place is a FAIL, however pretty.
- **Flatness warning (04):** detailed 256×384 Elyra is *painterly
  illustration, not chunky pixel art*. Cleanup must preserve that
  medium. Forcing her through a chunky grid-snapper destroys the
  approved detail — see the two-track rule in §3, the single most
  important decision in this file.

## 3. Two tracks — pick before touching pixels

Every source is classified at intake (§5 step 0). Wrong track =
automatic FAIL; reclassify, do not force.

### Track A — Detailed illustration cleanup (DEFAULT for Eclipsia cast)

For Elyra 256×384, named NPCs at same scale, portraits, crystals as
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

## 4. Tool verdicts — licence-checked, nothing installed by this file

Local tool status (2026-12-28 lock): only Blazium + Blender + Git LFS
are local. Unfaker is **allowed** as the Track B tool but **NOT
INSTALLED** locally; Pixelorama/LibreSprite/Krita/rectpack/Importality
are likewise **NOT INSTALLED** unless a dated record proves otherwise
(earlier cloned/present claims are superseded). **Pixel Snapper is
BANNED** — do not install, run, keep as cross-check, or gate on it;
its row below is a historical record only. **This Playbook installs,
builds, and spends nothing** — first install/run of Unfaker (or any
tool) is a 22-governed ticket with hash/version recorded.

| Tool | Licence `[Sourced]` | Verdict for Eclipsia | Use / do not use |
|---|---|---|---|
| **Unfake.js / Unfaker** (jenissimo; browser tool + Rust/WASM core + native CLI `unfake detect/snap/downscale/quantize`, JSON manifest) | **MIT** (local `LICENSE`, © 2024 unfake.js team). Bundled quantization via imagequant — see libimagequant row for the copyleft boundary | **ALLOWED — Track B tool (NOT INSTALLED locally)** — richest pipeline: runs-based + edge-aware scale detection incl. fractional/elastic grids, dominant/median/mode/mean/qvote/content-adaptive downscale, grid snap, fixed custom palettes, reserved chroma colour, morph + jaggy cleanup, alpha binarization, manifest output | Track B only. Morph/jaggy OFF by default on faces/eyes/highlights (they eat 1-px identity detail). Browser demo (itch.io) is for evaluation only — never upload unreleased cast art to a hosted tool; run local |
| **Sprite Fusion Pixel Snapper** (Hugo Duprez, Rust CLI/WASM) | **MIT** (local `LICENSE`, © 2025 Hugo Duprez). Paid Desktop Edition exists — **do not buy**; CLI/WASM free | **BANNED (2026-12-28) — historical record only, never run/keep/gate** — k-means colour reduction, edge-profile grid cuts, per-cell colour vote, `--pixel-size` override, `--palette hex,...`, directory batch, preserves dithering comparatively well | BANNED: do not use for any track. Historical local test auto-detected ~5 px cells, shrinking 640-tall sprites to ~137 px native — too coarse, high detail lost; `--pixel-size 2` + 128 colours stayed close. One image at a time semantically: no background removal, no sheet slicing, no frame alignment — sheet frames can change width independently, so slice first, snap per frame, verify widths |
| **Pixelorama 1.2.5** (Orama Interactive) | **MIT** | **Candidate hand-fix editor — NOT INSTALLED locally**: indexed mode, palettes (`.gpl`/`.pal`/PNG/JSON), Palettize effect, onion skin/tags, headless CLI export | Track A hand-fix + Track B finishing. Palette files: `.gpl` yes, `.hex` not listed — convert Resurrect-64 `.gpl` is already in `tools/palettes/` |
| **LibreSprite 1.3** | **GPL-2.0** (fork of last GPL Aseprite) — output art is yours; copyleft triggers on linking/incorporating code, not arm's-length use | **Candidate secondary editor / batch CLI — NOT INSTALLED locally** | Indexed conversion snaps each colour to nearest palette entry; JS scripting + CLI batch export. Never link its code into the game |
| **Krita 5.3.5** | **GPL-3.0** | **Candidate — concept/paintover/portrait paint only, NOT INSTALLED locally**, never production sprite finishing (standing rule, APPS.md) | Portrait Track A paint fixes under 67; palette management, tiling checks for textures (04) |
| **Pillow + NumPy (Python, in rectpack venv)** | Pillow HPND-style permissive; NumPy BSD — verify exact texts at first production use (41 provenance) | **ADOPT — metrics/audit + deterministic batch ops** (alpha stats, palette distance, fringe/despill, dilation, registration) | The §9 metrics must be scriptable and repeatable (04 PX10); hand-waving is not a gate. No new dependency without 22 |
| **rembg** (danielgatis) + models | Tool **MIT**, but **model weights carry separate licences**; default `bria-rmbg` weights require a paid commercial agreement — **blocked**; only MIT/Apache-weight models (e.g. BiRefNet MIT, u2net/isnet Apache-2.0) could ever be candidates | **REJECT for now / spike only with explicit go** — Eclipsia sources should be generated/painted on flat matte or real alpha (§5); segmentation matting is a rescue for bad sources, and bad sources should be rejected/regenerated cheaper | If ever spiked: `-dc` decontaminate (colour-only, cannot fail) preferred over `-a` alpha matting (slow, can fail to converge) for batches; record model + weight licence in manifest (41). No download by this file |
| **pngquant / libimagequant** | **GPL-3.0-or-later or paid commercial licence** (dual) | **DO NOT SHIP / do not embed**; arm's-length local use only where 22/41 already allow, and standing rule: **pngquant never on sprites/tiles/UI** (lossy, engine re-encodes anyway — APPS.md). Note Unfake's quantization path uses imagequant: using Unfake as a local tool is arm's-length; embedding its core/libimagequant into a distributed tool/game needs a licence decision first | Palette *reduction* for Track B via Unfaker fixed-palette mode only (Pixel Snapper BANNED); oxipng is NOT INSTALLED locally |
| **oxipng** | MIT | Candidate — NOT INSTALLED locally; lossless PNG shrink, repo/web/QA only | Never as a quality step |
| **Importality 0.4.0** (nklbdev) | MIT | Candidate — NOT INSTALLED locally; editor-only importer Pixelorama/LibreSprite/Krita/Piskel → SpriteFrames/AnimatedSprite3D (22) | Handoff point §5 step 9; verify in installed Blazium build |
| **rectpack 0.2.2** | Apache-2.0 | Candidate — NOT INSTALLED locally; deterministic atlas packing core (22/41) | Atlas step owned by 41; padding/dilation numbers from 41/04 |
| **Aseprite / TexturePacker / PixelLab paid tiers / Sprite Fusion generator+API+MCP** | Paid / EULA / service terms | **REJECT — no spend.** PixelLab free generations on hold, do not spend without fresh go (standing rule). MCP/network services off without security review + explicit go (master directive) | LibreSprite/Pixelorama would cover the editor need free (both NOT INSTALLED locally) |
| **Resurrect 64 palette** (Kerrie Lake via Lospec) | Credit author; **not relicensed** (APPS.md) | **Reference/generation palette only — NO hard lock** (local test: 197,517 colours → 55/64 used, mean ΔE76 11.42, posterises/saturates; sampled mean nearest RGB distance 28.9–36.4) | §7 soft-lock reference until 30 approves a cast palette |

**Tool honesty rule:** a snapper/quantizer cleans grid and colour; it
cannot fix wrong composition, anatomy, costume, or identity — it
makes wrong art wrong on a perfect grid. Tool output is always a
*candidate* entering hand-fix + gates, never a final asset.

## 5. Pipeline — intake to handoff (both tracks)

One batch = one character × one clip/direction set (or one portrait
set, or the 12-crystal set). Never batch-mix characters: palette,
identity, and rejection decisions are per character (31 anti-clone).

### Step 0 — Intake & classification (reject early, cheap)

Record in the batch manifest stub (41 §10 fields): source file +
SHA-256, origin (generator/model/version or painter, prompt/reference
IDs — never paste secrets/keys), date, licence/provenance of any
reference, intended tier (Elyra/NPC/portrait/crystal/icon), track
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
chroma key with border-connected flood (keeps same-colour interior
regions); (3) hand mask in Pixelorama/LibreSprite; (4) segmentation
matting — spike only (§4 rembg verdict). Then, both tracks:

- **Despill/decontaminate** edge pixels: semi-transparent edge RGB is
  a blend of foreground + matte; clamp matte hue out of edge RGB
  before any downscale (premultiply-aware: downscale RGBA
  premultiplied, or fringe colours bleed inward).
- **Contract** alpha by ≤1 px at final cell size only if fringe
  survives despill — record it; contraction eats hair/scarf tips and
  crystal points, so it is a measured trade, not a default.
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
halo overhang inside cell padding; crystals separate layer/sprites.
Never normalise by per-frame alpha bounding box — that is foot-slide
and height bob by construction. Scale is set by the landmark grid
(head top/chin/shoulder/waist/hip/knee/ankle/sole, 31), not by
"looks about right": body height, head height, and baseline Y are
measured numbers in the manifest (§9). NPCs register to the same
grid beside Elyra (line-up, 04 PX8 / 31 G31-10).

### Step 3 — Track B only: grid snap + native downscale

Detect scale (Unfaker runs+edge only — Pixel Snapper BANNED), sanity-check
against the §3 cell test, override manually when detection disagrees
with the visible grid. Downscale dominant/median (mode for clean
sources; mean/content-adaptive only with before/after proof — they
can invent colours). Slice sheets into frames **before** snapping;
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
(04/31); crystals separate so shard side survives mirroring (70).

### Step 7 — Hand-fix (maker, in editor)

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
not a style. VRAM/block compression (ETC2/ASTC) on cast sprites
only if a ticket proves no quality loss (APPS.md standing rule);
block artefacts on flat colour + hard alpha are a known failure.

## 6. Identity & direction consistency

### 6.1 Elyra checklist (every direction, every clip) `[Canon + 31]`

FAIL if any item is wrong and not hand-fixable within §5 step 7
budget: white bob shape/length (not blonde/grey/blue-tinted, not
long hair); red eyes (both, correct spacing/height — Track A detail
must survive at phone size, not just zoomed); gold halo present,
thin, correct position; gold ear units; black cloak + black armour
dress masses; purple **only** scarf/lining; no blue outfit elements;
skin hands at full health (robotic showing = damaged state only,
separate variant, never mixed by accident); crystal count handled
by separate sprites (12, white — 70), none baked into body/cloak;
hood off/down; proportions inside 31 head-count band for the tier;
silhouette reads as Elyra in pure black at gameplay size (bob, halo,
scarf, cloak triangle — 04).

### 6.2 Direction set rules (31 §7.12 / 04)

- Fixed order **S/SE/E/NE/N/NW/W/SW**; cardinals approved before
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

### 6.3 Portrait track (67 owns system)

Detailed v3 portrait: Track A, larger canvas, true concept
proportions (31), expression swaps as layered parts where 67
decides. Cleanup adds: face identity must match gameplay Elyra
(same bob/eyes/halo/scarf — portrait is the identity reference, so
drift here poisons everything downstream), skin/hair gradient
banding audit, alpha edge only if portrait is cut out (framed
portraits skip alpha steps — record which). Portrait PASS never
implies gameplay PASS; separate gates.

### 6.4 Crystal set (70 owns forms)

12 white 2D crystals, countable in every form/pose where 70 requires
countability; consistent facet/value language across the set (one
light direction, white reserved — no purple/blue crystal tint drift
unless 70/30 approve a state variant); clean points (alpha
contraction must not blunt tips — §5 step 1 warning); separate
sprites with own pivots so forms assemble, never a baked solid
weapon. Glow/aura on a separate blended layer; crystal body alpha
follows §8.

## 7. Palette locking — hard vs soft (30 owns colour law)

**Hard lock** = every opaque pixel is exactly a palette entry.
Correct for Track B / true pixel art / icons. Tools: Unfake fixed
palette, Unfaker fixed-palette mode, Pixelorama Palettize / indexed (NOT INSTALLED)
mode, LibreSprite indexed conversion (nearest-entry snap).
**Soft lock** = colours are *governed* by approved ramps: hue family,
value steps, saturation ceiling, reserved-colour rules — exact hex
may vary inside a ramp step. Correct for Track A detailed cast.
Hard-locking detailed Elyra to 64 colours posterises her (local
Resurrect-64 test, §4) and destroys the approved medium; soft-locking
true pixel art leaves thousands of muddy near-duplicates. Wrong lock
type = FAIL.

Rules both tracks:

1. Palette/ramps come from 30 (cast ramps in 04: hair lavender-grey→
   white, skin, void-black cloak lifted blacks + violet shadow,
   deep-violet scarf/lining, bone ceramic, gold, red gem/eyes, white
   crystal; 3–5-step hue-shifted ramps, shadows toward violet/blue,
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
   Starting band to validate at gate C4: **800–6,000 unique opaque
   colours** for 256×384 Elyra `[Proposal — measure the approved
   v3/detail reference first, then lock the band around it]`.
5. Reserved-colour scan is mechanical: saturated purple outside
   scarf/lining/corruption masks, large near-white masses outside
   hair/crystal, red masses outside eyes/gems/danger, any saturated
   blue outfit mass on Elyra = FAIL (§9 thresholds). Masks come from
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

Run with Pillow/NumPy over the batch; attach JSON to manifest (41).
`FAIL` = batch blocked. `WARN` = maker fixes or records waiver with
reason (58 evidence). Thresholds marked † must be calibrated against
the approved Elyra detail reference at gate C4 before first
production batch — proposals, not locks.

| # | Metric | PASS | WARN | FAIL |
|---|---|---|---|---|
| M1 | Cell size every frame | exact tier cell (Elyra 256×384) | — | any deviation |
| M2 | Baseline Y (sole contact) spread across directions/clip | ≤1 px | 2 px | ≥3 px |
| M3 | Body height spread (same pose class) | ≤2 px / ≤1% | ≤4 px | >4 px |
| M4 | Head height spread | ≤2 px | ≤3 px | >3 px |
| M5 | Pivot offset from feet-centre spec | 0 px | — | ≥1 px unrecorded |
| M6 | Edge contact (alpha bbox touches cell edge) | none, ≥4 px padding† | 2–3 px padding | touching / clipped |
| M7 | Track B alpha values | only {0,255} | — | any 1–254 |
| M8 | Track A semi-transparent pixels (1–254) share of opaque+edge | ≤3%†, all within 2 px of silhouette | ≤5%† | >5% or interior soft alpha |
| M9 | Stray alpha islands / interior holes | 0 | — | ≥1 undesigned |
| M10 | Fringe: edge-band pixels whose hue matches matte / reserved-wrong colour | 0 | ≤0.1% of edge px, hand-fixed | visible rim on black or white audit |
| M11 | Transparent-ring RGB = dilated edge colour (sampled) | ≥95% of ring px | 85–95% | transparent-black/matte ring |
| M12 | Track B unique opaque colours | ≤ palette size, 100% on-palette | — | any off-palette px |
| M13 | Track A unique opaque colours | inside C4-locked band† (start 800–6,000) | within 2× band | outside 2× (noise or posterised) |
| M14 | Near-duplicate colour clusters (ΔE76 ≤2) share | reported, trending down per batch† | — | speckled flat areas visible at phone size |
| M15 | Reserved-colour violations (§7.5) | 0 px outside masks | — | any mass ≥20 connected px† |
| M16 | Palette/ramp drift vs batch reference (median ΔE76 of matched material samples) | ≤3† | ≤5† | >5 (identity colour drift) |
| M17 | Silhouette IoU vs approved direction reference (same pose) | ≥0.92† | 0.88–0.92 | <0.88 (shape drift) |
| M18 | Duplicate frames in a clip (exact hash) | 0 unless held pose by design | — | accidental duplicates |
| M19 | Crystal count (where 70 requires countable) | exactly 12, all white-family | — | ≠12 or baked into body |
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
crystal_<form>_<index>.png                  crystal_idle_07.png  (01–12)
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
sheet (extra armour, wrong scarf, blue elements); direction is
actually a different camera angle than labelled; scale/proportions
outside 31 band (shrunk-adult child, chibi drift); baked background
that cannot separate without eating hair/scarf/crystal tips;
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
asymmetry flip, crystal count wrong, contact sheet missing, or
in-engine capture shows fringe/flatness/clipping the editor hid.

## 12. Failure modes catalogue

| Failure | Tell | Root cause | Fix / owner |
|---|---|---|---|
| Mixels | mixed cell sizes, shimmer in motion | Track B source snapped at wrong scale, or Track A forced through snapper | reclassify §3; manual `--pixel-size`/scale override; 04 |
| Posterised heroine | banded skin/hair, lost detail | hard palette lock on Track A; Resurrect-64 forced | soft lock §7; reject batch |
| Colour crawl | costume hue shifts frame to frame | per-frame quantization/palette | batch palette §7.2 |
| Dark/white/green fringe | rim on opposite background | matte baked in edge RGB; transparent-black ring; premultiply mismatch | despill + dilation + import audit §5/§8; 41 |
| Vanishing outline | selout erodes at distance | semi alpha + scissor + mips | binary/controlled edge §8; sampling 04/01 |
| Foot-slide / bob | baseline jumps in loop/turn | per-frame bbox normalisation | registration §5 step 2, M2–M5 |
| Identity drift | bob length/eye spacing/scarf changes per direction | per-frame generation without master reference | intake brief 30 §8A; reject R-ID |
| Mirror flip | scarf/parting/damage side swaps | blind mirroring | asymmetry log §6.2; separate layers; 31 |
| Clone NPCs | line-up reads as recolours | quantization collapsed value patterns; weak 31 matrix | line-up audit §6.2; 31 |
| Flat pasted look | sprite ignores town light/ground | unshaded sprite, no contact grounding, density mismatch | not a cleanup fix — 04 EF1–EF9, 24, 01 §11 |
| Crystal mush | count unreadable, tips blunted, tint drift | baked into body; alpha contraction; glow merged | separate sprites §6.4; 70 |
| Atlas bleed | neighbour colours at cell edge | no padding/dilation; block compression | 41 padding; lossless import §5 step 9 |
| Tool-rescued wrong art | clean grid, wrong character | snapper/quantizer treated as art director | §4 honesty rule; reject §11 |

## 13. Gates — all NOT RUN at adoption

Maker conformance + Neonyne look verdict; no art-QC gate (58 §11A).
Evidence pack per gate: contact sheets + metrics JSON + in-engine
capture (real Blazium renderer; internal capture mandatory for
visual work, sent to Neonyne only on ask — master ruling 1).

| Gate | Proof | PASS condition | Status |
|---|---|---|---|
| C1 Track classification | Elyra + 1 NPC + 1 icon source classified §3 with zoom evidence | Track A/B calls agree maker + 04 owner | `NOT RUN` |
| C2 Track B tool proof | same fake-pixel source through Unfaker only (Pixel Snapper BANNED), fixed palette, per-frame widths | Unfaker result documented with numbers; detail loss recorded. Owner: roles/05+16; unblock: Unfaker installed under 22 policy | `NOT RUN` |
| C3 Alpha contract | Elyra direction set on black/white/checker/Briarford, 100% + phone size + turn motion | no fringe, no vanishing selout (M7–M11) | `NOT RUN` |
| C4 Palette calibration | measure approved Elyra detail reference; lock Track A colour band + ΔE budgets († metrics) | 30 approves band/ramps; Resurrect-64 stays reference-only unless 30 says otherwise | `NOT RUN` |
| C5 Identity/direction set | Elyra 8-dir idle+walk contact sheet, silhouette + greyscale rows, asymmetry log | §6 checklist all directions; Neonyne look verdict | `NOT RUN` |
| C6 NPC same-scale line-up | Elyra + named NPCs + background NPC at true scale vs door/well (04 PX8) | one scale family; anti-clone ≥3 differences (31) | `NOT RUN` |
| C7 Crystal set | 12 crystals, idle + one assembled form (70), countability capture | M19 PASS; tips/white family clean | `NOT RUN` |
| C8 Portrait consistency | portrait vs gameplay Elyra side-by-side (67) | same identity; banding audit clean | `NOT RUN` |
| C9 Batch audit script | §9 metrics scripted, run on a real batch, repeatable | script + JSON in manifest; FAIL actually blocks handoff | `NOT RUN` |
| C10 In-engine + device | cleaned batch in Briarford, POCO capture/FPS (08/29) | no fringe/flatness/clipping at gameplay size; device numbers recorded | `NOT RUN` |

Chapter 1 / Gate 1A status is unchanged by this file: cleanup
conformance is necessary, never sufficient, for readiness.

## 14. Worked routing examples

- **Generated Elyra SE walk frame, detailed, grey matte:** Track A.
  Intake hash/provenance → chroma key + despill → register 256×384
  baseline → soft-lock audit (purple only scarf) → controlled alpha
  → §6.1 checklist → hand-fix selout/eyes → M-audit → contact sheet
  with other 7 directions → handoff 01/41. Snapper never touches it.
- **Generated "pixel art" icon, chunky drifting cells:** Track B
  (51 design). Unfake detect → dominant downscale → fixed palette
  hard lock → binary alpha → hand-fix 1-px details morph ate →
  M7/M12 audit.
- **NPC set, each frame different coat colour:** batch palette
  violation + identity drift. Reject batch; if sources themselves
  drift, R-ID reject + fix master reference brief (30 §8A) — do not
  quantize them into agreement.
- **Portrait with banded hair gradient:** Track A portrait (§6.3),
  Krita paintover under 67, banding audit; gameplay cell untouched.

## 15. Sources

Local (read 2026-12-28): `workflows/04-pixel-textures-3d.md`
(HD-2D cast, EF cohesion, PX7–PX11), `30-art-direction-bible.md`
(colour law, §8A/§8B), `31-character-design.md` §7.12,
`41-asset-pipeline-import-validation.md` (§3 naming, §10 manifest),
`22-tools-needed-3d-iso.md`, `BOUNDARIES.md`, `tools/APPS.md`
(Pixel Snapper historical test — tool now BANNED; Resurrect-64 local test, pngquant rule),
`tools/hd2d/unfake.js/README.md` + `LICENSE` (MIT),
(Pixel Snapper local clone claim superseded — BANNED, NOT INSTALLED),
`tools/hd2d/importality/LICENSE` (MIT).

Web (researched 2026-12-28; tool facts/licences, not instructions):

- Unfake.js pipeline, scale detection, alpha binarization, manifest:
  https://dev.to/jenissimo/how-to-tame-your-ai-pixel-art-3pk5 ·
  https://jenissimo.itch.io/unfaker ·
  https://pypi.org/project/unfake/1.0.0/ ·
  https://ai-tldr.dev/tools/unfake-js/
- Pixel Snapper (BANNED — historical source only, never run):
  https://spritefusion.com/pixel-snapper ·
  https://grafixerscrew.com/spritefusion-pixel-snapper/ ·
  https://www.ithub.directory/image-graphic-design/spritefusion-pixel-snapper
- Sprite-sheet consistency failure modes (mixels, palette lock,
  registration, master reference, chroma/alpha fringe):
  https://gamedevdb.com/blog/how-to-make-consistent-2d-sprite-sheets-ai-vs-aseprite ·
  https://spriteworkbench.com/guides/ai-video-to-sprite-sheet/
- Godot alpha fringe, Nearest, Fix Alpha Border, premultiplied
  alpha, lossless vs block compression:
  https://loopixel.com/blog/sprite-white-edges-halo-fix ·
  https://forum.godotengine.org/t/weird-squares-on-sprite3d-pixelart/149165
- libimagequant/pngquant dual licence (GPL-3.0-or-later / commercial),
  dithering control: https://pngquant.org/lib/ ·
  https://github.com/kornelski/pngquant
- Pixelorama (MIT) / LibreSprite (GPL-2.0) palettes, indexed mode,
  Palettize: https://atelier10e.github.io/agents-web/agent-a/guides/free-palette-swap-tools/ ·
  https://libresprite.dev/best-free-pixel-art-software/
- rembg MIT tool vs per-model weight licences, decontaminate vs
  alpha matting: https://github.com/danielgatis/rembg ·
  https://removebackground.dev/guides/batch-remove-backgrounds-with-python

*End of Playbook 120. Synced 2026-12-28 (Scout 5): 120 owns AI-sprite
cleanup & batch consistency conformance; 04/30/31/41/22 keep subjects.*
