# EF9 Elyra look pack — cycle 9 (maker prep, Neonyne verdict owed)

Date: 2026-12-28. **This pack approves nothing.** No art-QC gate,
no self-approval: these are in-engine images prepared so Neonyne
can give the look/identity verdict (EF9). All art remains
candidate; strictly-final art = 0. Maker only; independent code
QC of the capture script still owed.

No git add/commit/push, `workflows/` untouched, no asset edits.
New files: `game/tools/capture_ef9_lookpack.gd` (capture script)
and this evidence dir (56 capture PNGs + 6 contact sheets +
logs + `make_contact_sheets.py`).

## How captured

Real renderer under Xvfb (Blazium `--headless` has no pixels),
1280×720, main scene in real Briarford, new-game in memory
(`load_save_on_ready`/`persist_enabled` off, no saves touched),
UI hidden except the UI section:

```
cd game && xvfb-run -a -s "-screen 0 1280x720x24" \
  ~/workspace/tools/blazium/BlaziumEditor_v0.9.149_linux.x86_64 \
  --path . --resolution 1280x720 \
  -s tools/capture_ef9_lookpack.gd -- <this dir>/
# optional 2nd arg: section filter, e.g. named,detailed
python3 make_contact_sheets.py
```

Runs: full pack `capture.log` — **56/56 CAPTURE PASS, RESULT
PASS**; NPC sections re-run after releasing the opening-dialogue
talk-freeze (`capture_npc.log`, 17/17 PASS, all 6 route NPCs
`is_moving=true` mid-leg). Contact sheets: **6/6, missing=[]**.
Device / phone / listening verdicts: **NOT RUN**.

Capture-script notes (not game changes): enemy layers bound with
`cull_end=48` (their 30 m default sits exactly at camera distance
and culls); telegraph markers lifted to y=0.3 for the shot
(marker ground lift 0.03 is below the plaza disc top ≈0.08, so on
the plaza they would be buried — arena ground is y=0; flagging
for whoever owns plaza combat, not fixed here).

## Start here (contact sheets)

| Sheet | Contents |
|---|---|
| `sheet_elyra_8dir.png` | Elyra idle ×8 dirs, then walk ×8 dirs (close, ortho 5) |
| `sheet_shards_forms.png` | Shard orbit, Dual/Sword/Scythe form attacks, ultimate |
| `sheet_npc_named.png` | Alba, Nia, Maren Holt, Millow Repairer, Travelling Trader |
| `sheet_npc_detailed_routes.png` | 6 detailed NPCs at home post, then mid-route walking |
| `sheet_enemies.png` | All 8 enemy sets in a line, then remnant_soldier ×8 dirs |
| `sheet_town_telegraph_ui.png` | Plaza (ortho 9 + wide), banner, red telegraphs, HUD/pause/map/title |

## Index (every image)

### Elyra 8-dir — `elyra_idle_<dir>.png`, `elyra_walk_<dir>.png`
dir ∈ s, se, e, ne, n, nw, w, sw. Plaza, ortho 5 (closer than
production 9, for read), deterministic controller clock.
Log confirms `dir8` + action per shot. The pink/white figure
beside her is the kit villager_woman (no sprite set yet —
`kit_fallback:no_detailed_sprite`), not part of Elyra's look.
Messenger boy at left edge is a detailed NPC sprite.

### Per-crystal shards / forms
`shard_mode=per_crystal`, exactly **12 crystals** in every shot
(log). `shards_orbit_idle_s.png` orbit ring facing south;
`shards_form_dual.png` / `shards_form_sword.png` /
`shards_form_scythe.png` form attack mid-swing facing SE;
`shards_ultimate.png` ultimate. Display cell 2.07 m provisional.

### Named NPCs — `npc_named_<id>.png` (ortho 6.5, at staged post)
- `alba`, `nia`, `maren`: sprite sets **bound**. Alba is partly
  behind a plaza banner pole in frame; Nia/Maren share frame
  (posts are ~1.3 m apart) with smith at left.
- `millow_repairer`, `ford_trader`: **no sprite set**
  (`kit_fallback:no_detailed_sprite`) — kit bodies shown as-is.
  Millow is occluded by foreground trees at his post; the
  Travelling Trader kit body + nameplate is clear at the ford.

### Detailed NPC routes — `npc_detailed_<id>_home.png` / `_route_walk.png`
shrine_keeper, guard_captain, innkeeper, scout_cartographer,
smith, messenger_boy. All 6 **bound**; route shots are mid first
leg with walk anim playing (`is_moving=true`, log). Honest
occlusions: innkeeper is not clearly visible in either shot
(stall/roof foreground at inn front); guard_captain and
scout_cartographer overlap each other in both their shots
(posts ~1.6 m apart). Detailed NPCs are unnamed/non-canon
ambient until writers name them — no nameplates, by design.

### Enemies — `enemy_lineup.png`, `enemy_remnant_soldier_<dir>.png`
Lineup left→right: banner_warden, grave_mite, husk_runner,
remnant_soldier, battlefield_brute, pool_acolyte,
standard_remnant, corrupted_remnant_boss (all **bound**; stall/
roof foreground clips the right end). Missing optional states
(log): battlefield_brute, pool_acolyte, standard_remnant,
corrupted_remnant_boss lack attack/hurt/death 8-dir art
(idle+walk only). Remnant soldier idle ×8 dirs, sector/anim
verified per shot in log.

### Town plaza — `town_plaza_ortho9.png`, `town_plaza_wide.png`
Production ortho 9 plaza-centred (the gameplay-scale shot), then
ortho 26 whole-core view. Elyra + kit villager + messenger boy
in frame for scale.

### Heraldry — `town_banner_heraldry_d14_pending.png`
**D14 has NOT landed**: replacement heraldry/palette is still
Neonyne's pending decision (LEDGER D14). The plaza banners still
carry the retained navy field + red cross, which conflicts with
the navy-violation lock and is **not approved** — shown so the
conflict is visible, not as a candidate to approve by default.
Same banners visible in `town_plaza_ortho9.png`.

### Telegraph red — `telegraph_red_circle.png`, `telegraph_red_cone_line_ring.png`
Danger-red markers on plaza ground: circle at 65% progress;
cone 80% / line 55% / ring 90% together. Fill = exact area,
bright rim = boundary (see y-lift note above).

### Navy-scrim UI — `ui_hud_over_town.png`, `ui_scrim_pause.png`, `ui_scrim_map.png`, `ui_title.png`
HUD over live town; pause and map screens over the warm-neutral
`UiKit.SCRIM` dim (navy scrim token already swapped cycle 3 —
this is the current look, not a proposal); title screen. Note
the panels themselves are still deep blue — that is the
`panel_navy` asset/theme side, which rides D14, separate from
the scrim token.

## Verdict questions for Neonyne

1. **Elyra identity/scale**: at production ortho 9
   (`town_plaza_ortho9.png`) and close (`sheet_elyra_8dir.png`),
   does she read as Elyra — hood-off, white bob, halo, purple
   cloak/scarf, 12 white shards? Is 2.07 m cell / ~1.88 m figure
   the right size vs NPCs and doors?
2. **Outfit direction**: current in-game outfit vs the D15
   variant-C combat-gown direction (candidate reference, not
   integrated) — keep current, or is D15 the target the sprite
   set must be redone toward?
3. **8-dir quality**: any direction that breaks identity or
   reads wrong (esp. n/ne/nw backs, e/w profiles)? Walk vs idle
   separation clear at gameplay distance?
4. **Shard forms**: orbit ring, Dual/Sword/Scythe silhouettes,
   ultimate — do the 12 crystals read as weapons forming, or as
   noise? White-only correct in all forms?
5. **Named cast**: Alba/Nia/Maren look + relative heights OK?
   Millow Repairer and Travelling Trader still have no sprite
   set (kit bodies) — priority for art, or acceptable for Ch1?
6. **Detailed ambient NPCs**: six role reads (shrine keeper,
   guard, innkeeper, scout, smith, messenger) distinct enough?
   Innkeeper occlusion + guard/scout overlap: staging fix
   wanted, or fine in motion?
7. **Enemies**: lineup silhouettes distinct at ortho 9? Four
   sets lack attack/hurt/death — acceptable Ch1 scope, or block?
8. **Town/plaza**: density, palette, roof/stall colours vs cast;
   kit villagers (pink/white) standing next to detailed sprites
   — how jarring, and priority to replace?
9. **D14 heraldry**: navy banner + red cross — purge to
   navy-free now, keep until replacement chosen, or pick the
   replacement palette/heraldry from this pack's context?
10. **Telegraph red**: fill/rim read as danger instantly, and
    distinct from purple corruption + banner red?
11. **UI**: warm-neutral scrim + deep-blue panels — keep,
    or does the panel blue also go under D14? HUD size/read at
    1280×720 (phone check still NOT RUN).
