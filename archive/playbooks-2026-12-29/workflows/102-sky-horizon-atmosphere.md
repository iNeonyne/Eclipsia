# 102 — Sky, Horizon & Atmosphere

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: sky/horizon/fog backdrop rendering only. Neighbours: 108 decides celestial state, 24 lighting look, 72 weather/day-night, 52 renderer cost, 30 palette. Visual only, no gameplay. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 102 maker; unblock = body evidence.

## 0. Verdict
[Proposal] RESOLVED visibility: at ortho yaw 45° pitch −35.264°
~9 m the camera looks DOWN — ground fills the gameplay frame;
sky/horizon is normally NOT visible. No skybox spend for normal
play. Backdrop exists only where authored geometry lets it enter
frame (cell north/west edge, cliff, vista, menu/cutscene with
lower pitch). Elsewhere the clear colour/fog colour is the backdrop.

## 1. Rules
- 108 decides celestial state; 102 only renders it (pointer, no
  duplicate state table). Per region: clear/fog colour + gradient
  background (visible past ground edge only) + 2–3 backdrop
  silhouette layers placed at the far (north/west) cell edge,
  tall enough to enter the top of frame at ~9 m ortho — proven
  by capture, not assumed. Sun/moon disc/cloud band only in
  authored vista/menu/cutscene framing where sky is in frame.
- Cell is 64 m: backdrop sits outside the playable cell, never
  collides/navmeshes (111), and is culled with its chunk ring.
  Backdrop is visual only, never a border/wall ring, traversal
  block, or story-flag load gate (LEDGER D28): where the world
  continues, silhouette layers leave the route open and readable
  as an exit; no enclosing ring seals a town or plain.
- Fog colour = horizon colour, density capped so telegraphs,
  landmarks and the sanctuary crystal stay readable (07/24);
  fog never hides a required tell or objective.
- Day/night roadmap-later (72/108): authored keyframes now;
  no dynamic sky sim in Ch1.
- Colour law [Canon]: white crystal/sanctuary only, purple
  corruption skies only where corruption is authored, never
  Briarford plaza; region sky differs in >=2 of hue/value/cloud/
  silhouette, not hue alone (21 variety law).
- Cost (52): backdrop = merged static meshes/gradient shader,
  <=3 draw calls per view; no volumetric clouds on mobile.
- Interior/underground swaps to authored dark backdrop (43),
  never leftover outdoor sky through a roof gap.

## 2. Chapter 1 slice
Briarford clear/fog colour + battlefield haze; hills/treeline
silhouettes at far cell edge only where capture shows them.

## 3. Ticket checklist
Iso-capture visibility proof per backdrop · fog/RED-telegraph
read test · draw-call count · interior swap test.

## 4. Gates (NOT RUN)
NOT RUN as of 2026-12-28; unblock = evidence named below.
SK1 iso-capture proof: no skybox/horizon spend where ground fills frame; backdrop visible only at authored edges and 0 backdrop borders block a traversable route (§1, LEDGER D28) · SK2 fog never hides RED telegraph/landmark in capture at max density · SK3 backdrop ≤3 draw calls/view in profiler. Owner: 102 maker + 52 checker; evidence: captures + profiler. NOT RUN.

## 5. Worked examples — Briarford edge, battlefield haze, interior [Proposal]

Walk the §2 slice through §1; the ortho camera (yaw 45°, pitch
−35.264°, ~9 m, PB-D7) looks down, so backdrop spend must earn
its place in frame:

| Case | Authored setup | Player experience / system truth |
|---|---|---|
| Briarford normal play | ground fills the frame; clear/fog colour is the backdrop (§0–§1) | no skybox, no horizon layer, no spend where nothing can be seen — proven by capture, not assumed |
| Far cell edge (north/west) | hills/treeline silhouette layers outside the 64 m playable cell (PB-D8), tall enough to enter the top of frame; culled with their chunk ring; never collides/navmeshes (111) | depth at the town's edge; the silhouette mesh itself cannot be walked into or pathed onto, but it never seals a traversable route or region edge (LEDGER D28) |
| Battlefield haze | fog colour = horizon colour, density capped (§1) | atmosphere thickens while RED telegraphs (PB-D5), landmarks, and the sanctuary crystal stay readable (07/24) |
| Vista/menu/cutscene framing | sun/moon disc or cloud band only where authored framing puts sky in frame; 108 decides celestial state, 102 only renders it | celestial read exists where it can be seen; no duplicate state table grows in this file |
| Interior/underground | authored dark backdrop swap (43) | no leftover outdoor sky through a roof gap; interior reads as interior at the doorway transition |

Pass reading: Briarford and the battlefield differ in at least
the §1 region terms (hue/value/cloud/silhouette, not hue alone,
21 variety law), purple corruption sky appears only where
corruption is authored and never in Briarford plaza [Canon],
and the whole backdrop stays merged static meshes/gradient
shader within the §1 draw-call cap (52; PB-D15 owns the total).

## 6. Failure modes & recovery

- **Skybox spend where ground fills frame:** sky/horizon layers
  authored for normal gameplay views → SK1 defect; §0 verdict
  wins — clear/fog colour is the backdrop there.
- **Backdrop assumed, not proven:** silhouette layers placed by
  guess and never entering (or flooding) the top of frame at
  ~9 m ortho → SK1 defect; iso-capture visibility proof per
  backdrop (§3) decides placement/height.
- **Fog hides a tell:** at max density a RED telegraph (PB-D5),
  landmark, or sanctuary crystal loses readability → SK2
  defect; cap density (§1), never recolour the telegraph.
- **Backdrop becomes geometry/border:** silhouette layer
  collides, navmeshes (111), sits inside the playable cell, or
  rings/seals a traversable edge → §1 defect (LEDGER D28);
  backdrop lives outside the 64 m cell (PB-D8), culls with its
  chunk ring, and leaves continuing routes open.
- **Cost creep:** backdrop exceeds the §1 per-view draw-call
  cap, or volumetric clouds appear on mobile → SK3 defect;
  merge to static meshes/gradient shader (52, PB-D15 total).
- **Colour-law breach:** purple corruption sky over Briarford
  plaza, or white spent outside crystal/sanctuary → [Canon]
  defect (PB-D5); region difference by hue alone → 21 defect.
- **State duplication:** 102 grows its own celestial/day-night
  table instead of rendering 108's decision (72 roadmap-later)
  → ownership defect; pointer only, no dynamic sky sim in Ch1.
- **Interior leak:** outdoor sky visible through a roof gap or
  after the interior swap (43) → §3 defect; swap is authored
  and tested, never left to fog colour coincidence.

## 7. Evidence bundle (what unblocks SK1–SK3) — NOT RUN

Filed together per claim: iso-capture set per backdrop showing
ground-filled normal views with no skybox/horizon spend and
backdrop visible only at authored edges (SK1); capture at max
fog density showing RED telegraph/landmark/crystal still
readable (SK2); profiler record of backdrop draw calls per
view against the §1 cap (SK3), plus the interior-swap capture
(§3). Name the build/commit each capture/profiler record came
from; captures run under `gl_compatibility` (PB-D6) at the
PB-D7 camera. Owner: 102 maker + 52 checker (§4). Independent
QC covers code/logs only — no independent art-QC gate
(PB-D14); look verdict is the user's. Until that bundle exists
for a gate, its verdict stays **NOT RUN** (§4).
