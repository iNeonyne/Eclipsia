# Elyra combat pose candidates — cycle15 lane4

**Status: CANDIDATE only. Not integrated. No git/commit/push. Look/identity verdict = Neonyne.**

## ⚠️ WEAPON SOURCE: OPEN (user decision pending)
Crystals are **ditched**. The held Dual/Sword/Scythe weapons in these sheets are
**pose-readability placeholders only** — they imply nothing about where weapons
come from (not crystal assembly, not conventional gear, not summoning, nothing).
Do not lock weapon design/source from these frames. Combat design was **not**
redesigned; form names/timings only reference the existing spec.

## No floating crystals
Every frame was prompted crystal/shard-free and checked: visual inspection +
connected-component analysis in `manifest.json` (detached components are halo / scarf / skirt / weapon segments
separated by black-keying — visually verified, no shard shapes). Note the locked refs in
`~/workspace/elyra-res/` still contain floating shards; they were used for
identity/costume only and the shards were excluded.

## Contents
- `pose_sheet_dual.png` — ready / hit1 slash / hit2 backhand / hit3-4 cross finisher / recover
  (existing chain: 4 hits / 0.92 s — the cross frame covers hits 3–4 as one pose;
  a distinct hit-3 pose is still needed if 4 unique attack poses are required)
- `pose_sheet_sword.png` — ready / hit1 sweep / hit2 overhead cleave / hit3 rising cut / recover (3 hits / 1.16 s)
- `pose_sheet_scythe.png` — ready / hit1 reap sweep / hit2 overhead reap / hit3 spin sweep / recover (3 hits / 1.45 s)
- `pose_sheet_hurt_death.png` — hurt flinch / hurt stagger / death kneel / death collapse / death down
  (no weapons, no blood; halo dims/tilts on death-down)
- `contact_sheet_all_forms.png` — all four sheets stacked
- `elyra_<form>_<i>_<label>_768x768.png` — individual transparent master frames,
  768×768 canvas (wide swings exceed the 512 cell — atlas packing is an integrator decision), anchor cx=384, feet baseline y=736, common scale per sheet from the ready pose
- `..._384x384.png` — runtime-size versions of each frame
- `raw/` — generated source sheets (2048×768) before slicing/keying
- `build_combat_cycle15.py` — reproducible slice/key/normalize/label pipeline
- `manifest.json` — per-frame hashes, component counts, open-weapon flag

## Known candidate imperfections (for look verdict)
- Dual hit2: second blade partly hidden behind skirt; blades read short/dagger-like.
- Sword hit2: blade passes behind head/halo; sword length varies slightly frame to frame.
- Scythe ready: an extra crescent blade fragment sits at waist height (generation artefact / neighbour-pose bleed); recover blade ends low/inverted vs ready (continuity break).
- Hurt/death: collapse frame reads as a crouch-fall; death-down halo is dark/tilted (intended dim).
- Purple scarf/lining is more saturated/present than the lining-only direction in
  some frames (inherited from locked refs); palette verdict still pending elsewhere.
- Single 3/4-front direction only — no 8-dir set, no in-betweens; these are key
  poses for approval before any full animation pass.
