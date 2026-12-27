using System;
using System.Collections.Generic;
using Eclipsia.Core;
using Eclipsia.Data;
using Eclipsia.Gameplay.Performance;
using UnityEngine;

namespace Eclipsia.Gameplay
{
    /// <summary>
    /// Builds the level from authored data: candidate sprites by
    /// zone/kind (VisualKeyMap, pure and self-tested) over the
    /// greybox depth rules - value hierarchy ground darkest -> props mid
    /// -> cast brightest, cliff faces, cast + contact shadows under
    /// props, foot-Y sorting on everything, foot-box collision from
    /// authored data (decorative crop/garden/meadow bushes and grave
    /// plots reduced builder-side, TryCollisionFootprint; authored
    /// data itself is never mutated). Missing candidate
    /// art fails loudly (magenta); there is no grey/placeholder fallback.
    /// Candidate art, not final.
    /// Flat ground shapes (tiles, terraces, stairs, pools, shadows) are
    /// true isometric footprints: a sheared quad whose four vertices are
    /// the ground rect's corners through IsoMath.GroundToRender (2:1
    /// diamond/parallelogram), never an axis-aligned rectangle. Upright
    /// prop bodies stay vertical quads, as sprites will.
    /// </summary>
    public static class GreyboxLevelBuilder
    {
        // ---- Performance wiring (pooling + sliced cell build) ----
        // PoolHost is set by GreyboxBootstrap in play mode only.
        // Pooled sprite/mesh nodes replace new GameObject +
        // AddComponent for prop/shadow/diamond/cliff nodes in the
        // streaming cell path, and WestCellLoader returns them on
        // unload/cancel instead of Destroy-ing the whole subtree's
        // nodes. Edit-mode baking (Addressables cell scenes) and
        // the synchronous whole-level build never pool: baked
        // scenes must not serialize pooled-node components, and a
        // non-streaming build has no unload to return nodes at.
        private static PerformancePoolHost _poolHost;

        public static void SetPoolHost(PerformancePoolHost host)
        {
            _poolHost = host;
        }

        public static void ClearPoolHost(PerformancePoolHost host)
        {
            if (_poolHost == host) _poolHost = null;
        }

        private static bool PoolingActive(CellVisualBuildJob job)
        {
            return job != null && job.UsePools && _poolHost != null
                && Application.isPlaying;
        }

        private static SpriteRenderer CreateSpriteNode(
            Transform parent, string name, CellVisualBuildJob job)
        {
            if (PoolingActive(job))
            {
                PooledSpriteNode node = _poolHost.SpriteNodes.Get();
                job.TrackSpriteNode(node);
                node.transform.SetParent(parent, false);
                node.gameObject.name = name;
                node.gameObject.SetActive(true);
                return node.Renderer;
            }
            var go = new GameObject(name);
            go.transform.SetParent(parent, false);
            return go.AddComponent<SpriteRenderer>();
        }

        private static MeshRenderer CreateMeshNode(
            Transform parent, string name, CellVisualBuildJob job,
            out MeshFilter filter)
        {
            if (PoolingActive(job))
            {
                PooledMeshNode node = _poolHost.MeshNodes.Get();
                job.TrackMeshNode(node);
                node.transform.SetParent(parent, false);
                node.gameObject.name = name;
                node.gameObject.SetActive(true);
                filter = node.Filter;
                return node.Renderer;
            }
            var go = new GameObject(name);
            go.transform.SetParent(parent, false);
            filter = go.AddComponent<MeshFilter>();
            return go.AddComponent<MeshRenderer>();
        }

        /// <summary>Resident boss prop renderer (HD remnant), set on
        /// cell build so the bootstrap can animate/hide it on death.
        /// May be a destroyed Unity object after cell unload - check
        /// with == null (fake-null) before use.</summary>
        public static SpriteRenderer BossRenderer;

        private static Sprite _whiteQuadSprite;

        /// <summary>1x1 white quad: loud magenta error marker for
        /// missing candidate art only (tinted at the call site),
        /// never a silent substitute sprite.</summary>
        public static Sprite WhiteQuadSprite
        {
            get
            {
                if (_whiteQuadSprite == null)
                {
                    var tex = new Texture2D(1, 1, TextureFormat.RGBA32, false);
                    tex.SetPixel(0, 0, Color.white);
                    tex.Apply();
                    tex.filterMode = FilterMode.Point;
                    // 1x1 px at 1 PPU = 1x1 unit quad, pivot at foot centre-bottom.
                    _whiteQuadSprite = Sprite.Create(tex, new Rect(0, 0, 1, 1),
                        new Vector2(0.5f, 0f), 1f);
                }
                return _whiteQuadSprite;
            }
        }

        private static Sprite _isoDiamondSprite;

        /// <summary>
        /// Generated 2:1 iso diamond (128x64, point-filtered, centre pivot,
        /// 128 PPU = 1.0 x 0.5 units). Scale uniformly by the desired
        /// diamond width; height follows at half. For actor shadows and
        /// telegraph footprints; authored ground rects use the exact
        /// sheared-quad mesh below so non-square footprints stay true.
        /// </summary>
        public static Sprite IsoDiamondSprite
        {
            get
            {
                if (_isoDiamondSprite == null)
                {
                    const int w = 128, h = 64;
                    var tex = new Texture2D(w, h, TextureFormat.RGBA32, false);
                    var pixels = new Color32[w * h];
                    for (int y = 0; y < h; y++)
                    for (int x = 0; x < w; x++)
                    {
                        float dx = Mathf.Abs(x + 0.5f - w * 0.5f) / (w * 0.5f);
                        float dy = Mathf.Abs(y + 0.5f - h * 0.5f) / (h * 0.5f);
                        pixels[y * w + x] = dx + dy <= 1f
                            ? new Color32(255, 255, 255, 255)
                            : new Color32(255, 255, 255, 0);
                    }
                    tex.SetPixels32(pixels);
                    tex.Apply();
                    tex.filterMode = FilterMode.Point;
                    _isoDiamondSprite = Sprite.Create(tex, new Rect(0, 0, w, h),
                        new Vector2(0.5f, 0.5f), 128f);
                }
                return _isoDiamondSprite;
            }
        }

        public sealed class BuiltLevel
        {
            public CollisionWorld Collision;
            public HeightField HeightField;
            public Rect2 RenderBounds;
        }

        public static BuiltLevel Build(LevelDef level, Transform parent)
        {
            var built = new BuiltLevel
            {
                Collision = new CollisionWorld(),
                HeightField = new HeightField()
            };
            BuildVisuals(level, parent, level.Zones);
            AddGlobalRules(level, built);
            return built;
        }

        /// <summary>Global collision + heightfield + render bounds for the
        /// whole level, NO visuals. Streaming integration: rules stay
        /// persistent across every cell seam while cell visuals stream
        /// in/out via BuildCellVisuals (WestCellLoader).</summary>
        public static BuiltLevel BuildGlobalRules(LevelDef level)
        {
            var built = new BuiltLevel
            {
                Collision = new CollisionWorld(),
                HeightField = new HeightField()
            };
            AddGlobalRules(level, built);
            return built;
        }

        private static void AddGlobalRules(LevelDef level, BuiltLevel built)
        {
            for (int i = 0; i < level.Terraces.Count; i++)
                built.HeightField.AddTerrace(level.Terraces[i]);
            for (int i = 0; i < level.Stairs.Count; i++)
                built.HeightField.AddStair(level.Stairs[i]);
            for (int i = 0; i < level.Props.Count; i++)
            {
                PropDef prop = level.Props[i];
                Rect2 footprint;
                if (TryCollisionFootprint(prop, out footprint))
                    built.Collision.Add(new Blocker(prop.Id, footprint, prop.Band, prop.Tall));
            }

            built.RenderBounds = RenderBoundsOf(level.GroundBounds);
        }

        /// <summary>Decorative-blocking reduction (Ch1 env
        /// directive, slice C): collision follows use, not sprite
        /// size (ground-terrain-design). Crop/garden/meadow bushes
        /// are worked soft planting Elyra brushes through, so they
        /// register no blocker; hedgerow/fence-substitute bushes
        /// (id contains hedge/fence) and every other bush (road
        /// edge, windbreak, bank, grove) keep their authored
        /// footprint, so no boundary silently opens. Graves keep a
        /// 0.3x0.3u centre footbox (the stone itself) instead of
        /// the full 0.6x1.0 plot, so memorial rows no longer pinch
        /// dash/retreat lines. Signpost/banner already author a
        /// 0.3x0.3 pole footprint and keep blocking unchanged; no
        /// duplicate-pair pinch logic is needed builder-side.
        /// Authored data is never mutated; LOS occluders are a
        /// separate kind-based set (bush/grave never occluded).
        /// Returns false when the prop registers no blocker.</summary>
        public static bool TryCollisionFootprint(PropDef prop,
                                                 out Rect2 footprint)
        {
            footprint = prop != null ? prop.Footprint : new Rect2();
            if (prop == null || !prop.Blocking) return false;
            string id = prop.Id ?? "";
            if (prop.Kind == "bush"
                && id.IndexOf("hedge", StringComparison.Ordinal) < 0
                && id.IndexOf("fence", StringComparison.Ordinal) < 0
                && (id.IndexOf("crop", StringComparison.Ordinal) >= 0
                    || id.IndexOf("garden", StringComparison.Ordinal) >= 0
                    || id.IndexOf("meadow", StringComparison.Ordinal) >= 0
                    || id.IndexOf("eastfield", StringComparison.Ordinal) >= 0))
                return false;
            if (prop.Kind == "grave")
            {
                Vec2 c = prop.Footprint.Center;
                float w = Mathf.Min(0.3f, prop.Footprint.W);
                float h = Mathf.Min(0.3f, prop.Footprint.H);
                footprint = new Rect2(c.X - w * 0.5f, c.Y - h * 0.5f, w, h);
            }
            return true;
        }

        /// <summary>Clean-water pool ids (authored stream/millrace/
        /// marsh watercourses) vs corruption pools. The pool kind
        /// has one VisualKey (prop_corruption_pool), so the
        /// builder owns this split by authored id; a clean-water
        /// visual key remains a VisualKeyMap/art follow-up.</summary>
        public static bool IsCleanWaterPool(PropDef prop)
        {
            if (prop == null || prop.Kind != "pool") return false;
            string id = prop.Id ?? "";
            return id.IndexOf("_stream_", StringComparison.Ordinal) >= 0
                || id.IndexOf("millrace", StringComparison.Ordinal) >= 0
                || id.IndexOf("_marsh", StringComparison.Ordinal) >= 0;
        }

        /// <summary>
        /// Visuals only for one streaming cell sub-LevelDef (see
        /// CellPartition): ground tiles for the cell's clipped
        /// GroundBounds, plus its owned terraces, stairs and props.
        /// Deliberately builds NO collision and NO heightfield: those
        /// stay global/persistent, built once from the whole level via
        /// Build(), so activating/deactivating/unloading a cell visual
        /// can never open a collision hole at a seam. The caller owns
        /// the parent root's active state (WestCellLoader builds cells
        /// inactive and activates on the manager's command).
        ///
        /// Tile/prop candidate choice is by authored zone/kind
        /// (VisualKeyMap). Cells carry no zones of their own
        /// (CellPartition forbids copying global data), so the caller
        /// passes the SOURCE level's zones via the overload below;
        /// without them, tiles fall back to the wilds family. Ground
        /// tiles step 1 u from GroundBounds min, so cell bounds are
        /// assumed integer-aligned (true for Gate 1A and the 128x128
        /// West map) or neighbouring cells' tile grids would misalign
        /// at seams; tile keys hash world coords, so seams agree.
        /// </summary>
        public static void BuildCellVisuals(LevelDef cellLevel, Transform parent)
        {
            BuildVisuals(cellLevel, parent, null);
        }

        public static void BuildCellVisuals(LevelDef cellLevel, Transform parent,
                                            IList<ZoneDef> sourceZones)
        {
            BuildVisuals(cellLevel, parent, sourceZones);
        }

        /// <summary>
        /// Resumable cell-visual build (performance wiring): the
        /// same node-creation order as the synchronous build, cut
        /// into weighted steps so WestCellLoader can spread it over
        /// sim ticks under CellBuildScheduler's slice budget
        /// instead of building ~160 renderer nodes + the 1024-tile
        /// ground-merge loop in one Load command. Work units are
        /// weighted: 1 unit ~= 1 renderer node created, or ~8
        /// ground-tile merge iterations. A single step may exceed
        /// the slice budget (a long wall's segments); Step always
        /// executes at least one step, so progress is guaranteed
        /// and the overshoot is charged to that slice.
        /// Pooled nodes created by this job are tracked here and
        /// returned via ReturnPooledNodes on unload/cancel.
        /// </summary>
        public sealed class CellVisualBuildJob
        {
            private struct PlanStep
            {
                public int Work;
                public Action Run;
            }

            private readonly List<PlanStep> _steps = new List<PlanStep>();
            private readonly List<PooledSpriteNode> _spriteNodes =
                new List<PooledSpriteNode>();
            private readonly List<PooledMeshNode> _meshNodes =
                new List<PooledMeshNode>();
            private readonly List<Mesh> _ownedMeshes = new List<Mesh>();
            private int _next;

            internal CellVisualBuildJob(bool usePools) { UsePools = usePools; }

            public bool UsePools { get; private set; }
            public int TotalWork { get; private set; }
            public int WorkDone { get; private set; }
            public int StepsTotal { get { return _steps.Count; } }
            public int StepsDone { get { return _next; } }
            public bool Complete { get { return _next >= _steps.Count; } }
            public int PooledNodeCount
            {
                get { return _spriteNodes.Count + _meshNodes.Count; }
            }

            internal void AddStep(int work, Action run)
            {
                if (work < 1) work = 1;
                _steps.Add(new PlanStep { Work = work, Run = run });
                TotalWork += work;
            }

            internal void TrackSpriteNode(PooledSpriteNode node)
            {
                _spriteNodes.Add(node);
            }

            internal void TrackMeshNode(PooledMeshNode node)
            {
                _meshNodes.Add(node);
            }

            /// <summary>Uncached runtime mesh (cache-cap overflow):
            /// destroyed when the cell's nodes are returned, never
            /// leaked across rebuilds.</summary>
            internal void TrackOwnedMesh(Mesh mesh)
            {
                if (mesh != null) _ownedMeshes.Add(mesh);
            }

            /// <summary>Execute steps until the work budget is met
            /// (always at least one step). Returns work consumed,
            /// which may exceed the budget by one indivisible step.</summary>
            public int Step(int workBudget)
            {
                int consumed = 0;
                while (_next < _steps.Count
                       && (consumed == 0 || consumed < workBudget))
                {
                    PlanStep step = _steps[_next++];
                    step.Run();
                    consumed += step.Work;
                    WorkDone += step.Work;
                }
                return consumed;
            }

            public void RunToCompletion()
            {
                while (!Complete) Step(int.MaxValue);
            }

            /// <summary>Return every pooled node this job created to
            /// the pool host (reset + deactivate + reparent there).
            /// Call on cell unload/cancel BEFORE destroying the cell
            /// root, which then only holds merged-ground meshes
            /// (freed by their owner) and any unpooled nodes. If the
            /// host is gone (scene teardown) the nodes die with the
            /// root instead; releasing into a dead pool would throw.</summary>
            public int ReturnPooledNodes()
            {
                int returned = 0;
                PerformancePoolHost host = _poolHost;
                if (host != null)
                {
                    for (int i = 0; i < _spriteNodes.Count; i++)
                        if (_spriteNodes[i] != null
                            && host.SpriteNodes.Release(_spriteNodes[i]))
                            returned++;
                    for (int i = 0; i < _meshNodes.Count; i++)
                        if (_meshNodes[i] != null
                            && host.MeshNodes.Release(_meshNodes[i]))
                            returned++;
                }
                for (int i = 0; i < _ownedMeshes.Count; i++)
                    if (_ownedMeshes[i] != null)
                        UnityEngine.Object.Destroy(_ownedMeshes[i]);
                _ownedMeshes.Clear();
                _spriteNodes.Clear();
                _meshNodes.Clear();
                return returned;
            }
        }

        /// <summary>Plan a sliced cell-visual build. The caller
        /// (WestCellLoader) drives Step() under the scheduler slice
        /// and must not activate the root until Complete: a partial
        /// cell is never shown. usePools only for the streaming
        /// path in play mode (see SetPoolHost).</summary>
        public static CellVisualBuildJob BeginCellVisuals(
            LevelDef cellLevel, Transform parent, IList<ZoneDef> sourceZones,
            bool usePools)
        {
            var job = new CellVisualBuildJob(usePools);
            // Ground merge (renderer-budget fix): all ground + terrace-top
            // tiles collect into combined meshes, grouped by sheet texture,
            // sorting order and 32x32 world chunk (= one streaming cell),
            // instead of one SpriteRenderer per 1x1 tile (~10k active
            // renderers in a 3x3 ring vs the 2000 budget). A cell now
            // costs <=2 ground renderers; see Docs/PERFORMANCE-BUDGETS.md.
            var ground = new GroundMerger(parent);
            // Ground overhaul: one memoised material sampler per
            // job, shared by ground + terrace columns, so neighbour
            // resolution costs one TileKeyFor per cell (not nine)
            // and sliced/sync builds resolve identically.
            var sampler = new GroundSampler(cellLevel, sourceZones);
            Rect2 b = cellLevel.GroundBounds;
            int groundRows = Math.Max(1, (int)Math.Ceiling(b.H));
            for (float gx = b.X; gx < b.MaxX; gx += 8f)
            {
                float x0 = gx, x1 = Math.Min(gx + 8f, b.MaxX);
                int tiles = (int)Math.Ceiling(x1 - x0) * groundRows;
                job.AddStep(Math.Max(1, tiles / 8),
                    delegate { BuildGroundColumns(cellLevel, ground, sampler, x0, x1); });
            }
            for (int i = 0; i < cellLevel.Terraces.Count; i++)
            {
                Terrace terrace = cellLevel.Terraces[i];
                job.AddStep(3, delegate { BuildTerraceHead(terrace, parent, job, sampler); });
                int terraceRows = Math.Max(1, (int)Math.Ceiling(terrace.Rect.H));
                for (float gx = terrace.Rect.X; gx < terrace.Rect.MaxX; gx += 8f)
                {
                    float x0 = gx, x1 = Math.Min(gx + 8f, terrace.Rect.MaxX);
                    int tiles = (int)Math.Ceiling(x1 - x0) * terraceRows;
                    job.AddStep(Math.Max(1, tiles / 8),
                        delegate { BuildTerraceTileColumns(terrace, ground, sampler, x0, x1); });
                }
            }
            job.AddStep(16, ground.Flush);
            for (int i = 0; i < cellLevel.Stairs.Count; i++)
            {
                Stair stair = cellLevel.Stairs[i];
                for (int step = 0; step < 5; step++)
                {
                    int stairStep = step;
                    job.AddStep(2,
                        delegate { BuildStairStep(stair, parent, job, stairStep); });
                }
            }
            for (int i = 0; i < cellLevel.Props.Count; i++)
            {
                PropDef prop = cellLevel.Props[i];
                job.AddStep(PropWorkEstimate(prop, sourceZones),
                    delegate { BuildProp(prop, parent, sourceZones, job); });
            }
            // Modular-wall junctions: where a wall run end meets a
            // perpendicular run of the same family, place one corner
            // module (marble) or junction post (fence) so corners
            // connect instead of leaving a notch/gap.
            var junctions = WallJunctions(cellLevel);
            for (int i = 0; i < junctions.Count; i++)
            {
                var junction = junctions[i];
                job.AddStep(2, delegate
                {
                    BuildWallJunction(junction, parent, job);
                });
            }
            return job;
        }

        private static int PropWorkEstimate(PropDef prop, IList<ZoneDef> zones)
        {
            if (prop.Kind == "pool") return 2;
            if (prop.Kind == "wall")
            {
                string zoneId = VisualKeyMap.ZoneIdAt(
                    zones, prop.Footprint.Center);
                Sprite sprite = PropSpriteFor(
                    VisualKeyMap.PropKeyFor(prop, zoneId));
                if (sprite != null)
                {
                    float len = Mathf.Max(prop.Footprint.W, prop.Footprint.H);
                    return 2 + Mathf.Max(1, Mathf.CeilToInt(len / 1.2f));
                }
            }
            return 5; // shadows + body/face/top worst case
        }

        private static void BuildVisuals(LevelDef level, Transform parent,
                                         IList<ZoneDef> zones)
        {
            // Synchronous path (editor bake, whole-level build):
            // identical plan/order to the sliced streaming build,
            // run to completion, never pooled.
            BeginCellVisuals(level, parent, zones, false).RunToCompletion();
        }

        public static Rect2 RenderBoundsOf(Rect2 ground)
        {
            Vec2[] corners =
            {
                IsoMath.GroundToRender(new Vec2(ground.X, ground.Y), 0f),
                IsoMath.GroundToRender(new Vec2(ground.MaxX, ground.Y), 0f),
                IsoMath.GroundToRender(new Vec2(ground.X, ground.MaxY), 2f),
                IsoMath.GroundToRender(new Vec2(ground.MaxX, ground.MaxY), 2f)
            };
            float minX = float.MaxValue, minY = float.MaxValue;
            float maxX = float.MinValue, maxY = float.MinValue;
            for (int i = 0; i < corners.Length; i++)
            {
                minX = Mathf.Min(minX, corners[i].X); maxX = Mathf.Max(maxX, corners[i].X);
                minY = Mathf.Min(minY, corners[i].Y); maxY = Mathf.Max(maxY, corners[i].Y);
            }
            return new Rect2(minX, minY, maxX - minX, maxY - minY);
        }

        // ---- Ground overhaul sampler + sprite resolution ----
        // Memoised per build job: legacy key, material (road +
        // watershed aware, GroundField.MaterialAtCell) and height
        // band per cell. Neighbour transition resolution therefore
        // costs one TileKeyFor per cell total, and every cell in
        // the job (ground + terrace tops, sliced or sync) resolves
        // against the same field. Freed with the job.
        private sealed class GroundSampler
        {
            private readonly LevelDef _level;
            private readonly IList<ZoneDef> _zones;
            private readonly Dictionary<long, string> _legacy =
                new Dictionary<long, string>();
            private readonly Dictionary<long, int> _material =
                new Dictionary<long, int>();
            private readonly Dictionary<long, int> _band =
                new Dictionary<long, int>();

            public GroundSampler(LevelDef level, IList<ZoneDef> zones)
            {
                _level = level;
                _zones = zones;
            }

            private static long Key(int gx, int gy)
            {
                return ((long)(gx + 512) << 32) | (uint)(gy + 512);
            }

            public string ZoneId(int gx, int gy)
            {
                return VisualKeyMap.ZoneIdAt(_zones,
                    new Vec2(gx + 0.5f, gy + 0.5f));
            }

            public string LegacyKey(int gx, int gy)
            {
                string key;
                if (_legacy.TryGetValue(Key(gx, gy), out key))
                    return key;
                key = VisualKeyMap.TileKeyFor(ZoneId(gx, gy), gx, gy);
                _legacy[Key(gx, gy)] = key;
                return key;
            }

            public int Material(int gx, int gy)
            {
                int material;
                if (_material.TryGetValue(Key(gx, gy), out material))
                    return material;
                material = GroundField.MaterialAtCell(
                    LegacyKey(gx, gy),
                    VisualKeyMap.RoadClassAt(gx, gy),
                    VisualKeyMap.StreamDistance(gx, gy),
                    VisualKeyMap.StreamKindAt(gx, gy),
                    gx, gy, Band(gx, gy));
                _material[Key(gx, gy)] = material;
                return material;
            }

            public int Band(int gx, int gy)
            {
                int band;
                if (_band.TryGetValue(Key(gx, gy), out band))
                    return band;
                band = 0;
                var centre = new Vec2(gx + 0.5f, gy + 0.5f);
                for (int i = 0; i < _level.Terraces.Count; i++)
                {
                    Terrace t = _level.Terraces[i];
                    if (t.Band > band && t.Rect.Contains(centre))
                        band = t.Band;
                }
                _band[Key(gx, gy)] = band;
                return band;
            }

            public GroundField.GroundCellPlan Plan(int gx, int gy)
            {
                var plan = GroundField.Resolve(gx, gy,
                    LegacyKey(gx, gy), Material(gx, gy),
                    Material, Band);
                // Fix2 authored piece placement (bridge/ford/
                // millrace/headland/scar/market/well).
                plan.Piece256 = GroundField.PieceNameFor(gx, gy,
                    plan.Material, plan.ForeignMaterial,
                    VisualKeyMap.RoadClassAt(gx, gy),
                    VisualKeyMap.StreamDistance(gx, gy),
                    VisualKeyMap.StreamKindAt(gx, gy));
                return plan;
            }
        }

        /// <summary>Merged ground groups/quads from the most recent
        /// GroundMerger flushes (accumulates; call
        /// ResetGroundStats before a measured build). One group =
        /// one MeshRenderer = one draw for ground. Atlas contract:
        /// with Production256/GroundAtlas present this stays at
        /// ~1-2 per chunk x sorting; unpacked 256 art explodes it
        /// (Flush warns).</summary>
        public static int LastGroundGroupCount { get; private set; }
        public static int LastGroundQuadCount { get; private set; }

        public static void ResetGroundStats()
        {
            LastGroundGroupCount = 0;
            LastGroundQuadCount = 0;
            LastCorruptedCliffSegmentCount = 0;
        }

        // Sprite for one resolved cell, fallback order: directional
        // transition 256, canonical transition 256 + flip, base 256
        // variant, base 256 variant a, legacy HD tile (patch-coherent
        // _b variant, replacing the old per-cell hash speckle).
        // Null only when even the legacy tile is missing (magenta
        // upstream, as before).
        /// <summary>Fix2 animated water/foam: when true, cells
        /// with an Anim256 frame name use it (per-cell phase,
        /// 160 ms frame). Default false = explicit static _a
        /// fallback (water-families spec): merged meshes are
        /// built once per cell, so runtime frame swapping
        /// (UV swap on the water group) is still owed and
        /// enabling this only changes the build-time frame.</summary>
        public static bool AnimateGroundWater = false;

        /// <summary>Fix2 cleansed-pool hook: set by the
        /// streaming/save layer when a pool prop id is in
        /// cleansed state (WorldDeltaStore DeltaKind.Cleansed);
        /// null = no pool cleansed (variant a/b + HD core).</summary>
        public static Func<string, bool> PoolCleansedCheck;

        private static Sprite GroundSpriteFor(
            GroundField.GroundCellPlan plan,
            out bool flipX, out bool flipY)
        {
            flipX = false; flipY = false;
            // Authored piece override wins, never flipped
            // (single-facing pieces).
            Sprite piece = ProductionArt.Ground256(plan.Piece256);
            if (piece != null) return piece;
            if (AnimateGroundWater && plan.Anim256 != null)
            {
                Sprite anim = ProductionArt.Ground256(plan.Anim256);
                if (anim != null) return anim;
            }
            Sprite sprite = ProductionArt.Ground256(plan.Transition256);
            if (sprite != null) return sprite;
            sprite = ProductionArt.Ground256(plan.Canonical256);
            if (sprite != null)
            {
                flipX = plan.FlipX; flipY = plan.FlipY;
                return sprite;
            }
            sprite = ProductionArt.Ground256(plan.Base256);
            if (sprite != null) return sprite;
            sprite = ProductionArt.Ground256(plan.Base256A);
            if (sprite != null) return sprite;
            string legacy = plan.LegacyKey;
            if (plan.Variant > 0
                && ProductionArt.IsProductionEnvironmentKey(legacy + "_b"))
                legacy += "_b";
            return TileSpriteFor(legacy);
        }

        // Overlay/skirt/trim decal quad merged just above the
        // ground tile (sorting preserved: ground, then overlay +
        // grass tufts, then everything else). Missing decal art =
        // no quad; existing cliff/AO/trim nodes remain the
        // elevation fallback.
        private static void AddGroundDecals(GroundMerger ground,
            GroundField.GroundCellPlan plan, Vec2 centre,
            float gx, float gy, Color tint, int sortingOrder)
        {
            Sprite overlay = ProductionArt.Ground256(plan.Overlay256);
            if (overlay != null)
                ground.AddSprite(overlay, centre, gx, gy, tint,
                    sortingOrder);
            Sprite decal = ProductionArt.Ground256(plan.Decal256);
            if (decal != null)
                ground.AddSprite(decal, centre, gx, gy, tint,
                    sortingOrder);
            // Q-2 cliff-mesh: corrupted elevation cells draw
            // no skirt/trim flat decal (plan names are null;
            // this guard is defence in depth so a stale plan
            // can never re-paint the FAIL-final fringe).
            Sprite skirt = plan.CliffMesh ? null
                : ProductionArt.Ground256(plan.Skirt256);
            if (skirt == null && !plan.CliffMesh)
                skirt = ProductionArt.Ground256(plan.Trim256);
            if (skirt != null)
                ground.AddSprite(skirt, centre, gx, gy, tint,
                    sortingOrder);
        }

        // One column band of ground tiles. Column chunking preserves
        // the synchronous build's exact tile insertion order into
        // the merger (gx outer, gy inner), so sliced and sync
        // builds produce identical merged meshes.
        private static void BuildGroundColumns(LevelDef level, GroundMerger ground,
                                               GroundSampler sampler,
                                               float gxMin, float gxMax)
        {
            // Candidate tiles by authored zone: 1x1 ground diamond,
            // centre pivot, unscaled. 256 transition/base art when
            // landed, legacy HD fallback otherwise; missing legacy
            // sheet fails loudly (magenta), never a grey tile.
            Rect2 b = level.GroundBounds;
            for (float gx = gxMin; gx < gxMax; gx += 1f)
            for (float gy = b.Y; gy < b.MaxY; gy += 1f)
            {
                int cx = Mathf.FloorToInt(gx);
                int cy = Mathf.FloorToInt(gy);
                string zoneId = sampler.ZoneId(cx, cy);
                var plan = sampler.Plan(cx, cy);
                bool flipX, flipY;
                Sprite sprite = GroundSpriteFor(plan,
                    out flipX, out flipY);
                if (sprite == null)
                {
                    Debug.LogError("[CANDIDATE] tile missing: "
                        + plan.LegacyKey);
                    ground.AddDiamond(new Rect2(gx, gy, 1f, 1f), 0f,
                        new Color(1f, 0f, 1f), -1000);
                    continue;
                }
                Vec2 centre = IsoMath.GroundToRender(
                    new Vec2(gx + 0.5f, gy + 0.5f), 0f);
                // Depth: smooth rolling-light tint (see GroundTint),
                // stable across cells/reloads/seams.
                Color tint = GroundTint(zoneId, gx, gy, 0f);
                if (plan.Material == GroundField.Grass
                    || plan.Material == GroundField.Field)
                    tint = CalmGrassTint(tint);
                ground.AddSprite(sprite, centre, gx, gy, tint, -1000,
                    flipX, flipY);
                AddGroundDecals(ground, plan, centre, gx, gy, tint,
                    -999);
                AddGrassLayers(ground, plan, zoneId, gx, gy,
                    0f, -999);
            }
        }

        // ---- Layered grass (Neonyne 2026-12-26: grass must look
        // good, not flat/neon/noisy) ----
        // Layer 1: calmer base (below) - the HD grass tiles are
        // saturated; a desaturating multiply keeps reclaiming green
        // without neon, so characters/telegraphs stay brightest.
        // Layer 2: deterministic tuft clusters (existing HD tuft art,
        // two sizes, flipped, warm/cool tinted) scattered by world
        // hash on grass tiles only - breaks the diamond repeat and
        // gives blade height over the flat tile. Layer 3: a second
        // smaller offset cluster + sparse warm flower tint.
        // All merged into the ground mesh (one extra texture group
        // per chunk, no per-tuft renderers), sorted just above the
        // ground and below every actor/prop, no collision, stable
        // across streaming seams (world-coord hash only).
        private static bool IsGrassTile(string tileKey)
        {
            return tileKey != null
                && (tileKey.StartsWith("tile_grass")
                    || tileKey == "tile_field");
        }

        private static Color CalmGrassTint(Color tint)
        {
            // Pull saturation down, keep value: mix toward the
            // tint's own luminance, then a slight deep-green bias.
            float lum = tint.r * 0.35f + tint.g * 0.55f + tint.b * 0.10f;
            return new Color(
                (tint.r * 0.55f + lum * 0.45f) * 0.92f,
                (tint.g * 0.72f + lum * 0.28f) * 0.98f,
                (tint.b * 0.55f + lum * 0.45f) * 0.88f,
                tint.a);
        }

        private static uint GrassHash(float gx, float gy, int salt)
        {
            unchecked
            {
                uint h = (uint)((int)gx * 374761393
                    + (int)gy * 668265263 + salt * 2246822519u);
                h = (h ^ (h >> 13)) * 1274126177u;
                return h ^ (h >> 16);
            }
        }

        private static void AddGrassLayers(GroundMerger ground,
            GroundField.GroundCellPlan plan, string zoneId,
            float gx, float gy, float band, int sortingOrder)
        {
            // Fix2 habitat gate on resolved material (shelf
            // marble carried legacy tile_grass and grew tufts).
            if (!GroundField.TuftHabitat(plan.Material,
                    plan.ForeignMaterial)) return;
            string tileKey = plan.LegacyKey;
            // Density by place: lush wilds/village margins, sparse
            // on the boss clearing and corruption fringe (combat
            // ground stays quiet, telegraphs readable).
            float density = 0.52f;
            if (zoneId == "clearing" || zoneId == "crater") density = 0.16f;
            else if (zoneId == "corruption_front") density = 0.20f;
            else if (zoneId == "graves") density = 0.30f;
            else if (tileKey.Contains("edge")) density = 0.34f;
            // Habitat field (fix round): moisture patches at
            // ~8-tile scale, lush near water, worn near roads -
            // tufts follow place, not uniform stipple.
            float moisture = VisualKeyMap.PatchNoise(
                gx + 0.5f, gy + 0.5f, 8f, 231);
            // Fix2 clumping: moisture squared + 3.5-tile clump
            // field, real gaps instead of even stipple.
            density *= 0.12f + 1.55f * moisture * moisture;
            float clump = VisualKeyMap.PatchNoise(
                gx + 0.5f, gy + 0.5f, 3.5f, 232);
            density *= 0.25f + 1.30f * clump * clump;
            if (plan.Material == GroundField.Field)
                density *= 0.55f;
            else if (plan.Material == GroundField.Graves)
                density *= 0.5f;
            else if (plan.Material == GroundField.Cleansed)
                density *= 0.35f;
            else if (plan.Material == GroundField.GrassDry)
                density *= 0.45f;
            float streamDist = VisualKeyMap.StreamDistance(
                gx + 0.5f, gy + 0.5f);
            if (streamDist < 3f) density *= 1.35f;
            float roadDist = VisualKeyMap.RoadDistance(
                gx + 0.5f, gy + 0.5f);
            if (roadDist < 1.6f) density *= 0.45f;
            density = Mathf.Clamp(density, 0f, 0.9f);
            uint vh = GrassHash(gx, gy, 41);
            string tuftFile = "grass_tuft_hd";
            if (zoneId == "crater" || zoneId == "graves"
                || zoneId == "clearing")
                tuftFile = (vh & 3) == 0
                    ? "grass_tuft_short_hd" : "grass_tuft_dry_hd";
            else if ((vh & 0xf) == 3) tuftFile = "grass_tuft_flower_hd";
            else if ((vh & 3) == 0) tuftFile = "grass_tuft_tall_hd";
            else if ((vh & 3) == 1) tuftFile = "grass_tuft_short_hd";
            else if ((vh & 3) == 2) tuftFile = "grass_tuft_lush_hd";
            Sprite tuft = ProductionArt.GrassTuft(tuftFile);
            if (tuft == null) return;
            float baseScale = ProductionArt.HdPropScale(
                "prop_grass_tuft").x;
            uint h = GrassHash(gx, gy, 11);
            float roll = (h & 0xffff) / 65535f;
            if (roll > density) return;
            // Cluster A: main tuft, jittered inside the diamond.
            float jx = (((h >> 8) & 0xff) / 255f - 0.5f) * 0.8f;
            float jy = (((h >> 16) & 0xff) / 255f - 0.5f) * 0.55f;
            float scaleA = baseScale
                * (0.62f + ((h >> 24) & 0xff) / 255f * 0.76f);
            bool flipA = (h & 0x10000) != 0;
            Color tintA = GrassTuftTint(zoneId, h, false);
            Vec2 footA = IsoMath.GroundToRender(
                new Vec2(gx + 0.5f + jx, gy + 0.5f + jy), band);
            // Contact shade under the cluster (depth, sits in world).
            ground.AddSpriteScaled(tuft, footA, gx, gy,
                new Color(0.20f, 0.30f, 0.18f, 0.18f),
                sortingOrder, scaleA * 0.92f, flipA, -0.010f);
            ground.AddSpriteScaled(tuft, footA, gx, gy, tintA,
                sortingOrder, scaleA, flipA, 0f);
            // Cluster B: smaller offset tuft on ~half the clusters,
            // warm flower tint on a sparse subset.
            uint h2 = GrassHash(gx, gy, 29);
            // Cluster B follows moisture too (sparse in dry
            // patches instead of every other cluster).
            if ((h2 & 0xffff) / 65535f > moisture * moisture * 0.9f) return;
            float kx = (((h2 >> 8) & 0xff) / 255f - 0.5f) * 0.7f;
            float ky = (((h2 >> 16) & 0xff) / 255f - 0.5f) * 0.7f;
            float scaleB = baseScale
                * (0.40f + ((h2 >> 24) & 0xff) / 255f * 0.55f);
            bool warm = (h2 & 0x70000) == 0x30000;
            Vec2 footB = IsoMath.GroundToRender(
                new Vec2(gx + 0.5f + kx, gy + 0.5f + ky), band);
            Sprite tuftB = (h2 & 0x70000) == 0x30000
                ? ProductionArt.GrassTuft("grass_tuft_flower_hd")
                : ProductionArt.GrassTuft("grass_tuft_short_hd");
            ground.AddSpriteScaled(tuftB != null ? tuftB : tuft, footB, gx, gy,
                GrassTuftTint(zoneId, h2, warm), sortingOrder,
                scaleB, (h2 & 0x20000) != 0, 0f);
        }

        private static Color GrassTuftTint(string zoneId, uint h,
                                           bool warm)
        {
            float v = 1.02f + ((h >> 20) & 0x3f) / 63f * 0.34f;
            if (warm) return new Color(v * 1.08f, v * 1.02f, v * 0.72f);
            if (zoneId == "graves")
                return new Color(v * 0.88f, v * 0.98f, v * 0.82f);
            if (zoneId == "corruption_front")
                return new Color(v * 0.80f, v * 0.92f, v * 0.86f);
            bool cool = (h & 0x80000) != 0;
            return cool
                ? new Color(v * 0.82f, v * 0.98f, v * 0.86f)
                : new Color(v * 0.95f, v * 1.02f, v * 0.78f);
        }

        /// <summary>Zone ground tint (candidate signal colours, one
        /// meaning per hue: gold sanctuary, purple corruption, warm
        /// settlement, pale graves; colour never carries meaning alone -
        /// tile pattern and props back it up).</summary>
        private static Color ZoneTint(string zoneId)
        {
            switch (zoneId)
            {
                case "corruption_front": return new Color(0.88f, 0.80f, 0.98f);
                case "graves": return new Color(0.92f, 0.95f, 0.88f);
                case "briarford": return new Color(1.05f, 1.0f, 0.9f);
                case "millow": return new Color(1.02f, 1.03f, 0.88f);
                case "veywatch": return new Color(0.97f, 0.98f, 1.01f);
                case "sanctuary": return new Color(1.06f, 1.02f, 0.92f);
                case "aldenmere_approach": return new Color(0.99f, 0.98f, 1.0f);
                case "crater": return new Color(0.94f, 0.9f, 0.88f);
                default: return Color.white;
            }
        }

        /// <summary>Rolling-light ground tint (depth pass): smooth
        /// 7-tile patch noise gives broad light/shade undulation
        /// (warm crests, cool hollows) instead of per-tile hash
        /// speckle; tiny hash detail keeps tiles from banding.
        /// Raised bands read lighter. Deterministic in world
        /// coords, so seams agree.</summary>
        private static Color GroundTint(string zoneId, float gx,
                                        float gy, float band)
        {
            float n = VisualKeyMap.PatchNoise(gx, gy, 7f, 47);
            int hash = ((int)gx * 73856093) ^ ((int)gy * 19349663);
            float detail = 0.98f + ((hash & 0xff) / 255f) * 0.04f;
            float v = (0.84f + n * 0.18f) * detail // fix round: was 0.68+0.34n dark patch rectangles
                * (1f + band * 0.05f);
            Color tint = ZoneTint(zoneId);
            float warm = (n - 0.5f) * 0.08f;
            return new Color(v * tint.r * (1f + warm),
                             v * tint.g,
                             v * tint.b * (1f - warm));
        }


        // Sprite lookup caches: TileSpriteFor runs per ground tile
        // (~1024/cell) and tile lookup builds a string cache
        // key per call; caching by visual key removes that per-tile
        // allocation + dictionary work after the first cell. Null
        // (missing sheet) is cached too. Process-life, bounded by
        // the fixed visual-key set.
        private static readonly Dictionary<string, Sprite> TileSpriteCache =
            new Dictionary<string, Sprite>();
        private static readonly Dictionary<string, Sprite> PropSpriteCache =
            new Dictionary<string, Sprite>();

        private static Sprite TileSpriteFor(string key)
        {
            Sprite sprite;
            if (key != null && TileSpriteCache.TryGetValue(key, out sprite))
                return sprite;
            sprite = TileSpriteForUncached(key);
            if (key != null) TileSpriteCache[key] = sprite;
            return sprite;
        }

        private static Sprite PropSpriteFor(string key)
        {
            Sprite sprite;
            if (key != null && PropSpriteCache.TryGetValue(key, out sprite))
                return sprite;
            sprite = PropSpriteForUncached(key);
            if (key != null) PropSpriteCache[key] = sprite;
            return sprite;
        }

        private static Sprite TileSpriteForUncached(string key)
        {
            // Candidate environment tiles (native PPU48, scale 1 in merger).
            // No placeholder fallback for final keys (Neonyne scope).
            if (ProductionArt.IsProductionEnvironmentKey(key))
                return ProductionArt.Environment(key);
            // NO placeholder fallback (Neonyne final-only): unknown
            // tile key fails loudly upstream as magenta.
            return null;
        }

        private static void BuildTerraceHead(Terrace t, Transform parent,
                                             CellVisualBuildJob job,
                                             GroundSampler sampler)
        {
            int order = -900 + t.Band * 10;
            // Depth (not flat): extruded cliff faces on the two front
            // edges, darker than the top, left face lighter than right
            // (locked light above/front-left). Without these a terrace
            // is a floating diamond and height does not read.
            if (t.Band > 0)
            {
                // Warm rock strata, hard value split between faces
                // (front-left light): SE face in shade, NW face lit.
                // Fix2 slope faces: authored 512x384 pieces
                // per front-boundary cell (south edge = SE
                // face, west edge = SW face, corner piece at
                // the SW corner), sorted by base foot-Y at
                // the terrace cliff order; collision stays at
                // the upper tile edge (authored band data,
                // unchanged). Cliff-mesh fallback when pieces
                // are missing. Face drop art is 0.5u/band vs
                // HeightBandLift 0.85: candidate, walk-test
                // owed (fix2 report).
                // Q-2: corrupted front-edge cells are drawn by
                // BuildCorruptedCliffMesh below and skipped by
                // both the slope pieces and the legacy mesh
                // runs, so no cell ever gets two faces.
                if (!BuildSlopeFaces(t, parent, order - 2, job, sampler))
                    BuildLegacyCliffRuns(t, parent, order - 2, job, sampler);
                BuildCorruptedCliffMesh(t, parent, order - 2, job, sampler);
                // Base contact AO: dark ground strip where the cliff
                // meets the lower ground, so the terrace sits IN the
                // world instead of floating over it.
                Diamond(parent, "terrace_" + t.Id + "_base_ao_se",
                    new Rect2(t.Rect.X, t.Rect.Y - 0.55f,
                              t.Rect.W, 0.55f),
                    0f, new Color(0f, 0f, 0f, 0.32f), -998, job);
                Diamond(parent, "terrace_" + t.Id + "_base_ao_nw",
                    new Rect2(t.Rect.X - 0.55f, t.Rect.Y,
                              0.55f, t.Rect.H),
                    0f, new Color(0f, 0f, 0f, 0.24f), -998, job);
                // N/E back-edge trim (slice C): the back edges have
                // no cliff face (it faces away), so the lifted top
                // met the lower ground behind it with a bare seam.
                // A dark cliff-textured coping strip just inside
                // the north (MaxY) and east (MaxX) top edges reads
                // as edge stones and masks the seam, reusing the
                // existing cliff material - no new art, two nodes
                // per terrace, sorted above terrace tiles/grass
                // (order+1/+2) and far below actors/props/stairs.
                // Q-2: segmented when a back-edge cell is
                // corrupted (mesh coping lip there, legacy
                // Diamond runs elsewhere); whole-edge legacy
                // Diamonds unchanged when none is.
                BuildCopingTrim(t, parent, order + 3, job, sampler);
            }
            Diamond(parent, "terrace_" + t.Id, t.Rect, t.Band,
                    new Color(1.04f, 1.02f, 1.0f), order, job, true); // neutral terrace top (was blue 1.10)
        }

        /// <summary>Fix2 slope face placement. Returns false
        /// when no face piece art is landed (cliff-mesh
        /// fallback). Pivot bottom-centre; piece origin at
        /// the upper cell's diamond centre render minus 1u
        /// (512x384 canvas: diamond centre 256px above pivot).
        /// Variants rotate a/b/c, never same adjacent.</summary>
        private static bool BuildSlopeFaces(Terrace t,
            Transform parent, int sortingOrder,
            CellVisualBuildJob job, GroundSampler sampler)
        {
            if (ProductionArt.Piece256("cliff_face_se_a") == null
                && ProductionArt.Piece256("cliff_face_sw_a")
                    == null)
                return false;
            int x0 = Mathf.FloorToInt(t.Rect.X);
            int x1 = Mathf.CeilToInt(t.Rect.MaxX) - 1;
            int y0 = Mathf.FloorToInt(t.Rect.Y);
            int y1 = Mathf.CeilToInt(t.Rect.MaxY) - 1;
            for (int gx = x0; gx <= x1; gx++)
            {
                // Q-2: corrupted cells (incl. the SW corner
                // cell, whose corner sprite covers both faces)
                // belong to the cliff mesh, never the pieces.
                if (IsCorruptedCliffCell(sampler, gx, y0))
                    continue;
                string name = gx == x0
                    ? "cliff_corner_s"
                    : "cliff_face_se_"
                        + "abc"[((gx % 3) + 3) % 3];
                PlaceSlopePiece(parent, t, name, gx, y0,
                    sortingOrder, job);
            }
            for (int gy = y0 + 1; gy <= y1; gy++)
            {
                if (IsCorruptedCliffCell(sampler, x0, gy))
                    continue;
                string name = "cliff_face_sw_"
                    + "abc"[((gy % 3) + 3) % 3];
                PlaceSlopePiece(parent, t, name, x0, gy,
                    sortingOrder, job);
            }
            // Pieces art landed: legacy whole-edge mesh must
            // not also draw, even if every cell was skipped
            // as corrupted (mesh owns those cells).
            return true;
        }

        private static void PlaceSlopePiece(Transform parent,
            Terrace t, string name, int gx, int gy,
            int sortingOrder, CellVisualBuildJob job)
        {
            Sprite sprite = ProductionArt.Piece256(name);
            if (sprite == null) return;
            // Stack one face per band (0.5u drop each).
            for (int band = 0; band < t.Band; band++)
            {
                SpriteRenderer sr = CreateSpriteNode(parent,
                    "terrace_" + t.Id + "_" + name + "_" + gx
                    + "_" + gy + "_" + band, job);
                Vec2 centre = IsoMath.GroundToRender(
                    new Vec2(gx + 0.5f, gy + 0.5f), t.Band);
                sr.transform.position = new Vector3(
                    centre.X, centre.Y - 1f - band * 0.5f, 0f);
                sr.sprite = sprite;
                // Base foot-Y sorting at cliff order; talus/
                // coping/shadow overlays are placement pieces
                // in Pieces, not auto-placed (recorded).
                sr.sortingOrder = sortingOrder;
            }
        }


        // ---- Q-2 corrupted cliff-mesh fallback (candidate) ----
        // Vertical mesh face on the authored terrace edge,
        // replacing the FAIL-final skirt/trim flat decals for
        // corrupted cells. Geometry carrier only: vertices are
        // GroundToRender(edge endpoints, band / band-drop),
        // textured with the existing cliff strata material
        // (Sprites/Default, point filter, repeat) and vertex
        // colours. No collider, no HeightField/band change:
        // collision stays the authored terrace rect, so the
        // drawn edge == the blocking edge. Sorting is the
        // existing terrace cliff order (order-2: below top
        // tiles +1 / decals +2 / coping +3, above base AO
        // -998 and flat ground -1000); one merged mesh per
        // terrace = one extra draw call per corrupted terrace.
        // Value targets (maker prediction, QC measures):
        // strata texture mean lum ~64; shade tint below lands
        // the SE face ~lum 38, lit SW face ~lum 48, under the
        // corrupted top (~52) and far above the Q-0 tile
        // black-hole (~24-26). Violet-grey, low saturation:
        // corruption reads by value + strata, not a purple
        // fringe. Rollback: GroundField.UseCliffMeshForCorrupted.
        private static readonly Color CorruptedCliffShade =
            new Color(0.62f, 0.55f, 0.66f);
        private static readonly Color CorruptedCliffLit =
            new Color(0.78f, 0.70f, 0.84f);
        private static readonly Color CorruptedCoping =
            new Color(0.55f, 0.48f, 0.62f);

        /// <summary>Corrupted cliff-mesh segments built by the
        /// most recent terrace heads (accumulates; QC trigger
        /// evidence that edge cells really resolved corrupted).
        /// Reset with ResetGroundStats.</summary>
        public static int LastCorruptedCliffSegmentCount
        { get; private set; }

        private static bool IsCorruptedCliffCell(
            GroundSampler sampler, int gx, int gy)
        {
            return GroundField.UseCliffMeshForCorrupted
                && sampler != null
                && sampler.Material(gx, gy)
                    == GroundField.Corrupted;
        }

        // Legacy CliffFace for non-corrupted runs only (slope
        // pieces missing). Run endpoints clamp to the authored
        // rect so fractional terraces keep exact edges.
        private static void BuildLegacyCliffRuns(Terrace t,
            Transform parent, int sortingOrder,
            CellVisualBuildJob job, GroundSampler sampler)
        {
            int x0 = Mathf.FloorToInt(t.Rect.X);
            int x1 = Mathf.CeilToInt(t.Rect.MaxX) - 1;
            int y0 = Mathf.FloorToInt(t.Rect.Y);
            int y1 = Mathf.CeilToInt(t.Rect.MaxY) - 1;
            int run = -1;
            for (int gx = x0; gx <= x1 + 1; gx++)
            {
                bool on = gx <= x1
                    && !IsCorruptedCliffCell(sampler, gx, y0);
                if (on && run < 0) run = gx;
                if (!on && run >= 0)
                {
                    CliffFace(parent,
                        "terrace_" + t.Id + "_cliff_sw_se_" + run,
                        new Vec2(Mathf.Max(run, t.Rect.X), t.Rect.Y),
                        new Vec2(Mathf.Min(gx, t.Rect.MaxX), t.Rect.Y),
                        t.Band, new Color(0.58f, 0.50f, 0.48f),
                        sortingOrder, -1f, job);
                    run = -1;
                }
            }
            run = -1;
            for (int gy = y0; gy <= y1 + 1; gy++)
            {
                bool on = gy <= y1
                    && !IsCorruptedCliffCell(sampler, x0, gy);
                if (on && run < 0) run = gy;
                if (!on && run >= 0)
                {
                    CliffFace(parent,
                        "terrace_" + t.Id + "_cliff_sw_nw_" + run,
                        new Vec2(t.Rect.X, Mathf.Min(gy, t.Rect.MaxY)),
                        new Vec2(t.Rect.X, Mathf.Max(run, t.Rect.Y)),
                        t.Band, new Color(0.95f, 0.86f, 0.76f),
                        sortingOrder, -1f, job);
                    run = -1;
                }
            }
        }

        private static void BuildCorruptedCliffMesh(Terrace t,
            Transform parent, int sortingOrder,
            CellVisualBuildJob job, GroundSampler sampler)
        {
            if (!GroundField.UseCliffMeshForCorrupted
                || sampler == null) return;
            int x0 = Mathf.FloorToInt(t.Rect.X);
            int x1 = Mathf.CeilToInt(t.Rect.MaxX) - 1;
            int y0 = Mathf.FloorToInt(t.Rect.Y);
            int y1 = Mathf.CeilToInt(t.Rect.MaxY) - 1;
            var verts = new List<Vector3>();
            var uvs = new List<Vector2>();
            var colours = new List<Color>();
            var tris = new List<int>();
            int segments = 0;
            // South edge (renders as the SE face, in shade).
            // u accumulates along the edge so strata repeat
            // continuously across cells, never per-cell reset.
            float u = 0f;
            for (int gx = x0; gx <= x1; gx++)
            {
                float ax = Mathf.Max(gx, t.Rect.X);
                float bx = Mathf.Min(gx + 1, t.Rect.MaxX);
                if (IsCorruptedCliffCell(sampler, gx, y0))
                {
                    int drop = t.Band - sampler.Band(gx, y0 - 1);
                    if (drop > 0 && bx > ax)
                    {
                        AddCliffSegment(verts, uvs, colours, tris,
                            new Vec2(ax, t.Rect.Y),
                            new Vec2(bx, t.Rect.Y),
                            t.Band, drop, CorruptedCliffShade, u);
                        segments++;
                    }
                }
                u += (bx - ax) * 0.5f;
            }
            // West edge (renders as the SW face, lit). The SW
            // corner cell contributes both faces; the two
            // quads share the exact corner vertex, no gap.
            u = 0f;
            for (int gy = y0; gy <= y1; gy++)
            {
                float ay = Mathf.Max(gy, t.Rect.Y);
                float by = Mathf.Min(gy + 1, t.Rect.MaxY);
                if (IsCorruptedCliffCell(sampler, x0, gy))
                {
                    int drop = t.Band - sampler.Band(x0 - 1, gy);
                    if (drop > 0 && by > ay)
                    {
                        AddCliffSegment(verts, uvs, colours, tris,
                            new Vec2(t.Rect.X, by),
                            new Vec2(t.Rect.X, ay),
                            t.Band, drop, CorruptedCliffLit, u);
                        segments++;
                    }
                }
                u += (by - ay) * 0.5f;
            }
            if (segments == 0) return;
            LastCorruptedCliffSegmentCount += segments;
            Debug.Log("[Q2-CLIFFMESH] terrace " + t.Id + ": "
                + segments + " corrupted face segments");
            EmitCliffMesh(parent,
                "terrace_" + t.Id + "_cliffmesh_corrupted",
                verts, uvs, colours, tris, sortingOrder, job);
        }

        // One vertical face quad: top edge at band, bottom at
        // band-drop, bottom vertex colour darkened x0.52
        // (same gradient as the legacy CliffMesh). UV: u in
        // half-edge-units (strata repeat every 2 ground
        // units), v = drop * 0.8, matching CliffMesh exactly
        // so mesh and legacy faces share texel scale.
        private static void AddCliffSegment(
            List<Vector3> verts, List<Vector2> uvs,
            List<Color> colours, List<int> tris,
            Vec2 a, Vec2 b, int band, int drop, Color colour,
            float u0)
        {
            Vec2 topA = IsoMath.GroundToRender(a, band);
            Vec2 topB = IsoMath.GroundToRender(b, band);
            Vec2 botA = IsoMath.GroundToRender(a, band - drop);
            Vec2 botB = IsoMath.GroundToRender(b, band - drop);
            float edgeLen = Mathf.Sqrt(
                (b.X - a.X) * (b.X - a.X)
                + (b.Y - a.Y) * (b.Y - a.Y));
            float u1 = u0 + edgeLen * 0.5f;
            float v = Mathf.Max(0.25f, drop * 0.8f);
            int baseIndex = verts.Count;
            verts.Add(new Vector3(botA.X, botA.Y, 0f));
            verts.Add(new Vector3(botB.X, botB.Y, 0f));
            verts.Add(new Vector3(topB.X, topB.Y, 0f));
            verts.Add(new Vector3(topA.X, topA.Y, 0f));
            uvs.Add(new Vector2(u0, 0f));
            uvs.Add(new Vector2(u1, 0f));
            uvs.Add(new Vector2(u1, v));
            uvs.Add(new Vector2(u0, v));
            colours.Add(colour * 0.52f);
            colours.Add(colour * 0.52f);
            colours.Add(colour);
            colours.Add(colour);
            tris.Add(baseIndex); tris.Add(baseIndex + 1);
            tris.Add(baseIndex + 2); tris.Add(baseIndex);
            tris.Add(baseIndex + 2); tris.Add(baseIndex + 3);
        }

        private static void EmitCliffMesh(Transform parent,
            string name, List<Vector3> verts, List<Vector2> uvs,
            List<Color> colours, List<int> tris,
            int sortingOrder, CellVisualBuildJob job)
        {
            var mesh = new Mesh { name = name };
            mesh.SetVertices(verts);
            mesh.SetUVs(0, uvs);
            mesh.SetColors(colours);
            mesh.SetTriangles(tris, 0);
            mesh.RecalculateBounds();
            MeshFilter filter;
            MeshRenderer renderer = CreateMeshNode(
                parent, name, job, out filter);
            filter.sharedMesh = mesh;
            if (job != null) job.TrackOwnedMesh(mesh);
            if (Application.isPlaying)
                renderer.gameObject
                    .AddComponent<MergedGroundMeshOwner>()
                    .Mesh = mesh;
            renderer.sharedMaterial = CliffMaterial;
            renderer.sortingOrder = sortingOrder;
            renderer.shadowCastingMode =
                UnityEngine.Rendering.ShadowCastingMode.Off;
            renderer.receiveShadows = false;
        }

        // Back-edge (N/E) coping: no vertical face is visible,
        // so the trim replacement is a thin sheared lip strip
        // inside the top edge (same 0.28u footprint and order
        // as the legacy Diamond trim), vertex-coloured
        // corrupted coping on the cliff material instead of
        // the FAIL-final flat trim decal.
        private static void BuildCopingTrim(Terrace t,
            Transform parent, int sortingOrder,
            CellVisualBuildJob job, GroundSampler sampler)
        {
            int x0 = Mathf.FloorToInt(t.Rect.X);
            int x1 = Mathf.CeilToInt(t.Rect.MaxX) - 1;
            int y0 = Mathf.FloorToInt(t.Rect.Y);
            int y1 = Mathf.CeilToInt(t.Rect.MaxY) - 1;
            bool anyCorrupted = false;
            for (int gx = x0; gx <= x1 && !anyCorrupted; gx++)
                anyCorrupted = IsCorruptedCliffCell(sampler, gx, y1)
                    && sampler.Band(gx, y1 + 1) < t.Band;
            for (int gy = y0; gy <= y1 && !anyCorrupted; gy++)
                anyCorrupted = IsCorruptedCliffCell(sampler, x1, gy)
                    && sampler.Band(x1 + 1, gy) < t.Band;
            if (!anyCorrupted)
            {
                Diamond(parent, "terrace_" + t.Id + "_trim_n",
                    new Rect2(t.Rect.X, t.Rect.MaxY - 0.28f,
                              t.Rect.W, 0.28f),
                    t.Band, new Color(0.42f, 0.38f, 0.36f),
                    sortingOrder, job, true);
                Diamond(parent, "terrace_" + t.Id + "_trim_e",
                    new Rect2(t.Rect.MaxX - 0.28f, t.Rect.Y,
                              0.28f, t.Rect.H),
                    t.Band, new Color(0.36f, 0.33f, 0.32f),
                    sortingOrder, job, true);
                return;
            }
            var verts = new List<Vector3>();
            var uvs = new List<Vector2>();
            var colours = new List<Color>();
            var tris = new List<int>();
            int run = -1;
            for (int gx = x0; gx <= x1 + 1; gx++)
            {
                bool corrupted = gx <= x1
                    && IsCorruptedCliffCell(sampler, gx, y1)
                    && sampler.Band(gx, y1 + 1) < t.Band;
                if (corrupted)
                    AddCopingQuad(verts, uvs, colours, tris,
                        new Rect2(Mathf.Max(gx, t.Rect.X),
                            t.Rect.MaxY - 0.28f,
                            Mathf.Min(gx + 1, t.Rect.MaxX)
                                - Mathf.Max(gx, t.Rect.X), 0.28f),
                        t.Band);
                bool legacy = gx <= x1 && !corrupted;
                if (legacy && run < 0) run = gx;
                if (!legacy && run >= 0)
                {
                    float ax = Mathf.Max(run, t.Rect.X);
                    Diamond(parent,
                        "terrace_" + t.Id + "_trim_n_" + run,
                        new Rect2(ax, t.Rect.MaxY - 0.28f,
                            Mathf.Min(gx, t.Rect.MaxX) - ax, 0.28f),
                        t.Band, new Color(0.42f, 0.38f, 0.36f),
                        sortingOrder, job, true);
                    run = -1;
                }
            }
            run = -1;
            for (int gy = y0; gy <= y1 + 1; gy++)
            {
                bool corrupted = gy <= y1
                    && IsCorruptedCliffCell(sampler, x1, gy)
                    && sampler.Band(x1 + 1, gy) < t.Band;
                if (corrupted)
                    AddCopingQuad(verts, uvs, colours, tris,
                        new Rect2(t.Rect.MaxX - 0.28f,
                            Mathf.Max(gy, t.Rect.Y), 0.28f,
                            Mathf.Min(gy + 1, t.Rect.MaxY)
                                - Mathf.Max(gy, t.Rect.Y)),
                        t.Band);
                bool legacy = gy <= y1 && !corrupted;
                if (legacy && run < 0) run = gy;
                if (!legacy && run >= 0)
                {
                    float ay = Mathf.Max(run, t.Rect.Y);
                    Diamond(parent,
                        "terrace_" + t.Id + "_trim_e_" + run,
                        new Rect2(t.Rect.MaxX - 0.28f, ay, 0.28f,
                            Mathf.Min(gy, t.Rect.MaxY) - ay),
                        t.Band, new Color(0.36f, 0.33f, 0.32f),
                        sortingOrder, job, true);
                    run = -1;
                }
            }
            if (verts.Count > 0)
                EmitCliffMesh(parent,
                    "terrace_" + t.Id + "_coping_corrupted",
                    verts, uvs, colours, tris, sortingOrder, job);
        }

        private static void AddCopingQuad(
            List<Vector3> verts, List<Vector2> uvs,
            List<Color> colours, List<int> tris,
            Rect2 rect, int band)
        {
            if (rect.W <= 0f || rect.H <= 0f) return;
            Vec2 sw = IsoMath.GroundToRender(
                new Vec2(rect.X, rect.Y), band);
            Vec2 se = IsoMath.GroundToRender(
                new Vec2(rect.MaxX, rect.Y), band);
            Vec2 ne = IsoMath.GroundToRender(
                new Vec2(rect.MaxX, rect.MaxY), band);
            Vec2 nw = IsoMath.GroundToRender(
                new Vec2(rect.X, rect.MaxY), band);
            int baseIndex = verts.Count;
            verts.Add(new Vector3(sw.X, sw.Y, 0f));
            verts.Add(new Vector3(se.X, se.Y, 0f));
            verts.Add(new Vector3(ne.X, ne.Y, 0f));
            verts.Add(new Vector3(nw.X, nw.Y, 0f));
            float u = Mathf.Max(rect.W, rect.H) * 0.5f;
            uvs.Add(new Vector2(0f, 0f));
            uvs.Add(new Vector2(u, 0f));
            uvs.Add(new Vector2(u, 0.28f));
            uvs.Add(new Vector2(0f, 0.28f));
            for (int i = 0; i < 4; i++)
                colours.Add(CorruptedCoping);
            tris.Add(baseIndex); tris.Add(baseIndex + 1);
            tris.Add(baseIndex + 2); tris.Add(baseIndex);
            tris.Add(baseIndex + 2); tris.Add(baseIndex + 3);
        }

        private static void BuildTerraceTileColumns(Terrace t, GroundMerger ground,
                                                    GroundSampler sampler,
                                                    float gxMin, float gxMax)
        {
            int order = -900 + t.Band * 10;
            // Candidate zone tiles on the terrace top at band height
            // (cliff faces above keep the height readable). Same
            // material-field resolution as flat ground, so terrace
            // edges get transition/skirt/trim hooks; sorting
            // unchanged (tiles order+1, decals/tufts order+2, below
            // the order+3 coping trim in BuildTerraceHead).
            for (float gx = gxMin; gx < gxMax; gx += 1f)
            for (float gy = t.Rect.Y; gy < t.Rect.MaxY; gy += 1f)
            {
                int cx = Mathf.FloorToInt(gx);
                int cy = Mathf.FloorToInt(gy);
                string zoneId = sampler.ZoneId(cx, cy);
                var plan = sampler.Plan(cx, cy);
                bool flipX, flipY;
                Sprite sprite = GroundSpriteFor(plan,
                    out flipX, out flipY);
                if (sprite == null) continue;
                Vec2 centre = IsoMath.GroundToRender(
                    new Vec2(gx + 0.5f, gy + 0.5f), t.Band);
                Color tint = GroundTint(zoneId, gx, gy, t.Band);
                if (plan.Material == GroundField.Grass
                    || plan.Material == GroundField.Field)
                    tint = CalmGrassTint(tint);
                ground.AddSprite(sprite, centre, gx, gy, tint,
                    order + 1, flipX, flipY);
                AddGroundDecals(ground, plan, centre, gx, gy, tint,
                    order + 2);
                AddGrassLayers(ground, plan, zoneId, gx, gy,
                    t.Band, order + 2);
            }
        }

        private static void BuildStairStep(Stair s, Transform parent,
                                           CellVisualBuildJob job, int i)
        {
            int steps = 5;
            {
                float t0 = i / (float)steps;
                float t1 = (i + 1) / (float)steps;
                Rect2 slice = s.AlongX
                    ? new Rect2(s.Rect.X + s.Rect.W * t0, s.Rect.Y, s.Rect.W * (t1 - t0), s.Rect.H)
                    : new Rect2(s.Rect.X, s.Rect.Y + s.Rect.H * t0, s.Rect.W, s.Rect.H * (t1 - t0));
                float height = s.FromBand + (s.ToBand - s.FromBand) * t0;
                int order = IsoMath.SortingOrder(slice.Center, height) - 400;
                float v = 0.85f + 0.06f * i;
                Diamond(parent, "stair_" + s.Id, slice, height,
                        new Color(v, v, v + 0.05f), order, job, true);
                // Riser: dark vertical face under the tread's front
                // edge so steps read as steps, not a ramp decal.
                float rise = Mathf.Abs(s.ToBand - s.FromBand) / steps;
                if (rise > 0.01f)
                {
                    Vec2 a = new Vec2(slice.X, slice.Y);
                    Vec2 b = s.AlongX
                        ? new Vec2(slice.X, slice.MaxY)
                        : new Vec2(slice.MaxX, slice.Y);
                    CliffFace(parent, "stair_" + s.Id + "_riser_" + i,
                        a, b, height, new Color(0.62f, 0.59f, 0.54f), // neutral riser (was blue-grey)
                        order - 1, rise, job);
                }
            }
        }

        private static void BuildProp(PropDef prop, Transform parent,
                                      IList<ZoneDef> zones,
                                      CellVisualBuildJob job)
        {
            Vec2 centre = prop.Footprint.Center;
            // Sort by footprint CENTRE (the sprite card's foot point),
            // not the front (min x+y) corner: front-corner sorting
            // gave the prop the largest order of any nearby actor, so
            // Elyra standing against a house/shrine/stall front face
            // drew BEHIND it until ~half the footprint width away
            // (level walk-test 2026-12-26: every tall kind failed the
            // SE/SW face probe). Centre sorting: actor against either
            // front face (SE/SW) draws in front, against either back
            // face (NE/NW) behind - the foot-Y rule at the card anchor.
            int order = IsoMath.SortingOrder(centre, prop.Band);

            if (prop.Kind == "pool")
            {
                // True-footprint diamond (drawn == blocking
                // footprint read). Clean stream/millrace/marsh
                // watercourses must not render the purple
                // corruption diamond/sprite under the clean-stream
                // overlay (one water system per course): they get a
                // deep-teal footprint diamond only, no corruption
                // sprite node. Corruption pools keep the purple
                // diamond + HD pool sprite. Missing final = loud
                // error, no candidate pool.
                if (IsCleanWaterPool(prop))
                {
                    // Ground overhaul (2026-12-27): the
                    // GroundField material field paints clean
                    // water + banks; the teal footprint diamond
                    // double-painted over it. No node.
                    return;
                }
                // Fix round 2: flat lavender wash diamonds
                // deleted. One textured quad over the exact
                // footprint (ground-rect UV decal, perimeter
                // crust dashes on the hazard edge = drawn ==
                // footprint read), HD core shrunk x0.78 and
                // darkened so the decal rim reads around it.
                bool cleansed = PoolCleansedCheck != null
                    && PoolCleansedCheck(prop.Id);
                char variant = cleansed ? 'c'
                    : ((prop.Id.GetHashCode() & 1) == 0
                        ? 'a' : 'b');
                Texture2D decal =
                    ProductionArt.PoolDecalTexture(variant);
                if (decal == null)
                {
                    // Dark fallback, never old 0.42/0.26 wash.
                    Diamond(parent, prop.Id, prop.Footprint,
                        prop.Band,
                        new Color(0.16f, 0.12f, 0.24f, 0.30f),
                        order - 300, job);
                }
                else
                {
                    MeshFilter filter;
                    MeshRenderer renderer = CreateMeshNode(
                        parent, prop.Id + "_decal", job,
                        out filter);
                    Vec2 centreRender = IsoMath.GroundToRender(
                        centre, prop.Band);
                    renderer.transform.position = new Vector3(
                        centreRender.X, centreRender.Y, 0f);
                    Rect2 fp = prop.Footprint;
                    Vec2[] corners =
                    {
                        new Vec2(fp.X, fp.Y),
                        new Vec2(fp.MaxX, fp.Y),
                        new Vec2(fp.MaxX, fp.MaxY),
                        new Vec2(fp.X, fp.MaxY),
                    };
                    var verts = new Vector3[4];
                    for (int i = 0; i < 4; i++)
                    {
                        Vec2 r = IsoMath.GroundToRender(
                            corners[i], prop.Band);
                        verts[i] = new Vector3(
                            r.X - centreRender.X,
                            r.Y - centreRender.Y, 0f);
                    }
                    var mesh = new Mesh
                    {
                        name = prop.Id + "_pool_decal",
                        vertices = verts,
                        uv = new[]
                        {
                            new Vector2(0f, 0f),
                            new Vector2(1f, 0f),
                            new Vector2(1f, 1f),
                            new Vector2(0f, 1f),
                        },
                        colors = new[]
                        {
                            Color.white, Color.white,
                            Color.white, Color.white,
                        },
                        triangles = new[] { 0, 1, 2, 0, 2, 3 },
                    };
                    mesh.RecalculateBounds();
                    filter.sharedMesh = mesh;
                    if (job != null) job.TrackOwnedMesh(mesh);
                    if (Application.isPlaying)
                        renderer.gameObject
                            .AddComponent<MergedGroundMeshOwner>()
                            .Mesh = mesh;
                    renderer.sharedMaterial =
                        GroundMaterial(decal);
                    renderer.sortingOrder = order - 300;
                    renderer.shadowCastingMode =
                        UnityEngine.Rendering.ShadowCastingMode.Off;
                    renderer.receiveShadows = false;
                }
                if (cleansed) return; // scar only, no HD core
                Sprite pool = ProductionArt.HdProp("prop_corruption_pool");
                if (pool == null)
                    Debug.LogError("[CANDIDATE] prop_corruption_pool missing");
                else
                {
                    SpriteRenderer poolSr = CreateSpriteNode(
                        parent, prop.Id + "_final", job);
                    Vec2 pc = IsoMath.GroundToRender(centre, prop.Band);
                    poolSr.transform.position = new Vector3(pc.X, pc.Y, 0f);
                    float poolScale = prop.Footprint.W
                        / (383f / 128f
                           * (ProductionArt.HdPropWorldHeight(
                               "prop_corruption_pool")
                              / (376f / 128f))) * 0.78f;
                    poolSr.transform.localScale =
                        new Vector3(poolScale, poolScale, 1f);
                    poolSr.sprite = pool;
                    poolSr.color =
                        new Color(0.78f, 0.76f, 0.84f, 1f);
                    poolSr.sortingOrder = order - 299;
                }
                return;
            }

            // Directional cast shadow: footprint stretched away from
            // the locked front-left light (toward back-right on the
            // ground), length scales with prop height. Then the darker
            // contact shadow at the foot print. Two shadows = volume.
            float castLen = Mathf.Clamp(prop.HeightUnits * 0.35f, 0.15f, 1.2f);
            var castRect = new Rect2(
                prop.Footprint.X + castLen * 0.6f,
                prop.Footprint.Y + castLen * 0.6f,
                prop.Footprint.W + castLen * 0.5f,
                prop.Footprint.H + castLen * 0.5f);
            // Fix round: neutral warm shadows (was blue-purple
            // 0.05,0.04,0.10 / 0.03,0.02,0.08 - the purple-grey
            // AO rectangles in review captures). Purple is
            // corruption only; shadow is value, not hue.
            Diamond(parent, prop.Id + "_cast_shadow", castRect, prop.Band,
                    new Color(0.04f, 0.035f, 0.03f, 0.20f), order - 2, job);
            var contactRect = new Rect2(
                prop.Footprint.X + prop.Footprint.W * 0.03f,
                prop.Footprint.Y + prop.Footprint.H * 0.03f,
                prop.Footprint.W * 0.94f,
                prop.Footprint.H * 0.94f);
            Diamond(parent, prop.Id + "_shadow", contactRect, prop.Band,
                    new Color(0.035f, 0.03f, 0.026f, 0.36f),
                    order - 1, job);

            // Candidate sprite by zone/kind/id (VisualKeyMap);
            // missing/unknown = loud magenta below, never grey volume.
            string zoneId = VisualKeyMap.ZoneIdAt(zones, centre);
            string key = VisualKeyMap.PropKeyFor(prop, zoneId);
            // Wear variants by deterministic id hash (stable across
            // cell reloads): HD torn banner / broken column candidates
            // (navy_banner_torn_hd / marble_column_broken_hd) replace
            // the old disabled PPU48 variants, ~1 in 3 instances.
            // Landmark integrity is authored, never hash-random
            // (ground-terrain-design): authored HeightUnits >= 5
            // (towers/spires/pylons) are excluded from the broken
            // variant; ordinary columns keep the variation.
            key = WearVariantKey(key, prop);
            Sprite candidate = PropSpriteFor(key);

            // Long walls/fences repeat their segment sprite along the
            // footprint's long axis, each segment foot-Y sorted at its
            // own ground point, so a 128u region edge or a village fence
            // reads as a built boundary with depth, not one stretched
            // card. Footprint/collision are authored and unchanged.
            if (candidate != null && prop.Kind == "wall")
            {
                // MODULAR WALLS (2026-12-26): straight modules repeat
                // along the footprint axis; corner modules are added
                // at perpendicular junctions in BeginCellVisuals.
                // Native sprite axes differ per family (measured from
                // alpha slope): marble_wall_hd runs along ground Y
                // (face slopes down-right) and its _ne mirror along
                // ground X; wood_fence_hd runs along ground X and
                // its _ne mirror along ground Y. Using one mapping
                // for both made marble runs zigzag with gaps.
                bool alongY = prop.Footprint.H > prop.Footprint.W;
                bool marble = key == "prop_wall_marble";
                string segKey = marble
                    ? (alongY ? key : key + "_ne")
                    : (alongY ? key + "_ne" : key);
                Sprite wallSprite = PropSpriteFor(segKey);
                if (wallSprite == null)
                {
                    Debug.LogError("[CANDIDATE] wall segment missing: "
                        + segKey);
                    return;
                }
                // Authored height authority: marble wall 1.6/2.2/
                // 3.5u and fence 1.1 garden / 1.8 palisade render
                // at their authored height (uniform segment scale,
                // so the diagonal keeps tiling; taller runs simply
                // use fewer, larger modules).
                float segScale = ProductionArt
                    .HdPropScaleForAuthoredHeight(segKey,
                        prop.HeightUnits).x;
                // Module step <= ~half the rendered module width so
                // neighbouring modules overlap along their own axis
                // and the run reads as one connected wall/fence.
                float step = Mathf.Max(0.5f,
                    wallSprite.rect.width / 128f * segScale * 0.56f);
                BuildWallSegments(prop, parent, segKey, job,
                    segScale, step);
                return;
            }

            SpriteRenderer sr = CreateSpriteNode(
                parent, prop.Id + "_hd", job);
            GameObject go = sr.gameObject;
            Vec2 footRender = IsoMath.GroundToRender(centre, prop.Band);
            go.transform.position = new Vector3(footRender.X, footRender.Y, 0f);
            sr.sortingOrder = order;

            if (candidate != null)
            {
                sr.sprite = candidate;
                sr.color = key == "prop_column"
                    || key == "prop_column_broken"
                    || key == "prop_grave" || key == "prop_gate_marble"
                    || key == "prop_wall_marble"
                    || key == "prop_wall_marble_ne"
                    ? new Color(0.90f, 0.88f, 0.84f) : Color.white;
                // SCALE AUTHORITY: Candidate env/shrine sprites are authored
                // at world size PPU48 -> scale 1. PropScale is retired
                // for final keys (kept only for out-of-scope character
                // cast/boss/marker). Shrine variants keep
                // ShrineScale so smaller authored shrines (3.0-3.5u)
                // match their footprint heights.
                if (key == "prop_sanctuary_shrine")
                {
                    go.transform.localScale =
                        ProductionArt.SanctuaryShrine() != null
                            ? ProductionArt.ShrineScale(prop.HeightUnits)
                            : Vector3.one;
                    if (Application.isPlaying
                        && go.GetComponent<ShrineStateView>() == null)
                        go.AddComponent<ShrineStateView>();
                }
                else if (key == "prop_tree")
                {
                    // Ancient tree HD (430x512 @ PPU128): scale to
                    // authored HeightUnits like the shrine.
                    go.transform.localScale =
                        ProductionArt.AncientTree() != null
                            ? ProductionArt.TreeScale(prop.HeightUnits)
                            : Vector3.one;
                }
                else if (ProductionArt.IsHdPropKey(key))
                {
                    // Ch1 HD PASS props @ PPU128: declared base
                    // height per kind, overridden per instance by
                    // authored HeightUnits for column/wall/fence/
                    // gate/grave/rubble/crystal (ProductionArt
                    // height authority; Elyra 1.5u). Foot pivot,
                    // footprint anchor and foot-Y sorting unchanged.
                    go.transform.localScale = ProductionArt
                        .HdPropScaleForAuthoredHeight(key,
                            prop.HeightUnits);
                }
                else if (ProductionArt.IsCharacterKey(key))
                {
                    go.transform.localScale =
                        ProductionArt.CharacterScale(key);
                    if (key == "boss_remnant") BossRenderer = sr;
                    else if (Application.isPlaying)
                    {
                        var idle = go.AddComponent<CastIdleView>();
                        idle.CharacterKey = key;
                    }
                }
                else if (ProductionArt.IsProductionEnvironmentKey(key))
                    go.transform.localScale = Vector3.one;
                else
                    go.transform.localScale = Vector3.one;
            }
            else if (ProductionArt.IsProductionEnvironmentKey(key)
                     || ProductionArt.IsHdPropKey(key)
                     || ProductionArt.IsCharacterKey(key)
                     || key == "prop_sanctuary_shrine")
            {
                // Candidate-only: missing candidate prop fails loudly (magenta
                // marker), never grey/placeholder volume.
                Debug.LogError("[CANDIDATE] prop missing: " + key
                    + " (" + prop.Id + ")");
                sr.sprite = WhiteQuadSprite;
                sr.color = new Color(1f, 0f, 1f);
                go.transform.localScale = new Vector3(0.5f, 1f, 1f);
            }
            else
            {
                // NO grey-volume/placeholder fallback: unknown kind
                // fails loudly (magenta) so it can never ship silently.
                Debug.LogError("[CANDIDATE] prop kind has no HD sprite: "
                    + prop.Kind + " (" + prop.Id + ", key=" + key + ")");
                sr.sprite = WhiteQuadSprite;
                sr.color = new Color(1f, 0f, 1f);
                go.transform.localScale = new Vector3(0.5f, 1f, 1f);
            }
        }


        /// <summary>Deterministic wear variant for a prop key:
        /// ~1 in 3 banners torn / ordinary columns broken by id
        /// hash (stable across cell reloads). Authored landmarks
        /// (HeightUnits >= 5: towers/spires/pylons) never hash-
        /// break; their integrity is authored data.</summary>
        public static string WearVariantKey(string key, PropDef prop)
        {
            if (prop == null || prop.Id == null) return key;
            int idHash = 0;
            for (int i = 0; i < prop.Id.Length; i++)
                idHash = idHash * 31 + prop.Id[i];
            if ((idHash & 0x7fffffff) % 3 != 0) return key;
            if (key == "prop_banner") return "prop_banner_torn";
            if (key == "prop_column" && prop.HeightUnits < 5f)
                return "prop_column_broken";
            return key;
        }

        /// <summary>Slice C self-tests (scale authority + clutter/
        /// collision + clean water): empty = pass. Unity-facing
        /// (ProductionArt scales), so compile-checked by
        /// Tools/run_self_tests.sh phase 1 and runnable from the
        /// editor/headless harness, not the pure Mono suites.</summary>
        public static List<string> ScaleAuthoritySelfTests()
        {
            var failures = new List<string>();
            Action<string, float, float> height = (key, authored, want) =>
            {
                float got = ProductionArt.HdPropRenderedHeight(key, authored);
                if (Mathf.Abs(got - want) > 0.001f)
                    failures.Add(key + " authored " + authored
                        + " renders " + got + ", want " + want);
            };
            height("prop_column", 2.6f, 2.6f);
            height("prop_column", 6f, 6f);
            height("prop_column", 6.5f, 6.5f);
            height("prop_column", 7f, 7f);
            height("prop_column", 8f, 7f); // spire cap
            height("prop_column_broken", 3f, 2.2f);
            height("prop_wall_marble", 1.6f, 1.6f);
            height("prop_wall_marble_ne_v3", 2.2f, 2.2f);
            height("prop_wall_marble", 3.5f, 3.5f);
            height("prop_fence_wood", 1.1f, 1.1f);
            height("prop_fence_wood_ne", 1.8f, 1.8f);
            height("prop_fence_post", 1.8f, 1.8f);
            height("prop_gate_marble", 2.6f, 2.6f);
            height("prop_gate_marble", 3f, 3f);
            height("prop_grave", 0.8f, 0.8f);
            height("prop_rubble", 0.9f, 0.9f);
            height("prop_crystal_corruption", 2.6f, 2.6f);
            height("prop_house_veywatch", 3.2f, 4.3f); // declared kept
            height("prop_bush", 1.15f, 1.15f); // declared kept
            // Scale Y actually reaches the rendered height; wall
            // segments stay uniform, column width is sqrt-damped.
            Vector3 wall = ProductionArt.HdPropScaleForAuthoredHeight(
                "prop_wall_marble", 3.5f);
            if (Mathf.Abs(wall.x - wall.y) > 0.0001f)
                failures.Add("wall segment scale not uniform");
            Vector3 spire = ProductionArt.HdPropScaleForAuthoredHeight(
                "prop_column", 8f);
            Vector3 pillar = ProductionArt.HdPropScaleForAuthoredHeight(
                "prop_column", 3f);
            if (spire.y <= pillar.y * 2f || spire.x >= spire.y)
                failures.Add("spire scale not taller/narrower: " + spire);
            // Collision reduction rules.
            Func<string, string, bool> blocks = (id, kind) =>
            {
                Rect2 fp;
                return TryCollisionFootprint(new PropDef(id,
                    new Rect2(0f, 0f, 0.9f, 0.6f), 0, true, false,
                    1.15f, kind), out fp);
            };
            if (blocks("bush_millow_crop_a", "bush"))
                failures.Add("crop bush still blocks");
            if (blocks("bush_briar_garden_a", "bush"))
                failures.Add("garden bush still blocks");
            if (blocks("bush_briar_meadow", "bush"))
                failures.Add("meadow bush still blocks");
            if (!blocks("bush_banner_hedge_a", "bush"))
                failures.Add("hedge bush no longer blocks");
            if (!blocks("bush_spine_reclaim", "bush"))
                failures.Add("non-decorative bush no longer blocks");
            Rect2 graveFp;
            if (!TryCollisionFootprint(new PropDef("grave_a",
                    new Rect2(0f, 0f, 0.6f, 1f), 0, true, false,
                    0.8f, "grave"), out graveFp)
                || Mathf.Abs(graveFp.W - 0.3f) > 0.001f
                || Mathf.Abs(graveFp.H - 0.3f) > 0.001f
                || Mathf.Abs(graveFp.Center.X - 0.3f) > 0.001f
                || Mathf.Abs(graveFp.Center.Y - 0.5f) > 0.001f)
                failures.Add("grave footbox not 0.3 centre: " + graveFp.W);
            if (!blocks("signpost_ford", "signpost"))
                failures.Add("signpost no longer blocks");
            // Clean water split.
            Func<string, bool> clean = id => IsCleanWaterPool(
                new PropDef(id, new Rect2(), 0, true, false, 0.05f, "pool"));
            if (!clean("pool_briar_stream_a") || !clean("pool_millrace_a")
                || !clean("pool_briar_marsh"))
                failures.Add("clean watercourse not recognised");
            if (clean("pool_corruption_a") || clean("crater_pool_a"))
                failures.Add("corruption pool read as clean water");
            // Landmarks never hash-break, whatever the id.
            for (int i = 0; i < 64; i++)
            {
                var tower = new PropDef("column_tower_" + i,
                    new Rect2(), 0, true, true, 6.5f, "column");
                if (WearVariantKey("prop_column", tower)
                        == "prop_column_broken")
                    failures.Add("landmark column hash-broke: " + tower.Id);
            }
            return failures;
        }

        /// <summary>Wall/fence segment repetition along the long axis.
        /// Segments overlap ~half a sprite width so the boundary is
        /// continuous; each sorts by its own foot point (front segments
        /// draw in front), matching the foot-Y rule for tall props.</summary>
        // Wall/fence variation (2026-12-26): 5 segment variants per
        // family/orientation (base + _v2.._v5 in ProductionArt).
        // Weighted so the original ivy motif is not the most common;
        // deterministic per prop+segment (stable across cell
        // reloads), never the same variant twice in a row.
        private static readonly int[] WallVariantWeights =
            { 2, 3, 2, 3, 2 };

        private static int WallVariantIndex(PropDef prop, int i,
                                            Vec2 ground, int prev,
                                            int prev2)
        {
            uint hash = 2166136261u;
            for (int c = 0; c < prop.Id.Length; c++)
                hash = (hash ^ prop.Id[c]) * 16777619u;
            hash ^= (uint)(i * 2654435761u);
            hash ^= (uint)(Mathf.RoundToInt(ground.X * 2f) * 73856093);
            hash ^= (uint)(Mathf.RoundToInt(ground.Y * 2f) * 19349663);
            hash *= 16777619u;
            int total = 0;
            for (int v = 0; v < WallVariantWeights.Length; v++)
                total += WallVariantWeights[v];
            int roll = (int)(hash % (uint)total);
            int idx = 0;
            while (roll >= WallVariantWeights[idx])
                roll -= WallVariantWeights[idx++];
            if (idx == prev) idx = (idx + 1) % 5;
            if (idx == prev2) idx = (idx + 2) % 5;
            if (idx == prev) idx = (idx + 1) % 5;
            return idx;
        }

        private static void BuildWallSegments(PropDef prop, Transform parent,
                                              string segKey,
                                              CellVisualBuildJob job,
                                              float scale, float step)
        {
            bool alongX = prop.Footprint.W >= prop.Footprint.H;
            float length = alongX ? prop.Footprint.W : prop.Footprint.H;
            // Endpoint-anchored modules: first/last module centres
            // sit half a step inside the authored ends so the run
            // covers the full footprint and meets corner modules /
            // perpendicular runs instead of stopping short.
            int count = length <= step
                ? 1
                : Mathf.CeilToInt((length - step) / step) + 1;
            int prevVariant = -1, prev2Variant = -1;
            for (int i = 0; i < count; i++)
            {
                float along = count == 1
                    ? length * 0.5f
                    : step * 0.5f
                      + (length - step) * i / (count - 1);
                Vec2 ground = alongX
                    ? new Vec2(prop.Footprint.X + along,
                               prop.Footprint.Center.Y)
                    : new Vec2(prop.Footprint.Center.X,
                               prop.Footprint.Y + along);
                int variant = WallVariantIndex(prop, i, ground,
                    prevVariant, prev2Variant);
                prev2Variant = prevVariant;
                prevVariant = variant;
                string variantKey = variant == 0
                    ? segKey : segKey + "_v" + (variant + 1);
                Sprite sprite = PropSpriteFor(variantKey);
                if (sprite == null)
                {
                    Debug.LogError("[CANDIDATE] wall variant missing: "
                        + variantKey);
                    continue;
                }
                SpriteRenderer sr = CreateSpriteNode(
                    parent, prop.Id + "_hd_seg" + i, job);
                Vec2 foot = IsoMath.GroundToRender(ground, prop.Band);
                sr.transform.position = new Vector3(foot.X, foot.Y, 0f);
                // Slight per-segment height jitter (foot pivot keeps
                // the base planted) so the top line is not a stamp.
                int hHash = (int)(ground.X * 83492791f)
                    ^ (int)(ground.Y * 2971215073f) ^ (i * 31);
                float heightJitter = 0.97f
                    + ((hHash & 0xff) / 255f) * 0.045f;
                sr.transform.localScale = new Vector3(
                    scale, scale * heightJitter, 1f);
                sr.sprite = sprite;
                // Near-uniform tint: strong per-segment value jumps
                // made one run read as disconnected chunks. Face
                // shading is per-orientation only (locked light).
                int segHash = (int)(ground.X * 73856093f)
                    ^ (int)(ground.Y * 19349663f);
                float segV = (0.94f + ((segHash & 0xff) / 255f) * 0.06f)
                    * (alongX ? 1f : 0.88f);
                float warm = 0.99f
                    + (((segHash >> 8) & 0xff) / 255f) * 0.02f;
                sr.color = new Color(segV * warm, segV * 0.985f,
                    segV * 0.95f / warm);
                // Segment centre, same centre-sort rule as BuildProp:
                // actor against the segment's front face draws in
                // front of it, behind the back face draws behind.
                sr.sortingOrder = IsoMath.SortingOrder(ground, prop.Band);
            }
        }

        private struct WallJunction
        {
            public Vec2 Ground;
            public int Band;
            public bool Fence;
            public float HeightUnits; // taller of the two runs
        }

        /// <summary>Perpendicular same-family wall junctions in this
        /// cell (run end within 0.75u of a perpendicular run).
        /// Deduplicated by rounded ground point + family.</summary>
        private static List<WallJunction> WallJunctions(LevelDef level)
        {
            var result = new List<WallJunction>();
            var seen = new HashSet<string>();
            for (int i = 0; i < level.Props.Count; i++)
            {
                PropDef a = level.Props[i];
                if (a.Kind != "wall") continue;
                bool aAlongX = a.Footprint.W >= a.Footprint.H;
                bool aFence = a.Id.IndexOf("fence",
                    StringComparison.Ordinal) >= 0;
                Vec2[] ends = aAlongX
                    ? new[]
                    {
                        new Vec2(a.Footprint.X, a.Footprint.Center.Y),
                        new Vec2(a.Footprint.MaxX, a.Footprint.Center.Y)
                    }
                    : new[]
                    {
                        new Vec2(a.Footprint.Center.X, a.Footprint.Y),
                        new Vec2(a.Footprint.Center.X, a.Footprint.MaxY)
                    };
                for (int e = 0; e < ends.Length; e++)
                for (int j = 0; j < level.Props.Count; j++)
                {
                    if (j == i) continue;
                    PropDef b = level.Props[j];
                    if (b.Kind != "wall" || b.Band != a.Band) continue;
                    bool bAlongX = b.Footprint.W >= b.Footprint.H;
                    if (bAlongX == aAlongX) continue;
                    bool bFence = b.Id.IndexOf("fence",
                        StringComparison.Ordinal) >= 0;
                    if (bFence != aFence) continue;
                    if (!b.Footprint.Expanded(0.75f, 0.75f)
                            .Contains(ends[e]))
                        continue;
                    string key = (aFence ? "f" : "m")
                        + Mathf.RoundToInt(ends[e].X * 2f) + ":"
                        + Mathf.RoundToInt(ends[e].Y * 2f) + ":"
                        + a.Band;
                    if (!seen.Add(key)) continue;
                    result.Add(new WallJunction
                    {
                        Ground = ends[e], Band = a.Band, Fence = aFence,
                        HeightUnits = Mathf.Max(a.HeightUnits,
                                                b.HeightUnits)
                    });
                }
            }
            return result;
        }

        private static void BuildWallJunction(WallJunction junction,
                                              Transform parent,
                                              CellVisualBuildJob job)
        {
            Sprite sprite;
            float scale;
            string name;
            if (junction.Fence)
            {
                // Junction post follows the runs' authored height
                // (1.1 garden vs 1.8 palisade), like the segments.
                sprite = ProductionArt.HdProp("prop_fence_post");
                scale = ProductionArt.HdPropScaleForAuthoredHeight(
                    "prop_fence_post", junction.HeightUnits).x;
                name = "fence_junction_post";
            }
            else
            {
                // Existing HD terrace corner, scaled from its 2.0u
                // declared height to the runs' authored marble
                // wall height (1.6/2.2/3.5), like the segments.
                sprite = ArtSweepArt.Sprite("terrace_wall_corner_hd");
                scale = ArtSweepArt.Scale("terrace_wall_corner_hd").x
                    * (ProductionArt.HdPropRenderedHeight(
                           "prop_wall_marble", junction.HeightUnits)
                       / 2.0f);
                name = "wall_junction_corner";
            }
            if (sprite == null)
            {
                Debug.LogError("[CANDIDATE] wall junction module missing");
                return;
            }
            SpriteRenderer sr = CreateSpriteNode(parent, name, job);
            Vec2 foot = IsoMath.GroundToRender(
                junction.Ground, junction.Band);
            sr.transform.position = new Vector3(foot.X, foot.Y, 0f);
            sr.transform.localScale = new Vector3(scale, scale, 1f);
            sr.sprite = sprite;
            sr.sortingOrder = IsoMath.SortingOrder(
                junction.Ground, junction.Band) + 1;
        }



        private static Sprite PropSpriteForUncached(string key)
        {
            // HD candidate props first; no placeholder fallback.
            // Character keys resolve to HD cast/boss candidates.
            // Living trees use the ancient tree HD sprite (dead
            // trees keep prop_tree_dead); no placeholder fallback.
            if (key == "prop_tree")
                return ProductionArt.AncientTree();
            // Ch1 HD PASS props shadow their PPU48 env sprites
            // (retained as replaced set); FAIL assets never enter
            // the HD table, so they keep existing sprites.
            if (ProductionArt.IsHdPropKey(key))
                return ProductionArt.HdProp(key);
            if (key == "prop_sanctuary_shrine")
                return ProductionArt.SanctuaryShrine();
            if (ProductionArt.IsCharacterKey(key))
                return ProductionArt.Character(key, 0);
            if (ProductionArt.IsProductionEnvironmentKey(key))
                return ProductionArt.Environment(key);
            // NO placeholder fallback (Neonyne final-only).
            return null;
        }



        // Cliff/riser meshes are cached by exact geometry+colour
        // (bounded): previously every face created a new Mesh that
        // Destroy(root) on cell unload never freed, so each cell
        // rebuild leaked its cliff meshes. Authored faces repeat
        // identically on every rebuild, so the cache hits; overflow
        // past the cap creates an owned mesh destroyed with the
        // cell (job tracking + owner component backstop).
        private const int MaxCachedMeshes = 512;
        private static readonly Dictionary<CliffKey, Mesh> CliffMeshes =
            new Dictionary<CliffKey, Mesh>();
        public static int CachedCliffMeshCount { get { return CliffMeshes.Count; } }
        public static int CachedDiamondMeshCount { get { return DiamondMeshes.Count; } }

        private struct CliffKey : IEquatable<CliffKey>
        {
            private readonly int _ax, _ay, _bx, _by, _band, _drop, _colour;
            public CliffKey(Vec2 a, Vec2 b, float band, float drop, Color colour)
            {
                _ax = Mathf.RoundToInt(a.X * 1000f);
                _ay = Mathf.RoundToInt(a.Y * 1000f);
                _bx = Mathf.RoundToInt(b.X * 1000f);
                _by = Mathf.RoundToInt(b.Y * 1000f);
                _band = Mathf.RoundToInt(band * 1000f);
                _drop = Mathf.RoundToInt(drop * 1000f);
                Color32 c = colour;
                _colour = (c.r << 24) | (c.g << 16) | (c.b << 8) | c.a;
            }
            public bool Equals(CliffKey o)
            {
                return _ax == o._ax && _ay == o._ay && _bx == o._bx
                    && _by == o._by && _band == o._band && _drop == o._drop
                    && _colour == o._colour;
            }
            public override bool Equals(object obj)
            {
                return obj is CliffKey && Equals((CliffKey)obj);
            }
            public override int GetHashCode()
            {
                unchecked
                {
                    int h = _ax;
                    h = h * 397 ^ _ay; h = h * 397 ^ _bx;
                    h = h * 397 ^ _by; h = h * 397 ^ _band;
                    h = h * 397 ^ _drop; h = h * 397 ^ _colour;
                    return h;
                }
            }
        }

        private static Mesh CliffMesh(Vec2 a, Vec2 b, float band, float drop,
                                      Color colour, string name,
                                      CellVisualBuildJob job, out bool cached)
        {
            var key = new CliffKey(a, b, band, drop, colour);
            Mesh mesh;
            if (CliffMeshes.TryGetValue(key, out mesh))
            {
                cached = true;
                return mesh;
            }
            cached = false;
            Vec2 topA = IsoMath.GroundToRender(a, band);
            Vec2 topB = IsoMath.GroundToRender(b, band);
            Vec2 botA = IsoMath.GroundToRender(a, band - drop);
            Vec2 botB = IsoMath.GroundToRender(b, band - drop);
            mesh = new Mesh { name = name };
            mesh.vertices = new[]
            {
                new Vector3(botA.X, botA.Y, 0f),
                new Vector3(botB.X, botB.Y, 0f),
                new Vector3(topB.X, topB.Y, 0f),
                new Vector3(topA.X, topA.Y, 0f),
            };
            mesh.colors = new[] { colour * 0.52f, colour * 0.52f, colour, colour };
            float edgeLen = Mathf.Sqrt((b.X - a.X) * (b.X - a.X)
                + (b.Y - a.Y) * (b.Y - a.Y));
            float u = Mathf.Max(0.25f, edgeLen * 0.5f);
            float v = Mathf.Max(0.25f, drop * 0.8f);
            mesh.uv = new[]
            {
                new Vector2(0f, 0f), new Vector2(u, 0f),
                new Vector2(u, v), new Vector2(0f, v),
            };
            mesh.triangles = new[] { 0, 1, 2, 0, 2, 3 };
            mesh.RecalculateBounds();
            if (CliffMeshes.Count < MaxCachedMeshes)
            {
                CliffMeshes[key] = mesh;
                cached = true;
            }
            else if (job != null) job.TrackOwnedMesh(mesh);
            return mesh;
        }

        /// <summary>Vertical cliff/riser face: quad from ground edge
        /// a-b at height band down by dropBands (default: to ground).
        /// Render-space quad, vertex-coloured, sorted with its terrace.
        /// Mesh is shared from the bounded cliff cache (leak fix).</summary>
        private static void CliffFace(Transform parent, string name,
            Vec2 a, Vec2 b, float band, Color colour, int sortingOrder,
            float dropBands, CellVisualBuildJob job)
        {
            float drop = dropBands < 0f ? band : dropBands;
            MeshFilter filter;
            MeshRenderer renderer = CreateMeshNode(parent, name, job, out filter);
            bool cached;
            Mesh mesh = CliffMesh(a, b, band, drop, colour, name, job, out cached);
            filter.sharedMesh = mesh;
            if (Application.isPlaying && !cached)
                renderer.gameObject.AddComponent<MergedGroundMeshOwner>().Mesh = mesh;
            renderer.sharedMaterial = CliffMaterial;
            renderer.sortingOrder = sortingOrder;
            renderer.shadowCastingMode =
                UnityEngine.Rendering.ShadowCastingMode.Off;
            renderer.receiveShadows = false;
        }

        private static Material _cliffMaterial;
        private static Material CliffMaterial
        {
            get
            {
                if (_cliffMaterial == null)
                {
                    _cliffMaterial = new Material(
                        Shader.Find("Sprites/Default"));
                    _cliffMaterial.mainTexture =
                        ProductionArt.CliffTexture();
                }
                return _cliffMaterial;
            }
        }

        // Shared flat-colour material + per-size mesh cache for diamonds.
        // Vertex colours carry the grey value; one material for all tiles
        // keeps the greybox to a handful of draw setups.
        private static Material _diamondMaterial;
        private static readonly Dictionary<long, Mesh> DiamondMeshes =
            new Dictionary<long, Mesh>();

        private static Material DiamondMaterial
        {
            get
            {
                if (_diamondMaterial == null)
                {
                    Shader shader = Shader.Find("Sprites/Default");
                    _diamondMaterial = new Material(shader);
                    _diamondMaterial.color = Color.white;
                }
                return _diamondMaterial;
            }
        }

        /// <summary>
        /// Exact isometric footprint of a ground rect: a sheared quad whose
        /// vertices are the rect corners (SW, SE, NE, NW) mapped through
        /// IsoMath.GroundToRender. A square rect renders as the canonical
        /// 2:1 diamond; a long wall footprint renders as the true slanted
        /// parallelogram, so what blocks is what you see. Meshes are cached
        /// by rect size (vertices relative to the rect centre).
        /// </summary>
        private static void Diamond(Transform parent, string name, Rect2 groundRect,
                                    float height, Color colour, int sortingOrder,
                                    CellVisualBuildJob job,
                                    bool textured = false)
        {
            MeshFilter filter;
            MeshRenderer renderer = CreateMeshNode(parent, name, job, out filter);
            Vec2 centre = IsoMath.GroundToRender(groundRect.Center, height);
            renderer.transform.position = new Vector3(centre.X, centre.Y, 0f);

            bool cached;
            Mesh mesh = DiamondMesh(groundRect.W, groundRect.H, colour, out cached);
            filter.sharedMesh = mesh;
            if (!cached)
            {
                if (job != null) job.TrackOwnedMesh(mesh);
                if (Application.isPlaying)
                    renderer.gameObject.AddComponent<MergedGroundMeshOwner>().Mesh = mesh;
            }
            renderer.sharedMaterial = textured ? CliffMaterial : DiamondMaterial;
            renderer.sortingOrder = sortingOrder;
            renderer.shadowCastingMode = UnityEngine.Rendering.ShadowCastingMode.Off;
            renderer.receiveShadows = false;
        }


        // ---- Ground merge (renderer budget) ----
        // One combined mesh per (sheet texture, sorting order, 32x32
        // world chunk). Tile quads keep exact sprite size/UV/vertex tint,
        // so the merged ground renders identically to per-tile sprites;
        // only the renderer count changes (1024 -> <=2 per cell).
        private sealed class GroundMerger
        {
            private const int ChunkTiles = 32; // = streaming cell size

            private sealed class Group
            {
                public Texture Texture; // null = grey fallback diamonds
                public int SortingOrder;
                public int ChunkX, ChunkY;
                public readonly List<Vector3> Vertices = new List<Vector3>();
                public readonly List<Vector2> Uvs = new List<Vector2>();
                public readonly List<Color> Colours = new List<Color>();
                public readonly List<int> Triangles = new List<int>();
            }

            // Struct group key: the old string key allocated once
            // per ground tile (~1024 allocations per cell build).
            private struct GroupKey : IEquatable<GroupKey>
            {
                public int TextureId;
                public int SortingOrder;
                public int ChunkX, ChunkY;
                public bool Equals(GroupKey o)
                {
                    return TextureId == o.TextureId
                        && SortingOrder == o.SortingOrder
                        && ChunkX == o.ChunkX && ChunkY == o.ChunkY;
                }
                public override bool Equals(object obj)
                {
                    return obj is GroupKey && Equals((GroupKey)obj);
                }
                public override int GetHashCode()
                {
                    unchecked
                    {
                        int h = TextureId;
                        h = h * 397 ^ SortingOrder;
                        h = h * 397 ^ ChunkX;
                        h = h * 397 ^ ChunkY;
                        return h;
                    }
                }
            }

            private readonly Transform _parent;
            private readonly Dictionary<GroupKey, Group> _groups =
                new Dictionary<GroupKey, Group>();
            private GroupKey _lastKey;
            private Group _lastGroup;

            public GroundMerger(Transform parent) { _parent = parent; }

            private Group GroupFor(Texture texture, int sortingOrder,
                                   float gx, float gy)
            {
                var key = new GroupKey
                {
                    TextureId = texture == null ? 0 : texture.GetInstanceID(),
                    SortingOrder = sortingOrder,
                    ChunkX = Mathf.FloorToInt(gx / ChunkTiles),
                    ChunkY = Mathf.FloorToInt(gy / ChunkTiles),
                };
                // Consecutive tiles usually share a group (same
                // sheet/sorting/chunk down a column).
                if (_lastGroup != null && key.Equals(_lastKey))
                    return _lastGroup;
                Group g;
                if (!_groups.TryGetValue(key, out g))
                {
                    g = new Group
                    {
                        Texture = texture, SortingOrder = sortingOrder,
                        ChunkX = key.ChunkX, ChunkY = key.ChunkY
                    };
                    _groups[key] = g;
                }
                _lastKey = key;
                _lastGroup = g;
                return g;
            }

            /// <summary>Sprite tile quad centred at render centre, exact
            /// sprite bounds (centre pivot) and sheet UVs. Flip flags
            /// mirror UVs for canonical transition pieces
            /// (TerrainTransition flip reduction); directional pieces
            /// and bases are never flipped.</summary>
            public void AddSprite(Sprite sprite, Vec2 centre,
                                  float gx, float gy, Color colour,
                                  int sortingOrder,
                                  bool flipX = false, bool flipY = false)
            {
                Group g = GroupFor(sprite.texture, sortingOrder, gx, gy);
                float hw = sprite.bounds.size.x * 0.5f;
                float hh = sprite.bounds.size.y * 0.5f;
                Rect r = sprite.textureRect;
                float tw = sprite.texture.width, th = sprite.texture.height;
                float u0 = r.x / tw, u1 = (r.x + r.width) / tw;
                float v0 = r.y / th, v1 = (r.y + r.height) / th;
                if (flipX) { float t = u0; u0 = u1; u1 = t; }
                if (flipY) { float t = v0; v0 = v1; v1 = t; }
                int b = g.Vertices.Count;
                g.Vertices.Add(new Vector3(centre.X - hw, centre.Y - hh, 0f));
                g.Vertices.Add(new Vector3(centre.X + hw, centre.Y - hh, 0f));
                g.Vertices.Add(new Vector3(centre.X + hw, centre.Y + hh, 0f));
                g.Vertices.Add(new Vector3(centre.X - hw, centre.Y + hh, 0f));
                g.Uvs.Add(new Vector2(u0, v0));
                g.Uvs.Add(new Vector2(u1, v0));
                g.Uvs.Add(new Vector2(u1, v1));
                g.Uvs.Add(new Vector2(u0, v1));
                for (int i = 0; i < 4; i++) g.Colours.Add(colour);
                g.Triangles.Add(b); g.Triangles.Add(b + 1); g.Triangles.Add(b + 2);
                g.Triangles.Add(b); g.Triangles.Add(b + 2); g.Triangles.Add(b + 3);
            }

            /// <summary>Upright detail sprite (grass tuft) with its
            /// foot at render-space foot, scaled/flipped, merged.
            /// yOffset drops the contact-shade copy slightly.</summary>
            public void AddSpriteScaled(Sprite sprite, Vec2 foot,
                float gx, float gy, Color colour, int sortingOrder,
                float scale, bool flip, float yOffset)
            {
                Group g = GroupFor(sprite.texture, sortingOrder, gx, gy);
                float hw = sprite.bounds.size.x * 0.5f * scale;
                float hh = sprite.bounds.size.y * scale;
                Rect r = sprite.textureRect;
                float tw = sprite.texture.width, th = sprite.texture.height;
                float u0 = r.x / tw, u1 = (r.x + r.width) / tw;
                float v0 = r.y / th, v1 = (r.y + r.height) / th;
                if (flip) { float t = u0; u0 = u1; u1 = t; }
                float y0 = foot.Y + yOffset;
                int b = g.Vertices.Count;
                g.Vertices.Add(new Vector3(foot.X - hw, y0, 0f));
                g.Vertices.Add(new Vector3(foot.X + hw, y0, 0f));
                g.Vertices.Add(new Vector3(foot.X + hw, y0 + hh, 0f));
                g.Vertices.Add(new Vector3(foot.X - hw, y0 + hh, 0f));
                g.Uvs.Add(new Vector2(u0, v0));
                g.Uvs.Add(new Vector2(u1, v0));
                g.Uvs.Add(new Vector2(u1, v1));
                g.Uvs.Add(new Vector2(u0, v1));
                for (int i = 0; i < 4; i++) g.Colours.Add(colour);
                g.Triangles.Add(b); g.Triangles.Add(b + 1); g.Triangles.Add(b + 2);
                g.Triangles.Add(b); g.Triangles.Add(b + 2); g.Triangles.Add(b + 3);
            }

            /// <summary>Grey fallback tile: exact iso diamond footprint,
            /// vertex-coloured, untextured (sheet missing).</summary>
            public void AddDiamond(Rect2 rect, float height, Color colour,
                                   int sortingOrder)
            {
                Group g = GroupFor(null, sortingOrder, rect.X, rect.Y);
                Vec2[] corners =
                {
                    IsoMath.GroundToRender(new Vec2(rect.X, rect.Y), height),
                    IsoMath.GroundToRender(new Vec2(rect.MaxX, rect.Y), height),
                    IsoMath.GroundToRender(new Vec2(rect.MaxX, rect.MaxY), height),
                    IsoMath.GroundToRender(new Vec2(rect.X, rect.MaxY), height),
                };
                int b = g.Vertices.Count;
                for (int i = 0; i < 4; i++)
                {
                    g.Vertices.Add(new Vector3(corners[i].X, corners[i].Y, 0f));
                    g.Uvs.Add(Vector2.zero);
                    g.Colours.Add(colour);
                }
                g.Triangles.Add(b); g.Triangles.Add(b + 1); g.Triangles.Add(b + 2);
                g.Triangles.Add(b); g.Triangles.Add(b + 2); g.Triangles.Add(b + 3);
            }

            public void Flush()
            {
                int groups = 0, quads = 0;
                foreach (KeyValuePair<GroupKey, Group> pair in _groups)
                {
                    if (pair.Value.Vertices.Count > 0)
                    {
                        groups++;
                        quads += pair.Value.Vertices.Count / 4;
                    }
                }
                LastGroundGroupCount += groups;
                LastGroundQuadCount += quads;
                // Renderer-budget guardrail: one group = one ground
                // MeshRenderer/draw. Legacy + current 256 bases
                // measure ~16 groups per 32x32 cell; unpacked
                // transition art would measure hundreds. Warn (not
                // fail) so the integrator packs the GroundAtlas.
                if (groups > 64)
                    Debug.LogWarning("[GROUND] merged ground groups "
                        + groups + " for " + quads + " quads in one "
                        + "cell build - pack Production256/GroundAtlas "
                        + "(GroundField contract) before landing more "
                        + "256 ground art");
                foreach (KeyValuePair<GroupKey, Group> pair in _groups)
                {
                    Group g = pair.Value;
                    if (g.Vertices.Count == 0) continue;
                    var go = new GameObject("ground_merged_chunk_"
                        + g.ChunkX + "_" + g.ChunkY + "_sort" + g.SortingOrder
                        + (g.Texture == null ? "_grey" : "_" + g.Texture.name));
                    go.transform.SetParent(_parent, false);
                    var mesh = new Mesh { name = go.name };
                    if (g.Vertices.Count > 65535)
                        mesh.indexFormat =
                            UnityEngine.Rendering.IndexFormat.UInt32;
                    mesh.SetVertices(g.Vertices);
                    mesh.SetUVs(0, g.Uvs);
                    mesh.SetColors(g.Colours);
                    mesh.SetTriangles(g.Triangles, 0);
                    mesh.RecalculateBounds();
                    go.AddComponent<MeshFilter>().sharedMesh = mesh;
                    var renderer = go.AddComponent<MeshRenderer>();
                    renderer.sharedMaterial = g.Texture == null
                        ? DiamondMaterial : GroundMaterial(g.Texture);
                    renderer.sortingOrder = g.SortingOrder;
                    renderer.shadowCastingMode =
                        UnityEngine.Rendering.ShadowCastingMode.Off;
                    renderer.receiveShadows = false;
                    // Runtime mesh ownership: cell unload Destroy(root)
                    // must free the mesh (not an asset). Edit-mode scene
                    // baking keeps the mesh for the saved scene instead.
                    if (Application.isPlaying)
                        go.AddComponent<MergedGroundMeshOwner>().Mesh = mesh;
                }
                _groups.Clear();
                _lastGroup = null;
            }
        }

        private static readonly Dictionary<Texture, Material> GroundMaterials =
            new Dictionary<Texture, Material>();

        private static Material GroundMaterial(Texture texture)
        {
            Material m;
            if (GroundMaterials.TryGetValue(texture, out m)) return m;
            m = new Material(Shader.Find("Sprites/Default"))
            {
                mainTexture = texture, color = Color.white
            };
            GroundMaterials[texture] = m;
            return m;
        }

        private static Mesh DiamondMesh(float w, float h, Color colour, out bool cached)
        {
            // Colour is baked into vertices, so it is part of the cache key.
            Color32 c32 = colour;
            long key = ((long)Mathf.RoundToInt(w * 1000f) << 48)
                     | ((long)Mathf.RoundToInt(h * 1000f) << 32)
                     | (long)c32.r << 24 | (long)c32.g << 16
                     | (long)c32.b << 8 | c32.a;
            Mesh mesh;
            if (DiamondMeshes.TryGetValue(key, out mesh))
            {
                cached = true;
                return mesh;
            }
            cached = false;

            // Corners relative to centre, through the one iso transform.
            Vec2 c = IsoMath.GroundToRender(new Vec2(w * 0.5f, h * 0.5f), 0f);
            Vec2[] corners =
            {
                IsoMath.GroundToRender(new Vec2(0f, 0f), 0f), // SW (front)
                IsoMath.GroundToRender(new Vec2(w, 0f), 0f),  // SE
                IsoMath.GroundToRender(new Vec2(w, h), 0f),   // NE (back)
                IsoMath.GroundToRender(new Vec2(0f, h), 0f),  // NW
            };
            var vertices = new Vector3[4];
            var colours = new Color[4];
            for (int i = 0; i < 4; i++)
            {
                vertices[i] = new Vector3(corners[i].X - c.X, corners[i].Y - c.Y, 0f);
                colours[i] = colour;
            }
            mesh = new Mesh { name = "iso_diamond_" + w + "x" + h };
            mesh.vertices = vertices;
            mesh.colors = colours;
            mesh.uv = new[]
            {
                new Vector2(0f, 0f), new Vector2(w * 0.5f, 0f),
                new Vector2(w * 0.5f, h * 0.5f), new Vector2(0f, h * 0.5f),
            };
            mesh.triangles = new[] { 0, 1, 2, 0, 2, 3 };
            mesh.RecalculateBounds();
            // Bounded cache (was unbounded, colour in the key):
            // overflow meshes are owned by the cell job / node and
            // destroyed on unload instead of accumulating forever.
            if (DiamondMeshes.Count < MaxCachedMeshes)
            {
                DiamondMeshes[key] = mesh;
                cached = true;
            }
            return mesh;
        }
    }

    /// <summary>Owns a runtime merged-ground mesh; frees it when the
    /// streaming cell root is destroyed (meshes are not assets).</summary>
    public sealed class MergedGroundMeshOwner : MonoBehaviour
    {
        public Mesh Mesh;
        private void OnDestroy()
        {
            if (Mesh != null) Destroy(Mesh);
        }
    }
}
