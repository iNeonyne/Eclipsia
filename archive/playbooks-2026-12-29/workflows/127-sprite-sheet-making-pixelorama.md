# 127 — Sprite-Sheet Making with Pixelorama (Eclipsia)

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: sprite-sheet making route — Pixelorama authoring (frames/tags/layers), sheet export, slicing, spritepacker atlas handoff. Contract = 121, cleanup = 120, timing/rig = 05, import/budgets = 41; those own their subjects. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = role 05; unblock = body evidence.

**MC-ready sync (2026-12-28, cycle 21):** blue allowed; **adult** Elyra, white bob, crimson eyes; **black dress, minimal gold; skirt panels sides/back only, no centre panel; black hems; bare upper arms; armoured thigh boots; idle A regal (exploration) / B ready (combat) / C gentle (dialogue)**; **full thin gold halo** (interior transparent; damages monotonically over the story, never heal/rest-repaired); **no ear units, no chest core/emblem**; **blue segmented spine core (8 orbs, upper-back→waist), back view only** (never front/side — LEDGER D25 locked refs, superseding D22 short/3-segment wording; no CURRENT cycle-21 superseding ruling); **purple scarf + inside lining only** (<15%, **no purple outlines/trim**); **black gloves with gold trim**; **0 floating crystals in idle A/B/C**; **short dual crystal daggers on a separate weapon layer — Idle-B exception: Idle B is the combat ready stance, both daggers HELD/gripped, one in each hand, on the weapon layer; Idle A/C weapon layer hidden/empty (held B daggers are not floating)**; validator idle-empty applies A/C only, B requires non-empty weapon layer + grip contact both hands; **512×768 master displayed as 256×384 cell, 8 directions guaranteed**; true separate layers **body / scarf-skirt / halo / core / weapon / effects**; **android-flat expressions early, softening later**; normal palette; **no map borders — soft gating only** (story locks/quest refusal/band scaling); **12 GB target, optimize, no hard RAM cap**; **Pixel Snapper BANNED — never use or recommend it; Unfaker allowed; Pixelorama sheet workflow (127)**. **Keyframe model (121 §0A canonical): Tier 1 = one user-approved locked keyframe** (Elyra: Idle B ready/combat — combat ready stance, both daggers HELD/gripped on the weapon layer, Idle A/C weapon hidden/empty — `s`, frame 0, 512×768 master → 256×384 cell; approval packet + user PASS/FAIL, then style/palette/proportions/line/registration frozen with SHA-256). **Tier 2 = every sheet/derivative copies the locked style** — only pose/direction/state change. **No extra per-sheet artist-PASS leg and no per-sheet user-final leg:** artist production PASS *is* the Tier 2 conformance check below, recorded by a **non-maker** (the sheet maker's own §4/§6 runs are self-checks, not a PASS) — same check, not a further leg. Taste/identity are decided once at Tier 1 and never re-judged per sheet; **user verdict only** on keyframe / replacement keyframe / standing-BLOCKER escalation after the 1 fix round. Tier 2 QC (126 §4–§5) is conformance only, findings classified **BLOCKER** (objective break: clipping, alpha, feet anchor, layer separation, core/purple rule, grip contact, halo interior, validator FAIL) vs **NOTE** (non-blocking; validator WARN = NOTE, recorded, never blocks or triggers a redo). BLOCKERs get **exactly 1 fix round**, then non-maker re-check; a BLOCKER still standing is **escalated to the user** side-by-side vs the locked keyframe — **only the user may waive a named BLOCKER** there (recorded by name as waived, never reclassified to NOTE, never converting a validator FAIL to PASS); no agent/coordinator waiver, no silent extra redo loops, no taste re-litigation. Every manifest cites the **keyframe SHA** (master + cell) and the **palette sampled from the locked keyframe**. Changing any frozen style element = new Tier 1 keyframe + new user PASS. **A sheet/batch is done when validator has no FAIL (WARN = NOTE), zero BLOCKERs remain after the 1 fix round, and it is integrated in-engine** in the real scene/dialogue (not an evidence folder, contact sheet, authoring sheet or offline composite) — no further artist/user leg (sole exception to "zero": a BLOCKER waived **by name by the user** at escalation, finding left on record, so zero *unwaived* BLOCKERs). Current state (`studio/CURRENT.md`, cycle 20): Elyra 8-dir/portrait/weapon candidates validator PASS, Tier 1 keyframe approval NOT RUN (no locked keyframe yet), not integrated; residency audit 15/15 hard PASS, static WARN vs ~512 MiB guide, G6 NOT PASS. Gates below stay NOT RUN until evidence runs.

## 0. Verdict

One repeatable route from cleaned/authored frames to a validated
shipping atlas: **Pixelorama `.pxo` (authoring) → headless
spritesheet + JSON export → Pillow slice to named PNGs → 121
validator → `godot_universal_spritepacker` atlas → 41/01 import.**
Pixelorama 1.2.5 is installed (`tools/pixelorama.md`); it fills
the paint/frame-editor gap 120 §5 step 7 recorded ("no paint
editor installed") without changing any contract: cell, pivot,
directions, states and counts stay 121's, cleanup tracks stay
120's, clip timing/markers stay 05/25's. This file owns only the
sheet-making delta between them. BOUNDARIES ownership/Tool Status
registration done in BOUNDARIES/README/ROUTER 2026-12-28.

Two different "sheets" — never conflate them:

| Sheet | Made by | Purpose | Ships? |
|---|---|---|---|
| Authoring sheet | Pixelorama `--spritesheet --json` | review, contact sheet, slicing source | No |
| Shipping atlas | `godot_universal_spritepacker` (padding 4, no trim) | AtlasTexture/SpriteFrames in Blazium | Yes, via 41 |

Shipping the Pixelorama sheet directly skips the 4 px padding +
2 px alpha dilation and per-state-group packing 121 §7 requires —
atlas bleed by construction (120 §12). Always re-pack.

## 1. Inputs and track discipline

- **Tier gate:** derivative sheet production (Tier 2) starts only after the Tier 1 keyframe is user-approved and locked (121 §0A); before that, Pixelorama work is confined to the single keyframe itself — no batch built up to be QC'd or thrown away. Tier 2 input is either (a) frames already cleaned under 120 (Track A
  detailed cast default; Track B fake-pixel via **Unfaker only**)
  imported into Pixelorama for assembly/hand-fix, or (b) frames
  authored directly in Pixelorama at the tier canvas (§2: Elyra
  512×768 master → 256×384 cell; other tiers at their cell). Raw
  generation is never the shipped sprite (120 §1) — importing a
  raw generation into a `.pxo` does not clean it.
- **Track A (Elyra/NPC/portrait — android-flat expressions early,
  softening later —/dual-dagger detail):** Pixelorama is
  the frame/layer/tag organiser and 1× hand-fix surface. No grid
  snapping, no hard palette lock, no posterising detailed art
  into chunky pixels because the editor is a pixel editor
  (120 §3/§7). Palette = sampled from the locked Tier 1 keyframe (header); 30/04 ramps apply only insofar as they match that sampled palette — never re-pick colours per sheet.
- **Track B (icons, deliberately pixel-grid variants):** Unfaker
  detect/snap/downscale/quantize first (`tools/unfaker.md`),
  then Pixelorama at native 1× with the batch palette hard-locked.
  **Pixel Snapper is BANNED** (PB-D13) at every step — mention
  only as banned. **Aseprite is paid and NOT installed** (trial
  cannot save); LibreSprite NOT installed, superseded
  (`tools/libresprite.md` historical). No ticket may name them
  as a step.
- One batch = one character × one clip (120 §5). Never mix
  characters in a `.pxo`: palette, asymmetry log and rejection
  decisions are per character.

## 2. Project setup — canvas is the contract cell

- Canvas = exact 121 tier cell, never "about right": Elyra
  **512×768 master displayed as 256×384 cell** (master canvas 512×768,
  shipped/sliced frames exact 256×384, no sprite frame/border in
  either; in-world no map borders — soft gating only), NPC/enemy/
  elite **256×384**, small enemy 192×288, boss 384×512 (512×640
  huge-boss exception), dagger 64×96 `[Proposal]`. Feet
  origin (128, 368) on the 256×384 cell — sole line y=368 ±4 px,
  feet centre x=128 ±16 px design (121 §1); other tiers scale
  the pivot rule by cell height (121 §8).
- Author Elyra at the **512×768 master**, register/downscale for display
  as the **256×384 cell** by the 120 route (landmark grid, not per-frame
  bbox; no chunky nearest-neighbour posterising of Track A detail).
  Other tiers author at their final cell unless their ticket records
  a master. Export/slicing must land exact cell size (§5–§6).
- Project palette = the **palette sampled from the locked Tier 1
  keyframe** (121 §0A.3), identical for every frame/direction
  (120 §7.2 — per-frame palettes make colours crawl). Record the
  sampled palette file + hash **and the keyframe SHA (master +
  cell)** in the manifest; a sheet whose palette was not sampled
  from the cited keyframe is a BLOCKER, not a style choice. **Normal palette**, blue allowed (Elyra: white bob,
  crimson eyes, full thin gold halo, no ear units, no chest
  core/emblem, no side core, blue segmented spine core (8 orbs,
  upper-back→waist) back view only, purple scarf + inside lining only (<15%; no purple
  outlines/trim), black gloves with gold trim); reserved colours
  per 120 §7.5.
- Guides: pivot cross, sole line, head-height line as a guide
  layer while authoring. Guides are **deleted or hidden in the
  export copy** and the exported sheet is pixel-checked for
  guide colour (§6) — a baked guide fails colour/alpha audit.

## 3. Frames, tags, layers — the `.pxo` convention

One `.pxo` per **character × clip**, frames **direction-major**
in the fixed 121 order `s se e ne n nw w sw` (16-dir stretch
inserts its tokens only after the full 8-dir set validates,
121 §2), frame index ascending inside each direction. Frame
counts per state/tier are 121 §3's table — this file does not
recount them (Elyra base set 293 body frames + 71 DMG overlay
parts, 121 §4/§8).

- **Tags:** one tag per direction, named `<clip>_<dir>`
  (`walk_s`, `walk_se`, …), covering exactly that direction's
  frames. Subset states tag only their subset (Elyra death/down
  `s`; interact/talk `s/se/sw`; work/routine authored dirs —
  121 §3 exception); a missing tag is missing content, not a
  fallback. Tag names are the slicing key (§5), so a renamed or
  overlapping tag is a defect, not a preference.
- **Layers — true separate layers, never baked:** canonical stack
  **body / scarf-skirt / halo / core / weapon / effects**, same named
  layers every frame/direction (depth sublayers allowed, e.g.
  behind-body vs front weapon; compositing order recorded per
  direction, 121 §5). `overlay_asym` (unmirrored asymmetries: lining
  side, parting, weapon hand, damage side) is an authoring sublayer
  composited over mirrored bodies; `guide` is authoring-only,
  excluded from export (§2). Mirroring flips the body layer only,
  about cell centre-x; pivot x stays fixed. Toggling/hiding/moving
  any canonical layer must leave no baked copy, hole, or ghost in
  the others, and the layers must recomposite to the Tier 2
  composite copying the locked keyframe style (MC4 below; look
  approval is Tier 1 only, no per-sheet verdict) — a flattened composite is a preview, never
  the delivery.
  - `body` — outfit/skin/hair/gloves (black gloves, gold trim); no
    halo, core, weapon, scarf-skirt, or effects painted in.
  - `scarf-skirt` — purple scarf + inside lining only (no purple
    outlines/trim) and skirt masses, sway authored here.
  - `halo` — full thin gold halo at its story stage (damages over
    the story, never heal/rest-repaired), **interior transparent**.
  - `core` — blue segmented spine core, **8 orbs, upper-back→waist,
    back view only**; empty/absent in front and side views, never
    chest/side.
  - `weapon` — **short dual crystal daggers, combat + Idle B
    ready only**. **Idle-B exception: Idle B is the combat ready
    stance — both daggers HELD/gripped, one in each hand, on the
    (non-empty) weapon layer; Idle A/C weapon layer
    empty/hidden; 0 floating crystals in idle A/B/C** (held B
    daggers are not floating). Validator idle-empty applies
    A/C only; B requires non-empty weapon + grip contact. Own
    pivots/anchors (121 §5, production = 123); may live in its own
    `.pxo`/files but is delivered/composited as the weapon layer,
    never baked into body. Preview composites are labelled preview.
  - `effects` — glow/trail/aura, separate blended layer, off body.
- **DMG overlays** (Elyra DMG1–DMG3, 121 §4) are their own
  part files/`.pxo` set grouped by stage/part in the manifest
  (10/28/33 parts), composited unmirrored over DMG0 base frames
  — never baked stage frames, never an idle/walk set per stage,
  and **no DMG4 file exists** (pulse-only). Enemy/boss damage
  overlays follow 121 §4's separate rule.
- **Held poses:** a deliberate duplicate frame stays a duplicate
  in the timeline and is recorded as a held pose in the manifest
  (validator: same-direction duplicate = WARN; identical bytes
  across direction tokens = FAIL copy-not-mirror, 121 §9).
  Timing is authored as uneven holds in the 05/25 ms/marker
  table — Pixelorama frame durations are preview only, never
  the authoritative timing, and flat-fps export is a review
  failure (05 §16E.4). Combat markers (`windup_start` …
  `cancel_open`, 05) live in the manifest table, not in tags.

## 4. Authoring checks while in Pixelorama

Tier 2 conformance QC against the locked keyframe only (header;
126 §4–§5; no taste/identity re-judging, PB-D14). In-Pixelorama
runs by the sheet maker are self-checks; the Tier 2 record that
counts — **artist production PASS at zero BLOCKERs, the same check
and not an extra leg** — is made by a **non-maker**. Every finding
is classified **BLOCKER** (objective break, header list) or
**NOTE** (non-blocking observation, incl. validator WARN);
BLOCKERs get exactly **1 fix round** then non-maker re-check (a
standing BLOCKER escalates; only the user may waive it by name),
NOTEs are recorded and never block:

- Onion-skin each clip: foot contact + head height register
  across the loop, sole line and pivot do not wander (120
  M2–M5 tolerances), no edge contact (≥4 px padding L/R/top).
- Turn test across tags: body/head height, baseline, light
  direction identical every direction; back view (`n`) still
  names the character; mirrored pairs checked against the
  asymmetry log (120 §6.2).
- Identity checklist per direction (120 §6.1 for Elyra: white bob,
  crimson eyes, full thin halo, no ear units, no chest core/emblem,
  no side core, spine core (8 orbs, upper-back→waist) back view only, purple scarf + inside
  lining only (<15%; no purple outlines/trim), black gloves with
  gold trim, no floating crystals (idle A/B/C; Idle B both daggers
  held/gripped on weapon layer, Idle A/C weapon hidden/empty),
  no sprite frame; tier equivalent
  for NPC/enemy) at 100% **and** phone gameplay size — detail that
  only reads zoomed does not read.
- **MC-ready cycle-21 checks in Pixelorama (known FAILs, 120 §6.5 /
  121 §9.7):** (1) **halo interior transparent** — sample interior
  alpha with halo layer soloed, no disc/wash; (2) **attack + Idle B hand
  grip contact** — zoom every attack and Idle B (combat ready)
  frame, both gloved hands contact-wrap grips, Idle B weapon
  layer non-empty with both daggers held/gripped (validator
  idle-empty A/C only; Idle A/C weapon hidden/empty), toggle
  weapon layer to verify; (3) **hurt
  seams/damage read** at displayed cell size, consistent
  side/placement across hurt frames; (4) **true separate layers**
  body/scarf-skirt/halo/core/weapon/effects — toggle/hide/move
  each, no baked copy/hole/ghost, recomposite exact; (5) **walk/
  idle sequence continuity** — play loops incl. last→first and
  direction turns, no pop/slide/phase reset (onion-skin +
  playback, not stills only); (6) **dark-background separation**
  — preview black outfit on pure black/darkest town at phone
  size, silhouette/limbs read without purple outline/trim.
  Any objective FAIL here = **BLOCKER** (1 fix round, header);
  anything short of an objective break is a **NOTE**. Neither
  reopens the Tier 1 look.
- Hand-fix budget is a rejection signal (120 §5 step 7/§11):
  if >~25% of silhouette/face needs redrawing in Pixelorama,
  the source is rejected (`R-ID` etc.), not heroically repainted
  into a different character and called sheet-making.

## 5. Export and slicing

```sh
PX=~/workspace/tools/bin/pixelorama
# Authoring sheet + JSON (user args after `--`; see tools/pixelorama.md)
$PX --headless --quit -- elyra_walk.pxo --spritesheet --json --output sheet/elyra_walk_sheet.png
```

- Record the exact invocation + Pixelorama version (1.2.5, from
  the install record — `--version` answers as Godot, see tool
  file) in the manifest. Optional flags (`--frames`, `--scale`,
  `--split-layers`, `--export`) are install-record claims until
  smoked on a scratch `.pxo`; `--scale` stays 1 for cast —
  scaled export breaks the cell contract.
- Verify before slicing: exit 0 **and** sheet dimensions =
  expected grid × cell, JSON frame count = tag frame counts
  summed, no guide colour present. Headless shader `ERROR:`
  lines with exit 0 are known-harmless (tool file); a missing
  or wrong-size output is a FAIL regardless of stderr.
- **Slice with Pillow** (scripted, repeatable) using the JSON
  rects — or the known fixed cell grid if JSON rects disagree,
  after recording which was trusted and why. Output naming is
  120 §10's instantiation of 41 §3, lowercase snake_case, no
  version numbers in asset names:

  ```text
  <character>_<clip>_<dir>_<frame>.png   elyra_walk_se_03.png
  npc_<name>_<clip>_<dir>_<frame>.png    npc_maren_walk_n_02.png
  elyra_dagger_<l|r>_<state>_<frame>.png  elyra_dagger_l_attack_01.png
  ```

  Directions exactly `s se e ne n nw w sw`; frames zero-padded
  2-digit. Mirrored frames keep the direction they serve plus
  `mirror_of` + overlay list in the manifest (121 §2).
- Slicing must not trim, rescale or re-centre: every PNG is the
  full cell with pivot intact. Alpha dilation/despill state is
  whatever 120 recorded — slicing does not redo it; if dilation
  is still owed it happens as a scripted Pillow step on the
  sliced PNGs and is recorded (one of dilation vs Blazium
  `Fix Alpha Border`, verified which, 120 §5 step 1).

## 6. Validation — before anything packs

```sh
python3 tools/studio/sprite_validator.py --tier elyra --json cleaned/   # repo root; 121 §9
# idle-0-floating (A/B/C) + validator idle-empty (Idle A/C only; Idle B requires non-empty weapon layer, both daggers held/gripped) + dual-dagger checks: 121 §9 checks 6-7 (any legacy 12-shard expectation is defective, must not gate)
```

- Batch handoff runs **without** `--no-directions` (that flag is
  single-file/partial checks only, 121 §9 check 5). Validator
  **Validator FAIL = BLOCKER** (blocks packing/done; 1 fix round,
  then non-maker re-check); **validator WARN = NOTE** (recorded in
  the manifest, non-blocking, no redo). **Only the user may waive
  a named BLOCKER**, at standing-BLOCKER escalation after the fix
  round; a waiver records the known defect as waived — it never
  converts a FAIL/BLOCKER to PASS and agents may not reclassify a
  BLOCKER to NOTE to reach done. Validator-clean alone is not
  done: done also needs zero (unwaived) BLOCKERs + integrated
  in-engine (header).
- Known validator caveats, do not mis-cite: blue is allowed, normal
  palette, metrics-only never FAIL (validator D21 — a build FAILing
  blue is defective, report it, never repaint); idle-0-floating
  is enforced for idle A/B/C and **validator idle-empty applies
  to Idle A/C only (weapon layer hidden/empty there); Idle B
  (combat ready stance) requires a non-empty weapon layer with
  both short crystal daggers HELD/gripped, one in each hand,
  with grip contact — empty/hidden Idle B weapon or missing
  grip = FAIL, weapon shown in Idle A/C = FAIL**; no check may
  require 12 idle shards; DMG overlay grouping is **not
  yet implemented** — overlay parts currently FAIL cell/direction
  checks and DMG4 files are not FAILed (121 §9 check 5 status).
  Until then DMG counts (10/28/33, zero DMG4 files) are a
  manifest/manual check, stated as such.
- Contact sheet from the sliced PNGs (all directions, silhouette
  row, greyscale row, black/white/checker/town rows, 120 §5
  step 9) + metrics JSON attach to the manifest. Fringe audit
  at 100% and phone size, in motion where the clip moves.
- Manifest per batch (120 §10 fields): character, tier, track,
  cell, **Tier 1 keyframe SHA (master + cell) + verdict/date**,
  `.pxo` hash, **palette sampled from that keyframe** (file+hash),
  source hashes/provenance, non-maker Tier 2 BLOCKER/NOTE record (= artist production PASS at zero BLOCKERs) + fix-round outcome + any user-named BLOCKER waiver,
  Pixelorama version + exact export invocation, tag→frame map,
  asymmetry log, mirror map, timing/marker table (05/25),
  metrics JSON, gate results, known defects, maker, date.
  A batch without a manifest does not hand off (41 §10).

## 7. Atlas packing and handoff

```sh
~/workspace/tools/bin/godot_universal_spritepacker \
  --source_directory cleaned/ \
  --spritesheet_path atlas/elyra_walk \
  --godot_sprites_directory godot_sprites/ \
  --godot_resource_directory res://textures/ \
  --sprite_padding 4 --disable_trimming
```

- Pack per character × state group into ≤2048×2048 atlases
  (121 §7 pitch/occupancy maths: 256×384 at pitch 264×392 =
  35 frames/atlas; record actual pitch/occupancy in the
  manifest and recompute if the packer differs). No rotation
  for cast frames; trimming OFF unless the ticket proves pivot
  offsets are preserved (`tools/spritepacker.md`).
- Order is fixed: Unfaker (Track B) → 120 cleanup → Pixelorama
  assembly/export → slice → validate → pack. pngquant never on
  cast sprites/atlas; oxipng lossless only for repo copies
  (121 §7, `tools/oxipng-pngquant.md`).
- Handoff to 01/41: atlas + Godot AtlasTexture/SpriteFrames
  resources, manifest, contact sheet, known defects. Handoff is
  not done and asks no user verdict: done is validator no FAIL
  (WARN = NOTE) + zero BLOCKERs after the 1 fix round + integrated
  in-engine (header), with artist production PASS being the
  non-maker Tier 2 record itself. Import
  settings (lossless, sampling/mipmaps, alpha-scissor body,
  `Fix Alpha Border` state) are 41/01's — sheet-making records
  what it produced, it does not choose import policy.
- **Residency adoption EXECUTED cycle 18; cycle-20 audit 15/15 hard
  PASS, static WARN vs guide, G6 NOT PASS (CURRENT)**, and residency is not atlas count
  (121 §7): per-state-group load/evict proof against 41/113 + D27 guides
  (~512 MiB sprite guide, no hard RAM cap; over-guide = WARN/
  optimization debt) is owed before production counts lock
  (NOT RUN); a packed atlas is not a perf PASS. **12 GB target, optimize, no hard RAM cap** (D27/124) —
  sheet-making records bytes, it does not hard-fail on 12 GB.

## 8. Failure modes

| Failure | Tell | Fix / owner |
|---|---|---|
| Direction swap | walk cycles sideways in-engine, validator no FAIL | tag/frame order broke §3 convention; re-export, fix tag map; manifest diff |
| Baked guide/border/crystal/layer | baseline line, sprite frame, floating crystals, or halo/core/weapon/scarf-skirt/effects baked into body PNGs | guide excluded + pixel-check (§2/§5); no sprite frame (map: soft gating only); true separate layers, weapon combat + Idle B ready only (Idle-B exception: B both daggers held/gripped on non-empty weapon layer; Idle A/C hidden/empty; validator idle-empty A/C only), idle A/B/C 0 floating (121 §5, MC4) |
| Halo disc / floating grip / dark merge | filled halo interior; dagger beside fingers; black body lost on dark preview | MC1/MC2/MC6 §4 checks at displayed size on dark backgrounds |
| Posterised heroine | banded skin/hair after "pixel cleanup" | Track A forced through pixel habits; soft lock, reject batch (120 §12) |
| Copy-not-mirror | identical bytes across direction tokens | mirror body layer only + unmirrored overlay, or author it (121 §2) |
| Atlas bleed | neighbour colour at cell edge in-engine | shipped the authoring sheet, or padding/dilation skipped (§0/§7) |
| Timing flattening | clip plays flat-fps, holds lost | durations were preview only; restore 05/25 ms table |
| Cell drift | validator M1 FAIL, mixed sizes in clip | canvas/scale changed mid-batch; canvas = contract cell (§2) |
| Tool-rescued wrong art | clean sheet, wrong character | sheet-making ≠ identity fix; reject source (120 §11) |
| Style/palette drift from keyframe | sheet colours/proportions/line differ from locked keyframe | BLOCKER; re-copy sampled palette/style from cited keyframe SHA, 1 fix round (§2/§6) |
| Taste re-litigation per sheet | reviewer re-judges face/costume/identity on a conforming sheet | not a finding: decided at Tier 1 (121 §0A, 126 §3–§4); record as NOTE at most, never blocks; escalation waives named BLOCKERs only, never taste |
| Maker self-PASS / agent waiver | sheet maker records artist production PASS for own sheet, or a BLOCKER is waived/reclassified to NOTE without the user | invalid record: Tier 2 PASS is by a non-maker; named-BLOCKER waiver only by the user at escalation (header/§6) |

## 9. Gates — NOT RUN

NOT RUN as of 2026-12-28; owner = role 05; unblock = evidence
named below. User verdict only on Tier 1 keyframe / replacement
keyframe / standing-BLOCKER escalation (121 §0A, 126 §4.1; named-
BLOCKER waiver only by the user), then Tier 2 BLOCKER/NOTE
conformance by a non-maker with 1 fix round — that record at zero
BLOCKERs *is* artist production PASS, **no extra per-sheet artist
leg and no per-sheet user-final leg** (PB-D14). Chapter 1 / Gate
1A status unchanged.

- SS1 Export smoke: scratch `.pxo` (known cell/tags/frames) →
  headless spritesheet+JSON exit 0, sheet size and JSON rects
  verified, Pillow slice reproduces named PNGs byte-stable on
  re-run. Owner: role 05. NOT RUN.
- SS2 First real Tier 2 clip: one character × clip × 8 directions
  copying the locked keyframe through §3–§7 — validator no FAIL
  (FAIL = BLOCKER, WARN = NOTE; caveats §6 stated), MC1–MC6 with
  zero BLOCKERs after the 1 fix round (or user-named waiver at escalation), contact sheet,
  spritepacker atlas with recorded pitch/occupancy, manifest
  citing keyframe SHA + sampled palette, in-engine Briarford
  capture at gameplay size, **integrated**. That is sheet-done
  (validator no FAIL/WARN = NOTE + zero BLOCKERs after the 1 fix
  round + integrated; artist production PASS = the non-maker
  Tier 2 record, same check not an extra leg); there is **no
  per-sheet user-final leg** — the look was approved once at
  Tier 1, and only a standing BLOCKER escalates to the user.
  Owner: role 05. NOT RUN (also blocked until Tier 1 PASS).
- SS3 Scale proof: a full state group (e.g. Elyra idle+walk,
  80 frames → 3 atlases at 121 §7 pitch) packed and residency
  checked against 41/113 + D27 guides (no hard RAM cap); slicing/validation scripts
  independently code-QC'd (maker ≠ checker). Owner: role 05
  + 41. NOT RUN.

## 10. Sources

Local: `121-hd2d-sprite-cast-contract.md` (contract), `126-art-agent-review-protocol.md` (§3 Tier 1, §4–§6 Tier 2/severity/packet),
`120-ai-2d-sprite-cleanup-consistency.md` (cleanup/tracks),
`05-rig-animation.md` (timing/rig split), `41-asset-pipeline-import-validation.md`
(import/budgets), `tools/pixelorama.md` (commands/gotchas),
`tools/spritepacker.md`, `tools/unfaker.md`, `BOUNDARIES.md`
(PB-D1–PB-D15, Tool Status). Pixelorama 1.2.5 install record:
`~/workspace/tools/ENV.md` (outside repo).
