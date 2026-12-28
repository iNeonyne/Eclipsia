# 102 — Sky, Horizon & Atmosphere

> Locks: BOUNDARIES PB-D1–PB-D15 — HD-2D 256×384 8/16, 12 shards separate, navy violation, RED telegraphs, gl_compatibility, pitch −35.264°, mobile-only Android.
> Owner: sky/horizon/fog backdrop rendering only. Neighbours: 108 decides celestial state, 24 lighting look, 72 weather/day-night, 52 renderer cost, 30 palette. Visual only, no gameplay. Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order) — exact pointer, variants are defects. Tool status: BOUNDARIES.
> Gates: NOT RUN (2026-12-28) until run; owner = 102 maker; unblock = named evidence in body.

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
SK1 iso-capture proof: no skybox/horizon spend where ground fills frame; backdrop visible only at authored edges (§1) · SK2 fog never hides RED telegraph/landmark in capture at max density · SK3 backdrop ≤3 draw calls/view in profiler. Owner: 102 maker + 52 checker; evidence: captures + profiler. NOT RUN.
