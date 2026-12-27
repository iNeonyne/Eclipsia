// Ch1 city-world integration (2026-12-26): independent-QC priority
// subset of the 141 city-world candidates + 16 art-team 256
// candidates, placed in Briarford / Alba interior. CANDIDATE only:
// independent QC passed this subset for integration, not final
// (palette/scale/device gates remain - Docs/CH1-CITY-WORLD-QC.md).
// Pure data + validation + walk-test; CityWorld256View renders and
// registers new blockers. No story staging / validator files edited.
//
// Level+Integrator pass (2026-12-26, Docs/CH1-LEVEL-PLACEMENT-256.md):
// the 10 ready Production256 placements are wired here at their
// level-verified anchors - village well / ancient tree / broken
// marble wall overlays on authored blocking footprints, village
// shrine swap-in with its own registered blocker, Alba hearth /
// table / bed / shelves + floorboards day swap-ins (HD night
// variants kept at night: no 256 night set exists), and the
// Aldenmere band-1 marble plaza processional strip. Swap-ins
// suppress their HD counterparts in the view (never both sprites).
// The 3 held assets (navy banner gold cross, grass, dirt road)
// stay unplaced. Candidate only; maker != final QC.
//
// Level pass (2026-12-26): 17 of the 18 clean Ch1Next256
// candidates (Docs/CH1-NEXT-BATCH-256.md) placed at level-verified
// anchors below - route milestones, Briarford/battlefield shrubs,
// ridge/south-wilds boulders, vine ruin walls on the east/south
// ruin overlooks (band 1), war remains, corruption spikes pair +
// cleansed sprout, limited ash/cracked-marble ground patches (no
// field-stamping: repetition maker-flagged). Footprints/blocking
// from the batch manifest; new blockers register live and are
// asserted clear of authored blocking footprints in Validate.
// ENV_FootbridgeDamaged_256 stays held: its missing plank reads
// impassable over the intact integrated footbridge.
//
// Ground overhaul (2026-12-27, Docs/GROUND-OVERHAUL.md): the
// Ground-group overlay patches (cobble 4x4, transition column,
// water/marsh tiles, marble plaza strip, ash/cracked patches) and
// the clean-stream segment sprites are RETIRED. The GroundField
// material field + GroundAtlas now render those materials in the
// merged ground mesh; keeping the patches double-painted the
// ground (audit: three overlapping systems). Props, houses,
// stalls, footbridge and interior swap-ins are unchanged.
using System.Collections.Generic;
using Eclipsia.Core;
using Eclipsia.Data;

namespace Eclipsia.Gameplay
{
    // InteriorDay: Alba alcove day (meal) only - the 256 interior
    // swap-ins have no night variants, so night keeps the HD set.
    public enum CityWorldGroup { World, Ground, Interior, InteriorDay }

    public sealed class CityWorldPlacement
    {
        public string Id;
        public string Sprite;      // Resources key, no extension
        public float X, Y;         // ground foot centre
        public float FootW, FootH; // ground footprint (collision)
        public bool Blocking;      // footprint blocks movement
        public bool RegisterBlocker; // new blocker (vs authored overlay)
        public bool Overlay;       // intentionally over authored prop
        public int Band;           // height band (render lift + sorting + blocker)
        public int Layer;          // sorting offset vs foot-Y order
        public float ScaleMul;
        public CityWorldGroup Group;

        public Rect2 Footprint
        {
            get { return new Rect2(X - FootW * 0.5f, Y - FootH * 0.5f, FootW, FootH); }
        }
    }

    public static class CityWorld256
    {
        public const float AlbaX = 44.75f;
        public const float AlbaY = -27.25f;

        private static CityWorldPlacement P(string id, string sprite,
            float x, float y, float fw, float fh, bool blocking,
            bool overlay, int layer, float scale, CityWorldGroup group)
        {
            return new CityWorldPlacement
            {
                Id = id, Sprite = sprite, X = x, Y = y,
                FootW = fw, FootH = fh, Blocking = blocking,
                RegisterBlocker = blocking && !overlay
                    && group == CityWorldGroup.World,
                Overlay = overlay, Layer = layer, ScaleMul = scale,
                Group = group,
            };
        }

        public static readonly CityWorldPlacement[] Placements = Build();

        private static CityWorldPlacement[] Build()
        {
            var list = new List<CityWorldPlacement>();
            const string CW = "CityWorld256/";
            const string P256 = "Production256/";

            // Briarford houses: overlay authored house footprints
            // (3x1.7u, blocking+tall already in CollisionWorld via
            // GreyboxLevelBuilder; centres = authored rect centres).
            list.Add(P("cw_house_a", P256 + "ENV_BriarfordHouse_256",
                35.1f, -27.05f, 3f, 1.7f, true, true, 2, 0.95f, CityWorldGroup.World));
            list.Add(P("cw_house_b", CW + "ENV_HouseTimberTwoStorey_256",
                36.6f, -30.95f, 3f, 1.7f, true, true, 2, 1.15f, CityWorldGroup.World));
            list.Add(P("cw_house_c", CW + "ENV_HouseStoneSlate_256",
                47.4f, -38.15f, 3f, 1.7f, true, true, 2, 1.25f, CityWorldGroup.World));
            list.Add(P("cw_house_d_alba", P256 + "ENV_AlbaHouse_256",
                47.5f, -25.95f, 3f, 1.7f, true, true, 2, 1.15f, CityWorldGroup.World));
            list.Add(P("cw_house_e", CW + "ENV_HouseCottageThatch_256",
                35.1f, -40.55f, 3f, 1.7f, true, true, 2, 1.15f, CityWorldGroup.World));
            // house_briar_f (authored rect 41,-41.5,3x1.7, centre
            // 42.5,-40.65) was the one Briarford house with no 256
            // overlay. No sixth distinct house sprite exists, so it
            // reuses the generic Briarford house family/sprite and
            // scale of cw_house_a (~15u away, no adjacent repeat).
            list.Add(P("cw_house_f", P256 + "ENV_BriarfordHouse_256",
                42.5f, -40.65f, 3f, 1.7f, true, true, 2, 0.95f, CityWorldGroup.World));

            // Market stalls: two overlay authored stall footprints
            // (2.2x1.2u blocking), pottery is new on the green edge
            // and registers its own blocker.
            list.Add(P("cw_stall_produce", CW + "ENV_MarketStallProduce_256",
                45.3f, -34f, 2.2f, 1.2f, true, true, 2, 1.15f, CityWorldGroup.World));
            list.Add(P("cw_stall_cloth", CW + "ENV_MarketStallCloth_256",
                39.9f, -33.2f, 2.2f, 1.2f, true, true, 2, 1.2f, CityWorldGroup.World));
            list.Add(P("cw_stall_pottery", CW + "ENV_MarketStallPottery_256",
                44.8f, -30.6f, 2.0f, 1.1f, true, false, 0, 1.2f, CityWorldGroup.World));

            // Footbridge at the ford gap between the ford steps
            // (walkable, sorts by foot centre). Stream water is
            // the ground field's water_deep + bank transitions
            // since the ground overhaul (see header).
            list.Add(P("cw_footbridge", CW + "ENV_WoodenFootbridge_256",
                50.7f, -31.8f, 2.6f, 1.2f, false, false, -2, 1.3f, CityWorldGroup.World));

            // Alba interior additions (cutaway alcove group; visible
            // only while the existing alcove is staged). Footprints
            // declared/blocking in data, deliberately NOT registered
            // live: alcove is visual-only and must never block the
            // Alba marker outside the meal/night beats.
            list.Add(P("cw_int_rug", CW + "ENV_AlbaRugRound_256",
                AlbaX, AlbaY - 0.4f, 2.2f, 1.2f, false, false, -8, 1.05f, CityWorldGroup.Interior));
            list.Add(P("cw_int_kitchen", CW + "ENV_AlbaKitchenCounter_256",
                AlbaX + 3.4f, AlbaY - 1.2f, 1.8f, 1.0f, true, false, 0, 0.95f, CityWorldGroup.Interior));
            list.Add(P("cw_int_pantry", CW + "ENV_AlbaPantryShelves_256",
                AlbaX + 3.3f, AlbaY + 1.7f, 1.3f, 0.8f, true, false, 0, 0.95f, CityWorldGroup.Interior));
            list.Add(P("cw_int_wardrobe", CW + "ENV_AlbaWardrobe_256",
                AlbaX - 3.7f, AlbaY + 1.3f, 1.2f, 0.8f, true, false, 0, 0.95f, CityWorldGroup.Interior));

            // ---- 10 ready Production256 placements (level anchors
            // in Docs/CH1-LEVEL-PLACEMENT-256.md) ----
            // Well: overlay authored well_briarford (1.6x1.2
            // blocking+tall, centre 40.1,-27.7); scale 0.80 to the
            // authored 2.8u height. Splash ambient already nearby.
            list.Add(P("cw_well", P256 + "ENV_VillageWell_256",
                40.1f, -27.7f, 1.6f, 1.2f, true, true, 2, 0.80f, CityWorldGroup.World));
            // Village shrine: swap-in for cand_briar_village_shrine
            // (HD suppressed in view, never both). NOT a sanctuary:
            // no respawn/rest wiring. Registers its own 1.8x1.0
            // blocker so Elyra cannot clip through it; footprint
            // clear of the blocking stream (x<=51.6) and orchard.
            list.Add(P("cw_village_shrine", P256 + "ENV_VillageShrine_256",
                52.6f, -38.6f, 1.8f, 1.0f, true, false, 0, 1f, CityWorldGroup.World));
            // Ancient tree: overlay tree_wilds_e (0.8x0.8
            // blocking+tall trunk, centre -19.6,-27.6); canopy
            // overhang visual only, foot-Y sorting. One landmark
            // tree at scale 1.0, not a stamp (other living trees
            // keep the HD sprite).
            list.Add(P("cw_ancient_tree", P256 + "ENV_AncientTree_256",
                -19.6f, -27.6f, 0.8f, 0.8f, true, true, 2, 1f, CityWorldGroup.World));
            // Broken marble wall: overlay the west flank segment of
            // vista_gate_wall_west on the band-1 Aldenmere shelf;
            // scale 0.64 to the authored 1.6u wall height. Flank
            // only - the locked gate stays intact, never a breach.
            var brokenWall = P("cw_marble_wall_broken",
                P256 + "ENV_MarbleWallBroken_256",
                6.2f, 54.3f, 2.0f, 0.6f, true, true, 2, 0.64f, CityWorldGroup.World);
            brokenWall.Band = 1;
            list.Add(brokenWall);
            // Alba interior day swap-ins (meal stage only; HD night
            // variants return at night). Positions = the HD slots
            // they replace; scales match the HD declared heights
            // (ArtSweepArt: hearth 2.45, shelves 2.35, bed 1.75,
            // table 1.55) via scale = height / (canvas u * 0.94),
            // the same convention ArtSweepArt.Scale uses. Visual
            // only, like the rest of the alcove (no live blockers).
            list.Add(P("cw_int_hearth", P256 + "ENV_AlbaHearth_256",
                AlbaX - 2.6f, AlbaY + 1.6f, 1.8f, 1.0f, true, false, 0, 0.87f, CityWorldGroup.InteriorDay));
            list.Add(P("cw_int_shelves", P256 + "ENV_AlbaShelves_256",
                AlbaX - 0.6f, AlbaY + 1.9f, 1.3f, 0.8f, true, false, 0, 0.71f, CityWorldGroup.InteriorDay));
            list.Add(P("cw_int_bed", P256 + "ENV_AlbaBed_256",
                AlbaX - 3.1f, AlbaY - 0.4f, 1.6f, 1.0f, true, false, 0, 0.74f, CityWorldGroup.InteriorDay));
            list.Add(P("cw_int_table", P256 + "ENV_AlbaTable_256",
                AlbaX, AlbaY + 0.1f, 1.8f, 1.0f, true, false, 0, 0.66f, CityWorldGroup.InteriorDay));
            // Floorboards: same alcove grid as the HD floor
            // (dx -3..3, dy -2..2); rug diamonds stay HD (no 256
            // rug), so rug cells are skipped here and the HD rug
            // tiles stay visible. Layer -301 sits under the HD
            // rug/floor band (-300) at diamond edges.
            for (int dx = -3; dx <= 3; dx++)
                for (int dy = -2; dy <= 2; dy++)
                {
                    if (CandidateIntegration.InteriorTile(dx, dy)
                        == "tile_hd_rug") continue;
                    list.Add(P("cw_int_floor_" + (dx + 3) + "_" + (dy + 2),
                        P256 + "TIL_Floorboards_256",
                        AlbaX + dx, AlbaY + dy, 1f, 1f,
                        false, false, -301, 1f, CityWorldGroup.InteriorDay));
                }

            // ---- Ch1Next256 clean unplaced batch (level anchors;
            // footprints from manifest_ch1next256.json) ----
            const string N256 = "Ch1Next256/";
            // Route milestones at decision points (banner fork east
            // shoulder; south-road north edge), off the lane centre.
            list.Add(P("cw_milestone_a", N256 + "ENV_AncientMilestone_256",
                45.5f, 15f, 0.7f, 0.4f, true, false, 0, 1f, CityWorldGroup.World));
            list.Add(P("cw_milestone_b", N256 + "ENV_AncientMilestoneB_256",
                -18f, -36.8f, 0.6f, 0.4f, true, false, 0, 1f, CityWorldGroup.World));
            // Shrubs: Briarford garden pair (non-blocking dressing,
            // clear of gate signpost/lanes) + dry battlefield state.
            list.Add(P("cw_shrub_cream", N256 + "ENV_ShrubFloweringCream_256",
                36.8f, -23.8f, 1.2f, 0.6f, false, false, 0, 1f, CityWorldGroup.World));
            list.Add(P("cw_shrub_cream_b", N256 + "ENV_ShrubFloweringCreamB_256",
                45f, -41.5f, 0.8f, 0.5f, false, false, 0, 1f, CityWorldGroup.World));
            list.Add(P("cw_shrub_dry", N256 + "ENV_ShrubDry_256",
                24f, 2f, 1.1f, 0.6f, false, false, 0, 1f, CityWorldGroup.World));
            // Boulders: east ridge habitat + south wilds, blocking,
            // clear of ridge lane / south road.
            list.Add(P("cw_boulder_ridge", N256 + "ENV_MossyBoulderCluster_256",
                60f, 18f, 1.4f, 0.7f, true, false, 0, 1f, CityWorldGroup.World));
            list.Add(P("cw_boulder_south", N256 + "ENV_MossyBoulderB_256",
                -28f, -48f, 1.2f, 0.7f, true, false, 0, 1f, CityWorldGroup.World));
            // Vine ruin walls on the band-1 ruin overlooks (east /
            // south), blocking, clear of secret glints and drops.
            var vineWall = P("cw_vine_wall_east",
                N256 + "ENV_VineRuinWallChunk_256",
                60.5f, 45f, 2f, 0.6f, true, false, 0, 1f, CityWorldGroup.World);
            vineWall.Band = 1;
            list.Add(vineWall);
            var vineWallB = P("cw_vine_wall_south",
                N256 + "ENV_VineRuinWallB_256",
                14.5f, -54.5f, 1.7f, 0.6f, true, false, 0, 1f, CityWorldGroup.World);
            vineWallB.Band = 1;
            list.Add(vineWallB);
            // War remains on the quiet battlefield west of the
            // banner road (non-blocking story evidence, no pack home).
            list.Add(P("cw_war_remains", N256 + "ENV_WarRemainsArmourStakes_256",
                18f, -14f, 1.5f, 0.7f, false, false, 0, 1f, CityWorldGroup.World));
            // Corruption spikes pair in the front (blocking hazard
            // read, clear of guard homes/secret path) vs cleansed
            // sprout east of the sanctuary stairs (state pair).
            list.Add(P("cw_corruption_spikes", N256 + "ENV_CorruptionSpikes_256",
                -49f, 44f, 1.6f, 0.8f, true, false, 0, 1f, CityWorldGroup.World));
            list.Add(P("cw_corruption_spikes_b", N256 + "ENV_CorruptionSpikesB_256",
                -36f, 48f, 1.4f, 0.7f, true, false, 0, 1f, CityWorldGroup.World));
            list.Add(P("cw_cleansed_sprout", N256 + "ENV_CleansedSprout_256",
                27f, 9f, 1f, 0.5f, false, false, 0, 1f, CityWorldGroup.World));
            return list.ToArray();
        }

        /// <summary>HD placement ids the 256 swap-ins replace. The
        /// view suppresses these (never both sprites): the village
        /// shrine always, the Alba interior four during the day
        /// (meal) stage only - at night the HD night variants are
        /// the interior again. HD floorboard tiles are suppressed
        /// by grid cell in the view (rug cells stay).</summary>
        public static readonly string[] SuppressedHdWorld =
            { "cand_briar_village_shrine" };
        public static readonly string[] SuppressedHdInteriorDay =
        {
            "cand_int_hearth", "cand_int_shelves",
            "cand_int_bed", "cand_int_table",
        };

        /// <summary>The 9 ready Production256 sprites wired by the
        /// level pass; Validate asserts each is placed exactly as a
        /// distinct sprite (floor/plaza tiles repeat per cell).</summary>
        public static readonly string[] Ready256Sprites =
        {
            "Production256/ENV_VillageWell_256",
            "Production256/ENV_VillageShrine_256",
            "Production256/ENV_AncientTree_256",
            "Production256/ENV_MarbleWallBroken_256",
            "Production256/ENV_AlbaHearth_256",
            "Production256/ENV_AlbaTable_256",
            "Production256/ENV_AlbaBed_256",
            "Production256/ENV_AlbaShelves_256",
            "Production256/TIL_Floorboards_256",
        };

        /// <summary>The 13 Ch1Next256 sprites placed by the level
        /// pass (footbridge-damaged held, see header).</summary>
        public static readonly string[] Next256Sprites =
        {
            "Ch1Next256/ENV_AncientMilestone_256",
            "Ch1Next256/ENV_AncientMilestoneB_256",
            "Ch1Next256/ENV_ShrubFloweringCream_256",
            "Ch1Next256/ENV_ShrubFloweringCreamB_256",
            "Ch1Next256/ENV_ShrubDry_256",
            "Ch1Next256/ENV_MossyBoulderCluster_256",
            "Ch1Next256/ENV_MossyBoulderB_256",
            "Ch1Next256/ENV_VineRuinWallChunk_256",
            "Ch1Next256/ENV_VineRuinWallB_256",
            "Ch1Next256/ENV_WarRemainsArmourStakes_256",
            "Ch1Next256/ENV_CorruptionSpikes_256",
            "Ch1Next256/ENV_CorruptionSpikesB_256",
            "Ch1Next256/ENV_CleansedSprout_256",
        };

        /// <summary>Validate against the authored West level: unique
        /// ids, in bounds, new blockers clear of authored blocking
        /// footprints, overlays actually over an authored prop.</summary>
        public static List<string> Validate(LevelDef level)
        {
            var errors = new List<string>();
            var seen = new HashSet<string>();
            for (int i = 0; i < Placements.Length; i++)
            {
                CityWorldPlacement p = Placements[i];
                if (!seen.Add(p.Id)) errors.Add("duplicate id " + p.Id);
                if (!level.GroundBounds.Contains(new Vec2(p.X, p.Y)))
                    errors.Add(p.Id + " outside ground bounds");
                bool overAuthored = false;
                for (int j = 0; j < level.Props.Count; j++)
                {
                    PropDef prop = level.Props[j];
                    if (!p.Footprint.Overlaps(prop.Footprint)) continue;
                    overAuthored = true;
                    if (p.RegisterBlocker && prop.Blocking)
                        errors.Add(p.Id + " new blocker overlaps authored "
                            + prop.Id);
                }
                if (p.Overlay && !overAuthored)
                    errors.Add(p.Id + " overlay over no authored prop");
                if (p.Band < 0 || p.Band > 1)
                    errors.Add(p.Id + " band out of range " + p.Band);
                // Band-1 placements must sit on a band-1 terrace
                // (the Aldenmere shelf), never floating over court.
                if (p.Band == 1)
                {
                    bool onTerrace = false;
                    for (int j = 0; j < level.Terraces.Count; j++)
                        if (level.Terraces[j].Band == 1
                            && level.Terraces[j].Rect.Contains(
                                new Vec2(p.X, p.Y)))
                            onTerrace = true;
                    if (!onTerrace)
                        errors.Add(p.Id + " band 1 over no terrace");
                }
            }
            // Every authored Briarford house has a 256 overlay
            // centred on its footprint (house_briar_f had none:
            // fix round). Catches a future authored house added
            // without its overlay, or a moved house stranding one.
            for (int j = 0; j < level.Props.Count; j++)
            {
                PropDef house = level.Props[j];
                if (!house.Id.StartsWith("house_briar_")) continue;
                bool overlaid = false;
                for (int i = 0; i < Placements.Length; i++)
                {
                    CityWorldPlacement p = Placements[i];
                    if (p.Overlay
                        && System.Math.Abs(p.X - house.Footprint.Center.X) < 0.01f
                        && System.Math.Abs(p.Y - house.Footprint.Center.Y) < 0.01f
                        && System.Math.Abs(p.FootW - house.Footprint.W) < 0.01f
                        && System.Math.Abs(p.FootH - house.Footprint.H) < 0.01f)
                        overlaid = true;
                }
                if (!overlaid)
                    errors.Add(house.Id
                        + " has no centred 256 house overlay");
            }
            // All 9 ready + 13 Ch1Next256 sprites placed; held absent.
            // (Ground tiles retired 2026-12-27, see header.)
            for (int i = 0; i < Ready256Sprites.Length
                     + Next256Sprites.Length; i++)
            {
                string want = i < Ready256Sprites.Length
                    ? Ready256Sprites[i]
                    : Next256Sprites[i - Ready256Sprites.Length];
                bool found = false;
                for (int j = 0; j < Placements.Length; j++)
                    if (Placements[j].Sprite == want)
                        found = true;
                if (!found)
                    errors.Add("ready sprite unplaced " + want);
            }
            string[] held =
            {
                "Production256/ENV_NavyBanner_256",
                "Production256/TIL_Grass_256",
                "Production256/TIL_DirtRoad_256",
                "Production256/ENV_MarketStall_256",
                "Ch1Next256/ENV_FootbridgeDamaged_256",
            };
            for (int i = 0; i < held.Length; i++)
                for (int j = 0; j < Placements.Length; j++)
                    if (Placements[j].Sprite == held[i])
                        errors.Add("held sprite placed " + held[i]);
            return errors;
        }

        /// <summary>Walk-test: BFS on a 0.25u grid over Briarford
        /// with authored blocking footprints + new registered
        /// blockers, foot-box expanded. Routes: north gate -> market
        /// green -> ford, and green -> south gate. Also foot-Y
        /// sorting: actor south of a house centre sorts in front,
        /// north behind. Returns failures (empty = pass).</summary>
        public static List<string> WalkTest(LevelDef level)
        {
            var failures = new List<string>();
            var blockers = new List<Rect2>();
            for (int i = 0; i < level.Props.Count; i++)
                if (level.Props[i].Blocking)
                    blockers.Add(level.Props[i].Footprint.Expanded(
                        ElyraMetrics.FootWidth * 0.5f,
                        ElyraMetrics.FootDepth * 0.5f));
            for (int i = 0; i < Placements.Length; i++)
                if (Placements[i].RegisterBlocker)
                    blockers.Add(Placements[i].Footprint.Expanded(
                        ElyraMetrics.FootWidth * 0.5f,
                        ElyraMetrics.FootDepth * 0.5f));

            if (!Reachable(blockers, new Vec2(41.7f, -21f),
                    new Vec2(42f, -31f), 31f, -48f, 88, 116))
                failures.Add("route north gate -> market green blocked");
            if (!Reachable(blockers, new Vec2(42f, -31f),
                    new Vec2(48f, -31.8f), 31f, -48f, 88, 116))
                failures.Add("route market green -> ford blocked");
            if (!Reachable(blockers, new Vec2(42f, -31f),
                    new Vec2(42f, -46f), 31f, -48f, 88, 116))
                failures.Add("route market green -> south gate blocked");
            // New pottery stall must actually block its footprint.
            if (Reachable(blockers, new Vec2(44.8f, -29.2f),
                    new Vec2(44.8f, -30.6f), 31f, -48f, 88, 116))
                failures.Add("pottery stall footprint does not block");

            // Village shrine blocker: centre blocked, approach from
            // the ford reachable, orchard loop not sealed by it.
            if (Reachable(blockers, new Vec2(52.6f, -36.5f),
                    new Vec2(52.6f, -38.6f), 46f, -46f, 48, 64))
                failures.Add("village shrine footprint does not block");
            if (!Reachable(blockers, new Vec2(50.7f, -31.8f),
                    new Vec2(52.6f, -36.5f), 46f, -46f, 48, 64))
                failures.Add("route ford -> village shrine blocked");
            // Orchard loop after the east-bank terrace: centre lane
            // -> stair foot (58,-30), and west-drop landing
            // (55,-37) -> ford. The old east-lane route south of
            // the orchard fence is intentionally replaced by the
            // stair-up / west-drop loop (band proof in
            // validate_west_map.py; this BFS is band-blind).
            if (!Reachable(blockers, new Vec2(52.6f, -36.5f),
                    new Vec2(58f, -30f), 46f, -46f, 64, 72))
                failures.Add("orchard centre lane -> stair foot blocked");
            if (!Reachable(blockers, new Vec2(55f, -37f),
                    new Vec2(51f, -31f), 46f, -46f, 64, 72))
                failures.Add("orchard west-drop landing -> ford blocked");

            // Ancient tree trunk (authored blocker under the 256
            // overlay): centre blocked, walk-around both sides.
            if (Reachable(blockers, new Vec2(-19.6f, -25.5f),
                    new Vec2(-19.6f, -27.6f), -26f, -34f, 56, 48))
                failures.Add("ancient tree trunk does not block");
            if (!Reachable(blockers, new Vec2(-19.6f, -24.5f),
                    new Vec2(-19.6f, -30.5f), -26f, -34f, 56, 48))
                failures.Add("route around ancient tree blocked");

            // Aldenmere shelf (band-blind BFS: proves footprints,
            // not height bands - band proof is the terrace check
            // in Validate + sorting below): plaza strip walkable
            // along the shelf, locked gate still unbypassable
            // through the broken-wall flank.
            if (!Reachable(blockers, new Vec2(16f, 52.9f),
                    new Vec2(9f, 53.5f), 3f, 47f, 104, 48))
                failures.Add("shelf plaza strip route blocked");
            if (Reachable(blockers, new Vec2(16f, 53f),
                    new Vec2(16f, 56f), 3f, 47f, 104, 48))
                failures.Add("locked Aldenmere gate bypassable");
            if (Reachable(blockers, new Vec2(6.2f, 53f),
                    new Vec2(6.2f, 56f), 3f, 47f, 104, 48))
                failures.Add("broken marble wall reads as a breach");

            // Foot-Y sorting: actor south of each tall placement
            // sorts in front, north behind (wall at band 1, actor
            // on the same band). Plaza ground sorts under actor.
            string[] sortIds =
            {
                "cw_well", "cw_village_shrine", "cw_ancient_tree",
                "cw_marble_wall_broken", "cw_int_table",
                "cw_milestone_a", "cw_vine_wall_east",
                "cw_corruption_spikes", "cw_boulder_ridge",
                "cw_house_f",
            };
            for (int i = 0; i < sortIds.Length; i++)
            {
                CityWorldPlacement p = Find(sortIds[i]);
                if (p == null)
                {
                    failures.Add("sorting probe missing " + sortIds[i]);
                    continue;
                }
                int order = IsoMath.SortingOrder(
                    new Vec2(p.X, p.Y), p.Band) + p.Layer;
                int south = IsoMath.SortingOrder(
                    new Vec2(p.X, p.Y - 1.6f), p.Band);
                int north = IsoMath.SortingOrder(
                    new Vec2(p.X, p.Y + 1.6f), p.Band);
                if (!(south > order && north < order))
                    failures.Add("foot-Y sorting around "
                        + sortIds[i] + " wrong");
            }
            int houseOrder = IsoMath.SortingOrder(new Vec2(35.1f, -27.05f), 0f);
            int southOrder = IsoMath.SortingOrder(new Vec2(35.1f, -28.9f), 0f);
            int northOrder = IsoMath.SortingOrder(new Vec2(35.1f, -25.2f), 0f);
            if (!(southOrder > houseOrder && northOrder < houseOrder))
                failures.Add("foot-Y sorting around house centre wrong");
            return failures;
        }

        private static CityWorldPlacement Find(string id)
        {
            for (int i = 0; i < Placements.Length; i++)
                if (Placements[i].Id == id) return Placements[i];
            return null;
        }

        private static bool Reachable(List<Rect2> blockers,
            Vec2 from, Vec2 to, float minX, float minY, int nx, int ny)
        {
            const float step = 0.25f;
            var visited = new bool[nx, ny];
            var queue = new Queue<int[]>();
            int sx = (int)((from.X - minX) / step);
            int sy = (int)((from.Y - minY) / step);
            int tx = (int)((to.X - minX) / step);
            int ty = (int)((to.Y - minY) / step);
            if (Blocked(blockers, minX + sx * step, minY + sy * step))
                return false;
            queue.Enqueue(new[] { sx, sy });
            visited[sx, sy] = true;
            int[,] dirs = { { 1, 0 }, { -1, 0 }, { 0, 1 }, { 0, -1 } };
            while (queue.Count > 0)
            {
                int[] c = queue.Dequeue();
                if (c[0] == tx && c[1] == ty) return true;
                for (int d = 0; d < 4; d++)
                {
                    int x = c[0] + dirs[d, 0], y = c[1] + dirs[d, 1];
                    if (x < 0 || y < 0 || x >= nx || y >= ny) continue;
                    if (visited[x, y]) continue;
                    if (Blocked(blockers, minX + x * step,
                            minY + y * step)) continue;
                    visited[x, y] = true;
                    queue.Enqueue(new[] { x, y });
                }
            }
            return false;
        }

        private static bool Blocked(List<Rect2> blockers, float x, float y)
        {
            var p = new Vec2(x, y);
            for (int i = 0; i < blockers.Count; i++)
                if (blockers[i].Contains(p)) return true;
            return false;
        }
    }
}
