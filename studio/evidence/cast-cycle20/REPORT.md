# Cast cycle20 — Millow/Ford validator fix, enemy death contract, NPC/enemy gaps

No git/commit/push, no `workflows/`, no `game/` or `art/` writes.
Candidate art + audit in `studio/evidence/cast-cycle20/`
(builder/audit `build_fix.py`, metrics `audit.json`, logs `logs/`).
One code change outside evidence: validator talk contract in
`tools/studio/sprite_validator.py` + tests (below). Look verdict =
Neonyne; independent code QC owed (maker never self-QCs).

## 1. Millow / Ford — validator FAIL fixed in art + contract

Cycle18/19 state: integrated, but validator FAIL both ids —
semi-transparent >5% on 80/80 frames/id (inherited master fringe),
talk batch "extra" dirs ×6/id, feet WARN (shadow bbox bottom 377–378
vs feet line 368).

Art fix (`candidate/frames/<id>/{idle,talk}8/`, 80/id, same names/
layout; cast-fix-cycle18 family method):
- Hard alpha (≥129 → 255, else 0, RGB zeroed where transparent):
  semi-transparent share **13.7–24.0% → 0.0%** (Millow),
  **10.2–17.8% → 0.0%** (Ford), all 160 frames.
- Trim y≥368 (master feet end exactly at bbox bottom 368; below is
  baked shadow/fringe only): bbox bottom **368 on all 160**,
  feet WARN gone. Pose/scale/position unchanged.
- Rebuilt drop-ins: `candidate/atlases/<id>_cast8dir_atlas.png`
  2048×3840 + `.tres` (16 anims, cycle18 layout) and
  `candidate/split/<id>_{idle,talk}_dirhalf{0,1}.png` + `.tres`
  (cycle19 split layout/paths). Atlas/split cells pixel-exact vs
  frames (spot-checked cell 0 both ids; split is paste-built).
  Atlas is **not palette-quantized** (see §2 finding): 3.2 MB
  Millow / 4.8 MB Ford RGBA vs 0.64/0.89 MB quantized — whole
  cast8dir pages are export-excluded (cycle18 residency), split
  pages are the shipping path and are exact either way.
- `candidate/contact_sheet.png`: talk × 8 dirs both ids.

Validator contract fix (`tools/studio/sprite_validator.py`):
talk/interact now accepts the {s,se,sw} front-arc subset (detailed
NPCs, plain `talk`) **or** the full 8-dir set (named cast: runtime
`NpcSpriteLayer.anim_for` prefers `talk_<dir>` for all 8 sectors) —
same false-FAIL class as death in cycle19. A partial set that is
neither still FAILs. Tests added
(`test_talk_full_8dir_passes_cycle20`,
`test_talk_partial_neither_subset_nor_full_fails_cycle20`);
suite: **30 tests OK** (unittest discover, maker run).

Validator verdict (`logs/validator-<id>.log`, `--tier npc`, 80 files):
- millow_repairer: **VERDICT PASS** (WARN ×8 idle frame1==frame3,
  symmetric breath loop, intentional since cycle18).
- ford_trader: **VERDICT PASS** (same ×8 duplicate WARN + padding
  2–3px WARN on 2 talk_s frames, bbox right edge 253 — inherited
  wide pack, WARN only).

Integration NOT RUN (integrator): copy candidate atlases+split over
the cycle19 game paths; SPECS rows already sector8/figure_px
325/313, no code change needed. `.import` sidecars already exist
at those paths.

## 2. Enemy death contract — structural PASS, alpha gaps remain

All 8 enemy sets audited from shipped core8dir + split `.tres`
against `cast_ch1/manifest.json` (`audit.json: enemy_death`):
- **Contract PASS all 8**: 40 anims (idle/walk/attack/hurt/death
  × 8 dirs), `death_<dir>` 5f @7fps, loop=false, durations ==
  manifest in every direction; split `death_dirhalf` carries
  exactly `death_<dir>` ×8. Runtime `has_state/anim_for`
  death_<dir> contract (cycle19 validator rule) is satisfied
  structurally everywhere — no missing/partial death state.
- **Atlas alpha finding (new)**: shipped core atlases are
  256-colour FASTOCTREE-quantized; quantization rewrites opaque
  alpha 255→254 and seeds stray low alpha, so atlas-cell
  semi-transparent share measures **0.99–1.00 in every state of
  every set** even where frames are hard-alpha (cycle18-fixed
  attack/hurt/death). Validator runs on frames, so this was
  masked. Visually alpha 254 ≈ opaque, but any future
  atlas-level validator/QC will FAIL everything, and stray
  alpha 2–23 px exist in transparent regions. Fix owed at
  integration: rebuild atlases alpha-exact (RGBA paste like
  split pages, or RGB-quantize + restore alpha), not
  palette-quantize RGBA.
- **Older 4 sets never art-fixed**: remnant_soldier, husk_runner,
  grave_mite, banner_warden death cells: opaque_min **0.0%**
  (fade-out tail), bbox bottom **380** (baked shadow), semi 1.0 —
  the exact classes cast-fix-cycle18 repaired for the other 4.
  Their attack/hurt/idle/walk carry the same inherited classes
  (idle/walk of the fixed 4 also untouched, cycle18 out-of-scope).
  Next cast lane: run the cycle18 `clean()`/death-rebuild over
  these 4 sets' attack/hurt/death (+ idle/walk whole-set pass
  for all 8 if a whole-set validator PASS is wanted).

## 3. NPC / enemy gaps (measured, `audit.json`)

NPC (`npc_sprite_layer.gd` SPECS, 14 ids):
- **Kit fallback (no sprite)**: villager_woman/man/child
  (`path: ""`, figure_px 0) — staged with routes/walk speeds but
  3D kit bodies. Only remaining NPC sprite gap; identity art is
  a Neonyne look/canon gate (BODY_SPECS heights/palettes exist:
  1.62/1.76/1.08 m). Deliverable shape = Millow/Ford cast8dir
  (idle+talk ×8) **plus walk** if routes are to read as sprite
  locomotion (villagers move; named cast does not).
- Named cast (alba/nia/maren/millow/ford): idle+talk ×8, **no
  walk art** — stationary staged bodies by design; moving keeps
  sector idle (runtime contract, not a bug).
- Detailed 6 (shrine_keeper, guard_captain, innkeeper,
  scout_cartographer, smith, messenger_boy): idle ×8, plain
  `talk` front-arc, walk authored s/se/e/ne/n (sw/w/nw mirrored
  via flip_h at runtime — authored-8 completeness unverified,
  known 121 §2 condition).

Enemy:
- Boss phases p2/p3: 10 anims, **front-only single-direction**
  (idle/walk/attack/hurt/death × p2/p3, no `_<dir>`) — phase
  change loses sector facing; known gap, not filled here.
- Damage overlay sets (`<id>_damage_spriteframes.tres`, d1/d2):
  **absent for all 8** (runtime resolves to base tier).
- Boss cell: corrupted_remnant_boss ships 256×384 enemy-tier;
  `--tier boss` expects 384×512 (pre-existing, unchanged).
- Manifest kinds: 5 cast + 8 enemy; no other Ch1 cast ids
  missing from manifest vs SPECS/SPRITE_SETS.

## Verdicts

- Millow/Ford validator: **PASS both ids** (art fix + talk
  contract fix; WARNs above only). Integration, look, in-engine,
  device, playtest: **NOT RUN**.
- Enemy death contract: **PASS structural** (8/8 sets, all dirs,
  timings/loop/split); **FAIL atlas-alpha** (quantization, all
  sets) and **FAIL art classes on older 4 sets' death**
  (fade/shadow/semi) — owed next lane, not waived.
- NPC/enemy gaps: audit **PASS** (measured); villager sprites,
  boss-phase dirs, damage overlays **FAIL / not delivered**
  (identity/look gates + scope).
