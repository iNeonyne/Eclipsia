# Eclipsia Ch1 — Character scale lane: 256x384 cell (cycle2 rerun)

Snapshot: 2026-12-28 05:25 UTC. Disjoint scope: this folder only; source
lanes (`elyra-ch1-final`, `cast-enemy-ch1`, `npc-detailed-ch1`,
`cast-elyra-style`) were read-only and not edited. Candidate art, not
final; in-engine/device NOT RUN.

**Settle evidence:** scale-relevant inputs stopped changing before the
rerun — cast frames newest 05:04:52 UTC, NPC `sprites_y368` 05:06:31,
Elyra idle atlas 05:07:09, cast manifest 05:14:49 — and the builder
hash-verified 253 input files unchanged during each build
(`tools/build_normalized.py` exits 2 if inputs change mid-build).
Lane folders were still writing *derived* cycle3/4 files (idle8, boss
phases, webp atlases) at snapshot time; those are not scale inputs.
They were audited separately once settled — see "Cycle3/4 derived
audit" below (2026-12-28 ~05:39 UTC). Re-run the builder after lanes
fully settle to refresh; it writes only here and never overwrites
`exception_320x384/`.

Playbooks (finder): 02-blender-character, 31-character-design (§7.12 bigger
HD-2D, ortho 8.5–9.5, Elyra 18–22% screen, identical height/baseline/pivot
every direction), 01-godot-3d-isometric, 50-isometric-game-design,
41-asset-pipeline-import-validation, 30-art-direction-bible.

## The standard (one scale for everybody)

- **Cell 256x384 px, feet pivot (128, 368)**, 16 px below baseline for
  contact shadow, content width ≤248 px, full-height adult top ≥ y=16.
- **Display: `pixel_size = 0.0046875` m/px** (1.8 m / 384) for every
  character, no per-character node scale. Cell = 1.8 m = **20.0% of
  ortho-9 screen height**; Elyra body 350 px = 1.64 m = 18.2% (inside
  Playbook 31's 18–22% band). Nia 262 px = 13.6% (child).
- **Placement:** centre-anchored sprite, feet 176 px below centre =
  **0.825 m** node y-offset above ground origin (sign to verify
  in-engine, NOT RUN). FIXED_Y billboard, alpha-cut discard,
  nearest-with-mipmaps. Wider exception frames keep the same
  pixel_size/baseline; only pivot x moves (160 @320 wide, 192 @384).

## Cycle2 audit (settled snapshot)

Body height = 368 − content top. All cast frames are now 256x384
(cycle2 lane refit), NPC baseline is fixed at source (`sprites_y368`,
dy=0 here; legacy `sprites/` was y=378), Elyra unchanged reference.

| Character | Body px | Max content w (all frames) | Verdict |
|---|---|---|---|
| Elyra (8 dirs) | 350 | 229 (idle) | PASS — reference |
| Nia / Alba | 262 / 308 | 149 / 187 | PASS (unsquashed) |
| Maren | 338 | 240 | PASS (staff margin 8px; lane squash sx .922/sy .965) |
| Soldier / Husk / Grave Mite | 297 / 202 / 165 | 230 / 230 / 198 | PASS cell (lane squash sx .813/sy .916) |
| Banner Warden / Pool Acolyte / Standard | 310 / 304 / 325 | 218 / 233 / 222 | PASS cell (squash sx .813–.797) |
| **Battlefield Brute** | **290** | 242 | **CELL PASS / HIERARCHY FAIL** (< Elyra 350) |
| **Corrupted Remnant Boss** | **315** | 244 | **CELL PASS / HIERARCHY FAIL** (< Elyra 350) |
| NPC guard/innkeeper/scout/shrine/smith | 352/330/322/338/325 | ≤248 | PASS (y368 at source; smith margin 4px) |
| NPC messenger boy | 258 | 194 | PASS child |
| Millow/Ford/villagers (from 512x640 cut) | 325/313/322/328/215 | ≤248 | PASS (Ford margin 4px) |

Key change vs cycle1: the cast lane refit every character into 256x384
with **non-uniform sx/sy squash** (boss/brute sx 0.7649 vs sy 0.8942).
Cell/baseline/width now pass for everyone; the remaining problem is
hierarchy + squash on boss/brute. Decision pack:
**`BOSS_BRUTE_EXCEPTION.md`** + `preview_boss_brute_decision.png`
(A strict 256 / B native 320 / C wide 384 — C recommended if hierarchy
matters: boss 361, brute 348, same pixel_size/baseline).

Legacy families (do not mix): project west cast 256x320 / Elyra 512x640,
west enemies ~512–667x720 with inconsistent baselines, `hd2d-cast`
768x1024, `elyra_hd2d_controller.gd` display_height 2.9 m (ortho-12 era;
retune to the 1.8 m cell if that rig is used).

## Cycle3/4 derived audit (2026-12-28, settled, hash-guarded)

Tool: `tools/audit_cycle34_derived.py` → `audit_cycle34.json` +
`preview_cycle34_derived.png`. 928 derived frames audited read-only
(cycle3: 352 idle8 + 48 boss phase2/3; cycle4: 144 talk8 + 384 walk8),
all hash-unchanged during the audit. Heights below are bob-peak
(alpha>180 top over all frames in set), so idle-peak boss 320 / brute
294 vs idle-frame-0 boss 315 / brute 290 in the cycle2 table — same
sprites, different frame picked. Elyra reference 350.

- **Cell/baseline PASS everywhere:** every derived frame is exactly
  256x384, solid feet at y≤368–369, shadow bottom ≤384, no frame
  exceeds the cell. S direction is pixel-identical to the cycle2
  front idle for all 11 characters (PNG bytes differ, pixels don't).
- **No turning pop:** directional transform (se sx.88, e sx.60,
  ne sx.80, n sx.94, mirrored w-side; height untouched) keeps solid
  top within **≤1px across all 8 directions** for every character.
  Widths only shrink off-axis (boss/brute idle8 max w 233, margin
  ≥11px; cycle4 walk8 boss/brute w 233, margin 9px). Centre offset
  ≤6.5px except brute walk8 8.5px (lean) — acceptable, no pivot fix.
- **Hierarchy unchanged by derivation:** boss idle-peak 320, brute
  294, both still < Elyra 350 in every direction and in walk8
  (boss 319, brute 293). Cycle4 talk8/walk8 inherit cycle2 heights
  exactly (Maren 339–342, Nia 266–268, Alba 312–314). Derivation
  neither fixes nor worsens the boss/brute decision.
- **Boss phases: body PASS, FX break the cell margins.** Phase2/3
  solid body width/top match phase1 (w180 239), but aura+shards+
  embers reach **top y=3, width 248, margin exactly 4px** in every
  animation (idle top y7–8, attack/walk y3–6) — above Elyra's head
  line (y18) and past the standard's top ≥y16 / width ≤248 limits.
  It reads as escalation FX, not body scale, but it is hard-clamped
  to the 256 cell (aura code forces 4px clearance; shard x clamped
  12–244), so the glow is visibly cell-bound in preview.
- **Decision consequence (see `BOSS_BRUTE_EXCEPTION.md` update):**
  derived sets are baked from the squashed cycle2 sprites. If
  Option C (384 wide) is chosen, idle8/walk8/phases for boss+brute
  must be **re-derived from the 384 masters** — upscaling the
  derived frames would compound the e-direction sx.60 squash and
  clip phase FX already at y3/margin4. If Option A stands, derived
  sets need no scale work; only the phase-FX margin (4px, top y3)
  is a deliberate-look call. Boss phase2/3 have **no 8-dir set**
  (front only; walk8 is phase-1 look) — known lane gap, scale-neutral.

## Output (this folder)

- `normalized/<name>.png` — 23 representatives + Elyra 8 dirs, exactly
  256x384, pivot (128,368), uniform scale only here (f=1.0 for all
  lane-native characters; townsfolk scaled from 512x640 cut).
- `atlas_characters_256x384.png` (1536x1536, 6x4) + `manifest.json`
  (per-character source/bbox/body/verdict, cast-lane refit sx/sy,
  boss/brute exception data, SHA-256 of all 253 inputs).
- `preview_lineup_256x384.png` — strict-cell lineup on one baseline
  (red y=368) + native-320 provenance row.
- `preview_boss_brute_decision.png` + `BOSS_BRUTE_EXCEPTION.md` —
  boss/brute exception decision pack.
- `exception_320x384/` — preserved pre-shrink native 320x384 idle
  copies (boss 350px, brute 322px, standard 352, banner 336, husk,
  soldier; `pool_acolyte_*` copy is actually 256 wide, misnamed in
  cycle1 — kept as provenance, not used in previews).
- `exception_384x384/` — Option C proof idle frames (boss 361px,
  brute 348px; decision only, re-export from lane masters if chosen).
- `tools/build_normalized.py` — rerunnable builder, read-only on lanes,
  hash-guarded against mid-build lane writes.

## Integration notes for the integrator

1. Apply each character's manifest factor to **all** its frames
   pivot-anchored; per-frame factors pop. Boss phase/idle8 frames must
   follow whichever exception option is chosen.
2. NPC lane: use `sprites_y368/` (baseline 368); legacy `sprites/`
   (y=378) needs dy=−10 if ever used.
3. Retire legacy families above for Ch1 gameplay.
4. Verify in Blazium at ortho 9: feet on floor, Elyra ≈18% screen,
   door ratio 1.55–1.85x Elyra body, shadows unclipped. NOT RUN here.
