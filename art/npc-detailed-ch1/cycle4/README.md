# Eclipsia Ch1 detailed NPCs — cycle4 (candidate, disjoint folder, no main edits)

Status: **candidate only — QC / Neonyne look verdict pending.** Nothing in the main
project, `sprites/`, `sprites_y368/`, `portraits/` or the parent README/manifest was
touched; all cycle4 output lives in this `cycle4/` folder.
Playbooks: `67-dialogue-portraits-expression-art.md`, `41-asset-pipeline-import-validation.md`,
`08-mobile-performance-godot.md`. Script: `cycle4_npc.py` (cache-aware rerun),
proof: `cycle4_proof.gd` + `cycle4_blazium_proof.log`, data: `manifest_cycle4.json`,
preview: `npc_detailed_ch1_cycle4_preview.png`.

## 1. Atlas compression (6× y368 8-dir atlases, 1024×768)

Each variant was decoded back and diffed vs source (alpha-weighted, so invisible
RGB under alpha=0 does not count as error; PSNR 999 = pixel-exact).

| Variant | Total (6 atlases) | vs source | Worst PSNR | Pixels changed >16 |
|---|---|---|---|---|
| Source PNG | 4.92 MB | 100% | — | — |
| PNG lossless (zero transparent RGB + oxipng -o3) | 4.79 MB | 97.3% | exact | 0% |
| WebP lossless (method 4) | 3.51 MB | 71.3% | exact | 0% |
| WebP q92 (alpha q100) | 1.25 MB | 25.4% | 39.6 dB | 0.14–0.89% |
| PNG 256-colour quantize + oxipng | 1.01 MB | 20.6% | 35.2 dB | 1.5–3.8% |

Plus a combined portrait atlas built here (12 busts, 4×3 cells of 384, 1536×1152,
order in manifest): source-equivalent 2.25 MB → PNG lossless 2.14 MB,
WebP lossless 1.54 MB, WebP q92 0.49 MB (40.5 dB), PNG256 0.47 MB (34.2 dB).
Files: `atlases_png_lossless/`, `atlases_webp_lossless/`, `atlases_webp_q92/`,
`atlases_png256/` (7 files each = 6 NPC + portrait atlas).

### The catch that decides it (measured in Blazium, temp project)
Source-file size is **not** APK size. With the default texture import
(`compress/mode=0` Lossless), Blazium re-encodes to `.ctex` and all lossless/q92
sources land at ~5.2–5.4 MB total ctex (7 atlases) regardless of source format;
only PNG256 shrinks ctex (2.29 MB, fewer colours) at the worst quality.
Switching the import to **Lossy, quality 0.92** (`compress/mode=1`,
`compress/lossy_quality=0.92`) drops the same 7 atlases to **1.84 MB ctex**
and still loads 28/28. So:

- **Recommended for integration:** keep PNG (or WebP-lossless) sources in repo,
  set Lossy import q≈0.92 on these atlases in the `.import` sidecars.
  That is the real ~65% APK saving; q92-class quality (PSNR ≈40 dB measured
  on the equivalent WebP encode), alpha untouched.
- WebP q92 sources are the fallback if the integrator prefers source-side
  compression — but under Lossless import they save nothing in the APK.
- PNG256 is smallest on disk but visibly the riskiest (35 dB, up to 3.8% of
  pixels shift >16 — banding/dither on gradients); not recommended for faces.
- VRAM/ASTC import was **NOT RUN** (needs project ETC2/ASTC setting + device
  check; Playbook 41/67 also caution against VRAM compression on small
  pixel atlases). VRAM residency is unchanged by any of the above: a loaded
  1024×768 RGBA atlas is ~3 MB (+mips if enabled) whatever the file size.

### Scope warning
These atlases are only part of the set: `sprites_y368/` is 25.6 MiB across
198 files, and the SpriteFrames reference 32 individual frame PNGs per NPC,
not the 8-dir atlas. Compressing atlases alone does not shrink the integrated
game unless the integrator also (a) applies Lossy import to the individual
frames, or (b) repacks frames into per-NPC atlases with AtlasTexture regions.
At the q92 ratio measured here, (a) would take the frame set to roughly a
quarter of its current ctex size — estimate only, NOT RUN.

## 2. Expression portraits — neutral/talk check (6 NPCs)

PASS on mechanics, FAIL on expression meaning:

- **Present and consistent:** 6/6 neutral + 6/6 talk, all 384×384 RGBA,
  no duplicates (12 unique hashes), semi-transparent fringe pixels
  571–1,306 per bust (post-cycle2 defringe level, no new halo blowout).
- **Talk is not an expression variant.** Neutral vs talk differs on
  42.1–48.7% of pixels (>8 delta) with the diff covering the whole bust
  (heatmaps in `portrait_diff/`, preview row 3), alpha bbox drifting
  (−1, −3) for every NPC (guard_captain top −4). Best-shift realignment
  still leaves 33–39% differing — it is a whole-bust tilt/bob transform,
  and at face zoom the mouth/eyes/brows are identical (closed smile in both).
- Consequences: as a **talk-bob animation pair** (current SpriteFrames
  `portrait`/`portrait_talk`) it works — the 3px bob is the point.
  As **dialogue expression swaps** it does not: swapping would jump the
  bust 3px and change no expression. Per Playbook 67 §5 a functional NPC
  wants `neutral` + `warm` (2 expressions, still faces, no mouth animation),
  and §6.1 requires fixed chin/shoulder anchors across expressions —
  neither is met by the talk files.
- **Recommendation:** keep neutral as the expression base; either drop talk
  from the expression set (keep only as bob frame) or author a real `warm`
  variant anchored to neutral's bbox. Naming also differs from the Playbook 67
  proposal (`portrait_<id>_<expression>.png` vs current
  `npc_<id>_portrait[_talk]_384.png`) — integrator renames, no files renamed here.
- Portrait anchor note: neutral bbox bottom is 384 (full-bleed) for all 6,
  talk bottom 381; bust widths/heights vary by NPC (smith top y79 vs
  shrine_keeper y16) — dialogue UI should anchor bottom-centre, not top.

## 3. Proof
Temp Blazium 0.9.149 project (`/tmp/npc_cycle4_proof`, disposable), `cycle4/`
atlases copied to `res://cycle4/`: headless import exit 0 (28/28 `.import`),
`cycle4_proof.gd` load run exit 0 — **28/28 textures PASS** (6 NPC + portrait
atlas × 4 variants, correct sizes; WebP lossless and q92 both load in Blazium).
Lossy-import re-test also 28/28 PASS. Full log: `cycle4_blazium_proof.log`.
Device/FPS/touch, in-town capture, Neonyne look verdict: **NOT RUN**.
