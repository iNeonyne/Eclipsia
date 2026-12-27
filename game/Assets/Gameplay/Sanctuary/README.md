# Eclipsia Gameplay — Sanctuary (ticket B)

Discover / rest-heal / fast-travel / death-return state machine.
Namespace: `Eclipsia.Gameplay.Sanctuary`. Persistence is
`Eclipsia.Core.Save`; this folder owns rules only.

Canon: death returns Elyra to the last sanctuary as a **gameplay rule
only** — no in-story explanation, nothing here carries story text.
Dawnbrand's Ch.1 sanctuary resonance hooks onto `Rested` from
content wiring; it is not decided in this folder.

## Files

| File | Owns |
|---|---|
| `SanctuaryService.cs` | Registry, discover-once, rest (heal + respawn point + autosave request), fast-travel gating matrix, death respawn plan, save sync by stable ID |
| `SanctuaryZone.cs` | Thin scene adapter: authored id/region/respawn point/radius, ground-plane `Contains()` (greybox has no physics triggers — poll on sim tick or key off `CurrentZoneId`) |
| `SanctuaryTravelModel.cs` | OW-3 presentation model: discovered-only menu rows, refusal text, `Attempt()` delegating to the service (pure, no UnityEngine) |
| `SanctuarySelfTests.cs` | Framework-free `RunAll()`; empty = pass (includes `SanctuaryTravelSelfTests` refusal matrix + QC-03 held travel) |

## Contract for the integrator

1. Register defs at bootstrap (`SanctuaryZone.BuildDef()` per placed
   zone, or authored `SanctuaryDef`s). Gate 1A id is `"sanctuary"`,
   matching the `Gate1ALevel` zone id; respawn point still needs
   authoring at the shrine (terrace centre is only a placeholder).
2. Zone entry → `Discover(id)`; interact/rest → `Rest(id, health)`,
   then autosave if `AutosaveRequested`.
3. Fast travel (OW-3, wired): the sanctuary menu
   (`PauseMenu` page over `SanctuaryTravelModel` rows) lists
   discovered sanctuaries only, free, armed second tap. The
   integrator prepares the destination first
   (`StreamingDirector.PrepareTeleport` + view-cell pins, fade,
   `ViewReady` gate, bounded abort) and only then calls
   `SanctuaryTravelModel.Attempt(...)` → `TryFastTravel(...)` as
   the commit authority; on success hard-cut via
   `ElyraController.Teleport(def.RespawnPoint)`, camera snap,
   autosave. Boss-room presence folds into `inCombat` (§30).
   `moveRespawn: false` is the QC-03 hold (pre-boss banner
   arrival must not move the death point), same semantics as
   `Rest`. Detail: `Docs/OW3-SANCTUARY-NETWORK.md`.
4. On death: `OnDeath(health, level.Spawn)` → hard-cut to
   `plan.Position` (camera snaps, no interpolation smear), autosave.
5. Save/load: `ApplyToSave(data)` before every write;
   `LoadFromSave(data)` after a validated load.

## Flagged assumptions (playtest / Neonyne decision, change in one place)

- Fast-travel arrival counts as rest (full heal + respawn point move).
- Death has no currency/progress penalty (none decided in canon).
- Rest/fast-travel/death all request autosave; `SaveStore` throttles.
