# 99 — Surface & Material Response

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: this file owns surface-tag response contract (53 terrain/water, 14 audio, 15 VFX, 45 foliage, 60/85 movement, 56 chunk data). Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 99 maker; unblock = body evidence.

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
  visible material blend (53 ecotone), not a hidden grid. Chunks
  stream by proximity regardless of story flags (D28, 20) — a tag
  set is never story-gated, and early arrival hears the true surface.
- Responses per tag, pooled and budgeted (08/15 pool caps stand;
  resident-memory overage vs the D27 guide is WARN debt, not a
  hard-cap SF4 failure by itself): footstep set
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
Owner: 99 maker; checker ≠ maker (independent code QC for code/proof; art look = Neonyne, no art-QC gate). NOT RUN as of 2026-12-28; unblock = evidence named below.
SF1 tags validated, 0 silent defaults · SF2 responses match visible material per tag · SF3 ford splash + wade slow agree with 85 (number owned there) · SF4 pooled within 08/15 budget · SF5 0 info-only-by-surface in audit · SF6 plaza→street→orchard→ford capture demonstrates all 7 Ch1 tags.

## 5. Worked example — plaza→street→orchard→ford walk [Proposal]

Walk §2 through §1; one tag per ground area drives footstep,
particles, foliage, and movement response together:

| Leg | Tag(s) crossed | Player experience / system truth |
|---|---|---|
| Briarford plaza | plaza stone, grass/plaza edge | stone footstep set, no corruption response in the plaza [Canon]; the edge tag answers at the visible blend, not a hidden grid line |
| Street | stone path, worn road | footstep/particle sets change where the visible material changes (53 ecotone); speed/friction modifier, if any, comes from 60 — the tag names the surface, owners set the numbers |
| Orchard | grass | rustle + bend (45) with the grass footstep set (14); response is feedback only — nothing the player must know is readable only by grass sound |
| Ford | ford bed (53) | splash + wading slow agree with 85/53 law (SF3); this is the teaching moment where feet, ears, and eyes confirm the same depth story |
| Authored sanctuary floor, where present | sanctuary marble | quiet response — safety sounds different; marble is a surface tag, and tagging a floor marble never by itself makes a place a sanctuary (95 owns sanctuary status) |

Pass reading: crossing each boundary, what Elyra hears and
sees underfoot changes exactly where the ground visibly
changes — all 7 Ch1 tags demonstrated in one walk (SF6).

## 6. Failure modes & recovery

- **Silent default:** unknown/missing tag falls back to a
  default response instead of failing validation → SF1 defect;
  fix the chunk data (56), never ship a guess as a surface.
- **Boundary lie:** tag boundary sits off the visible material
  blend, so feet sound like stone on grass (or the reverse)
  → SF2 defect; move the boundary to the ecotone (53), do not
  crossfade responses to mask the mismatch.
- **Ford disagreement:** splash says shallow while wading slow
  (85/53) says deep, or either is missing → SF3 defect; one
  depth story across 53/85/99, numbers stay with their owners.
- **Budget blowout:** per-tag particles/footsteps escape the
  pooled 08/15 budget, or NPC/enemy feet run at player rate
  and distance → SF4 defect (47/17); pool and cap, never cut
  the player's own feedback first. Guide-only residency overage
  (D27) is recorded WARN, not conflated with a pool-cap break.
- **Info only by surface:** a secret, telegraph, or objective
  is readable only through footstep sound or particles → SF5
  defect (07/80 fairness); surface response stays feedback.
- **Modifier promoted to tag / plaza corruption:** wet,
  corrupted, or night variants fork the closed tag set, or a
  corruption response appears in Briarford plaza → §1 defect;
  modifiers layer on tags, new tags need a material decision
  (04/54), plaza stays clean [Canon].

## 7. Evidence bundle (what unblocks SF1–SF6)

Filed together per claim: tag schema + validator output showing
the closed Ch1 set with 0 silent defaults; per-tag response
table (footstep, particles, foliage, movement pointer) traced
to owners 14/15/45/60; boundary-blend audit against visible
material (53); ford splash + wade-slow agreement record vs 85;
pool/budget test within 08/15 including NPC/enemy rate caps;
info-only-by-surface audit; plaza-corruption check; and
phone-size plaza→street→orchard→ford capture demonstrating
all 7 Ch1 tags. Name the build/commit the capture and logs
came from. Until that bundle exists for a gate, its verdict
stays **NOT RUN** (§4) — a response table alone passes nothing.
