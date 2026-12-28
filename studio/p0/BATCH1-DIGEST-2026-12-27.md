# P0 Batch 1 Digest — 2026-12-27 (coordinator integration)

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


Gate 1A **0/2**, Chapter 1 **not ready**, device/playtest/listening **NOT RUN**. Nothing published/spent/sent. Screenshots internal only.

## Locks recommended by leads (coordinator adopts as working locks; device/QC proof still owed)
- **Camera:** pitch −35.264° / yaw 45° / ortho / size 12 m. Telegraph +15.5% height, occlusion strip −18% vs −30°; Elyra 10.89% screen height (in 10–14% band). Counter-case −30° town identity recorded in report. Anchor/zoom decision owed P1-MOV.
- **Renderer:** Mobile (Vulkan) primary, Compatibility fallback/low tier, Forward+ banned Android. VM has no Vulkan ICD → Mobile visual NOT RUN, fallback proven live; final G0 lock BLOCKED on device proof. Shared project not flipped. Correction: GPUParticles3D DO render on Compatibility (playbooks 08/24/29 wrong, fix owed). SSAO excluded from shared look (absent on Mobile).
- **Texel:** 64 px/m + Nearest-with-mipmaps; lossless atlases/hero/character/UI/alpha, ASTC HQ only large tiling. Import preset must explicitly set mipmaps + compression (Blazium defaults trap).

## Tickets
| Ticket | Verdict | Key result |
|---|---|---|
| P0-AUD-01 reuse | PASS (QC owed) | Keep dialogue/quest/audio/save*/touch/streaming-core; Adapt UI/combat/telegraph/sanctuary; VFX Rewrite; world/camera Drop (deleted concurrently, 115 files). Autowork 215/6110/0 + playthrough 52 on pre-deletion snapshot. Live tree = donor library, no integrator — next ticket wire Node3D Main + rerun tests frozen tree. 171MB 2D PNG export risk, delete only if Neonyne names. |
| P0-CAM-01 camera | PASS (QC owed) | 8 real-renderer captures, measurements analytic <1px. Ridge governs occlusion. Input/device/motion NOT RUN. |
| P0-REN-01 renderer | BLOCKED final lock | Compatibility PASS VM; Mobile NOT RUN VM (no Vulkan); device NOT RUN. |
| P0-TEX-01 texel | PASS (QC owed) | 22 captures, 64px/m both pitches day/night; ASTC offline only; device NOT RUN. |
| P0-DOC-01 docs | PASS list / FAIL agreement | 64 conflicts (S1 24/S2 29/S3 11), 61 superseded w/ replacement text, decisions D1–D7 batched. Canon wins until approved/applied. Counted Ch1 denominator proposal; enemy families BLOCKED (≥6 roles vs ≤2 cap). Gate1A mapping: report both, no silent redefinition. |

## Decisions for Neonyne (batched, from P0-DOC-01 §5)
D2 FPS tiers 60 design/90 optional/120 opt-in (docs say sustained 120 gate — amend by name) · D3 no art-QC gate (maker+Neonyne look) vs canon independent-QC final · D4 Ch1 Briarford-centred, Millow/Veywatch POI/outposts · D1 camera pitch (lead recommends −35.264°) · D5 pixel permanence/texel (64 locked working) · D6 hidden dev keyboard · D7 side camera parked.

## Next
Batch 2 (P0-KIT-01, P0-ELY-01, P0-CMB-01, P0-LVL-01) + integrator ticket for Node3D Main/test floor + playbook particle correction + studio sync. Independent QC Batch1 running.

## Independent QC (role 11, maker≠QC)
5/5 PASS as evidence/recommendation tickets. 4 minor defects, none overturn recommendations: AUD scene count 11→13 + PNG 1175→1179; REN fallback draw numbers unmeasured (-1 log) mark NOT RUN; TEX soften "identical-or-better every case" (64px/m shimmer 4.37 vs 4.13%). Device/touch/listening/Mobile-visual/input/20:9/Android-import NOT RUN honestly in all reports.
