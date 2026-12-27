using System;
using System.Collections.Generic;
using Eclipsia.Core;
using Eclipsia.Core.Terrain;

namespace Eclipsia.Data
{
    /// <summary>
    /// Pure headless checks for the ground overhaul material field:
    /// legacy-key -> material coverage, deterministic weighted
    /// variants (patch coherence, no checkerboard), neighbour
    /// transition resolution + contract naming, overlay/skirt
    /// hooks, road hierarchy surfaces, legacy-alias fallback, and a
    /// whole-West-map merged-group simulation (renderer budget:
    /// groups per 32x32 chunk, never per-tile). Returns failure
    /// strings; empty list = pass.
    /// </summary>
    public static class GroundFieldSelfTests
    {
        public static List<string> RunAll()
        {
            var failures = new List<string>();
            CheckMaterialMapping(failures);
            CheckVariants(failures);
            CheckTransitions(failures);
            CheckBoundaryOwnership(failures);
            CheckOverlaysAndSkirt(failures);
            CheckRoadHierarchy(failures);
            CheckComposition(failures);
            CheckAliases(failures);
            CheckFix2Hooks(failures);
            CheckWestMapGroups(failures);
            return failures;
        }

        private static void Expect(List<string> failures, string what,
                                   object got, object want)
        {
            if (!object.Equals(got, want))
                failures.Add(what + ": got " + got + ", want " + want);
        }

        private static void CheckMaterialMapping(List<string> failures)
        {
            // Every legacy key TileKeyFor can return maps to a
            // real material (19 keys, ProductionArt.EnvPivots).
            string[] keys =
            {
                "tile_stone", "tile_stone_b", "tile_dirt_path",
                "tile_dirt_path_b", "tile_crater", "tile_grass",
                "tile_grass_b", "tile_grass_c", "tile_grass_d",
                "tile_grass_dirt_edge", "tile_grass_road_edge",
                "tile_grass_corruption_edge", "tile_road",
                "tile_sanctuary_floor", "tile_sanctuary_floor_b",
                "tile_village_plaza", "tile_graves_ground",
                "tile_corruption_ground", "tile_field",
            };
            for (int i = 0; i < keys.Length; i++)
                if (GroundField.MaterialFor(keys[i], -1)
                        == GroundField.Unknown)
                    failures.Add("legacy key unmapped: " + keys[i]);
            Expect(failures, "fringe centre is grass",
                GroundField.MaterialFor("tile_grass_dirt_edge", -1),
                GroundField.Grass);
            Expect(failures, "unknown key stays unknown",
                GroundField.MaterialFor("tile_nope", -1),
                GroundField.Unknown);
            // Road ribbon surface wins over dirt/stone legacy keys,
            // district-core marble keeps its material.
            Expect(failures, "regional surface",
                GroundField.MaterialFor("tile_road", 0),
                GroundField.RoadRegional);
            Expect(failures, "desire surface",
                GroundField.MaterialFor("tile_dirt_path", 2),
                GroundField.RoadDesire);
            Expect(failures, "service surface",
                GroundField.MaterialFor("tile_stone", 3),
                GroundField.RoadService);
            Expect(failures, "marble core yields to no ribbon",
                GroundField.MaterialFor("tile_sanctuary_floor", 1),
                GroundField.Marble);
            // Material names are unique + contract-safe.
            var seen = new HashSet<string>();
            for (int m = 1; m < GroundField.MaterialCount; m++)
            {
                string n = GroundField.MaterialName(m);
                if (!seen.Add(n))
                    failures.Add("duplicate material name: " + n);
                if (n != n.ToLowerInvariant() || n.Contains(" "))
                    failures.Add("material name not contract-safe: " + n);
            }
        }

        private static void CheckVariants(List<string> failures)
        {
            // Deterministic + weighted proportions + patch coherence
            // over a 128x128 field. A checkerboard/parity variant
            // rule scores same-neighbour 0.0 and fails here; an
            // independent per-cell weighted roll scores ~0.38.
            int[] counts = new int[4];
            int same = 0, pairs = 0;
            for (int gy = -64; gy < 64; gy++)
            for (int gx = -64; gx < 64; gx++)
            {
                int v = GroundField.VariantIndex(
                    gx, gy, GroundField.Grass);
                if (v != GroundField.VariantIndex(
                        gx, gy, GroundField.Grass))
                    failures.Add("variant not deterministic at "
                        + gx + "," + gy);
                counts[v]++;
                if (GroundField.VariantIndex(gx + 1, gy,
                        GroundField.Grass) == v) same++;
                if (GroundField.VariantIndex(gx, gy + 1,
                        GroundField.Grass) == v) same++;
                pairs += 2;
            }
            float total = 128f * 128f;
            float[] want = { 0.55f, 0.25f, 0.12f, 0.08f };
            for (int v = 0; v < 4; v++)
            {
                float share = counts[v] / total;
                if (Math.Abs(share - want[v]) > 0.09f)
                    failures.Add("variant " + v + " share " + share
                        + " outside weight band " + want[v]);
            }
            float sameRate = same / (float)pairs;
            if (sameRate < 0.70f)
                failures.Add("variant same-neighbour rate " + sameRate
                    + " < 0.70 (checkerboard/speckle regression)");
            // Different materials decorrelate (no shared patch map
            // stamped across every surface).
            int agree = 0;
            for (int gy = -32; gy < 32; gy++)
            for (int gx = -32; gx < 32; gx++)
                if (GroundField.VariantIndex(gx, gy, GroundField.Grass)
                    == GroundField.VariantIndex(gx, gy, GroundField.Dirt))
                    agree++;
            if (agree / (64f * 64f) > 0.75f)
                failures.Add("grass/dirt variant fields too correlated");
            // A/B transition variant is also patch-coherent.
            int sameAb = 0, pairsAb = 0;
            for (int gy = -32; gy < 32; gy++)
            for (int gx = -32; gx < 32; gx++)
            {
                int v = GroundField.VariantIndexAB(
                    gx, gy, GroundField.Grass);
                if (GroundField.VariantIndexAB(gx + 1, gy,
                        GroundField.Grass) == v) sameAb++;
                pairsAb++;
            }
            if (sameAb / (float)pairsAb < 0.60f)
                failures.Add("A/B variant same-neighbour rate too low");
        }

        // Synthetic material field: centre grass, neighbours set by
        // a mask of dirt directions (IsoTileSpec order).
        private static GroundField.GroundCellPlan PlanForMask(
            int dirtMask)
        {
            Func<int, int, int> materialAt = delegate(int x, int y)
            {
                for (int i = 0; i < 8; i++)
                    if (x == IsoTileSpec.NeighbourDx[i]
                        && y == IsoTileSpec.NeighbourDy[i])
                        return (dirtMask & (1 << i)) != 0
                            ? GroundField.Dirt : GroundField.Grass;
                return GroundField.Grass;
            };
            // Raw mask contract (no boundary ownership): piece
            // naming for every neighbour mask.
            return GroundField.Resolve(0, 0, "tile_grass", GroundField.Grass,
                                       materialAt, null, false);
        }

        private static string StripVariant(string name)
        {
            return name == null ? null
                : name.Substring(0, name.Length - 2);
        }

        private static void CheckTransitions(List<string> failures)
        {
            // Bit order N,NE,E,SE,S,SW,W,NW.
            var interior = PlanForMask(0);
            Expect(failures, "interior kind", interior.Kind,
                TransitionKind.Interior);
            Expect(failures, "interior has no transition",
                interior.Transition256, null);
            if (!interior.Base256.StartsWith("ground_grass_"))
                failures.Add("interior base name: " + interior.Base256);
            Expect(failures, "interior base A fallback",
                interior.Base256A, "ground_grass_a");

            Expect(failures, "edge east name",
                StripVariant(PlanForMask(1 << 2).Transition256),
                "trans_grass_dirt_edge_e");
            Expect(failures, "edge north name",
                StripVariant(PlanForMask(1 << 0).Transition256),
                "trans_grass_dirt_edge_n");
            Expect(failures, "convex north+east name",
                StripVariant(PlanForMask((1 << 0) | (1 << 2))
                    .Transition256),
                "trans_grass_dirt_convex_ne");
            Expect(failures, "concave NE diagonal name",
                StripVariant(PlanForMask(1 << 1).Transition256),
                "trans_grass_dirt_concave_ne");
            Expect(failures, "opposite N+S name",
                StripVariant(PlanForMask((1 << 0) | (1 << 4))
                    .Transition256),
                "trans_grass_dirt_opposite_ns");
            Expect(failures, "peninsula N+E+S name",
                StripVariant(PlanForMask(
                    (1 << 0) | (1 << 2) | (1 << 4)).Transition256),
                "trans_grass_dirt_peninsula_nes");
            var island = PlanForMask(0xff);
            Expect(failures, "island kind", island.Kind,
                TransitionKind.Island);
            Expect(failures, "island name has no dirs",
                StripVariant(island.Transition256),
                "trans_grass_dirt_island");

            // Canonical piece + flips must reconstruct the exact
            // mask for every one of the 256 neighbour masks: the
            // canonical name's foreign dirs are the canonical
            // mask's foreign bits, and flipping the canonical mask
            // by FlipX/FlipY yields the reduced mask. (Flip perms
            // are TerrainTransition's; re-derived here from
            // CanonicalMask so a naming drift fails loudly.)
            for (int mask = 0; mask < 256; mask++)
            {
                var plan = PlanForMask(mask);
                if (plan.Kind == TransitionKind.Interior) continue;
                int sameMask = (~mask) & 0xff;
                int reduced = TerrainTransition.ReduceMask(sameMask);
                bool fx, fy;
                int canonical = TerrainTransition.CanonicalMask(
                    reduced, out fx, out fy);
                if (plan.FlipX != fx || plan.FlipY != fy)
                    failures.Add("flip flags drift at mask " + mask);
                string wantDirs = GroundField.ForeignDirs(
                    canonical, plan.Kind);
                string canonicalName = plan.Canonical256
                    ?? plan.Transition256;
                string wantName = "trans_grass_dirt_"
                    + KindWord(plan.Kind)
                    + (plan.Kind == TransitionKind.Island
                        ? "" : "_" + wantDirs);
                if (StripVariant(canonicalName) != wantName)
                    failures.Add("canonical name drift at mask "
                        + mask + ": " + canonicalName
                        + " want " + wantName + "_<v>");
            }

            // Multi-material: dominant foreign wins, flagged.
            Func<int, int, int> multi = delegate(int x, int y)
            {
                if (x == 1 && y == 0) return GroundField.Dirt;
                if (x == 0 && y == 1) return GroundField.Cobble;
                if (x == -1 && y == 0) return GroundField.Cobble;
                return GroundField.Grass;
            };
            var multiPlan = GroundField.Resolve(
                0, 0, "tile_grass", GroundField.Grass, multi, null,
                false);
            Expect(failures, "multi-material flagged",
                multiPlan.IsMultiMaterial, true);
            Expect(failures, "dominant foreign is cobble (2 vs 1)",
                multiPlan.ForeignMaterial, GroundField.Cobble);
        }

        private static string KindWord(TransitionKind kind)
        {
            switch (kind)
            {
                case TransitionKind.Edge: return "edge";
                case TransitionKind.ConvexCorner: return "convex";
                case TransitionKind.ConcaveCorner: return "concave";
                case TransitionKind.OppositeEdges: return "opposite";
                case TransitionKind.Peninsula: return "peninsula";
                default: return "island";
            }
        }

        private static void CheckBoundaryOwnership(
            List<string> failures)
        {
            // Exactly one side owns each boundary segment, for
            // every cardinal/diagonal direction and a spread of
            // pairs/positions (both-sided stripes and neither-
            // side gaps are both failures).
            int[,] pairs =
            {
                { GroundField.Grass, GroundField.Dirt },
                { GroundField.Dirt, GroundField.Cobble },
                { GroundField.Grass, GroundField.WaterDeep },
                { GroundField.Grass, GroundField.Corrupted },
                { GroundField.Marble, GroundField.MarbleCracked },
                { GroundField.Cleansed, GroundField.Corrupted },
            };
            int reverseOwned = 0, segments = 0;
            for (int pi = 0; pi < pairs.GetLength(0); pi++)
            for (int gy = -20; gy < 20; gy++)
            for (int gx = -20; gx < 20; gx++)
            for (int dir = 0; dir < 8; dir++)
            {
                int a = pairs[pi, 0], b = pairs[pi, 1];
                int nx = gx + IsoTileSpec.NeighbourDx[dir];
                int ny = gy + IsoTileSpec.NeighbourDy[dir];
                int opp = (dir + 4) % 8;
                bool aOwns = GroundField.OwnsBoundary(
                    gx, gy, a, b, dir);
                bool bOwns = GroundField.OwnsBoundary(
                    nx, ny, b, a, opp);
                if (aOwns == bOwns)
                    failures.Add("boundary ownership not exclusive"
                        + " pair " + a + "/" + b + " at " + gx
                        + "," + gy + " dir " + dir);
                if (failures.Count > 20) return;
                segments++;
                // Reverse = harder material paints the piece.
                bool hardOwns = GroundField.Softness(a)
                    <= GroundField.Softness(b) ? bOwns : aOwns;
                if (hardOwns) reverseOwned++;
            }
            // Reverse tongues exist but stay the minority.
            float reverseShare = reverseOwned / (float)segments;
            if (reverseShare < 0.05f || reverseShare > 0.45f)
                failures.Add("reverse-owned boundary share "
                    + reverseShare + " outside 0.05..0.45");
            // Straight grass|dirt boundary: owned side varies in
            // runs along the boundary (tongues), never every cell.
            Func<int, int, int> half = delegate(int x, int y)
            {
                return x < 0 ? GroundField.Grass : GroundField.Dirt;
            };
            int grassPaints = 0, dirtPaints = 0;
            for (int gy = -30; gy < 30; gy++)
            {
                var g = GroundField.Resolve(-1, gy, "tile_grass",
                    GroundField.Grass, half, null);
                var d = GroundField.Resolve(0, gy, "tile_dirt_path",
                    GroundField.Dirt, half, null);
                bool gTrans = g.Transition256 != null;
                bool dTrans = d.Transition256 != null;
                // Per-segment exclusivity is asserted above.
                // Both cells may paint in a row when one owns
                // the cardinal segment and the other a diagonal
                // vertex (corner+edge = tongue, not stripe);
                // neither may paint only if both lost every
                // segment, and facing Edge pieces (the stripe
                // case) must never co-occur.
                if (!gTrans && !dTrans)
                    failures.Add("straight boundary row " + gy
                        + " paints neither side");
                if (g.Kind == TransitionKind.Edge
                    && d.Kind == TransitionKind.Edge)
                    failures.Add("straight boundary row " + gy
                        + " facing edge pieces (stripe)");
                if (gTrans) grassPaints++;
                if (dTrans) dirtPaints++;
                if (failures.Count > 20) return;
            }
            if (grassPaints == 0 || dirtPaints == 0)
                failures.Add("straight boundary has no tongues: "
                    + "grass " + grassPaints + " dirt " + dirtPaints);
            // Anti-checker: no two adjacent distinctive (c/d)
            // variants of the same material in a uniform field.
            Func<int, int, int> dirtField = delegate(int x, int y)
            {
                return GroundField.Dirt;
            };
            for (int gy = -32; gy < 32; gy++)
            for (int gx = -32; gx < 32; gx++)
            {
                int v = GroundField.Resolve(gx, gy,
                    "tile_dirt_path", GroundField.Dirt,
                    dirtField, null).Variant;
                if (v < 2) continue;
                int ve = GroundField.Resolve(gx + 1, gy,
                    "tile_dirt_path", GroundField.Dirt,
                    dirtField, null).Variant;
                int vn = GroundField.Resolve(gx, gy + 1,
                    "tile_dirt_path", GroundField.Dirt,
                    dirtField, null).Variant;
                if (ve >= 2 || vn >= 2)
                    failures.Add("distinctive variants adjacent at "
                        + gx + "," + gy);
                if (failures.Count > 20) return;
            }
            // Reverse convex aliases to reverse concave quarter.
            Expect(failures, "reverse convex alias",
                GroundField.ContractAliases(
                    "trans_dirt_grass_convex_ne_a")[0],
                "trans_dirt_grass_concave_ne_a");
        }

        private static void CheckOverlaysAndSkirt(List<string> failures)
        {
            // Watershed materials: channel -> water, natural bank
            // -> silt, leat bank keeps stone, ford paving keeps road.
            Expect(failures, "channel is water",
                GroundField.MaterialAtCell("tile_crater", -1, 0.4f, 0),
                GroundField.WaterDeep);
            Expect(failures, "natural bank is silt",
                GroundField.MaterialAtCell("tile_dirt_path", -1, 1.2f, 0),
                GroundField.Silt);
            Expect(failures, "leat bank keeps cobble",
                GroundField.MaterialAtCell("tile_stone", -1, 1.2f, 1),
                GroundField.Cobble);
            Expect(failures, "ford paving keeps road",
                GroundField.MaterialAtCell("tile_road", 1, 0.4f, 0),
                GroundField.RoadLocal);
            Expect(failures, "shelf top is marble",
                GroundField.MaterialAtCell("tile_grass", -1, 9f,
                    -1, 12, 56, 1),
                GroundField.Marble);
            Expect(failures, "shelf west flank is cracked",
                GroundField.MaterialAtCell("tile_stone", -1, 9f,
                    -1, 5, 56, 1),
                GroundField.MarbleCracked);
            Expect(failures, "shelf rect at band 0 stays grass",
                GroundField.MaterialAtCell("tile_grass", -1, 9f,
                    -1, 12, 56, 0),
                GroundField.Grass);
            Expect(failures, "dry crater stays ash",
                GroundField.MaterialAtCell("tile_crater", -1, 9f, -1),
                GroundField.Ash);

            // Foam: water centre, silt bank east.
            var foam = GroundField.Resolve(
                0, 0, "tile_crater", GroundField.WaterDeep,
                delegate(int x, int y)
                {
                    return x == 1 && y == 0
                        ? GroundField.Silt : GroundField.WaterDeep;
                }, null);
            Expect(failures, "foam edge name",
                StripVariant(foam.Overlay256), "decal_foam_edge_e");
            Expect(failures, "water base A fallback",
                foam.Base256A, "ground_water_deep_a");

            // Contact AO suppression (fix2): grass centre,
            // cobble east paints a built-foreign transition
            // tongue, so AO over it is suppressed (was the
            // black inset frame). AO kept case is in
            // CheckFix2Hooks (raised neighbour, interior).
            var ao = GroundField.Resolve(0, 0, "tile_grass", GroundField.Grass,
                delegate(int x, int y)
                {
                    return x == 1 && y == 0
                        ? GroundField.Cobble : GroundField.Grass;
                }, null);
            if (ao.Overlay256 != null && ao.Overlay256
                    .StartsWith("decal_contact_ao"))
                failures.Add("AO not suppressed over cobble "
                    + "tongue: " + ao.Overlay256);

            // Corruption front: grass centre, corrupted north.
            var front = GroundField.Resolve(0, 0, "tile_grass", GroundField.Grass,
                delegate(int x, int y)
                {
                    return x == 0 && y == 1
                        ? GroundField.Corrupted : GroundField.Grass;
                }, null);
            Expect(failures, "corruption front name",
                StripVariant(front.Overlay256),
                "decal_corruption_front_n");

            // Road kerb: regional centre, grass south+west.
            var kerb = GroundField.Resolve(0, 0, "tile_road", GroundField.RoadRegional,
                delegate(int x, int y)
                {
                    return (x == 0 && y == -1) || (x == -1 && y == 0)
                        ? GroundField.Grass
                        : GroundField.RoadRegional;
                }, null);
            Expect(failures, "road kerb name",
                StripVariant(kerb.Overlay256),
                "decal_road_edge_regional_sw");
            Expect(failures, "road base name",
                kerb.Base256A, "ground_road_regional_a");

            // Skirt/trim: band 1 centre, band 0 south.
            var skirt = GroundField.Resolve(0, 0, "tile_grass", GroundField.Grass,
                delegate(int x, int y) { return GroundField.Grass; },
                delegate(int x, int y)
                {
                    return x == 0 && y == -1 ? 0 : 1;
                });
            Expect(failures, "skirt name",
                StripVariant(skirt.Skirt256), "skirt_grass_s");
            Expect(failures, "trim name",
                StripVariant(skirt.Trim256), "trim_grass_s");
            // Flat ground: no skirt/trim.
            var flat = GroundField.Resolve(0, 0, "tile_grass", GroundField.Grass,
                delegate(int x, int y) { return GroundField.Grass; },
                delegate(int x, int y) { return 0; });
            Expect(failures, "flat has no skirt", flat.Skirt256, null);
            Expect(failures, "flat has no cliff mesh",
                flat.CliffMesh.ToString(), "False");

            // Q-2 cliff-mesh: corrupted raised cell (band 2,
            // band 0 south) suppresses skirt/trim names and
            // records mask (S = neighbour index 4) + drop 2.
            var cliff = GroundField.Resolve(0, 0, "tile_crater",
                GroundField.Corrupted,
                delegate(int x, int y)
                { return GroundField.Corrupted; },
                delegate(int x, int y)
                {
                    return x == 0 && y == -1 ? 0 : 2;
                });
            Expect(failures, "corrupted cliff mesh on",
                cliff.CliffMesh.ToString(), "True");
            Expect(failures, "corrupted skirt suppressed",
                cliff.Skirt256, null);
            Expect(failures, "corrupted trim suppressed",
                cliff.Trim256, null);
            Expect(failures, "corrupted cliff mask S",
                cliff.CliffEdgeMask.ToString(), "16");
            Expect(failures, "corrupted cliff drop",
                cliff.CliffDropBands.ToString(), "2");
            // Grass raised cell keeps skirt/trim (unchanged).
            Expect(failures, "grass no cliff mesh",
                skirt.CliffMesh.ToString(), "False");
            // Rollback flag restores legacy names.
            GroundField.UseCliffMeshForCorrupted = false;
            var rolled = GroundField.Resolve(0, 0, "tile_crater",
                GroundField.Corrupted,
                delegate(int x, int y)
                { return GroundField.Corrupted; },
                delegate(int x, int y)
                {
                    return x == 0 && y == -1 ? 0 : 1;
                });
            GroundField.UseCliffMeshForCorrupted = true;
            Expect(failures, "rollback skirt name",
                StripVariant(rolled.Skirt256),
                "skirt_corrupted_s");
            Expect(failures, "rollback cliff mesh off",
                rolled.CliffMesh.ToString(), "False");
        }

        private static void CheckRoadHierarchy(List<string> failures)
        {
            // Authored centrelines (VisualKeyMap): banner spine
            // x~42 regional, crater-exit lane y=3.5 local, shrine
            // link y=-6 desire, Briarford service alley y~-36.5.
            Expect(failures, "spine is regional",
                VisualKeyMap.RoadClassAt(42f, 0f), 0);
            Expect(failures, "crater lane is local",
                VisualKeyMap.RoadClassAt(8f, 3f), 1);
            Expect(failures, "shrine link is desire",
                VisualKeyMap.RoadClassAt(40f, -6f), 2);
            Expect(failures, "off-road is -1",
                VisualKeyMap.RoadClassAt(0f, -20f), -1);
            // Hierarchy surfaces are distinct keys, rankable by
            // name alone (grayscale ranking is art QC).
            var surfaces = new HashSet<string>();
            for (int cls = 0; cls <= 3; cls++)
            {
                int mat = GroundField.MaterialFor("tile_road", cls);
                if (!surfaces.Add(GroundField.BaseName(mat, 0)))
                    failures.Add("road surface key collision class "
                        + cls);
            }
            // Stream kinds: Briar stream natural, millrace leat.
            Expect(failures, "briar stream natural",
                VisualKeyMap.StreamKindAt(50f, -20f), 0);
            Expect(failures, "millrace is leat",
                VisualKeyMap.StreamKindAt(-52f, -24f), 1);
            Expect(failures, "dry land stream -1",
                VisualKeyMap.StreamKindAt(0f, -20f), -1);
        }

        private static void CheckAliases(List<string> failures)
        {
            Expect(failures, "grass a alias",
                GroundField.LegacyAliases("ground_grass_a")[0],
                "Production/Tiles/TIL_Env256BaseGrass_A");
            Expect(failures, "cobble b alias",
                GroundField.LegacyAliases("ground_cobble_b")[0],
                "Production/Tiles/TIL_Env256BaseCobble_B");
            // c/d variants and transitions have no alias: builder
            // falls back to variant a, then legacy HD.
            Expect(failures, "grass c no alias",
                GroundField.LegacyAliases("ground_grass_c").Length, 0);
            Expect(failures, "transition no alias (orientation "
                + "unverified)",
                GroundField.LegacyAliases(
                    "trans_grass_dirt_edge_e_a").Length, 0);
            Expect(failures, "packed no alias yet",
                GroundField.LegacyAliases("ground_packed_a").Length, 0);
            // Contract aliases (integrator layer): concave cell
            // uses the convex corner piece at the same vertex
            // (diagonal se -> convex dirs es), missing _b falls
            // to _a, multi-dir decals fall to the first-dir strip.
            Expect(failures, "concave NE alias",
                GroundField.ContractAliases(
                    "trans_grass_dirt_concave_ne_a")[0],
                "trans_grass_dirt_convex_ne_a");
            Expect(failures, "concave SE alias",
                GroundField.ContractAliases(
                    "trans_grass_dirt_concave_se_b")[0],
                "trans_grass_dirt_convex_es_b");
            Expect(failures, "concave SE b->a alias",
                GroundField.ContractAliases(
                    "trans_grass_dirt_concave_se_b")[2],
                "trans_grass_dirt_convex_es_a");
            Expect(failures, "transition b->a alias",
                GroundField.ContractAliases(
                    "trans_grass_cobble_edge_e_b")[0],
                "trans_grass_cobble_edge_e_a");
            Expect(failures, "multi-dir kerb alias",
                GroundField.ContractAliases(
                    "decal_road_edge_regional_sw_a")[0],
                "decal_road_edge_regional_s_a");
            Expect(failures, "base a has no contract alias",
                GroundField.ContractAliases("ground_grass_a").Length,
                0);
        }

        // Fix round 2 causal composition: one dominant field
        // per place, marble only as plaza/court accent, dirt
        // aprons not rectangles, roads/water preserved. Sample
        // cells are authored district centres / known slab
        // scatter; whole-window shares are measured by the
        // benchmark rendered-field dump, not asserted here.
        private static void CheckComposition(List<string> failures)
        {
            Func<string, int, float, int, int, int, int, int> at =
                delegate(string legacy, int road, float stream,
                    int kind, int x, int y, int band)
                {
                    return GroundField.MaterialAtCell(legacy, road,
                        stream, kind, x, y, band);
                };
            // Briarford market plaza core stays marble; a marble
            // slab in south housing becomes grass.
            Expect(failures, "briarford plaza core marble",
                at("tile_village_plaza", -1, 9f, -1, 42, -33, 0),
                GroundField.Marble);
            Expect(failures, "briarford housing slab grass",
                at("tile_village_plaza", -1, 9f, -1, 44, -39, 0),
                GroundField.Grass);
            Expect(failures, "briarford garden field grass",
                at("tile_field", -1, 9f, -1, 35, -30, 0),
                GroundField.Grass);
            // Millow yards are packed; west marble band is grass;
            // furrow dirt in the east blocks is field.
            Expect(failures, "millow grain yard packed",
                at("tile_dirt_path", -1, 9f, -1, -42, -30, 0),
                GroundField.Packed);
            Expect(failures, "millow marble band grass",
                at("tile_village_plaza", -1, 9f, -1, -46, -34, 0),
                GroundField.Grass);
            Expect(failures, "millow furrow dirt field",
                at("tile_dirt_path", -1, 9f, -1, -34, -34, 0),
                GroundField.Field);
            // Veywatch parade cobble, precinct marble.
            Expect(failures, "veywatch parade cobble",
                at("tile_village_plaza", -1, 9f, -1, 44, 29, 0),
                GroundField.Cobble);
            Expect(failures, "veywatch precinct marble",
                at("tile_village_plaza", -1, 9f, -1, 50, 35, 0),
                GroundField.Marble);
            // Sanctuary court solid marble, rim grass.
            Expect(failures, "sanctuary court cobble marble",
                at("tile_stone", -1, 9f, -1, 14, 13, 1),
                GroundField.Marble);
            Expect(failures, "sanctuary rim marble grass",
                at("tile_sanctuary_floor", -1, 9f, -1, 21, 17, 0),
                GroundField.Grass);
            // Clearing arena ash; graves pocket graves soil;
            // corruption core corrupted (grass recipe cell).
            Expect(failures, "clearing arena dirt ash",
                at("tile_dirt_path", -1, 9f, -1, 0, 27, 2),
                GroundField.Ash);
            Expect(failures, "graves pocket grass graves",
                at("tile_grass", -1, 9f, -1, 6, -34, 0),
                GroundField.Graves);
            Expect(failures, "corruption core grass corrupted",
                at("tile_grass", -1, 9f, -1, -48, 44, 0),
                GroundField.Corrupted);
            // Roads and water are never composed away, even
            // inside a district core / marsh.
            Expect(failures, "desire line preserved in plaza",
                at("tile_dirt_path", 2, 9f, -1, 42, -33, 0),
                GroundField.RoadDesire);
            Expect(failures, "ford channel is ford gravel",
                at("tile_road", 1, 0.4f, 0, 50, -31, 0),
                GroundField.FordGravel);
            Expect(failures, "channel water preserved",
                at("tile_crater", -1, 0.4f, 0, 50, -40, 0),
                GroundField.WaterDeep);
            // Wilds cobble scatter far from roads is grass
            // unless a coherent rocky patch (sampled cell is
            // outside the outcrop field, seed 831).
            Expect(failures, "wilds cobble scatter grass",
                at("tile_stone", -1, 9f, -1, 20, -14, 0),
                GroundField.Grass);
        }

        private static void CheckFix2Hooks(List<string> failures)
        {
            // Shrine material appended, never renumbered.
            Expect(failures, "shrine material id",
                GroundField.ShrineGround, 25);
            Expect(failures, "shrine base name",
                GroundField.BaseName(GroundField.ShrineGround, 0),
                "ground_shrine_ground_a");
            Expect(failures, "sanctuary shrine apron",
                GroundField.MaterialAtCell("tile_stone", -1, 9f,
                    -1, 18, 14, 1),
                GroundField.ShrineGround);
            // AO suppression: dirt centre, cobble east, dirt
            // owns the boundary (transition foreign cobble,
            // built) => overlay null. Interior dirt with cobble
            // neighbour beyond ownership... raw resolve
            // (ownership off) keeps the transition, so use a
            // grass centre whose foreign is cobble but piece
            // is interior via same-material neighbours except
            // diagonal: AO only from cardinals, so instead
            // verify suppression directly on the owned case
            // and presence when foreign is not built (dirt
            // centre, packed east: no AO at all) plus AO on a
            // raised-neighbour soft cell (band hook).
            var suppressed = GroundField.Resolve(0, 0,
                "tile_dirt_path", GroundField.Dirt,
                delegate(int x, int y)
                {
                    return x == 1 && y == 0
                        ? GroundField.Cobble : GroundField.Dirt;
                }, null, false);
            if (suppressed.Overlay256 != null
                && suppressed.Overlay256.StartsWith(
                    "decal_contact_ao"))
                failures.Add("AO not suppressed over built "
                    + "tongue: " + suppressed.Overlay256);
            var raised = GroundField.Resolve(0, 0, "tile_grass",
                GroundField.Grass,
                delegate(int x, int y)
                {
                    return GroundField.Grass;
                },
                delegate(int x, int y)
                {
                    return x == 1 && y == 0 ? 1 : 0;
                }, false);
            Expect(failures, "AO kept at raised neighbour",
                StripVariant(raised.Overlay256),
                "decal_contact_ao_e");
            // Tuft habitat deny-list.
            if (GroundField.TuftHabitat(GroundField.Marble, -1))
                failures.Add("tufts allowed on marble");
            if (!GroundField.TuftHabitat(GroundField.Grass, -1))
                failures.Add("tufts denied on grass interior");
            if (GroundField.TuftHabitat(GroundField.Grass,
                    GroundField.Marble))
                failures.Add("tufts allowed vs marble foreign");
            if (GroundField.TuftHabitat(GroundField.Corrupted,
                    -1))
                failures.Add("tufts allowed on corrupted");
            // Anim hook: frame range + phase spread + names.
            var phases = new HashSet<int>();
            for (int gx = 0; gx < 16; gx++)
            {
                int f = GroundField.AnimFrameAt(0f, gx, 0);
                if (f < 0 || f > 3)
                    failures.Add("anim frame out of range " + f);
                phases.Add(f);
            }
            if (phases.Count < 2)
                failures.Add("anim phase does not spread");
            var water = GroundField.Resolve(3, 4, "tile_crater",
                GroundField.WaterDeep,
                delegate(int x, int y)
                {
                    return GroundField.WaterDeep;
                }, null);
            if (water.Anim256 == null
                || !water.Anim256.StartsWith("anim_water_deep_a_f"))
                failures.Add("water anim name: " + water.Anim256);
            // Piece placement anchors.
            Expect(failures, "millrace race piece",
                GroundField.PieceNameFor(-52, -36,
                    GroundField.WaterDeep, -1, -1, 0.4f, 1),
                "piece_millrace_race_a");
            Expect(failures, "footbridge deck piece",
                GroundField.PieceNameFor(-52, -30,
                    GroundField.WaterDeep, -1, 1, 0.4f, 1),
                "piece_bridge_deck_plank_a");
            Expect(failures, "well apron piece",
                GroundField.PieceNameFor(39, -29,
                    GroundField.Marble, -1, -1, 9f, -1),
                "piece_well_apron_a");
            Expect(failures, "ford approach piece",
                GroundField.PieceNameFor(48, -31,
                    GroundField.RoadLocal, -1, 1, 1.2f, 0),
                "piece_ford_approach_sw_a");
            // Frame-breaker rate on cobble boundary cells
            // stays in the 25-35% band (hash roll < 0.30).
            int breaker = 0, cells = 0;
            for (int gy = 0; gy < 40; gy++)
            for (int gx = 0; gx < 40; gx++)
            {
                var plan = GroundField.Resolve(gx, gy,
                    "tile_stone", GroundField.Cobble,
                    delegate(int x, int y)
                    {
                        return x % 2 == 0
                            ? GroundField.Cobble
                            : GroundField.Grass;
                    }, null, false);
                cells++;
                if (plan.Decal256 != null && plan.Decal256
                        .StartsWith("decal_cobble_frame_breaker"))
                    breaker++;
            }
            float rate = (float)breaker / cells;
            if (rate < 0.15f || rate > 0.45f)
                failures.Add("frame-breaker rate " + rate
                    + " outside 25-35% band (hash tolerance)");
        }

        private static void CheckWestMapGroups(List<string> failures)
        {
            // Whole-map simulation with the builder's exact sampler
            // logic: every cell resolves, legacy fallback always
            // exists, and merged groups (distinct primary name per
            // 32x32 chunk at ground sorting) stay far below per-tile
            // renderer counts. Bound is measured, not aspirational:
            // see report; headroom for art landing.
            LevelDef west = WestMapLevel.Build();
            Rect2 b = west.GroundBounds;
            var legacyCache = new Dictionary<long, string>();
            var materialCache = new Dictionary<long, int>();
            Func<int, int, string> legacyAt = delegate(int x, int y)
            {
                long key = ((long)(x + 512) << 32) | (uint)(y + 512);
                string legacy;
                if (legacyCache.TryGetValue(key, out legacy))
                    return legacy;
                string zone = VisualKeyMap.ZoneIdAt(
                    west.Zones, new Vec2(x + 0.5f, y + 0.5f));
                legacy = VisualKeyMap.TileKeyFor(zone, x, y);
                legacyCache[key] = legacy;
                return legacy;
            };
            Func<int, int, int> bandAt = delegate(int x, int y)
            {
                int band = 0;
                var centre = new Vec2(x + 0.5f, y + 0.5f);
                for (int i = 0; i < west.Terraces.Count; i++)
                {
                    Terrace t = west.Terraces[i];
                    if (t.Band > band && t.Rect.Contains(centre))
                        band = t.Band;
                }
                return band;
            };
            Func<int, int, int> materialAt = delegate(int x, int y)
            {
                long key = ((long)(x + 512) << 32) | (uint)(y + 512);
                int mat;
                if (materialCache.TryGetValue(key, out mat)) return mat;
                // Builder parity (fix round 2): composition is
                // coord-aware, so the simulation must pass cell
                // coords + terrace band exactly as
                // GreyboxLevelBuilder.GroundSampler does.
                mat = GroundField.MaterialAtCell(legacyAt(x, y),
                    VisualKeyMap.RoadClassAt(x, y),
                    VisualKeyMap.StreamDistance(x, y),
                    VisualKeyMap.StreamKindAt(x, y),
                    x, y, bandAt(x, y));
                materialCache[key] = mat;
                return mat;
            };

            var groups = new HashSet<string>();
            var legacyGroups = new HashSet<string>();
            var currentGroups = new HashSet<string>();
            var atlasGroups = new HashSet<string>();
            var kinds = new Dictionary<TransitionKind, int>();
            int cells = 0, transitions = 0, overlays = 0, on256 = 0;
            for (int gy = (int)Math.Floor(b.Y); gy < b.MaxY; gy++)
            for (int gx = (int)Math.Floor(b.X); gx < b.MaxX; gx++)
            {
                string legacy = legacyAt(gx, gy);
                var plan = GroundField.Resolve(gx, gy, legacy,
                    materialAt(gx, gy), materialAt, bandAt);
                cells++;
                if (plan.Material == GroundField.Unknown)
                    failures.Add("west cell unknown material at "
                        + gx + "," + gy + " key " + legacy);
                if (plan.LegacyKey == null || plan.Base256A == null)
                    failures.Add("west cell missing fallback at "
                        + gx + "," + gy);
                int n;
                kinds.TryGetValue(plan.Kind, out n);
                kinds[plan.Kind] = n + 1;
                if (plan.Kind != TransitionKind.Interior)
                    transitions++;
                if (plan.Overlay256 != null) overlays++;
                string chunk = (gx >> 5) + "_" + (gy >> 5);
                string primary = plan.Transition256 ?? plan.Base256;
                groups.Add(chunk + "|" + primary);
                legacyGroups.Add(chunk + "|" + legacy);
                // Atlas scenario: every 256 name shares one texture,
                // so groups collapse to chunk x sorting (ground).
                atlasGroups.Add(chunk + "|atlas");
                // Current-art scenario (builder fallback today):
                // transition art not landed, base a/b aliases for 8
                // materials landed, everything else legacy HD.
                string current;
                if (plan.Transition256 == null
                    && GroundField.LegacyAliases(
                        plan.Base256).Length > 0)
                { current = plan.Base256; on256++; }
                else if (plan.Transition256 == null
                    && GroundField.LegacyAliases(
                        plan.Base256A).Length > 0)
                { current = plan.Base256A; on256++; }
                else current = "legacy:" + legacy;
                currentGroups.Add(chunk + "|" + current);
                if (failures.Count > 20) return; // fail fast, readable
            }
            if (cells < 1000)
                failures.Add("west simulation too few cells: " + cells);
            // Transitions must actually occur (neighbour resolution
            // is live on the real map, not just synthetic masks).
            // Measured 2026-12-27: 9684/16384 transition cells -
            // TileKeyFor patch fields boundary almost everywhere,
            // which is why the atlas is mandatory, not optional.
            if (transitions < cells / 20)
                failures.Add("too few transition cells: "
                    + transitions + "/" + cells);
            if (overlays == 0)
                failures.Add("no overlay cells on west map");
            // Renderer budget, measured 2026-12-27 over the whole
            // 128x128 map (16 chunks): legacy 180 groups, current
            // art 260, all-art-unpacked 4050, all-art-atlas 16.
            // Bounds below carry headroom, not aspiration.
            if (atlasGroups.Count > 32)
                failures.Add("atlas groups " + atlasGroups.Count
                    + " > 32 for whole map");
            if (currentGroups.Count > legacyGroups.Count * 2)
                failures.Add("current-art groups "
                    + currentGroups.Count + " > 2x legacy "
                    + legacyGroups.Count);
            if (on256 < cells / 8)
                failures.Add("too few cells on landed 256 bases: "
                    + on256 + "/" + cells);
            // Unpacked all-art must stay documented-dangerous: if
            // this ever drops near legacy, the atlas warning in
            // GroundMerger.Flush can be retired deliberately.
            if (groups.Count < legacyGroups.Count * 4)
                failures.Add("unpacked groups unexpectedly low: "
                    + groups.Count + " vs legacy "
                    + legacyGroups.Count
                    + " - re-measure atlas requirement");
        }
    }
}
