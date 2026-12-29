# 110 — Enemy Variants & Elite Modifiers

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: variant/elite rules over the roster. Neighbours: 61 roster/silhouette, 17 AI, 48 numbers, 103 spawning, 101 rewards, 121 sprite spec. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 110 maker; unblock = body evidence.

## 0. Verdict
[Proposal] A variant must change a decision, not a colour.
Palette/HP-only variants are rejected (21 variety law).

## 1. Rules
- Variant = ≥2 of: silhouette part, behaviour/move, element/
  status (76), context/placement, counter-play. Colour/HP
  alone counts 0. Name/read tells the change before contact.
- Elite = base enemy + 1 authored modifier from a closed list
  (armoured poise, swift, corrupt-burst, summoner-capped,
  shielded-front [Proposal]); ≤1 elite per encounter Ch1,
  caps still hold (≤6 enemies, ≤3 telegraphs [Canon]).
- Rare treatment is presentation + authored reward (101),
  never a farm loop or gear drop [Canon no gear]; spawn is
  authored/seeded-once, not grindable (103).
- Numbers priced by 48 (TTK/HTK bands); variant never breaks
  telegraph floor ≥0.45 s or boss phase law (18).
- Corruption variants follow 73 stages + colour law; no
  corrupted variant in Briarford plaza [Canon]. White-crystal/floating-
  shard tells are Elyra's (Dual daggers combat-only, 0 idle crystals,
  D24/D26) — no variant borrows them as its read.
- Open world (D28): a variant/elite met early is band-scaled, never
  hidden behind a border or story-flag load gate; early arrival sets
  no unlock. Variant sprite sets: 512×768 masters never ship resident
  (PB-D1); resident cost vs the D27 ~512 MiB guide is WARN debt, not
  a hard-cap variant cut by itself — stream/optimize first (113/41).

## 2. Chapter 1 slice
Remnant family: base + 1 elite modifier + 1 rare treatment
(61 proposal), each readable at iso zoom.

## 3. Ticket checklist
Variant matrix (≥2-change proof) · elite list + caps ·
48 pricing · silhouette lineup capture · reward audit (101).

## 4. Gates (NOT RUN)
NOT RUN as of 2026-12-28; unblock = evidence named below.
XV1 every variant ≥2-change rule + elite ≤1/encounter Ch1 in matrix audit · XV2 telegraph floor ≥0.45 s + TTK/HTK inside 48 bands in sim · XV3 no farm/gear reward; silhouette distinct at iso zoom in capture (121 sizes). Owner: 110 maker, independent code QC. NOT RUN.

## 5. Worked example — Remnant family matrix [Proposal]

Walk the §2 slice through §1; each row must prove its changes
before contact, not after a stat screen:

| Row | ≥2-change proof (§1) | Caps / pricing truth |
|---|---|---|
| Base remnant | roster baseline (61 silhouette, 17 behaviour) | priced by 48 TTK/HTK bands; telegraph floor ≥0.45 s |
| Variant [Proposal] | e.g. silhouette part + behaviour/move change, told by name/read before contact — colour/HP alone counts 0 | still inside ≤6 enemies / ≤3 telegraphs [Canon] via 103 spawning |
| Elite [Proposal] | base + 1 authored modifier from the closed list in §1 (e.g. armoured poise) | ≤1 elite per encounter Ch1; modifier never breaks the ≥0.45 s telegraph floor or boss phase law (18) |
| Rare treatment [Proposal] | presentation + authored reward (101), spawn authored/seeded-once (103) | never a farm loop, never a gear drop [Canon no gear] |

Pass reading: a player at iso zoom can name what changed and
what counter-play it asks for; a palette swap with more HP
fails the matrix even if its numbers are priced correctly.
Corruption variants, where authored, follow 73 stages + colour
law, with no corrupted variant in Briarford plaza [Canon];
blue/navy are allowed colours (PB-D4) but colour alone is
never the variant change, and telegraphs stay RED (PB-D5).

## 6. Failure modes & recovery

- **Palette/HP-only variant:** fewer than ≥2 of silhouette part,
  behaviour/move, element/status (76), context/placement,
  counter-play → XV1 defect (21 variety law); add a real change
  or cut the variant, never rename it.
- **Elite stacking / cap break:** more than ≤1 elite per
  encounter Ch1, a modifier outside the closed list, or a
  summoner-capped elite pushing past ≤6 enemies / ≤3
  telegraphs → XV1 defect; caps (103) win over the modifier.
- **Telegraph or pricing break:** variant/elite shortens a
  telegraph below ≥0.45 s or lands outside 48 TTK/HTK bands →
  XV2 defect; reprice with 48, never borrow boss phase law (18)
  exceptions.
- **Farmable rare:** rare treatment respawns grindably or pays
  gear → XV3 defect [Canon no gear]; authored/seeded-once
  spawn (103) with authored reward (101) only.
- **Unreadable at iso zoom:** silhouette/name/read does not tell
  the change before contact at 121 sprite sizes → XV3 defect;
  fix silhouette part/read, not colour alone.
- **Border-gated / crystal-borrowing variant:** variant only loads
  after a story flag, sits behind a wall ring, or reads via floating
  white crystals → D24/D28 defect; band-scale it in the open and give
  it its own ≥2-change tell.
- **Corruption misplacement:** corrupted variant in Briarford
  plaza, or off-stage versus 73 → canon defect; move/re-stage
  it, never recolour around the rule.

## 7. Evidence bundle (what unblocks XV1–XV3) — NOT RUN

Filed together per claim: variant matrix showing the ≥2-change
proof per variant and ≤1 elite per encounter Ch1 (XV1);
simulation output for telegraph floor ≥0.45 s and TTK/HTK
inside 48 bands (XV2); reward audit showing no farm/gear
reward (101) plus silhouette lineup capture distinct at iso
zoom at 121 sizes (XV3). Name the build/commit each sim/capture
came from; captures run under `gl_compatibility` (PB-D6), with
RED telegraphs (PB-D5) and blue allowed (PB-D4). Independent
QC covers code/matrix/logs only — no independent art-QC gate
(PB-D14); silhouette look verdict is the user's. Pixel Snapper
is banned (PB-D13) and forms no part of this evidence. Until
that bundle exists for a gate, its verdict stays **NOT RUN**
(§4).
