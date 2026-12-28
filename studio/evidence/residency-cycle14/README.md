# Residency per-state page split pipeline — cycle14 — 2026-12-28

Lane scope: code-only. No git add/commit/push, `workflows/`
untouched, **no shipped asset changes** (source SHA-256 before
= after, logs 00b/08). Split pages are dry-run copies under
`split/` in this evidence dir only; nothing integrated/final,
no `.import` sidecars generated, adapter flag still default-off.

## Verdict: pipeline PASS on copies; residency still FAIL, G6 FAIL

Static residency is unchanged: audit rerun **15/20 FAIL**
(log 05), worst resident **914.23 MiB vs 256 MiB max-safe**
(D23), `shipped_page_le_2048` still FAIL (36 oversize pages
shipped), duplicate waste 48.54 MiB FAIL, runtime credit
inactive FAIL. S2 per-state bound **54+72+37.47 = 163.47 MiB
PASS vs 256** remains arithmetic (model 18/18, log 06) — but
the split pages S2 prices now exist as verified dry-run
copies, which was owed item 2 from cycle12. Credit stays
inactive until adoption + flag flip + frozen rerun (below).

## What was built

- `game/tools/page_split.py` — plan / split / verify pipeline.
  Planner costs are parsed from `cast_residency.gd`, never
  restated. `split` refuses an `--out` inside `game/assets`
  without explicit `--allow-asset-write` (adoption gate).
- `game/tools/tests/test_page_split.py` — 12 synthetic-fixture
  tests (geometry/costs/aliases, pixel identity, tamper
  detection, determinism, asset-write guard, CLI, and refusal
  cases: missing dir, unknown state, 9 frames/dir, non-uniform
  frames, duplicate source cell, untileable phase).
- `game/tests/gdscript/test_cast_residency_cycle14.gd` —
  planner geometry contract (4 tests / 68 asserts).
- `game/tools/cast_residency_model.py` — per-state dir-half
  print synced to the pipeline layout (see layout note).

## Split rule (dir-half, pages ≤2048, zero padding)

One group per (set, state/action); dirs split in DIRS8 order
half0 = s,se,e,ne / half1 = n,nw,w,sw. Each half page is
frames-per-dir cols × 4 dir rows of 256×384 cells: idle
1024×1536, walk/talk 1536×1536, attack 1792×1536 (widest),
hurt 512×1536, death 1280×1536, Elyra 3f actions 768×1536 —
max dimension **1792 ≤ 2048**, and the two halves sum to
exactly the planner group cost (no padded cells). Layout
note: the cycle11 model's illustrative 8-col stream pack
would pad odd-frame states (attack halves 2048×1536 =
24 MiB vs 21 MiB planner cost); frames-as-columns avoids
that, and the model print now says so.

Boss phase page (no dirs) splits per phase into exact-tiling
1536×1536 pages (24 cells, 9 MiB each). Byte-identical
source pages emit once; alias groups keep their own `.tres`
(names/speed preserved) pointing at canonical pages:
Elyra body `attack_sword` (11fps) / `attack_scythe` (9fps)
→ `attack_dual` pages, shards `talk` → `idle` pages.

Each group gets one SpriteFrames `.tres` referencing its two
halves, so the existing adapter contract (one planner gid →
one path) can register `cast:<set>:<state>` → state `.tres`;
loading it pulls exactly that state. Elyra's code-built
loader still expects one texture per action — its halves/
`.tres` are integrator input, not wired. Proposed res prefix
`res://assets/characters/split/` and proposed import params
(lossless mode 0, mips off) are recorded in
`split/manifest.json`; neither is applied.

## Dry-run result (logs 01/02/07, `split/`)

| Family | Groups | Canonical | Pages | RGBA MiB |
|---|---:|---:|---:|---:|
| cast (11 wired sets) | 34 | 34 | 68 | 498.00 |
| elyra-body | 12 | 10 | 20 | 117.00 |
| elyra-shards (baked) | 12 | 11 | 22 | 129.00 |
| boss-phases | 2 | 2 | 2 | 18.00 |
| **Total** | **60** | **57** (+3 alias) | **112** | **762.00** |

36 shipped oversize source pages (33 distinct by content;
3 alias duplicates) → 112 output pages, **0 oversize**,
60 `.tres`, 2,032 cells, RGBA conserved exactly
(762.00 = 762.00 MiB, zero padding), 81 MB on disk.
Verify (in split and standalone, log 07): **PASS, 0
failures** — every source cell covered exactly once, decoded
RGBA pixels identical cell-for-cell, anim name/order/
durations/speed/loop preserved in generated `.tres`, page
hashes match manifest, group MiB = planner cost.

Not covered by design: `*_idle8dir_atlas.png` pages are
already ≤2048 but duplicate the idle state (part of the
48.54 MiB duplicate waste); adoption must exclude them and
the superseded whole pages, or residency does not move.
Damage-overlay and detailed-NPC pages have no planner cost
yet (cycle12 hole, unchanged).

## PASS / FAIL / NOT RUN

- Pipeline plan/split/verify on copies: **PASS** (logs 01,
  02, 07). Python tests **12/12 PASS** (log 03). GDScript
  cycle14 **4 tests / 68 asserts PASS**, exit 0 (log 04).
  Model **18/18 PASS** arithmetic (log 06).
- Residency audit: **FAIL 15/20**, 914.23 vs 256, oversize
  36, credit inactive (log 05) — unchanged, as required for
  a no-shipped-asset lane. **G6: FAIL. Gate 1A: 0/2.
  Chapter 1: NOT READY.**
- Adoption into `assets/` + `.import` generation, export
  excludes for whole/idle8dir pages, adapter registration +
  Elyra two-half loader route, flag flip + `main_3d` call
  sites, frozen-tree audit rerun, ASTC/device A/B, POCO
  VRAM/FPS/thermal/touch, APK, playthrough, listening,
  Neonyne look verdict: **NOT RUN**. Independent code QC:
  **owed** (maker lane; makers never self-QC).

## Owed, in order

1. Neonyne go: place split pages/`.tres` under `assets/`
   (tool `--allow-asset-write` or copy from `split/`),
   generate `.import` (mode 0, mips off), export-exclude /
   remove superseded whole pages + idle8dir duplicates.
2. Integrator: register `cast:<set>:<state>` → state `.tres`
   in adapter; Elyra loader route for halves/`.tres`;
   damage-overlay + detailed-NPC planner costs.
3. Flag flip + `main_3d` call sites, frozen-tree audit
   rerun (expect `shipped_page_le_2048` and credit checks to
   move only then), independent QC, device proof.

## Logs

`logs/00-git-status-before.txt`, `00b-source-sha256-before.txt`,
`01-plan.txt`, `02-split-dryrun.txt`, `03-test_page_split.txt`,
`04-test_cast_residency_cycle14.txt`, `05-residency-audit.txt`,
`06-cast-residency-model.txt`, `07-verify-standalone.txt`,
`08-source-sha256-after.txt` (identical to 00b),
`09-git-status-after.txt`. Dry-run copies: `split/`
(112 PNG + 60 `.tres` + `manifest.json`). Nothing
staged/committed/pushed by this lane; tree was moving under
parallel lanes (porcelain 592 → 599).
