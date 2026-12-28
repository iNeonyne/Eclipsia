# 99 — Surface & Material Response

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
