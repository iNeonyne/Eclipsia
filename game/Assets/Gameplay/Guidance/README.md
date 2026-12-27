# OW-2 Guidance (candidate)

Canon §30.4 / roadmap doc 06 §4.5: guidance without a funnel.
Journal + landmarks lead by default; marker/compass is an optional
player toggle, **default OFF**; optional-content markers are
discovered-only; map fragments reveal shape, not icons.
Chapter 1 / West only — later chapters add catalogs when authored.

Status: **candidate**. Pure C# systems + self-tests + a minimal HUD
hook (`HudState.GuidanceCompass*` fields, `TouchHud.DrawGuidanceCompass`).
Not yet wired into the bootstrap/save/settings menu — that is the
integrator step below. Nothing here changes live behaviour while
the toggle is off (the default).

## Files

- `MainQuestJournal.cs` — one entry per `Chapter1Content` step:
  place + person + story reason + landmark hint. Future entries are
  structurally unreachable (`EntriesUpTo`); no early reveals.
- `GuidanceSettings.cs` — marker/compass toggle (default OFF),
  discovered-only invariant, settings serialize/deserialize.
- `PoiDiscovery.cs` — registry over `LevelDef.Pois`; proximity
  discovery; `VisibleMarkers()` returns discovered POIs only.
- `MapFragments.cs` — West fragment catalog (reveal polygons) +
  held collection. Shape only: granting a fragment adds zero markers.
- `MainQuestCompass.cs` — bearing/cardinal/strip math, step target
  resolution (anchor prop, else zone centre), arrival hide.
  Direction only, never distance.
- `GuidanceService.cs` — facade the integrator owns beside
  `Chapter1Slice`.
- `GuidanceSelfTests.cs` — `RunAll()`; empty = pass.

## Integrator wiring (not done in OW-2)

1. Construct `GuidanceService(WestMapLevel.Build())` beside the
   chapter slice; `SyncStep(slice.CurrentStepId)` on step change.
2. Throttled movement/zone-entry: `OnPlayerMoved(elyraPos)` →
   toast newly discovered POI names.
3. HUD push: copy `HudSnapshot(pos, headingDeg).Compass` into
   `HudState.GuidanceCompassVisible / GuidanceCompassRelativeDeg /
   GuidanceCompassHeadingDeg / GuidanceCompassCardinal`.
   Heading convention: 0 = north (+Y world), clockwise; convert the
   isometric screen facing once at this boundary.
4. Settings menu: a "Main-quest marker/compass" toggle bound to
   `Settings.ToggleMainQuestMarkerCompass()`, persisted via
   `ExportSettings()` / `RestoreSettings(...)`.
5. Journal page: `JournalEntries()` (completed + current only),
   each entry `FormatLines()`.
6. Map screen: draw `HeldFragments()` polygons as terrain shape and
   `VisibleMarkers()` as the only POI icons. Never draw undiscovered
   POIs, even inside revealed shape.
7. Fragment grants: call `Fragments.Grant(id)` at authored
   NPC/explorer/reward points (grant placement is story wiring).
8. Save: persist `ExportDiscoveredPoiIds()` +
   `ExportHeldFragmentIds()` (stable IDs); restore on load.
9. Register tests: add `GuidanceSelfTests` to
   `Tests/EditMode/SelfTestWrappers.cs` and `Tools/run_self_tests.sh`
   (both outside OW-2 file ownership).

## Tuning owed to playtest

Discovery radii, compass `ArriveRadius`, fragment shape edges, and
journal prose are candidate values/text for independent QC +
uncoached playtest (roadmap falsifiable test: player can state
where the main quest waits without a marker). Fail = guidance
redesign, not more markers.
