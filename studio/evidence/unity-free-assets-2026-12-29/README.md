# Free Unity assets staging — 2026-12-29

Candidate staging only. Chapter 1 NOT READY, Gate 1A 0/18, strictly-final art 0.
No purchases. Packages staged separately; arena/MC/UI lanes not overwritten.

| Asset | Price | Licence | Obtained | Imported/test |
|---|---|---|---|---|
| Virtual Joystick Pack (Terresquall, store 261317) | FREE | Standard Unity Asset Store EULA, Extension Asset | BLOCKED: no local .unitypackage/cache; Asset Store account download (browser/editor My Assets) required | NOT RUN |
| Lean Touch (Carlos Wilkes, store 30111) | FREE | Standard Unity Asset Store EULA | BLOCKED: same | NOT RUN |
| Pixel UI Kit (ThatDev4020, store 428536) | FREE, purchased 2026-12-26 per listing | Standard Unity Asset Store EULA, Extension Asset | BLOCKED: purchased but no local package cache found | NOT RUN; UI lane locally recreated purple/gold pixel HUD/joystick sprites in Assets/Eclipsia/UI (not the kit) |
| DOTween (Demigiant) | FREE | DOTween licence (free use incl. commercial; see dotween.demigiant.com/license) | BLOCKED in this lane: official v1.3.055 zip (Unity 7 beta fix) exists at dotween.demigiant.com/download; direct fetch failed, needs parent browser download or Asset Store | NOT RUN |
| Medieval Village 2.5D Free Starter (store 431142) | FREE | Standard Unity Asset Store EULA | BLOCKED: same account download | NOT RUN |
| Fog Particles (store 351840) | FREE | Standard Unity Asset Store EULA | BLOCKED: same account download | NOT RUN |

## Arena additions (coordinated, no lane overwrite)
- Mobile pixel HUD + virtual joystick + action buttons: added by UI lane
  (Assets/Eclipsia/UI/MobileHud.cs, runtime bootstrap into SimpleArena).
- Fog/village props from the actual packages: NOT added (packages not obtained).
  Arena already has M2 grey props + 2D house/tree; scene fog currently off.

## Next step to obtain
Parent browser (signed-in Unity account): Add to My Assets (free) for
261317, 30111, 431142, 351840 (+ DOTween/Pixel UI already), then editor
Package Manager > My Assets > Download/Import into a test copy first,
compile on Unity 7000.0.0b2, then import suitable pieces into arena.

## Screenshot QC (2026-12-29)
Arena mobile HUD proof rendered by UI lane (Unity 7000.0.0b2 batchmode):
studio/evidence/mobile-ui-2026-12-29/arena_mobile_hud_1280x720.png
PASS candidate: pixel panel HP bar, virtual joystick, DASH/ATK buttons in arena;
Elyra sprite + dummy RED telegraph visible. Compile implied by render.
Flaws: joystick oversized/partly cropped bottom-left, buttons overlap tree,
grey 3D props clash with 2D, no fog/village package art, device NOT RUN.
