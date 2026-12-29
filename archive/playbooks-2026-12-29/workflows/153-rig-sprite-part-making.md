# 153 — Rig Sprite Part Making: Reference vs Source, Selection, Alpha, Pivots, Painted-Under & QC

> Locks: BOUNDARIES PB-D1–PB-D15 (rigged sprite parts, 5 authored/8 played, ~150px, RED telegraphs, Android-only).
> Owner: making rig-ready sprite parts from source packs/sheets — reference-vs-source rule, fragment selection, alpha cleanup, scale/pivots/manifest, painted-under rounded joints, direction sets, consistency/QC. Rig/animation method = 149, identity/locks = 31/149, concept/keyframe = 147, cleanup conformance = 120, review packet = 126, Unity = 146, camera/proof = 152. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Status: **Candidate method, proven only to candidate S-direction part sets. Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0.** No part set is final until validator + review + integration + user look verdict (PB-D14).

## 0. Reference vs source parts (hard rule, user 2026-12-29)

Two different inputs are routinely confused. Name which is which in
every ticket, manifest and report before cutting anything:

| Input | What it is | What you may do |
|---|---|---|
| **Reference image** | Look/proportion/direction guide: concept sheet, turnaround, video frame, user-picked variant | Match its look, proportions, cape/scarf/halo construction, direction angles. **Never cut parts out of it unless the user explicitly says to.** User, 2026-12-29: "Don't use this image use the parts I sent" / "The image is just ref". |
| **Source parts** | Material the user sent to build from: modular pack zip, atlas, part PNGs, sheet to isolate | Select, rename, clean, split, paint under, pivot and manifest these. These pixels are the deliverable's ancestry; record source file/part id per output part. |

- If the user sends both, source = material, reference = target look.
  Where source and reference disagree (e.g. pack cape is bell/panel,
  reference cape is narrow flame panels), **report the mismatch,
  do not silently redraw source into reference or cut reference to
  fake agreement.** Redraw/replacement is a user decision.
- A generated sheet made by us is neither: it is a candidate anchor.
  Label it candidate, never present it as user source or final.
- Provenance per part is mandatory (§6 manifest `source` field).
  A part with no recorded source fails QC.

## 1. Intake: inspect before promising rig-ready

For every pack/zip/sheet, safely (never execute contents):

1. Completeness: zip CRC/central directory, file count, declared vs
   present bytes. Truncated packs happen (2026-12-29: two packs cut
   mid-atlas, parts+manifest absent). Report missing pieces by name;
   ask re-upload, do not salvage-and-claim.
2. Contents: individual part PNGs? atlas only? manifest? pivots?
   README claims vs actual files. An atlas + prompt is source art,
   not parts. A README that honestly says "not rig-ready" is correct
   — agree with it.
3. Alpha audit: mode, max alpha, fully-opaque pixel count,
   semi-transparent count. Generated atlases routinely have max
   alpha 254, zero opaque pixels, ~1M semi-transparent glow-fringe
   pixels. That is dirty alpha (§4), not transparency.
4. Directions present: matched sets or fragments? Front/side/back
   variants ≠ S/SE/E/NE/N sets. No common canvas/registration =
   no 360 claim, whatever the pack is named.
5. Lock check vs 149: halo form, gem count, scarf, cape
   construction, arms visible, centre panel, spine cores (none),
   crystals/weapon separate. List conflicts; do not fix locks
   silently in cleanup.

Verdict language: PASS/FAIL rig-ready as delivered, candidate only,
what is missing, next step. Numbered contact sheet + game-size
140/150/170 rough assembly in every inspection report.

## 2. Part list: decide the cut before selecting

Animation list decides the cut (149 §4). Default Elyra-class set,
13 parts/direction (chibi/simplified) to ~25–35 (tall/detailed):

```text
cape/cloak panels L/R (spring) · scarf tail segments (spring)
rear upper arm · rear forearm+glove · rear thigh · rear shin+boot
pelvis/hips · torso · centre panel · front thigh · front shin+boot
front upper arm · front forearm+glove · head/hair · scarf wrap
halo (separate, spring/bob) · weapon layer (separate, parked)
crystal VFX (separate, never idle) · shadow blob
```

- Arms split upper/forearm at elbow, legs at hip (and knee if
  stride needs it), cape/scarf segmented for springs. A combined
  thigh+shin or whole-arm piece cannot bend — split it or reject it.
- Bare upper arm and glove are separate parts when arms-visible is
  locked; a dark merged arm piece fails that lock.
- Fewer parts for mobs/NPCs (61 budget); same rules, smaller set.
- 5 authored directions S/SE/E/NE/N + mirror SW/W/NW = 8 played
  (149 §2). Authored part count = parts/direction × 5
  (13 × 5 = 65). Mirror only works if design is symmetric or
  asymmetric elements (scarf tail side, hairpin, cape train) have a
  written mirror rule (§7).

## 3. Selection from fragment packs

Modular packs arrive as unnamed connected-component fragments
(2026-12-29 pack: 219 fragments incl. eyes, gems, hands, shards).
Fragments are not rig parts. Selection is manual judgement:

1. Contact-sheet every fragment numbered; identify candidates per
   slot in §2 by shape, not by filename order.
2. Prefer complete shapes (full torso, full leg) over pretty
   fragments. Reject hollow shells (hair with face void, collar
   rings, torso neck holes) unless you will paint the under-part.
3. One scale family: chibi head + slender adult torso/legs in one
   pack is a mismatch to report and normalize (§5), not assemble
   blind. Measure head:body ratio of chosen set vs reference.
4. Split merged pieces at joints (cape into L/R halves, arm into
   upper/glove) only where the split line can be painted under.
5. Merge shards only when they clearly belong to one part;
   detached glow/shard islands are deleted in alpha cleanup, not
   kept as decoration. Crystal shards → separate VFX layer.
6. Record every choice: output part ← source fragment id(s),
   split/merge note. Unrecorded selection = unrepeatable = FAIL.
7. If a slot has no usable source piece (e.g. no bare upper arm,
   no ribbon cape), say so. Options: redraw that part (user
   decision), accept lock deviation (user decision), or stop.
   Never substitute reference-image pixels (§0).

## 4. Alpha cleanup

- Target: binary-ish alpha — opaque core (255), transparent
  background (0), antialiased edge ≤2px. Zero-opaque/dirty-glow
  source must be threshold-cleaned and edge-rebuilt; report
  before/after counts.
- White/light backgrounds: keying eats white hair/highlights and
  leaves fringe; black outfit on dark background eats cloak/gloves
  (holes on light/checker proof). Manual isolation in
  Krita/Pixelorama/LibreSprite (BOUNDARIES Tool Status) for
  production parts; scripted threshold is candidate-grade only.
- Proof alpha on three backgrounds: dark, bright field, checker.
  Holes/fringe visible on any = FAIL, however good it looks on one.
- No merged glow/shadow baked into parts; shadow is its own blob,
  halo glow is FX. Pixel Snapper banned (PB-D13); Unfaker allowed
  for fake-pixel cleanup (120).

## 5. Scale, master canvas, pivots

- One master canvas per character (Elyra: 512×768), one ground
  pivot (256,744), fixed baseline, same total height/proportions
  every direction. Parts are placed in master space first,
  exported cropped with rect recorded — never eyeballed in engine.
- Normalize selected fragments to master proportions before cutting
  joints; record `scale_from_source` per part. Non-uniform stretch
  to force fit is a defect; report it if used.
- Pivots at anatomical joints: shoulder, elbow, hip, knee, ankle,
  neck, cape/scarf/halo hang points. Pivot = rotation centre the
  bone will use (§8), inside the part's painted-under overlap disc.
- Game-size check at ~150px/720p, numbered 140/150/170 (PB-D7):
  hair/eyes/signature accessory/accent colour must read; gold trim
  chunkier than master detail or it vanishes/shimmers; black-on-
  black parts need value/rim separation before rig test.

## 6. Manifest (required deliverable)

Every part set ships `manifest.json` + README. Minimum schema:

```json
{
  "character": "Elyra S direction candidate",
  "source": "<pack/file user sent; reference image NOT used>",
  "reference": "<look reference, or none>",
  "master": [512, 768],
  "ground_pivot": [256, 744],
  "parts": [{
    "index": 1, "name": "cape_left", "file": "parts/01_cape_left.png",
    "source_part": "part_039.png left half",
    "bone": "cape_l", "draw_order": 0,
    "rect_master": [45, 295, 240, 762],
    "pivot_master": [205, 330], "pivot_in_part": [160.0, 34.6],
    "size": [195, 467], "scale_from_source": 1.45,
    "painted_under": "hand-painted | approx disc (candidate)"
  }]
}
```

A manifest with only bbox/area/centre (pack-supplied) is intake
data, not a rig manifest. Names, direction, bone, pivot, draw
order and source are the rig contract. Regeneration script
(`make_parts.py`) kept with the set; hand-cleaned parts note which
files the script would overwrite.

## 7. Painted-under + rounded joints (hard rule)

- Every part painted complete underneath its neighbours: torso
  under cloak/scarf, hips under centre panel, upper arm under
  glove, thigh under boot top, neck under scarf wrap, face/neck
  under hair. Hollow/flat-cut parts FAIL (149 §3).
- Joint ends are **rounded overlap discs** centred on the pivot,
  never flat/diagonal cuts, spikes or neighbour slices. Neighbour
  pixels stuck on a part (scarf slice on arm, hair slice on halo)
  are cleanup defects, listed per part.
- Scripted nearest/median-colour disc fill is approximation:
  label `painted_under: approx` in manifest, candidate only.
  Production = hand-painted under-parts in Krita/Pixelorama.
- Rotation-extremes proof before rig test: arms out/in, legs
  stride/cross, cape flare — numbered sheet, no gaps/holes/spikes
  at joints. Rough cuts are not fine: gaps open exactly where
  bones rotate.

## 8. Bones the parts hang from

Part making ends at a bone-ready set; rigging/animation = 149/144.

- Bone names in manifest match rig template: root/pelvis/spine/
  neck/head, arm chains, leg chains, spring chains cape L/R,
  scarf tail, hair, halo. Extra non-humanoid spring bones are
  driven procedurally; Animator-keyed bones must not also carry
  springs (overwrite trap, 149 §10).
- 3D-rig route (user choice 2026-12-29 "I want 3d rig"): parts
  become alpha-cutout quads childed to 3D bones (Mixamo/Mesh2Motion
  skeleton first proof; Rigify custom later, 144). Front parts go
  edge-on when the skeleton turns — direction texture swap by
  angle (S/SE/E/NE/N sets) or yaw-lock is part of the proof, and
  is why direction part sets exist. Pure-2D rig remains fallback
  with the same parts if the arena proof fails (152).
- Draw order is per-direction data, not global: rear/front limbs
  swap by direction; cape behind torso in S, over back in N.

## 9. Directions + consistency QC

Before cutting SE/E/NE/N, lock S as canonical and measure it:
total height, head width/height %, shoulder width, boot-top
height, scarf-tail anchor side/length, cape panel count/length,
chain/gem count, halo form/tilt rule. Then per direction check:

- Scale/baseline/head-body ratio held; no grow/shrink while turning.
- Halo: one design, diamond top-centre rule, tilt per direction
  written down; mirroring must not flip diamond side unnoticed.
- Scarf tail continuity: anchor side, length, which directions
  show it; back view shows tail or a deliberate tucked state.
- Cape construction same in every direction (panels stay panels;
  ribbons do not become a solid back panel), lining amount stable.
- Arms visible in S/SE/E; bare upper arm not reduced to slivers
  in NE/N without a written reason. Boot height/heel stable.
- Gem count = lock (Elyra: one waist gem; chest/back gems are
  defects). Hairpin/asymmetry mirror rule written.
- Style consistency: source pack style vs reference style mismatch
  (dark pixel vs soft painterly) reported, not blended silently.
- Consistency agents review details/art style before multiplying
  directions (user 2026-12-29); maker conformance + review packet
  (126), user look verdict final (PB-D14). Makers never self-QC
  code/proof; art verdict is the user's.

## 10. Deliverable + gates

A part-making ticket is done (candidate) only with all of:

1. Numbered contact sheet of parts, reassembled figure,
   rotation extremes, game-size 140/150/170 — shown, numbered.
2. Transparent PNGs + manifest (§6) + README (source, reference,
   method, flaws, plan) + regeneration script if scripted.
3. Honest flaw list: approx painted-under, neighbour slices,
   lock deviations, missing slots, directions NOT RUN.
4. Status line: candidate only, Gate 1A 0/18, strictly-final 0,
   user look verdict owed. 100% done = validator PASS + review
   PASS + integration + user verdict, nothing less.

Order of work: S direction proof (parts → rig test idle/run/dash/
attack at 150px) before SE/E/NE/N sets; arena/device proof (152)
before cast scale-up. Multiplying an unproven cut ×5 directions
is waste; multiplying ×32 is refused scope (149 §2).
