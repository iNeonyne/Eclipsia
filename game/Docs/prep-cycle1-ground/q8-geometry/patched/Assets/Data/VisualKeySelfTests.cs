using System.Collections.Generic;
using Eclipsia.Core;

namespace Eclipsia.Data
{
    /// <summary>
    /// Pure headless checks for the candidate West visual mapping: every
    /// authored prop (Gate 1A + West) resolves to a candidate sprite key
    /// (no grey-quad fallbacks), houses/trees/crystals get their zone
    /// variants, tile choice follows zones (not Gate 1A rects), and the
    /// smallest containing zone wins over the west_wilds fallback.
    /// Returns failure strings; empty list = pass.
    /// </summary>
    public static class VisualKeySelfTests
    {
        public static List<string> RunAll()
        {
            var failures = new List<string>();
            LevelDef west = WestMapLevel.Build();
            LevelDef gate = Gate1ALevel.Build();

            // Coverage: no authored prop falls back to a grey quad.
            CheckCoverage(failures, west, "west");
            CheckCoverage(failures, gate, "gate1a");

            // Zone resolution: settlement beats full-bounds west_wilds.
            Expect(failures, "briarford centre zone",
                VisualKeyMap.ZoneIdAt(west.Zones, new Vec2(42f, -30f)),
                "briarford");
            Expect(failures, "millow centre zone",
                VisualKeyMap.ZoneIdAt(west.Zones, new Vec2(-42f, -30f)),
                "millow");
            Expect(failures, "corruption zone",
                VisualKeyMap.ZoneIdAt(west.Zones, new Vec2(-44f, 42f)),
                "corruption_front");
            Expect(failures, "wilds fallback zone",
                VisualKeyMap.ZoneIdAt(west.Zones, new Vec2(-60f, -60f)),
                "west_wilds");
            Expect(failures, "sanctuary zone",
                VisualKeyMap.ZoneIdAt(west.Zones, new Vec2(16f, 12f)),
                "sanctuary");

            // House variants per settlement.
            ExpectProp(failures, west, "house_briar_a", "prop_house_briarford");
            ExpectProp(failures, west, "house_millow_a", "prop_house_millow");
            ExpectProp(failures, west, "house_vey_a", "prop_house_veywatch");

            // Dead trees in graves/corruption, living trees on roads.
            ExpectProp(failures, west, "tree_graves_a", "prop_tree_dead");
            ExpectProp(failures, west, "tree_corruption_a", "prop_tree_dead");
            ExpectProp(failures, west, "tree_briar_a", "prop_tree");

            // Corruption crystals purple; Elyra/shrine-side crystals white.
            ExpectProp(failures, west, "crystal_corruption_a",
                "prop_crystal_corruption");
            ExpectProp(failures, west, "crater_heart",
                "prop_white_crystal_cluster");
            // Secret glints are the small 0.7u crystal, not the
            // 2.4u landmark cluster (crater_heart above).
            ExpectProp(failures, west, "crystal_graves_secret",
                "prop_white_crystal_secret");
            ExpectProp(failures, west, "marker_graves_secret",
                "prop_white_crystal_secret");
            // Scout-cache glint is the secret crystal, not a villager.
            ExpectProp(failures, west, "marker_ridge_scout_cache",
                "prop_white_crystal_secret");
            // Unknown marker must not substitute a cast sprite.
            if (VisualKeyMap.PropKeyFor(
                    new PropDef("marker_unknown_x",
                        new Rect2(0f, 0f, 0.5f, 0.5f), 0, false, false,
                        1f, "marker"), "briarford") != null)
                failures.Add("unknown marker substituted a sprite");

            // New West kinds + id-refined variants.
            ExpectProp(failures, west, "grave_a", "prop_grave");
            ExpectProp(failures, west, "signpost_briarford", "prop_signpost");
            ExpectProp(failures, west, "gate_aldenmere_vista", "prop_gate_marble");
            ExpectProp(failures, gate, Gate1ALevel.ResonanceGateId,
                "prop_gate_marble");
            ExpectProp(failures, west, "briar_fence_n_w", "prop_fence_wood");
            // Q-8: generic west_edge_n_0 deleted (corruption ridge
            // sub-props); wall read survives only on n_1/n_2.
            ExpectProp(failures, west, "west_edge_n_2_a", "prop_wall_marble");
            ExpectProp(failures, west, "west_edge_n_1_a", "prop_wall_marble");
            // Q-8 corruption-ridge crystals are purple, not Elyra-white.
            ExpectProp(failures, west, "west_edge_n_0_a",
                "prop_crystal_corruption");
            ExpectProp(failures, west, "west_edge_w_3_a",
                "prop_crystal_corruption");
            ExpectProp(failures, west, "crossing_a2_corruption_seal",
                "prop_crystal_corruption");
            ExpectProp(failures, west, "crystal_a2_a",
                "prop_crystal_corruption");
            ExpectProp(failures, west, "crystal_s2_tendril",
                "prop_crystal_corruption");
            ExpectProp(failures, west, "crystal_border_w3_a",
                "prop_crystal_corruption");
            // Q-8 lore markers resolve (no null/grey fallback).
            ExpectProp(failures, west, "marker_millow_road_lore",
                "prop_white_crystal_secret");
            ExpectProp(failures, west, "marker_south_memorial_lore",
                "prop_white_crystal_secret");
            ExpectProp(failures, west, "marker_veywatch_scout_lore",
                "prop_white_crystal_secret");
            // Q-8 crossing closures (marble-gate key for cordon/barrier
            // is labelled Q-2/Phase-B read debt, see INTEGRATION.md).
            ExpectProp(failures, west, "crossing_e1_cordon",
                "prop_gate_marble");
            ExpectProp(failures, west, "gate_s1_causeway_barrier",
                "prop_gate_marble");
            ExpectProp(failures, west, "crossing_s1_flood",
                "prop_corruption_pool");
            ExpectProp(failures, west, "crossing_s2_deep_marsh",
                "prop_corruption_pool");
            ExpectProp(failures, west, "crossing_e2_deep_marsh",
                "prop_corruption_pool");
            // Stalls are their own kind now (ids kept stable);
            // plain rubble stays rubble.
            ExpectProp(failures, west, "rubble_briar_stall_a",
                "prop_stall_market");
            ExpectProp(failures, west, "rubble_millow_stall_b",
                "prop_stall_market");
            ExpectProp(failures, west, "rubble_road_e_a",
                "prop_rubble");
            // Ch1 HD PASS prop kinds.
            ExpectProp(failures, west, "wagon_graves", "prop_wagon");
            ExpectProp(failures, west, "well_briarford", "prop_well");
            ExpectProp(failures, west, "bush_briarford_gate", "prop_bush");
            ExpectProp(failures, west, "marker_alba", "cast_alba");
            ExpectProp(failures, west, "marker_vey", "cast_vey");
            ExpectProp(failures, west, "marker_tomas", "cast_tomas");
            ExpectProp(failures, west, "marker_nia", "cast_nia");
            ExpectProp(failures, west, "marker_maren", "cast_maren");
            ExpectProp(failures, west, "pool_corruption_a",
                "prop_corruption_pool");
            ExpectProp(failures, west, "shrine_banner_road",
                "prop_sanctuary_shrine");

            // Tile choice by zone: sample each zone, require its signature
            // tile to appear and Gate-1A-only leakage to stay out.
            ExpectTileSeen(failures, "briarford", "tile_village_plaza");
            ExpectTileSeen(failures, "millow", "tile_field");
            ExpectTileSeen(failures, "banner_road", "tile_road");
            ExpectTileSeen(failures, "graves", "tile_graves_ground");
            ExpectTileSeen(failures, "corruption_front",
                "tile_corruption_ground");
            ExpectTileSeen(failures, "sanctuary", "tile_sanctuary_floor");
            ExpectTileSeen(failures, "crater", "tile_crater");
            // Same coordinates, different zone -> different tile family:
            // proves choice is zone-driven, not the old fixed rects.
            // Market core cell (slice A ellipse); the old 42,-30
            // cell is now the bent commercial street between the
            // green and market ellipses in both zones.
            string inBriarford = VisualKeyMap.TileKeyFor(
                "briarford", 42f, -33f);
            string inWilds = VisualKeyMap.TileKeyFor(
                "west_wilds", 42f, -33f);
            if (inBriarford == inWilds)
                failures.Add("tile choice not zone-driven at 42,-33: " +
                             inBriarford);
            // Road ribbon: centrelines read as road, off-line zone
            // fields do not (route readability, not zone checker).
            Expect(failures, "spine road tile",
                VisualKeyMap.TileKeyFor("banner_road", 42f, 0f),
                "tile_road");
            if (VisualKeyMap.TileKeyFor("banner_road", 24f, -18f)
                    == "tile_road")
                failures.Add("banner field off-ribbon reads as road");
            Expect(failures, "south road tile in wilds",
                VisualKeyMap.TileKeyFor("west_wilds", -18f, -38f),
                "tile_road");
            Expect(failures, "north road tile in wilds",
                VisualKeyMap.TileKeyFor("west_wilds", -42f, 10f),
                "tile_road");
            if (!VisualKeyMap.OnRoad(34f, 3f))
                failures.Add("shortcut desire line not on road ribbon");
            if (VisualKeyMap.OnRoad(24f, -18f))
                failures.Add("banner field wrongly on road ribbon");
            // Settlement plaza keeps its floor on the spine line.
            if (VisualKeyMap.TileKeyFor("briarford", 42f, -30f)
                    == "tile_road")
                failures.Add("Briarford plaza overridden by road ribbon");

            // Depth pass: NO checkerboard. In every zone the share
            // of adjacent tile pairs with different materials must
            // stay patch-like (<45%; parity checker = 100%), and
            // transition tiles must appear in natural zones.
            string[] zones = { "crater", "approach", "sanctuary",
                "clearing", "banner_road", "briarford", "millow",
                "veywatch", "aldenmere_approach", "graves",
                "corruption_front", "west_wilds" };
            for (int zi = 0; zi < zones.Length; zi++)
            {
                int diff = 0, pairs = 0;
                for (int gx = -40; gx < 40; gx++)
                for (int gy = -40; gy < 40; gy++)
                {
                    // Grass a/b/c/d + field are one material family
                    // (shared mean value, hash variant only).
                    string a = TileFamily(VisualKeyMap
                        .TileKeyFor(zones[zi], gx, gy));
                    if (a != TileFamily(VisualKeyMap
                            .TileKeyFor(zones[zi], gx + 1, gy))) diff++;
                    if (a != TileFamily(VisualKeyMap
                            .TileKeyFor(zones[zi], gx, gy + 1))) diff++;
                    pairs += 2;
                }
                if (diff > pairs * 0.45f)
                    failures.Add("zone " + zones[zi]
                        + " ground reads as checkerboard: "
                        + diff + "/" + pairs + " adjacent pairs differ");
            }
            ExpectTileSeen(failures, "west_wilds",
                "tile_grass_dirt_edge");
            ExpectTileSeen(failures, "briarford", "tile_stone");
            // Road shoulders: worn dirt between stone core and field.
            bool shoulder = false;
            for (int gy = -20; gy < 20 && !shoulder; gy++)
                shoulder = VisualKeyMap.TileKeyFor(
                    "banner_road", 43f, gy) == "tile_dirt_path";
            if (!shoulder)
                failures.Add("road shoulder dirt edge missing");

            // Map remake v2: watershed, hierarchy, districts,
            // battlefield chapters, ecotones. Exact samples were
            // probed against the authored fields; scans prove the
            // material appears in its district/chapter at all.
            // Layout wins: channels sit on the authored pool
            // watercourses (Briar x~50.7 east edge, millrace
            // x~-51.9 west edge), so ford paving exists only at
            // the authored ford gap y=-35..-28 and footbridge gap
            // y=-32..-28 -- never under the banner spine (42,-19),
            // south road or crater track.
            Expect(failures, "Briarford ford tile",
                VisualKeyMap.TileKeyFor("briarford", 50f, -32f),
                "tile_road");
            Expect(failures, "Millow footbridge tile",
                VisualKeyMap.TileKeyFor("millow", -52f, -31f),
                "tile_road");
            if (VisualKeyMap.StreamDistance(42f, -19f) < 5f)
                failures.Add("stream still under banner spine at 42,-19");
            if (VisualKeyMap.StreamDistance(-29f, -38f) < 10f)
                failures.Add("millrace still east of Millow/south road");
            if (VisualKeyMap.StreamDistance(-28f, -23f) < 10f)
                failures.Add("millrace still under crater-Millow track");
            // Channel reads as wet bed/shingle on every authored
            // pool reach, banks as mud/fringe (no water tile key
            // exists; never invent one).
            string[] channelZones = { "banner_road", "briarford",
                "briarford", "west_wilds", "west_wilds", "millow",
                "millow", "west_wilds" };
            float[,] channelCells = { { 50f, -12f }, { 50f, -25f },
                { 50f, -40f }, { 50f, -51f }, { -52f, -13f },
                { -52f, -24f }, { -52f, -37f }, { -52f, -47f } };
            for (int ci = 0; ci < channelZones.Length; ci++)
            {
                string channel = VisualKeyMap.TileKeyFor(
                    channelZones[ci], channelCells[ci, 0],
                    channelCells[ci, 1]);
                if (channel != "tile_crater" && channel != "tile_stone")
                    failures.Add("authored pool reach not wet bed at "
                        + channelCells[ci, 0] + "," + channelCells[ci, 1]
                        + ": " + channel);
                if (VisualKeyMap.StreamDistance(
                        channelCells[ci, 0], channelCells[ci, 1]) > 1f)
                    failures.Add("stream centreline off authored pool at "
                        + channelCells[ci, 0] + "," + channelCells[ci, 1]);
            }
            if (VisualKeyMap.StreamDistance(16f, 12f) < 5f)
                failures.Add("stream intrudes on sanctuary");
            // Secondary lanes (CH1-MAP-V2 centrelines): every lane
            // is on the road ribbon, and lane tiles draw inside
            // settlements without overriding district cores
            // (plaza/yard samples below).
            float[,] laneCells = { { 54f, -31f }, { 59f, -29f },
                { 38f, -28f }, { 42f, -46f }, { -42f, -35f },
                { -42f, -47f }, { -35f, -29f }, { -34f, -38f },
                { -51f, -31f }, { 53f, 16f }, { 6f, -26f },
                { 7f, -50f },
                // Slice A settlement graph closure: commercial,
                // south desire, service alleys, Millow service,
                // Veywatch primary/chapel/postern/barracks,
                // shrine link, processional, pilgrim, scavenger.
                { 44f, -31f }, { 41f, -40f }, { 41f, -37f },
                { -49f, -26f }, { -42f, -37f }, { 43f, 29f },
                { 40f, 35f }, { 38f, 33f }, { 47f, 30f },
                { 40f, -6f }, { 16f, 12f }, { 28f, 17f },
                { -17f, 40f },
                // P0 lane-through-prop reroutes: spine bend east
                // of rubble, ford bend north of plot wall, south
                // desire west of house, mill service east of
                // sluice, barracks service east of well, pilgrim
                // yard lane, ridge bend north-west of tree.
                { 42f, -18f }, { 52f, -30f }, { 40f, -41f },
                { -49f, -28f }, { 48f, 27f }, { 27f, 17f },
                { 51f, 15f } };
            for (int li = 0; li < laneCells.GetLength(0); li++)
                if (!VisualKeyMap.OnRoad(
                        laneCells[li, 0], laneCells[li, 1]))
                    failures.Add("secondary lane not on road ribbon at "
                        + laneCells[li, 0] + "," + laneCells[li, 1]);
            string fordLane = VisualKeyMap.TileKeyFor(
                "west_wilds", 55f, -31f);
            if (fordLane != "tile_dirt_path" && fordLane != "tile_road")
                failures.Add("ford lane east bank not lane tile: "
                    + fordLane);
            string westLane = VisualKeyMap.TileKeyFor(
                "briarford", 37f, -36f);
            if (westLane != "tile_dirt_path" && westLane != "tile_stone")
                failures.Add("Briarford west lane not lane tile: "
                    + westLane);
            string primaryLane = VisualKeyMap.TileKeyFor(
                "millow", -42f, -35f);
            if (primaryLane != "tile_dirt_path"
                    && primaryLane != "tile_stone")
                failures.Add("Millow primary lane not lane tile: "
                    + primaryLane);
            string ridgeLane = VisualKeyMap.TileKeyFor(
                "west_wilds", 53f, 16f);
            if (ridgeLane != "tile_dirt_path" && ridgeLane != "tile_road")
                failures.Add("Veywatch ridge lane not lane tile: "
                    + ridgeLane);
            // Hierarchy: regional ribbon is wider than a desire line.
            if (!VisualKeyMap.OnRoad(43.3f, 0f))
                failures.Add("regional spine shoulder not on road");
            if (VisualKeyMap.OnRoad(36.5f, 3f))
                failures.Add("desire line reads as wide as regional road");
            // Districts.
            ExpectTileSeen(failures, "briarford", "tile_field");
            Expect(failures, "Briarford plaza tile",
                VisualKeyMap.TileKeyFor("briarford", 42f, -31f),
                "tile_village_plaza");
            Expect(failures, "Millow core tile",
                VisualKeyMap.TileKeyFor("millow", -48f, -30f),
                "tile_village_plaza");
            Expect(failures, "Millow field tile",
                VisualKeyMap.TileKeyFor("millow", -34f, -21f),
                "tile_field");
            // Lush margin follows the millrace to Millow's west
            // bank (not the old east fence); Briarford orchard
            // ground sits east of the Briar stream.
            // South margin cell: the rerouted mill service lane
            // now occupies the old -49,-30 probe cell.
            string millraceMargin = VisualKeyMap.TileKeyFor(
                "millow", -49f, -34f);
            if (millraceMargin != "tile_grass_dirt_edge"
                    && millraceMargin != "tile_field")
                failures.Add("west millrace margin not lush: "
                    + millraceMargin);
            if (TileFamily(VisualKeyMap.TileKeyFor(
                    "briarford", 55f, -34f)) != "grass")
                failures.Add("orchard east bank not field grass");
            Expect(failures, "Veywatch shrine precinct tile",
                VisualKeyMap.TileKeyFor("veywatch", 48f, 34f),
                "tile_sanctuary_floor");
            ExpectTileSeen(failures, "veywatch", "tile_stone");
            // Battlefield chapters: remains pocket core, quiet boss
            // arena centre (no corruption tile under telegraphs),
            // corruption only at causeway/clearing edges.
            // (Off the north memorial desire lane at x=6.)
            Expect(failures, "graves pocket tile",
                VisualKeyMap.TileKeyFor("graves", 3f, -32f),
                "tile_graves_ground");
            Expect(failures, "boss arena quiet tile",
                VisualKeyMap.TileKeyFor("clearing", 0f, 27f),
                "tile_crater");
            ExpectTileSeen(failures, "causeway",
                "tile_grass_corruption_edge");
            ExpectTileSeen(failures, "clearing",
                "tile_grass_corruption_edge");
            ExpectTileSeen(failures, "approach", "tile_grass_dirt_edge");
            // Ecotone: corruption veins south of the front rect.
            bool vein = false;
            for (int gx = -56; gx < -28 && !vein; gx++)
            for (int gy = 18; gy < 26 && !vein; gy++)
                vein = VisualKeyMap.TileKeyFor(
                    "west_wilds", gx, gy)
                    == "tile_grass_corruption_edge";
            if (!vein)
                failures.Add("corruption ecotone missing south of front");

            // Slice A: bent regional centrelines (bend cells on
            // ribbon, old straight spine shoulder off it), desire
            // narrowed to 0.8 half-width, junction aprons, scar /
            // marsh fields, district cores, grass patch variants.
            float[,] bendCells = { { 41f, -14f }, { 25f, -40f },
                { -43f, 0f }, { -16f, 44f }, { 34f, 13f },
                { -17f, -16f }, { 27f, 38f } };
            for (int bi = 0; bi < bendCells.GetLength(0); bi++)
                if (!VisualKeyMap.OnRoad(
                        bendCells[bi, 0], bendCells[bi, 1]))
                    failures.Add("bent centreline not on road ribbon at "
                        + bendCells[bi, 0] + "," + bendCells[bi, 1]);
            if (VisualKeyMap.OnRoad(45f, 0f))
                failures.Add("old straight spine shoulder still on road");
            // Chapel desire x=40.3: centre 0.5 away on, 1.0 away
            // off (old 1.05 half-width would still be on).
            if (!VisualKeyMap.OnRoad(40.3f, 34.5f))
                failures.Add("chapel desire centreline not on road");
            if (VisualKeyMap.OnRoad(40.8f, 34.5f))
                failures.Add("desire line not narrowed to 0.8");
            // Apron-only cells: west of the Aldenmere avenue
            // foot (-32,44), beyond the regional ribbon, and
            // ford gravel inside the ford gap, off the lane.
            string apron = VisualKeyMap.TileKeyFor(
                "west_wilds", -35f, 44f);
            if (apron != "tile_dirt_path" && apron != "tile_stone"
                    && apron != "tile_grass_road_edge")
                failures.Add("junction apron missing at -35,44: "
                    + apron);
            string fordApron = VisualKeyMap.TileKeyFor(
                "briarford", 50f, -34f);
            if (fordApron != "tile_dirt_path"
                    && fordApron != "tile_grass_road_edge")
                failures.Add("ford apron not gravel in gap: "
                    + fordApron);
            string scar = VisualKeyMap.TileKeyFor(
                "banner_road", 30f, -2f);
            if (scar != "tile_dirt_path" && scar != "tile_stone"
                    && scar != "tile_grass_dirt_edge")
                failures.Add("battlefield scar ellipse missing: "
                    + scar);
            string marsh = VisualKeyMap.TileKeyFor(
                "west_wilds", 46f, -52f);
            if (marsh != "tile_dirt_path"
                    && marsh != "tile_grass_dirt_edge")
                failures.Add("SE marsh wet ellipse missing: " + marsh);
            string millYard = VisualKeyMap.TileKeyFor(
                "millow", -47f, -27f);
            if (millYard != "tile_dirt_path"
                    && millYard != "tile_stone")
                failures.Add("Millow mill yard missing: " + millYard);
            string scoutYard = VisualKeyMap.TileKeyFor(
                "veywatch", 38f, 29f);
            if (scoutYard != "tile_dirt_path"
                    && scoutYard != "tile_stone")
                failures.Add("Veywatch scout yard missing: "
                    + scoutYard);
            if (VisualKeyMap.TileKeyFor("veywatch", 44f, 29f)
                    == "tile_road")
                failures.Add("Veywatch parade overridden by primary lane");
            string processional = VisualKeyMap.TileKeyFor(
                "sanctuary", 16f, 12f);
            if (processional != "tile_stone"
                    && processional != "tile_sanctuary_floor")
                failures.Add("sanctuary processional not worn stone: "
                    + processional);
            // Grass variants form patches, not per-cell hash:
            // variant changes along a wilds row stay sparse.
            int variantChanges = 0;
            string prevGrass = null;
            for (int gx = -60; gx < 60; gx++)
            {
                string t = VisualKeyMap.TileKeyFor(
                    "west_wilds", gx, -60f);
                if (prevGrass != null && t != prevGrass)
                    variantChanges++;
                prevGrass = t;
            }
            if (variantChanges > 40)
                failures.Add("grass variants not patch-coherent: "
                    + variantChanges + " changes along 120 cells");

            // Determinism (streaming seams must agree).
            if (VisualKeyMap.TileKeyFor("millow", -42f, -30f) !=
                VisualKeyMap.TileKeyFor("millow", -42f, -30f))
                failures.Add("tile choice not deterministic");

            return failures;
        }

        private static string TileFamily(string key)
        {
            return key != null && (key.StartsWith("tile_grass")
                    && key != "tile_grass_dirt_edge"
                    && key != "tile_grass_road_edge"
                    && key != "tile_grass_corruption_edge"
                    || key == "tile_field")
                ? "grass" : key;
        }

        private static void CheckCoverage(List<string> failures,
            LevelDef level, string label)
        {
            for (int i = 0; i < level.Props.Count; i++)
            {
                PropDef prop = level.Props[i];
                string zoneId = VisualKeyMap.ZoneIdAt(
                    level.Zones, prop.Footprint.Center);
                string key = VisualKeyMap.PropKeyFor(prop, zoneId);
                if (key == null)
                    failures.Add(label + " prop has no candidate sprite: " +
                                 prop.Id + " kind=" + prop.Kind);
            }
        }

        private static void ExpectProp(List<string> failures, LevelDef level,
            string propId, string expectedKey)
        {
            for (int i = 0; i < level.Props.Count; i++)
            {
                PropDef prop = level.Props[i];
                if (prop.Id != propId) continue;
                string zoneId = VisualKeyMap.ZoneIdAt(
                    level.Zones, prop.Footprint.Center);
                Expect(failures, "prop " + propId,
                    VisualKeyMap.PropKeyFor(prop, zoneId), expectedKey);
                return;
            }
            failures.Add("prop not found: " + propId);
        }

        private static void ExpectTileSeen(List<string> failures,
            string zoneId, string expectedKey)
        {
            for (int gx = -60; gx < 60; gx += 3)
            for (int gy = -60; gy < 60; gy += 3)
                if (VisualKeyMap.TileKeyFor(zoneId, gx, gy) == expectedKey)
                    return;
            failures.Add("zone " + zoneId + " never uses tile " + expectedKey);
        }

        private static void Expect(List<string> failures, string what,
            string actual, string expected)
        {
            if (actual != expected)
                failures.Add(what + ": expected " + expected +
                             ", got " + (actual ?? "null"));
        }
    }
}
