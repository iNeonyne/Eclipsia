# EF9 recapture — cycle 10 (after D14, maker prep, Neonyne verdict owed)

Date: 2026-12-28. **This pack approves nothing.** No self-approval
of art look/identity: in-engine images for Neonyne's EF9 verdict,
including the D14 heraldry look. All art remains candidate;
strictly-final art = 0. Independent code QC of the capture-script
edit still owed.

No git add/commit/push, `workflows/` untouched, no asset edits,
Pixel Snapper not used. Lock change noted (user, 2026-12-28):
no-blue rule removed, blue allowed — colour state below is
recorded neutrally, nothing here fails on blue/navy presence.

## Result

- Capture: **PASS** — 56/56 unique shots at 1280×720
  (`grep CAPTURE capture.log capture_part2.log | sort -u` = 56,
  all PASS, no FAIL lines), same shot set as
  `studio/evidence/ef9-lookpack-cycle9/` except the banner shot
  renamed `town_banner_heraldry_d14_pending.png` →
  `town_banner_heraldry_d14_applied.png`.
- Contact sheets: **PASS** — 6/6, `missing=[]`
  (`make_contact_sheets.py`, copied from cycle 9 with the banner
  filename updated).
- NPC parse error: **not reproduced / PASS** — neither log
  contains `SCRIPT ERROR` or `Parse Error` lines (only the ALSA
  no-audio-device error, same as cycle 9). The capture script
  references `NpcStaging` directly and the main scene loads, so a
  parse error in the NPC scripts would have failed the run.
  Named NPCs: alba/nia/maren `bound`;
  millow_repairer/ford_trader `kit_fallback:no_detailed_sprite`
  (unchanged from cycle 9). All 6 detailed NPCs `bound` at home
  and `is_moving=true` mid-route (part-2 log).
- Elyra/shards/enemies: `hd2d_status=bound`,
  `shard_mode=per_crystal`, 12 crystals, display 2.07 m; all 8
  enemy sets bound, with battlefield_brute / pool_acolyte /
  standard_remnant / corrupted_remnant_boss still
  `missing=attack,hurt,death` (unchanged).
- Device / phone / listening verdicts: **NOT RUN**.
- Art look/identity verdict (EF9 + D14 heraldry): **NOT RUN —
  Neonyne's**.

## How captured

Real renderer under Xvfb (Blazium `--headless` has no pixels),
1280×720, main scene in real Briarford, new-game in memory
(`load_save_on_ready`/`persist_enabled` off, no saves touched):

```
cd game && xvfb-run -a -s "-screen 0 1280x720x24" \
  ~/workspace/tools/blazium/BlaziumEditor_v0.9.149_linux.x86_64 \
  --path . --resolution 1280x720 \
  -s tools/capture_ef9_lookpack.gd -- <this dir>/
python3 make_contact_sheets.py
```

Honest run note: the first full run hit this lane's own
`timeout 600` cap at 35/56 shots under parallel-lane CPU
contention (`capture.log`, exit 124 — a lane timeout, not an
engine failure; every completed shot PASS). The remaining
sections were then run with the script's section filter
(`detailed,enemies,telegraph,ui`, `capture_part2.log`):
27/27 PASS, `RESULT PASS`, exit 0. Detailed-NPC home shots were
re-captured in part 2; the 56 unique shots are the union.

Capture-tool change (only code edit, `game/tools/`): banner shot
renamed `d14_pending` → `d14_applied` + comment, in
`game/tools/capture_ef9_lookpack.gd`. No game code touched.

## Colour state after D14 (neutral record)

D14 (cycle 9) recoloured `panel_navy.png`,
`west_prop_banner_navy.png`, and the greybox banner token to
warm ink-black + red + gold. What this recapture actually shows:

- Plaza banners (`town_banner_heraldry_d14_applied.png`,
  `town_plaza_ortho9.png`): still blue field + red cross,
  visually unchanged from cycle 9. Blue-dominant pixels
  (B>R+15, B≥G): banner shot 3.59% in both cycles; plaza shot
  2.96% in both. Consistent with the D14 README's residual list:
  the in-scene plaza banners apparently use the not-recoloured
  `west_prop_banner{,_flip}.png`, not the recoloured
  `west_prop_banner_navy.png`. Recorded as fact for the D14
  look verdict, not as a violation (blue is allowed).
- UI (`ui_scrim_pause.png`, `ui_scrim_map.png`, `ui_title.png`):
  panels/buttons still read blue with gold trim; the map panel
  centre reads dark warm-neutral. Blue-dominant share of the
  pause shot: 25.47% (cycle 9) → 23.76% (cycle 10).
- Telegraph red, shard white, Elyra purple: as cycle 9, see
  sheets. No colour judgement made here.

## Start here (contact sheets)

| Sheet | Contents |
|---|---|
| `sheet_elyra_8dir.png` | Elyra idle ×8 dirs, then walk ×8 dirs (close, ortho 5) |
| `sheet_shards_forms.png` | Shard orbit, Dual/Sword/Scythe form attacks, ultimate |
| `sheet_npc_named.png` | Alba, Nia, Maren Holt, Millow Repairer, Travelling Trader |
| `sheet_npc_detailed_routes.png` | 6 detailed NPCs at home post, then mid-route walking |
| `sheet_enemies.png` | All 8 enemy sets in a line, then remnant_soldier ×8 dirs |
| `sheet_town_telegraph_ui.png` | Plaza (ortho 9 + wide), banner, red telegraphs, HUD/pause/map/title |

Per-shot index and verdict questions: same as
`studio/evidence/ef9-lookpack-cycle9/README.md`, with Q9 now
reading: D14 ink-black heraldry was applied to the named
assets/token, but the plaza banners and most UI panels in these
shots still show blue (see colour state above) — keep blue,
extend ink, or mix? That call is Neonyne's.
