using Eclipsia.Core;

namespace Eclipsia.Data
{
    /// <summary>
    /// Chapter 1 West map, layout remake v2 (2026-12-26). Candidate
    /// composition only: greybox/candidate props, no production-art or
    /// no-placeholders claim, no dialogue, no publish/APK. Starts from
    /// Gate1ALevel.Build() so the crater -> sanctuary -> clearing Ch.1
    /// opening, spawn, Dawnbrand resonance gate, remnant boss and the
    /// marker_nia/marker_maren anchors keep working exactly, then
    /// expands the ground to 128x128. Canon/story spine, zone rects,
    /// POI ids/coords, gates (gate_resonance, gate_aldenmere_checkpoint,
    /// gate_aldenmere_vista), shrine, remnant_boss and
    /// marker_alba/tomas/vey anchors are preserved from v1; what changed
    /// is the composition around them (see Docs/CH1-MAP-V2.md).
    ///
    /// Landform first (settlement-and-natural-world-design): the NW
    /// corruption ridge and the N Aldenmere marble shelf are the high
    /// ground; water drains south. The Briar stream rises in the NE
    /// hills, runs down Briarford's east edge and spreads into the SE
    /// marsh — Briarford exists because the east-west track fords it
    /// there, with the market green and Alba's hearth on the west bank
    /// and the orchard on the east bank. The west stream is diverted
    /// into Millow's millrace along the village's west edge (mill and
    /// mill tower on the east bank, grain yard centre, fields south and
    /// east). Veywatch Post sits on the NE watch shoulder above the
    /// banner spine and the Aldenmere road: palisade, scout muster
    /// yard, barracks row, chapel garden, tower in the high NE corner.
    /// Corruption invades from the NW corner toward the SE (pools and
    /// crystals densest at the source, tendril fingers reaching for the
    /// north road and the Aldenmere junction, a broken defender line
    /// facing NW). The graves field reads directionally: broken marble
    /// battle line north, defender graves behind it, supply wagon and
    /// family plots south, retreat rubble toward the west gate.
    /// Stream/millrace water is authored as long thin "pool" footprints
    /// (pool_briar_stream_*, pool_briar_marsh, pool_millrace_*,
    /// pool_millow_stream_*) and BLOCKS movement (branch walk-test F2,
    /// 2026-12-26): each watercourse is continuous through its
    /// settlement reach and out the south boundary, so the only
    /// crossings are the authored Briarford ford (gap y -35..-28,
    /// stepping rubble at both edges) and the Millow footbridge (gap
    /// y -32..-28, signposted both banks). North of the settlements the
    /// streams head in open wilds, so walking around a source to the
    /// far bank is exploration, never a settlement entry. Corruption
    /// pools, wilds ponds and crater/clearing pools stay non-blocking
    /// hazard/shallow reads (no hazard-damage rule yet). A clean-water
    /// visual key + channel reaches for the extended footprints remain
    /// a VisualKeyMap follow-up (pool currently renders the
    /// corruption pool sprite).
    ///
    /// Route grammar: primary roads keep their v1 centrelines (banner
    /// spine x=42, sanctuary east leg y=13, south road y=-38, north
    /// road x=-42, Aldenmere road y=44, Millow/Veywatch diagonals,
    /// shrine shortcut desire line) so road ribbons stay valid.
    /// Secondary lanes form loops: Briarford green -> ford -> orchard
    /// rows -> ford, green -> west lane -> south-road gate, green ->
    /// south gate -> meadow lane; Millow north gate -> grain yard ->
    /// south field gate, east crater gate -> yard -> SE south-road
    /// gate, yard -> footbridge -> millrace bank; Veywatch south gate
    /// -> scout yard -> west postern (Aldenmere road) and east postern
    /// -> ridge lane -> banner fork. Banners are now decision-point
    /// pairs only (gates, forks, thresholds, memorial entry); road
    /// edges read from hedgerows, field fences, groves and stream
    /// banks instead of banner/rubble/tree stamping. Combat pockets
    /// (banner-road ambush bowl, graves east guard, corruption bowl,
    /// Aldenmere avenue) keep quiet negative space with cover at the
    /// edges only. Walls/fences are connected runs with authored gaps
    /// at gates; fence ids render wood, plain wall ids marble.
    ///
    /// Encounter placement lives in Gameplay/Enemies/
    /// WestEncounterPlacement.cs and is unchanged: every home stays
    /// clear of blocking props and of the blocking watercourses.
    /// Verticality (Docs/VERTICALITY-CH1.md): the opening spine keeps
    /// its band 0 -> 1 -> 2 terraces/stairs; three branch overlooks add
    /// band-1 high ground outside it (east ruin above the Veywatch
    /// ridge lane, south ruin above the graves memorial lane, wilds
    /// spire precinct above the north-road desire line), each entered
    /// by authored stairs and left by a signposted one-way drop that
    /// loops back to a road. The Aldenmere vista precinct gains a
    /// band-1 marble shelf: post-boss checkpoint entry climbs authored
    /// stairs to the locked city gate (gate line re-banded to the
    /// shelf; city side stays sealed in Ch.1). The causeway gains a
    /// band-1 south bay
    /// (branch walk-test F4): corridor 4u -> 6u deep, column out of
    /// the lane. Millow's footbridge branch gains a band-1 mill-bank
    /// overlook south of the crossing (secret glint on top, east-edge
    /// drop looping back along the orchard bank strip to the bridge;
    /// the mill buildings themselves stay band 0 so the candidate
    /// mill/silo sprites are not sunk). Three further band-1
    /// overlooks finish the deferred verticality dressing
    /// (VERTICALITY-CH1 #3/#4/#6, geometry corrected to safe
    /// footprints): Briarford orchard east bank, Veywatch watch
    /// shoulder east of the palisade, and the NW corruption ridge
    /// source corner clear of the guard pack. Each is entered by
    /// authored stairs, carries a secret glint, and leaves by a
    /// signposted one-way drop looping back to its branch lane;
    /// settlement buildings, candidate sprites and enemy homes stay
    /// band 0. Everything else is still flat band 0.
    /// Settlements are reachable before Dawnbrand by design (F1
    /// review): wide-linear branches grant no story flags, Alba's meal
    /// is flag-gated in AlbaInteraction, Tomas/Vey are markers with no
    /// interaction yet, and banner-shrine rest holds respawn until
    /// remnant_broken (QC-03). Only clearing/vista are gated.
    ///
    /// Scope ledger (eclipsia_game_dev caps): sanctuaries 2 used of West
    /// cap 3/region (first sanctuary + banner road shrine); settlements
    /// 3 used of &lt;=4/region (Briarford, Millow, Veywatch Post); bosses
    /// 1 existing remnant, 0 new; enemy families 0 new.
    ///
    /// Exits opened without breaking Ch.1:
    ///  1. Sanctuary east wall -> banner road: wall split around a 4u gap
    ///     with authored stairs down band 1 -> 0 (stairs_sanctuary_east).
    ///  2. Clearing north wall -> Aldenmere road: 4u gap in the band-2
    ///     retaining wall. Physically this is a one-way terrace DROP
    ///     (band 2 -> 0): ascending a band without stairs is impassable
    ///     under the HeightField band rule, so the clearing stays enterable
    ///     only via the causeway stairs behind the resonance gate.
    ///     Graph edge clearing -> aldenmere_approach requires flag
    ///     "remnant_broken", granted ONLY on boss defeat. No zone grants
    ///     it: entering the clearing grants nothing.
    ///  3. Crater SW rim -> Millow road: rim segments replaced leaving a
    ///     corner breach flanked by a rubble fan, wrecked wagon and
    ///     memorial graves (directional evidence, corridor kept open).
    ///  4. Aldenmere vista precinct is OPEN pre-boss (Q-8b teaser): the approach road
    ///     stays explorable in Ch.1 (approach only, Gate-Widow is Ch.2),
    ///     and the vista shelf is reachable through the open checkpoint
    ///     arch "gate_aldenmere_checkpoint" (non-blocking, split pylons);
    ///     the city gate line (A1) runs pylon-to-precinct-wall so the
    ///     city side stays unreachable in Ch.1.
    /// The Dawnbrand resonance gate remains the only way crater -> boss.
    ///
    /// Authoring format is one line per item, fixed argument order, so
    /// Tools/validate_west_map.py can parse this file + Gate1ALevel.cs and
    /// BFS-prove walkability headlessly (same convention as Gate 1A):
    ///   Prop(level, "id", x, y, w, h, band, blocking, tall, height, "kind")
    ///   Terrace(level, "id", x, y, w, h, band)
    ///   Stair(level, "id", x, y, w, h, fromBand, toBand, "x"|"y")
    ///   Zone(level, "id", x, y, w, h, intensity, "beat", "grantsFlag")
    ///   Edge(level, "from", "to", "requiresFlag")
    ///   Poi(level, "id", "Name", "kind", x, y, "zoneId")
    ///   RemoveProp(level, "id")
    /// </summary>
    public static class WestMapLevel
    {
        public const string RegionId = "west";
        public const string RemnantBrokenFlag = "remnant_broken";
        // Vista precinct checkpoint: blocker disabled on remnant_broken
        // (boss defeat), same wiring pattern as Gate1ALevel.ResonanceGateId.
        public const string AldenmereCheckpointGateId = "gate_aldenmere_checkpoint";

        public static LevelDef Build()
        {
            LevelDef level = Gate1ALevel.Build();
            level.Id = "west_region_greybox";
            level.GroundBounds = new Rect2(-64f, -64f, 128f, 128f);
            // Spawn, StartZone (crater) and GoalZone (clearing) unchanged.

            // ---- Open the enclosed opening (see header) ----
            RemoveProp(level, "sanct_wall_e");
            RemoveProp(level, "clear_wall_n");
            RemoveProp(level, "crater_rim_s");
            RemoveProp(level, "crater_rim_w");
            // Combat-quiet ground (environmental directive slice B):
            // hazard pools leave the combat centres for the rims, ids
            // and non-blocking read preserved. Clearing pools hug the
            // west/east arena walls clear of the pillars and boss home;
            // crater_pool_b sits on the SE rim clear of the teach pack;
            // approach_pool on the corridor SW rim clear of its homes.
            RemoveProp(level, "clear_pool_a");
            RemoveProp(level, "clear_pool_b");
            RemoveProp(level, "crater_pool_b");
            RemoveProp(level, "approach_pool");
            Prop(level, "clear_pool_a", -7.8f, 28.5f, 2.4f, 1.6f, 2, false, false, 0.05f, "pool");
            Prop(level, "clear_pool_b", 5.6f, 28.5f, 2.2f, 1.5f, 2, false, false, 0.05f, "pool");
            Prop(level, "crater_pool_b", 4.8f, -6.8f, 2f, 1.4f, 0, false, false, 0.05f, "pool");
            Prop(level, "approach_pool", 8.3f, -3.6f, 1.8f, 1.2f, 0, false, false, 0.05f, "pool");
            // No SetGrantsFlag: remnant_broken is boss-defeat only.

            // Reverse graph edges for the opening (physically two-way;
            // causeway return still passes the resonance gate).
            Edge(level, "approach", "crater", "");
            Edge(level, "sanctuary", "approach", "");
            Edge(level, "causeway", "sanctuary", "dawnbrand_resonance");
            Edge(level, "clearing", "causeway", "");

            // ---- Zones + intensity sawtooth (rects unchanged from v1;
            // west_wilds added last so its full-bounds rect is the ZoneAt
            // fallback for connective wilds)
            Zone(level, "banner_road", 22f, -20f, 30f, 44f, 0.30f, "combat", "");
            Zone(level, "briarford", 32f, -44f, 22f, 22f, 0.10f, "rest", "");
            Zone(level, "millow", -54f, -42f, 24f, 24f, 0.15f, "rest", "");
            Zone(level, "veywatch", 34f, 24f, 22f, 18f, 0.20f, "rest", ""); // starts at south fence y=24: no banner_road overlap (QC-07)
            Zone(level, "aldenmere_approach", -16f, 38f, 50f, 24f, 0.55f, "combat", "");
            Zone(level, "graves", -8f, -48f, 28f, 20f, 0.45f, "combat", "");
            Zone(level, "corruption_front", -58f, 26f, 32f, 32f, 0.75f, "combat", "");
            Zone(level, "west_wilds", -64f, -64f, 128f, 128f, 0.25f, "combat", ""); // connective traversal; authored pockets live in the named combat zones (QC-02)

            // ---- Edges: both ways unless gated / one-way drop ----
            Edge(level, "sanctuary", "banner_road", "");
            Edge(level, "banner_road", "sanctuary", "");
            Edge(level, "banner_road", "briarford", "");
            Edge(level, "briarford", "banner_road", "");
            Edge(level, "banner_road", "veywatch", "");
            Edge(level, "veywatch", "banner_road", "");
            Edge(level, "veywatch", "aldenmere_approach", "");
            Edge(level, "aldenmere_approach", "veywatch", "");
            Edge(level, "clearing", "aldenmere_approach", "remnant_broken");
            Edge(level, "crater", "west_wilds", "");
            Edge(level, "west_wilds", "crater", "");
            Edge(level, "approach", "west_wilds", "");
            Edge(level, "west_wilds", "approach", "");
            Edge(level, "west_wilds", "banner_road", "");
            Edge(level, "banner_road", "west_wilds", "");
            Edge(level, "west_wilds", "millow", "");
            Edge(level, "millow", "west_wilds", "");
            Edge(level, "west_wilds", "briarford", "");
            Edge(level, "briarford", "west_wilds", "");
            Edge(level, "west_wilds", "veywatch", "");
            Edge(level, "veywatch", "west_wilds", "");
            Edge(level, "west_wilds", "aldenmere_approach", "");
            Edge(level, "aldenmere_approach", "west_wilds", "");
            Edge(level, "west_wilds", "graves", "");
            Edge(level, "graves", "west_wilds", "");
            Edge(level, "west_wilds", "corruption_front", "");
            Edge(level, "corruption_front", "west_wilds", "");
            Edge(level, "millow", "graves", "");
            Edge(level, "graves", "millow", "");
            Edge(level, "graves", "briarford", "");
            Edge(level, "briarford", "graves", "");
            Edge(level, "millow", "corruption_front", "");
            Edge(level, "corruption_front", "millow", "");
            Edge(level, "corruption_front", "aldenmere_approach", "");
            Edge(level, "aldenmere_approach", "corruption_front", "");

            // ---- POIs (17, ids/coords unchanged): opening, settlements,
            // shrine, secrets, roads. Settlement POIs now sit on the
            // authored civic node: Briarford market green, Millow grain
            // yard, Veywatch scout yard.
            Poi(level, "awakening_crater", "Awakening Crater", "landmark", 2f, -3f, "crater");
            Poi(level, "sanctuary_awakening", "First Sanctuary", "sanctuary", 16f, 12f, "sanctuary");
            Poi(level, "remnant_clearing", "Remnant Clearing", "boss", 0f, 27f, "clearing");
            Poi(level, "banner_road_east", "Banner Road East", "road", 34f, 13f, "banner_road");
            Poi(level, "sanctuary_banner_road", "Banner Road Shrine", "sanctuary", 38.15f, -6.2f, "banner_road"); // aligned to shrine prop east face: west-side touch (35.2,-6.2) is within the 3u rest radius; respawn just east of the prop
            Poi(level, "banner_road_south", "Banner Road South", "road", 42f, -16f, "banner_road");
            Poi(level, "briarford", "Briarford", "village", 42f, -30f, "briarford");
            Poi(level, "veywatch_road", "Veywatch Scout Camp", "landmark", 42f, 22f, "banner_road"); // Q-8d minor, non-combat
            Poi(level, "veywatch_post", "Veywatch Post", "village", 44f, 30f, "veywatch");
            Poi(level, "millow_road", "Millow Road Cart", "secret", -24f, -18f, "west_wilds"); // Q-8d minor (was road micro)
            Poi(level, "millow", "Millow", "village", -42f, -30f, "millow");
            Poi(level, "south_graves_road", "South Graves Memorial", "secret", -18f, -38f, "west_wilds"); // Q-8d minor
            Poi(level, "graves_secret", "Battlefield Graves", "secret", 6f, -38f, "graves");
            Poi(level, "west_wilds_spire", "West Wilds Ruin Spire", "ruin", -30f, 8f, "west_wilds");
            Poi(level, "corruption_front_secret", "Corruption Front", "secret", -44f, 42f, "corruption_front");
            Poi(level, "aldenmere_road", "Aldenmere Road", "road", 0f, 44f, "aldenmere_approach");
            Poi(level, "aldenmere_gate_vista", "Aldenmere Gate Vista", "landmark", 16f, 53f, "aldenmere_approach"); // on the marble shelf (band 1), south of the locked city gate

            // ---- Region edge: boundary walls/cliffs, no gaps, authored
            // as one segment per 32u streaming cell (centre-owner rule;
            // per-cell segments keep every owner within the load ring).
            // ---- Q-8 border/crossing geometry (unified register):
            // 16 segments, continuous blocking coverage, diegetic kind
            // per segment (corruption crystal / retaining+city wall /
            // ridge rubble / deep-marsh pool / cordon gate). Crossing
            // mouths are closure props IN the border line: A2 x-38..-34
            // (n_0), S2 x-54..-50 (s_0), S1 x40..44 (s_3, lane x42),
            // E2 y-44..-41 (e_0, south-of-orchard lane), E1 y34..38
            // (e_3, east-postern lane). A1 is gate_aldenmere_vista
            // inside n_2. Greybox kinds only; final cliff/marsh/water
            // read is Q-2 (pool still renders corruption sprite).
            // Border pools: tall FLAG (blocks band-1 cells) but height
            // 0.05, pool kind = corruption-pool sprite; diegetic marsh
            // read is NOT proven here, it is a Q-2 condition (water/
            // marsh key + dressing). Literal invisible-wall = none.
            // west_edge_n_0: corruption ridge (A2 mouth x-38..-34)
            Prop(level, "west_edge_n_0_a", -64f, 63f, 16f, 1f, 0, true, true, 3.5f, "crystal"); // NW corruption ridge spine
            Prop(level, "west_edge_n_0_b", -48f, 63f, 10f, 1f, 0, true, true, 2.8f, "crystal");
            Prop(level, "crossing_a2_corruption_seal", -38f, 63f, 4f, 1f, 0, true, true, 2.6f, "crystal"); // A2 mouth closure: corruption/resonance seal in border line
            Prop(level, "west_edge_n_0_c", -34f, 63f, 2f, 1f, 0, true, true, 3.2f, "crystal");
            // west_edge_n_1: Aldenmere marble shelf retaining wall (built, labelled; Phase B cliff)
            Prop(level, "west_edge_n_1_a", -32f, 63f, 8f, 1f, 0, true, true, 3.5f, "wall"); // retaining wall, not generic perimeter
            Prop(level, "west_edge_n_1_b", -24f, 63f, 8f, 1f, 0, true, true, 3.5f, "wall");
            Prop(level, "west_edge_n_1_c", -16f, 63f, 8f, 1f, 0, true, true, 3.2f, "wall");
            Prop(level, "west_edge_n_1_d", -8f, 63f, 8f, 1f, 0, true, true, 3.5f, "wall");
            // west_edge_n_2: Aldenmere city precinct wall (A1 gate inside at y54)
            Prop(level, "west_edge_n_2_a", 0f, 63f, 8f, 1f, 0, true, true, 3.5f, "wall"); // city wall is the diegetic reason
            Prop(level, "west_edge_n_2_b", 8f, 63f, 8f, 1f, 0, true, true, 3.5f, "wall");
            Prop(level, "west_edge_n_2_c", 16f, 63f, 8f, 1f, 0, true, true, 3.5f, "wall");
            Prop(level, "west_edge_n_2_d", 24f, 63f, 8f, 1f, 0, true, true, 3.2f, "wall");
            // west_edge_n_3: NE watch hills ridge (E1 continuation only; mouth is on e_3)
            Prop(level, "west_edge_n_3_a", 32f, 63f, 8f, 1f, 0, true, true, 2.8f, "rubble"); // ridge
            Prop(level, "west_edge_n_3_b", 40f, 63f, 8f, 1f, 0, true, true, 3.4f, "rubble");
            Prop(level, "west_edge_n_3_c", 48f, 63f, 8f, 1f, 0, true, true, 2.6f, "rubble");
            Prop(level, "west_edge_n_3_d", 56f, 63f, 8f, 1f, 0, true, true, 3.2f, "rubble");
            // west_edge_s_0: millrace marsh (S2 mouth x-54..-50)
            Prop(level, "west_edge_s_0_a", -64f, -64f, 10f, 1f, 0, true, true, 0.05f, "pool"); // deep marsh, blocking water
            Prop(level, "crossing_s2_deep_marsh", -54f, -64f, 4f, 1f, 0, true, true, 0.05f, "pool"); // S2 mouth closure: deep marsh under broken footbridge
            Prop(level, "west_edge_s_0_b", -50f, -64f, 10f, 1f, 0, true, true, 0.05f, "pool");
            Prop(level, "west_edge_s_0_c", -40f, -64f, 8f, 1f, 0, true, true, 0.05f, "pool");
            // west_edge_s_1: broken Exodus embankment + graves edge
            Prop(level, "west_edge_s_1_a", -32f, -64f, 8f, 1f, 0, true, true, 1.8f, "rubble"); // embankment
            Prop(level, "west_edge_s_1_b", -24f, -64f, 8f, 1f, 0, true, true, 2.2f, "rubble");
            Prop(level, "west_edge_s_1_c", -16f, -64f, 8f, 1f, 0, true, true, 1.6f, "rubble");
            Prop(level, "west_edge_s_1_d", -8f, -64f, 8f, 1f, 0, true, true, 2f, "rubble");
            // west_edge_s_2: marsh west flank of S1 (no mouth here; lane x42 is in s_3)
            Prop(level, "west_edge_s_2_a", 0f, -64f, 8f, 1f, 0, true, true, 0.05f, "pool"); // marsh flank
            Prop(level, "west_edge_s_2_b", 8f, -64f, 8f, 1f, 0, true, true, 0.05f, "pool");
            Prop(level, "west_edge_s_2_c", 16f, -64f, 8f, 1f, 0, true, true, 0.05f, "pool");
            Prop(level, "west_edge_s_2_d", 24f, -64f, 8f, 1f, 0, true, true, 0.05f, "pool");
            // west_edge_s_3: SE Briar marsh + flooded causeway (S1 mouth x40..44)
            Prop(level, "west_edge_s_3_a", 32f, -64f, 8f, 1f, 0, true, true, 0.05f, "pool"); // marsh
            Prop(level, "crossing_s1_flood", 40f, -64f, 4f, 1f, 0, true, true, 0.05f, "pool"); // S1 mouth closure: flooded Exodus causeway in border line
            Prop(level, "west_edge_s_3_b", 44f, -64f, 12f, 1f, 0, true, true, 0.05f, "pool");
            Prop(level, "west_edge_s_3_c", 56f, -64f, 8f, 1f, 0, true, true, 0.05f, "pool");
            // west_edge_w_0: headwater marsh
            Prop(level, "west_edge_w_0_a", -64f, -63f, 1f, 7.875f, 0, true, true, 0.05f, "pool"); // deep marsh
            Prop(level, "west_edge_w_0_b", -64f, -55.125f, 1f, 7.875f, 0, true, true, 0.05f, "pool");
            Prop(level, "west_edge_w_0_c", -64f, -47.25f, 1f, 7.875f, 0, true, true, 0.05f, "pool");
            Prop(level, "west_edge_w_0_d", -64f, -39.375f, 1f, 7.875f, 0, true, true, 0.05f, "pool");
            // west_edge_w_1: wilds ridge / spire foothills cliff
            Prop(level, "west_edge_w_1_a", -64f, -31.5f, 1f, 7.875f, 0, true, true, 3f, "rubble"); // ridge cliff
            Prop(level, "west_edge_w_1_b", -64f, -23.625f, 1f, 7.875f, 0, true, true, 2.6f, "rubble");
            Prop(level, "west_edge_w_1_c", -64f, -15.75f, 1f, 7.875f, 0, true, true, 3.4f, "rubble");
            Prop(level, "west_edge_w_1_d", -64f, -7.875f, 1f, 7.875f, 0, true, true, 2.8f, "rubble");
            // west_edge_w_2: wilds ridge cliff (north road turns east, no west promise)
            Prop(level, "west_edge_w_2_a", -64f, 0f, 1f, 7.875f, 0, true, true, 2.8f, "rubble"); // ridge cliff
            Prop(level, "west_edge_w_2_b", -64f, 7.875f, 1f, 7.875f, 0, true, true, 3.2f, "rubble");
            Prop(level, "west_edge_w_2_c", -64f, 15.75f, 1f, 7.875f, 0, true, true, 2.6f, "rubble");
            Prop(level, "west_edge_w_2_d", -64f, 23.625f, 1f, 7.875f, 0, true, true, 3f, "rubble");
            // west_edge_w_3: NW corruption ridge source
            Prop(level, "west_edge_w_3_a", -64f, 31.5f, 1f, 7.875f, 0, true, true, 3.2f, "crystal"); // corruption ridge
            Prop(level, "west_edge_w_3_b", -64f, 39.375f, 1f, 7.875f, 0, true, true, 2.6f, "crystal");
            Prop(level, "west_edge_w_3_c", -64f, 47.25f, 1f, 7.875f, 0, true, true, 3.5f, "crystal");
            Prop(level, "west_edge_w_3_d", -64f, 55.125f, 1f, 7.875f, 0, true, true, 2.8f, "crystal");
            // west_edge_e_0: Briar marsh deepening (E2 mouth y-44..-41, south-of-orchard lane)
            Prop(level, "west_edge_e_0_a", 63f, -63f, 1f, 7.875f, 0, true, true, 0.05f, "pool"); // deep marsh
            Prop(level, "west_edge_e_0_b", 63f, -55.125f, 1f, 7.875f, 0, true, true, 0.05f, "pool");
            Prop(level, "west_edge_e_0_c", 63f, -47.25f, 1f, 3.25f, 0, true, true, 0.05f, "pool");
            Prop(level, "crossing_e2_deep_marsh", 63f, -44f, 1f, 3f, 0, true, true, 0.05f, "pool"); // E2 mouth closure: deep marsh beyond broken planks
            Prop(level, "west_edge_e_0_d", 63f, -41f, 1f, 9.5f, 0, true, true, 0.05f, "pool");
            // west_edge_e_1: briar thicket + drainage ditch (NOT stream; stream is x~50)
            Prop(level, "west_edge_e_1_a", 63f, -31.5f, 1f, 7.875f, 0, true, true, 0.05f, "pool"); // ditch water, thicket dressing west
            Prop(level, "west_edge_e_1_b", 63f, -23.625f, 1f, 7.875f, 0, true, true, 0.05f, "pool");
            Prop(level, "west_edge_e_1_c", 63f, -15.75f, 1f, 7.875f, 0, true, true, 0.05f, "pool");
            Prop(level, "west_edge_e_1_d", 63f, -7.875f, 1f, 7.875f, 0, true, true, 0.05f, "pool");
            // west_edge_e_2: east ruin ridge / watch shoulder cliff
            Prop(level, "west_edge_e_2_a", 63f, 0f, 1f, 7.875f, 0, true, true, 2.6f, "rubble"); // ridge cliff
            Prop(level, "west_edge_e_2_b", 63f, 7.875f, 1f, 7.875f, 0, true, true, 3.2f, "rubble");
            Prop(level, "west_edge_e_2_c", 63f, 15.75f, 1f, 7.875f, 0, true, true, 2.8f, "rubble");
            Prop(level, "west_edge_e_2_d", 63f, 23.625f, 1f, 7.875f, 0, true, true, 3.4f, "rubble");
            // west_edge_e_3: NE ridge + church cordon (E1 mouth y34..38, postern lane)
            Prop(level, "west_edge_e_3_a", 63f, 31.5f, 1f, 2.5f, 0, true, true, 3.2f, "rubble"); // ridge south of E1 mouth
            Prop(level, "crossing_e1_cordon", 63f, 34f, 1f, 4f, 0, true, true, 2.6f, "gate"); // E1 mouth closure: church cordon in border line, aligned signpost_vey_east_postern (54,35.5)
            Prop(level, "west_edge_e_3_b", 63f, 38f, 1f, 9.25f, 0, true, true, 2.8f, "rubble");
            Prop(level, "west_edge_e_3_c", 63f, 47.25f, 1f, 7.875f, 0, true, true, 3.4f, "rubble");
            Prop(level, "west_edge_e_3_d", 63f, 55.125f, 1f, 7.875f, 0, true, true, 2.6f, "rubble");
            // ---- Q-8 crossing aprons + border dressing + cadence pockets
            Prop(level, "gate_s1_causeway_barrier", 40f, -62.2f, 4f, 0.8f, 0, true, true, 2.6f, "gate"); // church barrier on dry north end of flooded causeway
            Prop(level, "banner_s1_a", 39.2f, -60.5f, 0.3f, 0.3f, 0, true, true, 2.8f, "banner");
            Prop(level, "banner_s1_b", 44.6f, -60.5f, 0.3f, 0.3f, 0, true, true, 2.8f, "banner");
            Prop(level, "signpost_s1_causeway", 38.6f, -59.8f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost");
            Prop(level, "rubble_s1_causeway_w", 38.8f, -62f, 1f, 3f, 0, true, false, 0.9f, "rubble"); // causeway stones west flank
            Prop(level, "rubble_s1_causeway_e", 44.2f, -62f, 1f, 3f, 0, true, false, 0.9f, "rubble"); // causeway stones east flank
            Prop(level, "rubble_s2_bridge_stub", -53.2f, -61.2f, 2.4f, 1.2f, 0, true, false, 0.9f, "rubble"); // broken footbridge stub, mouth x-54..-50
            Prop(level, "signpost_s2_ford", -55.5f, -58.5f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost"); // west-bank apron
            Prop(level, "crystal_s2_tendril", -48.5f, -61f, 0.8f, 0.8f, 0, true, true, 2.6f, "crystal"); // corruption tendril east bank
            Prop(level, "pool_s2_tendril", -49f, -59.5f, 3f, 2f, 0, false, false, 0.05f, "pool"); // non-blocking tendril read
            Prop(level, "banner_e1_a", 61.8f, 33.4f, 0.3f, 0.3f, 0, true, true, 2.8f, "banner"); // cordon banner south
            Prop(level, "banner_e1_b", 61.8f, 38.3f, 0.3f, 0.3f, 0, true, true, 2.8f, "banner"); // cordon banner north
            Prop(level, "signpost_e1_postern", 61.5f, 32.8f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost");
            Prop(level, "rubble_e2_causeway_stub", 60.8f, -43.2f, 1.8f, 1.2f, 0, true, false, 0.9f, "rubble"); // broken causeway planks at E2 mouth
            Prop(level, "signpost_e2_causeway", 57.5f, -41.5f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost"); // south lane, south of orchard_fence_s
            Prop(level, "bush_e2_marsh_reeds", 61.5f, -45.5f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush"); // marsh reeds south flank
            Prop(level, "crystal_a2_a", -39.5f, 61f, 0.8f, 0.8f, 0, true, true, 2.4f, "crystal"); // seal flank crystal
            Prop(level, "pool_a2_tendril", -37f, 59.5f, 3f, 2f, 0, false, false, 0.05f, "pool"); // non-blocking corruption density south of seal
            Prop(level, "signpost_a2_aqueduct", -33f, 60.5f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost");
            Prop(level, "banner_a1_cordon_a", 10.5f, 52.8f, 0.3f, 0.3f, 1, true, true, 2.8f, "banner"); // A1 cordon dressing, shelf band 1
            Prop(level, "banner_a1_cordon_b", 21.2f, 52.8f, 0.3f, 0.3f, 1, true, true, 2.8f, "banner");
            Prop(level, "column_border_n3_spur", 40f, 60.5f, 0.9f, 0.9f, 0, true, true, 4f, "column");
            Prop(level, "rubble_border_n1_a", -24f, 60.5f, 2.6f, 1f, 0, true, false, 0.9f, "rubble"); // retaining-wall foot rubble
            Prop(level, "bush_border_n1_a", -8f, 61f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "bush_border_s3_a", 52f, -60.5f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush"); // marsh reeds
            Prop(level, "bush_border_s2_a", 14f, -61f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush"); // marsh reeds
            Prop(level, "bush_border_s0_a", -60f, -60.5f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush"); // marsh reeds
            Prop(level, "bush_border_w0_a", -61.5f, -50f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush"); // marsh reeds
            Prop(level, "bush_border_e0_a", 60f, -52f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush"); // marsh reeds
            Prop(level, "bush_border_e1_a", 60.5f, -18f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush"); // briar thicket
            Prop(level, "tree_border_e1_a", 60.5f, -8f, 0.8f, 0.8f, 0, true, true, 3f, "tree"); // briar thicket
            Prop(level, "tree_border_w1_a", -61.5f, -20f, 0.8f, 0.8f, 0, true, true, 3f, "tree");
            Prop(level, "crystal_border_w3_a", -61f, 52f, 0.8f, 0.8f, 0, true, true, 2.6f, "crystal");
            Prop(level, "pool_border_n0_a", -58f, 58f, 4f, 2.5f, 0, false, false, 0.05f, "pool"); // corruption density gradient
            Prop(level, "wagon_millow_road_cart", -26.5f, -15.5f, 2.4f, 1.3f, 0, true, true, 3.2f, "wagon"); // herb-cart wreck
            Prop(level, "rubble_millow_road_cart", -22.5f, -20.5f, 2f, 1f, 0, true, false, 0.9f, "rubble");
            Prop(level, "marker_millow_road_lore", -23.5f, -17f, 0.5f, 0.5f, 0, false, false, 0.7f, "marker"); // lore glint
            Prop(level, "grave_south_memorial_a", -19.5f, -36.5f, 0.6f, 1f, 0, true, false, 0.8f, "grave"); // south graves memorial
            Prop(level, "grave_south_memorial_b", -16.5f, -39.5f, 0.6f, 1f, 0, true, false, 0.8f, "grave");
            Prop(level, "marker_south_memorial_lore", -18f, -37.2f, 0.5f, 0.5f, 0, false, false, 0.7f, "marker"); // lore glint
            Prop(level, "stall_veywatch_scout_camp", 45.5f, 19.5f, 2.2f, 1.2f, 0, true, true, 3.2f, "stall"); // scout camp, non-combat
            Prop(level, "banner_veywatch_scout_camp", 44.8f, 22.5f, 0.3f, 0.3f, 0, true, true, 2.8f, "banner");
            Prop(level, "marker_veywatch_scout_lore", 46.5f, 21.5f, 0.5f, 0.5f, 0, false, false, 0.7f, "marker"); // lore glint
            Prop(level, "signpost_north_road_spire", -40.2f, 18f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost"); // north-road spire pull (Millow->corruption leg)

            // ---- Battlefield spine evidence (Gate 1A geometry itself is
            // untouched; v2 authors the directional story around it):
            // memorial graves south of the crater rim, a fallen shield
            // line + reclaiming growth in the south battlefield meadow,
            // a collapsed column north of the sanctuary east leg.
            Prop(level, "grave_spine_a", -2f, -12f, 0.6f, 1f, 0, true, false, 0.8f, "grave");
            Prop(level, "grave_spine_b", 1f, -12.5f, 0.6f, 1f, 0, true, false, 0.8f, "grave");
            Prop(level, "rubble_spine_battle", 18f, -10f, 2.6f, 1f, 0, true, false, 0.9f, "rubble");
            Prop(level, "bush_spine_reclaim", 20.5f, -14f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "rubble_causeway_fallen", 24f, 20f, 3f, 1f, 0, true, false, 0.9f, "rubble");

            // ---- Exit 1: sanctuary east gap + stairs down to banner road.
            // Pilgrim camp on the north verge (stall + wagon + grove) is
            // the rest beat before the fork; stair foot reads by growth,
            // not a banner pair.
            Stair(level, "stairs_sanctuary_east", 22.6f, 11f, 4f, 4f, 1, 0, "x");
            Prop(level, "sanct_wall_e_south", 22f, 8f, 0.6f, 3f, 0, true, true, 1.6f, "wall");
            Prop(level, "sanct_wall_e_north", 22f, 15f, 0.6f, 3f, 0, true, true, 1.6f, "wall");
            Prop(level, "stairs_sanct_e_side_s", 22.6f, 10.4f, 4f, 0.6f, 0, true, true, 1.6f, "wall");
            Prop(level, "stairs_sanct_e_side_n", 22.6f, 15f, 4f, 0.6f, 0, true, true, 1.6f, "wall");
            Prop(level, "bush_sanct_east_a", 27.2f, 10f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "bush_sanct_east_b", 27.2f, 15.6f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "stall_pilgrim_camp", 27.8f, 17.8f, 2.2f, 1.2f, 0, true, true, 3.2f, "stall");
            Prop(level, "stall_sanct_pilgrim", 10f, 12.3f, 2.2f, 1.2f, 1, true, true, 3.2f, "stall"); // pilgrim stall flush inside the sanctuary west wall (x10 = wall inner face), causeway lane north; east edge x12.2 keeps Nia's (13,13) escort waypoint clear of her 0.3 foot half-width
            Prop(level, "bush_sanct_garden_ne", 20.8f, 16.8f, 0.9f, 0.6f, 1, true, false, 1.15f, "bush"); // sanctuary garden NE
            Prop(level, "bush_sanct_garden_nw", 10.8f, 16.6f, 0.9f, 0.6f, 1, true, false, 1.15f, "bush"); // sanctuary garden NW
            Prop(level, "wagon_pilgrim_camp", 30.8f, 18.6f, 2.4f, 1.3f, 0, true, true, 3.2f, "wagon");
            Prop(level, "wall_pilgrim_yard", 27.4f, 16.4f, 3f, 0.4f, 0, true, false, 1.1f, "wall"); // pilgrim camp yard south wall, road leg south of it
            Prop(level, "tree_pilgrim_camp", 26.5f, 19f, 0.8f, 0.8f, 0, true, true, 3f, "tree");
            // Causeway decision point read from the terrace: signpost at
            // the west mouth + north mate for the causeway banner.
            Prop(level, "signpost_sanct_west", 11.2f, 13.6f, 0.3f, 0.3f, 1, true, true, 1.9f, "signpost");
            Prop(level, "cause_banner_north", 7.5f, 17.2f, 0.3f, 0.3f, 1, true, true, 2.8f, "banner");

            // ---- Exit 2: clearing north gap (one-way band-2 drop). The
            // landing is a memorial threshold (graves flanking the drop
            // road), not a banner pair; arena signposting is unchanged.
            Prop(level, "clear_wall_n_west", -8f, 34f, 6f, 0.6f, 0, true, true, 1.6f, "wall");
            Prop(level, "clear_wall_n_east", 2f, 34f, 6f, 0.6f, 0, true, true, 1.6f, "wall");
            Prop(level, "grave_clear_landing_a", -4.5f, 36.5f, 0.6f, 1f, 0, true, false, 0.8f, "grave");
            Prop(level, "grave_clear_landing_b", 4.5f, 36.5f, 0.6f, 1f, 0, true, false, 0.8f, "grave");
            Prop(level, "signpost_clear_north", 4f, 36.2f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost");
            Prop(level, "signpost_clear_north_inside", -3.2f, 32.8f, 0.3f, 0.3f, 2, true, true, 1.9f, "signpost");
            Prop(level, "banner_clear_south_a", -1.8f, 23.2f, 0.3f, 0.3f, 2, true, true, 2.8f, "banner");
            Prop(level, "banner_clear_south_b", 3.8f, 23.2f, 0.3f, 0.3f, 2, true, true, 2.8f, "banner");
            Prop(level, "signpost_clear_south", 6.2f, 23f, 0.3f, 0.3f, 2, true, true, 1.9f, "signpost");

            // ---- Exit 3: crater SW rim breach -> Millow road. Collapsed
            // corner: rubble fan thrown outward (SW), wrecked supply
            // wagon north of the track, memorial graves south of it.
            Prop(level, "crater_rim_s_east", -3f, -8f, 11f, 1f, 0, true, false, 2.2f, "wall");
            Prop(level, "crater_rim_w_north", -8f, -3f, 1f, 9f, 0, true, false, 2.2f, "wall");
            Prop(level, "rubble_crater_sw_a", -4.2f, -9.8f, 1.8f, 1f, 0, true, false, 0.9f, "rubble");
            Prop(level, "rubble_crater_sw_b", -9.8f, -4.2f, 1f, 1.8f, 0, true, false, 0.9f, "rubble");
            Prop(level, "rubble_crater_sw_fan", -7.5f, -11.5f, 2.2f, 1.1f, 0, true, false, 0.9f, "rubble");
            Prop(level, "wagon_crater_breach", -14f, -6.2f, 2.4f, 1.3f, 0, true, true, 3.2f, "wagon");
            Prop(level, "grave_crater_breach_a", -6f, -13.5f, 0.6f, 1f, 0, true, false, 0.8f, "grave");
            Prop(level, "grave_crater_breach_b", -8.5f, -14f, 0.6f, 1f, 0, true, false, 0.8f, "grave");
            Prop(level, "signpost_crater_sw", -12.5f, -9.5f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost");

            // ---- Banner road: east-west leg (y=13) to the north-south
            // spine (x=42, Briarford <-> Veywatch). Edges are landform:
            // field fence + pilgrim grove north, hedgerow south, field
            // fence east of the spine, shrine grove west. Banners only
            // at the fork (diagonal pair) and the required spine pair.
            Prop(level, "banner_fork_a", 38.8f, 16.2f, 0.3f, 0.3f, 0, true, true, 2.8f, "banner");
            Prop(level, "banner_fork_b", 45.2f, 9.8f, 0.3f, 0.3f, 0, true, true, 2.8f, "banner");
            Prop(level, "signpost_banner_fork", 39.2f, 16.4f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost");
            Prop(level, "fence_banner_field_n", 33f, 17.5f, 6f, 0.5f, 0, true, false, 1.1f, "wall");
            Prop(level, "rubble_road_e_a", 40f, 17.6f, 1.8f, 0.9f, 0, true, false, 0.9f, "rubble");
            Prop(level, "bush_banner_hedge_a", 28.5f, 9.2f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "bush_banner_hedge_b", 32.6f, 8.9f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "bush_banner_hedge_c", 37f, 9.2f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "tree_spine_grove_a", 36.5f, 20f, 0.8f, 0.8f, 0, true, true, 3f, "tree");
            Prop(level, "tree_spine_grove_b", 34f, 22.5f, 0.8f, 0.8f, 0, true, true, 3f, "tree");
            Prop(level, "banner_spine_m_a", 39f, -4f, 0.3f, 0.3f, 0, true, true, 2.8f, "banner");
            Prop(level, "banner_spine_m_b", 45f, -4f, 0.3f, 0.3f, 0, true, true, 2.8f, "banner");
            Prop(level, "bush_spine_hedge_a", 46.5f, 2f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "bush_spine_hedge_b", 46.5f, -10f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "fence_spine_field_e", 46.8f, -18f, 0.5f, 6f, 0, true, false, 1.1f, "wall");
            Prop(level, "signpost_spine_south", 45.8f, -18.5f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost");

            // ---- Banner road shrine precinct (2nd sanctuary): grove
            // enclosure with west entry from the shortcut desire line and
            // east entry from the spine; columns frame the west approach,
            // pilgrim grave + growth south. Shrine prop/POI unchanged.
            Prop(level, "shrine_banner_road", 35.5f, -7f, 2.4f, 1.6f, 0, true, true, 4f, "shrine");
            Prop(level, "column_shrine_road_a", 34.2f, -4.2f, 0.7f, 0.7f, 0, true, true, 3f, "column");
            Prop(level, "column_shrine_road_b", 34.2f, -9.8f, 0.7f, 0.7f, 0, true, true, 3f, "column");
            Prop(level, "fence_shrine_grove_n", 33.5f, -5f, 0.5f, 2.5f, 0, true, false, 1.1f, "wall");
            Prop(level, "fence_shrine_grove_s", 33.5f, -11f, 0.5f, 2.5f, 0, true, false, 1.1f, "wall");
            Prop(level, "tree_shrine_grove_a", 33f, -12.5f, 0.8f, 0.8f, 0, true, true, 3f, "tree");
            Prop(level, "tree_shrine_grove_b", 37.5f, -11.5f, 0.8f, 0.8f, 0, true, true, 3f, "tree");
            Prop(level, "tree_shrine_grove_c", 37.5f, -1.8f, 0.8f, 0.8f, 0, true, true, 3f, "tree");
            Prop(level, "grave_shrine_pilgrim", 34f, -13f, 0.6f, 1f, 0, true, false, 0.8f, "grave");
            Prop(level, "bush_shrine_grove", 38.6f, -10.6f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "wall_shrine_grove_e_s", 39.8f, -11f, 0.5f, 2.5f, 0, true, false, 1.1f, "wall"); // shrine grove east wall south run, spine lane east
            Prop(level, "wall_shrine_grove_e_n", 39.8f, -5f, 0.5f, 2.5f, 0, true, false, 1.1f, "wall"); // shrine grove east wall north run, east entry gap between runs
            Prop(level, "stall_shrine_pilgrim", 33.6f, -15f, 2.2f, 1.2f, 0, true, true, 3.2f, "stall"); // pilgrim stall south of the shrine grove
            Prop(level, "signpost_shrine_road", 45.5f, -6f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost");
            // Shortcut desire line shrine -> sanctuary east stairs:
            // required banner pair at its midpoint; the ambush bowl west
            // of the spine stays quiet, cover rubble at its west edge.
            Prop(level, "banner_shortcut_a", 35.2f, 5.2f, 0.3f, 0.3f, 0, true, true, 2.8f, "banner");
            Prop(level, "banner_shortcut_b", 30.6f, 2.1f, 0.3f, 0.3f, 0, true, true, 2.8f, "banner");
            Prop(level, "rubble_shortcut_cover", 29.5f, 0.2f, 1.8f, 1f, 0, true, false, 0.9f, "rubble");

            // ---- Briarford (SE village, rest; Sister Alba first-meal
            // place — marker only, no dialogue). Founding logic: ford
            // over the Briar stream (east edge) where the east-west track
            // crosses; market green + well + stalls + market-cross tower
            // on the west bank, Alba's hearth house NE of the green,
            // hearth row west, cottages + kitchen gardens south, orchard
            // rows on the east bank. Lanes loop green <-> west lane <->
            // south-road gate, green <-> south gate <-> meadow lane and
            // green -> ford lane -> orchard -> ford. Fences are connected
            // runs; the stream itself is the east edge, hedge segments
            // north/south of the ford gap.
            Prop(level, "pool_briar_stream_north", 50f, -15f, 1.8f, 6.5f, 0, true, false, 0.05f, "pool"); // blocking watercourse (F2)
            Prop(level, "pool_briar_stream_a", 49.8f, -28f, 1.8f, 13f, 0, true, false, 0.05f, "pool"); // continuous to stream_north; ford gap is south of y=-28
            Prop(level, "pool_briar_stream_b", 49.8f, -48.5f, 1.8f, 13.5f, 0, true, false, 0.05f, "pool"); // ford gap y -35..-28, then continuous to the marsh
            Prop(level, "pool_briar_marsh", 49f, -63f, 3.2f, 14.5f, 0, true, false, 0.05f, "pool"); // marsh outflow to the south boundary: no wade-around
            Prop(level, "briar_fence_n_w", 33f, -22.5f, 6.5f, 0.5f, 0, true, false, 1.1f, "wall");
            Prop(level, "briar_fence_n_e", 44.5f, -22.5f, 6f, 0.5f, 0, true, false, 1.1f, "wall");
            Prop(level, "briar_fence_w_n", 32.5f, -35.5f, 0.5f, 13f, 0, true, false, 1.1f, "wall");
            Prop(level, "briar_fence_w_s", 32.5f, -44f, 0.5f, 4.5f, 0, true, false, 1.1f, "wall");
            Prop(level, "briar_fence_s_w", 33f, -44.5f, 7f, 0.5f, 0, true, false, 1.1f, "wall");
            Prop(level, "briar_fence_s_e", 44f, -44.5f, 6f, 0.5f, 0, true, false, 1.1f, "wall");
            Prop(level, "briar_fence_stream_n", 49.3f, -27f, 0.5f, 4.5f, 0, true, false, 1.1f, "wall"); // bank hedge east of house_briar_d (was through its east edge)
            Prop(level, "briar_fence_stream_s", 49.3f, -44f, 0.5f, 9f, 0, true, false, 1.1f, "wall"); // bank hedge east of house_briar_c, ford gap unchanged
            Prop(level, "orchard_fence_n", 51f, -24.5f, 9.5f, 0.5f, 0, true, false, 1.1f, "wall"); // west end meets the stream: no bank slit into the orchard
            Prop(level, "orchard_fence_e", 60f, -40f, 0.5f, 15.5f, 0, true, false, 1.1f, "wall");
            Prop(level, "orchard_fence_s", 51f, -40.5f, 9.5f, 0.5f, 0, true, false, 1.1f, "wall");
            Prop(level, "house_briar_a", 33.6f, -27.9f, 3f, 1.7f, 0, true, true, 4f, "house");
            Prop(level, "house_briar_b", 35.1f, -31.8f, 3f, 1.7f, 0, true, true, 4f, "house");
            Prop(level, "bush_briar_yard", 34.2f, -29.6f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush"); // hearth-row yard between houses a/b
            Prop(level, "wall_briar_yard", 33.4f, -29.9f, 0.4f, 2f, 0, true, false, 1.1f, "wall"); // yard wall closing the a/b gap west side
            Prop(level, "wall_briar_hearth_west", 45.6f, -29.5f, 0.4f, 2.2f, 0, true, false, 1.1f, "wall"); // Alba hearth yard west wall, ford lane stays east
            Prop(level, "house_briar_c", 45.9f, -39f, 3f, 1.7f, 0, true, true, 4f, "house");
            Prop(level, "bush_briar_workshop", 44.9f, -37.6f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush"); // workshop bush west of house_briar_c (west of the shifted house, clear of its corner)
            Prop(level, "house_briar_d", 46f, -26.8f, 3f, 1.7f, 0, true, true, 4f, "house");
            Prop(level, "house_briar_e", 33.6f, -41.4f, 3f, 1.7f, 0, true, true, 4f, "house");
            Prop(level, "wall_briar_garden_e", 33.5f, -39.6f, 3.5f, 0.4f, 0, true, false, 1.1f, "wall"); // kitchen-garden wall north of house_briar_e
            Prop(level, "house_briar_f", 41f, -41.5f, 3f, 1.7f, 0, true, true, 4f, "house");
            Prop(level, "column_briar_tower", 38.2f, -29.5f, 1f, 1f, 0, true, true, 6f, "column");
            Prop(level, "marker_alba", 44.5f, -27.5f, 0.5f, 0.5f, 0, false, false, 1.3f, "marker");
            Prop(level, "well_briarford", 39.3f, -28.3f, 1.6f, 1.2f, 0, true, true, 2.8f, "well");
            Prop(level, "rubble_briar_stall_a", 44.2f, -34.6f, 2.2f, 1.2f, 0, true, true, 3.2f, "stall");
            Prop(level, "rubble_briar_stall_b", 38.8f, -33.8f, 2.2f, 1.2f, 0, true, true, 3.2f, "stall");
            Prop(level, "wagon_briar_market", 46.2f, -36.5f, 2.4f, 1.3f, 0, true, true, 3.2f, "wagon"); // market service wagon SE of the stalls, clear of house_briar_c
            Prop(level, "signpost_briarford", 39.2f, -24f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost");
            Prop(level, "banner_briar_gate_a", 39.4f, -21f, 0.3f, 0.3f, 0, true, true, 2.8f, "banner");
            Prop(level, "banner_briar_gate_b", 44.4f, -21f, 0.3f, 0.3f, 0, true, true, 2.8f, "banner");
            Prop(level, "bush_briarford_gate", 36.35f, -23.7f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "bush_briar_garden_a", 35f, -38.8f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "bush_briar_garden_b", 37f, -38.8f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "bush_briar_garden_c", 46.5f, -41.5f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "briar_fence_hearth_yard", 46f, -24.8f, 3.5f, 0.4f, 0, true, false, 1.1f, "wall");
            Prop(level, "tree_briar_a", 35f, -24.8f, 0.8f, 0.8f, 0, true, true, 3f, "tree");
            Prop(level, "tree_briar_b", 48f, -41f, 0.8f, 0.8f, 0, true, true, 3f, "tree");
            Prop(level, "rubble_ford_step_a", 49.9f, -34.8f, 1.6f, 0.8f, 0, true, false, 0.9f, "rubble");
            Prop(level, "rubble_ford_step_b", 49.9f, -28.8f, 1.6f, 0.8f, 0, true, false, 0.9f, "rubble");
            Prop(level, "signpost_ford", 48f, -27.8f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost");
            Prop(level, "tree_orchard_a", 53.2f, -27.3f, 0.8f, 0.8f, 0, true, true, 3f, "tree");
            Prop(level, "tree_orchard_b", 56.4f, -27.4f, 0.8f, 0.8f, 0, true, true, 3f, "tree");
            Prop(level, "tree_orchard_c", 58.4f, -26.3f, 0.8f, 0.8f, 0, true, true, 3f, "tree");
            Prop(level, "tree_orchard_d", 53.8f, -36.4f, 0.8f, 0.8f, 0, true, true, 3f, "tree");
            Prop(level, "wall_orchard_plot", 52.6f, -32.8f, 0.4f, 3f, 0, true, false, 1.1f, "wall"); // orchard plot west wall, ford lane west of it
            Prop(level, "wall_briar_ford_n", 49.1f, -27.4f, 0.5f, 1.4f, 0, true, false, 1.1f, "wall"); // ford north flank (audit x48.6 overlapped house_briar_d; +0.5u to the bank hedge line)
            Prop(level, "wall_briar_ford_s", 48.6f, -35.8f, 0.5f, 1.4f, 0, true, false, 1.1f, "wall"); // ford south flank
            Prop(level, "tree_orchard_e", 55.8f, -35.8f, 0.8f, 0.8f, 1, true, true, 3f, "tree"); // centre on orchard terrace: band 1 like tree_orchard_f (level audit: band 0 sank/sorted under terrace)
            Prop(level, "tree_orchard_f", 58.1f, -35.8f, 0.8f, 0.8f, 1, true, true, 3f, "tree");
            Prop(level, "signpost_briar_south", 42f, -46.5f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost");
            Prop(level, "bush_briar_meadow", 36f, -47f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "bush_briar_marsh", 46.5f, -51f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "tree_briar_marsh", 54f, -50f, 0.8f, 0.8f, 0, true, true, 3f, "tree");

            // ---- Veywatch Post (E/NE church watch post; Captain Vey
            // marker only). Founding logic: watch shoulder above the
            // banner spine and Aldenmere road. Connected palisade with
            // stepped NE corner, south gate (spine), west postern
            // (Aldenmere road), east postern (ridge-lane loop back to the
            // banner fork). Districts: scout muster yard centre-south
            // (quiet, POI), barracks row east, command house north,
            // chapel + watch graves NW, tower in the high NE corner,
            // scout shelter + wagon SW, well by the south gate.
            Prop(level, "vey_fence_s_w", 36f, 24f, 4f, 0.5f, 0, true, false, 1.8f, "wall");
            Prop(level, "vey_fence_s_e", 44.5f, 24f, 8f, 0.5f, 0, true, false, 1.8f, "wall");
            Prop(level, "vey_fence_e_s", 52f, 24f, 0.5f, 10f, 0, true, false, 1.8f, "wall");
            Prop(level, "vey_fence_e_n", 52f, 37f, 0.5f, 2.5f, 0, true, false, 1.8f, "wall");
            Prop(level, "vey_fence_ne_step", 49f, 39.5f, 3.5f, 0.5f, 0, true, false, 1.8f, "wall");
            Prop(level, "vey_fence_n_step", 49f, 39.5f, 0.5f, 2f, 0, true, false, 1.8f, "wall");
            Prop(level, "vey_fence_n", 36f, 41f, 13.5f, 0.5f, 0, true, false, 1.8f, "wall");
            Prop(level, "vey_fence_w_n", 35.5f, 36f, 0.5f, 5.5f, 0, true, false, 1.8f, "wall");
            Prop(level, "vey_fence_w_s", 35.5f, 24f, 0.5f, 8f, 0, true, false, 1.8f, "wall");
            Prop(level, "wall_vey_gate_bastion_w", 39.6f, 24.5f, 0.5f, 1.8f, 0, true, false, 1.8f, "wall"); // south gate bastion west, 4u gate lane between bastions
            Prop(level, "wall_vey_gate_bastion_e", 44.1f, 24.5f, 0.5f, 1.8f, 0, true, false, 1.8f, "wall"); // south gate bastion east
            Prop(level, "wall_vey_postern_w_stub", 36f, 31.4f, 1.6f, 0.5f, 0, true, false, 1.8f, "wall"); // west postern south stub, postern gap narrows not closes
            Prop(level, "house_vey_a", 48.5f, 25.6f, 1.7f, 3f, 0, true, true, 3.2f, "house");
            Prop(level, "house_vey_b", 43f, 37.8f, 2.6f, 1.5f, 0, true, true, 3.2f, "house");
            Prop(level, "house_vey_c", 49.3f, 31.4f, 1.7f, 3f, 0, true, true, 3.2f, "house");
            Prop(level, "bush_vey_barracks_alley", 50.9f, 29.8f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush"); // barracks alley windbreak (audit x51.2 clipped the east palisade by 0.1u)
            Prop(level, "shrine_veywatch", 38f, 37.5f, 2f, 1.4f, 0, true, true, 3.5f, "shrine");
            Prop(level, "vey_fence_chapel_garden_w", 37f, 35.8f, 2.2f, 0.4f, 0, true, false, 1.1f, "wall"); // split: authored entry gap x39.2..41.4 to the chapel
            Prop(level, "vey_fence_chapel_garden_e", 41.4f, 35.8f, 1.6f, 0.4f, 0, true, false, 1.1f, "wall");
            Prop(level, "grave_vey_watch_a", 37.5f, 39.5f, 0.6f, 1f, 0, true, false, 0.8f, "grave");
            Prop(level, "grave_vey_watch_b", 40f, 39.5f, 0.6f, 1f, 0, true, false, 0.8f, "grave");
            Prop(level, "column_veywatch_tower", 49.5f, 37.8f, 1.2f, 1.2f, 0, true, true, 6.5f, "column");
            Prop(level, "marker_vey", 44.8f, 28.5f, 0.5f, 0.5f, 0, false, false, 1.5f, "marker");
            Prop(level, "stall_vey_scout", 36.8f, 26.8f, 2.2f, 1.2f, 0, true, true, 3.2f, "stall");
            Prop(level, "wagon_vey_scout", 37.6f, 29.8f, 2.4f, 1.3f, 0, true, true, 3.2f, "wagon");
            Prop(level, "wall_vey_scout_yard", 40.2f, 27f, 0.4f, 3.5f, 0, true, false, 1.1f, "wall"); // scout yard east wall, muster ground east of it
            Prop(level, "wall_vey_muster_s_w", 40.4f, 26.2f, 1.4f, 0.4f, 0, true, false, 1.1f, "wall"); // muster south edge west stub, gate lane centre stays open
            Prop(level, "wall_vey_muster_s_e", 44.8f, 26.4f, 1.4f, 0.4f, 0, true, false, 1.1f, "wall"); // muster south edge east stub
            Prop(level, "well_veywatch", 46.5f, 25.8f, 1.6f, 1.2f, 0, true, true, 2.8f, "well");
            Prop(level, "banner_vey_gate_a", 39.4f, 22.8f, 0.3f, 0.3f, 0, true, true, 2.8f, "banner");
            Prop(level, "banner_vey_gate_b", 44.4f, 22.8f, 0.3f, 0.3f, 0, true, true, 2.8f, "banner");
            Prop(level, "signpost_veywatch", 39f, 27f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost");
            Prop(level, "tree_vey_a", 46.4f, 38.6f, 0.8f, 0.8f, 0, true, true, 3f, "tree"); // east of command house (was fully inside house_vey_b footprint)
            Prop(level, "tree_vey_b", 33.5f, 29f, 0.8f, 0.8f, 0, true, true, 3f, "tree");
            Prop(level, "bush_vey_windbreak_a", 33f, 38f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "bush_vey_windbreak_b", 33f, 34.5f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            // East postern ridge lane: loop back to the banner fork so
            // the post is not a dead-end spur off the spine.
            Prop(level, "signpost_vey_east_postern", 54f, 35.5f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost");
            Prop(level, "tree_ridge_a", 56f, 28f, 0.8f, 0.8f, 1, true, true, 3f, "tree");
            Prop(level, "tree_ridge_b", 57.5f, 18f, 0.8f, 0.8f, 0, true, true, 3f, "tree");
            Prop(level, "bush_ridge_lane", 54.5f, 12f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            // Ridge-bend payoff (branch walk-test F3): the east-postern
            // loop is the long way to the banner fork, so the bend
            // (~55,22) now holds a scout cache glint + watch grave,
            // signposted from the lane. Micro-payoff only: no new POI
            // (17-POI cadence caps), same 0.7u secret key as the other
            // glints; reward wiring is gameplay's, as with all secrets.
            Prop(level, "marker_ridge_scout_cache", 54.8f, 21.8f, 0.5f, 0.5f, 0, false, false, 0.7f, "marker");
            Prop(level, "grave_ridge_scout", 56.2f, 22.6f, 0.6f, 1f, 0, true, false, 0.8f, "grave");
            Prop(level, "signpost_ridge_bend", 53.8f, 20.6f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost");
            // Veywatch -> Aldenmere approach road (west-northwest):
            // postern banner pair + hedgerow edges, no mid-leg stamping.
            Prop(level, "banner_vey_road_a", 33.5f, 31f, 0.3f, 0.3f, 0, true, true, 2.8f, "banner");
            Prop(level, "banner_vey_road_b", 33.5f, 36.5f, 0.3f, 0.3f, 0, true, true, 2.8f, "banner");
            Prop(level, "signpost_vey_road", 27f, 35.5f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost");
            Prop(level, "bush_vey_road_a", 29f, 34.5f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "bush_vey_road_b", 25f, 43f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "tree_vey_road", 33f, 42f, 0.8f, 0.8f, 0, true, true, 3f, "tree");

            // ---- Millow road (crater SW breach -> Millow east gate):
            // one junction banner pair at the breach fork, then hedgerow
            // + field fence + grove edges along the diagonal.
            Prop(level, "banner_millow_road_a", -15f, -9.5f, 0.3f, 0.3f, 0, true, true, 2.8f, "banner");
            Prop(level, "banner_millow_road_b", -17.5f, -15.5f, 0.3f, 0.3f, 0, true, true, 2.8f, "banner");
            Prop(level, "signpost_millow_road", -21f, -20.5f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost");
            Prop(level, "bush_millow_road_a", -20f, -12f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "bush_millow_road_b", -26f, -21.5f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "tree_millow_road_a", -13f, -18f, 0.8f, 0.8f, 0, true, true, 3f, "tree");
            Prop(level, "tree_millow_road_b", -24.5f, -9f, 0.8f, 0.8f, 0, true, true, 3f, "tree");
            Prop(level, "millow_fence_road_field", -28f, -28f, 7f, 0.5f, 0, true, false, 1.1f, "wall");

            // ---- Millow (W/SW village; Tomas Reed local, marker only).
            // Founding logic: west stream diverted into a millrace along
            // the west edge; mill tower + mill house on the east bank,
            // grain/threshing yard centre (POI) with grain shelters,
            // well and Tomas's house east, housing north, kitchen
            // gardens south/east, fenced grain fields south and east
            // outside the palisade. Gates: north (north road), east
            // (crater road), SE (south road), south (fields), west
            // footbridge over the race. Primary lane north gate -> yard
            // -> south field gate; east lane and SE lane loop through
            // the yard.
            Prop(level, "pool_millow_stream_north", -52.8f, -16f, 1.8f, 7f, 0, true, false, 0.05f, "pool"); // blocking watercourse (F2)
            Prop(level, "pool_millrace_a", -52.8f, -28f, 1.8f, 12f, 0, true, false, 0.05f, "pool"); // continuous to stream_north; footbridge gap is south of y=-28
            Prop(level, "pool_millrace_b", -52.8f, -44f, 1.8f, 12f, 0, true, false, 0.05f, "pool"); // footbridge gap y -32..-28, then continuous south
            Prop(level, "pool_millow_stream_south", -52.5f, -63f, 2.2f, 19f, 0, true, false, 0.05f, "pool"); // outflow to the south boundary: west bank only via footbridge/source
            Prop(level, "millow_fence_n_w", -50f, -19.5f, 5.5f, 0.5f, 0, true, false, 1.1f, "wall");
            Prop(level, "millow_fence_n_e", -39.5f, -19.5f, 9f, 0.5f, 0, true, false, 1.1f, "wall");
            Prop(level, "millow_fence_e_n", -30.5f, -22.5f, 0.5f, 3f, 0, true, false, 1.1f, "wall");
            Prop(level, "millow_fence_e_mid", -30.5f, -36f, 0.5f, 9.5f, 0, true, false, 1.1f, "wall");
            Prop(level, "millow_fence_e_s", -30.5f, -41.5f, 0.5f, 1.5f, 0, true, false, 1.1f, "wall");
            Prop(level, "millow_fence_s_e", -39.5f, -41.5f, 9f, 0.5f, 0, true, false, 1.1f, "wall");
            Prop(level, "millow_fence_s_w", -50f, -41.5f, 5.5f, 0.5f, 0, true, false, 1.1f, "wall");
            Prop(level, "millow_fence_w_s", -50.5f, -41.5f, 0.5f, 9f, 0, true, false, 1.1f, "wall");
            Prop(level, "millow_fence_w_n", -50.5f, -28.5f, 0.5f, 9f, 0, true, false, 1.1f, "wall");
            Prop(level, "column_millow_tower", -48.5f, -25f, 1.2f, 1.2f, 0, true, true, 6.5f, "column");
            Prop(level, "house_millow_c", -47.5f, -28.2f, 3f, 1.7f, 0, true, true, 3.2f, "house");
            Prop(level, "wall_millow_mill_south", -47.5f, -29.4f, 3f, 0.4f, 0, true, false, 1.1f, "wall"); // mill south yard wall, service lane north of it
            Prop(level, "rubble_millow_sluice", -49.7f, -26.8f, 0.6f, 1.6f, 0, true, false, 0.9f, "rubble"); // sluice rubble on the race bank (audit x-50.2 overlapped millow_fence_w_n; +0.5u east)
            Prop(level, "wagon_millow_grain", -44.8f, -31.8f, 2.4f, 1.3f, 0, true, true, 3.2f, "wagon"); // grain service wagon south of the mill wall, clear of mill/silo overlay centres and the yard POI lane
            Prop(level, "house_millow_a", -48.4f, -23.4f, 3f, 1.7f, 0, true, true, 3.2f, "house");
            Prop(level, "house_millow_b", -34.6f, -22.2f, 3f, 1.7f, 0, true, true, 3.2f, "house");
            Prop(level, "bush_millow_close_a", -42.5f, -23.6f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush"); // housing close planting
            Prop(level, "tree_millow_close", -40.5f, -22.6f, 0.8f, 0.8f, 0, true, true, 3f, "tree"); // housing close shade tree
            Prop(level, "house_millow_d", -36.5f, -27.5f, 3f, 1.7f, 0, true, true, 3.2f, "house");
            Prop(level, "wall_millow_tomas_yard", -37f, -29.8f, 0.4f, 2f, 0, true, false, 1.1f, "wall"); // Tomas yard west wall, well lane west of it
            Prop(level, "marker_tomas", -39.5f, -28.5f, 0.5f, 0.5f, 0, false, false, 1.4f, "marker");
            Prop(level, "well_millow", -38.8f, -27.8f, 1.6f, 1.2f, 0, true, true, 2.8f, "well");
            Prop(level, "rubble_millow_stall_a", -46.4f, -34.4f, 2.2f, 1.2f, 0, true, true, 3.2f, "stall");
            Prop(level, "rubble_millow_stall_b", -38.6f, -35.6f, 2.2f, 1.2f, 0, true, true, 3.2f, "stall");
            Prop(level, "wagon_millow_yard", -36.8f, -33.8f, 2.4f, 1.3f, 0, true, true, 3.2f, "wagon"); // yard wagon east of the grain shelters
            Prop(level, "signpost_millow", -33f, -27.5f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost");
            Prop(level, "bush_millow_garden_a", -48f, -38.5f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "bush_millow_garden_b", -35f, -38.5f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "bush_millow_garden_c", -35f, -32f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "tree_millow_a", -33f, -39.5f, 0.8f, 0.8f, 0, true, true, 3f, "tree");
            Prop(level, "tree_millow_b", -49.3f, -22f, 0.8f, 0.8f, 0, true, true, 3f, "tree");
            Prop(level, "banner_millow_gate_a", -44.6f, -17.8f, 0.3f, 0.3f, 0, true, true, 2.8f, "banner");
            Prop(level, "banner_millow_gate_b", -39.8f, -17.8f, 0.3f, 0.3f, 0, true, true, 2.8f, "banner");
            // Footbridge over the millrace (only west-bank crossing in
            // the settlement reach now the water blocks): signposted
            // from both banks so the gap reads as the authored route.
            Prop(level, "signpost_footbridge_east", -49.5f, -33f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost");
            Prop(level, "signpost_footbridge_west", -53.6f, -29.6f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost");
            // Grain fields: fenced south plot with crop rows, east plot
            // hedgerows. Field lane south from the village south gate.
            Prop(level, "millow_fence_field_w", -50f, -52f, 0.5f, 10f, 0, true, false, 1.1f, "wall");
            Prop(level, "millow_fence_field_s", -50f, -52.5f, 18f, 0.5f, 0, true, false, 1.1f, "wall");
            Prop(level, "millow_fence_field_e", -32f, -52f, 0.5f, 10f, 0, true, false, 1.1f, "wall");
            Prop(level, "bush_millow_crop_a", -46f, -46f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "bush_millow_crop_b", -39.4f, -45.6f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "bush_millow_crop_c", -34.6f, -46.4f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "bush_millow_crop_d", -46f, -49f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "bush_millow_crop_e", -40.6f, -49.4f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "bush_millow_crop_f", -35f, -49f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "wall_millow_field_mid_s", -41.2f, -52f, 0.5f, 3.5f, 0, true, false, 1.1f, "wall"); // field mid-hedge south run (audit x-41 clipped crop_e by 0.1u)
            Prop(level, "wall_millow_field_mid_n", -41f, -47f, 0.5f, 2f, 0, true, false, 1.1f, "wall"); // field mid-hedge north run, lane gap between runs
            Prop(level, "bush_millow_eastfield_a", -24f, -30f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "bush_millow_eastfield_b", -24f, -34f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "tree_millow_eastfield", -22f, -32f, 0.8f, 0.8f, 0, true, true, 3f, "tree");

            // ---- South road (Millow -> graves -> Briarford, y=-38):
            // field-fence and hedgerow edges; banner pair only at the
            // graves east fork.
            Prop(level, "banner_south_road_a", 20f, -35f, 0.3f, 0.3f, 0, true, true, 2.8f, "banner");
            Prop(level, "banner_south_road_b", 20f, -41f, 0.3f, 0.3f, 0, true, true, 2.8f, "banner");
            Prop(level, "signpost_south_road", -17f, -34.8f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost");
            Prop(level, "fence_south_field_n", -22f, -33.5f, 8f, 0.5f, 0, true, false, 1.1f, "wall");
            Prop(level, "fence_south_field_s", 21f, -42.5f, 7f, 0.5f, 0, true, false, 1.1f, "wall");
            Prop(level, "bush_south_hedge_a", -18f, -41.8f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "bush_south_road", 20.15f, -34.4f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "tree_south_road_a", -28f, -33f, 0.8f, 0.8f, 0, true, true, 3f, "tree");
            Prop(level, "tree_south_road_b", 28f, -42.5f, 0.8f, 0.8f, 0, true, true, 3f, "tree");

            // ---- Battlefield graves (S, optional secret). Directional
            // story: broken marble battle line north with memorial entry
            // gap, defender graves in an arc behind it around the shrine,
            // fallen shield-line rubble inside the line, retreat rubble
            // toward the west road gate, supply wagon centre-south,
            // family-plot rows south, hedge/fence edges with road gaps
            // west/east and a south memorial entry. East guard pocket
            // stays quiet negative space. Secret glint crystal/marker and
            // shrine ids/coords preserved.
            Prop(level, "wall_graves_line_w", -6f, -28.5f, 9f, 0.6f, 0, true, true, 1.6f, "wall");
            Prop(level, "wall_graves_line_e", 9f, -28.5f, 9f, 0.6f, 0, true, true, 1.6f, "wall");
            Prop(level, "fence_graves_s_w", -6f, -47.5f, 10f, 0.5f, 0, true, false, 1.1f, "wall");
            Prop(level, "fence_graves_s_e", 10f, -47.5f, 8f, 0.5f, 0, true, false, 1.1f, "wall");
            Prop(level, "fence_graves_w_n", -6.5f, -34f, 0.5f, 5.5f, 0, true, false, 1.1f, "wall");
            Prop(level, "fence_graves_w_s", -6.5f, -47f, 0.5f, 6f, 0, true, false, 1.1f, "wall");
            Prop(level, "fence_graves_e_n", 18f, -34f, 0.5f, 5.5f, 0, true, false, 1.1f, "wall");
            Prop(level, "fence_graves_e_s", 18f, -47f, 0.5f, 6f, 0, true, false, 1.1f, "wall");
            Prop(level, "banner_graves_memorial_a", 2.5f, -27.3f, 0.3f, 0.3f, 0, true, true, 2.8f, "banner");
            Prop(level, "banner_graves_memorial_b", 9.5f, -27.3f, 0.3f, 0.3f, 0, true, true, 2.8f, "banner");
            Prop(level, "rubble_graves_shieldline", -2f, -29.8f, 2.4f, 0.9f, 0, true, false, 0.9f, "rubble");
            Prop(level, "rubble_graves_retreat", -4f, -38f, 1.8f, 1f, 0, true, false, 0.9f, "rubble");
            Prop(level, "grave_a", -3f, -31.5f, 0.6f, 1f, 0, true, false, 0.8f, "grave");
            Prop(level, "grave_b", 0f, -32.5f, 0.6f, 1f, 0, true, false, 0.8f, "grave");
            Prop(level, "grave_c", 10f, -32.5f, 0.6f, 1f, 0, true, false, 0.8f, "grave");
            Prop(level, "grave_d", 12.5f, -31.5f, 0.6f, 1f, 0, true, false, 0.8f, "grave");
            Prop(level, "grave_e", 1.5f, -30.5f, 0.6f, 1f, 0, true, false, 0.8f, "grave");
            Prop(level, "grave_f", 10.5f, -30.5f, 0.6f, 1f, 0, true, false, 0.8f, "grave");
            Prop(level, "grave_g", 0f, -44f, 0.6f, 1f, 0, true, false, 0.8f, "grave");
            Prop(level, "grave_h", 1.5f, -44f, 0.6f, 1f, 0, true, false, 0.8f, "grave");
            Prop(level, "grave_i", 5f, -44.5f, 0.6f, 1f, 0, true, false, 0.8f, "grave");
            Prop(level, "grave_j", 6.5f, -44.5f, 0.6f, 1f, 0, true, false, 0.8f, "grave");
            Prop(level, "grave_k", 2f, -41.5f, 0.6f, 1f, 0, true, false, 0.8f, "grave");
            Prop(level, "grave_l", 12f, -44.5f, 0.6f, 1f, 0, true, false, 0.8f, "grave");
            Prop(level, "grave_m", 13.5f, -44.5f, 0.6f, 1f, 0, true, false, 0.8f, "grave");
            Prop(level, "shrine_graves", 5.2f, -33f, 1.6f, 1.2f, 0, true, true, 3f, "shrine");
            Prop(level, "crystal_graves_secret", 13.65f, -36.65f, 0.4f, 0.4f, 0, true, false, 0.7f, "crystal"); // secret glint: small crystal key 0.7u, not the landmark cluster
            Prop(level, "marker_graves_secret", 6f, -35.8f, 0.5f, 0.5f, 0, false, false, 0.7f, "marker"); // secret glint marker, same small 0.7u crystal
            Prop(level, "tree_graves_a", -4f, -31f, 0.8f, 0.8f, 0, true, true, 3.6f, "tree");
            Prop(level, "tree_graves_b", 16f, -44.5f, 0.8f, 0.8f, 0, true, true, 3.6f, "tree");
            Prop(level, "signpost_graves_w", -8f, -34.8f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost");
            Prop(level, "signpost_graves_e", 19.2f, -33.8f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost"); // clear of banner_south_road_a (was overlapping it)
            Prop(level, "wagon_graves", 8.3f, -41.55f, 2.4f, 1.3f, 0, true, true, 3.2f, "wagon");

            // ---- North road (Millow -> corruption front, x=-42):
            // field fence + hedgerow edges, grove west; banner pair only
            // at the corruption threshold (warning threshold, y=24).
            Prop(level, "banner_north_road_a", -45.5f, 24f, 0.3f, 0.3f, 0, true, true, 2.8f, "banner");
            Prop(level, "banner_north_road_b", -38.8f, 24f, 0.3f, 0.3f, 0, true, true, 2.8f, "banner");
            Prop(level, "signpost_north_road", -38.5f, -13f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost");
            Prop(level, "fence_north_field_w", -47f, -6f, 0.5f, 8f, 0, true, false, 1.1f, "wall");
            Prop(level, "bush_north_hedge_a", -46.5f, 6f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "bush_north_hedge_b", -37.5f, 14f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "tree_north_road_a", -48f, -2f, 0.8f, 0.8f, 0, true, true, 3f, "tree");
            Prop(level, "tree_north_road_b", -35f, 10f, 0.8f, 0.8f, 1, true, true, 3f, "tree");
            Prop(level, "tree_north_grove", -49f, 18f, 0.8f, 0.8f, 0, true, true, 3f, "tree");

            // ---- Corruption front (NW, optional danger/secret; pools
            // are hazard visual only). Invasion wedge: source pools +
            // spire at the NW corner, crystal front line, tendril
            // fingers reaching SE toward the north road (south finger)
            // and the Aldenmere junction (east finger), broken defender
            // marble line + single fallen standard facing NW. Combat
            // bowl centre stays quiet negative space.
            Prop(level, "pool_corruption_a", -55f, 49f, 4.5f, 3.5f, 0, false, false, 0.05f, "pool");
            Prop(level, "pool_corruption_b", -52f, 43f, 3.5f, 2.5f, 0, false, false, 0.05f, "pool");
            Prop(level, "pool_corruption_c", -40f, 47f, 3f, 2.5f, 0, false, false, 0.05f, "pool");
            Prop(level, "pool_corruption_d", -50f, 33f, 3f, 2.5f, 0, false, false, 0.05f, "pool");
            Prop(level, "pool_corruption_e", -34.5f, 37f, 2.5f, 2f, 0, false, false, 0.05f, "pool");
            Prop(level, "pool_corruption_f", -43f, 31f, 2.5f, 2f, 0, false, false, 0.05f, "pool");
            Prop(level, "crystal_corruption_a", -53f, 47f, 0.8f, 0.8f, 0, true, true, 2.6f, "crystal");
            Prop(level, "crystal_corruption_b", -38f, 45.5f, 0.8f, 0.8f, 0, true, true, 2.6f, "crystal");
            Prop(level, "crystal_corruption_c", -46f, 34.5f, 0.8f, 0.8f, 0, true, true, 2.6f, "crystal");
            Prop(level, "column_corruption_spire", -44.7f, 50f, 1.4f, 1.4f, 0, true, true, 7f, "column");
            Prop(level, "wall_corruption_line_a", -36f, 34f, 5f, 0.6f, 0, true, true, 1.6f, "wall");
            Prop(level, "wall_corruption_line_b", -32.5f, 39f, 0.6f, 5f, 0, true, true, 1.6f, "wall");
            Prop(level, "banner_corruption_defender", -35.5f, 32.5f, 0.3f, 0.3f, 0, true, true, 2.8f, "banner");
            Prop(level, "rubble_corruption_a", -38f, 32.8f, 2.2f, 1f, 0, true, false, 0.9f, "rubble");
            Prop(level, "rubble_corruption_b", -31f, 44f, 1.2f, 2.2f, 0, true, false, 0.9f, "rubble");
            Prop(level, "tree_corruption_a", -53f, 41f, 0.8f, 0.8f, 0, true, true, 3.6f, "tree");
            Prop(level, "tree_corruption_b", -35f, 50f, 0.8f, 0.8f, 0, true, true, 3.6f, "tree");
            Prop(level, "tree_corruption_c", -56f, 36f, 0.8f, 0.8f, 0, true, true, 3.6f, "tree");
            Prop(level, "signpost_corruption", -34.5f, 32.8f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost");

            // ---- Aldenmere approach (N/NE): processional avenue from the
            // corruption junction (west banner pair) and the clearing
            // drop to the checkpoint; fallen columns thrown outward from
            // the avenue, scavenger camp on the south verge (present-day
            // reuse of the ruined capital's edge), reclaiming growth on
            // the marble. Avenue centre stays quiet combat ground.
            // Locked gate vista only — Gate-Widow is Ch.2, no boss here.
            Prop(level, "banner_alden_road_a", -31.7f, 41f, 0.3f, 0.3f, 0, true, true, 2.8f, "banner"); // clear of wall_corruption_line_b
            Prop(level, "banner_alden_road_b", -32f, 47f, 0.3f, 0.3f, 0, true, true, 2.8f, "banner");
            Prop(level, "signpost_alden_road_w", -17f, 48.5f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost");
            Prop(level, "rubble_alden_road_a", -24f, 48f, 3.2f, 1f, 0, true, false, 0.9f, "rubble");
            Prop(level, "rubble_alden_road_b", -12f, 39.3f, 2.6f, 1f, 0, true, false, 0.9f, "rubble");
            Prop(level, "stall_alden_scavenger", -19f, 36f, 2.2f, 1.2f, 0, true, true, 3.2f, "stall");
            Prop(level, "wagon_alden_scavenger", -15.5f, 36.2f, 2.4f, 1.3f, 0, true, true, 3.2f, "wagon");
            Prop(level, "bush_alden_road_a", -8f, 48.5f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "bush_alden_road_b", 2f, 39f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "tree_alden_road_a", -24f, 52f, 0.8f, 0.8f, 0, true, true, 3f, "tree");
            Prop(level, "tree_alden_road_b", -6f, 50f, 0.8f, 0.8f, 0, true, true, 3f, "tree");
            Prop(level, "column_alden_ruin_a", 10.5f, 46.6f, 0.9f, 0.9f, 0, true, true, 4.5f, "column");
            Prop(level, "column_alden_ruin_b", 21.5f, 46.4f, 0.9f, 0.9f, 0, true, true, 5f, "column");
            Prop(level, "signpost_alden_vista", 13f, 47.2f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost");
            Prop(level, "signpost_alden_junction", 21f, 43.2f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost"); // avenue/vista junction marker east
            Prop(level, "bush_alden_junction", 22.4f, 44.8f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush"); // junction reclaiming growth
            Prop(level, "house_alden_scavenger", -8f, 37.8f, 3f, 1.7f, 0, true, true, 3.2f, "house"); // scavenger reuse house on the south verge, avenue lane north
            Prop(level, "stall_alden_pilgrim", -3.5f, 38.5f, 2.2f, 1.2f, 0, true, true, 3.2f, "stall"); // pilgrim stall in the reuse cluster
            Prop(level, "wagon_alden_pilgrim", 3.3f, 38.2f, 2.4f, 1.3f, 0, true, true, 3.2f, "wagon"); // pilgrim wagon east of the reuse cluster, drop landing clear
            Prop(level, "rubble_alden_reuse", -3.2f, 36.6f, 2f, 0.9f, 0, true, false, 0.9f, "rubble"); // reuse rubble south of the pilgrim stall (audit -5.5,36.6 overlapped grave_clear_landing_a)
            Prop(level, "wall_alden_reuse_yard", -8.4f, 40f, 0.4f, 2.4f, 0, true, false, 1.1f, "wall"); // reuse yard west wall
            // Vista precinct cordon (see header exit 4): marble walls
            // x4..28 / y48..north edge, checkpoint gate is the only
            // entry; city gate line runs pylon-to-wall so the locked
            // gate cannot be walked around. Interior is a quiet
            // processional court: memorial grave on axis, fallen
            // columns flanking, reclaiming growth at the walls.
            Prop(level, "vista_wall_s_west", 4f, 48f, 10f, 0.6f, 0, true, true, 1.6f, "wall");
            Prop(level, "vista_wall_s_east", 18f, 48f, 10f, 0.6f, 0, true, true, 1.6f, "wall");
            // Side walls split at the shelf edge (y=52.6): court segment
            // band 0, shelf segment band 1. One band-0 run centred on the
            // shelf sank 0.85u and sorted in front of Elyra standing on
            // the shelf against its inner face (level audit).
            Prop(level, "vista_wall_w", 4f, 48f, 0.6f, 4.6f, 0, true, true, 1.6f, "wall");
            Prop(level, "vista_wall_w_shelf", 4f, 52.6f, 0.6f, 10.4f, 1, true, true, 1.6f, "wall");
            Prop(level, "vista_wall_e", 27.4f, 48f, 0.6f, 4.6f, 0, true, true, 1.6f, "wall");
            Prop(level, "vista_wall_e_shelf", 27.4f, 52.6f, 0.6f, 10.4f, 1, true, true, 1.6f, "wall");
            Prop(level, "gate_aldenmere_checkpoint", 14f, 48f, 4f, 0.6f, 0, false, true, 2.6f, "gate"); // Q-8b open cordon arch (vista teaser pre-boss); pylons below carry collision
            Prop(level, "column_checkpoint_pylon_w", 13.7f, 48f, 0.6f, 0.6f, 0, true, true, 2.6f, "column");
            Prop(level, "column_checkpoint_pylon_e", 17.7f, 48f, 0.6f, 0.6f, 0, true, true, 2.6f, "column");
            Prop(level, "vista_gate_wall_west", 4.6f, 54f, 6.2f, 0.6f, 1, true, true, 1.6f, "wall");
            Prop(level, "vista_gate_wall_east", 21.2f, 54f, 6.2f, 0.6f, 1, true, true, 1.6f, "wall");
            Prop(level, "gate_aldenmere_vista", 12f, 54f, 8f, 0.8f, 1, true, true, 3f, "gate");
            Prop(level, "column_vista_pylon_w", 10.8f, 53.5f, 1f, 1f, 1, true, true, 6f, "column");
            Prop(level, "column_vista_pylon_e", 20.2f, 53.5f, 1f, 1f, 1, true, true, 6f, "column");
            Prop(level, "column_vista_spire_a", 14f, 58f, 1.2f, 1.2f, 1, true, true, 7f, "column");
            Prop(level, "column_vista_spire_b", 18f, 59f, 1.2f, 1.2f, 1, true, true, 8f, "column");
            Prop(level, "column_vista_spire_c", 11f, 60f, 0.9f, 0.9f, 1, true, true, 5.5f, "column");
            Prop(level, "grave_vista_memorial", 19f, 50.5f, 0.6f, 1f, 0, true, false, 0.8f, "grave"); // east flank of the shelf stairs, out of the climb lane
            Prop(level, "rubble_vista_a", 6.5f, 50.2f, 3f, 1f, 0, true, false, 0.9f, "rubble");
            Prop(level, "rubble_vista_b", 20.5f, 50.8f, 3f, 1f, 0, true, false, 0.9f, "rubble");
            Prop(level, "grave_vista_west", 6.8f, 49.2f, 0.6f, 1f, 0, true, false, 0.8f, "grave"); // west court memorial grave, stair lane east
            Prop(level, "bush_vista_court_w", 6f, 52.2f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush"); // court west reclaiming growth at the shelf foot
            Prop(level, "bush_vista_reclaim_a", 6f, 56f, 0.9f, 0.6f, 1, true, false, 1.15f, "bush");
            Prop(level, "bush_vista_reclaim_b", 24f, 57f, 0.9f, 0.6f, 1, true, false, 1.15f, "bush");

            // ---- West wilds: authored pockets, no scatter. Ruin spire
            // precinct (colonnade arc + memorial graves), three habitat
            // groves (NW foothill, south meadow copse, east ridge),
            // south battlefield meadow, ponds on the drainage lines,
            // east/south ruin micro-pockets with a secret marker payoff.
            Prop(level, "column_wilds_spire", -32.7f, 9.3f, 1.4f, 1.4f, 1, true, true, 7f, "column");
            Prop(level, "column_wilds_ruin_a", -28f, 13f, 0.9f, 0.9f, 1, true, true, 4f, "column");
            Prop(level, "column_wilds_ruin_b", -35.5f, 5f, 0.9f, 0.9f, 1, true, true, 3.2f, "column");
            Prop(level, "column_wilds_ruin_c", -29f, 5.5f, 0.8f, 0.8f, 1, true, true, 2.4f, "column");
            Prop(level, "rubble_wilds_ruin_a", -34f, 13f, 2f, 1.2f, 1, true, false, 0.9f, "rubble");
            Prop(level, "rubble_wilds_ruin_b", -27f, 9f, 1.8f, 1f, 1, true, false, 0.9f, "rubble");
            Prop(level, "grave_wilds_spire_a", -30.5f, 11.5f, 0.6f, 1f, 1, true, false, 0.8f, "grave");
            Prop(level, "grave_wilds_spire_b", -31.5f, 7f, 0.6f, 1f, 1, true, false, 0.8f, "grave");
            Prop(level, "bush_wilds_spire", -34.6f, 11.4f, 0.9f, 0.6f, 1, true, false, 1.15f, "bush"); // clear of tree_north_road_b (was same footprint)
            Prop(level, "signpost_wilds_spire", -28.5f, 10.5f, 0.3f, 0.3f, 1, true, true, 1.9f, "signpost");
            Prop(level, "tree_wilds_a", -20f, 28f, 0.8f, 0.8f, 0, true, true, 3f, "tree");
            Prop(level, "tree_wilds_b", -23f, 24f, 0.8f, 0.8f, 0, true, true, 3f, "tree");
            Prop(level, "tree_wilds_c", -17f, 22f, 0.8f, 0.8f, 0, true, true, 3f, "tree");
            Prop(level, "tree_wilds_d", -28f, -34f, 0.8f, 0.8f, 0, true, true, 3f, "tree");
            Prop(level, "tree_wilds_e", -20f, -28f, 0.8f, 0.8f, 0, true, true, 3f, "tree");
            Prop(level, "tree_wilds_f", -24f, -31f, 0.8f, 0.8f, 0, true, true, 3f, "tree");
            Prop(level, "tree_wilds_g", 52f, 14f, 0.8f, 0.8f, 0, true, true, 3f, "tree");
            Prop(level, "tree_wilds_i", 54f, -14f, 0.8f, 0.8f, 0, true, true, 3f, "tree");
            Prop(level, "tree_wilds_j", 56f, 8f, 0.8f, 0.8f, 0, true, true, 3f, "tree");
            Prop(level, "tree_wilds_l", 28f, -54f, 0.8f, 0.8f, 0, true, true, 3f, "tree");
            Prop(level, "bush_wilds_meadow_a", 18f, -20f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "bush_wilds_meadow_b", 24f, -14f, 0.9f, 0.6f, 0, true, false, 1.15f, "bush");
            Prop(level, "rubble_wilds_a", 18f, -26f, 2.2f, 1.2f, 0, true, false, 0.9f, "rubble");
            Prop(level, "pool_wilds_a", -18f, 34f, 2.6f, 1.8f, 0, false, false, 0.05f, "pool");
            Prop(level, "pool_wilds_b", 54f, -43f, 2.4f, 1.6f, 0, false, false, 0.05f, "pool");
            Prop(level, "pool_wilds_c", -28f, -50f, 3f, 2f, 0, false, false, 0.05f, "pool");
            Prop(level, "column_wilds_east_ruin", 55f, 44f, 1f, 1f, 1, true, true, 5f, "column");
            Prop(level, "rubble_wilds_east_ruin", 53f, 42f, 2f, 1.2f, 1, true, false, 0.9f, "rubble");
            Prop(level, "marker_wilds_east_secret", 53.5f, 40.5f, 0.5f, 0.5f, 1, false, false, 0.7f, "marker");
            Prop(level, "column_wilds_south_ruin", 12f, -55f, 0.9f, 0.9f, 1, true, true, 4f, "column");
            Prop(level, "grave_wilds_south", 10f, -53.5f, 0.6f, 1f, 1, true, false, 0.8f, "grave");
            Prop(level, "crystal_wilds_a", -55f, -44f, 0.8f, 0.8f, 0, true, true, 2.4f, "crystal"); // landmark cluster, declared 2.4u
            Prop(level, "signpost_wilds_east", 50f, -2f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost");

            // ---- Verticality: two branch overlooks (band 1). Stairs are
            // the only ascent (no-climb band rule); the far edge of each
            // terrace is a signposted one-way drop that loops back to a
            // road, so neither overlook is a dead end or a soft-lock.
            // East ruin overlook: the existing secret pocket above the
            // Veywatch east-postern ridge lane. Stairs climb north from
            // the postern lane; the west edge drops to the open ground
            // north of Veywatch (loop west to the Aldenmere road), the
            // south edge drops back to the ridge lane. The secret
            // marker is the high-ground payoff, visible as a glint from
            // the lane below. Column/rubble/marker bands raised to 1
            // above so they stand on the terrace, not sunk in it.
            Terrace(level, "terrace_east_ruin_overlook", 53f, 39f, 9f, 10f, 1);
            Stair(level, "stairs_east_ruin", 57f, 35f, 2.4f, 4f, 0, 1, "y");
            Prop(level, "stairs_east_ruin_side_w", 56.4f, 35f, 0.6f, 4f, 0, true, true, 1.6f, "wall");
            Prop(level, "stairs_east_ruin_side_e", 59.4f, 35f, 0.6f, 4f, 0, true, true, 1.6f, "wall");
            Prop(level, "signpost_east_ruin_stair", 60.3f, 34.6f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost");
            Prop(level, "signpost_east_ruin_drop", 53.5f, 46f, 0.3f, 0.3f, 1, true, true, 1.9f, "signpost");
            Prop(level, "grave_east_ruin_landing", 51.3f, 47f, 0.6f, 1f, 0, true, false, 0.8f, "grave");
            // South ruin overlook: above the graves south memorial lane.
            // Stairs climb north from the south meadow (memorial lane
            // jogs west then south around the terrace foot); the north
            // edge drops into the graves south fence gap, looping back
            // through the graves to the south road. Crystal glint is
            // the high-ground payoff (same 0.7u secret key as graves).
            Terrace(level, "terrace_south_ruin_overlook", 8f, -56f, 8f, 8f, 1);
            Stair(level, "stairs_south_ruin", 9f, -60f, 2.4f, 4f, 0, 1, "y");
            Prop(level, "stairs_south_ruin_side_w", 8.4f, -60f, 0.6f, 4f, 0, true, true, 1.6f, "wall");
            Prop(level, "stairs_south_ruin_side_e", 11.4f, -60f, 0.6f, 4f, 0, true, true, 1.6f, "wall");
            Prop(level, "signpost_south_ruin_stair", 12.3f, -60.4f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost");
            Prop(level, "signpost_south_ruin_drop", 9.2f, -49f, 0.3f, 0.3f, 1, true, true, 1.9f, "signpost");
            Prop(level, "crystal_south_ruin_secret", 14.5f, -50.5f, 0.4f, 0.4f, 1, true, false, 0.7f, "crystal"); // secret glint: small crystal key 0.7u, not the landmark cluster
            Prop(level, "grave_south_ruin_landing", 11f, -46.8f, 0.6f, 1f, 0, true, false, 0.8f, "grave");
            // Wilds spire overlook (VERTICALITY-CH1 deferred #1): the
            // ruin-spire precinct and its POI now sit on band-1 high
            // ground. Stairs climb east from the north-road desire line
            // (road ribbon shortening to the stair foot is a
            // VisualKeyMap follow-up); the south edge is the
            // signposted one-way drop to the meadow, looping back to
            // the north road. Precinct props re-banded to 1 above.
            Terrace(level, "terrace_wilds_spire_overlook", -36f, 3f, 10f, 11.5f, 1);
            Stair(level, "stairs_wilds_spire", -40f, 6.8f, 4f, 2.4f, 0, 1, "x");
            Prop(level, "stairs_wilds_spire_side_s", -40f, 6.2f, 4f, 0.6f, 0, true, true, 1.6f, "wall");
            Prop(level, "stairs_wilds_spire_side_n", -40f, 9.2f, 4f, 0.6f, 0, true, true, 1.6f, "wall");
            Prop(level, "signpost_spire_stair", -40.8f, 5.6f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost");
            Prop(level, "signpost_spire_drop", -30f, 3.6f, 0.3f, 0.3f, 1, true, true, 1.9f, "signpost");
            Prop(level, "grave_spire_landing", -29.5f, 1.2f, 0.6f, 1f, 0, true, false, 0.8f, "grave");

            // ---- Causeway passing bay (branch walk-test F4): the
            // Gate 1A causeway is a 4u corridor with its column in the
            // lane (21/31 path cells at <=1u clearance). WestMap widens
            // southward into a band-1 bay (corridor 4u -> 6u deep,
            // dash/telegraph room) and moves the column into the bay
            // corner, leaving the y14..18 lane clear. Gate, stairs,
            // terrace spine and the build-beat (no pack) are unchanged;
            // the bay is walled south/west (sanctuary west wall closes
            // the east) so it is a widening, not a new exit.
            RemoveProp(level, "cause_wall_s");
            RemoveProp(level, "cause_column");
            Terrace(level, "terrace_causeway_bay", 0f, 12f, 10f, 2f, 1);
            Prop(level, "cause_bay_wall_s", 0f, 11.4f, 10f, 0.6f, 0, true, true, 1.6f, "wall");
            Prop(level, "cause_bay_wall_w", -0.6f, 12f, 0.6f, 2f, 0, true, true, 1.6f, "wall");
            Prop(level, "cause_column", 0.6f, 12.4f, 0.7f, 0.7f, 1, true, true, 2.6f, "column"); // bay corner, out of the lane

            // ---- Aldenmere vista marble shelf (VERTICALITY-CH1
            // deferred #2, geometry corrected): the precinct court
            // (y48.6..52.6) stays band 0 inside the checkpoint gate;
            // authored stairs climb north from the checkpoint axis to
            // a band-1 shelf (y52.6..63) carrying the locked city
            // gate line, pylons, spires and reclaiming growth
            // (re-banded above). Terrace starts exactly at the stair
            // top, like every other overlook: a terrace starting at
            // the checkpoint (y48) would put a no-climb band rise
            // between gate and stair foot and seal the shelf. The
            // shelf south edge is the front (cliff-face) edge: a
            // signposted one-way drop back to the court, looping via
            // the stairs, so the post-boss vista payoff (climb ->
            // gate reveal) cannot soft-lock. Pre-boss sealing is
            // unchanged (checkpoint gate is still the only entry);
            // the city side stays unreachable behind the tall gate
            // line in both states. No encounter home, road ribbon or
            // respawn inside the precinct; terrace+stair sit in one
            // 32u streaming cell (x4..28, y48.6..63).
            Terrace(level, "terrace_aldenmere_vista_shelf", 4f, 52.6f, 24f, 10.4f, 1);
            Stair(level, "stairs_aldenmere_vista", 14f, 48.6f, 4f, 4f, 0, 1, "y");
            Prop(level, "signpost_vista_stair", 13.2f, 49f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost");
            Prop(level, "signpost_vista_shelf_drop", 13f, 52.8f, 0.3f, 0.3f, 1, true, true, 1.9f, "signpost");

            // ---- Millow mill-bank overlook (VERTICALITY-CH1 deferred
            // #5, geometry corrected): the footbridge branch previously
            // ended at a signpost and a candidate orchard tree with no
            // authored payoff. The mill buildings stay band 0 (the
            // candidate mill/silo overlays on house_millow_c/column_millow_tower centres (-46,-27.35)/(-47.9,-24.4)
            // are band-0 placements; a terrace under them would sink
            // them a full band), so the high ground is the millrace
            // west bank south of the crossing instead: stairs climb
            // south from the footbridge lane to a band-1 bank terrace
            // carrying a secret glint, and the east edge is a
            // signposted one-way drop to the orchard bank strip, which
            // loops north back to the footbridge. Water still blocks
            // everywhere except the authored footbridge gap; the east
            // stair wall stops short of the bridge lane (y-31) so the
            // crossing cell stays clear. No encounter home, POI,
            // respawn, road ribbon or candidate placement inside the
            // terrace (cand_millow_orchard at (-53.6,-38.2) stays on
            // band-0 bank east of it); branch grants no story flag.
            Terrace(level, "terrace_millow_mill_bank", -58f, -40f, 4f, 6f, 1);
            Stair(level, "stairs_millow_mill_bank", -55f, -34f, 2.4f, 4f, 1, 0, "y");
            Prop(level, "stairs_millow_bank_side_w", -55.4f, -34f, 0.6f, 4f, 0, true, true, 1.6f, "wall");
            Prop(level, "stairs_millow_bank_side_e", -52.6f, -34f, 0.6f, 3f, 0, true, true, 1.6f, "wall");
            Prop(level, "signpost_millow_bank_drop", -54.6f, -36.5f, 0.3f, 0.3f, 1, true, true, 1.9f, "signpost");
            Prop(level, "crystal_millow_bank_secret", -56.8f, -37f, 0.4f, 0.4f, 1, true, false, 0.7f, "crystal"); // secret glint: small crystal key 0.7u, same as other branch secrets
            Prop(level, "bush_millow_bank", -57.6f, -39.2f, 0.9f, 0.6f, 1, true, false, 1.15f, "bush");
            Prop(level, "grave_millow_bank_landing", -53.5f, -40.5f, 0.6f, 1f, 0, true, false, 0.8f, "grave"); // flanks the east-drop landing strip, clear of the loop lane

            // ---- Briarford orchard east bank (VERTICALITY-CH1
            // deferred #3, geometry corrected): the full orchard
            // terrace would sink the band-0 candidate shrine/orchard
            // sprites and the ford lane, so the high ground is the
            // SE orchard corner only. Stairs climb south from the
            // orchard centre lane (ribbon shortened to the stair
            // foot in VisualKeyMap); tree_orchard_f re-banded to 1.
            // West edge (cliff face) is the signposted one-way drop
            // back to the shrine ground, looping north to the ford.
            // Stream still blocks except the ford gap; no POI,
            // encounter home, respawn or candidate placement inside.
            Terrace(level, "terrace_orchard_east_bank", 56f, -40f, 4f, 5f, 1);
            Stair(level, "stairs_orchard_bank", 56.8f, -35f, 2.4f, 4f, 1, 0, "y");
            Prop(level, "stairs_orchard_bank_side_w", 56.2f, -35f, 0.6f, 4f, 0, true, true, 1.6f, "wall");
            Prop(level, "stairs_orchard_bank_side_e", 59.2f, -35f, 0.6f, 4f, 0, true, true, 1.6f, "wall");
            Prop(level, "signpost_orchard_bank_stair", 55.5f, -30.4f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost");
            Prop(level, "signpost_orchard_bank_drop", 56.3f, -37.5f, 0.3f, 0.3f, 1, true, true, 1.9f, "signpost");
            Prop(level, "crystal_orchard_bank_secret", 59.2f, -39f, 0.4f, 0.4f, 1, true, false, 0.7f, "crystal"); // secret glint: small crystal key 0.7u
            Prop(level, "bush_orchard_bank", 56.5f, -39.3f, 0.9f, 0.6f, 1, true, false, 1.15f, "bush");
            Prop(level, "grave_orchard_bank_landing", 54.6f, -39.5f, 0.6f, 1f, 0, true, false, 0.8f, "grave"); // flanks the west-drop landing, clear of the shrine blocker

            // ---- Veywatch watch shoulder (VERTICALITY-CH1 deferred
            // #4, geometry corrected): houses/tower/fences straddle
            // any in-palisade rect and the candidate tower sprite is
            // band 0, so the shoulder is the ridge shelf east of the
            // palisade. Stairs climb north from the ridge lane
            // (ribbon rerouted west of the terrace in VisualKeyMap);
            // tree_ridge_a re-banded to 1. West edge (cliff face)
            // drops to the east-postern lane, looping north to the
            // postern or south to the ridge bend scout cache.
            Terrace(level, "terrace_veywatch_shoulder", 54.5f, 28f, 5.5f, 6f, 1);
            Stair(level, "stairs_veywatch_shoulder", 56f, 24f, 2.4f, 4f, 0, 1, "y");
            Prop(level, "stairs_vey_shoulder_side_w", 55.4f, 24f, 0.6f, 4f, 0, true, true, 1.6f, "wall");
            Prop(level, "stairs_vey_shoulder_side_e", 58.4f, 24f, 0.6f, 4f, 0, true, true, 1.6f, "wall");
            Prop(level, "signpost_vey_shoulder_stair", 54.8f, 23.6f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost");
            Prop(level, "signpost_vey_shoulder_drop", 54.8f, 31f, 0.3f, 0.3f, 1, true, true, 1.9f, "signpost");
            Prop(level, "crystal_vey_shoulder_secret", 59f, 32.5f, 0.4f, 0.4f, 1, true, false, 0.7f, "crystal"); // secret glint: small crystal key 0.7u
            Prop(level, "bush_vey_shoulder", 55f, 33f, 0.9f, 0.6f, 1, true, false, 1.15f, "bush");
            Prop(level, "grave_vey_shoulder_landing", 53f, 33.5f, 0.6f, 1f, 0, true, false, 0.8f, "grave"); // flanks the west-drop lane, clear of the postern route

            // ---- Corruption NW ridge (VERTICALITY-CH1 deferred #6,
            // geometry corrected): the full ridge rect would put the
            // guard pack on height with no band-aware aggro/LOS/
            // telegraph proof, so the terrace is the empty source
            // corner only, clear of every enemy home (nearest caster
            // home (-45,46.5) is >10u from the stair foot). Stairs
            // climb north from the corruption pools; east edge drops
            // toward the Aldenmere junction side, looping south back
            // through the front. No POI/respawn/road ribbon inside.
            Terrace(level, "terrace_corruption_ridge", -62f, 52f, 10f, 10f, 1);
            Stair(level, "stairs_corruption_ridge", -58f, 48f, 2.4f, 4f, 0, 1, "y");
            Prop(level, "stairs_corruption_ridge_side_w", -58.6f, 48f, 0.6f, 4f, 0, true, true, 1.6f, "wall");
            Prop(level, "stairs_corruption_ridge_side_e", -55.6f, 48f, 0.6f, 4f, 0, true, true, 1.6f, "wall");
            Prop(level, "signpost_corruption_ridge_stair", -59.2f, 47.6f, 0.3f, 0.3f, 0, true, true, 1.9f, "signpost");
            Prop(level, "signpost_corruption_ridge_drop", -52.6f, 56f, 0.3f, 0.3f, 1, true, true, 1.9f, "signpost");
            Prop(level, "crystal_corruption_ridge_secret", -54f, 59f, 0.4f, 0.4f, 1, true, false, 0.7f, "crystal"); // secret glint: corruption crystal key 0.7u
            Prop(level, "bush_corruption_ridge", -60f, 60f, 0.9f, 0.6f, 1, true, false, 1.15f, "bush");
            Prop(level, "grave_corruption_ridge_landing", -50.8f, 53.5f, 0.6f, 1f, 0, true, false, 0.8f, "grave"); // flanks the east-drop landing

            return level;
        }

        private static void Prop(LevelDef level, string id, float x, float y, float w, float h,
                                 int band, bool blocking, bool tall, float heightUnits, string kind)
        {
            level.Props.Add(new PropDef(id, new Rect2(x, y, w, h), band, blocking, tall, heightUnits, kind));
        }

        private static void Terrace(LevelDef level, string id, float x, float y, float w, float h, int band)
        {
            level.Terraces.Add(new Terrace(id, new Rect2(x, y, w, h), band));
        }

        private static void Stair(LevelDef level, string id, float x, float y, float w, float h,
                                  int fromBand, int toBand, string axis)
        {
            level.Stairs.Add(new Stair(id, new Rect2(x, y, w, h), fromBand, toBand, axis == "x"));
        }

        private static void Zone(LevelDef level, string id, float x, float y, float w, float h,
                                 float intensity, string beat, string grantsFlag)
        {
            level.Zones.Add(new ZoneDef(id, new Rect2(x, y, w, h), intensity, beat, grantsFlag));
        }

        private static void Edge(LevelDef level, string from, string to, string requiresFlag)
        {
            level.Edges.Add(new EdgeDef(from, to, requiresFlag));
        }

        private static void Poi(LevelDef level, string id, string name, string kind,
                                float x, float y, string zoneId)
        {
            level.Pois.Add(new PoiDef(id, name, kind, new Vec2(x, y), zoneId));
        }

        private static void RemoveProp(LevelDef level, string id)
        {
            level.Props.RemoveAll(p => p.Id == id);
        }

    }
}
