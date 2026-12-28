# Chapter 1 signpost/banner dedupe — audit & integrator plan

Date: 2026-12-27 · Agent 6/16 · **Plan only.** No level data edited, nothing
deleted by this agent, no APK/publish/GitHub push. The ground integrator owns
level files; this plan is the exact edit list for whoever lands it after the
ground work freezes.

Skills reread first: `eclipsia_game_dev`, `level_design`
(greybox-first, guidance-without-arrows, reserved-accent and repetition-audit
rules applied below).

## 1. Counts — brief vs runtime truth

| Source | Signposts | Banners | Notes |
|---|---:|---:|---|
| `Assets/Data/WestMapLevel.cs` (authored West) | **44** | **28** | Matches the brief exactly |
| `Assets/Data/Gate1ALevel.cs` (opening, inherited) | 0 | +6 | `crater_banner_a/b`, `approach_banner`, `sanct_banner_a/b`, `cause_banner` |
| **Runtime total** (`Gate1ALevel.Build()` → `WestMapLevel.Build()`) | **44** | **34** | `TiledWestMap.cs` generated copy agrees: 44 / 34 |

So the duplication problem is real but slightly larger than briefed: 78
wayfinding props on a 128×128 map. Median nearest-neighbour distance between
any two signpost/banner props is 5.5u; 18 of 78 have a neighbour within 3u.

Composition of the 44 signposts:

- **10 text-bearing** (wired in `WorldText.SignTextIdForProp`): `crater_sw`,
  `clear_south`, `shrine_road`, `briarford`, `millow`, `veywatch`,
  `alden_vista`, `graves_w`, `graves_e`, `corruption`. These carry story/route
  text — **never remove**; move only.
- **15 stair/drop markers** (verticality signposting; one-way drops must be
  telegraphed before commitment — level_design rule). Keep, except where a
  text sign already stands at the same stair foot (pair 4 below).
- **19 visual-only junction/route markers.** These are the only removal
  candidates.

Composition of the 34 banners: 15 authored pairs (gate/fork/threshold/
memorial pairs — intentional, see §4) + `approach_banner` +
`banner_corruption_defender` singles + `cause_banner`/`cause_banner_north`
causeway pair across the two files. **No banner is a removal candidate**:
every banner is either half of a threshold pair or a unique story marker.

## 2. Signal hierarchy (decision rule for every pair)

Per level_design guidance-without-arrows + Eclipsia palette law
(navy = church/route, reserved accent = one meaning):

1. **Banner pair = primary threshold signal.** Tall (2.8u), navy, reads at
   distance, marks gates/forks/spine decisions. Pair integrity is sacred —
   never remove one half.
2. **Text signpost = local/story signal.** Lower (1.9u), read up close,
   carries words a banner cannot. Keep; separate from banners so the two
   signals don't visually merge into one clutter cluster.
3. **Visual-only signpost = tertiary.** Only justified where no banner pair
   or text sign already marks the decision. First removal candidate.
4. **Stair/drop signpost = safety signal.** Keep at the commitment point
   unless another sign already occupies that exact decision point.
5. Minimum separation target after dedupe: **≥3.5u** between a signpost and
   the nearest banner (about two Elyra heights; both silhouettes readable
   separately at phone size), except intentional gate clusters (§5).

## 3. The 7 close pairs (≤2.50u, cross-signal) — verdicts

These are exactly the 7 pairs the reviewer flagged: every signpost↔banner or
signpost↔signpost pair within 2.50u in authored West data.

### Pair 1 — Banner fork: REMOVE the signpost
- `banner_fork_a` (38.8, 16.2) ↔ `signpost_banner_fork` (39.2, 16.4) — **0.45u**
- Context: diagonal banner pair `banner_fork_a/b` (b at 45.2, 9.8) marks the
  sanctuary east leg (y=13) meeting the banner spine (x=42) — a primary
  spine fork. The signpost is visual-only, no text, effectively inside the
  banner's footprint.
- **Verdict: remove `signpost_banner_fork`.** The fork keeps its banner pair,
  road geometry and hedgerow/fence edges. Navigation impact: none — the
  signpost added no information the pair doesn't carry, and at 0.45u it
  reads as clutter/occlusion on the banner, not as a second signal.

### Pair 2 — Corruption defender: KEEP BOTH, move the signpost
- `banner_corruption_defender` (-35.5, 32.5) ↔ `signpost_corruption`
  (-34.5, 32.8) — **1.04u**
- Context: single story banner on the broken defender line facing the NW
  corruption source; signpost carries text `env_ch1_pool_edge`. Both are
  story-bearing and neither duplicates the other's job.
- **Verdict: keep both; move `signpost_corruption` to (-33.2, 30.6)**
  (separation 1.04u → 2.98u, on the south-east approach side where the
  player arrives from the north road). Banner stays on the defender line.
  Navigation impact: positive — banner reads as the threshold from
  distance, sign is found on approach instead of hidden behind it.
  Integrator must lane/collision-check the new spot (rubble_corruption_a
  at (-38, 32.8) is west; proposed spot is clear of it).

### Pair 3 — Graves east entry: KEEP BOTH, move the signpost
- `banner_south_road_a` (20.0, -35.0) ↔ `signpost_graves_e` (19.2, -33.8)
  — **1.44u**
- Context: banner pair a/b (b at 20.0, -41.0) straddles the south road at
  the graves east fork; signpost carries grave text `env_ch1_grave_02`
  (its west mate `signpost_graves_w` carries grave_01). The code comment
  already notes this sign was moved once to clear the banner — it is still
  too close.
- **Verdict: keep both; move `signpost_graves_e` to (16.8, -33.2)**
  (separation 1.44u → 3.67u, inside the graves entry on the shrine
  approach). Banner pair keeps the road fork. Navigation impact: the
  grave text is now read inside the graves field it describes, not on the
  road threshold; east entry still banner-marked.

### Pair 4 — Aldenmere vista stair: REMOVE the stair signpost
- `signpost_alden_vista` (13.0, 47.2) ↔ `signpost_vista_stair`
  (13.2, 49.0) — **1.81u**
- Context: text sign (`env_ch1_sign_aldenmere_gate`, "ALDENMERE ROAD. NO
  PASSAGE…") stands at the foot of `stairs_aldenmere_vista`
  (14, 48.6, 4×4); the visual-only stair signpost duplicates the same
  decision point. `signpost_vista_shelf_drop` (13.0, 52.8, band 1) marks
  the drop at the top and is a different commitment point.
- **Verdict: remove `signpost_vista_stair`; keep `signpost_alden_vista`
  and `signpost_vista_shelf_drop`.** Navigation impact: none — stair
  geometry + columns + text sign already telegraph the climb; the one-way
  drop warning at the top (the safety-critical one) remains.

### Pair 5 — Banner shrine turn-off: KEEP BOTH, move the signpost
- `banner_spine_m_b` (45.0, -4.0) ↔ `signpost_shrine_road` (45.5, -6.0)
  — **2.06u**
- Context: required spine banner pair a/b (39.0/-4.0, 45.0/-4.0) marks the
  spine threshold; signpost carries `env_ch1_sign_causeway` text and marks
  the Banner Road Shrine turn-off west through the grove-wall east entry
  gap (between wall runs at y≈-8). Currently it sits against the banner,
  north of the actual turn.
- **Verdict: keep both; move `signpost_shrine_road` to (44.8, -8.6)**
  (separation 2.06u → 4.60u, aligned with the grove entry gap it
  signposts). Navigation impact: positive — the sign now stands at the
  decision point (turn west to shrine vs continue south on spine) instead
  of decorating the banner. Validator note: `banner_spine_m_a/b` are
  required props in `validate_west_map.py`/`WestMapSelfTests.cs`; the
  signpost is not, but its text mapping must stay valid (id unchanged).

### Pair 6 — Boss clearing south entry: KEEP BOTH, move the signpost
- `banner_clear_south_b` (3.8, 23.2) ↔ `signpost_clear_south` (6.2, 23.0)
  — **2.41u**
- Context: banner pair a/b (-1.8/23.2, 3.8/23.2, band 2) frames the
  causeway→clearing boss entry; signpost carries causeway text. All three
  props are **required** by `validate_west_map.py` (QC-04 arena
  signposting) and `WestMapSelfTests.cs` — removal would fail the gate and
  weaken the climax threshold read.
- **Verdict: keep both; move `signpost_clear_south` to (7.4, 22.2)**
  (separation 2.41u → 3.74u, east verge clear of the entry lane).
  Navigation impact: banner pair frames the arena mouth symmetrically;
  text sign is read on the verge before committing, not inside the frame.
  Integrator must confirm the new spot is outside the boss-entry lane and
  escort path (companion follow route passes here).

### Pair 7 — Crater SW breach / Millow road: KEEP BOTH, move the signpost
- `signpost_crater_sw` (-12.5, -9.5) ↔ `banner_millow_road_a`
  (-15.0, -9.5) — **2.50u**
- Context: text sign (`env_ch1_sign_battlefield`) at the crater SW breach
  mouth; banner pair a/b (b at -17.5, -15.5) marks the Millow road
  junction beyond it. Two different decisions (leave crater / take Millow
  branch) currently share one visual cluster.
- **Verdict: keep both; move `signpost_crater_sw` to (-11.2, -8.2)**
  (separation 2.50u → 4.02u, closer to the breach mouth inside the rim
  gap). Navigation impact: sign reads at the breach decision; banner pair
  reads at the Millow junction beyond — sequence restored. Integrator
  must check clearance from `rubble_crater_sw_fan` (-7.5, -11.5) and the
  breach corridor.

### Result of the 7 verdicts
- Remove 2 visual-only signposts: `signpost_banner_fork`,
  `signpost_vista_stair` → signposts **44 → 42**.
- Move 5 text signposts; banners untouched (**28 West / 34 runtime**).
- No text, story marker, banner pair, or drop warning is lost.
- Every remaining cross-signal pair in West data is then ≥2.87u, and all
  7 flagged clusters meet or approach the ≥3.5u target (pair 2 at 2.98u
  is the deliberate exception: defender-line story cluster, separation
  limited by rubble/pool geometry — acceptable, revisit only if the
  fixed-camera capture still reads as one blob).

## 4. Intentional pairs — do NOT dedupe

Banner pairs at 4.4–7.0u internal spacing are threshold frames, not
duplication. Keep all: crater (1.6/5.4, 4.2), sanctuary (15.2/19.6, 12.5),
causeway (7.5, 14.4 / 7.5, 17.2), clearing south, banner fork, spine mid,
shortcut desire line (35.2, 5.2 / 30.6, 2.1), Briarford gate, Veywatch
gate, Veywatch road postern, Millow road, Millow gate, south road, graves
memorial (2.5/9.5, -27.3), north road, Aldenmere road. Removing one half
of any pair destroys the gate read and, for spine/shortcut/clearing pairs,
fails existing validators/self-tests.

## 5. Watchlist (2.5–4.0u) — keep, one optional move

| Pair | Dist | Verdict |
|---|---:|---|
| `signpost_spine_south` (45.8,-18.5) ↔ `banner_briar_gate_b` (44.4,-21.0) | 2.87u | Keep. Mid-spine reassurance before Briarford gate; different legs of the same approach. Revisit only if capture shows clutter with the gate pair. |
| `signpost_briarford` (39.2,-24.0) ↔ `banner_briar_gate_a` (39.4,-21.0) | 3.01u | Keep — intentional gate cluster: text sign inside the gate pair frame is the settlement-entry read. Exempt from ≥3.5u rule. |
| `signpost_ridge_bend` (53.8,20.6) ↔ `signpost_vey_shoulder_stair` (54.8,23.6) | 3.16u | Optional move: `signpost_ridge_bend` → (52.6, 19.8) (→4.39u) so the scout-cache payoff sign and the stair sign don't merge. Low priority. |
| `signpost_sanct_west` (11.2,13.6) ↔ `cause_banner` (7.5,14.4) | 3.79u | Keep. Authored causeway decision point (comment in WestMapLevel); sign at west mouth, banner pair on causeway. |
| `signpost_vista_stair` ↔ `signpost_vista_shelf_drop` | 3.81u | Moot after pair-4 removal; shelf-drop sign stays as the band-1 drop warning. |

Also noted, out of dedupe scope but worth an integrator glance:
`signpost_north_road` (-38.5, -13.0) sits ~37u south of the north-road
banner pair (y=24) it is named for — it actually marks the Millow east
approach. Rename or re-comment when touched; do not move (its position
serves the Millow lane). `signpost_south_road` (-17.0, -34.8) similarly
marks the south road's west end, far from the graves-east banner pair —
correct placement, misleading name only.

## 6. Exact integrator edit list

Authored source is `Assets/Data/WestMapLevel.cs`; `Maps/west.tmx` +
`Assets/Data/TiledWestMap.cs` must round-trip equal (validator fails on
drift — edit authored C#, then `python3 Tools/tiled_pipeline.py export`,
or edit both in the same change per Docs/TILED-PIPELINE.md).

1. **Delete line** `Prop(level, "signpost_banner_fork", 39.2f, 16.4f, …)`
   (WestMapLevel.cs:345 at audit time).
2. **Delete line** `Prop(level, "signpost_vista_stair", 13.2f, 49f, …)`
   (line 887).
3. **Move** `signpost_corruption` (-34.5, 32.8) → **(-33.2, 30.6)**
   (line 700).
4. **Move** `signpost_graves_e` (19.2, -33.8) → **(16.8, -33.2)**
   (line 659; update its trailing comment).
5. **Move** `signpost_shrine_road` (45.5, -6.0) → **(44.8, -8.6)**
   (line 377).
6. **Move** `signpost_clear_south` (6.2, 23.0) → **(7.4, 22.2)**
   (line 323).
7. **Move** `signpost_crater_sw` (-12.5, -9.5) → **(-11.2, -8.2)**
   (line 336).
8. *(Optional, watchlist)* **Move** `signpost_ridge_bend`
   (53.8, 20.6) → **(52.6, 19.8)** (line 514).
9. Re-export Tiled (`Tools/tiled_pipeline.py export`) so TMX +
   `TiledWestMap.cs` match; prop count drops by 2 (495 → 493 at last
   recorded count — confirm against the frozen tree, ground work may have
   changed totals).
10. No `WorldText.cs` change: both removed signposts are unmapped
    (visual-only); all moved signposts keep their ids and text.
11. No validator/self-test change expected: neither removed id appears in
    `validate_west_map.py` required lists or `WestMapSelfTests.cs`
    signposting array (verified by grep at audit time — re-verify on the
    frozen tree before landing).

## 7. Verification after landing (integrator/reviewer)

- `validate_west_map.py` ALL PASS (incl. lane-through-prop check on the 5
  moved signposts — none may sit in a road centreline or blocking
  footprint), Tiled round-trip PASS, `validate_level_walk.py` 10/10,
  self-tests green.
- Branch signposting invariant still holds: every tested junction
  (banner fork, ford, both Veywatch posterns, graves north entry,
  Millow/Briarford gates, banner shrine) has a signpost or banner pair
  within 4.0u (CH1-BRANCH-WALKTEST.md) — pair-1 removal keeps the fork's
  banner pair, so this still passes.
- Fixed-camera Unity captures at the 7 clusters, phone size + 50% +
  grayscale: each cluster must read as two separate signals (or one, where
  removed) with the route decision legible. Real screenshots only.
- Uncoached walk probe: banner fork → shrine turn-off → Briarford gate,
  and crater breach → Millow junction; hesitation at either fork means the
  separation failed and pair 1/5/7 verdicts get revisited before any
  further removal.

## 8. What this plan deliberately does not do

- No banner removal, no text-sign removal, no drop-warning removal.
- No new signposts/banners (density goes down, not sideways).
- No file deletions by this agent (plan-only scope; the two prop removals
  above are level-data edits for the integrator to land and verify).
- No claim that 42 signposts is "final" — candidate level, Gate 1A not
  passed; final call is the independent reviewer's after captures.
