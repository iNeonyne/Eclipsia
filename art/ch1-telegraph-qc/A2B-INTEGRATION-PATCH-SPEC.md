# A2b INTEGRATION PATCH SPEC — telegraph mesh swap (for the integrator)

Implementer ticket landed the geometry + view; the files below were
**not** edited (other writers active). This is the exact swap.
Line numbers drift while other writers work — anchor on symbols.

## Landed (do not re-create)

- `Assets/Core/Combat/TelegraphVolume.cs` — single geometry source.
  `TelegraphVolume.ForEnemy(shape, origin, dir, preferredRange)`,
  `.Circle/.Ring/.Cone/.Line(...)`, `.Contains(centre, playerRadius)`
  (= legacy strike semantics exactly), `.WriteOutline(pr, segments,
  buffer, out holeStart)` (drawn = strike + pr), `.ClipOutline(...)`
  half-plane wall-clip, `TelegraphTierStyle.For(tier)` (density/edge/
  ticks/double-edge; never footprint), `DefaultPlayerRadius = 0.3f`.
- `Assets/Core/Combat/TelegraphVolumeSelfTests.cs` — registered in
  `Tools/run_self_tests.sh` + `Assets/Tests/EditMode/SelfTestWrappers.cs`.
  PASS: IoU ≥ 0.98 (measured min 0.9968), false-safe 0, false-danger
  ≤ 2% (measured 0.0000), 16 rotations, tier footprint invariant,
  legacy-equivalence grid, safe-centre probes, wall-clip.
- `Assets/Presentation/TelegraphView.cs` — pooled fill+edge mesh view
  + `TelegraphViewPool`. API:
  `view.Show(volume, tier, height, slot, clipDistance = +inf, clipDirection = default)`
  then `view.SetProgress(progress, Time.unscaledTime)` per frame;
  `view.Hide()`. Fill sorting = `IsoMath.SortingOrder(origin,height)+1`
  (GroundDecals band, below bodies at +2); edge = `+4+slot` (above
  bodies/decorative/other fills). `slot` = progress rank, most
  imminent highest. Rebuild only on volume/tier/clip change.

Semantics locked: **drawn = strike + PlayerRadius 0.3** — foot centre
inside drawn shape ⇔ hit. Presentation only, no balance change
(legacy-equivalence grid in the self-tests pins this).

## 1. `Assets/Gameplay/Enemies/EnemyActor.cs` — delegate strike

Replace the body of `EnemyStrikeVolume.Overlaps(shape, origin,
direction, preferredRange, playerPosition, playerRadius)` with:

```csharp
return TelegraphVolume.ForEnemy(shape, origin, direction, preferredRange)
    .Contains(playerPosition, playerRadius);
```

Delete the duplicated constants (0.6 / 1.2 / 0.7 / 120°) from the
comment/body — they now live in `TelegraphVolume`
(`EnemyReachOffset` etc.). Keep the public API and the
`Overlaps(EnemyBrain, ...)` overload unchanged.

## 2. `Assets/Gameplay/Enemies/BossRemnant.cs` — delegate + expose volume

Add to `BossTelegraph`:

```csharp
public TelegraphVolume Volume
{
    get
    {
        return Kind == BossAttackKind.Sweep
            ? TelegraphVolume.Cone(Origin, Direction, Radius, ArcDegrees)
            : TelegraphVolume.Circle(Origin, Radius); // Slam + Pool (filled)
    }
}

public bool Overlaps(Vec2 playerPosition, float playerRadius)
{
    return Volume.Contains(playerPosition, playerRadius);
}
```

(Replace the existing `Overlaps` body; Pool stays Circle so it draws
filled automatically — the ring-row inversion dies here.)

## 3. `Assets/Presentation/GreyboxBootstrap.cs` — enemy views

- `EnemyView` struct: replace `Transform TelegraphRoot;
  SpriteRenderer Telegraph;` with `TelegraphView Telegraph;`
- Build site (`new GameObject("Telegraph_" + actor.Id)` block):
  replace with
  `view.Telegraph = TelegraphView.Create(root.transform, "Telegraph_" + actor.Id);`
  (parent must be the scene root transform, NOT the enemy root —
  `Show` positions in world render space).
- Sync site (the `bool telegraphing = brain.IsTelegraphing;` block):
  delete the ellipse/`EnvVfx256View.TelegraphSprite`/`reach / 0.625f`/
  centre-shift code; replace with:

```csharp
bool telegraphing = brain.IsTelegraphing;
if (!telegraphing)
{
    view.WasTelegraphing = false;
    view.Telegraph.Hide();
}
else
{
    var volume = TelegraphVolume.ForEnemy(
        brain.ActiveTelegraph.Spec.Shape,
        brain.TelegraphOrigin, brain.TelegraphDirection,
        brain.Profile.PreferredRange);
    float height = _heightField != null
        ? _heightField.HeightAt(brain.TelegraphOrigin) : 0f;
    float clip = ClipDistance(brain.TelegraphOrigin,
        brain.TelegraphDirection, volume.DrawnReach(PlayerRadius)
            + (volume.Shape == TelegraphShape.Line ? volume.Length : 0f));
    view.Telegraph.Show(volume, brain.ActiveTelegraph.Spec.Tier,
        height, slot: 0, clipDistance: clip);
    view.Telegraph.SetProgress(
        (float)brain.ActiveTelegraph.Progress, Time.unscaledTime);
    if (!view.WasTelegraphing) { /* existing audio cue, unchanged */ }
}
```

  Slot: assign progress rank across all live telegraphs (enemy+boss)
  if you want strict imminent-on-top; 0 is acceptable for first swap
  (edge still above every fill). Do not clip Circle/Ring by centre
  shift ever again — `Show` half-plane-clips Cone/Line/Circle and
  ignores clip for Ring.

## 4. `GreyboxBootstrap.cs` — boss views

- Field: `List<SpriteRenderer> _bossTelegraphViews` →
  `List<TelegraphView> _bossTelegraphViews`.
- `BuildBoss`: each slot `TelegraphView.Create(root.transform,
  "BossTelegraph_" + i)`.
- `SyncBossViews` loop: delete row mapping (`Pool ? 3 : Sweep ? 1 : 0`),
  `52f / 48f`, sweep centre-offset `+ t.Direction * (t.Radius * 0.5f)`,
  legacy `ProductionArt.VfxFrame("telegraph", ...)`. Replace with:

```csharp
BossTelegraph t = _boss.LiveTelegraphs[i];
float height = _heightField != null ? _heightField.HeightAt(t.Origin) : 2f;
float clip = float.PositiveInfinity;
Vec2 clipDir = t.Direction;
if (BossTelegraph.IsWallClippable(t.Kind))
{
    // Sweep clips along its cone; Slam clips toward Elyra. Pool exempt.
    if (t.Kind != BossAttackKind.Sweep)
        clipDir = (_elyra.GroundPosition - t.Origin).Normalized;
    if (clipDir.LengthSquared < 1e-6f) clipDir = t.Direction;
    clip = ClipDistance(t.Origin, clipDir, t.Radius + PlayerRadius);
}
view.Show(t.Volume, t.Telegraph.Spec.Tier, height, slot: i,
    clipDistance: clip, clipDirection: clipDir);
view.SetProgress((float)t.Telegraph.Progress, Time.unscaledTime);
```

  (`Show` returns false if the clip swallows the shape — strike will
  wall-stop; nothing else to do.)

## 5. `GreyboxBootstrap.cs` — replace `ClipTelegraph`

Delete the centre-shift `ClipTelegraph(origin, direction, reach, out
centre, out clippedReach)`; add:

```csharp
/// <summary>Distance to the first occluder along the strike lane,
/// +infinity when clear. The view half-plane-clips the outline at
/// this distance; the unoccluded side is never shrunk.</summary>
private float ClipDistance(Vec2 origin, Vec2 direction, float reach)
{
    if (_los == null || direction.LengthSquared < 1e-6f || reach <= 0f)
        return float.PositiveInfinity;
    Vec2 dir = direction.Normalized;
    LineOfSightResult line = LevelLineOfSight.StrikeLine(
        _los, _heightField, origin, origin + dir * reach);
    return line.Clear ? float.PositiveInfinity : reach * line.ClipFraction;
}
```

Also pin the radius: change `private const float PlayerRadius = 0.3f;`
to `private const float PlayerRadius = TelegraphVolume.DefaultPlayerRadius;`
so strike and drawing can never disagree on the expansion.

## 6. Retire tier-by-radius (audit §4.7-4.8)

- `Assets/Gameplay/Environment/EnvVfx256.cs`: remove/retire the
  telegraph sheets + tier-by-radius mapping (`≤1.4` light, `≥2.2`
  heavy) and update the self-test that pins it
  (`EnvVfx256SelfTests`). Code stops referencing first; asset
  deletion needs the usual delete gate.
- `Assets/Presentation/Environment/EnvVfx256View.cs`:
  `TelegraphSprite(radius, progress)` becomes dead — delete once
  GreyboxBootstrap no longer calls it.
- `Assets/Gameplay/ProductionArt.cs`: legacy `telegraph` sheet rows
  no longer used by boss; keep only if referenced elsewhere, else
  mark retired in `ch1-vfx.json`.

## 7. Docs

- `Docs/CH1-ENV-VFX-256-INTEGRATION.md` drawn==true claim → mesh truth.
- `Assets/Presentation/Production/VFX/ch1-vfx.json` direction policy /
  true_geometry superseded by `TelegraphVolume` + `TelegraphView`;
  add effect-registry row (owner enemy/boss, role telegraph, tier
  Light/Standard/Heavy/Signature, pool ≤3 shared).

## 8. Verify after swap (integrator, then independent QC)

1. `bash Tools/run_self_tests.sh` — all suites, incl.
   `TelegraphVolumeSelfTests`, `EnemySelfTests`, `EnvVfx256SelfTests`
   (updated), `IntegratorSelfTests`.
2. In-engine captures per audit §6.9 (each Ch.1 role + boss 3 kinds,
   3 overlapping, grass/dirt/marble/corruption, greyscale + colour,
   phone size; edge contrast ≥3:1; boundary visible with actor/prop
   in front — check `DepthLayers` foreground sorting 9000 corner
   occluders never cover an edge; if they do, that is a DepthLayers
   fix, not a view fix).
3. POCO device proof §6.10 + uncoached read test §6.11 — NOT RUN
   until done; telegraphs stay candidate, not final, until then.
4. Known design flag (separate ticket, audit §4): Caster circle
   r6.6 / roster ring / sniper lane drawn truthfully cover most of
   the screen — re-author ranged volumes as targeted shapes.

Rollback: revert the bootstrap swap only; views are pooled
presentation with no save/combat state, and `TelegraphVolume`
delegation is behaviour-identical (self-test pinned).
