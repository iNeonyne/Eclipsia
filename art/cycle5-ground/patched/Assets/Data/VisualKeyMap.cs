using System;
using System.Collections.Generic;
using Eclipsia.Core;

namespace Eclipsia.Data
{
    /// <summary>
    /// Candidate visual-key choice for props/tiles: pure data ->
    /// sprite-key mapping, no UnityEngine, so the whole West map's
    /// candidate coverage is headless-testable (VisualKeySelfTests).
    /// GreyboxLevelBuilder turns keys into sprites via ProductionArt;
    /// every authored West/Gate 1A prop must resolve to a candidate key
    /// (no placeholder/grey fallback).
    ///
    /// Tile choice is by authored ZONE (smallest containing zone wins, so
    /// the full-bounds west_wilds fallback never shadows a settlement),
    /// replacing the old hard-coded Gate 1A rects. Prop choice is by kind,
    /// refined by zone/id where the West needs variants: houses differ per
    /// settlement, trees are dead in graves/corruption, corruption
    /// crystals are PURPLE (white crystals are Elyra's alone), stalls are
    /// their own blocking kind, fences are recognised by id. Secret
    /// crystal glints use the small prop_white_crystal_secret key (0.7u);
    /// landmark white clusters stay prop_white_crystal_cluster (2.4u). Collision, footprints, bands and
    /// foot-Y sorting are authored data and are never touched here.
    /// </summary>
    public static class VisualKeyMap
    {
        /// <summary>Smallest-area zone containing the point, or "" if none.
        /// Deterministic: ties keep the first authored zone.</summary>
        public static string ZoneIdAt(IList<ZoneDef> zones, Vec2 point)
        {
            if (zones == null) return "";
            string best = "";
            float bestArea = float.MaxValue;
            for (int i = 0; i < zones.Count; i++)
            {
                ZoneDef z = zones[i];
                if (!z.Rect.Contains(point)) continue;
                float area = z.Rect.W * z.Rect.H;
                if (area < bestArea) { bestArea = area; best = z.Id; }
            }
            return best;
        }

        /// <summary>Candidate ground-tile sprite key for one 1x1 ground
        /// cell in a zone. Deterministic pure function of (zone, gx, gy):
        /// streaming seams/reloads agree on both sides of a border.
        ///
        /// MAP REMAKE v2 (landform-first, settlement-and-natural-world
        /// standard): ground reading is authored as a watershed + route
        /// hierarchy + district/chapter fields over the existing zone
        /// rects, not as one recipe per rect.
        ///  * Watershed (layout wins, CH1-MAP-V2): ground channels
        ///    follow the authored pool watercourses in WestMapLevel
        ///    exactly. Briar stream rises in the NE hills, runs south
        ///    down Briarford's east edge (pool_briar_stream_*,
        ///    centreline x~50.7) through the authored ford gap
        ///    y=-35..-28 (ford lane y~-31, green west bank / orchard
        ///    east bank) into the SE marsh (pool_briar_marsh) and out
        ///    south. West stream runs south into Millow's millrace
        ///    along the village's WEST edge (pool_millow_stream_* /
        ///    pool_millrace_*, centreline x~-51.9), under the
        ///    footbridge gap y=-32..-28, then south past the fields.
        ///    No stream crosses the banner spine, south road, north
        ///    road or crater-Millow track, so no ford paving exists
        ///    there. There is NO water tile key
        ///    in ProductionArt (checked 2026-12-26: 19 tile keys, none
        ///    water/stream/pond), so the channel reads with existing
        ///    keys only: dark wet bed (tile_crater) + shingle patches
        ///    (tile_stone), mud banks (tile_dirt_path; revetted stone
        ///    on the engineered leat), riparian fringe
        ///    (tile_grass_dirt_edge / bright grass). Ford crossings get
        ///    road-stone paving. A real water tile is an art ticket;
        ///    inventing a key here would render magenta.
        ///  * Road hierarchy (slice A): regional spine/south/north/
        ///    Aldenmere/sanctuary-east centrelines bend between
        ///    fixed gates/POIs/stair feet; local tracks bend around
        ///    landform; settlement ribbon graphs close inside
        ///    Briarford/Millow/Veywatch with bent commercial/grain/
        ///    primary lanes, residential/east/SE/chapel/postern
        ///    desire lines and 0.8-half-width service alleys behind
        ///    housing/stalls/barracks/mill. Local/regional ribbons
        ///    yield to district-core floors (green/market/hearth,
        ///    grain/mill yards, parade/scout yards); desire/service
        ///    draw through faintly. Junction aprons flare route
        ///    meetings and the ford/footbridge crossings only.
        ///  * Battlefield three chapters: exposed approach (crater
        ///    exit/approach/banner fields: worn stone-dirt, quiet lane,
        ///    grass reclaim growing toward the sanctuary), remains
        ///    pocket (graves ellipse: graves ground core, ecotone rim,
        ///    desire spurs from the south road), corruption boss
        ///    approach (causeway cracks -> clearing arena: quiet scorch
        ///    centre for telegraphs, corruption veins only at the rim
        ///    and north wall).
        ///  * Settlement districts: Briarford market green / plaza /
        ///    hearth row / orchard east of the stream / south housing;
        ///    Millow mill + lush millrace margin on the west bank /
        ///    threshing yard / alternating-furrow field blocks east
        ///    and south; Veywatch stone yard / shrine precinct /
        ///    service lane. District fields use zone-relative position
        ///    only, never exact prop coords (props move independently).
        ///  * Ecotones, not rect swaps: corruption veins bleed south
        ///    of the corruption front, crater scorch rings into reclaim
        ///    grass, graves/Aldenmere/stream banks all grade through
        ///    transition tiles.</summary>
        // Road classes: 0 regional, 1 local, 2 desire line,
        // 3 service route (backs of buildings; narrowest worn lane).
        private const int RoadRegional = 0;
        private const int RoadLocal = 1;
        private const int RoadDesire = 2;
        private const int RoadService = 3;

        // Authored road centrelines (ground units): ax, ay, bx, by,
        // class. Environmental directive slice A (candidate): every
        // regional/local centreline bends between its fixed
        // endpoints (gates/POIs/stair feet unchanged); settlement
        // ribbon graphs close with bent internal lanes, desire
        // lines and service alleys instead of the old straight
        // Briarford x=37 / Millow x=-42 lanes. Engineered axis
        // segments remain only where construction made them
        // straight (causeway, clearing/crater axes, footbridge
        // deck, shrine link, memorial entries).
        // P0 lane-through-prop fix: centrelines bend AROUND
        // blocking prop footprints (props are map-data owned and
        // never moved for a lane); validate_west_map.py samples
        // every centreline and fails on any sample inside a
        // blocking footprint interior, except declared termini
        // where a desire/service lane ends at a wagon/stall/well
        // face (wagon_graves, stall_pilgrim_camp, well_veywatch).
        private static readonly float[,] RoadSegments =
        {
            { 42f, -22f, 41.2f, -14f, RoadRegional }, // banner spine Briarford<->Veywatch (bent, gates fixed)
            { 41.2f, -14f, 42.8f, -6f, RoadRegional },
            { 42.8f, -6f, 41.4f, 2f, RoadRegional },
            { 41.4f, 2f, 42.6f, 8f, RoadRegional },
            { 42.6f, 8f, 42f, 13f, RoadRegional },
            { 42f, 13f, 42.6f, 17.8f, RoadRegional }, // east around rubble_road_e_a
            { 42.6f, 17.8f, 42f, 24f, RoadRegional },
            { 24f, 13f, 29f, 12.2f, RoadRegional }, // sanctuary east leg -> spine (bent)
            { 29f, 12.2f, 34f, 13.8f, RoadRegional },
            { 34f, 13.8f, 38f, 12.6f, RoadRegional },
            { 38f, 12.6f, 42f, 13f, RoadRegional },
            { -30f, -38f, -22f, -39.2f, RoadRegional }, // south road Millow->graves->Briarford (bent)
            { -22f, -39.2f, -14f, -37.2f, RoadRegional },
            { -14f, -37.2f, -6f, -38f, RoadRegional },
            { -6f, -38f, 0f, -38.8f, RoadRegional },
            { 0f, -38.8f, 8f, -37.4f, RoadRegional },
            { 8f, -37.4f, 18f, -38f, RoadRegional },
            { 18f, -38f, 25f, -39.3f, RoadRegional },
            { 25f, -39.3f, 32f, -38f, RoadRegional },
            { -42f, -19f, -40.8f, -10f, RoadRegional }, // north road Millow->corruption (bent)
            { -40.8f, -10f, -43.2f, 0f, RoadRegional },
            { -43.2f, 0f, -42f, 8f, RoadRegional },
            { -42f, 8f, -40.9f, 16f, RoadRegional },
            { -40.9f, 16f, -43f, 24f, RoadRegional },
            { -43f, 24f, -42f, 30f, RoadRegional },
            { -42f, 30f, -41f, 33f, RoadRegional },
            { -32f, 44f, -24f, 43.2f, RoadRegional }, // Aldenmere avenue (near-straight) + existing bend
            { -24f, 43.2f, -16f, 44.7f, RoadRegional },
            { -16f, 44.7f, -8f, 43.6f, RoadRegional },
            { -8f, 43.6f, 0f, 44f, RoadRegional },
            { 0f, 44f, 2f, 44f, RoadRegional },
            { 35f, 32.5f, 31f, 34.8f, RoadLocal }, // Veywatch -> Aldenmere (bent)
            { 31f, 34.8f, 27.5f, 38.5f, RoadLocal },
            { 27.5f, 38.5f, 23f, 40.5f, RoadLocal },
            { 23f, 40.5f, 21.8f, 41.6f, RoadLocal }, // south of signpost_alden_junction
            { 21.8f, 41.6f, 20.5f, 44f, RoadLocal },
            { 2f, 44f, 9f, 45.2f, RoadLocal }, // vista checkpoint road
            { 9f, 45.2f, 16f, 47.5f, RoadLocal },
            { 0f, 34.5f, 0f, 44f, RoadLocal }, // clearing drop landing road
            { -8.5f, -8.5f, -13f, -11f, RoadLocal }, // crater SW breach -> Millow (bent)
            { -13f, -11f, -17.5f, -16.5f, RoadLocal },
            { -17.5f, -16.5f, -22f, -18f, RoadLocal },
            { -22f, -18f, -26f, -22.5f, RoadLocal },
            { -26f, -22.5f, -30f, -24f, RoadLocal },
            { 1f, 3.5f, 15f, 3.5f, RoadLocal }, // crater exit -> approach
            { 15f, 3.5f, 15f, 8f, RoadLocal }, // approach -> sanctuary stairs
            { 9.3f, 16f, 1.2f, 16f, RoadLocal }, // causeway (gate west face)
            { 1.2f, 16f, 1.2f, 24f, RoadLocal }, // clearing stairs + arena axis
            { 42f, -6f, 38.5f, -6f, RoadDesire }, // shrine link spine -> shrine
            { 38.5f, -6f, 34.8f, 2.5f, RoadDesire }, // shrine shortcut desire line
            { 34.8f, 2.5f, 30f, 8f, RoadDesire },
            { 30f, 8f, 28.9f, 8.4f, RoadDesire }, // south of bush_banner_hedge_a
            { 28.9f, 8.4f, 26.85f, 9.6f, RoadDesire }, // south of bush_sanct_east_a
            { 26.85f, 9.6f, 26.95f, 11.2f, RoadDesire }, // gap between stair wall and bush
            { 26.95f, 11.2f, 27f, 12.8f, RoadDesire },
            { 15f, 8f, 16.5f, 12f, RoadDesire }, // sanctuary processional desire
            { 16.5f, 12f, 16.8f, 14.8f, RoadDesire },
            { 19.5f, 13f, 24f, 13f, RoadDesire }, // sanctuary processional east desire
            { 26.6f, 13f, 26.9f, 15.2f, RoadDesire }, // pilgrim desire west of bush_sanct_east_b, east of stair wall
            { 26.9f, 15.2f, 26.9f, 17.2f, RoadDesire }, // through wall_pilgrim_yard west gap
            { 26.9f, 17.2f, 29.5f, 17.3f, RoadDesire }, // stall_pilgrim_camp south face (terminus)
            { -16f, 44f, -17f, 40f, RoadDesire }, // scavenger desire
            { -17f, 40f, -17.5f, 37.5f, RoadDesire },
            { 6f, -38f, 6f, -34f, RoadDesire }, // graves pocket spur (shrine)
            { 6f, -38f, 9.5f, -41.5f, RoadDesire }, // graves spur, declared terminus at wagon_graves
            { -42f, 8f, -30f, 8f, RoadDesire }, // north road -> wilds spire
            { -42f, 30f, -44f, 42f, RoadDesire }, // corruption secret path
            { 42f, -22f, 41f, -26.5f, RoadLocal }, // Briarford commercial: gate->green->market->ford->orchard
            { 41f, -26.5f, 42f, -30f, RoadLocal },
            { 42f, -30f, 44.5f, -31f, RoadLocal },
            { 44.5f, -31f, 50.5f, -31.5f, RoadLocal },
            { 50.5f, -31.5f, 52f, -30.6f, RoadLocal }, // ford->orchard north around wall_orchard_plot
            { 52f, -30.6f, 52.8f, -29.2f, RoadLocal }, // through plot-wall north gap
            { 52.8f, -29.2f, 54.5f, -29.4f, RoadLocal },
            { 54.5f, -29.4f, 56.6f, -29.9f, RoadLocal }, // north of orchard-bank stair wall
            { 56.6f, -29.9f, 58f, -31f, RoadLocal },
            { 59f, -31f, 59f, -27f, RoadDesire }, // orchard east lane
            { 38.4f, -23.5f, 38.2f, -27f, RoadDesire }, // Briarford west residential desire -> south-road gate
            { 38.2f, -27f, 37.4f, -28.9f, RoadDesire }, // west of column_briar_tower
            { 37.4f, -28.9f, 37.6f, -29.8f, RoadDesire }, // between tower and house_briar_b
            { 37.6f, -29.8f, 38.9f, -29.9f, RoadDesire },
            { 38.9f, -29.9f, 38.7f, -31f, RoadDesire },
            { 38.7f, -31f, 37.5f, -36f, RoadDesire },
            { 37.5f, -36f, 33f, -38f, RoadDesire },
            { 42.5f, -34f, 41f, -39f, RoadDesire }, // Briarford south desire -> south gate
            { 41f, -39f, 40f, -40.8f, RoadDesire }, // west around house_briar_f
            { 40f, -40.8f, 40.8f, -43.4f, RoadDesire },
            { 40.8f, -43.4f, 42f, -44f, RoadDesire },
            { 42f, -44f, 42f, -47f, RoadDesire }, // south gate -> meadow lane
            { 37.5f, -36.8f, 43.5f, -36.2f, RoadService }, // service alley north of bush_briar_workshop
            { 43.5f, -36.2f, 45.9f, -34.8f, RoadService }, // south of stall, west of wagon
            { 45.9f, -34.8f, 48.2f, -34.7f, RoadService }, // north of wagon_briar_market, ford yard
            { -42f, -19f, -41f, -25f, RoadLocal }, // Millow grain primary: north gate->yard->south
            { -41f, -25f, -42f, -30f, RoadLocal },
            { -42f, -30f, -41.6f, -34f, RoadLocal }, // east around wagon_millow_grain
            { -41.6f, -34f, -42f, -41.5f, RoadLocal },
            { -42f, -41.5f, -41.2f, -46f, RoadLocal }, // Millow primary tail -> south fields (bent)
            { -41.2f, -46f, -42f, -50f, RoadLocal },
            { -30f, -24f, -32.8f, -27.9f, RoadDesire }, // Millow east desire south around house_millow_d
            { -32.8f, -27.9f, -36f, -28.6f, RoadDesire }, // south of house and well
            { -36f, -28.6f, -36.9f, -30.6f, RoadDesire }, // south of Tomas yard wall
            { -36.9f, -30.6f, -41f, -29.5f, RoadDesire },
            { -30f, -38f, -35.5f, -37.6f, RoadDesire }, // Millow SE desire south around rubble_millow_stall_b
            { -35.5f, -37.6f, -39.5f, -36.8f, RoadDesire },
            { -39.5f, -36.8f, -40f, -33.5f, RoadDesire }, // west of the stall to the yard
            { -49f, -24f, -48.4f, -25.6f, RoadService }, // mill service east around rubble_millow_sluice
            { -48.4f, -25.6f, -48.3f, -28.6f, RoadService }, // west of mill house
            { -48.3f, -28.6f, -50f, -30.5f, RoadService },
            { -50f, -30.5f, -53.5f, -30.5f, RoadService },
            { -47f, -36.8f, -38f, -37.2f, RoadService }, // Millow back-of-stall service
            { -50f, -30.5f, -53.5f, -30.5f, RoadLocal }, // footbridge over millrace gap y=-32..-28
            { 42f, 24f, 43f, 28f, RoadLocal }, // Veywatch primary: gate->parade->shrine node
            { 43f, 28f, 44f, 30f, RoadLocal },
            { 44f, 30f, 42f, 32.5f, RoadLocal },
            { 42f, 32.5f, 40.3f, 34.5f, RoadDesire }, // Veywatch chapel desire
            { 40.3f, 34.5f, 40.3f, 36f, RoadDesire },
            { 40.3f, 36f, 39f, 37.5f, RoadDesire },
            { 36f, 34f, 40f, 33.5f, RoadDesire }, // Veywatch west postern desire
            { 40f, 33.5f, 42f, 32.5f, RoadDesire },
            { 48.25f, 25.4f, 48.35f, 29.8f, RoadService }, // barracks service east of well_veywatch (terminus at well apron)
            { 48.35f, 29.8f, 47.8f, 31f, RoadService },
            { 47.8f, 31f, 47.6f, 35.5f, RoadService },
            { 47.6f, 35.5f, 52.5f, 35.5f, RoadService },
            { 52.5f, 35.5f, 52.8f, 30f, RoadLocal }, // Veywatch ridge lane -> spine/east-leg corner (bent)
            { 52.8f, 30f, 53.6f, 24.5f, RoadLocal },
            { 53.6f, 24.5f, 55f, 19f, RoadLocal },
            { 55f, 19f, 51.4f, 15.8f, RoadLocal }, // ridge lane north-west around tree_wilds_g
            { 51.4f, 15.8f, 47f, 15f, RoadLocal },
            { 47f, 15f, 42f, 13f, RoadLocal },
            { 6f, -24f, 6f, -28.5f, RoadDesire }, // graves north memorial entry
            { 6f, -28.5f, 6f, -31f, RoadDesire },
            { 7f, -52f, 7.6f, -47.5f, RoadDesire }, // graves south memorial entry, east of grave_j
            { 7.6f, -47.5f, 7.5f, -44.2f, RoadDesire },
        };

        // Stream centrelines: ax, ay, bx, by, kind (0 natural channel,
        // 1 engineered millrace leat: straight, stone-revetted banks).
        // Layout wins: centrelines run through the centres of the
        // authored pool footprints in WestMapLevel (pool x/y there
        // are min corners, so pool_briar_stream_a at x=49.8 w=1.8
        // centres on x=50.7; pool_millrace_* at x=-52.8 centres on
        // x=-51.9). The channel is continuous under the ford /
        // footbridge gaps in the pool footprints; TileKeyFor paves
        // only where a road ribbon actually crosses it, which is
        // exactly those two authored gaps.
        private static readonly float[,] StreamSegments =
        {
            // Briar stream: NE hills -> Briarford east edge -> marsh.
            { 59f, 6f, 55f, 0f, 0f },          // NE hills / east ridge head
            { 55f, 0f, 52f, -5f, 0f },
            { 52f, -5f, 50.9f, -8.5f, 0f },    // into pool_briar_stream_north
            { 50.9f, -8.5f, 50.8f, -15f, 0f }, //   (y -15..-8.5)
            { 50.8f, -15f, 50.7f, -22.5f, 0f },// reach to pool_briar_stream_a
            { 50.7f, -22.5f, 50.7f, -28f, 0f },//   (y -28..-22.5)
            { 50.7f, -28f, 50.7f, -35f, 0f },  // ford gap y=-35..-28: channel
            //                                     under the ford lane paving
            { 50.7f, -35f, 50.7f, -44f, 0f },  // pool_briar_stream_b
            { 50.7f, -44f, 50.6f, -48.5f, 0f },// reach to the marsh
            { 50.6f, -48.5f, 50.6f, -53f, 0f },// pool_briar_marsh
            { 50.6f, -53f, 51f, -58f, 0f },    // marsh outflow
            { 51f, -58f, 52f, -64f, 0f },      // leaves the map south
            // West stream -> Millow millrace (west edge) -> south.
            { -58f, 4f, -55f, -2f, 0f },       // NW hills head
            { -55f, -2f, -52.5f, -6f, 0f },
            { -52.5f, -6f, -51.9f, -9f, 0f },  // into pool_millow_stream_north
            { -51.9f, -9f, -51.9f, -16f, 0f }, //   (y -16..-9)
            { -51.9f, -16f, -51.9f, -19.5f, 0f }, // reach to the millrace
            { -51.9f, -19.5f, -51.9f, -28f, 1f }, // pool_millrace_a (leat,
            //                                     west of Millow fence)
            { -51.9f, -28f, -51.9f, -32f, 1f },// footbridge gap y=-32..-28:
            //                                     channel under the deck paving
            { -51.9f, -32f, -51.9f, -41f, 1f },// pool_millrace_b
            { -51.9f, -41f, -51.6f, -44f, 0f },// tailrace reach
            { -51.6f, -44f, -51.4f, -50f, 0f },// pool_millow_stream_south
            { -51.4f, -50f, -52f, -57f, 0f },  // south outflow past fields
            { -52f, -57f, -53f, -64f, 0f },    // leaves the map south
        };

        private static float RoadHalfWidth(int roadClass)
        {
            // Desire narrowed 1.05 -> 0.8 (slice A): at 1.05 a
            // desire ribbon read as wide as a local lane's stone
            // core; 0.8 keeps hierarchy rankable and still covers
            // the centreline cells (probed in VisualKeySelfTests).
            // Service routes share the 0.8 half-width.
            return roadClass == RoadRegional ? 2.2f
                : roadClass == RoadLocal ? 1.6f : 0.8f;
        }

        // Junction aprons: cx, cy, radius. Worn flare where routes
        // meet (gate mouths, spine/east/ridge corner, south-road
        // ends, Aldenmere avenue foot) plus the two authored
        // crossings. Ford apron (50.5,-31.5,r=2.2) stays inside
        // the ford gap y=-35..-28; footbridge apron
        // (-51.9,-30,r=2.0) stays inside the millrace gap
        // y=-32..-28, so no new stream crossing is paved.
        private static readonly float[,] JunctionAprons =
        {
            { 42f, 13f, 2.8f }, { 42f, -22f, 2.6f },
            { 42f, 24f, 2.6f }, { -42f, -19f, 2.6f },
            { -30f, -38f, 2.6f }, { 32f, -38f, 2.6f },
            { -32f, 44f, 2.6f }, { 50.5f, -31.5f, 2.2f },
            { -51.9f, -30f, 2.0f },
        };

        // Corruption tendrils bleeding south/west out of the
        // corruption front (ax, ay, bx, by): along the north-road
        // verge, old field lines and the Aldenmere approach edge,
        // not a uniform rect-distance halo. TileKeyFor grades
        // bleed by distance to the nearest tendril.
        private static readonly float[,] CorruptionTendrils =
        {
            { -54f, 27f, -52f, 19f }, { -47f, 26f, -45.5f, 17f },
            { -40f, 27f, -38f, 19.5f }, { -33f, 28f, -30f, 21f },
            { -27f, 32f, -23f, 26f }, { -58f, 34f, -60f, 26f },
        };

        private static float TendrilDistance(float px, float py)
        {
            float best = float.MaxValue;
            for (int i = 0; i < CorruptionTendrils.GetLength(0); i++)
            {
                float d = SegmentDistance(px, py,
                    CorruptionTendrils[i, 0], CorruptionTendrils[i, 1],
                    CorruptionTendrils[i, 2], CorruptionTendrils[i, 3]);
                if (d < best) best = d;
            }
            return best;
        }

        private static float SegmentDistance(float px, float py,
            float ax, float ay, float bx, float by)
        {
            float dx = bx - ax, dy = by - ay;
            float len2 = dx * dx + dy * dy;
            float t = len2 > 0f
                ? ((px - ax) * dx + (py - ay) * dy) / len2 : 0f;
            if (t < 0f) t = 0f; else if (t > 1f) t = 1f;
            float ex = px - (ax + dx * t), ey = py - (ay + dy * t);
            return (float)Math.Sqrt(ex * ex + ey * ey);
        }

        /// <summary>Nearest road centreline sample: distance to the
        /// centreline and its hierarchy class. Nearest is judged by
        /// distance past the class half-width, so a regional road wins
        /// its junctions with local/desire lines.</summary>
        private static void RoadSample(float px, float py,
            out float dist, out int roadClass)
        {
            dist = float.MaxValue; roadClass = RoadRegional;
            float bestScore = float.MaxValue;
            for (int i = 0; i < RoadSegments.GetLength(0); i++)
            {
                int cls = (int)RoadSegments[i, 4];
                float d = SegmentDistance(px, py,
                    RoadSegments[i, 0], RoadSegments[i, 1],
                    RoadSegments[i, 2], RoadSegments[i, 3]);
                float score = d - RoadHalfWidth(cls);
                if (score < bestScore)
                { bestScore = score; dist = d; roadClass = cls; }
            }
        }

        /// <summary>Nearest stream centreline sample: distance and
        /// kind (0 natural, 1 millrace leat).</summary>
        private static void StreamSample(float px, float py,
            out float dist, out int kind)
        {
            dist = float.MaxValue; kind = 0;
            for (int i = 0; i < StreamSegments.GetLength(0); i++)
            {
                float d = SegmentDistance(px, py,
                    StreamSegments[i, 0], StreamSegments[i, 1],
                    StreamSegments[i, 2], StreamSegments[i, 3]);
                if (d < dist) { dist = d; kind = (int)StreamSegments[i, 4]; }
            }
        }

        /// <summary>True when the 1u cell centre sits on an authored
        /// road ribbon (within its class half-width). Pure +
        /// deterministic, so streaming seams agree.</summary>
        public static bool OnRoad(float gx, float gy)
        {
            float dist; int cls;
            RoadSample(gx + 0.5f, gy + 0.5f, out dist, out cls);
            return dist <= RoadHalfWidth(cls);
        }

        /// <summary>Distance (ground units) from cell centre to the
        /// nearest authored road centreline.</summary>
        public static float RoadDistance(float gx, float gy)
        {
            float dist; int cls;
            RoadSample(gx + 0.5f, gy + 0.5f, out dist, out cls);
            return dist;
        }

        /// <summary>Distance from cell centre to the nearest stream
        /// centreline (Briar stream + west stream/Millow millrace,
        /// on the authored pool watercourses).</summary>
        public static float StreamDistance(float gx, float gy)
        {
            float dist; int kind;
            StreamSample(gx + 0.5f, gy + 0.5f, out dist, out kind);
            return dist;
        }

        /// <summary>Road hierarchy class of a cell (0 regional,
        /// 1 local, 2 desire, 3 service) when its centre sits on
        /// the ribbon (within class half-width), else -1. Ground
        /// overhaul surface keys (GroundField) key off this; pure
        /// and deterministic like OnRoad.</summary>
        public static int RoadClassAt(float gx, float gy)
        {
            float dist; int cls;
            RoadSample(gx + 0.5f, gy + 0.5f, out dist, out cls);
            // Fix round: regional/local ribbon edge breathes by
            // patch noise (same field TileKeyFor ribbon uses), so
            // road material bands get shoulder tongues instead of
            // constant-width straight edges. Centreline cells are
            // far inside the half-width and never drop out;
            // desire/service keep exact narrow width.
            float half = RoadHalfWidth(cls);
            if (cls == RoadRegional || cls == RoadLocal)
                half += (PatchNoise(gx, gy, 6f, 113) - 0.5f) * 0.7f;
            return dist <= half ? cls : -1;
        }

        /// <summary>Stream kind of a cell (0 natural channel,
        /// 1 millrace leat) when its centre is in the channel/bank
        /// band TileKeyFor paints (dist &lt;= 1.7, the ford-paving
        /// band), else -1.</summary>
        public static int StreamKindAt(float gx, float gy)
        {
            float dist; int kind;
            StreamSample(gx + 0.5f, gy + 0.5f, out dist, out kind);
            return dist <= 1.7f ? kind : -1;
        }

        // Elliptical authored field: <1 inside, 1..~1.4 rim/ecotone.
        private static float Ellipse(float px, float py,
            float cx, float cy, float rx, float ry)
        {
            float ex = (px - cx) / rx, ey = (py - cy) / ry;
            return (float)Math.Sqrt(ex * ex + ey * ey);
        }

        // Grass variants by coherent patch noise, never per-cell
        // hash or checker parity (slice A): a/b/c/d share one mean
        // value and now also form multi-tile patches, so fields
        // read as continuous meadow, not alternating diamonds.
        private static string GrassVariant(float patch)
        {
            return patch < 0.4f ? "tile_grass"
                : patch < 0.7f ? "tile_grass_b"
                : patch < 0.9f ? "tile_grass_c" : "tile_grass_d";
        }

        /// <summary>Coherent value-noise patch field 0..1 (depth
        /// pass 2026-12-26): material choice follows 4-6 tile
        /// patches, never checker parity or singleton hash tiles,
        /// so ground reads as worn areas with transitions instead
        /// of alternating diamonds. Pure function of world coords:
        /// streaming seams/reloads agree. Also drives the builder's
        /// smooth rolling-light tint.</summary>
        public static float PatchNoise(float gx, float gy,
                                       float scale, int seed)
        {
            float fx = (gx + 0.5f) / scale, fy = (gy + 0.5f) / scale;
            int ix = (int)Math.Floor(fx), iy = (int)Math.Floor(fy);
            float tx = fx - ix, ty = fy - iy;
            float sx = tx * tx * (3f - 2f * tx);
            float sy = ty * ty * (3f - 2f * ty);
            float a = Lattice(ix, iy, seed);
            float b = Lattice(ix + 1, iy, seed);
            float c = Lattice(ix, iy + 1, seed);
            float d = Lattice(ix + 1, iy + 1, seed);
            float top = a + (b - a) * sx;
            float bot = c + (d - c) * sx;
            return top + (bot - top) * sy;
        }

        private static float Lattice(int ix, int iy, int seed)
        {
            unchecked
            {
                int h = ix * 374761393 + iy * 668265263
                    + seed * 974634211;
                h = (h ^ (h >> 13)) * 1274126177;
                return ((h ^ (h >> 16)) & 0xffff) / 65535f;
            }
        }

        public static string TileKeyFor(string zoneId, float gx, float gy)
        {
            float px = gx + 0.5f, py = gy + 0.5f;
            float g = PatchNoise(gx, gy, 6.5f, 53); // grass-variant patches
            // Patch fields: n = large worn-area patches, m = accent
            // clusters. Fix round (2026-12-27, independent review
            // R2/R8): scales raised (n 5->6.8, m 2.6->4.6) so
            // material patches are multi-tile fields, not 2-3 tile
            // speckle; rendered transition-cell share and singleton
            // rate are measured by the benchmark rendered-field
            // dump, not assumed.
            float n = PatchNoise(gx, gy, 6.8f, 11);
            float m = PatchNoise(gx, gy, 4.6f, 29);
            // Domain warp for district/zone field boundaries only
            // (fix round R2): ellipse/rect/lane thresholds below
            // are evaluated at warped coords, so dirt/marble/grass
            // zone bands get irregular tongues/bays at >1 tile
            // scale instead of axis-aligned rectangles. Road
            // ribbons, stream channel, ford/footbridge paving and
            // junction aprons above/below use true coords, so
            // routes, water collision read and story gates do not
            // move; collision/props are authored data, untouched.
            // Settlement districts are authored ellipses
            // (plaza/yard/precinct cores): warp at 0.35 there so
            // cores keep their floors; full warp in wilds/
            // corruption/graves where bands were rectangles.
            bool warpSettlement = zoneId == "briarford"
                || zoneId == "millow" || zoneId == "veywatch"
                || zoneId == "sanctuary";
            float warpAmp = warpSettlement ? 1.3f : 2.6f;
            float wx = px + (PatchNoise(gx, gy, 8f, 101) - 0.5f)
                * warpAmp;
            float wy = py + (PatchNoise(gx, gy, 8f, 103) - 0.5f)
                * warpAmp;
            float roadDist; int roadClass;
            RoadSample(px, py, out roadDist, out roadClass);
            float streamDist; int streamKind;
            StreamSample(px, py, out streamDist, out streamKind);
            bool settlement = zoneId == "briarford" || zoneId == "millow"
                || zoneId == "veywatch" || zoneId == "sanctuary";

            // Ford/footbridge paving: only where a road ribbon
            // actually crosses a stream channel. With the channels
            // on the authored watercourses that is exactly the two
            // authored gaps: Briarford ford lane over the ford gap
            // y=-35..-28 (x~50.7) and the Millow footbridge over
            // the millrace gap y=-32..-28 (x~-51.9). The spine,
            // south/north roads and crater track cross no stream
            // and get no paving. A desire line only gets stepping
            // dirt.
            if (streamDist <= 1.7f && roadDist <= RoadHalfWidth(roadClass))
                return roadClass == RoadDesire
                        || roadClass == RoadService
                    ? "tile_dirt_path" : "tile_road";

            // Road ribbon wins over zone floor except where the zone
            // floor is the read: sanctuary marble, and the settlement
            // district cores (Briarford green/plaza, Millow grain
            // yard, Veywatch muster yard/shrine precinct) keep their
            // floors; secondary local/desire lanes draw through the
            // rest of each settlement, and a regional core only
            // shows at the gate aprons its segment actually reaches.
            // Regional: stone core + worn dirt shoulders. Local:
            // narrow stone/dirt (dirtier inside settlements).
            // Desire: faint broken dirt, grass showing through.
            // District cores (slice A ellipses): Briarford green /
            // market / hearth, Millow grain yard / mill yard,
            // Veywatch parade / scout yard. Local+regional ribbons
            // yield to the core floor (the plaza/yard IS the
            // street there); desire/service lanes still draw
            // through faintly so the ribbon graph visibly closes.
            bool settlementCore =
                // Authored cores at true coords: they block the
                // road ribbon so plaza/yard floors survive;
                // warped coords only shape the zone recipe.
                (zoneId == "briarford"
                    && (Ellipse(px, py, 42f, -25.5f, 6f, 3f) < 1f
                        || Ellipse(px, py, 42f, -33f, 5.5f, 2.8f) < 1f
                        || Ellipse(px, py, 45.5f, -28f, 3f, 2.2f) < 1f))
                || (zoneId == "millow"
                    && (Ellipse(px, py, -42f, -30f, 4.5f, 4f) < 1f
                        || Ellipse(px, py, -46.5f, -26.5f, 3.5f, 3f) < 1f))
                || (zoneId == "veywatch"
                    && (Ellipse(px, py, 44f, 29.5f, 5.5f, 4f) < 1f
                        || Ellipse(px, py, 38.5f, 29f, 2.8f, 3f) < 1f));
            bool coreBlocks = settlementCore
                && roadClass != RoadDesire && roadClass != RoadService;
            float roadHalf = RoadHalfWidth(roadClass);
            if (roadClass == RoadRegional || roadClass == RoadLocal)
                roadHalf += (PatchNoise(gx, gy, 6f, 113) - 0.5f)
                    * 0.7f;
            bool laneInSettlement = settlement && !coreBlocks
                && (zoneId != "sanctuary" || roadClass == RoadDesire)
                && (roadClass != RoadRegional || roadDist <= 1.2f);
            if ((!settlement || laneInSettlement)
                && roadDist <= roadHalf)
            {
                if (settlement)
                {
                    if (zoneId == "sanctuary") // processional wear
                        return m > 0.34f ? "tile_stone"
                            : "tile_sanctuary_floor";
                    if (roadClass == RoadDesire)
                        return m > 0.34f ? "tile_dirt_path"
                            : "tile_grass_dirt_edge";
                    if (roadClass == RoadService)
                        return m > 0.72f ? "tile_stone"
                            : "tile_dirt_path";
                    return m > 0.78f ? "tile_stone" : "tile_dirt_path";
                }
                if (roadClass == RoadRegional)
                    return roadDist <= 1.2f ? "tile_road"
                        : m > 0.72f ? "tile_road" : "tile_dirt_path";
                if (roadClass == RoadLocal)
                    return roadDist <= 0.85f
                        ? (m > 0.62f ? "tile_road" : "tile_dirt_path")
                        : "tile_dirt_path";
                if (roadClass == RoadService)
                    return m > 0.72f ? "tile_stone" : "tile_dirt_path";
                return m > 0.34f ? "tile_dirt_path"
                    : "tile_grass_dirt_edge";
            }

            // Junction aprons (slice A): worn flare at route
            // meetings, drawn after the road ribbon but before the stream
            // channel, so the ford/footbridge aprons pave the
            // channel only inside their authored gaps (radii
            // above); district cores keep their floors.
            if (!settlementCore)
            {
                for (int ai = 0; ai < JunctionAprons.GetLength(0); ai++)
                {
                    float adx = px - JunctionAprons[ai, 0];
                    float ady = py - JunctionAprons[ai, 1];
                    float ar = JunctionAprons[ai, 2];
                    float ad = (float)Math.Sqrt(adx * adx + ady * ady);
                    // Apron edge breathes (worn flare, not a disc).
                    float arW = ar * (0.94f + 0.22f
                        * PatchNoise(gx, gy, 4f, 111));
                    if (ad <= arW)
                        return ad <= arW * 0.55f
                            ? (m > 0.55f ? "tile_stone"
                                         : "tile_dirt_path")
                            : (m > 0.45f ? "tile_dirt_path"
                                         : "tile_grass_road_edge");
                }
            }

            // Stream channel + banks (watershed read; existing keys
            // only, see class summary). Never on the authored
            // terraces (sanctuary/clearing/causeway/approach/crater
            // floors are the read there, and no branch runs through
            // them).
            if (zoneId != "sanctuary" && zoneId != "clearing"
                && zoneId != "causeway" && zoneId != "approach"
                && zoneId != "crater")
            {
                if (streamDist <= 0.8f)
                    return m > 0.72f ? "tile_stone" : "tile_crater";
                // Bank/fringe width wobbles with moisture patch
                // noise (same field GroundField silt uses); the
                // channel core above stays exact so the readable
                // water edge still matches the pool footprint.
                float bankDist = streamDist
                    + (PatchNoise(gx, gy, 5f, 107) - 0.5f) * 0.9f;
                if (bankDist <= 1.6f)
                    return streamKind == 1 ? "tile_stone"
                        : "tile_dirt_path";
                if (bankDist <= 2.7f)
                    return m > 0.55f ? "tile_grass_dirt_edge"
                        : (g > 0.5f ? "tile_grass_c"
                                    : "tile_grass_d");
            }

            // SE marsh wet field: silt/wet grass ellipse around
            // the Briar marsh pool (stream channel drawn above
            // stays the wettest read; no hazard colour, quiet).
            if (!settlement)
            {
                float marsh = Ellipse(wx, wy, 50.6f, -51f, 7f, 6f);
                if (marsh < 0.8f)
                    return m > 0.62f ? "tile_dirt_path"
                        : "tile_grass_dirt_edge";
                if (marsh < 1.15f && m > 0.42f)
                    return "tile_grass_dirt_edge";
            }

            // Grass/road fringe: one tile of stone-dirt creeping
            // into grass beside the ribbon, in every
            // non-settlement zone (slice A) except the quiet
            // combat pockets (crater/clearing/causeway floors are
            // the telegraph read there).
            if (!settlement && zoneId != "crater"
                    && zoneId != "clearing" && zoneId != "causeway"
                && roadDist <= RoadHalfWidth(roadClass) + 1.2f
                    + (PatchNoise(gx, gy, 6f, 109) - 0.5f) * 0.8f)
                return "tile_grass_road_edge";

            // Corruption ecotone by tendril distance (slice A):
            // veins bleed south/west of the front along authored
            // tendrils, grading core -> edge -> grass with
            // distance, instead of a uniform rect halo.
            if (zoneId == "west_wilds" || zoneId == "aldenmere_approach"
                || zoneId == "" || zoneId == null)
            {
                float td = TendrilDistance(wx, wy);
                if (td < 4.2f)
                {
                    float t = 1f - td / 4.2f;
                    if (td < 1.1f && m < 0.34f)
                        return "tile_corruption_ground";
                    if (m < t * 0.85f)
                        return "tile_grass_corruption_edge";
                }
            }

            // Zone/district/chapter recipes: one dominant material, a
            // second material in coherent worn patches, accents in
            // clusters only; authored fields (ellipse/gradient) shape
            // districts and battlefield chapters inside the rect.
            // Evaluated at warped coords (see wx/wy above): every
            // ellipse, rect threshold and lane axis in the switch
            // inherits the same tongues/bays, so no district band
            // keeps a straight axis-aligned edge.
            px = wx; py = wy;
            switch (zoneId)
            {
                case "crater":
                {
                    // Scorch bowl: crater earth core, stone/dirt rim,
                    // quiet uniform floor around the heart (teach
                    // combat ground, telegraph-readable).
                    float e = Ellipse(px, py, 0f, -1f, 8f, 6.5f);
                    if (e < 0.55f)
                        return m > 0.78f ? "tile_dirt_path"
                            : "tile_crater";
                    return e > 0.92f && m > 0.55f ? "tile_grass_dirt_edge"
                        : m > 0.74f ? "tile_crater"
                        : n > 0.62f ? "tile_stone" : "tile_dirt_path";
                }
                case "approach":
                {
                    // Battlefield ch.1, exposed approach: quiet worn
                    // lane on the crater->sanctuary axis (y~3.5),
                    // scorch fading west, grass reclaim growing east
                    // toward the sanctuary (hope gradient).
                    float lane = Math.Abs(py - 3.5f);
                    if (lane <= 2.2f)
                        return n > 0.66f ? "tile_stone"
                            : "tile_dirt_path";
                    float reclaim = (px - 8f) / 8f; // 0 west .. 1 east
                    if (m < reclaim * 0.55f)
                        return m < reclaim * 0.28f
                            ? GrassVariant(g)
                            : "tile_grass_dirt_edge";
                    return n > 0.64f ? "tile_dirt_path" : "tile_stone";
                }
                case "causeway":
                {
                    // Battlefield ch.3 begins: stone slabs on the axis,
                    // corruption cracking in from the edges.
                    // Slab lane edge wobbles with patch noise;
                    // corruption cracks in only toward the far
                    // edges (threshold falls with distance from
                    // the axis), so off-axis ground stays majority
                    // stone/dirt, never a corruption field.
                    float lane = Math.Abs(py - 16f);
                    if (lane <= 1.3f + (n - 0.5f) * 0.6f)
                        return m > 0.80f ? "tile_dirt_path"
                            : "tile_stone";
                    return m > 0.94f - lane * 0.11f
                        ? "tile_grass_corruption_edge"
                        : n > 0.60f ? "tile_dirt_path" : "tile_stone";
                }
                case "sanctuary":
                    // Marble floor dominant, older stone paving in
                    // patches, grass reclaiming the far corners, worn
                    // dirt at the east-stair landing.
                    if (px > 19.5f && Math.Abs(py - 13f) <= 2.5f)
                        return m > 0.6f ? "tile_stone"
                            : "tile_sanctuary_floor";
                    // Grass reclaim only at the rim/corners of
                    // the marble court, never scattered through
                    // the interior floor.
                    float rim = Ellipse(px, py, 16f, 13f, 6f, 5f);
                    if (rim > 0.82f && m > 0.68f)
                        return GrassVariant(g);
                    return n > 0.66f ? "tile_stone"
                        : "tile_sanctuary_floor";
                case "clearing":
                {
                    // Battlefield ch.3, boss approach: quiet scorch
                    // arena centre (combat ground), corruption veins
                    // only at the rim/north wall, reclaim grass in
                    // the south entry corners.
                    float arena = Ellipse(px, py, 0f, 27f, 6.5f, 5f);
                    if (arena < 0.85f)
                        return m > 0.82f ? "tile_dirt_path"
                            : "tile_crater";
                    if (py > 30.5f || arena > 1.15f)
                        return m > 0.62f
                            ? "tile_grass_corruption_edge"
                            : n > 0.64f ? "tile_crater"
                            : "tile_dirt_path";
                    return m > 0.72f ? "tile_grass_dirt_edge"
                        : n > 0.60f ? "tile_dirt_path"
                        : GrassVariant(g);
                }
                case "banner_road":
                {
                    // Exposed battlefield fields either side of the
                    // spine: meadow reclaim, with an authored scar
                    // ellipse west of the spine (old battle line:
                    // worn dirt/stone core, grass-dirt ecotone rim,
                    // quiet low-contrast ground, no hazard colour).
                    float scar = Ellipse(px, py, 33f, 0f, 7.5f, 14f);
                    if (scar < 0.8f)
                        return m > 0.78f ? "tile_stone"
                            : n > 0.55f ? "tile_dirt_path"
                            : "tile_grass_dirt_edge";
                    if (scar < 1.12f && m > 0.40f)
                        return "tile_grass_dirt_edge";
                    return m > 0.88f ? "tile_stone"
                        : n > 0.70f ? "tile_grass_dirt_edge"
                        : n > 0.62f ? "tile_dirt_path"
                        : GrassVariant(g);
                }
                case "briarford":
                {
                    // Districts (slice A ellipses, replacing the
                    // overlapping green/plaza pair + axis street
                    // strip): green (gate arrival), market plaza,
                    // hearth-row gardens east, orchard beyond the
                    // Briar stream, south housing. The bent
                    // commercial lane draws above/yields to cores.
                    float green = Ellipse(px, py, 42f, -25.5f, 6f, 3f);
                    if (green < 1f)
                        return m > 0.78f ? "tile_dirt_path"
                            : n > 0.55f ? "tile_field"
                            : GrassVariant(g);
                    float market = Ellipse(px, py, 42f, -33f, 5.5f, 2.8f);
                    if (market < 1f)
                        return m > 0.90f ? GrassVariant(g)
                            : n > 0.66f ? "tile_stone"
                            : "tile_village_plaza";
                    float hearth = Ellipse(px, py, 45.5f, -28f, 3f, 2.2f);
                    if (hearth < 1f)
                        return m > 0.80f ? "tile_dirt_path"
                            : n > 0.55f ? "tile_field"
                            : GrassVariant(g);
                    if ((px < 38f || px > 47.5f) && py < -27.5f)
                    {
                        // Garden/orchard rows: planted rows in field
                        // grass, dirt only in worn yard patches.
                        // Row phase wobbles with patch noise so rows
                        // are not axis-locked iy%3 stripes.
                        float rowPhase = py
                            + (PatchNoise(gx, gy, 7f, 71) - 0.5f) * 2.4f;
                        if (Mod((int)Math.Floor(rowPhase), 3) == 0
                                && n > 0.42f)
                            return "tile_dirt_path";
                        return n > 0.58f ? GrassVariant(g)
                            : "tile_field";
                    }
                    if (py < -38.5f)
                        return m > 0.72f ? GrassVariant(g)
                            : n > 0.60f ? "tile_stone"
                            : "tile_dirt_path";
                    return m > 0.74f ? GrassVariant(g)
                        : n > 0.62f ? "tile_stone"
                        : "tile_village_plaza";
                }
                case "millow":
                {
                    // Districts: lush millrace margin on the west
                    // bank (east of the race channel/fringe drawn
                    // above, x~-51.9), mill/housing core, threshing
                    // yard (centre), field blocks (east/centre/south)
                    // with furrow direction alternating per block and
                    // grass headlands on block edges. Primary/east/
                    // SE/footbridge lanes draw above.
                    if (px < -48f)
                        return m > 0.62f ? "tile_grass_dirt_edge"
                            : "tile_field";
                    float millYard = Ellipse(px, py, -46.5f, -26.5f, 3.5f, 3f);
                    if (millYard < 1f)
                        return m > 0.72f ? "tile_stone"
                            : "tile_dirt_path";
                    float yard = Ellipse(px, py, -42f, -30f, 4.5f, 4f);
                    if (yard < 1f)
                        return m > 0.76f ? "tile_stone"
                            : "tile_dirt_path";
                    if (px < -43.5f)
                        return m > 0.78f ? GrassVariant(g)
                            : n > 0.62f ? "tile_dirt_path"
                            : "tile_village_plaza";
                    // Headland cross and furrow phase wobble with
                    // patch noise (plough direction per block is
                    // the built cause; the lines themselves are
                    // not axis-locked modulo stripes, and the
                    // headland breaks where traffic wore it).
                    float wob = (PatchNoise(gx, gy, 6f, 83) - 0.5f)
                        * 2f;
                    bool headland = (Math.Abs(px + 37f + wob) <= 0.6f
                        || Math.Abs(py + 30f - wob) <= 0.6f)
                        && m > 0.30f;
                    if (headland)
                        return "tile_grass_dirt_edge";
                    bool furrow = py > -30f + wob
                        ? Mod((int)Math.Floor(py + wob), 4) == 0
                        : Mod((int)Math.Floor(px - wob), 4) == 0;
                    if (furrow && n > 0.36f)
                        return "tile_dirt_path";
                    return m > 0.86f ? GrassVariant(g)
                        : "tile_field";
                }
                case "veywatch":
                {
                    // Districts (slice A): parade ground ellipse,
                    // scout yard west, shrine/tower precinct
                    // (east, built straight edge), grass only at
                    // margins. Bent primary/chapel/postern lanes
                    // and the barracks service alley draw above;
                    // gate flare is the (42,24) junction apron.
                    // Shrine/tower precinct: graded ellipse, not
                    // an axis-aligned rect corner.
                    float precinct = Ellipse(px, py, 50f, 35.8f,
                        4.5f, 3.4f);
                    if (precinct < 0.85f)
                        return m > 0.72f ? "tile_village_plaza"
                            : "tile_sanctuary_floor";
                    if (precinct < 1.05f && m > 0.45f)
                        return "tile_village_plaza";
                    float scout = Ellipse(px, py, 38.5f, 29f, 2.8f, 3f);
                    if (scout < 1f)
                        return m > 0.80f ? "tile_stone"
                            : "tile_dirt_path";
                    if (px < 38f)
                        return m > 0.66f ? GrassVariant(g)
                            : "tile_stone";
                    float parade = Ellipse(px, py, 44f, 29.5f, 5.5f, 4f);
                    if (parade < 1f)
                        return m > 0.84f ? "tile_dirt_path"
                            : n > 0.62f ? "tile_village_plaza"
                            : "tile_stone";
                    return m > 0.80f ? GrassVariant(g)
                        : n > 0.58f ? "tile_village_plaza"
                        : "tile_stone";
                }
                case "aldenmere_approach":
                {
                    // Ruined-capital marble decaying outward: plaza
                    // slabs near the road/vista, grass reclaim at the
                    // south ecotone, corruption veins in the far west.
                    // South zone-rect edge grades to meadow (fix
                    // round: no straight stone band on the rect).
                    if (py < 39.5f)
                        return m > 0.72f ? "tile_grass_dirt_edge"
                            : GrassVariant(g);
                    if (py < 41f || py > 52f)
                        return m > 0.62f ? "tile_grass_dirt_edge"
                            : n > 0.58f ? GrassVariant(g)
                            : "tile_stone";
                    if (px < -6f && m > 0.80f)
                        return "tile_grass_corruption_edge";
                    return n > 0.72f ? GrassVariant(g)
                        : n > 0.56f ? "tile_stone"
                        : "tile_sanctuary_floor";
                }
                case "graves":
                {
                    // Battlefield ch.2, remains pocket: graves ground
                    // core inside the authored ellipse, quiet centre,
                    // ecotone rim grading to reclaim meadow; the
                    // south road shoulders read as worn remains too.
                    float pocket = Ellipse(px, py, 6f, -37.5f, 13f, 9.5f);
                    if (pocket < 0.8f)
                        return m > 0.86f ? "tile_dirt_path"
                            : "tile_graves_ground";
                    if (pocket < 1.05f)
                        return n > 0.55f ? "tile_graves_ground"
                            : "tile_grass_dirt_edge";
                    if (pocket < 1.35f)
                        return m > 0.55f ? "tile_grass_dirt_edge"
                            : GrassVariant(g);
                    return n > 0.68f ? "tile_dirt_path"
                        : GrassVariant(g);
                }
                case "corruption_front":
                {
                    // Corruption signature with a quiet uniform
                    // clearing at the secret (combat-readable) and
                    // reclaim fringe at the south ecotone edge.
                    // West/north/east zone-rect rims grade through
                    // stressed grass (fix round: the front is a
                    // tendril ecotone, not the zone rectangle).
                    if (px < -53.5f || py > 53.5f || px > -30.5f)
                        return m > 0.62f
                            ? "tile_grass_corruption_edge"
                            : m > 0.38f ? GrassVariant(g)
                            : "tile_corruption_ground";
                    float clearing = Ellipse(px, py, -44f, 42f, 5.5f, 4.5f);
                    if (clearing < 0.85f)
                        return m > 0.86f ? "tile_crater"
                            : "tile_corruption_ground";
                    if (py < 30f)
                        return m > 0.55f
                            ? "tile_grass_corruption_edge"
                            : n > 0.60f ? "tile_corruption_ground"
                            : GrassVariant(g);
                    return m > 0.82f ? "tile_grass_corruption_edge"
                        : n > 0.64f ? "tile_crater"
                        : "tile_corruption_ground";
                }
                default: // west_wilds + unknown/no zone: meadow first,
                    // dirt worn patches with a transition band, rare
                    // clustered stone outcrops; riparian/corruption
                    // ecotones are applied above.
                    return m > 0.88f ? "tile_stone"
                        : n > 0.70f ? "tile_dirt_path"
                        : n > 0.62f ? "tile_grass_dirt_edge"
                        : GrassVariant(g);
            }
        }

        /// <summary>Candidate prop sprite key by kind, refined by zone/id.
        /// Null = unknown kind/marker: builder fails loudly (magenta +
        /// LogError), never a substitute sprite.</summary>
        public static string PropKeyFor(PropDef prop, string zoneId)
        {
            if (prop == null) return null;
            string id = prop.Id ?? "";
            switch (prop.Kind)
            {
                case "column": return "prop_column";
                case "banner": return "prop_banner";
                case "shrine": return "prop_sanctuary_shrine";
                case "pool":
                    // Cycle3 S-1: one pool key made clean streams,
                    // border marsh and corruption indistinguishable
                    // to every key consumer. Split by authored id,
                    // same convention as the builder predicates.
                    if (id.StartsWith("west_edge_",
                            StringComparison.Ordinal)
                        || id.IndexOf("_deep_marsh",
                            StringComparison.Ordinal) >= 0
                        || id == "crossing_s1_flood"
                        || id == "pool_briar_marsh")
                        return "prop_marsh_pool";
                    if (id.IndexOf("_stream_",
                            StringComparison.Ordinal) >= 0
                        || id.IndexOf("millrace",
                            StringComparison.Ordinal) >= 0)
                        return "prop_clean_water";
                    return "prop_corruption_pool";
                case "boss": return "boss_remnant";
                case "grave": return "prop_grave";
                case "signpost": return "prop_signpost";
                // Ch1 HD PASS prop kinds (ProductionArt HD table).
                case "wagon": return "prop_wagon";
                case "bush": return "prop_bush";
                case "well": return "prop_well";
                case "stall": return "prop_stall_market";
                case "gate": return "prop_gate_marble";
                case "tree":
                    return zoneId == "graves" || zoneId == "corruption_front"
                        || id.IndexOf("corruption", StringComparison.Ordinal) >= 0
                        || id.IndexOf("graves", StringComparison.Ordinal) >= 0
                        ? "prop_tree_dead" : "prop_tree";
                case "house":
                    if (zoneId == "millow" || id.StartsWith("house_millow", StringComparison.Ordinal))
                        return "prop_house_millow";
                    if (zoneId == "veywatch" || id.StartsWith("house_vey", StringComparison.Ordinal))
                        return "prop_house_veywatch";
                    return "prop_house_briarford";
                case "wall":
                    return id.IndexOf("fence", StringComparison.Ordinal) >= 0
                        ? "prop_fence_wood" : "prop_wall_marble";
                case "rubble":
                    return "prop_rubble";
                case "crystal":
                    if (id.IndexOf("secret", StringComparison.Ordinal) >= 0)
                        return "prop_white_crystal_secret";
                    return zoneId == "corruption_front"
                        || id.IndexOf("corruption", StringComparison.Ordinal) >= 0
                        ? "prop_crystal_corruption"
                        : "prop_white_crystal_cluster";
                case "marker":
                    if (id == "marker_nia") return "cast_nia";
                    if (id == "marker_maren") return "cast_maren";
                    if (id == "marker_alba") return "cast_alba";
                    if (id == "marker_vey") return "cast_vey";
                    if (id == "marker_tomas") return "cast_tomas";
                    if (id.IndexOf("secret", StringComparison.Ordinal) >= 0
                        || id.IndexOf("cache", StringComparison.Ordinal) >= 0)
                        return "prop_white_crystal_secret";
                    // Unknown marker: no generic-villager substitution.
                    return null;
                default:
                    return null;
            }
        }

        private static int Mod(int value, int modulus)
        {
            int r = value % modulus;
            return r < 0 ? r + modulus : r;
        }
    }
}
