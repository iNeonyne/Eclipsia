# Town/EF9 — cycle 20 (2026-12-28, maker)

Recapture + HD-2D fit + no-borders soft-gating proof. **Approves
nothing**: all art candidate, strictly-final art = 0, Neonyne look
verdict owed. No git, `workflows/` untouched, no asset/scene edits,
Pixel Snapper not used. Code edits: `game/scripts/hd2d/ef9_probe.gd`
+ its test (below). Independent code QC owed; device/playtest/
listening NOT RUN.

## Verdicts

| Leg | Result |
|---|---|
| Recapture (town/EF9 subset) | **PASS 42/42 unique** 1280×720, 0 CAPTURE FAIL; part2 `RESULT PASS` exit 0. Shards/enemies sections NOT RUN this cycle (not town) |
| Contact sheets | **PASS 4/4**, `missing=[]` |
| HD-2D fit (headless) | **PASS** envfit 11 tests/156 asserts; character 7/128; town-cycle2 6/25 |
| No borders / soft gating (D28) | **PASS** softgate 4/45 + border-prep 4/30 + gate1a-cycle16 5/33, all exit 0. Gate 1A still 0/2 — no criterion passes by D28 |
| EF9 visual / Neonyne look | **NOT RUN** |
| Device / phone / listening | **NOT RUN** |

## Recapture

Real renderer under Xvfb, main scene in Briarford, new game in
memory, capture script unchanged:

```
cd game && xvfb-run -a -s "-screen 0 1280x720x24" \
  ~/workspace/tools/blazium/BlaziumEditor_v0.9.149_linux.x86_64 \
  --path . --resolution 1280x720 \
  -s tools/capture_ef9_lookpack.gd -- <this dir>/ \
  elyra,town,named,detailed,telegraph,ui
python3 make_contact_sheets.py   # sheets + metrics.json
```

Honest run note: part 1 hit this lane's `timeout 1500` under
parallel-lane contention (exit 124, lane timeout not engine
failure) after 30/30 completed shots PASS; part 2
(`detailed,telegraph,ui`) finished 18/18, `RESULT PASS`, exit 0.
Union = 42 unique shots (Elyra idle/walk ×8, town plaza ortho9/
wide/banner, named ×5, detailed home+route ×6, telegraph ×2,
UI ×4). Same framing as `ef9-cycle16/` for those sections.

Status in-engine: `hd2d_status=bound`, Elyra display 2.07 m,
`shard_mode=per_crystal`, crystals=12 (pre-D25 sprite still, as
cycle16 — D25 composite not redone). Named: alba/nia/maren
`bound`; **millow_repairer now `bound`** (was
`kit_fallback:no_detailed_sprite` cycle16; shot 0.37% changed,
mostly tree-occluded at her post); **ford_trader still
`kit_fallback:residency_threaded_null`** — capture log has
Parse Errors for missing
`assets/characters/split/ford_trader_idle_dirhalf0.png`
(also battlefield_brute/corrupted_remnant_boss attack dirhalf).
That is a cast-integration defect for that lane, recorded not
fixed here. All 6 detailed NPCs `bound` at home and
`is_moving=true` mid-route. Villager trio still
`kit_fallback:no_detailed_sprite`.

Diff vs cycle16 (`metrics.json`, % pixels changed >24 RGB):
town plates near-identical (plaza ortho9 0.15%, wide 0.04%,
banner 0.01%, blue-dominant 2.95%/4.39%/3.59% — D21 neutral,
nothing fails on blue); Elyra 8-dir 0.45% each (ambient NPC
drift, sprite unchanged); UI scrims/title changed materially
(pause 48.15%, title 38.21%, map 25.59% — navy UI panels now
fill more frame; look call is Neonyne's, recorded neutrally).

## HD-2D fit

Fix: `Ef9Probe.TOWN_PROPS_M` still held pre-cycle2 greybox sizes
(door 1.7 m, counter 1.0, awning 2.0), so the EF9 report claimed
`door_h_in_ef6=false` against a door that no longer exists.
Synced to current greybox EF6 constants (door 2.35, counter 0.8,
awning 2.45; fence/well 0.9) with comment that this is greybox
only — model-town GLB door/awning/counter rescale still pending
asset approval, not claimed. Test pin flipped + counter/awning
ratio asserts added (154→156 asserts).

Baseline metrics (`ef9-headless-metrics.json`, 15 arms):
figure H 1.881 m, screen fraction 0.209 (ortho9), cast density
185.5 px/m vs town 128 → ratio 1.449 `in_band` (EF1 1.25–1.75);
contact ellipse screen ratio 0.33 (EF7 0.28–0.38); prop ratios
door_h 1.249H (EF6 1.15–1.35 ✓ greybox), door_w 0.478H,
counter 0.425H (0.40–0.45 ✓), awning 1.302H (>1.15 ✓),
fence/well 0.478H. H 1.88 still above EF6 cleanest 1.7–1.8 —
no H lock made. Every arm `visual/device/user = NOT RUN`.

## No borders, soft gating (D28 proof rerun)

`logs/` via `run_proofs.sh` (headless `--aw-file`, Blazium
0.9.149, all exit 0): bridge plain children are exactly
`BridgeGround,BridgeGroundCollision` (no border bodies);
walk-around corridors 581 m (Aldenmere) / 597 m (Veywatch)
past sealed gates; both gates `blocked/sealed_by_story`
pre-flag (lock on interactable only); streaming eligible =
`ch2,east,north,center,south,ch3,ch9,crossgame` regardless of
story flags, ch2 preload trigger x=35 by design; early Ch2 beat
refused `outside_play_window_ch2`, no flag set; band scale
clamped [0.85,1.15] (spot 1.000/1.150). Border FAIL legs stay
removed by D28; vista fallback remains G3 collision debt;
empty-plain content debt unchanged. Marker-off/any-order human
and uncoached probe NOT RUN.

## Start here

| Sheet | Contents |
|---|---|
| `sheet_town_telegraph_ui.png` | Plaza ortho9/wide, banner, telegraphs, HUD/pause/map/title |
| `sheet_elyra_8dir.png` | Elyra idle ×8, walk ×8 |
| `sheet_npc_named.png` | Alba, Nia, Maren, Millow (bound, occluded), Ford (kit fallback) |
| `sheet_npc_detailed_routes.png` | 6 detailed NPCs home, then mid-route |
