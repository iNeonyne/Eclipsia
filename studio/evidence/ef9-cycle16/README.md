# EF9 recapture — cycle 16 (after D21/D25, maker prep, Neonyne verdict owed)

Date: 2026-12-28. **This pack approves nothing.** In-engine images
for Neonyne's EF9 look verdict. All art remains candidate;
strictly-final art = 0.

No git add/commit/push, `workflows/` untouched, no game code or
asset edits (capture script used unchanged), Pixel Snapper not used.

## Result

- Capture: **PASS** — 56/56 unique shots at 1280×720
  (`grep -h CAPTURE capture_part1.log capture_part2.log | sort -u`
  = 56, all PASS, 0 FAIL lines, 0 `SCRIPT ERROR`/`Parse Error`),
  same shot set as `studio/evidence/ef9-recapture-cycle10/`.
  Part 2 alone: 51/51, `RESULT PASS`, exit 0.
- Contact sheets: **PASS** — 7/7, `missing=[]` (the 6 cycle-10
  sheets + new `sheet_truescale_d25.png`).
- True-scale Elyra in town + contact shadow: **PASS (feasible,
  done two ways)** — see below.
- Art look/identity verdict (EF9): **NOT RUN — Neonyne's**.
- Device / phone / listening verdicts: **NOT RUN**.

## How captured

Real renderer under Xvfb (Blazium `--headless` has no pixels),
1280×720, main scene in real Briarford, new-game in memory
(`load_save_on_ready`/`persist_enabled` off, no saves touched):

```
cd game && xvfb-run -a -s "-screen 0 1280x720x24" \
  ~/workspace/tools/blazium/BlaziumEditor_v0.9.149_linux.x86_64 \
  --path . --resolution 1280x720 \
  -s tools/capture_ef9_lookpack.gd -- <this dir>/ <sections>
python3 make_truescale_composite.py
python3 make_contact_sheets.py
```

Honest run note: part 1 (`elyra,shards,town`) hit this lane's own
`timeout 900` cap under parallel-lane CPU contention (exit 124,
a lane timeout, not an engine failure; 21/21 completed shots PASS,
main-scene load alone took ~12 min). Part 2 then ran
`elyra,town,named,detailed,enemies,telegraph,ui` (Elyra re-run so
the town shots keep her staged at the plaza exactly as cycle 10):
51/51 PASS, exit 0. The 56 unique shots are the union; the 5 shard
shots come from part 1, everything else from part 2.

## After D21 / D25 — what these shots do and do not show

- **D21 (blue allowed, no-blue rule removed):** recorded neutrally,
  nothing fails on blue/navy. Plaza banners still blue field + red
  cross (blue-dominant pixels B>R+15, B≥G: banner shot 3.59%,
  plaza ortho9 2.95% — same as cycle 10's 3.59%/2.96%); UI pause
  scrim 25.20% blue-dominant (cycle 10: 23.76%). D14 ink-black
  heraldry stands on the assets it recoloured; keep-blue /
  extend-ink / mix remains Neonyne's call.
- **D25 (locked Elyra refs) + D24 (0 idle crystals) are NOT in the
  engine yet.** The in-engine Elyra in every shot here is still the
  pre-D25 sprite: `hd2d_status=bound`, `shard_mode=per_crystal`,
  **crystals=12**, display 2.07 m. The shard-form shots
  (Dual/Sword/Scythe/ultimate) likewise show the existing shard
  assembly, which D24/D26 leave open/paused — captured as-is, not
  endorsed. D25 is represented only by the labelled composite
  below; nothing was integrated.
- NPCs unchanged from cycle 10: alba/nia/maren `bound`;
  millow_repairer/ford_trader `kit_fallback:no_detailed_sprite`;
  all 6 detailed NPCs `bound` at home, `is_moving=true` mid-route.
  Enemies: all 8 sets bound; battlefield_brute / pool_acolyte /
  standard_remnant / corrupted_remnant_boss still
  `missing=attack,hurt,death`.

## True-scale Elyra in town, contact shadow

1. **In-engine (pre-D25 sprite):** `town_plaza_ortho9.png` is the
   production framing — ortho size 9.0 m, cell display height
   2.07 m, built-in `ContactShadow` blob (EnvFit ellipse) under her
   feet. `town_inengine_contact_crop3x.png` is a 3× nearest crop of
   her feet + blob from that unmodified plate.
2. **D25 candidate composite (labelled, not in-engine, not
   integration):** `town_d25_truescale_composite.png` places the
   cycle-15 D25 runtime cells (front/back/side, 256×384,
   `elyra-final-cycle15/layers/`) onto this cycle's fresh
   `town_plaza_ortho9.png` at true production scale with an EnvFit
   contact ellipse each; the pre-D25 in-engine Elyra stays visible
   unretouched for comparison. Scale math (in
   `make_truescale_composite.py`, numbers in
   `truescale_metrics.json`): ortho9 = 80 screen px/m, cell
   2.07 m → 110.4×165.6 screen px, figure 366–369 cell px →
   1.97–1.99 m → ~158–159 screen px tall; contact ellipse
   rx = 0.181·H ≈ 28.6–28.8 px, screen h/w 0.33, core alpha 0.38.
   Feet aligned by actual alpha-bbox bottom (y=375–377, i.e. 7–9 px
   below the 368 baseline row — recorded, not corrected).
   `town_d25_truescale_crop3x.png` = 3× nearest crop of the trio.
   Caveat: composite lighting/sorting is preview-only; it proves
   scale + grounding read, not in-engine rendering.

## Start here (contact sheets)

| Sheet | Contents |
|---|---|
| `sheet_truescale_d25.png` | Plaza ortho9, D25 true-scale composite, both 3× contact crops |
| `sheet_elyra_8dir.png` | Elyra idle ×8 dirs, then walk ×8 dirs (close, ortho 5) |
| `sheet_shards_forms.png` | Shard orbit, Dual/Sword/Scythe form attacks, ultimate |
| `sheet_npc_named.png` | Alba, Nia, Maren Holt, Millow Repairer, Travelling Trader |
| `sheet_npc_detailed_routes.png` | 6 detailed NPCs at home post, then mid-route walking |
| `sheet_enemies.png` | All 8 enemy sets in a line, then remnant_soldier ×8 dirs |
| `sheet_town_telegraph_ui.png` | Plaza (ortho 9 + wide), banner, red telegraphs, HUD/pause/map/title |
