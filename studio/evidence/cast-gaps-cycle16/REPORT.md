# Cast gaps cycle16 — NPC/enemy sprite gaps (maker lane, evidence only)

No git/commit/push, no integration, no `game/` or `art/` writes. All output in
`studio/evidence/cast-gaps-cycle16/`. Candidate art only; look verdict = Neonyne;
independent code QC owed (maker never self-QCs).

## Audit (measured, `audit.json`, builder `build_candidate.py`)

Enemy core8dir SpriteFrames in `game/assets/characters/cast_ch1/` + frame dirs
in `art/cast-enemy-ch1/frames/<id>/`:

| enemy | core8dir anims | idle/walk/attack/hurt/death dirs | frame dirs (idle/walk/attack/hurt/death) | windup |
|---|---|---|---|---|
| remnant_soldier | 40 | 8/8/8/8/8 | 32/48/56/16/40 | 0.55s |
| husk_runner | 40 | 8/8/8/8/8 | 32/48/56/16/40 | 0.50s |
| grave_mite | 40 | 8/8/8/8/8 | 32/48/56/16/40 | 0.45s |
| banner_warden | 40 | 8/8/8/8/8 | 32/48/56/16/40 | 0.70s |
| **pool_acolyte** | **16** | 8/8/**0/0/0** | 32/48/**16**/0/0 | 0.80s |
| **standard_remnant** | **16** | 8/8/**0/0/0** | 32/48/0/0/0 | 0.65s |
| **battlefield_brute** | **16** | 8/8/**0/0/0** | 32/48/0/0/0 | 0.90s |
| **corrupted_remnant_boss** | **16** | 8/8/**0/0/0** | 32/48/0/0/0 | 0.75s |

Confirmed: exactly the known 4 sets lack 8-dir attack/hurt/death (front-only
sets exist in `<id>_spriteframes.tres`). Pool acolyte `attack8/` is a truncated
16/56 (frames 0–1 × 8 dirs only). Boss phase2/3 remains front-only (known gap,
not filled here). Runtime consequence (CAST8-01): these 4 bind partial,
`bound:<id>:missing=attack,hurt,death`, combat states fall back to idle/walk.

NPC kit fallback (parsed `game/scripts/world/npc_sprite_layer.gd` SPECS):
alba/nia/maren bound sector8 cast8dir; **millow_repairer, ford_trader,
villager_woman/man/child have `path: ""`** → `kit_fallback:no_detailed_sprite`,
3D kit body shown. Millow/Ford rows are `facing_mode: "flip"`, `figure_px: 0`.

## Candidate fill (4 enemy sets)

`candidate/frames/<id>/{attack,hurt,death}8/` — 112 new frames/set, 448 total
(attack 7f + hurt 2f + death 5f, × 8 dirs, 256×384), derived from the existing
front masters with the cycle3 `directional()` transform verbatim (same method
as cycle5's completed sets: se/e squash+lean+side-shade, ne/n back-graded,
sw/w/nw mirrored, **s pixel-identical to front master — verified**). Frame
durations verbatim from `cast_ch1/manifest.json`, so windups unchanged
(0.65/0.75/0.80/0.90s, all ≥0.45 floor) in every direction.

`candidate/atlases/<id>_core8dir_atlas.png` (4096×4608, 16 cols, 256-colour
palette, 2.6–3.3 MB) + `<id>_core8dir_spriteframes.tres` (40 anims, 192 frames:
existing idle8/walk8 reused + new combat dirs) — drop-in replacements under the
same filenames/paths when an integrator chooses to land them.
`candidate/contact_sheet.png`: attack strike/hurt/death × 8 dirs × 4 sets —
maker visual check: directional reads match the completed sets' family;
hurt = inherited white-flash silhouette; mirrored dirs flip banner/shield/arc
(known derived-art limit, same as cycle3–5).

## Validator metrics (honest FAIL, inherited)

`tools/studio/sprite_validator.py <attack8 hurt8 death8> --tier enemy`,
112 files/set, exit 1, **VERDICT FAIL all 4 sets** (`validator-<id>.log`):
- semi-transparent share >5%: 112/112 per set (inherited glow/shadow fringe)
- bbox bottom 382–383 vs feet line 368: 112/112 (inherited contact shadow)
- edge contact/padding <2px: 112/112 pool_acolyte + standard_remnant only
- opaque fraction <5%: death fade tail (8 frames 0.00% = final fade frame ×8
  dirs, by design; 6 more <1%)
- batch: death dirs beyond `s` flagged extra ×5 (validator 121 §3 subset
  death={s}; 8-dir death matches the 4 already-complete sets and the
  `death_<facing>` runtime contract — contract tension, not new breakage)
- 0 WARNs. Boss at `--tier boss`: also FAIL cell 256×384 ≠ 384×512 (pre-existing
  boss-cell gap, unchanged by this fill).

These are the same failure classes the already-landed complete sets carry
(cast8-07 census: semi ×80/set etc.) — the fill introduces no new class, but
it does **not** make any set validator-PASS. Waiver/fix decision is upstream.

## Millow / Ford — spec only (no art invented)

No base sprite exists for either; identity art is a Neonyne look/canon gate, so
no candidate was fabricated. Fill spec, from `cast_catalog.gd` BODY_SPECS
(kit-body truth) + named-NPC contract (alba/nia/maren rows):

- `millow_repairer` "Millow Repairer": height 1.70 m, cap, apron+pack,
  cloak RGB(0.62,0.45,0.22), torso (0.52,0.40,0.30), skin (0.72,0.52,0.40),
  hair (0.20,0.15,0.12), accent (0.35,0.30,0.28), flare 0.28.
- `ford_trader` "Travelling Trader": height 1.74 m, hat, pack+scarf,
  cloak (0.48,0.22,0.24), torso (0.80,0.62,0.34), skin (0.84,0.62,0.48),
  hair (0.40,0.28,0.18), accent (0.85,0.70,0.30), flare 0.32.
- Deliverable per id: 256×384 cell, ground_y 368, `idle_<dir>` 4f @6fps +
  `talk_<dir>` 6f @8fps × 8 dirs (80 frames, cast8dir shape; walk only if
  staging routes are added — currently stationary story points), atlas
  2048×3840 + `<id>_cast8dir_spriteframes.tres` in `cast_ch1/`, figure_px
  measured from art (expect ≈300–320 at 1.70–1.74 m vs Alba 308 @1.66 m —
  measure, don't assume). No black/purple/white-hair (Elyra's, Playbook 31).
- Integration (integrator, not done): set SPECS row `path`, `figure_px`,
  `facing_mode: "sector8"` (flip→sector8 switch needed for these two, unlike
  villagers); kit body then hides on bind, fallback contract unchanged.
- Same spec shape applies to villager_woman/man/child (rows already sector8).

## Verdicts

- Audit: **PASS** (4-set gap + Millow/Ford kit fallback confirmed measured).
- Enemy candidate fill: **PASS as candidate** (448 frames, 40-anim merged
  atlases, s-identical, timings preserved) / **validator FAIL** (inherited
  classes above) / look, in-engine, device, playtest: **NOT RUN**.
- Millow/Ford art: **FAIL / not delivered** — spec only, identity gate.
- Integration: **NOT RUN** (explicitly out of scope this lane).
