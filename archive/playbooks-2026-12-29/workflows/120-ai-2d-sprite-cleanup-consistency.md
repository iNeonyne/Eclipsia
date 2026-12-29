# 120 — AI 2D Sprite Cleanup & Consistency (Eclipsia)

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: AI 2D sprite cleanup + batch consistency conformance (Track A detailed default; Track B fake-pixel via Unfaker only). Cast contract/sizes/states = 121. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 120 maker; unblock = body evidence.

**MC-ready sync (2026-12-28, cycle 21):** blue allowed; **adult** Elyra, white bob, crimson eyes; **black dress, minimal gold; skirt panels sides/back only, no centre panel; black hems; bare upper arms; armoured thigh boots; idle A regal (exploration) / B ready (combat) / C gentle (dialogue)**; **full thin gold halo** (interior transparent; damages monotonically over the story, never heal/rest-repaired); **no ear units, no chest core/emblem**; **blue segmented spine core (8 orbs, upper-back→waist), back view only** (never front/side — LEDGER D25 locked refs, superseding D22 short/3-segment wording; no CURRENT cycle-21 superseding ruling); **purple scarf + inside lining only** (<15%, **no purple outlines/trim**); **black gloves with gold trim**; **0 floating crystals in idle A/B/C**; **short dual crystal daggers on a separate weapon layer — Idle-B exception: Idle B is the combat ready stance, both daggers HELD/gripped, one in each hand, on the weapon layer; Idle A/C weapon layer hidden/empty (held B daggers are not floating)**; validator idle-empty applies A/C only, B requires non-empty weapon layer + grip contact both hands; **512×768 master displayed as 256×384 cell, 8 directions guaranteed**; true separate layers **body / scarf-skirt / halo / core / weapon / effects**; **android-flat expressions early, softening later**; normal palette; **no map borders — soft gating only** (story locks/quest refusal/band scaling); **12 GB target, optimize, no hard RAM cap**; **Pixel Snapper BANNED — never use or recommend it; Unfaker allowed; Pixelorama sheet workflow (127)**. **Tier 2 100% done (simplified; 126 §4–§5) = validator no FAIL (WARN recorded as NOTE) + zero unwaived BLOCKERs + integrated (sole exception: a BLOCKER waived **by name by the user (Neonyne)** at escalation). Artist production PASS is that same zero-BLOCKER Tier 2 conformance check by a non-maker reviewer, not a separate check. User verdict only at keyframe / keyframe replacement / escalation (126 §4.1) — no per-batch user-final gate; showing the integrated set to Neonyne is a report, not a verdict ask. Any leg missing = <100%, not done.** Current state (`studio/CURRENT.md`, cycle 20): Elyra 8-dir/portrait/weapon candidates validator PASS, look NOT RUN, not integrated, not done; residency audit 15/15 hard PASS, static WARN vs ~512 MiB guide, G6 NOT PASS. Gates below stay NOT RUN until evidence runs.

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

## 1A. Keyframe Approval Workflow — production steps (canonical contract: 121 §0A)

Production order for Elyra cast art, replacing batch-first production
and per-frame taste redo loops: **make ONE good keyframe, get the
user's look verdict, freeze it as the style lock, then copy that
style/palette/proportions to all directions and animations.** 121
§0A is canonical; this section is how the maker runs it. Where older
text in this file implies taste/identity is re-judged on every
derivative frame, 121 §0A governs QC scope and redo decisions; the
identity locks are unchanged. Status: **NOT RUN** until the approval
packet is shown and the user's verdict on that exact version is
recorded.

1. **Make one keyframe only.** Elyra **Idle B (ready/combat), south
   (`s`), frame 0, 512×768 master displayed as 256×384 cell**. It
   must obey the standing locks: **white bob, red/crimson eyes, full
   thin gold halo (interior transparent), purple scarf + inside
   lining only (no purple outlines/trim), black dress with minimal
   gold, black gloves with gold trim, armoured thigh boots, blue
   spine core of 8 orbs running upper-back→waist, back view only,
   short dual crystal
   daggers HELD/gripped, one in each hand, on a separate weapon layer
   (Idle B combat ready stance), no floating crystals.** The
   spine core is correctly absent from the south keyframe; back-view
   derivatives must carry it exactly as locked. **Pixel Snapper is
   BANNED** — never use or recommend it; **Unfaker is allowed** where
   its track applies (§3–§4).
2. **Clean and register that frame only** (§5, Track A): alpha
   hygiene, true separate layers (body / scarf-skirt / halo / core /
   weapon / effects), cell/pivot/baseline registration. The §6.1
   identity checklist applies in full to the keyframe — this is the
   one frame judged on look/identity. **No batch before approval:**
   no other directions, no Idle A/C, no walk/attack/hurt set, no
   multi-direction contact sheet built to be QC'd or thrown away.
3. **Build the approval packet** — the full packet (126 §6) for the
   same exact keyframe version: the **512×768 master and the
   256×384 cell, each on dark and light backgrounds**, plus
   **phone-in-context** (true phone size in context), a
   **labelled enlargement**, and the **manifest**.
4. **Stop for the user's PASS/FAIL verdict — that verdict is the
   look gate.** FAIL: revise or replace the single keyframe only and
   resubmit a new packet; nothing else exists to redo. PASS: the
   look is approved; proceed to step 5. The packet is an early look
   gate, not a done/final claim.
5. **Freeze the style lock with SHA.** Record the **SHA-256** of the
   approved master and displayed cell, the verdict and date, and the
   frozen **palette** (ramps/swatches sampled from the approved
   frame), **proportions** (body/head height and landmarks), **line**
   (selout weight/style, edge treatment), and **registration**
   (cell, feet pivot, baseline, padding). Every derivative batch
   manifest cites explicitly **both** style-lock hashes: the
   **SHA-256 of the 512×768 master** and the **SHA-256 of the
   256×384 cell** (a single undifferentiated "style-lock SHA" does
   not satisfy this). Changing any frozen
   element = new keyframe version, new packet, new user PASS; never
   drift or re-decide the lock mid-batch.
6. **Produce derivatives by copying the lock.** All directions and
   animations (including Idle A/C — weapon layer hidden/empty there;
   Idle B keeps both daggers held/gripped on the weapon layer; pose
   changes by context, style does not) use the locked keyframe as the identity/style reference
   and its palette as the batch palette (§7); cleanup follows §5
   with the lock, not per-frame invention, as the target.
7. **Derivative QC = delta check against the locked keyframe only.**
   Compare palette, proportions/landmarks, line, and registration to
   the lock within §9 tolerances. Do not re-judge taste/identity per
   frame: that was decided at the keyframe PASS, and a conforming
   derivative with no objective break passes QC even if a reviewer
   would have chosen a different look. **FAIL only for objective
   breaks:** **clipping** (cell edge/padding), **alpha** (fringe,
   holes, stray islands), **feet anchor** (pivot/baseline/head-
   height drift, including loop/turn pop it causes), **layer
   separation** (baked halo/core/weapon/scarf-skirt/effects, floating
   crystals, daggers off their separate layer), **core/purple rule**
   (core front/side or not 8 orbs upper-back→waist in back view;
   purple beyond scarf + inside lining or any purple outline/trim),
   **grip contact** (attack or Idle B hand/grip gap or float; Idle B
   weapon layer empty/hidden is likewise a break — validator
   idle-empty applies Idle A/C only), and **halo
   interior** (filled/semi-transparent instead of transparent).
   **Severity — BLOCKER vs NOTE only (126 §5):** every objective
   break above (and any validator FAIL in the same check) is a
   **BLOCKER**; everything else — polish, minor unevenness, reviewer
   taste, every validator WARN — is a **NOTE**, logged and
   **non-blocking**, never promoted to a BLOCKER by agents. The
   check is run by a **non-maker reviewer**; **artist production
   PASS means exactly this Tier 2 conformance check ending with zero
   BLOCKERs** — the same check, not a separate gate and not an
   independent taste-QC gate. **Exactly 1 fix round, then
   escalation (126 §4.1):** a derivative batch gets **exactly 1 fix
   round on agent authority** (zero if already BLOCKER-free) —
   BLOCKERs → maker fixes only the failing frame/layer → non-maker
   reviewer re-checks the failed lines plus adjacent regression,
   once. No second agent-initiated fix round. If BLOCKERs still
   stand after that one round, **stop and escalate to Neonyne** with
   the batch side-by-side against the locked keyframe, failed lines
   and evidence labelled, in the full packet (master + cell, each
   dark/light, + phone-in-context + labelled enlargement +
   manifest; 126 §6), with options: **a named waiver from
   Neonyne** (the only acceptance exception — it names the exact
   BLOCKER(s), frame(s) and version waived, is recorded verbatim,
   and waives nothing unnamed; NOTEs need no waiver, never block,
   and are not an acceptance option) / one named change Neonyne
   directs / reject the derivative(s) / unlock and replace the
   keyframe; until that
   escalation verdict the batch is <100%, not done, and a change
   Neonyne directs there is executed once and re-checked on the
   affected lines, not a second agent fix round. §6.5 MC checks and
   §9 metrics are read through this step: judged in full at the
   keyframe, then lock-delta/objective conformance on derivatives.
   Never reopen the approved look or restart the batch for one
   objective break.
8. **Finish honestly.** A derivative set is **Tier 2 100% done
   when, and only when: validator no FAIL (every WARN recorded as a
   NOTE) + zero unwaived BLOCKERs + integrated** (121 §0A.5;
   126 §4–§5). The sole exception: a BLOCKER waived **by name by the user (Neonyne)** at escalation — recorded verbatim by exact
   BLOCKER(s)/frame(s)/version, finding left on record, never
   reclassified to NOTE and never converting a validator FAIL to
   PASS; no agent/coordinator waiver exists, and a waived BLOCKER
   does not retroactively become an artist production PASS.
   **Artist production PASS is that same zero-BLOCKER Tier 2
   conformance check by a non-maker reviewer (step 7)** — not a
   separate check, not maker self-check, not an independent
   taste-QC gate. NOTEs (including WARNs) are logged and do not
   block. Any leg missing = under 100%, not done. **The user
   verdict gates only the keyframe, a keyframe replacement, or a
   step-7 escalation — no per-batch user-final gate.** Showing the
   integrated set to the user is a **report, not a verdict ask or
   gate**; no internal redo loop reopens the approved look.

## 2. Eclipsia context the pipeline must serve `[Canon/Proposal]`

- **Engine/target:** Blazium 0.9.149 / GDScript, mobile-only Android,
  isometric HD-2D (2D cast in 3D world), POCO X6 Pro 5G test target.
  60 FPS design target. Device proof is NOT RUN until run on device.
- **Elyra gameplay:** detailed **256×384 cell** (04, supersedes the
  128×160 hero proposal for Elyra [superseded — current cell 256×384]), visible body 300–364 px (121 §1), **8 directions guaranteed** (16 stretch only after 8 validates), **512×768 master displayed as 256×384 cell** (masters never resident), no sprite frame/border baked into master/cell and **no map borders — soft gating only** in-world, **no floating crystals in idle A/B/C**; weapon = **short dual crystal daggers** on a separate weapon layer, never baked into the body; **Idle-B exception: Idle B (combat ready stance) both daggers HELD/gripped, one in each hand, on the weapon layer; Idle A/C = none shown, weapon layer hidden/empty**. True separate layers: **body / scarf-skirt / halo / core / weapon / effects** (§6.5).
- **Portrait:** **android-flat expressions early, softening later** as she
  becomes more human (early = flatter/more android, later = softened;
  never reverse the arc), detailed 2D, **locked** (PB-D10, never
  3D-render), **no border/frame** around the portrait; detailed v3 portrait is a separate, larger asset
  (67 owns the system); never upscale the field head, never downscale
  the portrait into the gameplay cell and call it done (31).
- **NPCs:** same scale family as Elyra — one landmark grid, one
  baseline/pivot rule, no mixed character scales in one town (31
  §7.12). NPC/enemy cell tiers + state sets = 121 §3/§8 (contract).
- **Elyra identity (locked base, Neonyne verdict can still reject):**
  **adult** proportions (never child/chibi/shrunk-adult), short **white bob**, **crimson eyes**, **full thin gold halo**
  (interior transparent; damages monotonically over the story, never
  heal/rest-repaired), **no ear units**, **black dress, minimal gold; skirt sides/back only, no centre
  panel; black hems; bare upper arms; armoured thigh boots**, **purple scarf + inside lining only (<15%; no purple outlines/trim)**,
  **no chest core/emblem, no side core** — **blue segmented spine core
  (8 orbs, upper-back→waist), back view only**,
  **black gloves with gold trim** intact at full health; glove
  tears reveal more robotic parts when damaged — full-health version first.
- **Normal palette / reserved colours (30 §4):** normal palette is allowed — do not force a restricted palette or posterise Track A; white = sanctuary/Elyra hair/dagger crystal;
  saturated purple = corruption + Elyra **scarf + inside lining (<15%)**; red =
  danger/crimson eyes/gems; blue = Elyra's segmented spine core (8 orbs, upper-back→waist, back view only) where identity is concerned. **Blue/navy
  allowed** on every tier (§9 M15 / 121 §9); blue alone is never a violation
  (validator D21: blue/navy reported as metrics only, never FAIL; a
  validator build that FAILs blue is defective — report it, never
  repaint blue away to satisfy it).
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

For Elyra (512×768 master displayed as 256×384 cell), named NPCs at same scale, android-flat-early/softening-later portraits, dual crystal daggers as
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
Unfaker only (§4) — Pixel Snapper is BANNED (never use/recommend). Output resolution is a property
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
Pixel Snapper is BANNED — never use or recommend it; no command, cross-check, or gate may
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
with feet-centre pivot and shared baseline (04/31); skirt/scarf/
halo overhang inside cell padding; no sprite frame/border; daggers on the
separate weapon layer (Idle B: both daggers held/gripped there;
Idle A/C: weapon layer hidden/empty), no floating crystals in
idle A/B/C. Register each true
layer (body/scarf-skirt/halo/core/weapon/effects) to the same pivot —
registration of the composite alone does not prove the layers register.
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
`workflows/tools/unfaker.md`; Pixel Snapper BANNED, never use/recommend) — sanity-check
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
otherwise), palette file used, manifest (locked-keyframe
SHA-256 master **and** SHA-256 cell cited explicitly for every
derivative batch, source hash, track, tool + version + settings,
metrics, gate results), contact sheet (all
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
budget: adult proportions; white bob shape/length (not blonde/grey/tinted, not
long hair); **no ear units; no chest core/emblem, no side core; blue segmented spine core (8 orbs, upper-back→waist), back view only** (absent from front and side views; present in back views running upper-back→waist); crimson eyes (both, correct spacing/height — Track A detail
must survive at phone size, not just zoomed); **full thin gold halo** at
the current story stage (full early, damaging over the story),
interior transparent (§6.5), correct position; black dress (minimal gold),
skirt sides/back only with no centre panel, black hems, bare upper
arms, armoured thigh boots, separating from dark
backgrounds (§6.5); purple **scarf + inside lining only (<15%; no purple outlines/trim)**; blue allowed, normal palette;
**black gloves with gold trim** intact at full health, never skin hands (robotic showing
through glove tears = damaged state only,
separate variant, never mixed by accident); **no floating crystals** (idle A/B/C = 0 floating shown); **short dual crystal daggers** on separate weapon layer, none baked into body/dress — **Idle-B exception: B (combat ready) both daggers HELD/gripped, one in each hand; A/C weapon layer hidden/empty**;
idle pose is the correct context variant (A exploration / B combat-ready with daggers held /
C dialogue, §6.2); no sprite frame/border; 512×768 master displayed as
256×384 cell; true separate layers body/scarf-skirt/halo/core/weapon/
effects, none baked into another (§6.5); proportions inside 31 head-count band for the tier;
silhouette reads as Elyra in pure black at gameplay size (bob, halo,
scarf, dress/skirt triangle — 04).

### 6.2 Direction set rules (contract = 121 §2; identity 31 §7.12)

- Fixed order **S/SE/E/NE/N/NW/W/SW**; subset states are the
  121 §3 exception only (death/down `s`, interact/talk
  `s/se/sw`, work authored dirs) — every other state full set;
  cardinals approved before
  diagonals; diagonals get hero attention (iso screen time); back
  view must still name the character (hair/dress/scarf/posture).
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
- Idle A/B/C are three context poses (A regal/exploration, B ready/
  combat, C gentle/dialogue), each 8-dir; **Idle-B exception: B is
  the combat ready stance with both short crystal daggers
  HELD/gripped, one in each hand, on the weapon layer; A/C weapon
  layer hidden/empty; 0 floating crystals in A/B/C.** Cleanup
  registers all three
  to the same pivot/baseline/head height and checks A↔B↔C transitions
  for pop. One pose cleaned does not pass the other two.
- Animation frames: foot contact + head height registration per
  loop (no random jitter), one pivot for the whole clip, frame
  order/timing recorded; duplicate-frame and edge-contact checks
  (bbox touching cell edge = clipping risk in atlas/engine).

### 6.3 Portrait track (67 owns system; detailed 2D locked PB-D10)

Detailed v3 portrait (never 3D-render): Track A, larger canvas, true concept
proportions (31), expression swaps as layered parts where 67
decides. Cleanup adds: face identity must match gameplay Elyra
(adult, same white bob/crimson eyes/full thin halo, no ear units, no chest core/emblem, purple scarf + inside lining only (<15%; no purple outlines/trim), black dress minimal gold, bare upper arms where cropped, black gloves with gold trim — android-flat expressions early, softening later, no border; portrait is the identity reference, so
drift here poisons everything downstream), skin/hair gradient
banding/softening audit, alpha edge on the borderless cut-out (no framed/bordered portrait variant). Portrait PASS never
implies gameplay PASS; separate gates.

### 6.4 Dual crystal daggers (anchors/layer = 121 §5; production = 123)

**No floating crystals** — idle A/B/C shows none floating.
**Idle-B exception:** Idle B is the combat ready stance — both
short crystal daggers are **HELD/gripped, one in each hand, on
the weapon layer**; Idle A/C weapon layer is **hidden/empty**.
Weapon = **short dual
crystal daggers** (exactly the pair, combat + Idle B ready layer
only — never Idle A/C), consistent
facet/value language (one light direction, dagger crystal white-family,
never purple; blue is Elyra's segmented spine core (8 orbs, upper-back→waist, back view only), not
dagger tint); hand grip contact on every attack and Idle B frame (§6.5 — fingers
wrap the grip, no gap/floating dagger); clean points (alpha contraction must not blunt tips —
§5 step 1 warning); separate sprites/layer, never baked into the body.
Glow/aura on the separate effects layer; dagger body alpha follows §8.
The PB-D2 12-shard route is the paused/spec-ready side (D24/D26), not a
cleanup target here.

### 6.5 MC-ready cycle-21 FAIL checks (known FAILs — encode, never waive silently)

Each check is PASS/FAIL per direction/clip at master **and** displayed
256×384 cell size; a FAIL blocks handoff and the asset stays
<100%, not done: a FAIL here is a BLOCKER (step 7), and Tier 2
100% done needs validator no FAIL (WARN = NOTE recorded) + zero
unwaived BLOCKERs + integrated (§1A step 8; 126 §4–§5; sole
exception: a BLOCKER waived by name by the user at escalation) — no per-batch
user-final gate. Record method + evidence in the manifest.

| # | Check | PASS requires | FAIL tell |
|---|---|---|---|
| MC1 | **Halo interior transparent** | Full thin gold ring at the current story stage (full early → story damage, monotonic, never heal/rest-repaired); interior alpha = 0 except where hair/body legitimately overlaps in front; sampled interior pixels prove it | Filled disc/glow disc, semi-transparent interior wash, thick/broken-at-start ring, halo baked into body/hair layer |
| MC2 | **Attack + Idle B hand grip contact** | Both daggers: gloved fingers wrap the grip with visible contact/overlap (and contact shading) in every attack and Idle B (combat ready) frame/direction; Idle B weapon layer non-empty with both daggers held/gripped (validator idle-empty applies Idle A/C only, where the weapon layer must be hidden/empty); weapon layer toggled off/on proves the hand still reads as gripping | Gap between hand and grip, dagger floating beside/through fingers, grip hidden so contact cannot be verified, Idle B weapon layer empty/hidden or either dagger missing, weapon shown in Idle A/C |
| MC3 | **Hurt seams / damage read** | Hurt frames read at cell/phone size: android seams + left-chassis damage reveal + glove tears/gold joints are legible, consistent side/placement across hurt frames, distinct from story halo damage | Seams vanish at display size, random/migrating cracks, damage reads as dirt/telegraph, halo damage used as HP damage (or vice versa) |
| MC4 | **True separate layers, not baked** | body / scarf-skirt / halo / core / weapon / effects are separate layers/files: toggling/hiding/moving each leaves no baked copy, hole, or ghost in the others; core back-view only (8 orbs, upper-back→waist; absent front/side), weapon combat + Idle B ready only (Idle-B exception: B both daggers held/gripped on weapon layer; Idle A/C weapon hidden/empty), effects (glow/trail) off the body; layers recomposite to the approved composite | Any of halo/core/weapon/scarf-skirt/effects painted into body (or each other), underpainting holes, composite-only delivery |
| MC5 | **Walk/idle sequence continuity** | Loop closes (last→first) with no pop: foot contact, baseline/head height, scarf-skirt sway phase, halo position and facing progress continuously; turn between directions does not jump scale/pivot; held duplicates recorded as held | Foot-slide/bob, phase reset at loop point, direction pop, unrecorded duplicate stall, transform-only motion passed off as authored poses |
| MC6 | **Dark-background separation** | Black outfit separates from pure black, darkest interior and dark town captures at phone size: limbs, skirt/scarf masses and silhouette edge read via value lift/rim/selout — never via purple outline/trim | Body merges into background, only face/halo/scarf visible, separation that only works on checker/white |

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

1. Palette/ramps come from 30 (cast ramps in 04: white hair, skin,
   black dress lifted blacks, purple scarf + inside lining only
   (<15%; no purple outlines/trim), minimal dress gold, crimson eyes, white
   dagger crystal, blue segmented spine-core glow (8 orbs, upper-back→waist, back view only); normal palette, 3–5-step hue-shifted ramps, shadows toward violet (blue/navy allowed, PB-D4),
   highlights toward warm key). Cleanup never invents a ramp.
2. **Batch palette, not per-frame palette.** Quantizing each frame
   independently makes colours crawl between frames/directions.
   Derive/approve one palette (Track B) or ramp set (Track A) for
   the whole batch, apply identically, record palette file + hash.
3. Dithering: **off** by default in quantization (Floyd–Steinberg
   noise crawls on moving cloth, 04); deliberate sparse dither only
   where 04 allows (large dress/scarf gradients) and hand-placed.
4. Colour count is a report, not a target to game: Track B hero
   24–40 colours incl. outline `[Proposal, 04]`; Track A report
   unique colours + near-duplicate clusters (colours within ΔE76
   ≤2 of each other `[Proposal]`) — a detailed sprite with 40k
   unique colours is uncleaned noise; one with 200 is posterised.
   Starting band to validate at gate C2: **800–6,000 unique opaque
   colours** for 256×384 Elyra `[Proposal — measure the approved
   v3/detail reference first, then lock the band around it]`.
5. Reserved-colour scan is mechanical: saturated purple outside
   scarf/inside-lining/corruption masks, and any purple outline/trim, large near-white masses outside
   hair/dagger-crystal, red masses outside eyes/gems/danger, any saturated
   blue/navy mass is allowed on any tier (normal palette; Elyra's spine core glows
   blue spine core (8 orbs, upper-back→waist), back view only — §9 M15). Masks come from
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
thresholds, same PASS/WARN/FAIL. **Validator idle-empty rule:
idle-empty/idle-0-empty applies to Idle A/C only (weapon layer
hidden/empty there); Idle B requires a non-empty weapon layer
with both daggers held/gripped, one in each hand, with grip
contact — an empty/hidden Idle B weapon layer or missing grip
is FAIL. 0 floating crystals applies to idle A/B/C (held B
daggers are not floating).**
`FAIL` = BLOCKER, batch blocked (§1A step 7). `WARN` = NOTE
recorded with reason, non-blocking (§1A step 8; 126 §5). Thresholds marked † must be calibrated against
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
| M15 | Reserved-colour violations (§7.5) | 0 px outside masks (blue allowed, normal palette — purple scarf + inside lining only (<15%; no purple outlines/trim); spine core 8 orbs upper-back→waist, back view only) | — | reserved mass ≥20 connected px† outside masks, any purple outline/trim, **every tier** (121 §9); blue alone never FAILs (validator D21 metrics-only) |
| M16 | Palette/ramp drift vs batch reference (median ΔE76 of matched material samples) | ≤3† | ≤5† | >5 (identity colour drift) |
| M17 | Silhouette IoU vs approved direction reference (same pose) | ≥0.92† | 0.88–0.92 | <0.88 (shape drift) |
| M18 | Duplicate frames (exact hash) | 0 unless held pose by design (recorded) | same-direction duplicate (held pose?) | identical bytes across direction tokens (copy, not mirror) or unrecorded accidental duplicates |
| M19 | Floating crystals / daggers | idle A/B/C 0 floating; Idle A/C weapon layer hidden/empty (validator idle-empty, A/C only); Idle B (combat ready) + combat exactly short dual crystal daggers HELD/gripped both hands, separate non-empty weapon layer | — | any idle floating crystal, weapon shown in Idle A/C, Idle B weapon empty/hidden or ≠2 held/gripped daggers, ≠2 daggers in combat set, or baked into body |
| M20 | File hygiene | PNG lossless, straight alpha, naming §10, manifest complete | — | JPEG, missing provenance/manifest |
| M21 | Halo interior (MC1) | interior alpha 0 (designed overlap excepted), full thin ring at story stage | — | filled/semi interior, thick or pre-broken ring |
| M22 | Grip contact (MC2) | both hands contact-wrap grips, every attack and Idle B frame/dir; Idle B weapon layer non-empty (idle-empty = A/C only) | — | any gap/floating/unverifiable grip, Idle B weapon empty/hidden |
| M23 | Hurt read (MC3) | seams/left-chassis/glove-tear legible at 256×384, consistent across frames | legible only zoomed | illegible/migrating at display size |
| M24 | Layer separation (MC4) | 6 true layers toggle clean, recomposite exact | — | baked layer, hole/ghost, composite-only |
| M25 | Sequence continuity (MC5) | idle/walk loops close, no pop/slide/phase reset | recorded held pose | loop pop, foot-slide, unrecorded stall |
| M26 | Dark separation (MC6) | black outfit reads on black/darkest captures at phone size | reads on dark town, weak on pure black (NOTE recorded) | merges into dark background |

Metrics are one leg only: validator no FAIL (WARN = NOTE recorded,
non-blocking) does not by itself make a batch done — zero unwaived
BLOCKERs + integrated are also required (§1A step 8) — and metrics never
reopen the keyframe look verdict (126 §4–§5).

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
track, cell, **locked-keyframe SHA-256 of the 512×768 master and
SHA-256 of the 256×384 cell, both cited explicitly on every
derivative batch**, palette file+hash, source hashes+provenance, tool
names+versions+settings (exact flags/thresholds), metrics JSON,
gate results, asymmetry log, mirror map, hand-fix notes, known
defects, maker, date. A batch without a manifest does not exist
for handoff purposes (41 §10).

## 11. Rejection rules — when cleanup must stop

Reject the **source** (regenerate/repaint; do not clean harder) when:
identity checklist (§6.1) fails beyond hand-fix budget; anatomy/
hands/face melted or duplicated; costume design differs from 31
sheet (centre skirt panel, white/grey hem lining, covered upper arms, non-armoured legs, child proportions, purple beyond scarf + inside lining or any purple outline/trim, ear units present, chest core/emblem or side core present, spine core not D25 extent (8 orbs, upper-back→waist, back view only), skin hands/gloves missing, halo interior filled, layers baked together); direction is
actually a different camera angle than labelled; scale/proportions
outside 31 band (shrunk-adult child, chibi drift); baked background
that cannot separate without eating hair/skirt/dagger tips;
wrong idle context pose (A/B/C) labelled as another;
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
| Dagger mush / floating crystals | pair unreadable, tips blunted, tint drift, idle A/C crystals/weapon appear, Idle B daggers missing/floating | baked into body; alpha contraction; glow merged; PB shard route used as target | separate weapon layer §6.4; idle A/B/C 0 floating, A/C weapon hidden/empty, B both daggers held/gripped (validator idle-empty A/C only) |
| Atlas bleed | neighbour colours at cell edge | no padding/dilation; block compression | 41 padding; lossless import §5 step 9 |
| Tool-rescued wrong art | clean grid, wrong character | snapper/quantizer treated as art director | §4 honesty rule; reject §11 |
| Halo disc / baked layers | filled halo interior; weapon/halo/core won't toggle | composite painted as one image | MC1/MC4 §6.5; reject or re-layer from source, never fake-toggle |
| Floating grip / loop pop / dark merge | dagger beside fingers; walk jumps at loop; black body lost on dark bg | per-frame generation, no sequence/dark audit | MC2/MC5/MC6 §6.5 contact sheets in motion + dark captures |

## 13. Gates — NOT RUN
NOT RUN as of 2026-12-28; owner = 120 maker (bullets below); unblock = evidence named below.

Tier 2 conformance by a non-maker reviewer (artist production
PASS = zero BLOCKERs, §1A step 7) and Tier 2 100% done =
validator no FAIL (WARN = NOTE recorded) + zero unwaived BLOCKERs
(sole exception: a BLOCKER waived by name by the user at
escalation) + integrated (§1A step 8; 126 §4–§5);
Neonyne's verdict gates keyframe / replacement / escalation only,
no per-batch user-final gate (PB-D14).
Evidence: contact sheets + metrics JSON (121 validator) +
in-engine capture (real Blazium renderer).

- C1 Track + alpha: Elyra+NPC+icon classified §3; direction set
  clean on black/white/checker/town at 100% + phone size
  (M7–M11 PASS). Owner: 120 maker. NOT RUN.
- C2 Palette + identity: §1A keyframe PASS + frozen style lock
  (SHA-256 master + SHA-256 cell, both cited explicitly in every
  derivative batch manifest) before any derivative batch, derivative QC conformance-to-lock
  only (§1A step 7); Track A colour band locked from that approved
  keyframe; Elyra 8-dir idle+walk §6.1 all directions, idle A/B/C 0 floating crystals, Idle A/C weapon hidden/empty + Idle B (combat ready) both short dual crystal daggers HELD/gripped on the separate weapon layer, as in combat (M15/M19; validator idle-empty A/C only, B requires non-empty weapon + grip), MC1–MC6 (§6.5) PASS, zero unwaived BLOCKERs (artist production PASS = non-maker Tier 2 conformance at zero BLOCKERs, §1A step 7; sole exception: a BLOCKER waived by name by the user at escalation; exactly 1 fix round then escalation if BLOCKERs stand), integrated — Tier 2 100% done = validator no FAIL (WARN recorded as NOTE) + zero unwaived BLOCKERs + integrated (§1A step 8; 126 §4–§5); showing the integrated set to Neonyne is a report, not a verdict gate, no per-batch user-final. Elyra direction approved / validator no FAIL alone does not pass C2. Owner: 120
  maker + 30 palette. NOT RUN.
- C3 Batch + engine: §9/121 validator run on a real batch blocks
  handoff on FAIL; cleaned batch in Briarford capture, no
  fringe/flatness/clipping at gameplay size. Owner: 120 maker,
  independent code QC for validator. NOT RUN.

Chapter 1 / Gate 1A status is unchanged by this file.

## 14. Worked routing examples

- **Generated Elyra SE walk frame, detailed, grey matte:** Track A.
  Intake hash/provenance → chroma key + despill → register 256×384
  baseline → normal-palette/soft-lock audit (purple scarf + inside lining only (<15%; no purple outlines/trim), blue allowed) → controlled alpha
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
