using System;
using Eclipsia.Core.Terrain;

namespace Eclipsia.Data
{
    /// <summary>
    /// Ground rendering overhaul (code ticket, 2026-12-27): the
    /// material-field layer between VisualKeyMap.TileKeyFor (authored
    /// zone/road/stream recipes -> legacy tile key) and the merged
    /// ground renderer in GreyboxLevelBuilder.
    ///
    /// AUDIT (why ground read checkerboard / flat / legacy):
    ///  * TileKeyFor returns one of 19 legacy keys; transitions were
    ///    three NON-directional fringe keys (grass_dirt/road/
    ///    corruption_edge) chosen by noise band, never by neighbour
    ///    material, so edges/corners could not autotile.
    ///    TerrainTransition (47-blob resolver) existed but no
    ///    renderer called it.
    ///  * The builder added "_b" variants by per-cell hash
    ///    ((hash &amp; 3) == 0): singleton speckle, the checkerboard
    ///    alternation the patch-noise grass variants had removed.
    ///  * ProductionArt.Environment only served HD 128 PPU tiles
    ///    (Resources/Production/tile_hd_*). The 256 PPU env set in
    ///    Resources/Production/Tiles/TIL_Env256* was only placed as
    ///    shelf/water overlays (EnvVfx256), never as the ground
    ///    field; the 54-tile P0 batch is not in Resources at all.
    ///  * Ground was already merged (one mesh per texture x sorting
    ///    x 32x32 chunk, no per-tile GameObjects) - kept as-is.
    ///
    /// This class is pure (no UnityEngine): legacy key + road class
    /// -> material, neighbour materials -> transition piece (via
    /// TerrainTransition), deterministic weighted variants, and the
    /// exact 256 PPU resource names the art integrator must supply.
    /// The builder tries, per cell, in order: directional transition
    /// 256, canonical transition 256 + flip, base 256 variant, base
    /// 256 variant a, legacy HD tile. Missing 256 art therefore
    /// degrades to today's legacy ground, never magenta, never a
    /// hole. Sorting is untouched (ground -1000, overlay/tufts
    /// -999, terrace order+1/+2).
    ///
    /// ART CONTRACT (integrator): drop PNGs (512x256 px, 256 PPU,
    /// centre pivot, hard alpha, diamond mask) at
    ///   Assets/Resources/Production256/Ground/&lt;name&gt;.png
    /// Names (all lowercase, variant suffix _a dominant .. _d rare;
    /// transitions/overlays/skirts only _a/_b):
    ///   ground_&lt;material&gt;_&lt;a|b|c|d&gt;
    ///     material: grass grass_dry dirt packed cobble marble
    ///       marble_cracked ash cleansed corrupted silt mud rock
    ///       scree field graves water_deep water_shallow marsh_pool
    ///       ford_gravel road_regional road_local road_desire
    ///       road_service
    ///   trans_&lt;centre&gt;_&lt;foreign&gt;_&lt;kind&gt;_&lt;dirs&gt;_&lt;a|b&gt;
    ///     kind: edge convex concave opposite peninsula island
    ///       (island has no dirs segment)
    ///     dirs: FOREIGN neighbour directions in GROUND coords
    ///       (x east, y north), concatenated in N,E,S,W order for
    ///       cardinals (edge/convex/opposite/peninsula), NE,SE,SW,NW
    ///       order for concave diagonals. E.g. dirt east of a grass
    ///       cell = trans_grass_dirt_edge_e_a; dirt north+east =
    ///       trans_grass_dirt_convex_ne_a (dirs "n"+"e"); dirt only
    ///       at the NE diagonal = trans_grass_dirt_concave_ne_a.
    ///       Render-edge reminder: neighbour E shares the NE render
    ///       edge, N shares NW, S shares SE, W shares SW.
    ///     Only the canonical flip-reduced piece per pair is
    ///     strictly required (20 per ordered pair, see
    ///     TerrainTransition); directional files win when present.
    ///   decal_foam_edge_&lt;dirs&gt;_&lt;a|b&gt;        (transparent)
    ///   decal_contact_ao_&lt;dirs&gt;_&lt;a|b&gt;       (transparent)
    ///   decal_corruption_front_&lt;dirs&gt;_&lt;a|b&gt; (transparent)
    ///   decal_road_edge_&lt;regional|local&gt;_&lt;dirs&gt;_&lt;a|b&gt;
    ///   skirt_&lt;material&gt;_&lt;dirs&gt;_&lt;a|b&gt;  (elevation foot)
    ///   trim_&lt;material&gt;_&lt;dirs&gt;_&lt;a|b&gt;   (elevation lip;
    ///       skirt wins when both exist, cliff mesh is the fallback)
    /// Atlas: pack Production256/Ground into one SpriteAtlas (or a
    /// single sheet) at integration; the merger groups by texture,
    /// so one atlas = one ground renderer per chunk x sorting.
    /// Until then each distinct tile name is one group per chunk -
    /// measured in GroundFieldSelfTests, counted live by
    /// GreyboxLevelBuilder.LastGroundGroupCount.
    ///
    /// Legacy aliases wired in code (already in Resources, base
    /// tiles only - orientation-free): ground_{grass,dirt,cobble,
    /// marble,marble_cracked,corrupted,cleansed,water_deep}_{a,b}
    /// -> Production/Tiles/TIL_Env256Base*_{A,B}. Env256 transition
    /// files are deliberately NOT aliased: their ne/nw/se/sw suffix
    /// is a lattice-side name whose orientation vs the ground-dir
    /// contract above is unverified (pixel probe 2026-12-27); the
    /// integrator must proof-orient then copy/rename them (and the
    /// 54-tile P0 batch) into Production256/Ground.
    ///
    /// INTEGRATED 2026-12-27 (candidate, Docs/GROUND-OVERHAUL.md):
    /// the 317-candidate pack is in Production256/Ground (378
    /// files, GroundAtlas packed, mapping reproducible via
    /// Tools/ground_overhaul_integrate.py). Pixel-probed mapping:
    /// art edge dir = render edge B occupies, so code edge_e <-
    /// art edge_ne, edge_n <- edge_nw, edge_s <- edge_se,
    /// edge_w <- edge_sw; code convex_ne/es/sw/nw <- art convex
    /// vertex n/e/s/w. Art pieces are half/half Wang tiles, so
    /// only the pack's ordered (soft-centre) pairs are integrated;
    /// reverse cells fall back to base (both-sided integration
    /// stripes every boundary - simulated). Concave, missing _b
    /// and multi-dir decal names resolve via ContractAliases.
    /// Peninsula/opposite/island and skirt_/trim_ hooks have no
    /// suitable art (slope/cliff pieces are full-tile grass-top,
    /// not overlays): base/cliff-mesh fallback, owed.
    ///
    /// FIX ROUND (2026-12-27, independent review FAIL R2/R4/R8):
    /// boundary ownership - exactly one side of each material
    /// boundary paints its transition piece (soft material owns
    /// most segments, coherent patch noise gives the hard side
    /// reverse tongues), so reverse pairs render without the
    /// both-sided stripes; the owned foreign mask is re-resolved
    /// to a single piece kind per cell. Reverse/new-pair art is
    /// generated in Tools/ground_overhaul_integrate.py. Variant
    /// patches are larger/less jittered and distinctive (c/d)
    /// variants never sit adjacent to another distinctive
    /// variant of the same material (anti-checker).
    ///
    /// FIX ROUND 2 (2026-12-27, re-review FAIL R2, Maker B
    /// settlement composition): ComposeMaterial below is the
    /// causal composition layer the zone recipes lacked. The
    /// legacy recipes mix three materials by patch noise in
    /// every district (Briarford default = marble plaza slabs
    /// scattered through housing, Millow furrow stripes over a
    /// marble band, sanctuary cobble patches inside the marble
    /// court), so no camera window had a dominant material
    /// (2/15 in 60-75%, Briarford 23.83%). Composition asserts
    /// one dominant field per place - grass in villages/wilds,
    /// marble only as plaza/court/precinct/shelf accent, packed
    /// threshing yard, solid field blocks, cobble parade,
    /// ash arena, graves soil, corruption core - with dirt as
    /// broken worn-apron bays by lanes (never rectangles or
    /// continuous shoulder bands, which double boundary duty),
    /// cobble as kerb/apron intermediate, and bays/tongues
    /// (patch-noise ellipse rims, bank wobble) breaking straight
    /// runs. Road ribbons, stream channel/banks, ford/footbridge
    /// paving and all authored coords (collision/props/gates)
    /// are preserved exactly; only non-road, non-water material
    /// assignment changes. Candidate only, 0 final.
    /// </summary>
    public static class GroundField
    {
        // Stable material ids (TerrainTransition treats them as
        // opaque ints; never renumber, append only).
        public const int Unknown = 0;
        public const int Grass = 1;
        public const int GrassDry = 2;
        public const int Dirt = 3;
        public const int Packed = 4;
        public const int Cobble = 5;
        public const int Marble = 6;
        public const int MarbleCracked = 7;
        public const int Ash = 8;
        public const int Cleansed = 9;
        public const int Corrupted = 10;
        public const int Silt = 11;
        public const int Mud = 12;
        public const int Rock = 13;
        public const int Scree = 14;
        public const int Field = 15;
        public const int Graves = 16;
        public const int WaterDeep = 17;
        public const int WaterShallow = 18;
        public const int MarshPool = 19;
        public const int FordGravel = 20;
        public const int RoadRegional = 21;
        public const int RoadLocal = 22;
        public const int RoadDesire = 23;
        public const int RoadService = 24;
        // Fix round 2 append (never renumber): shrine apron
        // ground family (ground_shrine_ground_{a,b}).
        public const int ShrineGround = 25;

        private static readonly string[] Names =
        {
            "unknown", "grass", "grass_dry", "dirt", "packed",
            "cobble", "marble", "marble_cracked", "ash", "cleansed",
            "corrupted", "silt", "mud", "rock", "scree", "field",
            "graves", "water_deep", "water_shallow", "marsh_pool",
            "ford_gravel", "road_regional", "road_local",
            "road_desire", "road_service", "shrine_ground",
        };

        public static string MaterialName(int material)
        {
            return material >= 0 && material < Names.Length
                ? Names[material] : "unknown";
        }

        public static int MaterialCount { get { return Names.Length; } }

        /// <summary>Material for one cell from its legacy tile key
        /// and road hierarchy class (-1 = not on a road ribbon;
        /// 0 regional, 1 local, 2 desire, 3 service, matching
        /// VisualKeyMap.RoadClassAt). Road surface wins over the
        /// dirt/stone legacy keys TileKeyFor uses for ribbons, so
        /// hierarchy surfaces get their own 256 keys; district-core
        /// floors (plaza/marble/grass) keep their material.</summary>
        public static int MaterialFor(string legacyKey, int roadClass)
        {
            if (roadClass >= 0 && roadClass <= 3
                && (legacyKey == "tile_road"
                    || legacyKey == "tile_stone"
                    || legacyKey == "tile_stone_b"
                    || legacyKey == "tile_dirt_path"
                    || legacyKey == "tile_dirt_path_b"
                    || legacyKey == "tile_grass_dirt_edge"))
                return RoadRegional + roadClass;
            switch (legacyKey)
            {
                case "tile_grass":
                case "tile_grass_b":
                case "tile_grass_c":
                case "tile_grass_d":
                // Fringe keys: centre material is grass; the
                // foreign side is resolved from neighbours now.
                case "tile_grass_dirt_edge":
                case "tile_grass_road_edge":
                case "tile_grass_corruption_edge":
                    return Grass;
                case "tile_field": return Field;
                case "tile_dirt_path":
                case "tile_dirt_path_b": return Dirt;
                case "tile_stone":
                case "tile_stone_b":
                case "tile_road": return Cobble;
                case "tile_village_plaza":
                case "tile_sanctuary_floor":
                case "tile_sanctuary_floor_b": return Marble;
                case "tile_crater": return Ash;
                case "tile_graves_ground": return Graves;
                case "tile_corruption_ground": return Corrupted;
                default: return Unknown;
            }
        }

        /// <summary>Material for one cell including the watershed:
        /// stream channel cells (TileKeyFor paints them crater/
        /// stone for lack of a legacy water key) become WaterDeep,
        /// natural banks become Silt, millrace leat banks keep
        /// their stone revetment. Road crossings (ford/footbridge
        /// paving) keep their road surface. Legacy fallback key is
        /// unchanged, so missing water/silt 256 art degrades to
        /// today's channel read; where EnvVfx256 animated water
        /// overlays a pool, the water base replaces the purple
        /// pool footprint underneath it.</summary>
        public static int MaterialAtCell(string legacyKey,
            int roadClass, float streamDist, int streamKind)
        {
            return MaterialAtCell(legacyKey, roadClass,
                streamDist, streamKind, 0, 0, 0);
        }

        /// <summary>Cell-aware material: Aldenmere shelf top
        /// (band 1, rect x 4..28, y 52.6..63, the authored
        /// terrace in Docs/CH1-LEVEL-PLACEMENT-256.md) is
        /// marble with a cracked west flank. The EnvVfx256
        /// marble cover that used to paint this retired in
        /// the ground overhaul; without this rule the shelf
        /// fell back to grass/cobble legacy keys (measured in
        /// the aldenmere-shelf after capture).</summary>
        public static int MaterialAtCell(string legacyKey,
            int roadClass, float streamDist, int streamKind,
            int gx, int gy, int band)
        {
            if (band >= 1 && gx >= 4 && gx < 28
                && gy >= 52 && gy < 63
                && (legacyKey == "tile_grass"
                    || legacyKey == "tile_grass_b"
                    || legacyKey == "tile_grass_c"
                    || legacyKey == "tile_grass_d"
                    || legacyKey == "tile_stone"
                    || legacyKey == "tile_stone_b"))
            {
                // Fix round: cracked west flank boundary wobbles
                // and grass reclaim tongues bite into the marble
                // at the south/east rim, so the shelf is not a
                // marble/grass stripe rectangle (review R2/R7).
                float flank = 7f + (VisualKeyMap.PatchNoise(
                    gx, gy, 5f, 778) - 0.5f) * 3f;
                if (gx <= flank) return MarbleCracked;
                if ((gy <= 54 || gx >= 25)
                    && VisualKeyMap.PatchNoise(gx, gy, 4.5f, 779)
                        > 0.74f)
                    // Fix round 2: tongues survive composition
                    // only where the reclaim field is strong
                    // (>0.84 there), else marble core wins.
                    return ComposeMaterial(Grass, gx, gy, band,
                        streamDist, streamKind);
                return Marble;
            }
            // Cycle3 S-1 marsh read: Q-8 border marsh/flood pools
            // are blocking footprints at height 0.05 with no ground
            // material of their own (MarshPool was a dead material:
            // defined, transitioned, animated, never assigned), so
            // the border read as grass/corruption and blocked like
            // an invisible wall. Cells whose centre lies inside a
            // marsh footprint are MarshPool (drawn == blocking);
            // a wobbling silt apron inside the map is the ecotone
            // (bank -> silt -> marsh), never a one-tile frame.
            // Rect table mirrors WestMapLevel Q-8 geometry exactly;
            // cycle3 validator fails closed on any drift.
            if (band == 0)
            {
                float marshDist = BorderMarshDistance(gx + 0.5f,
                    gy + 0.5f);
                if (marshDist <= 0f) return MarshPool;
                float apron = 0.8f + VisualKeyMap.PatchNoise(
                    gx, gy, 5f, 107) * 1.2f;
                if (marshDist <= apron && roadClass < 0)
                    return ComposeMaterial(Silt, gx, gy, band,
                        streamDist, streamKind);
            }
            // Fix2 ford: road cells inside the authored
            // Briarford ford channel are ford gravel (stepping
            // stones + foam collars), approaches flank them
            // (PieceNameFor); road hierarchy resumes beyond.
            if (streamKind == 0 && roadClass >= 0
                && streamDist <= 0.8f
                && gx >= 47 && gx <= 54 && gy >= -35 && gy <= -28)
                return FordGravel;
            if (roadClass < 0 && streamKind >= 0)
            {
                if (streamDist <= 0.8f
                    && (legacyKey == "tile_crater"
                        || legacyKey == "tile_stone"))
                    return WaterDeep;
                // Silt bank width wobbles on the same moisture
                // field VisualKeyMap banks use (seed 107).
                float bankDist = streamDist
                    + (VisualKeyMap.PatchNoise(gx, gy, 5f, 107)
                        - 0.5f) * 0.9f;
                if (bankDist <= 1.6f && streamKind == 0
                    && legacyKey == "tile_dirt_path")
                    return ComposeMaterial(Silt, gx, gy, band,
                        streamDist, streamKind);
            }
            return ComposeMaterial(
                MaterialFor(legacyKey, roadClass), gx, gy, band,
                streamDist, streamKind);
        }

        // Q-8 border marsh/flood footprints (x, y, w, h), mirror
        // of WestMapLevel after q8-geometry integration. Do not
        // hand-edit without the map: validator compares rects.
        private static readonly float[,] BorderMarshRects =
        {
            { -64f, -64f, 10f, 1f }, // west_edge_s_0_a
            { -54f, -64f, 4f, 1f }, // crossing_s2_deep_marsh
            { -50f, -64f, 10f, 1f }, // west_edge_s_0_b
            { -40f, -64f, 8f, 1f }, // west_edge_s_0_c
            { 0f, -64f, 8f, 1f }, // west_edge_s_2_a
            { 8f, -64f, 8f, 1f }, // west_edge_s_2_b
            { 16f, -64f, 8f, 1f }, // west_edge_s_2_c
            { 24f, -64f, 8f, 1f }, // west_edge_s_2_d
            { 32f, -64f, 8f, 1f }, // west_edge_s_3_a
            { 40f, -64f, 4f, 1f }, // crossing_s1_flood
            { 44f, -64f, 12f, 1f }, // west_edge_s_3_b
            { 56f, -64f, 8f, 1f }, // west_edge_s_3_c
            { -64f, -63f, 1f, 7.875f }, // west_edge_w_0_a
            { -64f, -55.125f, 1f, 7.875f }, // west_edge_w_0_b
            { -64f, -47.25f, 1f, 7.875f }, // west_edge_w_0_c
            { -64f, -39.375f, 1f, 7.875f }, // west_edge_w_0_d
            { 63f, -63f, 1f, 7.875f }, // west_edge_e_0_a
            { 63f, -55.125f, 1f, 7.875f }, // west_edge_e_0_b
            { 63f, -47.25f, 1f, 3.25f }, // west_edge_e_0_c
            { 63f, -44f, 1f, 3f }, // crossing_e2_deep_marsh
            { 63f, -41f, 1f, 9.5f }, // west_edge_e_0_d
            { 63f, -31.5f, 1f, 7.875f }, // west_edge_e_1_a
            { 63f, -23.625f, 1f, 7.875f }, // west_edge_e_1_b
            { 63f, -15.75f, 1f, 7.875f }, // west_edge_e_1_c
            { 63f, -7.875f, 1f, 7.875f }, // west_edge_e_1_d
        };

        /// <summary>Signed distance from a point to the nearest
        /// border-marsh footprint: &lt;=0 inside (blocking marsh),
        /// else Euclidean distance to the footprint edge.</summary>
        public static float BorderMarshDistance(float px, float py)
        {
            float best = float.MaxValue;
            for (int i = 0; i < BorderMarshRects.GetLength(0); i++)
            {
                float dx = System.Math.Max(
                    BorderMarshRects[i, 0] - px,
                    px - (BorderMarshRects[i, 0]
                        + BorderMarshRects[i, 2]));
                float dy = System.Math.Max(
                    BorderMarshRects[i, 1] - py,
                    py - (BorderMarshRects[i, 1]
                        + BorderMarshRects[i, 3]));
                float d = dx <= 0f && dy <= 0f
                    ? System.Math.Max(dx, dy)
                    : (float)System.Math.Sqrt(
                        System.Math.Max(dx, 0f)
                            * System.Math.Max(dx, 0f)
                        + System.Math.Max(dy, 0f)
                            * System.Math.Max(dy, 0f));
                if (d < best) best = d;
            }
            return best;
        }

        private static float Ellipse(float px, float py,
            float cx, float cy, float rx, float ry)
        {
            float ex = (px - cx) / rx, ey = (py - cy) / ry;
            return (float)Math.Sqrt(ex * ex + ey * ey);
        }

        private static bool InRect(float px, float py,
            float x0, float x1, float y0, float y1)
        {
            return px >= x0 && px < x1 && py >= y0 && py < y1;
        }

        /// <summary>Fix round 2 causal composition (see class
        /// header): one dominant material field per authored
        /// place, support/accent only where a cause maintains
        /// them. Place rects are the authored zone rects
        /// (WestMapLevel/Gate1ALevel); district ellipses are the
        /// same authored cores VisualKeyMap recipes use, with
        /// patch-noise rim wobble so edges get bays/tongues
        /// instead of ellipse/rect straight runs. Road materials
        /// and water are returned untouched (ribbons, channel,
        /// ford/footbridge paving keep true coords); leat
        /// revetment cobble is preserved with grass reclaim
        /// bays. Pure function of cell coords + distances, so
        /// streaming seams agree. Measured before/after by the
        /// benchmark rendered-field dump, not assumed.</summary>
        private static int ComposeMaterial(int material,
            int gx, int gy, int band,
            float streamDist, int streamKind)
        {
            if (IsRoad(material) || material == WaterDeep
                || material == WaterShallow
                || material == Unknown)
                return material;
            float px = gx + 0.5f, py = gy + 0.5f;
            float roadDist = VisualKeyMap.RoadDistance(gx, gy);
            // Natural bank: grassy bays reach the water edge and
            // silt aprons tongue into bank grass, so the outer
            // bank line wobbles +-1 cell instead of running the
            // full straight channel (re-review R2/R6). The water
            // edge itself (pool footprint) never moves.
            if (material == Silt)
                return streamKind == 0
                    && VisualKeyMap.PatchNoise(gx, gy, 3.5f, 843)
                        > 0.68f ? Grass : Silt;
            if (material == Cobble && streamKind == 1
                && streamDist <= 1.7f)
                // Millow leat revetment: stone bank preserved,
                // grass reclaim bays on the bank top only.
                return InRect(px, py, -54f, -30f, -42f, -18f)
                    && VisualKeyMap.PatchNoise(gx, gy, 4f, 861)
                        > 0.74f ? Grass : Cobble;

            // Aldenmere shelf top: marble field, cracked flank/
            // foot intermediate, grass reclaim tongues only.
            if (band >= 1 && gx >= 4 && gx < 28
                && gy >= 52 && gy < 63)
            {
                // Rim bays share the foot-tongue noise field
                // (seed 857 south, 863 north) so the same
                // material crosses the terrace lip in bays and
                // the rim boundary is not one straight run.
                if (gy <= 53 && material == Marble
                    && VisualKeyMap.PatchNoise(gx, gy, 4.5f, 857)
                        > 0.60f)
                    return MarbleCracked;
                if (gy >= 62 && material == Marble
                    && VisualKeyMap.PatchNoise(gx, gy, 4.5f, 863)
                        < 0.35f)
                    return Grass;
                if (material == Cobble || material == Dirt)
                    return MarbleCracked;
                if (material == Grass
                    && VisualKeyMap.PatchNoise(gx, gy, 4.5f, 779)
                        <= 0.84f)
                    return Marble;
                return material;
            }
            // Sanctuary: solid marble court, grass rim outside;
            // no cobble patches or grass insets in the floor.
            if (InRect(px, py, 8f, 24f, 6f, 20f))
            {
                float court = Ellipse(px, py, 16f, 13f, 7.0f, 5.8f)
                    + (VisualKeyMap.PatchNoise(gx, gy, 5f, 801)
                        - 0.5f) * 0.22f;
                if (court < 1f)
                {
                    // Fix2: shrine apron cells (authored shrine
                    // prop at 17,14) use the shrine-ground
                    // family; the rest of the court stays marble.
                    if (Ellipse(px, py, 18.2f, 14.8f, 2.6f, 2.0f)
                            < 1f
                        && (material == Cobble || material == Dirt
                            || material == Grass
                            || material == Marble))
                        return ShrineGround;
                    return material == Cobble
                        || material == Dirt || material == Grass
                        ? Marble : material;
                }
                return material == Marble || material == Cobble
                    ? Grass : material;
            }
            // Briarford: grass village, marble only in the
            // market plaza core (broken cobble kerb bays at its
            // rim), field only in the orchard east of the stream,
            // dirt only as worn apron bays by the lanes.
            if (InRect(px, py, 32f, 54f, -44f, -22f))
            {
                float plaza = Ellipse(px, py, 42f, -33f, 5.5f, 2.8f)
                    + (VisualKeyMap.PatchNoise(gx, gy, 5f, 803)
                        - 0.5f) * 0.18f;
                if (plaza < 0.88f)
                {
                    if (material == Grass
                        && VisualKeyMap.PatchNoise(
                            gx, gy, 4.6f, 29) <= 0.90f)
                        return Marble;
                    if (material == Field || material == Dirt)
                        return plaza > 0.68f ? Cobble : Marble;
                    return material;
                }
                if (material == Marble)
                    return plaza < 1.10f
                        && VisualKeyMap.PatchNoise(gx, gy, 5f, 845)
                            > 0.45f ? Cobble : Grass;
                if (material == Field)
                    return px >= 52f ? Field : Grass;
                if (material == Cobble)
                    return roadDist <= 2.6f || plaza < 1.25f
                        || streamDist <= 1.7f ? Cobble : Grass;
                if (material == Dirt)
                    return roadDist <= 2.3f
                        && VisualKeyMap.PatchNoise(gx, gy, 5f, 847)
                            > 0.55f ? Dirt : Grass;
                return material;
            }
            // Millow: packed grain/threshing + mill yards with
            // cart-apron bays, solid field blocks east (furrow
            // dirt stripes worked back into field; headland
            // grass tongues remain), grass millrace margin west.
            // No marble band: a farming village has no plaza.
            if (InRect(px, py, -54f, -30f, -42f, -18f))
            {
                float yard = Ellipse(px, py, -42f, -30f, 4.5f, 4f)
                    + (VisualKeyMap.PatchNoise(gx, gy, 4f, 805)
                        - 0.5f) * 0.34f;
                float mill = Ellipse(px, py, -46.5f, -26.5f,
                        3.5f, 3f)
                    + (VisualKeyMap.PatchNoise(gx, gy, 4f, 807)
                        - 0.5f) * 0.34f;
                if (yard < 1f || mill < 1f)
                    return material == Dirt || material == Cobble
                        || material == Marble || material == Field
                        || material == Grass ? Packed : material;
                if (yard < 1.55f
                    && (material == Field || material == Grass
                        || material == Dirt)
                    && VisualKeyMap.PatchNoise(gx, gy, 5f, 853)
                        > 0.38f)
                    return Packed;
                if (material == Marble) return Grass;
                if (material == Field)
                    return px < -40.5f ? Grass : Field;
                if (material == Dirt)
                {
                    if (px > -43.5f
                        && !(roadDist <= 2.6f
                            && VisualKeyMap.PatchNoise(
                                gx, gy, 5f, 847) > 0.68f))
                        return Field;
                    return roadDist <= 2.6f ? Dirt : Grass;
                }
                if (material == Cobble)
                    return roadDist <= 2.6f ? Cobble : Grass;
                if ((material == Grass || material == Dirt)
                    && px > -40f && py < -38f && roadDist > 2.3f)
                    return Field; // south field block, solid
                if (material == Grass && px > -43.5f && py < -24f
                    && VisualKeyMap.PatchNoise(gx, gy, 6f, 809)
                        > 0.30f)
                    return Field;
                return material;
            }
            // Veywatch: cobble parade/scout yards (one muster
            // material, apron bays), marble only in the shrine
            // precinct, grass margins.
            if (InRect(px, py, 34f, 56f, 24f, 42f))
            {
                float precinct = Ellipse(px, py, 50f, 35.8f,
                        4.5f, 3.4f)
                    + (VisualKeyMap.PatchNoise(gx, gy, 5f, 811)
                        - 0.5f) * 0.18f;
                float parade = Ellipse(px, py, 44f, 29.5f,
                        5.5f, 4f)
                    + (VisualKeyMap.PatchNoise(gx, gy, 5f, 813)
                        - 0.5f) * 0.2f;
                float scout = Ellipse(px, py, 38.5f, 29f,
                    2.8f, 3f);
                if (precinct < 0.9f)
                    return material == Cobble
                        || material == Dirt || material == Grass
                        ? Marble : material;
                if (parade < 1.40f || scout < 1.05f)
                    return material == Marble
                        || material == Dirt || material == Grass
                        || material == Field ? Cobble : material;
                if (material == Marble || material == Cobble)
                    return roadDist <= 2.6f ? Cobble : Grass;
                if (material == Dirt)
                    return roadDist <= 2.6f ? Dirt : Grass;
                return material;
            }
            // Aldenmere approach: grass reclaim dominant, ruined
            // marble slabs only as large coherent patches by the
            // avenue, cracked fallen-slab tongues at the shelf
            // foot, cobble aprons by the road.
            if (InRect(px, py, -16f, 34f, 38f, 62f))
            {
                if (py >= 49.5f && py < 54f
                    && (material == Grass || material == Cobble
                        || material == Dirt || material == Marble)
                    && VisualKeyMap.PatchNoise(gx, gy, 4.5f, 857)
                        > 0.60f)
                    return MarbleCracked;
                if (material == Marble)
                    return VisualKeyMap.PatchNoise(
                            gx, gy, 8f, 815) > 0.55f
                        || (roadDist <= 3.6f
                            && VisualKeyMap.PatchNoise(
                                gx, gy, 6f, 815) > 0.45f)
                        ? Marble : Grass;
                if (material == Cobble)
                {
                    if (roadDist <= 3.6f || py >= 50f)
                        return Cobble;
                    return VisualKeyMap.PatchNoise(
                        gx, gy, 8f, 817) > 0.6f ? Dirt : Grass;
                }
                if (material == Dirt)
                    return roadDist <= 2.6f ? Dirt : Grass;
                return material;
            }
            // Clearing: solid ash arena (quiet combat ground),
            // grass reclaim outside, no dirt speckle.
            if (InRect(px, py, -8f, 8f, 19f, 34f))
            {
                float arena = Ellipse(px, py, 0f, 27f, 6.5f, 5f)
                    + (VisualKeyMap.PatchNoise(gx, gy, 5f, 819)
                        - 0.5f) * 0.2f;
                if (arena < 0.92f)
                    return material == Dirt || material == Grass
                        || material == Cobble ? Ash : material;
                if (material == Dirt) return Grass;
                if (material == Ash && arena > 1.05f)
                    return Grass;
                return material;
            }
            // Crater/approach: ash scorch core, dirt worn-lane
            // apron bays, grass reclaim growing east; cobble
            // stone patches become dirt intermediate or grass.
            if (InRect(px, py, -8f, 16f, -8f, 8f))
            {
                float bowl = Ellipse(px, py, 0f, -1f, 8f, 6.5f)
                    + (VisualKeyMap.PatchNoise(gx, gy, 5f, 821)
                        - 0.5f) * 0.2f;
                if (bowl < 0.62f)
                    return material == Dirt || material == Cobble
                        || material == Grass ? Ash : material;
                if (material == Cobble)
                    return roadDist <= 3.6f ? Dirt : Grass;
                if (material == Dirt)
                {
                    if (bowl < 0.82f) return Ash;
                    return roadDist <= 2.6f
                        && VisualKeyMap.PatchNoise(gx, gy, 5f, 849)
                            > 0.5f ? Dirt : Grass;
                }
                if (material == Ash && bowl > 0.72f
                    && VisualKeyMap.PatchNoise(gx, gy, 4.5f, 865)
                        < 0.52f)
                    return Grass; // reclaim bays into ash rim
                if (material == Ash && bowl > 1.1f) return Grass;
                return material;
            }
            // Graves: solid graves-soil pocket, grass ecotone
            // rim (tongues both ways), desire spurs preserved
            // as road material above.
            if (InRect(px, py, -8f, 20f, -48f, -28f))
            {
                float pocket = Ellipse(px, py, 6f, -37.5f,
                        13f, 9.5f)
                    + (VisualKeyMap.PatchNoise(gx, gy, 6f, 823)
                        - 0.5f) * 0.16f;
                if (pocket < 0.84f)
                    return material == Grass || material == Dirt
                        || material == Field ? Graves : material;
                if (material == Graves && pocket > 1.02f)
                    return Grass;
                if (material == Dirt) return Grass;
                return material;
            }
            // Corruption front: solid corrupted core, ash only
            // as stressed rim patches, grass only on the secret
            // path verge, south reclaim fringe and rim tongues.
            if (InRect(px, py, -58f, -26f, 26f, 58f))
            {
                if (material == Ash)
                    return VisualKeyMap.PatchNoise(
                        gx, gy, 7f, 825) > 0.62f
                        ? Corrupted : Ash;
                if (material == Grass)
                {
                    if (roadDist <= 3.1f) return Grass;
                    if (py < 33f
                        && VisualKeyMap.PatchNoise(
                            gx, gy, 7f, 827) > 0.38f)
                        return Grass;
                    if (px < -53f || py > 53f || px > -31f)
                        return VisualKeyMap.PatchNoise(
                            gx, gy, 6f, 829) > 0.55f
                            ? Grass : Corrupted;
                    return Corrupted;
                }
                if (material == Dirt) return Ash;
                return material;
            }
            // Briar marsh wet field: mud tongues by the channel,
            // grass dominant, no dirt rectangles.
            if (Ellipse(px, py, 50.6f, -51f, 7.5f, 6.5f) < 1.15f)
            {
                if (material == Grass && streamDist <= 3.8f
                    && VisualKeyMap.PatchNoise(gx, gy, 4f, 855)
                        > 0.64f)
                    return Mud;
                if (material == Dirt)
                    return streamDist <= 3.8f ? Mud : Grass;
                if (material == Cobble) return Grass;
                return material;
            }
            // Wilds/banner/general: grass dominant; dirt only
            // in fewer, larger worn patches plus broken verge/
            // bank apron bays; cobble only as coherent rocky
            // outcrop patches or road aprons; front tendril
            // tongues cross the corruption north rim; silt
            // aprons tongue into bank grass.
            if (material == Grass && px >= 4f && px < 28f
                && py >= 63f
                && VisualKeyMap.PatchNoise(gx, gy, 4.5f, 863)
                    > 0.60f)
                return Marble; // shelf marble tongues north
            if (material == Grass && px >= -58f && px < -26f
                && py >= 56f && py < 61f
                && VisualKeyMap.PatchNoise(gx, gy, 5f, 859)
                    > 0.60f)
                return Corrupted;
            if (material == Grass && streamKind == 0
                && streamDist > 1.6f && streamDist <= 2.8f
                && VisualKeyMap.PatchNoise(gx, gy, 3.5f, 843)
                    < 0.32f)
                return Silt;
            if (material == Cobble)
            {
                if (roadDist <= 2.6f || streamDist <= 1.7f)
                    return Cobble;
                return VisualKeyMap.PatchNoise(gx, gy, 9f, 831)
                    > 0.80f ? Cobble : Grass;
            }
            if (material == Marble)
                return roadDist <= 2.6f ? Cobble : Grass;
            if (material == Dirt)
            {
                if (roadDist <= 2.6f
                    && VisualKeyMap.PatchNoise(gx, gy, 5f, 847)
                        > 0.58f)
                    return Dirt;
                if (streamDist <= 2.8f
                    && VisualKeyMap.PatchNoise(gx, gy, 4f, 851)
                        > 0.4f)
                    return Dirt;
                return VisualKeyMap.PatchNoise(gx, gy, 10f, 833)
                    > 0.63f ? Dirt : Grass;
            }
            if (material == Field) return Grass;
            return material;
        }

        /// <summary>Deterministic weighted interior variant 0..3
        /// (a dominant ~55%, b ~25%, c ~12%, d ~8%). Score is
        /// large-scale patch noise (6-tile coherent patches, the
        /// same field family TileKeyFor uses) plus a small stable
        /// position-hash jitter: variants form patches with local
        /// variation, never checkerboard alternation (measured
        /// same-variant neighbour rate ~0.78 vs 0.0 checkerboard /
        /// ~0.38 independent weighted rolls; GroundFieldSelfTests).
        /// Pure function of (gx, gy, material): streaming seams and
        /// reloads agree.</summary>
        public static int VariantIndex(int gx, int gy, int material)
        {
            float score = VariantScore(gx, gy, material);
            // Thresholds calibrated on the score distribution
            // (128x128 simulation, fix round) for 55/25/12/8.
            return score < 0.505f ? 0
                : score < 0.665f ? 1
                : score < 0.755f ? 2 : 3;
        }

        /// <summary>Transition/overlay/skirt variant 0..1
        /// (a ~70%, b ~30%): boundary art stays a/b so the pair
        /// matrix stays authorable.</summary>
        public static int VariantIndexAB(int gx, int gy, int material)
        {
            return VariantScore(gx, gy, material + 500) < 0.60f
                ? 0 : 1;
        }

        private static float VariantScore(int gx, int gy, int material)
        {
            // Fix round: larger patches (6 -> 7.5 tiles) and far
            // less per-cell jitter (0.22 -> 0.10); same-variant
            // neighbour rate ~0.66 -> ~0.79 in simulation, so
            // dirt/marble variant fields stop reading as checker.
            // Fix2 (pool-frame repetition spec): marble/dirt
            // variant patches grow (7.5 -> 9.0) with less local
            // jitter (0.10 -> 0.06) so alternation drops further.
            bool quiet = material == Marble || material == Dirt;
            float patch = VisualKeyMap.PatchNoise(
                gx, gy, quiet ? 9.0f : 7.5f, 1000 + material * 17);
            float local = (IsoTileSpec.CellHash(
                gx, gy, 2000 + material * 31) & 0xffff) / 65535f;
            return quiet ? 0.94f * patch + 0.06f * local
                : 0.90f * patch + 0.10f * local;
        }

        /// <summary>Boundary-ownership softness rank (lower =
        /// softer, owns most boundary segments). Grass/field
        /// fringe invades worn earth, which invades built stone;
        /// water is hardest so banks paint from the land side
        /// and the readable water edge stays on the footprint.</summary>
        public static int Softness(int material)
        {
            switch (material)
            {
                case Grass: return 0;
                case Field: case RoadDesire: case GrassDry:
                    return 1;
                case Dirt: case Packed: case Silt: case Mud:
                case Graves: case Cleansed: case RoadService:
                case RoadLocal: return 2;
                case Ash: case Corrupted: case Scree: return 3;
                case Cobble: case Marble: case MarbleCracked:
                case Rock: case RoadRegional:
                case ShrineGround: return 4;
                case WaterDeep: case WaterShallow:
                case MarshPool: case FordGravel: return 5;
                default: return 2;
            }
        }

        /// <summary>Exactly one side of a material boundary
        /// paints the transition piece. The softer material owns
        /// a segment with probability 0.5 + 0.11 per softness
        /// rank (clamped 0.8); coherent patch noise at the
        /// boundary midpoint (4.5-tile scale) decides segment by
        /// segment, so the hard side gets reverse tongues/bays
        /// in multi-tile runs and the boundary itself becomes
        /// irregular. Both cells compute the same midpoint score
        /// and opposite verdicts, so no boundary is ever painted
        /// twice (stripes) or by neither side. Pure function of
        /// world coords + material pair: seams agree.</summary>
        public static bool OwnsBoundary(int gx, int gy,
            int centre, int foreign, int neighbourIndex)
        {
            float mx = gx + IsoTileSpec.NeighbourDx[neighbourIndex]
                * 0.5f;
            float my = gy + IsoTileSpec.NeighbourDy[neighbourIndex]
                * 0.5f;
            int lo = Math.Min(centre, foreign);
            int hi = Math.Max(centre, foreign);
            float score = VisualKeyMap.PatchNoise(
                mx - 0.5f, my - 0.5f, 4.5f, 3000 + lo * 37 + hi * 101);
            int centreSoft = Softness(centre);
            int foreignSoft = Softness(foreign);
            bool centreIsSoft = centreSoft < foreignSoft
                || (centreSoft == foreignSoft && centre < foreign);
            float softOwnProb = 0.5f
                + Math.Abs(centreSoft - foreignSoft) * 0.11f;
            if (softOwnProb > 0.8f) softOwnProb = 0.8f;
            bool softOwns = score < softOwnProb;
            return centreIsSoft == softOwns;
        }

        public static string VariantSuffix(int variant)
        {
            return variant <= 0 ? "a" : variant == 1 ? "b"
                : variant == 2 ? "c" : "d";
        }

        public static string BaseName(int material, int variant)
        {
            return "ground_" + MaterialName(material)
                + "_" + VariantSuffix(variant);
        }

        /// <summary>One resolved ground cell: everything the merged
        /// renderer needs, in fallback order. Null names are
        /// skipped by the builder.</summary>
        public struct GroundCellPlan
        {
            public int Material;
            public int ForeignMaterial; // -1 interior
            public TransitionKind Kind;
            public int BlobIndex;
            public bool FlipX;
            public bool FlipY;
            public bool IsMultiMaterial;
            public int Variant;         // 0..3 base variant
            public string LegacyKey;    // final fallback (HD tile)
            public string Transition256; // directional, or null
            public string Canonical256;  // flip-reduced, or null
            public string Base256;       // ground_<mat>_<variant>
            public string Base256A;      // ground_<mat>_a
            public string Overlay256;    // decal, or null
            public string Skirt256;      // elevation foot, or null
            public string Trim256;       // elevation lip, or null
            // Fix round 2 hooks (candidate): authored piece
            // override (bridge/ford/millrace/headland/scar/
            // market/well), second decal layer (tuft cluster /
            // cobble frame-breaker / corruption island-tendril /
            // wallfoot-foundation-threshold), animated water/
            // foam frame name (static _a fallback is Base256/
            // Overlay256; builder animates only when enabled).
            public string Piece256;
            public string Decal256;
            public string Anim256;
        }

        /// <summary>Resolve one cell. materialAt/bandAt must be pure
        /// functions of world cell coords (builder memoises them per
        /// build job) so seams resolve identically on both sides.
        /// bandAt may be null (= all band 0, no skirt/trim).</summary>
        public static GroundCellPlan Resolve(
            int gx, int gy, string legacyKey, int centreMaterial,
            Func<int, int, int> materialAt,
            Func<int, int, int> bandAt)
        {
            return Resolve(gx, gy, legacyKey, centreMaterial,
                materialAt, bandAt, true);
        }

        /// <summary>Resolve with optional boundary ownership.
        /// boundaryOwnership=false is the raw neighbour-mask
        /// contract (self-tests, piece naming); the builder,
        /// showcase and metrics dump use ownership=true so each
        /// boundary paints exactly one transition piece, from
        /// whichever side owns that segment.</summary>
        public static GroundCellPlan Resolve(
            int gx, int gy, string legacyKey, int centreMaterial,
            Func<int, int, int> materialAt,
            Func<int, int, int> bandAt, bool boundaryOwnership)
        {
            if (materialAt == null)
                throw new ArgumentNullException("materialAt");
            int material = centreMaterial;
            TransitionPiece piece;
            if (boundaryOwnership)
            {
                // Filter foreign neighbours to owned boundaries,
                // then re-resolve: kind/dominant-foreign describe
                // the single piece this cell actually paints
                // (peninsula/opposite/island collapse to the
                // owned edge/convex/concave subset).
                var neighbours = new int[8];
                for (int i = 0; i < 8; i++)
                {
                    int nm = materialAt(
                        gx + IsoTileSpec.NeighbourDx[i],
                        gy + IsoTileSpec.NeighbourDy[i]);
                    neighbours[i] = nm != material
                        && !OwnsBoundary(gx, gy, material, nm, i)
                        ? material : nm;
                }
                piece = TerrainTransition.Resolve(material,
                    neighbours);
            }
            else
            {
                piece = TerrainTransition.ResolveAt(
                    gx, gy, materialAt);
            }
            int variant = VariantIndex(gx, gy, material);
            // Anti-checker: distinctive variants (c/d) never sit
            // adjacent to another distinctive variant of the same
            // material; the later cell (west/north precedence,
            // deterministic) falls back to a quiet a/b variant.
            if (variant >= 2)
            {
                bool distinctiveNeighbour =
                    (materialAt(gx - 1, gy) == material
                        && VariantIndex(gx - 1, gy, material) >= 2)
                    || (materialAt(gx, gy + 1) == material
                        && VariantIndex(gx, gy + 1, material) >= 2);
                if (distinctiveNeighbour)
                    variant = IsoTileSpec.CellHash(
                        gx, gy, 4000 + material) & 1;
            }
            string vab = VariantSuffix(
                VariantIndexAB(gx, gy, material));

            var plan = new GroundCellPlan
            {
                Material = material,
                ForeignMaterial = piece.DominantForeignMaterial,
                Kind = piece.Kind,
                BlobIndex = piece.BlobIndex,
                FlipX = piece.FlipX,
                FlipY = piece.FlipY,
                IsMultiMaterial = piece.IsMultiMaterial,
                Variant = variant,
                LegacyKey = legacyKey,
                Base256 = BaseName(material, variant),
                Base256A = BaseName(material, 0),
            };

            if (piece.Kind != TransitionKind.Interior
                && piece.DominantForeignMaterial >= 0)
            {
                string centre = MaterialName(material);
                string foreign = MaterialName(
                    piece.DominantForeignMaterial);
                plan.Transition256 = TransitionName(
                    centre, foreign, piece.Kind,
                    ForeignDirs(piece.SameMask, piece.Kind), vab);
                // Canonical piece: foreign dirs of the flip-reduced
                // same-mask; builder flips it with FlipX/FlipY.
                plan.Canonical256 = TransitionName(
                    centre, foreign, piece.Kind,
                    ForeignDirs(piece.CanonicalMask, piece.Kind), vab);
                if (plan.Canonical256 == plan.Transition256)
                    plan.Canonical256 = null; // already canonical
            }

            plan.Overlay256 = OverlayName(
                gx, gy, material, materialAt, bandAt, vab);
            // Fix2 AO suppression (pool-frame spec 2B): when this
            // cell paints a transition whose foreign material is
            // built, the transition tongue already carries edge
            // shading; contact AO over it was the black inset
            // frame line. Keep AO on interior/base cells.
            if (plan.Overlay256 != null
                && plan.Overlay256.StartsWith("decal_contact_ao")
                && piece.Kind != TransitionKind.Interior
                && IsBuilt(piece.DominantForeignMaterial))
                plan.Overlay256 = null;
            plan.Decal256 = DecalName(gx, gy, material, piece,
                materialAt);
            plan.Anim256 = AnimName(gx, gy, material,
                plan.Overlay256);

            // Elevation skirt/trim hooks: centre band above a
            // cardinal neighbour band. Existing cliff faces + base
            // AO + coping strips remain the fallback when no skirt
            // or trim sprite exists yet.
            if (bandAt != null)
            {
                int band = bandAt(gx, gy);
                string dirs = "";
                for (int i = 0; i < 8; i += 2)
                {
                    int nx = gx + IsoTileSpec.NeighbourDx[i];
                    int ny = gy + IsoTileSpec.NeighbourDy[i];
                    if (bandAt(nx, ny) < band)
                        dirs += IsoTileSpec.NeighbourNames[i];
                }
                if (dirs.Length > 0)
                {
                    plan.Skirt256 = "skirt_" + MaterialName(material)
                        + "_" + dirs + "_" + vab;
                    plan.Trim256 = "trim_" + MaterialName(material)
                        + "_" + dirs + "_" + vab;
                }
            }
            return plan;
        }

        private static string TransitionName(string centre,
            string foreign, TransitionKind kind, string dirs,
            string vab)
        {
            string k;
            switch (kind)
            {
                case TransitionKind.Edge: k = "edge"; break;
                case TransitionKind.ConvexCorner: k = "convex"; break;
                case TransitionKind.ConcaveCorner: k = "concave"; break;
                case TransitionKind.OppositeEdges: k = "opposite"; break;
                case TransitionKind.Peninsula: k = "peninsula"; break;
                default: k = "island"; break;
            }
            string name = "trans_" + centre + "_" + foreign + "_" + k;
            if (dirs.Length > 0 && kind != TransitionKind.Island)
                name += "_" + dirs;
            return name + "_" + vab;
        }

        /// <summary>Foreign neighbour direction suffix for a
        /// same-material mask: cardinals in N,E,S,W order, or
        /// diagonals NE,SE,SW,NW for concave corners.</summary>
        public static string ForeignDirs(int sameMask,
                                         TransitionKind kind)
        {
            string dirs = "";
            if (kind == TransitionKind.ConcaveCorner)
            {
                for (int i = 1; i < 8; i += 2)
                    if ((sameMask & (1 << i)) == 0)
                        dirs += IsoTileSpec.NeighbourNames[i];
            }
            else
            {
                for (int i = 0; i < 8; i += 2)
                    if ((sameMask & (1 << i)) == 0)
                        dirs += IsoTileSpec.NeighbourNames[i];
            }
            return dirs;
        }

        // One overlay per cell (renderer budget), priority:
        // foam (water edge) > contact AO (built/raised neighbour
        // shading soft ground) > corruption front > road kerb.
        private static string OverlayName(int gx, int gy, int material,
            Func<int, int, int> materialAt,
            Func<int, int, int> bandAt, string vab)
        {
            string foam = "", ao = "", front = "", kerb = "";
            int band = bandAt != null ? bandAt(gx, gy) : 0;
            for (int i = 0; i < 8; i += 2)
            {
                int nx = gx + IsoTileSpec.NeighbourDx[i];
                int ny = gy + IsoTileSpec.NeighbourDy[i];
                int nm = materialAt(nx, ny);
                string dir = IsoTileSpec.NeighbourNames[i];
                if (IsWater(material) && !IsWater(nm)) foam += dir;
                if (IsSoft(material)
                    && (IsBuilt(nm)
                        || (bandAt != null && bandAt(nx, ny) > band)))
                    ao += dir;
                if (material == Grass && nm == Corrupted) front += dir;
                if ((material == RoadRegional || material == RoadLocal)
                    && !IsRoad(nm))
                    kerb += dir;
            }
            if (foam.Length > 0)
                return "decal_foam_edge_" + foam + "_" + vab;
            if (ao.Length > 0)
                return "decal_contact_ao_" + ao + "_" + vab;
            if (front.Length > 0)
                return "decal_corruption_front_" + front + "_" + vab;
            if (kerb.Length > 0)
                return "decal_road_edge_"
                    + (material == RoadRegional ? "regional" : "local")
                    + "_" + kerb + "_" + vab;
            return null;
        }

        /// <summary>Fix2 tuft habitat gate (pool-frame spec +
        /// repetition habitat deny-list): tufts only on living
        /// ground, never on marble/paving/water/corrupted, and
        /// never where a built/water/corrupted foreign tongue
        /// owns part of the cell. Pure; builder + self-tests.</summary>
        public static bool TuftHabitat(int material,
            int foreignMaterial)
        {
            bool habitat = material == Grass
                || material == GrassDry || material == Field
                || material == Graves || material == Cleansed;
            if (!habitat) return false;
            int f = foreignMaterial;
            if (f == Cobble || f == Marble
                || f == MarbleCracked || f == ShrineGround
                || f == RoadRegional || f == RoadLocal
                || f == WaterDeep || f == WaterShallow
                || f == MarshPool || f == Corrupted)
                return false;
            return true;
        }

        /// <summary>Fix2 animated water/foam hook: 4 frames,
        /// 160 ms/frame, per-cell phase hash(gx,gy)%4 so a
        /// channel does not pulse in unison; foam shares the
        /// cell phase. Static fallback is the _a base/decal;
        /// the builder swaps frames only when animation is
        /// enabled (merged-mesh UV swap is the runtime owed
        /// item, recorded in the fix2 report).</summary>
        public static int AnimFrameAt(float timeSeconds,
            int gx, int gy)
        {
            int phase = (int)(IsoTileSpec.CellHash(gx, gy, 6100)
                & 3);
            int frame = (int)Math.Floor(timeSeconds / 0.160f);
            return ((frame + phase) % 4 + 4) % 4;
        }

        private static string AnimName(int gx, int gy,
            int material, string overlay)
        {
            int f = AnimFrameAt(0f, gx, gy);
            if (overlay != null
                && overlay.StartsWith("decal_foam_edge_"))
            {
                // decal_foam_edge_<dir>_<a|b> -> _f<frame> (single
                // dir only; multi-dir foam keeps static art).
                string[] parts = overlay.Split('_');
                if (parts.Length == 5 && parts[3].Length == 1)
                    return "decal_foam_edge_" + parts[3] + "_f" + f;
            }
            switch (material)
            {
                case WaterDeep: return "anim_water_deep_a_f" + f;
                case WaterShallow:
                    return "anim_water_shallow_a_f" + f;
                case MarshPool: return "anim_marsh_pool_a_f" + f;
                default: return null;
            }
        }

        /// <summary>Fix2 second decal layer, one per cell,
        /// deterministic by cell hash: cobble frame-breaker on
        /// 25-35% of cobble boundary cells (diamond-clipped at
        /// integration), tuft cluster on habitat cells in
        /// moisture clumps, corruption island/tendril on
        /// corrupted interior/front cells, wallfoot where soft
        /// ground meets a built neighbour (AO-suppressed
        /// cells), foundation/threshold on built cells meeting
        /// soft ground. Null = no decal (most cells).</summary>
        private static string DecalName(int gx, int gy,
            int material, TransitionPiece piece,
            Func<int, int, int> materialAt)
        {
            uint h = (uint)IsoTileSpec.CellHash(gx, gy, 6200 + material);
            float roll = (h & 0xffff) / 65535f;
            bool boundary = piece.Kind != TransitionKind.Interior
                && piece.DominantForeignMaterial >= 0;
            if (material == Cobble && boundary && roll < 0.30f)
                return "decal_cobble_frame_breaker_"
                    + VariantSuffix((int)((h >> 16) % 3));
            if (material == Corrupted)
            {
                if (boundary && roll < 0.45f)
                    return "decal_corruption_tendril_"
                        + (roll < 0.22f ? "a" : "b");
                if (!boundary && roll < 0.30f)
                    return "decal_corruption_island_"
                        + (roll < 0.15f ? "a" : "b");
                return null;
            }
            if (TuftHabitat(material,
                    piece.DominantForeignMaterial))
            {
                float clump = VisualKeyMap.PatchNoise(
                    gx + 0.5f, gy + 0.5f, 3.5f, 232);
                if (roll < 0.10f + 0.35f * clump * clump)
                    return "decal_tuft_cluster_"
                        + VariantSuffix((int)((h >> 16) & 3));
                return null;
            }
            // Built/soft contact decals (s5): direction toward
            // the first cardinal neighbour of the other class.
            for (int i = 0; i < 8; i += 2)
            {
                int nm = materialAt(
                    gx + IsoTileSpec.NeighbourDx[i],
                    gy + IsoTileSpec.NeighbourDy[i]);
                string dir = IsoTileSpec.NeighbourNames[i];
                if (IsSoft(material) && IsBuilt(nm) && roll < 0.6f)
                    return "decal_wallfoot_" + dir + "_a";
                if (IsBuilt(material) && IsSoft(nm))
                {
                    if (dir == "s" && roll < 0.5f)
                        return material == Packed
                            ? "decal_threshold_packed_s_a"
                            : "decal_threshold_stone_s_a";
                    if (dir == "w" && roll < 0.5f)
                        return "decal_threshold_stone_w_a";
                    if (roll < 0.35f)
                        return "decal_foundation_edge_" + dir
                            + "_a";
                }
            }
            return null;
        }

        /// <summary>Fix2 authored piece placement (pure;
        /// builder sampler supplies stream/road context).
        /// Returns a Ground piece/base name overriding the
        /// resolved sprite, or null. Single-facing pieces are
        /// never flipped by the builder. Authored coords are
        /// the WestMap/TiledWestMap prop/stream anchors:
        /// Briarford ford x~50.7 y-35..-28, Millow millrace
        /// x~-51.9 (intake north, outflow south, footbridge
        /// y-32..-28), wells and market stalls as listed.
        /// Field plough axis is per 8-cell block (s set vs
        /// t set); headland strip on field-block ends;
        /// cleansed scar heart on strong cleansed cells.</summary>
        public static string PieceNameFor(int gx, int gy,
            int material, int foreignMaterial, int roadClass,
            float streamDist, int streamKind)
        {
            // Wells / market stalls (authored prop cells).
            if ((gx == 39 && gy == -29) || (gx == 46 && gy == 25)
                || (gx == -39 && gy == -28))
                return "piece_well_apron_a";
            if ((gx == 44 && gy == -35) || (gx == 38 && gy == -34)
                || (gx == -47 && gy == -35)
                || (gx == -39 && gy == -36))
                return "piece_market_stall_wear_a";
            // Millrace (streamKind 1): race in channel, bank
            // revetment on cobble banks, bridge deck/approaches
            // at the footbridge gap, intake/outflow at ends.
            if (streamKind == 1 && streamDist <= 0.8f)
            {
                if (gy >= -32 && gy <= -29)
                    return "piece_bridge_deck_plank_a";
                if (gy >= -18) return "piece_millrace_intake_a";
                if (gy <= -43) return "piece_millrace_outflow_a";
                return "piece_millrace_race_a";
            }
            if (streamKind == 1 && streamDist <= 1.7f
                && material == Cobble)
            {
                if (gy >= -32 && gy <= -29)
                    return gx < -52
                        ? "piece_bridge_approach_sw_a"
                        : "piece_bridge_approach_se_a";
                return gx < -52
                    ? "piece_millrace_bank_sw_a"
                    : "piece_millrace_bank_se_a";
            }
            // Briarford ford: gravel approaches on both banks
            // of the authored crossing (road cells in channel
            // keep ford gravel surface via material override
            // in the builder sampler).
            if (streamKind == 0 && roadClass >= 0
                && streamDist > 0.8f && streamDist <= 1.7f
                && gx >= 47 && gx <= 54 && gy >= -35 && gy <= -28)
                return gx < 50 ? "piece_ford_approach_sw_a"
                    : "piece_ford_approach_se_a";
            if (material == Field)
            {
                // Headland: field cell at a block end (foreign
                // neighbour along the plough axis).
                if (foreignMaterial >= 0
                    && foreignMaterial != Field)
                {
                    uint hh = (uint)IsoTileSpec.CellHash(gx, gy, 6300);
                    if ((hh & 0xffff) / 65535f < 0.35f)
                        return "ground_field_headland_a";
                }
                int block = (int)(IsoTileSpec.CellHash(
                    gx >> 3, gy >> 3, 6310) & 1);
                if (block == 1)
                    return "ground_field_t_"
                        + VariantSuffix(VariantIndexAB(
                            gx, gy, material));
                return null;
            }
            if (material == Cleansed
                && VisualKeyMap.PatchNoise(gx, gy, 5f, 6400)
                    > 0.72f)
                return "ground_cleansed_scar_a";
            return null;
        }

        public static bool IsWater(int material)
        {
            return material == WaterDeep
                || material == WaterShallow
                || material == MarshPool;
        }

        public static bool IsRoad(int material)
        {
            return material >= RoadRegional && material <= RoadService;
        }

        private static bool IsBuilt(int material)
        {
            return material == Cobble || material == Marble
                || material == MarbleCracked
                || material == RoadRegional
                || material == RoadLocal
                || material == ShrineGround;
        }

        private static bool IsSoft(int material)
        {
            return material == Grass || material == GrassDry
                || material == Dirt || material == Packed
                || material == Field || material == Silt
                || material == Mud;
        }

        /// <summary>Resources paths (no extension) already in the
        /// project that satisfy a contract base name, in try order.
        /// Base tiles only: orientation-free. Empty = no alias;
        /// the builder then falls back to the legacy HD tile.
        /// Contract path Production256/Ground/&lt;name&gt; is always
        /// tried first by the loader, before these aliases.</summary>
        public static string[] LegacyAliases(string contractName)
        {
            if (contractName == null) return new string[0];
            // ground_<material>_<a|b> -> TIL_Env256Base<Mat>_<A|B>
            string env = null;
            if (contractName.EndsWith("_a")
                || contractName.EndsWith("_b"))
            {
                string mat = contractName.Substring(
                    0, contractName.Length - 2);
                string v = contractName.EndsWith("_a") ? "A" : "B";
                switch (mat)
                {
                    case "ground_grass": env = "BaseGrass"; break;
                    case "ground_dirt": env = "BaseDirt"; break;
                    case "ground_cobble": env = "BaseCobble"; break;
                    case "ground_marble": env = "BaseMarble"; break;
                    case "ground_marble_cracked":
                        env = "BaseMarbleCracked"; break;
                    case "ground_corrupted":
                        env = "BaseCorrupted"; break;
                    case "ground_cleansed":
                        env = "BaseCleansed"; break;
                    case "ground_water_deep":
                        env = "BaseWater"; break;
                }
                if (env != null)
                    return new[]
                    {
                        "Production/Tiles/TIL_Env256" + env + "_" + v
                    };
            }
            return new string[0];
        }

        /// <summary>Contract names that satisfy a missing contract
        /// name, in try order (integrator alias layer, 2026-12-27;
        /// the loader tries each in the atlas, then as a texture):
        ///  * concave -> convex piece at the same vertex (the art
        ///    pack's B-quarter corner serves both the convex cell,
        ///    foreign cardinals either side of the vertex, and the
        ///    concave cell, foreign diagonal beyond it; diagonal
        ///    se maps to convex dirs es, others are identical).
        ///  * _b -> _a where no b-variant was authored (most
        ///    transitions/decals), so boundary cells never lose
        ///    their transition to the variant roll.
        ///  * multi-dir decal/skirt/trim -> first-dir piece (art
        ///    strips are single-edge; a corner cell gets one
        ///    strip rather than none).
        /// Pure name logic; empty when no alias applies.</summary>
        public static string[] ContractAliases(string contractName)
        {
            if (contractName == null) return new string[0];
            var aliases = new System.Collections.Generic.List<string>();
            Action<string> add = delegate(string s)
            {
                if (s != null && s != contractName
                    && !aliases.Contains(s))
                    aliases.Add(s);
            };
            string concave = ConcaveToConvex(contractName);
            add(concave);
            // Reverse convex (hard centre, soft foreign on two
            // cardinals) is the same Wang quarter as reverse
            // concave (soft foreign diagonal only): the soft
            // quarter at the shared vertex. Only resolves when a
            // centre-dominant concave piece was generated for
            // this ordered pair (fix-round reverse art).
            string convexAsConcave = ConvexToConcave(contractName);
            add(convexAsConcave);
            add(VariantBToA(contractName));
            add(VariantBToA(concave));
            add(VariantBToA(convexAsConcave));
            string single = MultiDirToFirst(contractName);
            add(single);
            add(VariantBToA(single));
            return aliases.ToArray();
        }

        private static string VariantBToA(string name)
        {
            return name != null && name.EndsWith("_b")
                ? name.Substring(0, name.Length - 2) + "_a"
                : null;
        }

        private static string ConcaveToConvex(string name)
        {
            int i = name.IndexOf("_concave_",
                StringComparison.Ordinal);
            if (i < 0) return null;
            string tail = name.Substring(i + 9); // <dirs>_<v>
            int u = tail.LastIndexOf('_');
            if (u <= 0) return null;
            string dirs = tail.Substring(0, u);
            string variant = tail.Substring(u + 1);
            // First foreign diagonal decides the vertex.
            string diag = dirs.Length >= 2
                ? dirs.Substring(0, 2) : dirs;
            string convexDirs;
            switch (diag)
            {
                case "ne": convexDirs = "ne"; break;
                case "se": convexDirs = "es"; break;
                case "sw": convexDirs = "sw"; break;
                case "nw": convexDirs = "nw"; break;
                default: return null;
            }
            return name.Substring(0, i) + "_convex_"
                + convexDirs + "_" + variant;
        }

        private static string ConvexToConcave(string name)
        {
            int i = name.IndexOf("_convex_",
                StringComparison.Ordinal);
            if (i < 0) return null;
            string tail = name.Substring(i + 8); // <dirs>_<v>
            int u = tail.LastIndexOf('_');
            if (u <= 0) return null;
            string dirs = tail.Substring(0, u);
            string variant = tail.Substring(u + 1);
            string diag;
            switch (dirs)
            {
                case "ne": diag = "ne"; break;
                case "es": diag = "se"; break;
                case "sw": diag = "sw"; break;
                case "nw": diag = "nw"; break;
                default: return null;
            }
            return name.Substring(0, i) + "_concave_"
                + diag + "_" + variant;
        }

        private static string MultiDirToFirst(string name)
        {
            if (!name.StartsWith("decal_")
                && !name.StartsWith("skirt_")
                && !name.StartsWith("trim_"))
                return null;
            int u = name.LastIndexOf('_');
            if (u <= 0) return null;
            string variant = name.Substring(u + 1);
            string head = name.Substring(0, u);
            int u2 = head.LastIndexOf('_');
            if (u2 <= 0) return null;
            string dirs = head.Substring(u2 + 1);
            if (dirs.Length < 2) return null;
            for (int i = 0; i < dirs.Length; i++)
                if ("nesw".IndexOf(dirs[i]) < 0) return null;
            return head.Substring(0, u2 + 1) + dirs[0]
                + "_" + variant;
        }
    }
}
