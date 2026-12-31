# Eclipsia character pipelines — MC / NPC split (canonical summary)

Candidate only. This doc splits character sprite production into two
pipelines under one owner-locked standard. It does not lock any art:
every character still needs independent QC ≥85 visual + ≥85 style,
in-engine 1080p proof, POCO proof, and the owner's look verdict.
Maker never self-QCs. Candidate ≠ done. Nothing here is committed by
virtue of being written.

**Concept gate (owner 2026-12-31):** per character, concept art must
be shown to the owner and the owner verdict recorded BEFORE any
character build (sprite/model/animation production). No verdict =
STOP at the gate — concept work/showing only, do not build. Elyra
is the exception: her concept is already shown/existing, gate
satisfied for Elyra only. Every new NPC/enemy stops at this gate.

- **MC (hero) pipeline:** [MC-PIPELINE.md](../../tools/sprite-workflow/MC-PIPELINE.md)
- **NPC pipeline:** [NPC-PIPELINE.md](../../tools/sprite-workflow/NPC-PIPELINE.md)
- **Locked standard (authority):** [CHARACTER-SPRITE-STANDARD.md](CHARACTER-SPRITE-STANDARD.md)
  — owner-locked 2026-12-31; on any conflict the standard wins over both
  pipeline docs and over this summary.
- **Tools:** `~/workspace/tools/sprite-workflow/` (`character_pipeline.py`,
  `sprite_pipeline.py`, `engine/`), `~/workspace/tools/sprite-tool/`,
  `rd_mimic.py` in `~/workspace/custom-skills/retro-diffusion-mimic/scripts/`
- **Research basis:** `~/workspace/your_files/sprite-pipeline-research/README.md`
  (2026-12-31) and `~/workspace/your_files/128px-64color-research/README.md`

## 1. The split in one paragraph

One look, two scopes. The **MC pipeline** makes the hero to the full
standard: 320 frames, combat/cast included, hand-corrected normals, hero
shader. The **NPC pipeline** makes everyone else at **exactly the same
size, proportions, cell, palette, outline, directions and shadow**, with
animation scope tiered down (named 144, background 96) and cost controlled
by shared bases + palette swaps. The split exists so a town is affordable
without NPCs shrinking or changing style next to Elyra — the failure the
owner lock ("NPCs same 128px standard") was made to prevent.

## 2. Decision table

| Question | MC hero | Named NPC | Background NPC |
|---|---|---|---|
| Pipeline doc | MC-PIPELINE.md | NPC-PIPELINE.md | NPC-PIPELINE.md |
| Scaffold tier | `--tier hero` | `--tier npc_named` (alias `npc`) | `--tier npc_background` |
| Height / proportions | 128px hair-to-feet, 4 heads | **same** | **same** |
| Cell / anchor | 160×160, anchor (80,144) | **same** | **same** |
| Directions | **8, all drawn, no mirror** | **same** | **same** |
| Animations/dir | idle4 walk8 run8 attack6 cast6 hurt2 death6 | idle4 walk8 talk6 | idle4 walk8 |
| Frames/dir × dirs | 40 × 8 = **320** | 18 × 8 = **144** | 12 × 8 = **96/base** |
| Playback | 24fps timeline holds | same holds for idle/walk | same |
| Palette | 64 game palette, char ~34 | 64 game palette, char ~24–34 | 64 game palette, clean swappable ramps |
| Outline | 1px dark | same | same |
| Normal + spec-in-alpha | yes, hand-corrected | yes, derived + corrected if close-up | yes, derived; shared across pure recolour variants |
| Shadow | ellipse, runtime | same | same |
| Reuse | none — unique | unique design | **shared base + palette swaps** |
| Engine material | hero shader (bands/spec/rim/flash) | hero shader or StandardMaterial fallback | fallback acceptable if shader cost matters |
| Draws/character | 2 (quad + shadow) | 2 | 2 (crowds = MultiMesh, separate decision) |
| QA gates | A–G, strict 320/320 | A–G, strict 144/144 | A–G per base **and per variant**, strict 96/96 |

Enemy is a pre-existing fourth tier (`--tier enemy`, idle4 walk8 attack6
hurt2 death6 = 208) outside this split; it follows the same standard and
the same 8-dir rule if/when produced.

## 3. ⚠ Directions decision — 8 drawn, both pipelines, no exceptions

Owner lock: **8 directions, all drawn, no mirroring, for characters — and
NPCs at the same standard.** Both pipelines therefore keep 8 dirs for the
hero, named NPCs, and background NPCs alike.

- **Fewer directions or mirroring would break the lock.** 4-dir NPCs,
  5-drawn-plus-mirror heroes, mirrored background townsfolk: none of these
  is a tier, an optimisation, or a temporary state in either pipeline.
  Asymmetry (Elyra's scarf/cape/halo/weapon side; an NPC's satchel, apron
  tie, hair parting) must stay on the correct side in every facing, and
  `validate` FAILs exact flip pairs. Repainting a flip to pass the machine
  gate is still a lock violation.
- Partial direction sets are **proof only** (non-strict validate, partial
  pack, smallest-proof subsets). A character is complete at 8 drawn dirs
  or it is a candidate-in-progress — never "done with fewer dirs".
- **Changing this needs an explicit owner decision**, priced with §5.
  Nobody — maker, QC, or orchestrator — drops or mirrors dirs to save time
  and reports it as pipeline efficiency. If the cost ever forces the
  conversation, the owner gets the table and decides; until then the lock
  stands and production plans around it (tiering + reuse, §5).
- Consequence: camera yaw is locked at **45°** with classic iso
  ~35° elevation ortho (owner go iso, 2026-12-31; high 55° top-down
  not chosen). The 8 drawn facings are correct for that one authored
  yaw; yaw movement makes facing lie. Character proofs are framed
  at 35/45, Fixed-Y billboard, readability judged there.

## 4. Shared vs different

### Shared (one standard, one toolset, one gate chain)

- **Spec:** 128px hair-to-feet, 4 heads (head 32px, same landmarks),
  160×160 cell, anchor (80,144), baseline y=144, binary alpha, Nearest,
  1080p internal, ellipse runtime shadow, 1px dark outline.
- **Palette:** one locked 64-colour game palette; characters draw ~20–34
  of it (hero ~34); shared across all frames/dirs of a character, never
  per-frame; hue-shifted ramps, hard bands, no dither/gradients.
- **Method:** concept art reference only → identity anchors + cut list +
  canon check (scaffold `anchors.md` template) → 8-dir turnaround masters
  → animation → deterministic cleanup → pack → engine → QA. Automated
  tools assist; they never create the redraw, dirs, or poses.
- **Tools:** `character_pipeline.py` (`scaffold`/`clean`/`validate`/
  `pack`/`report`; palette-swap/base support being added — interim manual
  method in NPC-PIPELINE.md §7), `sprite_pipeline.py` (single-image chain,
  pass `--height 128`), `rd_mimic.py` (grid-snap/palette lock),
  `sprite_tool.py` (inspect/clean/slice/pack/gif/palette/normal/validate).
- **Engine:** `engine/` quad + Fixed-Y billboard (not AnimatedSprite3D —
  no normal slot), `atlas.json` contract (cell/anchor/`pixel_size 0.0125`/
  fps/holds/pivots), direction hysteresis, frame-progress preservation,
  24fps holds, ellipse shadow quad, `import_presets.md` (Nearest, lossless,
  mipmaps off, Detect-3D compression OFF).
- **Timing:** identical idle/walk holds across pipelines (walk
  3,2,3,2,3,2,3,2 = 20 ticks = 0.83s) so hero and NPC cadence match.
- **QA:** strict machine validate, temporal GIF proof (never one still),
  IQC ≥85+85 by a non-maker, owner look verdict final, in-engine 1080p
  picture, POCO proof. 70–84 = usable candidate only; <70 = redo.

### Different (where the split actually is)

- **Animation scope:** hero 7 anims incl. run/attack/cast/hurt/death;
  named NPC swaps combat for talk; background NPC idle/walk only. Scope
  additions (e.g. a named NPC who must run in a cutscene) are priced per
  animation × 8 dirs + normals and recorded — never borrowed silently.
- **Uniqueness vs reuse:** hero and named NPCs are one-off designs;
  background NPCs are shared bases (96 drawn once) multiplied by palette
  swaps and small identity deltas. A swap variant still gets its own
  folder, strict validate, pack and QC spot-check.
- **Normal-map effort:** hero hand-corrected (face/hair/cape/gold) and
  checked under moving light; NPC derived-first, corrected where dialogue
  close-ups or lighting demand it; pure-recolour variants share the base
  normal when silhouette is unchanged.
- **Material:** hero always hero shader; NPCs may use the StandardMaterial
  fallback if shader cost matters on POCO — an engine-cost choice that
  changes nothing about the art standard.
- **Residency:** hero always resident; NPC atlases load per area.
- **Proof burden:** hero proves the look (Gate C) before NPC production
  multiplies it; NPCs prove *match* — judged in-frame with Elyra, not
  alone on a sheet.

## 5. Cost honesty

| Tier | Per dir | Diffuse (×8 dirs) | + Normals | Total images | vs hero | Untrimmed diffuse+normal |
|---|---|---|---|---|---|---|
| MC hero | 40 | **320** | 320 | 640 | 100% | ≈62.5 MiB |
| Named NPC | 18 | **144** | 144 | 288 | 45% | ≈28.1 MiB |
| Background base | 12 | **96** | 96 | 192 | 30% | ≈18.8 MiB |
| Palette-swap variant | — | 0 new drawings | shared* | atlas/LUT only | ~0% drawing | diffuse copy or LUT |
| Enemy (existing tier) | 26 | 208 | 208 | 416 | 65% | ≈40.6 MiB |

\* Shared when silhouette unchanged; silhouette-changing deltas need new
normal frames for changed frames. Trimmed atlas packing saves roughly
half the untrimmed size; diffuse stays lossless regardless.

- **Normals double the image count on every tier** — budget review/
  correction time, not just generation.
- The cost driver is **8 dirs × animation scope**, not 128px. This lock is
  more expensive per character than shipped precedents (mirrored 4-facing
  Chrono/Octopath; 8-dir Sea of Stars/CrossCode took years with dedicated
  sprite animators). Hand-drawing the hero at 30–90 min/frame is
  160–480 h; that is why both pipelines prove one character/direction
  before multiplying, and why background reuse exists.
- Town example: 3 named + 2 background bases × 4 swaps each (11 distinct
  NPCs) = 3×144 + 2×96 = **624 drawn frames**, vs 1,584 for 11 unique
  named sets — saving from tiering/reuse with the 8-dir lock intact.
- **Hypothetical lock-change prices (NOT adopted, owner decision
  required):** 5 drawn + mirror → hero 200 / named 90 / background 60
  diffuse (−37.5%); 4-dir → hero 160 / named 72 / background 48 (−50%).
  Both break asymmetry, fail validate mirror checks, and contradict the
  engine's 8-row atlas expectation. They are listed only so an owner
  decision, if ever requested, is made with real numbers.

## 6. Production order and gates (both pipelines)

```
MC Gate A anchors/cut list → B 8-dir turnaround → C walk proof in-engine+POCO
        │  (hero look proven; owner verdict)
        ▼
NPC Gate A tier+anchors → B turnaround (judged beside Elyra) → C walk/talk proof
        │
        ▼
Multiply: hero full 320 · named 144 each · background bases 96 + swap variants
        │
        ▼
Per character/variant: clean → validate --strict → pack → report
        → IQC ≥85+85 → owner verdict → in-engine 1080p → POCO cast test
```

Gate definitions (same letters in both pipeline docs):

| Gate | What | Pass condition |
|---|---|---|
| A | Concept template: identity anchors, cut list, canon check, palette allocation, tier recorded | Written in `anchors.md` before drawing; concept = reference only |
| B | 8-dir turnaround idle masters | Owner approves diagonals/back at 1× + ×4/×8, dark+light (NPCs: beside Elyra); no validate FAILs |
| C | One walk row → smallest in-scene proof (hero: S SE E NE N SW, SW proves no mirror) | Temporal GIF + in-engine 1080p + POCO spot-check + IQC ≥85+85 + owner verdict |
| D | Multiply to full tier set (method ranked: 3D render-to-sprite → puppet-bake → AI keys+inbetweens → hand) | All anims/dirs drawn; lag/follow-through; nothing clips cell |
| E | Machine QA strict | `validate --strict` PASS at 320/144/96 (per variant too), deterministic pack + manifest |
| F | Independent QC + owner | IQC ≥85 visual + ≥85 style, measured defects; owner look verdict final |
| G | In-engine + POCO | Moving-light normal check, shadow, hysteresis, overlap; POCO FPS/touch/thermal with full cast |

Rules that bind both pipelines:

- **No mass production before Gate C.** Rework is priced per frame; the
  proof subset is where look mistakes are cheap.
- **NPC production waits for hero Gate C.** NPCs match a proven hero, not
  a moving target.
- **Maker never self-QCs; candidate ≠ done;** strictly-final art stays 0
  until Gates E+F+G all pass for that character.
- **POCO NOT RUN means not run** — headless logic checks and Compatibility
  renders are not device proof.
- Paid generation (AI keys/turnarounds) needs owner approval + price
  before spend, in either pipeline.
- Keep differing old versions as variants; do not delete candidate history
  to make a pipeline look clean.

## 7. Quick command reference

```bash
cd ~/workspace/tools/sprite-workflow

# scaffold (idempotent; frames never overwritten)
python3 character_pipeline.py scaffold ~/chars/elyra       --name Elyra       --tier hero
python3 character_pipeline.py scaffold ~/chars/alba        --name Alba        --tier npc_named
python3 character_pipeline.py scaffold ~/chars/townsfolk_a --name TownsfolkA  --tier npc_background

# per character, in gate order
python3 character_pipeline.py clean    ~/chars/elyra                  # palette lock + outline, in place
python3 character_pipeline.py validate ~/chars/elyra                  # partial proof (missing = WARN)
python3 character_pipeline.py validate ~/chars/elyra --strict         # complete set (missing = FAIL)
python3 character_pipeline.py pack     ~/chars/elyra --out ~/chars/elyra-packed --preview-scale 2
python3 character_pipeline.py report   ~/chars/elyra

# single-frame conversion assist (redrawn frames only, never concept art)
python3 sprite_pipeline.py frame.png --out /tmp/frame-out --name frame --height 128 --colors 34 --outline
```

Palette-swap/base commands are being added to `character_pipeline.py`;
until they land, variants follow the manual ramp-remap method in
NPC-PIPELINE.md §7 and this doc must be updated with the real CLI in the
same change that lands it. Frame naming everywhere:
`frames/<anim>/<dir>/<anim>_<dir>_<NN>.png`, NN 00-based, 160×160,
feet y=144.

## 8. Open items this split does not decide

- Palette-swap/base tooling landing + CLI documentation (in progress).
- Locked 64-palette file itself (allocation suggested in the standard;
  file must exist in each character's `palette/` for subset validation).
- Hero production method pick (3D render-to-sprite vs puppet-bake vs AI
  keys vs hand) — Gate C evidence decides, recorded in `anchors.md`.
- Engine scratch tests: Fixed-Y normal direction, alpha overlap, ASTC
  palette diff (only if NPC ASTC normals adopted), mipmap shimmer, POCO
  stress/thermal — all NOT RUN as of this doc.
- Any change to directions, size, proportions, palette size, or animation
  scope: owner decision, priced via §5, recorded in the standard first —
  pipeline docs follow the standard, never the reverse.

## Update 2026-12-31: tools + QC fixes
Free/open tools evaluated + integrated as optional stages (spritefusion
normals, oxipng, odiff; Unfake/Pixel Snapper optional default-off, ban
flagged; pngquant/spritepacker excluded; paid tools not called).
Independent QC FAIL defects 1-14 fixed (gate bypasses, palette-swap
chaining, engine flash/shadow/softlock/holds); 25 tests PASS, engine
headless 24/24. Proof art still FAIL 65/68 (redo, <70; lock bar now 85+85),
9/320 frames, POCO NOT RUN.
