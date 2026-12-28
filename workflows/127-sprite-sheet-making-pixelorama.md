# 127 — Sprite-Sheet Making with Pixelorama (Eclipsia)

> Locks: BOUNDARIES PB-D1–PB-D15 (HD-2D 256×384, RED telegraphs, gl_compatibility, Android-only).
> Owner: sprite-sheet making route — Pixelorama authoring (frames/tags/layers), sheet export, slicing, spritepacker atlas handoff. Contract = 121, cleanup = 120, timing/rig = 05, import/budgets = 41; those win on conflict. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = role 05; unblock = body evidence.

**Identity sync (2026-12-28, cycle 19):** LEDGER D24–D26 win — idle **0 floating crystals**, **no ear units, no chest/side core, blue segmented spine core on back (8 orbs as drawn, D25), purple scarf + inside lining (<15%)**, Dual = short pure-crystal daggers separate combat layer, Sword/Scythe paused. BOUNDARIES PB-D2/D4/D5 reconciled (123-Q1 document side done); any 12-shard/chest-core/ear-unit text below is paused/spec-ready or historical, never Ch1 production. State/look verdicts: `studio/CURRENT.md`.

**Latest locks (2026-12-28, LEDGER D24–D28; BOUNDARIES PB-D1–PB-D15):** blue/navy allowed; Elyra — **no ear units, no chest/side core, blue segmented spine core back upper-back→waist (8 orbs as drawn), purple scarf + inside lining (<15%), gloves kept, 0 floating idle crystals, Dual short pure-crystal daggers separate combat layer, Sword/Scythe paused**; **512×768 master → 256×384 cell, masters never resident**; **D27 no hard RAM cap (~512 MiB sprite / ~1.5–2 GB game guides, 12 GB class first)**; **residency adoption EXECUTED cycle 18, audit FAIL/G6 NOT PASS** (CURRENT); **D28 no borders/open soft gating**; Elyra merged candidate validator PASS, look NOT RUN/not final. Gates below stay NOT RUN until evidence runs.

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

- Input is either (a) frames already cleaned under 120 (Track A
  detailed cast default; Track B fake-pixel via **Unfaker only**)
  imported into Pixelorama for assembly/hand-fix, or (b) frames
  authored directly in Pixelorama at final cell size. Raw
  generation is never the shipped sprite (120 §1) — importing a
  raw generation into a `.pxo` does not clean it.
- **Track A (Elyra/NPC/android-flat softened portrait/dual-dagger detail):** Pixelorama is
  the frame/layer/tag organiser and 1× hand-fix surface. No grid
  snapping, no hard palette lock, no posterising detailed art
  into chunky pixels because the editor is a pixel editor
  (120 §3/§7). Soft palette lock to the 30/04 ramps.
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
  **512×768 master → 256×384 cell** (master canvas 512×768, shipped/
  sliced frames exact 256×384, **no borders** in either), NPC/enemy/
  elite **256×384**, small enemy 192×288, boss 384×512 (512×640
  huge-boss exception), dagger 64×96 `[Proposal]`. Feet
  origin (128, 368) on the 256×384 cell — sole line y=368 ±4 px,
  feet centre x=128 ±16 px design (121 §1); other tiers scale
  the pivot rule by cell height (121 §8).
- Author Elyra at the **512×768 master**, register/downscale to the
  **256×384 cell** by the 120 route (landmark grid, not per-frame
  bbox; no chunky nearest-neighbour posterising of Track A detail).
  Other tiers author at their final cell unless their ticket records
  a master. Export/slicing must land exact cell size (§5–§6).
- Project palette = the batch palette/ramp set from 30/04,
  identical for every frame/direction (120 §7.2 — per-frame
  palettes make colours crawl). Record palette file + hash in
  the manifest. **Normal palette**, blue/navy allowed (Elyra: no ear
  units, no chest core, blue segmented spine core (back, 8 orbs as drawn) back only, purple scarf + inside lining (<15%), gloves kept); reserved colours per 120 §7.5.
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
- **Layers** (top → bottom), same stack every frame:
  1. `overlay_asym` — unmirrored authored asymmetries (lining
     side, parting, weapon hand, damage side) composited over
     mirrored bodies (121 §2 mirror mechanism).
  2. `body` — the cast sprite itself. Mirroring flips this
     layer only, about cell centre-x; pivot x stays fixed.
  3. `glow` — only if the ticket authors glow in-sheet;
     default is a separate blended layer in-engine (121 §5/§6),
     never baked into `body`.
  4. `guide` — authoring only, excluded from export (§2).
- **Floating crystals/daggers never enter the body `.pxo`:**
  **no floating crystals** in idle; **short dual crystal daggers**
  are separate combat-layer sprites with own pivots/anchors
  (121 §5, production = 123). A crystal/dagger layer in a body file
  is a FAIL at review, however convenient for preview; preview with
  a reference image, export without it. PB 12-shard layers are the
  paused/spec-ready side, not sheet content.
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

Maker conformance (no art-QC gate, PB-D14; Neonyne look verdict
decides art):

- Onion-skin each clip: foot contact + head height register
  across the loop, sole line and pivot do not wander (120
  M2–M5 tolerances), no edge contact (≥4 px padding L/R/top).
- Turn test across tags: body/head height, baseline, light
  direction identical every direction; back view (`n`) still
  names the character; mirrored pairs checked against the
  asymmetry log (120 §6.2).
- Identity checklist per direction (120 §6.1 for Elyra: no ear units/chest core, spine back only, purple scarf + inside lining (<15%), gloves kept, no floating crystals, no borders; tier
  equivalent for NPC/enemy) at 100% **and** phone gameplay size
  — detail that only reads zoomed does not read.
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
# dagger/idle-0 validator target spec: 121 §9 check 6 (legacy --expect-shards 12 is stale, must not gate)
```

- Batch handoff runs **without** `--no-directions` (that flag is
  single-file/partial checks only, 121 §9 check 5). FAIL blocks
  packing; WARN = fix or recorded waiver (58 evidence).
- Known validator caveats, do not mis-cite: any navy/blue FAIL is
  stale (blue/navy allowed, normal palette; blue spine core back only
  may false-FAIL until the studio update lands), legacy shard-count
  checks must not require 12, and DMG overlay grouping is **not
  yet implemented** — overlay parts currently FAIL cell/direction
  checks and DMG4 files are not FAILed (121 §9 check 5 status).
  Until then DMG counts (10/28/33, zero DMG4 files) are a
  manifest/manual check, stated as such.
- Contact sheet from the sliced PNGs (all directions, silhouette
  row, greyscale row, black/white/checker/town rows, 120 §5
  step 9) + metrics JSON attach to the manifest. Fringe audit
  at 100% and phone size, in motion where the clip moves.
- Manifest per batch (120 §10 fields): character, tier, track,
  cell, `.pxo` hash, palette file+hash, source hashes/provenance,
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
  resources, manifest, contact sheet, known defects. Import
  settings (lossless, sampling/mipmaps, alpha-scissor body,
  `Fix Alpha Border` state) are 41/01's — sheet-making records
  what it produced, it does not choose import policy.
- **Residency adoption EXECUTED cycle 18 (audit FAIL/G6 NOT PASS, CURRENT)**, and residency is not atlas count
  (121 §7): per-state-group load/evict proof against 41/113 budgets
  is owed before production counts lock (NOT RUN); a packed atlas is
  not a perf PASS. 12 GB is an optimize target, no hard cap (124) —
  sheet-making records bytes, it does not hard-fail on 12 GB.

## 8. Failure modes

| Failure | Tell | Fix / owner |
|---|---|---|
| Direction swap | walk cycles sideways in-engine, validator green | tag/frame order broke §3 convention; re-export, fix tag map; manifest diff |
| Baked guide/border/crystal | baseline line, border/frame, or floating crystals/daggers in body PNGs | guide excluded + pixel-check (§2/§5); no borders; daggers separate combat layer, idle 0 (121 §5) |
| Posterised heroine | banded skin/hair after "pixel cleanup" | Track A forced through pixel habits; soft lock, reject batch (120 §12) |
| Copy-not-mirror | identical bytes across direction tokens | mirror body layer only + unmirrored overlay, or author it (121 §2) |
| Atlas bleed | neighbour colour at cell edge in-engine | shipped the authoring sheet, or padding/dilation skipped (§0/§7) |
| Timing flattening | clip plays flat-fps, holds lost | durations were preview only; restore 05/25 ms table |
| Cell drift | validator M1 FAIL, mixed sizes in clip | canvas/scale changed mid-batch; canvas = contract cell (§2) |
| Tool-rescued wrong art | clean sheet, wrong character | sheet-making ≠ identity fix; reject source (120 §11) |

## 9. Gates — NOT RUN

NOT RUN as of 2026-12-28; owner = role 05; unblock = evidence
named below. Maker conformance + Neonyne look verdict; no
art-QC gate (PB-D14). Chapter 1 / Gate 1A status unchanged.

- SS1 Export smoke: scratch `.pxo` (known cell/tags/frames) →
  headless spritesheet+JSON exit 0, sheet size and JSON rects
  verified, Pillow slice reproduces named PNGs byte-stable on
  re-run. Owner: role 05. NOT RUN.
- SS2 First real clip: one character × clip × 8 directions
  through §3–§7 — validator PASS (caveats §6 stated), contact
  sheet, spritepacker atlas with recorded pitch/occupancy,
  in-engine Briarford capture at gameplay size, Neonyne look
  verdict. Owner: role 05. NOT RUN.
- SS3 Scale proof: a full state group (e.g. Elyra idle+walk,
  80 frames → 3 atlases at 121 §7 pitch) packed and residency
  checked against 41/113 budgets; slicing/validation scripts
  independently code-QC'd (maker ≠ checker). Owner: role 05
  + 41. NOT RUN.

## 10. Sources

Local: `121-hd2d-sprite-cast-contract.md` (contract),
`120-ai-2d-sprite-cleanup-consistency.md` (cleanup/tracks),
`05-rig-animation.md` (timing/rig split), `41-asset-pipeline-import-validation.md`
(import/budgets), `tools/pixelorama.md` (commands/gotchas),
`tools/spritepacker.md`, `tools/unfaker.md`, `BOUNDARIES.md`
(PB-D1–PB-D15, Tool Status). Pixelorama 1.2.5 install record:
`~/workspace/tools/ENV.md` (outside repo).
