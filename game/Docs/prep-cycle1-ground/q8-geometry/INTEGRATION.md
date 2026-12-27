# Q-8 geometry — integration pack (maker evidence only, NOT QC)

Status: prep only. Live Unity tree was read-only and is **not integrated**.
Gate 1A not passed (0/2), Q-1 RED, Q-8 exit FAIL (built) until this pack
is integrated and independently QC'd. Maker ≠ checker: no PASS verdict
for own work. Skills: eclipsia-autonomous-studio, level_design,
eclipsia_game_dev. Authority: roadmap STATE + §5 Q-8 + §6.1; prior prep
`~/workspace/studio-prep/q8-west-opening/` (REPORT + QC-VERDICT +
unified register) built on, not redone. Live hashes at generation:
WestMapLevel `e3bbd296e1ba`, WestEncounterPlacement `2838097b1149`,
validate_west_map `6b968d27c10e`, WestMapSelfTests `1117b009b6c3`,
TiledWestMap `3887306a76df` (match prior QC stamps). Fix-round live
hashes: VisualKeyMap `2b3c9a1536a0`, VisualKeySelfTests `2053ca3020b4`,
EnemySelfTests `f4db3dcab13c`.

## What the patch does (9 files, `q8-geometry.patch`, 652 lines)

Files: `Assets/Data/WestMapLevel.cs`, `Assets/Data/TiledWestMap.cs`
(hand-mirror, see step 4), `Assets/Data/WestMapSelfTests.cs`,
`Assets/Gameplay/Enemies/WestEncounterPlacement.cs`,
`Assets/Gameplay/Combat/SaveLosSelfTests.cs`,
`Tools/validate_west_map.py`, plus fix-round (QC findings 1–4)
`Assets/Data/VisualKeyMap.cs`, `Assets/Data/VisualKeySelfTests.cs`,
`Assets/Gameplay/Enemies/EnemySelfTests.cs`.

1. **Border/crossing geometry.** 16 generic `west_edge_*` walls →
   61 diegetic sub-props + 5 mouth closure props **in the border line**
   + 44 apron/dressing/pocket insets. Continuous coverage per segment
   (no gap/overlap, sim-proven). Kinds: corruption `crystal`, ridge/
   embankment `rubble`, deep-marsh/thicket `pool` (tall **flag** +
   blocking, but height 0.05 — see Q-2 condition below; reed/thicket
   dressing insets), `wall` only on n_1 (labelled Aldenmere
   retaining wall, Phase B cliff) and n_2 (city precinct wall).
   Zero literal invisible walls: every blocking prop is a visible kind
   with height > 0 (sim check over all 591 props). **Q-2 condition
   (QC finding 5, not a visual pass):** the 25 border marsh pools are
   tall-flag/blocking at height 0.05 and `pool` renders
   `prop_corruption_pool`; only the two `*_deep_marsh` closures match
   the builder's clean-water id split. The diegetic marsh read is
   unproven until Q-2 supplies the water/marsh key + dressing.
   **Q-2/Phase-B read debt (QC finding 9):** `crossing_e1_cordon` and
   `gate_s1_causeway_barrier` are kind `gate` → `prop_gate_marble`
   (Aldenmere read) for a church cordon / flood barrier; acceptable
   greybox only, labelled here and asserted in the validator.
2. **QC geometry flaws fixed.**
   - E1: mouth `crossing_e1_cordon` (gate) on **e_3 y34..38**, aligned
     to `signpost_vey_east_postern` (54,35.5); lead inset (52,61.2)
     north edge rejected/absent. Banners/signpost apron at x61.5–61.8.
   - A2: mouth `crossing_a2_corruption_seal` (crystal) on **n_0
     x-38..-34**; lead inset (-14,61.2) on n_1 wall rejected/absent.
   - S1: mouth `crossing_s1_flood` on **s_3 x40..44** (lane x42,
     `signpost_briar_south`); s_2 is marsh flank, no mouth. Church
     barrier + banners + causeway-stone flanks on the apron.
   - S2: mouth `crossing_s2_deep_marsh` on s_0 x-54..-50, broken
     footbridge stub + tendril, west-bank apron.
   - E2: mouth `crossing_e2_deep_marsh` on **e_0 y-44..-41** via the
     south-of-orchard lane (q8a y-34.5..-31.5 lane through
     `terrace_orchard_east_bank`/`orchard_fence_e` rejected). BFS+hug
     proof in `validate_q8_geometry.py`: apron (59,-43) reachable
     pre-boss and returns to sanctuary; south lane y=-43 x54..60
     contiguous; mouth cells blocked; path never crosses
     `orchard_fence_e`, enters the orchard terrace only via authored
     `stairs_orchard_bank` (band-1 cells x59,y-36..-40) then south
     drop to the lane; broken-plank stub + signpost + reeds at mouth.
   - A1: `gate_aldenmere_vista` retained locked; cordon banners added
     on the shelf. Vista shelf open pre-boss (Q-8b): checkpoint gate →
     non-blocking arch + split pylons `column_checkpoint_pylon_w/e`
     (13.7/17.7,48) so the arch does not clip the lane. Behind-gate
     cell (16,58) still unreachable pre/post.
3. **Cadence leg-content.** 3 micros → minor (`millow_road` secret,
   `south_graves_road` secret, `veywatch_road` landmark; total stays
   17, meaningful 11→14, micro 6→3, no new anchor/major — §6.1/§6.2),
   pocket props, north-road spire signpost, +2 west_wilds packs
   (`millow_road_ambush` threat 8, `south_graves_patrol` threat 9;
   5 live each ≤6, ≤2/role, existing roles). Every combat-labelled
   zone now holds a pack or authored beat (causeway build beat +
   clearing boss exempt by design). Telegraphs: Ch.1 attack-token cap
   is 1 (`TelegraphRules.AttackTokensChapter1`), so simultaneous
   telegraphs ≤1 ≤3 by construction; in-engine token behaviour NOT RUN.
   Meaningful-only BFS cadence: p50 3.85s / p90 6.92s / max 10.77s run
   (walk 6.25/11.25/17.5) — numeric pass is vacuous at 128u; leg
   content is the discriminating metric (`cadence-recompute.json`).
   Leg content is now path-proximity checked (QC finding 6): primary
   anchor ≤8u and every anchor ≤10u of the BFS shortest leg (Millow
   lore marker is a disclosed 9.8u detour; pack 7.0u). Whether legs
   *feel* non-empty remains a probe/playtest judgement, not a sim
   result.
4. **Route-graph CSV defect fixed.** `route-graph-fixed.csv`: single
   header, **43 directed edges** (prior file: duplicate header line 5,
   42 rows, missing Gate1A `sanctuary->causeway dawnbrand_resonance`).
   Gated edges exactly 3 (resonance ×2 directions, remnant_broken ×1).
5. **Validator/self-test truth updated** in-patch: edge sub-props 61,
   crossing closures present, no generic wall outside n_1/n_2, border
   marsh pools blocking, vista open pre-boss, packs 7/33, west_wilds
   packs, checkpoint arch non-blocking + pylons blocking, SaveLos
   city-gate-occludes / arch-does-not-occlude.
6. **QC fix round (findings 1–4).** (1) VisualKeySelfTests: deleted
   `west_edge_n_0`→marble expectation replaced by surviving
   `west_edge_n_2_a`/`west_edge_n_1_a`, plus crossing-closure,
   corruption-crystal and lore-marker assertions. (2) Lore markers
   `marker_*_lore` get an explicit VisualKeyMap `_lore` case →
   existing `prop_white_crystal_secret` glint key (no null/grey
   fallback; unknown markers still return null). (3) EnemySelfTests
   `packs.Count == 5` → `7`. (4) Corruption-ridge crystals
   (`west_edge_n_0_*`, `west_edge_w_3_*`, `crystal_a2_a`,
   `crystal_s2_tendril`, `crystal_border_w3_a`, A2 seal) get an
   explicit VisualKeyMap border-crystal case → existing registry key
   `prop_crystal_corruption` (purple), never Elyra-white
   `prop_white_crystal_cluster`. Validator mirrors PropKeyFor over
   all 591 props (0 null) and anchors the mirror to the patched C#
   source text; in-engine compile/self-tests remain NOT RUN.

## Dependency order vs Q-2 (and Q-0/Q-1)

1. **Q-0 frozen baseline first** (board: Q-0 done frozen `d17bde29`;
   re-verify hashes above — if live drifted, regenerate with
   `generate_patch.py`, which fails closed on anchor drift; never force).
2. **Q-8 greybox alongside Q-2, same layout truth, disjoint hunks, one
   integrator.** This pack owns border/crossing/pocket *geometry and
   kinds*; Q-2 owns final border *read* (ridge/cliff kit, marsh/clean-
   water visual key — `pool` still renders the corruption sprite —
   ecotones, ground under dressing). Do not claim final border art
   from this pack; Phase B kinds (cliff/marsh/cordon) need VisualKeyMap
   cases + 256 PPU candidate art + independent QC.
3. Separate tickets, not in patch: Q-8c corruption hazard rule (A2/NW
   danger gate is a physical crystal blocker until then), patrol
   behaviour (packs are static homes), guard-line/lore dialogue
   (Ch.1 scope, early-arrival tolerant), banner-shrine respawn honesty,
   ElyraController/GreyboxBootstrap checkpoint-toggle cleanup (toggles
   are null-safe no-ops with the open arch; SaveLos truth is patched).

## Coordinator integration steps (exact)

```bash
cd ~/workspace/Eclipsia
git apply --check Docs/prep-cycle1-ground/q8-geometry/q8-geometry.patch
git apply Docs/prep-cycle1-ground/q8-geometry/q8-geometry.patch
python3 Tools/validate_west_map.py            # expect ALL PASS
python3 Tools/tiled_pipeline.py export        # regen Maps/west.tmx from WestMapLevel
python3 Tools/tiled_pipeline.py import        # regen TiledWestMap.cs (comments-only diff vs patch)
python3 Tools/tiled_pipeline.py validate      # expect round-trip PASS
# full self-tests incl. WestMapSelfTests + SaveLosSelfTests (project runner)
python3 Docs/prep-cycle1-ground/q8-geometry/validate_q8_geometry.py ~/workspace/Eclipsia --out-dir /tmp/q8-out
#   ^ ROOT is parameterised (argv[1] or Q8_ROOT; outputs --out-dir/Q8_OUT_DIR,
#     default prep patched/ + beside script). Post-integration MUST pass the
#     integrated root, or it re-validates the prep tree.
```
Rollback: revert the 9-file hunk set **plus `Maps/west.tmx`** (and any
tileset outputs regenerated by `tiled_pipeline.py export` — e.g.
`Maps/eclipsia_ground.tsx` / tiles PNG if touched), then re-run
export→import→validate so the Tiled mirror cannot diverge; stable ids, no save/flag
migration (POI ids/coords unchanged, kind/name only; no new zones/
edges/flags/sanctuaries/settlements/bosses/enemy families).

## Maker evidence (ran on prep copies only, live untouched)

- `generate_patch.py` → `copy/` (pristine) + `patched/` + patch.
- Apply-check on a fresh copy: `git apply --check` + apply OK, tree
  identical to `patched/` (`apply-check.log`).
- `validate_q8_geometry.py`: **80 PASS, 0 FAIL** (`validation.log`) —
  incl. visual-key coverage mirror (591/591 non-null, 11 corruption-
  ridge crystals purple, 3 lore markers resolved), Q-2 marsh/marble
  debt labels, leg anchor path-proximity; also re-run against a
  pristine-applied tree via parameterised ROOT (80 PASS) —
  coverage, mouths, invisible-wall scan, BFS reachability/soft-lock
  (13,975 cells return to sanctuary), aprons, E2 lane/path audit, hug
  ring offset-2u (439 reachable / 26 visible-blocked / 23 behind
  sealed A1 / 0 unexplained), cadence p50/p90/max, legs, packs/zones,
  route graph 43.
- Patched `Tools/validate_west_map.py` on `patched/` tree: **ALL PASS,
  413 PASS lines** (`validate-west-map-patched.log`).
- `git apply --check` against the live tree: exit 0 (check only,
  nothing applied); pristine-copy apply tree identical to `patched/`.
- Tiled round-trip on a copy: export → import → validate **PASS**
  (591 props, 13 zones, 43 edges, 17 POIs); generated TiledWestMap
  differs from hand-mirror only by comments (`tiled-roundtrip.diff`).

## NOT RUN (never PASS)

Uncoached open-region probe (n≥3, marker-off, diary) — Q-8 cannot exit
without it; in-engine border hug walk-test incl. dash; camera-clamp
corners; cliff/marsh final read (Q-2); corruption hazard (Q-8c);
patrols; guard dialogue; telegraph token behaviour in-engine;
Unity compile/self-tests in-engine (C# not compiled here — data/sim
only); device/POCO proof. Independent QC must re-run validators +
hug/probe on the integrated revision (maker ≠ checker).
