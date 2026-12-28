# 99 — Surface & Material Response

> **Current direction (2026-12-28 lock — wins over older text below):**
> HD-2D detailed 2D cast in an isometric 3D town; Elyra/NPC gameplay
> sprite 256×384, 8 directions guaranteed / 16 stretch; ortho ~9 m,
> 128 px/m town; mobile-only Android; Blazium 0.9.149 + GDScript;
> 12 white crystal shards = separate 2D sprites (not MeshInstance3D).
> Pixel Snapper BANNED; Unfaker allowed (Track B only, 120). QC:
> independent code QC; no independent art-QC gate — Neonyne's look
> verdict decides art. Draw tiers are single-source in
> [BOUNDARIES.md](BOUNDARIES.md) (design ≤120 / target ≤150 /
> ship-block >300) — point there, do not restate as new numbers.
> Renderer: verify-current before quoting (project.godot read
> `gl_compatibility` on 2026-12-28; BOUNDARIES names Mobile primary).
> Local tools only: Blazium + Blender + Git LFS (machine-local
> `~/workspace/tools/blazium|blender`); other tools named below are
> NOT INSTALLED unless a dated record proves otherwise.
> **Owner/precedence:** latest Neonyne direction > canon
> (`../story/gdd-canon.md`) > BOUNDARIES owner Playbook > this file.
> Topics own rules/numbers; roles own RACI/handoffs. Older numbers,
> directions and snapshots below are superseded/historical where
> they conflict with this header. NOT RUN gates: owner is this
> topic's owner (BOUNDARIES) with the companion role; unblock =
> named evidence (in-engine capture / device run / Neonyne verdict
> as the gate states), never intention.

> Owner (BOUNDARIES): the ground-surface tag contract and what
> each surface answers with (sound, splash, dust, bend, friction).
> 53 terrain/ground/water, 14 audio, 15 VFX, 45 grass, 60/85
> movement. Scout gap 2026-12-27: "surface tag"/"surface
> response" in 0 files; splash/dust/rustle/friction scattered.
> [Canon] [Proposal]. Tags reuse existing materials, no new ones.

## 0. Verdict
[Proposal] One authored surface tag per ground area drives every
response, so feet, ears and eyes agree: marble rings, grass
rustles and bends, ford water splashes and slows.

## 1. Rules
- Closed Ch1 tag set = the six ground materials (plaza stone,
  grass, stone path, worn road, sanctuary marble, grass/plaza
  edge) + ford bed (53). New tag = new material decision (04/54).
- One tag source in chunk data (56); unknown/missing tag fails
  validation, never silently defaults. Tag boundaries match the
  visible material blend (53 ecotone), not a hidden grid.
- Responses per tag, pooled and budgeted (08/15): footstep set
  (14), splash/dust/leaf particles (15), grass bend/rustle (45),
  speed/friction modifier (60; wading slow stays 85/53 law).
- Wet/corrupted/night are modifiers on a tag, not new tags;
  corruption response never appears in Briarford plaza [Canon].
- Response is feedback, not information the player must have:
  no telegraph, secret or objective is readable only by surface
  sound/particles (07/80 fairness).
- NPC/enemy feet use the same tags at lower rate/distance (47/17);
  sanctuary marble response is quiet — safety sounds different.

## 2. Chapter 1 slice
Briarford plaza→street→orchard→ford walk demonstrates every tag;
ford splash + slow is the teaching moment (53 depth bands).

## 3. Ticket checklist
Tag schema + validator · per-tag response table · boundary-blend
audit · pool/budget test · NPC rate caps · plaza-corruption check.

## 4. Gates (NOT RUN)
SF1 tags validated/no defaults · SF2 responses match visible
material · SF3 ford splash+slow agree · SF4 budget pooled ·
SF5 no info-only-by-surface · SF6 walkthrough capture review.
