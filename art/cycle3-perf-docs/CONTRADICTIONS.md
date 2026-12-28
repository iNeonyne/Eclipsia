# Docs vs latest canon — contradictions (Cycle 3 perf/docs)

Canon order: Neonyne latest > `gdd-canon.md` (§30 open world
2026-12-27 supersedes §29; §3.4 ultimate self-damage balanced,
never punishing/lethal, never below 1 HP) > handoff docs 00–07 >
writer packs. Fixed copies in `docs-fixed/`; live docs NOT edited
(coordinator integrates doc 06 first, then mirror).

## Fixed in pack copies
1. **REFERENCE_GAME_STUDIES.md:38** — "linear-with-branches (canon
   §29, not open world)" contradicted §30. Fixed copy states §30
   open world, ordered main-quest chain, diegetic soft gating.
2. **Roadmap header stale (Cycle-2 block newest)** — Q-10/11/12/14
   statuses predate Cycle-3 conditional prep. Fixed doc-06 copy adds
   Cycle-3 revision block (66/66, 21.9532/12.0547, 149.1 FAIL,
   Q-12 FAIL 4/16 root cause, Q-14 44-case + D4). Mirror copy
   byte-identical (SHA-256 `c4900790…`, 94,529 B both).
3. **Roadmap §6.2 side-quest ledger** — "West planned 2/2 (Tomas,
   Veywatch register)" : Veywatch register retired (gdd §24.10);
   West pair is `sq_west_second_bowl` + `sq_west_names_tomas_sold`.
   Fixed in copy.
4. **Roadmap Q-1 exit "validators 22/22"** — stale; gate now runs
   24 validators (5 core + 19 extra, `run_gate.py`). Fixed to 24/24.
5. **Brief "Q-14 38-case corpus"** — stale; corpus of record is
   44 cases (38 pack-A + 6 deduped pack-B), manifest `8f207365…`.
   Roadmap already correct; do not quote 38.

## Decision-owed (annotated, NOT silently decided)
6. **D-X1 Ch.1 side-quest opening** — canon DAG + quest source open
   Second Bowl Ch.1 after first meal; `chapter1-world-text.md:15`
   said "No side quest opens in Chapter 1" citing superseded §29;
   roadmap ledger counted C1 newly unlocked 0. Writer continuity QC
   (cycle3-writer) ruled hierarchy favours Ch.1 opening but ledger
   is a live production decision. Pack annotates both copies
   DISPUTED/UNRESOLVED. Coordinator must decide + update losing docs
   before Second Bowl integration. Tomas pack additionally FAILs QC
   on dialogue authorisation (C2 text drafted early) — quarantine.
7. **D4 sanctuary ID vs decision #13** — live code registers
   `sanctuary_banner_road` as respawn/fast-travel node; roadmap #13
   demoted it to shrine POI. `millow_shrine` is test-only, never a
   real node. Implement #13 or formally reverse it at seeding;
   never silently seed either ID set (evidence:
   studio-prep/cycle3-perf/q14-fix/SANCTUARY-ID-D4.md).

## Checked aligned (no contradiction)
- **Open world §30** correctly stated in docs 00:280, 02:25, 03:181,
  06 STATE/§4; §29 only as tombstone (06:1205) except item 1 above.
- **Ultimate self-damage**: docs 00:150, 01:57, 02:65, 03:96,
  05:274, 06:507 all "never punishing/lethal, never below 1 HP";
  code `ElyraStats.cs` 8% max HP, floor 1.0, validator + self-tests
  enforce. Tension noted, not contradiction: at 50/1000 HP the price
  is 49 (to floor) — "modest share" is of max HP; coordinator may
  cap payable share of current HP if hoarding is observed in playtest.
- **Writer structure**: main chain ordered/unskippable, side quests
  2/region (10), lore hint-tier only — consistent across 01/02/06
  and cycle3-writer packs except D-X1 above.
- **Mirror claim**: doc 06 = roadmap mirror byte-identical today
  (`36436ebb…`, 1,253 lines) — claim true; fixed pair preserves it.
