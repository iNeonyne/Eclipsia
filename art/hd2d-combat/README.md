# Eclipsia HD-2D lane B — Elyra 2D combat clips (CANDIDATE)

Owners used first (Playbooks finder): **05** rig/animation, **07** combat,
**25** animation/combat feel (frame data), **70** Elyra shard forms.
Inputs: concept `~/workspace/user/files/1000536271_2_pbko.png`,
body `~/workspace/your_files/elyra-2d-mc/char_elyra_mc_2d.png`.
Disjoint folder only — no game code or other lanes touched. No publish/spend.

## What this is (rig/frame hybrid)
- Body: the existing bigger 2D MC cutout, baked pale shards stripped so the
  count is honest, posed by a transform rig (lean / crouch-squash / lunge /
  flip / tint / desat / fade / ghost). Pivot = feet `(256,462)`, frame
  512×512 transparent, body height 392 px.
- Shards: **exactly 12** separately drawn white crystals in every frame
  (A1–A2 anchor, M1–M4 medium, S1–S6 small; sprites in `shards/`),
  keyframed between allocations — never a solid weapon, never a hilt:
  - Dual Blades **6+6** (each 1A+2M+3S), two separated clusters
  - Sword **10 blade + 2S counterweight orbit** off the blade line
  - Scythe **9 crescent + 3 inner counter-arc**, empty centre
  - Orbit (explore) → Ready (form assembled) → Strike, per Playbook 70
- Slash smears are translucent white-gold arcs; they must be re-fit to real
  hitboxes in engine (arc wider than hitbox = a lie, 25 §4).

## Clips (frames/ + spritesheets/, data in combat_clips.json)
Ready/orbit loops ×4 · assembly orbit→Dual, switch Dual→Sword, Sword→Scythe
· basic combos Dual ×4 hits / Sword ×3 / Scythe ×3 · **3 skills per form**
(staging proposals, slot jobs per 70/49: S1 expression, S2 utility/AoE,
S3 big shape) · dash (ghost afterimage) · hurt (red flash, shards scatter)
· death (desat/fade, shards scatter-dim → sanctuary respawn is gameplay)
· ultimate activation + enhanced Ready per form (gold-edged, wider spacing,
scale 1.15 — same 12 shards, no echoes).

Skill staging names are proposals only: Dual crosscut / shard-dash /
fan-volley · Sword pierce-line / counter-arc / planted-ring · Scythe
wide-reap / pull-crescent / eclipse-wheel. Cooldowns/costs/damage are owned
by Playbooks 48/49 and are **not** set here.

## Timing table (ms, authored in ms not frames — 25 §2)
Seeds are Playbook 25 §3 ranges; single values below are picked midpoints,
**[proposal] to tune in engine**, not canon. Canon locks kept: input buffer
**200 ms**, enemy telegraph floor 0.45 s (enemy side, not in this lane),
ultimate self-damage floor **1 HP**.

| Clip | Startup | Active | Recovery | Hitstop | Cancel |
|---|---:|---:|---:|---:|---|
| Dual basic (×4) | 75 | 90 | 115 (ender 260) | 32 | dash/switch early-recovery |
| Sword basic (×3) | 130 | 120 | 190 (ender 370) | 55 | dash/switch mid-recovery |
| Scythe basic (×3) | 220 | 160 | 320 (ender 610) | 85 | dash/switch late-recovery |
| Form switch / assembly | 0 | — | 230 total | 0 | actionable before settle |
| Skill 1 (per form) | 110/170/260 | 120/150/190 | 240/320/460 | 40 | dash mid-recovery |
| Skill 2 | 170/230/320 | 160/190/230 | 350/430/570 | 60 | dash mid-recovery |
| Skill 3 | 230/290/380 | 200/230/270 | 460/540/680 | 90 | dash late-recovery |
| Dash | 0 | 180 | 120 | 0 | per form table; i-frames in active = proposal |
| Hurt | 0 | — | 320 | 75 | none until recovery end; mercy i-frames tune 0.5–1.5 s |
| Death | 0 | — | 1400 | 120 | none → sanctuary respawn |
| Ultimate activation | 420 | 260 | 520 | 160 | none during activation |

Scythe's long startup must stay filled with immediate shard-assembly motion
(press answered next frame) or it will feel laggy — cut startup, add
recovery, never the reverse (25 §3).

## 8-direction start
Shard arcs/allocations rotate to 8 facings in `combat_clips.json`
(`directions_8`, arc angle per facing). Body is **one** front-¾ direction
(+ horizontal flip for W-side). True N/NE/E/SE body poses do not exist yet.

## Conflicts flagged, not silently resolved
1. Concept sheet shows **purple** crystals; canon + task say **12 white**
   shards. White used. Neonyne/integrator to rule if HD-2D changes this.
2. Ultimate self-damage beat uses a **dark-red** pulse (Playbook 70 D1
   proposal) because purple is reserved for corruption/scarf. Not final.
3. Playbooks 05/07/25/70 are written for 3D iso; this lane translates their
   timing/allocation law to 2D HD-2D. Engine/camera proof is a later lane.

## Honest status
- PASS (internal, this folder): 12 countable shards in every exported frame
  by construction + allocation check; all clips above exported as transparent
  frames + spritesheets; contact sheet, GIF and MP4 preview rendered;
  timing table inside 25 §3 seed ranges; no solid weapon/hilt.
- FAIL / not done: no true limb articulation — arms/legs/cloak do not move
  independently, so attack poses read from shard motion + body lean/lunge,
  not from new hand-drawn poses. This is staging/blocking quality, not final
  animation. 8-dir body set missing (1 dir + flip only).
- NOT RUN: in-engine import, hitbox/arc fit, gameplay-camera/phone-size
  readability (greyscale form-name test), 30/60/120 fps feel, device,
  playtest, Neonyne look verdict. Candidate only — not final, not integrated.

## Next step to make it real
Cut the body into a 2D rig (head / torso / cloak / scarf / upper+lower arms /
legs, Playbook 05 naming) or hand-draw key poses per combo hit, then re-key
the same shard allocations + timing data onto those poses; export 8-dir
body set; prove in Blazium at gameplay camera.
