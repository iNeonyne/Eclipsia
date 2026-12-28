# CAST8-07 sprite validator gate — cycle6 (maker lane)

Date: 2026-12-28. Maker only; **independent code QC owed** (makers
never self-QC). No git add/commit/push, `workflows/` untouched
(read-only: `121-hd2d-sprite-cast-contract.md` §1/§2/§3/§5/§8/§9),
no asset edits. Input census: `studio/evidence/cast8dir-cycle3/`
CAST8-07 ticket ("run staged sprite_validator over cast_ch1 +
npc_detailed runtime sets, record waivers; fix or waive before
CAST8-01 binds those sets").

## What was built

- `game/tools/sprite_validator.py` (665 lines, PIL-only) — placed
  under `game/tools/` because `tools/studio/` is excluded from
  studio commits. It extends the staged
  `tools/studio/sprite_validator.py` per-frame checks (left
  untouched; the two now duplicate the per-frame core — QC /
  integrator to retire or sync the staged copy, since 121 §9 names
  the `tools/studio/` path) with the batch checks a cast handoff
  actually needs:
  - **SpriteFrames `.tres` sets**: every AtlasTexture region / loose
    ext_resource frame is cropped and checked as a cell (aliases
    deduped; `portrait*` anims skipped, portrait cell is separate).
  - **Direction completeness per tier** (121 §2/§3): every state
    must carry all 8 (or `--directions 16`) directions; tier-required
    states must exist (elyra idle/walk/run/attack*/hurt/death;
    named idle/walk/talk; background idle/walk; enemy/elite
    idle/walk/attack/hurt/death, elite + modifier tell; small/boss
    idle/walk-or-move/attack/hurt/death); frames/dir uniformity
    WARN. Contract exceptions: Elyra death s-only, Elyra interact /
    named talk s/se/sw, bare talk/portrait/work front-only.
    `--no-directions` = partial-set mode (per-frame checks only).
  - **Per-frame**: exact cell per tier (256×384 cast default,
    small 192×288, boss 384×512, shard 64×96, plus an
    `elyra-shards` baked-layer tier); alpha present (incl.
    palette/tRNS); opaque fraction 5–85%; semi-transparent share
    ≤3% PASS / >3% WARN / >5% FAIL (120 M8); opaque-bbox padding
    ≥2px, transparent corners; **feet baseline y=368** (scaled by
    cell height; FAIL >12px off, WARN >4px) + feet-centre centroid
    of the bottom band (WARN >24px, FAIL >40px from x=128).
  - **Identity colours**: white/purple/red counts always reported
    (WARN if nearly absent for Elyra); **navy FAIL on every tier**,
    saturated blue FAIL for Elyra / WARN elsewhere.
  - **Shards**: `--expect-shards 12` counts shard/crystal files or
    validates a shard-form JSON manifest (every frame entry exactly
    12 unique shard indices); shard-tier frames white-dominant.
  - `--summary` (one line per set + fail-reason histogram) and
    `--json` (per-frame metrics for the batch manifest).
    Exit 0 PASS / 1 FAIL / 2 usage-IO.
- `game/tools/tests/test_sprite_validator.py` — 17 synthetic-fixture
  unittest cases (good cell, wrong cell, no alpha, palette tRNS,
  semi share, alpha-254 body, navy-vs-purple, feet baseline +
  baked-shadow, edge contact, death fade, shard white, complete
  enemy `.tres`, missing direction/state, named talk exception,
  partial mode, shard manifest, CLI exit codes). **17/17 PASS**
  (`python3 game/tools/tests/test_sprite_validator.py`, ~4s).
  Maker tests are not QC.

### Definition decisions (QC to confirm)

1. **Navy requires G>R** (blue hue ≤~235°); R≥G is the purple
   family (hue ≥240°, per navy-cycle3 audit). Without this, Elyra's
   dark purple cloak flags 5,382 "navy" px/frame; with it, Elyra
   idle = 0 and the whole body set totals 331 navy px over 376
   frames with no frame over threshold — matching the recorded
   "runtime Elyra clean ~0.01%".
2. **Semi share**: RGBA sources keep the census definition
   (semi = alpha 1–253; alpha 254 opaque) so the known spot-check
   reproduces exactly (below). Palette/tRNS atlases quantise body
   alpha across 250–254, so palette sources count alpha ≥250 as
   opaque; otherwise the whole body flags (~53% on cast_ch1).
3. **Opaque bbox** (alpha >128) defines feet baseline / edge
   contact, so faint baked shadow/glow (alpha 47/80/100 masses)
   does not move the baseline: Alba idle bbox bottom = 368 exactly
   (381 with any-alpha bbox).
4. **Death state**: semi share, fully-transparent fade endpoint,
   feet baseline/centre downgrade FAIL→WARN (121 §3 death = fade;
   fallen pose). All other states keep full gates.
5. `crystal_shard_2d.png` correction to cycle3 census: it **does**
   carry alpha (palette tRNS); the staged tool's mode check missed
   it. It still FAILs cell 44×88 ≠ 64×96 + edge padding.

## Census run (2026-12-28, working tree)

Commands (all `--summary` unless noted):
`--tier elyra …/elyra_ch1/elyra_body_spriteframes.tres`;
`--tier elyra-shards …/elyra_shards_spriteframes.tres`;
`--tier elyra --expect-shards 12 …/elyra_shard_forms.json`;
`--tier shard --no-directions --expect-shards 12 …/crystal_shard_2d.png`;
`--tier named cast_ch1/{alba,nia,maren}_cast8dir_spriteframes.tres`;
`--tier background npc_detailed_ch1/spriteframes_y368/*.tres`;
`--tier enemy cast_ch1/{banner_warden,husk_runner,remnant_soldier,
battlefield_brute,pool_acolyte,standard_remnant}_core8dir_…`;
`--tier small cast_ch1/grave_mite_core8dir_…`;
`--tier boss cast_ch1/corrupted_remnant_boss_{core8dir,phases}_…`.
Full-set `.tres` per character only; `*_idle8dir_*` / no-dir subsets
are partial sets (run with `--no-directions` if gated separately).

| Set (tier) | Frames | Verdict | Why (fail frames / batch) |
|---|---:|---|---|
| Elyra body (elyra) | 376 | **FAIL** | semi >5% ×344 (max 28.7% non-death), edge contact ×28 (ultimate ×19), feet baseline ×20 (dash/kneel), feet centre ×2. Directions/states complete; navy clean (331px total, no frame over); white/purple/red present. |
| Elyra shard layer (elyra-shards) | 376 | **FAIL** | semi ×344 (glow layer), edge contact ×58. White-dominant, navy 0. Baked sheet ≠ contract per-shard form. |
| Shard manifest `elyra_shard_forms.json` | 376 entries | **PASS** | every entry exactly 12 shards, indices 0–11. |
| `crystal_shard_2d.png` (shard) | 1 | **FAIL** | cell 44×88 ≠ 64×96, edge padding, count 1 ≠ 12. |
| Alba / Nia / Maren (named) | 80 ea | **FAIL** | semi ×80 ea (max 13.0/16.7/18.1%), **missing walk state** (idle+talk 8-dir complete). Feet bottom 366–369 ✓, navy 0. |
| 6 detailed NPCs (background) | 32 ea | **FAIL** | semi ×32 ea (max 8.5–14.0%), **walk missing nw/w/sw** (5/8 dirs, matches census), idle bare+dir mix + frames/dir [1,2] WARN; edge contact smith ×8, shrine_keeper ×7; feet centre shrine_keeper ×10. Feet bottom 362–369. |
| banner_warden / husk_runner (enemy) | 192 ea | **FAIL** | semi ×152 ea only (max 35.6/56.8%); full standard set, 8-dir complete, feet 365–369, navy ~0. Closest to gate-clean. |
| remnant_soldier (enemy) | 192 | **FAIL** | semi ×152 + **NAVY ×123 frames** (85,259px total). Full set otherwise. |
| battlefield_brute / pool_acolyte / standard_remnant (enemy) | 80 ea | **FAIL** | semi ×80 ea; **missing attack/hurt/death** (idle/walk only, matches census); NAVY brute ×3, acolyte ×3, **standard_remnant ×80 (194,758px)**. |
| grave_mite (small) | 192 | **FAIL** | cell 256×384 ≠ 192×288 ×192, semi ×152. Full state set at wrong cell. |
| corrupted_remnant_boss core8dir (boss) | 80 | **FAIL** | cell 256×384 ≠ 384×512 ×80, semi ×80, missing attack/hurt/death. |
| corrupted_remnant_boss phases (boss) | 48 | **FAIL** | cell ×48, semi ×48, all 10 phase states single-direction, no base states (matches census). |

Known-census spot-check reproduced exactly:
`npc_smith_s.png` FAIL semi **6.6%**, `npc_guard_captain_s.png`
FAIL semi **9.7%** (both correct 256×384 cell) — same verdicts as
cast8dir-cycle3.

## Reading of the result

- **No cast set passes the gate as-is.** The universal blocker is
  semi-transparent share >5% on essentially every non-death frame
  of every set (baked shadow/glow + soft AI edges vs 120 M8). This
  is either a cleanup pass (Track A) or a recorded waiver with a
  revised threshold — a coordinator/Neonyne call, not a maker
  threshold tune. The validator deliberately does not soften M8.
- Structural findings match the cycle3 census exactly (named walk
  missing, detailed walk 5/8, 3 enemies idle/walk-only, boss phases
  single-dir, grave_mite/boss wrong cell, shard 44×88), which is
  the cross-check that direction/state logic is wired right.
- New machine findings beyond cycle3: **navy mass in
  remnant_soldier + standard_remnant** (true-blue G>R pixels, not
  purple), Elyra ultimate/dash edge-contact + baseline drift,
  shrine_keeper feet-centre drift, detailed-NPC idle frame-count
  non-uniformity.
- Feet baseline is broadly honoured where sets claim y368
  (bottoms 362–369 across named/background/enemy idle-walk).

## Waiver candidates (record, do not silently pass)

1. Semi-transparent share (all sets) — cleanup or threshold waiver.
2. Shard-layer semi/edge (glow is a blended layer per 121 §5/§6;
   per-shard 64×96 form would re-gate cleanly).
3. Elyra death-fade frames already WARN, not FAIL (decision 4).
4. Boss/small cell size — authored exception per 121 §8 or re-export;
   validator `--size` can gate an approved exception cell.

## NOT RUN / owed

- Independent code QC of the validator (SC3) — **owed, checker ≠ maker**.
- CI wiring of the gate (CAST8-07 "in CI/tests") — not done; needs
  integrator decision on where Python tests run. Command above is
  the gate invocation.
- Retire/sync staged `tools/studio/sprite_validator.py` vs this
  copy; 121 §9 path wording is workflows-lane owned.
- Engine capture, device, playtest, listening, look verdict:
  NOT RUN. SC1–SC3 remain NOT RUN.
