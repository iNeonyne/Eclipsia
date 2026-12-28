# Boss/brute exception — decision pack (cycle2, 2026-12-28)

Preview: `preview_boss_brute_decision.png` (A strict / B native-320 / C wide-384,
Elyra reference in every row, red baseline y=368). Candidate art, not final;
in-engine/device NOT RUN. No lane folders were edited for this pack.

## The conflict

- Cast lane cycle2 refit note (its `manifest.json`): "256x384 all characters
  (Neonyne ruling); per-char sx fit >=6px clearance, sy retains 55% height".
  In practice sx != sy for every wide character — a **non-uniform horizontal
  squash** (boss/brute sx 0.7649, sy 0.8942; soldier/warden/standard/husk/mite
  sx 0.8133, sy 0.916; pool acolyte sx 0.7974, sy 0.9088; Maren sx 0.9219,
  sy 0.9648). Only Nia/Alba are unsquashed (1.0/1.0).
- Result in the strict 256x384 cell (body height = 368 − content top):
  **Elyra 350, Boss 315, Brute 290.** The boss and brute stand *below* the
  hero, and their silhouettes are ~15% narrower than drawn. That breaks the
  scale hierarchy (boss = scale + unique outline) even though every frame
  now fits the cell with margin (max content width ≤244px).
- Native pre-shrink silhouettes (preserved copies in `exception_320x384/`):
  boss body 350px, brute 322px, idle content width 304px each, union width
  over all frames 319px each (cast manifest `union_w_before`).

## Options

### A — Keep strict 256x384 for everyone (current lane state)
- One cell/pivot/atlas rule, zero integrator special cases, matches the
  recorded Neonyne ruling.
- Cost: boss 315 / brute 290 < Elyra 350; permanent horizontal squash on
  9 of 11 cast/enemy characters (props, shields, banners all narrowed).
- Verdict: CELL PASS / HIERARCHY FAIL.

### B — Native 320x384 exception for boss+brute only
- Frame 320x384, pivot (160,368), same `pixel_size = 0.0046875`, same
  baseline — display height unchanged, only the texture frame is wider.
  Boss 350 (= Elyra), brute 322 (still 28px below Elyra, but much wider).
- Problem: union content width 319px in a 320px frame = **no margin**;
  widest attack frames touch both edges (clip/shadow risk). Scaling down
  to keep ≥4px margins (union ≤312) drops boss to ~342, brute to ~315.
- Verdict: restores drawn proportions, does not fully restore hierarchy.

### C — Wide 384x384 exception for boss+brute only (RECOMMENDED if hierarchy matters)
- Frame 384x384, pivot (192,368), same pixel_size/baseline, uniform scale
  from native: boss ×1.0257 → **body 361px**, union width ~327px
  (≥28px margin/side); brute ×1.0745 → **body 348px**, union ~343px
  (≥20px margin/side). Proof idle frames in `exception_384x384/`.
- Boss > Elyra (350), brute ≈ Elyra height but far wider — hierarchy reads
  at gameplay camera. No squash, no node-scale (pixel density stays
  on-family), feet/baseline identical to everyone.
- Cost: two characters use a wider frame (atlas packing + SpriteFrames
  regions differ; +50% frame width for 2 characters only). Implementing
  means the cast lane/integrator re-exports **all** boss+brute frames at
  this scale (idle/walk/attack/hurt/death, boss phase2/3, idle8) — not
  done here, lane folders untouched.
- Note: proof frames are LANCZOS-rescaled from the preserved native idle
  copies; production re-export should scale from the lane's original
  masters, not from these proofs.

### D — Redraw boss/brute narrower and taller inside 256x384
- Spec: content ≤248px wide incl. attack frames, boss body 355–365px,
  brute 335–350px, no squash. Keeps strict cell with no exception.
- Cost: new art pass (lane-owned), silhouette redesign (banner/cape and
  crystal fists are what make them wide).

## Recommendation

**Option C** if boss/brute must tower over/ match Elyra; **Option A** if the
strict one-cell ruling outranks hierarchy — but then accept boss/brute below
hero height and the squash as a deliberate look, not an accident. Option B
is the worst trade (exception complexity without hierarchy or margins).
Decision needed from Neonyne/coordinator; nothing here changes lane files.
Everyone else (Elyra, Nia, Maren, Alba, other enemies, NPCs, townsfolk)
fits strict 256x384 with no exception — see `README.md` / `manifest.json`.

## Cycle3/4 derived update (2026-12-28, settled audit)

Full numbers: `audit_cycle34.json`, preview `preview_cycle34_derived.png`,
tool `tools/audit_cycle34_derived.py` (928 derived frames, read-only,
hash-unchanged during audit; summary in `README.md`).

- Idle8 (cycle3) + talk8/walk8 (cycle4) preserve cycle2 scale exactly:
  256x384, feet y368, solid top within ≤1px across all 8 directions
  (no turning pop), S pixel-identical to front idle. Boss bob-peak
  320 / brute 294 in every direction — **hierarchy fail is unchanged**
  by derivation; no new exception is created or needed for directions.
- Boss phase2/3 body matches phase1, but escalation FX (aura/shards/
  embers) reach **top y=3 and width 248 (4px margins)** — past the
  standard top ≥y16 limit and hard-clamped to the 256 cell. Under
  Option A this is a deliberate-look call (FX tower over Elyra while
  the body doesn't). Under Option C the wider frame gives the FX
  real headroom, but only if re-derived (next point).
- **Re-derivation cost if C is chosen, now concrete:** boss+brute
  derived frames (idle8 64 + walk8 96 + boss phases 48 = 208 frames,
  plus merged core8dir/phases atlases) are baked from the squashed
  256 sprites and must be regenerated from 384 masters with the same
  directional/phase transforms re-clamped to 384 (shard x-range,
  aura clearance, ember field are all hard-coded to 256 today).
  Upscaling derived frames is not an option: e-direction sx.60 would
  compound and phase FX at y3/margin4 would clip. This is lane work,
  not done here; it does not change the recommendation, only prices
  Option C honestly. Boss phases remain front-only (no phase idle8/
  walk8) under any option until the lane builds them.

## Integration notes (if C is chosen)

1. Same `pixel_size`, FIXED_Y billboard, alpha-cut, nearest-mipmaps as all
   characters; sprite node y-offset identical (feet 176px below cell
   centre = 0.825m). Only pivot x changes: 192 instead of 128.
2. Apply one uniform factor per character to every frame, pivot-anchored
   (boss ×1.0257, brute ×1.0745 from native 320 masters) — per-frame
   factors would pop. Verify attack/phase/idle8 union widths ≤376px.
3. Collision/telegraph sizes are gameplay data, not frame size — do not
   scale them with the frame.
4. Verify in Blazium at ortho 9 beside Elyra: boss head above Elyra,
   feet on same floor line, no edge clipping in attack. NOT RUN here.
