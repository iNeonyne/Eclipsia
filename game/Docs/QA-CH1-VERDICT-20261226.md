# Eclipsia Chapter 1 — QA verdict (2026-12-26, ~14:42–14:48 UTC)

Independent QA. No game/art/map code edited; QA-owned changes only in
`Tools/` (validators, manifest, audit script, README) + this doc. No
APK built (needs Neonyne go), nothing published/pushed/deleted.
Skills: `game_making_workflow` (QA team, maker != checker, §5 proof
annotations + mutation check), `eclipsia_game_dev` (Gate 1A split,
candidate != final, 120 FPS/POCO budgets).

**Tree-unfrozen caveat (binding):** parallel teams edited throughout.
Gate stamp 14:42 UTC `6ccd2fdfcae90f0b` (2,806 files) held during
that 47 s `--fast` run, but VisualKeyMap.cs changed 14:43:25 UTC and
cast256 sheets landed 14:44:42–14:45:44 UTC mid-audit. Every number
below is timestamped; none is a frozen-tree gate verdict. Rerun
`python3 Tools/run_gate.py` on a frozen tree before quoting any of it
as Gate evidence.

## Verdict: Gate 1A NOT passed (neither 1A-Greybox nor 1A-Production)

## 1. Stale validators — fixed + mutation-tested [ran]

Prior QA round (14:27 UTC) already fixed the pixel-perfect camera
string-match (const-chain resolver); re-verified this round:
`validate_pixel_perfect_camera.py` 16/16, `--self-test` 14/14 incl.
8 mutations rejected (PPU/band/ortho drift, broken reference,
unresolvable expression). Two NEW stale checks found and fixed:

- **Material crystal sample path** (`validate_material_env.py`):
  sampled the deleted `Resources/Production/Environment/` duplicate
  (dead copy; runtime loads flat `Production/<file>`, all other
  samples use the Presentation source of truth). Repointed to
  `Presentation/Production/Environment/prop_white_crystal_cluster.png`,
  same caps; measured white 88.0% vs 55% floor, so no weakening.
  Added `--self-test` (5/5): stale Resources path and renamed sample
  mutations are caught. Validator now **61/61 PASS** (was 54/55).
- **Asset registration bookkeeping** (`validate_asset_naming.py` +
  manifest): 50 grandfather entries pointed at deleted files
  (40 Resources/Environment duplicates whose Presentation twins all
  exist, elyra_production_sheet, 9 sanctuary_shrine_v3 frames).
  Added `--prune-stale-grandfather`: removes only absent grandfather
  paths, **refuses while any on-disk asset is unregistered** (can
  never silence a new asset), never prunes newAssets. Self-test
  26/26 incl. 4 prune mutations. Dogfooded: pruned 50, 742 remain,
  naming **9/9 PASS** at 14:44 UTC.
- **Then the tree moved again:** cast256 8-dir sheets landing
  14:44–45 UTC are unregistered (lowercase names, stub 59-byte
  metas, `Resources/Production/` root), so naming correctly FAILs
  8/9 again at 14:47 UTC (onDisk 984, unregistered = cast256 set).
  Owner: art/integrator — rename/register to standard
  (CHAR_..._256 density root + Presentation pair + real import meta)
  or record an explicit exception. QA does not grandfather them.
- Benchmark staleness risk flagged, NOT flipped: its directional
  check only scans `CastHD/*_hd.png`, so it cannot see cast256
  sheets. The FAIL stays correct until those sheets are registered,
  integrated and independently QC'd — presence on disk is not a pass.

Validator suite at 14:46 UTC: **21/22 PASS** (only asset_naming,
cast256 above). Soft passes still inside: iso-tiles 4 GAPs
(20 transition pieces/pair owed), architecture kit 15 art_needed,
audio 82/111 wired.

## 2. Fresh-save headless playthrough + edge cases [ran]

Harness exists and is layered; no single fresh-save-to-complete
end-to-end sim, but the chain is covered piece by piece:

- Spine: `Chapter1SelfTests` PASS — full chain walk
  awakening→approach→sanctuary→Dawnbrand resonance→causeway→boss→
  Briarford meal→close→complete, out-of-order/duplicate events
  ignored, death never regresses, restore-by-step-id.
- Branches: `validate_west_map.py` ALL PASS (452 props, 13 zones,
  17 POIs; walkable fresh 13,777 / pre-boss 13,991 / post-boss
  14,087 cells; resonance gate seals clearing, vista sealed
  pre-boss, drop return loop) + `validate_level_walk.py` 10/10
  (boss arena 93% free floor). Branch legs per
  Docs/CH1-BRANCH-WALKTEST.md. Fresh-state branch access finding F1
  (settlements reachable pre-resonance) still needs story-owner
  dialogue verification.
- Save/load: `SaveSelfTests` + `SaveLosSelfTests` (folded into
  IntegratorSelfTests) PASS — roundtrip, truncated→backup fallback
  + corrupt quarantine, newer-schema refused untouched, v0
  migration, tamper/checksum, invalid values refused, autosave
  throttle + manual separation, crash-mid-write survives,
  GameSaveSession forward-only step capture/restore reconciliation
  (legacy complete→meal demotion, boss-cleared→meal, seen-flags).
- Death/sanctuary: `SanctuarySelfTests` PASS — discover-once,
  rest heal/respawn/autosave, travel refusals (undiscovered/
  unknown/self/combat/sealed), death→last sanctuary full revive +
  death count, no-sanctuary fallback spawn, save roundtrip,
  unregistered-id fallback, held-rest respawn rules.
- Boss reset: `IntegratorSelfTests` PASS — arena corner does not
  reset, arena exit resets HP+phase, dead boss never resets alive;
  boss windups 0.85–1.15 s, ≤3 telegraphs enforced.
- **Regression:** full self-tests 14:44 UTC = **26/27 suites**
  (claimed 27/27 earlier). `VisualKeySelfTests` FAIL x2:
  "secondary lane not on road ribbon at 54,19", "Veywatch ridge
  lane not lane tile: tile_grass_road_edge" — after 14:39–43 UTC
  VisualKeyMap/WestMapLevel edits. Owner: level/visual team.
  Roslyn compile 8/8 assemblies OK. Unity EditMode/PlayMode still
  compile-checked only, never run in-engine; no uncoached/blind
  playtest. Headless chain PASS != playable feel.

## 3. Performance audit, headless [ran: Tools/qa_perf_accessibility_audit.py]

New QA tool, computes from tree. 5 PASS / 10 WARN / 5 FAIL findings.

- Renderers: worst-case 3x3 ring arithmetic 1,314 vs 2,000 budget
  (34% headroom); editor-counted real ring ~1,117–1,151 recorded.
  Draw-call hard cap 120 has **no headless counter** — batching
  depends on shared materials/atlases; needs frame-debugger count.
- Particles: env 120 of global 300 normal cap (500 peak ult/boss),
  admission code-enforced; no live device counter.
- Streaming: 9 active / 13 resident cap, but UnloadRadius 2 permits
  25 resident unbounded — cap enforcement unproven; QC-05 hitch open.
- **Texture memory FAIL (biggest new risk):** Assets/Resources =
  464 PNGs, 469 Mpx = **1,790 MiB RGBA32 if all resident**
  (compression 0, mipmaps off per naming standard/sampled metas).
  26 textures exceed the 2,048px atlas budget, 17 exceed 4,096px.
  cast256 enemy sheets 4,608x6,144 = **108 MiB each** resident;
  Elyra body+shards 256 sheets alone **144 MiB**. 256 PPU
  quadruples texels vs 128; sheet trim/pack or ASTC decision is
  unmade and must land before Gate 1A-Production. Resources also
  ships in-build regardless of load.
- 120 FPS: 8.33 ms frame / 5.4 ms sustained target is arithmetic;
  dynamic-res ladder breaks integer texels (asserted conflict);
  zero thermal-soak evidence. No POCO verdict claimed or possible
  headless.

## 4. Accessibility audit, static [ran: same tool]

- Touch PASS: smallest action button 144 ref-px = **65dp** on POCO
  class (2712x1220, ~446 dpi, scale 1.26); Attack 83dp. Floor 48dp.
  Thumb reach still a device verdict.
- Text FAIL x4: dialogue body 15.4dp (pass, prefer 16+), dialogue
  hint 10.0dp, HUD label 13.6dp, HUD small 9.5dp, HUD bar 10.4dp.
  No text-scale setting exists. Owner: UI.
- Telegraph PASS (static): boss windups 0.85–1.15 s, Circle/Cone
  geometry, alpha floor 0.80, edge pulse/lock, shape+pattern
  non-colour channel (GameFeelRules). In-engine readability at
  phone size unproven; VFX sets FAIL final grading.
- Colour-only WARN: red telegraph / purple corruption / white
  crystal colour-coded with outline+shape redundancy, but no
  colour-blind simulation evidence. Credit: shake slider,
  reduce-flash, left-handed HUD wired in PauseMenu.

## 5. Benchmark + Gate 1A checklist, blockers ranked

Benchmark 14:46 UTC: **27 PASS / 10 WARN / 4 FAIL** (was 27/11/4;
one WARN cleared since). FAILs unchanged: (1) cast/enemies/boss
8-dir sheets (cast256 landing, unregistered/un-QC'd — see §1),
(2) Elyra/cast final grading, (3) VFX final grading x4 sets,
(4) Gate 1A/POCO proof absent.

Ranked remaining blockers to Gate 1A:

1. **POCO device proof absent** — no thermal soak, sustained
   120 FPS, touch verdict, device playtest. APK needs Neonyne go.
   Blocks 1A-Production outright; texture-memory FAIL (§3) makes
   the soak result genuinely uncertain.
2. **Final grading FAILs** — Elyra/cast, VFX x4; strictly-final
   remains the HD-10 props class, everything else candidate.
   cast256 must register + integrate + independent QC before the
   8-dir FAIL can move.
3. **Texture memory / compression decision** — 108 MiB sheets,
   144 MiB Elyra pair, 26 over-atlas textures (§3).
4. **VisualKeySelfTests regression** (26/27) + naming red on
   cast256 — suite cannot go green until owners land fixes on a
   frozen tree.
5. **No uncoached playtest; EditMode/PlayMode never run in Unity;**
   QC-05 streaming hitch, QC-08 map size open.
6. **Accessibility text sizes** (§4) + colour-blind simulation.
7. Release identity (debug signing, icon/splash, dev package,
   credits/privacy) — unchanged from QA-RELEASE-IMPROVER-AUDIT.

Gate 1A checklist: [x] headless spine/branch/save/sanctuary/boss
logic; [x] validator suite trustworthy (stale checks fixed,
mutation-tested, truth gate stamps tree); [ ] frozen-tree green
gate; [ ] 8-dir cast registered+QC'd; [ ] Elyra/cast/VFX final;
[ ] texture-memory decision + residency proof; [ ] in-engine
PlayMode + uncoached playtest; [ ] POCO soak/touch/FPS (Neonyne
APK go); [ ] placeholder inventory zero for 1A-Production.
