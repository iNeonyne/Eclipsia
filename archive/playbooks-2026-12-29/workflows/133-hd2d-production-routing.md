# 133 — HD-2D Production Routing

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: production routing only — which lane makes a concept (2D sprite cast, 3D town/props, or hybrid billboard), and the material/animation/residency handoffs. Cast contract = 121, weapon layer = 123, town/props = 01/03/12, residency = 113, size = 124, review = 126. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 133 maker; unblock = body evidence.

**Identity sync (2026-12-28, cycle 19):** LEDGER D24–D26 win — idle **0 floating crystals**, **no ear units, no chest/side core, blue segmented spine core on back (8 orbs as drawn, D25), purple scarf + inside lining (<15%)**, Dual = short pure-crystal daggers separate combat layer, Sword/Scythe paused. BOUNDARIES PB-D2/D4/D5 reconciled (123-Q1 document side done); any 12-shard/chest-core/ear-unit text below is paused/spec-ready or historical, never Ch1 production. State/look verdicts: `studio/CURRENT.md`.

## 0. Verdict

Route by what the thing *does on screen*, not by which tool is
familiar. Living cast is 2D sprite; place the cast stands in is
3D; anything that must read as both gets one hybrid billboard
contract, never two competing representations. This file decides
the lane and the handoffs; it defines no new look, size, palette,
or identity rule — owner files govern their subjects under
`../studio/OPERATING-CONTRACT.md` §1 (7-step order).

**STOPPED route:** no 3D cast. Do not model, rig, or animate
Elyra, NPCs, enemies, or bosses as 3D characters, and do not
revive a stopped 3D-cast asset as a shortcut, placeholder that
ships, or "temporary" hero. A 3D mannequin may exist only as a
non-shipping scale/pose reference if an owner file allows it;
it is never the deliverable and never enters the shipping set.

## 1. Decision tree — concept in, lane out

Answer in order; first YES fixes the lane. Record the answers in
the ticket/manifest so a reviewer can re-run the routing.

1. **Is it a living/acting character** — player, named or
   background NPC, enemy, boss, creature that idles, walks,
   attacks, reacts, or carries dialogue identity?
   → **Lane A: 2D sprite cast (121).** No exceptions for size:
   a huge boss is a bigger 121 cell, not a 3D model.
2. **Is it place, architecture, or a physical object the cast
   moves around/through** — building, wall, roof, terrain,
   bridge, stairs, furniture, lamp, crate, well, market stall?
   → **Lane B: 3D town/props (01/03/12).** Needs real depth,
   occlusion, collision footprint, and correct behaviour when
   the cast passes in front of and behind it.
3. **Is it flat by nature but lives in world space** — foliage
   cards, hanging sign face, banner, poster, distant silhouette,
   glow/flame card, ground decal with a raised element?
   → **Lane C: hybrid billboard (§4).** Authored 2D, placed and
   sorted in the 3D scene under one pivot/depth contract.
4. **Is it held or worn by a character** — Dual dagger layer,
   shield, carried lantern? (Nothing orbits Elyra: 0 floating
   idle crystals, D24. Her halo is identity, routed with the
   body/portrait owners 31/121/122, never the weapon lane.)
   → **Lane A-separate: own sprite layer (123 for Dual daggers),**
   never baked into the body cell and never a 3D attachment on a
   2D body. Anchors/depth bands come from the layer owner.
5. **Is it screen-space** — portrait, icon, UI, telegraph decal,
   VFX overlay? → its owner (122/67 portraits, 51 icons,
   15 VFX); this file only requires it not be smuggled into
   Lane A/B to dodge that owner's contract. RED telegraphs stay
   RED in every lane (PB lock).
6. **None of the above / two YES answers:** stop and split the
   concept into parts, route each part separately (e.g. 3D
   stall + 2D vendor + billboard banner + separate weapon
   layer). If it cannot be split, escalate to the integrator
   before making anything — an unrouted hybrid is how duplicate
   assets and sorting bugs are born.

Tie-breakers when a concept straddles lanes:

- Needs to occlude / be occluded correctly at multiple depths
  and cast a believable footprint → 3D (Lane B), even if a
  sprite would be faster to draw.
- Needs facial/identity readability, direction sets, or state
  animation (idle/walk/attack/hurt) → 2D (Lane A), even if it
  is large, armoured, or mechanical.
- Mostly seen from the locked iso camera, thin or flat in
  reality, repeated many times → billboard (Lane C) before
  full 3D; promote to 3D only on capture evidence it reads
  wrong, not on speculation.
- Interactable/destructible state change does not change lane:
  state pairs stay in the lane the base concept routed to
  (03 §9 for props, 121 state sets for cast).

## 2. Lane A — 2D sprite cast (121)

- Contract, cell, pivot, directions, state sets, sorting, and
  validator: **121 owns all of it**; cleanup/consistency = 120,
  sheet making = 127, review packet = 126. This file adds only
  the master-size rule below.
- **Elyra master 512×768 → shipped cell 256×384.** Author and
  archive Elyra at 512×768 (exact 2× the cell, same proportions,
  pivot at 2× the 121 feet origin); derive the 256×384 cell by
  clean 2× downscale, then hand-clean at cell size — never
  upscale a 256×384 cell and call it a master, and never ship
  the 512×768 master as the in-world sprite. Other cast follow
  121 cell sizes; a 2× master for them is `[Proposal]` until
  121 adopts it, recorded per character in the manifest.
- Animation routing: frame/direction/state animation in the
  sheet (121 §3); timing/feel owners 05/25. No skeletal 3D rig,
  no 3D turntable as animation proof. Mirroring only as 121 §2
  allows, with manifest record.
- Materials routing: flat sprite shading under the locked light
  direction (121 §2); no PBR maps, no normal maps, no per-frame
  material swaps. Grounding is the contact shadow at the pivot
  (01/24), not baked into the sprite. Palette/identity = 30/31.
- MC routing state (cycle 20, CURRENT wins): Elyra 8-dir
  idle/walk/attack/hurt + portraits/Dual = Lane A/A-separate
  **candidates** (validator PASS, derived/procedural limits,
  look NOT RUN, not integrated, final 0); Millow/Ford/enemy
  cast integration cycle 19 does not route Elyra as done.
  No mass repaint/integration before Neonyne's go.
- Weapon layer is separate production: **123** (anchors,
  depth bands, atlas, idle/combat visibility per the D24–D26
  reconciliation). Body sprite ships weapon-free.

## 3. Lane B — 3D town/props (01/03/12)

- Scene/camera/occlusion/sorting in engine: **01**. Prop craft,
  reuse library, variants, LOD/collision classes: **03**.
  Blender technique, topology, UV/bake, export: **12**.
  Pixel-style textures: 04/54. This file does not restate them.
- Find-before-make (03 §5): reuse → tint/texture variant →
  kitbash → one new part → new prop, with the reason recorded.
  A routing ticket that jumps straight to "new mesh" is
  incomplete, however good the mesh.
- Materials routing: shared trim/prop atlas and material family
  first (03 §7, 54); unique texture/material is a justified,
  recorded exception. `gl_compatibility` is locked — do not
  route a prop through a material/shader feature that needs a
  different renderer, and do not book ASTC savings (124 §6.1).
- Animation routing: 3D animation only for place/props that
  mechanically move (door, mill wheel, lift, trap) and only as
  simple authored clips/transforms owned by 01/12/42 as
  applicable. Ambient life that reads as a character (bird,
  cat, crowd figure) routes back to Lane A/C — it does not
  become a rigged 3D creature by being small.
- Every Lane B asset ships with pivot, collision, LOD/occlusion
  route, and ground contact decided (03 §8), or it is not done.

## 4. Lane C — hybrid billboard

One contract for 2D art living in the 3D scene:

- Y-billboard (upright, faces camera azimuth) at the locked iso
  camera (01/121); no pitch billboard, no full camera-facing
  sphere billboard for anything with a ground contact.
- Pivot at ground-contact centre, same sorting/depth discipline
  as cast (121) so cast, props, and billboards interleave
  correctly; contact shadow/grounding decided per asset, not
  baked in by default.
- Author at final cell size or a clean integer multiple;
  alpha edges cleaned for the town palette behind it (halo/
  fringe check in the 126 packet). Repeated billboards get
  variants like props (03 §6 logic) — a row of identical cards
  fails the same way identical props do.
- Promotion rule: if captures show it needs real parallax,
  occlusion from behind, or collision volume, re-route to
  Lane B and retire the card; do not keep both representations
  shipping in the same place.

## 5. Materials & animation routing summary

| Question | Lane A cast | Lane B town/props | Lane C billboard |
|---|---|---|---|
| Source | 512×768 Elyra master → 256×384 cell (121) | Blender → glTF/GLB (12/01) | 2D card, integer-multiple master |
| Shading | Baked sprite light, locked direction | Shared atlas/trim, `gl_compatibility` | Baked, matched to town light |
| Animation | Sheet frames × directions × states | Mechanical clips/transforms only | Sheet flipbook or shader sway, owner-recorded |
| Weapon/held | Separate layer (123), never baked | n/a — held items are Lane A-separate | n/a |
| Proof | 121 validator + in-town capture (126) | In-engine capture at gameplay zoom (01) | In-town capture, fringe/sorting check |

## 6. Residency, streaming, and size

- Residency/streaming law is **113** (chunk-ring residency,
  warm-up, hitch budgets) with streaming in 20 and import
  budgets in 41: pointer only here. Routing consequence: prefer
  the lane whose asset can be resident/streamed with its area;
  a cast sheet or prop atlas that forces a whole chapter
  resident to show one street is mis-routed or mis-atlased —
  fix the atlas/packaging, do not accept the residency cost.
- Size accounting is **124**. Optimise for the **12 GB class**:
  shared atlases, reuse, compression discipline, and per-chapter
  packaging are how a route earns its place. 12 GB is an
  optimisation class/envelope in this routing file, **not a
  hard cap** that by itself rejects a lane, forces a quality
  cut, or authorises growing toward it — and not a quota to
  fill. Record the size delta of a routing choice in the ticket;
  spend/growth decisions stay with 124 and Neonyne.
- No asset, in any lane, is pushed/published on routing alone;
  asset push/publication still needs the user's approval.

## 7. Failure modes

- **3D cast revival:** "just model her for this scene" — stopped
  route (§0); re-route to Lane A or escalate, never ship it.
- **Baked weapon / merged layer:** weapon drawn into the body
  cell, or shard layer merged into town geometry — breaks 123
  anchors/depth and idle/combat visibility; split it back out.
- **Master/cell confusion:** shipping the 512×768 master in
  world (overdraw, residency, scale drift) or upscaling the
  cell as a fake master (soft, unrecoverable detail).
- **Duplicate representation:** same concept shipping as sprite
  *and* mesh *and* card; sorting fights and double residency.
  One lane ships; the others are deleted or archived non-shipping.
- **Billboard without contract:** card with centre pivot, pitch
  billboard, or no sorting rule — floats, leans, or pops in
  front of roofs; fix pivot/depth, do not nudge per placement.
- **Unique-material sprawl:** every prop its own texture/material
  — draw calls and residency blow up before triangles do (03 §7).
- **Animation in the wrong lane:** rigging a prop-creature in 3D,
  or frame-animating a door that should be a transform clip.
- **Size-class misuse:** citing 12 GB to gold-plate a route, or
  citing it as a hard cap to cut identity/readability. Both
  misread §6; the delta is recorded, 124/Neonyne decide.
- **Routing by tool availability:** lane chosen because a tool
  was open, not because §1 said so. Re-run the tree; tool
  status lives in BOUNDARIES.

## 8. Checklist (per concept, before making)

- [ ] §1 tree answered in order; lane + split parts recorded.
- [ ] No 3D cast anywhere in the plan, including placeholders.
- [ ] Owner file for the lane named (121 / 01+03+12 / §4 / 123).
- [ ] Elyra: 512×768 master planned, 256×384 cell derived.
- [ ] Weapon/held items on their own layer (123), body clean.
- [ ] Materials: shared atlas/family or recorded exception;
      `gl_compatibility`-safe.
- [ ] Animation in-lane (sheet / mechanical clip / flipbook).
- [ ] Pivot, sorting/depth, collision/LOD (Lane B), contact
      shadow/grounding decided before production.
- [ ] Residency/streaming fit checked against 113; size delta
      recorded for 124 (12 GB class, no hard-cap claim).
- [ ] Review route = 126 packet; Neonyne look verdict decides
      art (PB-D14); no self-pass.
- [ ] Nothing pushed/published without user approval.

## 9. Gates — NOT RUN

| Gate | Claim | Status |
|---|---|---|
| HR1 | A routed sample set (cast + town prop + billboard + weapon layer) passes its owner validators in one scene | NOT RUN |
| HR2 | Elyra 512×768 → 256×384 derivation checked at cell size in town (readability, pivot, sorting) | NOT RUN |
| HR3 | No 3D-cast asset in the shipping set (audit) | NOT RUN |
| HR4 | Residency/streaming of the routed set within 113 budgets on device | NOT RUN |
| HR5 | Size delta of routed set recorded against 124 accounting | NOT RUN |

No PASS is claimed by this file. Gates move only on body
evidence (captures, validator output, device measurement) under
their owner files; device/playtest verdicts remain NOT RUN
until actually run.
