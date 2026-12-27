// Chapter 1 world text runtime catalog (integrator ticket C).
// Pure C#, no UnityEngine. Source of truth for the strings:
// ~/workspace/ruinlight-design/content/dialogue/chapter1-world-text.md
// (41 strings: 9 spine objectives, 6 branch objectives, 19
// environmental, 4 item/codex, 3 bestiary). IDs are stable
// localisation keys; never reuse a retired ID. Tools/
// validate_world_text.py cross-checks this catalog against the
// source doc so the two cannot drift silently.
//
// Wiring: Chapter1Slice/AlbaInteraction objectives resolve through
// here into the HUD; GreyboxBootstrap shows Environment entries as
// a HUD toast near mapped sign/plaque/grave props
// (SignTextIdForProp) and branch objectives while Elyra stands in
// a branch zone (BranchObjectiveIdForZone); PauseMenu's journal
// page lists unlocked Codex/Bestiary entries (unlock predicates
// below; entries never unlock before the encounter/beat they
// describe, and the journal knows no more than Elyra).
using System.Collections.Generic;

namespace Eclipsia.Gameplay.Content
{
    public enum WorldTextKind
    {
        SpineObjective = 0,
        BranchObjective = 1,
        Environment = 2,
        Codex = 3,
        Bestiary = 4,
    }

    public sealed class WorldTextEntry
    {
        public string Id;
        public WorldTextKind Kind;
        /// <summary>Where/when from the source doc (authoring note).</summary>
        public string Where;
        public string Text;
    }

    /// <summary>Facts the journal unlock predicates may consult.
    /// All false = nothing learned yet; callers pass only facts
    /// Elyra has actually reached.</summary>
    public struct WorldTextFacts
    {
        public bool FirstFightDone;
        public bool AnalysisDone;
        public bool BossDefeated;
        public bool DawnbrandUnlocked;
        public bool MealSeen;
        public bool HerbBundleSeen;
        public bool CrystalShardSeen;
    }

    public static class WorldText
    {
        private static WorldTextEntry E(string id, WorldTextKind kind,
            string where, string text)
        {
            return new WorldTextEntry
            { Id = id, Kind = kind, Where = where, Text = text };
        }

        public static readonly WorldTextEntry[] Entries =
        {
            E("obj_ch1_01_wake", WorldTextKind.SpineObjective, "spine · game_start", "Find a way out of the field."),
            E("obj_ch1_02_fight", WorldTextKind.SpineObjective, "spine · first_combat", "Drive off the remnants."),
            E("obj_ch1_03_meet", WorldTextKind.SpineObjective, "spine · meet_nia_maren", "Walk with Nia and Maren."),
            E("obj_ch1_04_sanctuary", WorldTextKind.SpineObjective, "spine · sanctuary_resonance", "Reach the sanctuary shrine."),
            E("obj_ch1_05_name", WorldTextKind.SpineObjective, "spine · name_accept", "Take the name Elyra."),
            E("obj_ch1_06_boss", WorldTextKind.SpineObjective, "spine · remnant_boss_intro", "Break the remnant on the causeway."),
            E("obj_ch1_07_road", WorldTextKind.SpineObjective, "spine · remnant_boss_outro", "Follow the road to Briarford."),
            E("obj_ch1_08_meal", WorldTextKind.SpineObjective, "spine · first_meal", "Eat at Alba's table."),
            E("obj_ch1_09_close", WorldTextKind.SpineObjective, "spine · chapter1_close", "Rest under a roof."),
            E("obj_ch1_b_millow", WorldTextKind.BranchObjective, "branch · Millow (optional, loops back)", "See Millow. Then return to the road."),
            E("obj_ch1_b_veywatch", WorldTextKind.BranchObjective, "branch · Veywatch Post (optional, loops back)", "Look at Veywatch Post from the road."),
            E("obj_ch1_b_banner_shrine", WorldTextKind.BranchObjective, "branch · Banner Road Shrine (optional)", "Rest at the Banner Road Shrine."),
            E("obj_ch1_b_graves", WorldTextKind.BranchObjective, "branch · graves secret (optional)", "Read what the grave rows still say."),
            E("obj_ch1_b_corruption_front", WorldTextKind.BranchObjective, "branch · corruption-front secret (optional)", "See where the pools stop spreading."),
            E("obj_ch1_b_ford_orchard", WorldTextKind.BranchObjective, "branch · Briarford ford/orchard (optional)", "Walk the ford and the orchard rows."),
            E("env_ch1_sign_battlefield", WorldTextKind.Environment, "sign · battlefield edge", "WEST ROAD. KEEP TO THE STONES. POOLS BITE."),
            E("env_ch1_sign_causeway", WorldTextKind.Environment, "sign · causeway foot", "SANCTUARY AHEAD. BRIARFORD BEYOND. ALDENMERE ROAD CLOSED."),
            E("env_ch1_sign_briarford", WorldTextKind.Environment, "sign · Briarford entry", "BRIARFORD. FORD SHALLOW AFTER RAIN. ASK BEFORE TAKING."),
            E("env_ch1_sign_millow", WorldTextKind.Environment, "sign · Millow lane", "MILLOW. GRAIN, HERBS, MENDING. NO CREDIT FOR MAPS."),
            E("env_ch1_sign_veywatch", WorldTextKind.Environment, "sign · Veywatch Post, road side", "VEYWATCH POST. TRAVELLERS REPORT AT THE GATE."),
            E("env_ch1_sign_aldenmere_gate", WorldTextKind.Environment, "sign · Aldenmere approach vista (gated)", "ALDENMERE ROAD. NO PASSAGE. THE CITY KEEPS ITS OWN."),
            E("env_ch1_plaque_sanctuary", WorldTextKind.Environment, "plaque · first sanctuary shrine", "REST HERE. LEAVE THE GRAVES AS YOU FOUND THEM."),
            E("env_ch1_plaque_banner_shrine", WorldTextKind.Environment, "plaque · Banner Road Shrine", "FOR THE ONES WHO CARRIED WATER. THE ROAD REMEMBERS."),
            E("env_ch1_grave_01", WorldTextKind.Environment, "grave row · legible stone", "— WHO MENDED BANNERS. THE CLOTH OUTLASTED THE NAME."),
            E("env_ch1_grave_02", WorldTextKind.Environment, "grave row · legible stone", "— WHO CARRIED WATER, AND CAME BACK FOR MORE."),
            E("env_ch1_grave_03", WorldTextKind.Environment, "grave row · weathered stone", "THE REST OF THIS NAME IS UNDER THE MOSS."),
            E("env_ch1_grave_fresh_flowers", WorldTextKind.Environment, "grave row · interact, flowers present", "Fresh flowers on one row. None on the others."),
            E("env_ch1_notice_01", WorldTextKind.Environment, "notice board · Briarford", "HERB RUN TO MILLOW: TWO HANDS, ONE BASKET, HOME BY DARK."),
            E("env_ch1_notice_02", WorldTextKind.Environment, "notice board · Briarford", "FORD CART STUCK AGAIN. BRING ROPE, NOT ADVICE."),
            E("env_ch1_notice_03", WorldTextKind.Environment, "notice board · Briarford", "SOUP AT ALBA'S FOR ROAD-WORN TRAVELLERS. KNOCK TWICE."),
            E("env_ch1_notice_04", WorldTextKind.Environment, "notice board · Briarford, older hand", "LOST: ONE BROWN HEN. ANSWERS TO NOTHING. REWARD: EGGS."),
            E("env_ch1_pool_edge", WorldTextKind.Environment, "interact · corruption pool edge", "Purple, still, and wrong. It does not reflect the sky."),
            E("env_ch1_helmet", WorldTextKind.Environment, "interact · fallen helmet, wake field", "Grass grows through it. Someone was here."),
            E("env_ch1_register", WorldTextKind.Environment, "interact · Alba's register, after meal", "Elyra. Just Elyra. Between the miller and the midwife."),
            E("item_ch1_soup_recipe", WorldTextKind.Codex, "Alba's Soup (recipe kept)", "Warm, plain, and enough. Alba measures nothing. Elyra watches twice."),
            E("item_ch1_herb_bundle", WorldTextKind.Codex, "Millow Herb Bundle", "Bitter leaves, tied tight. Nia carried them the whole way."),
            E("item_ch1_crystal_shard", WorldTextKind.Codex, "White Crystal Shard", "White, warm, and light in the hand. It is not glass."),
            E("item_ch1_dawnbrand_codex", WorldTextKind.Codex, "Dawnbrand (as Maren named it)", "Two white blades from her own shards. Maren knew a word for the shape."),
            E("best_ch1_remnant", WorldTextKind.Bestiary, "Battlefield Remnant — after first fight", "Armour that stands up wrong. It remembers a war, not a face."),
            E("best_ch1_remnant_weak", WorldTextKind.Bestiary, "Battlefield Remnant — analysis note", "White crystal light breaks its hold. Cut where the purple gathers."),
            E("best_ch1_boss_remnant", WorldTextKind.Bestiary, "Remnant of the Field — after boss", "It wore a banner for a shroud. The graves stayed. The road reopened."),

        };

        private static readonly Dictionary<string, WorldTextEntry> ById =
            BuildIndex();

        private static Dictionary<string, WorldTextEntry> BuildIndex()
        {
            var map = new Dictionary<string, WorldTextEntry>();
            for (int i = 0; i < Entries.Length; i++)
                map[Entries[i].Id] = Entries[i];
            return map;
        }

        /// <summary>Entry by stable ID, or null. Callers must not
        /// invent fallback player text for a missing ID.</summary>
        public static WorldTextEntry Find(string id)
        {
            WorldTextEntry entry;
            return id != null && ById.TryGetValue(id, out entry)
                ? entry : null;
        }

        /// <summary>Player-facing text by ID; "" when unknown.</summary>
        public static string Text(string id)
        {
            WorldTextEntry entry = Find(id);
            return entry != null ? entry.Text : "";
        }

        public static int CountOfKind(WorldTextKind kind)
        {
            int n = 0;
            for (int i = 0; i < Entries.Length; i++)
                if (Entries[i].Kind == kind) n++;
            return n;
        }

        /// <summary>Spine objective ID for a dialogue trigger
        /// (the source doc's "spine - trigger" column); "" else.</summary>
        public static string SpineObjectiveIdForTrigger(string trigger)
        {
            switch (trigger)
            {
                case "game_start": return "obj_ch1_01_wake";
                case "first_combat": return "obj_ch1_02_fight";
                case "meet_nia_maren": return "obj_ch1_03_meet";
                case "sanctuary_resonance": return "obj_ch1_04_sanctuary";
                case "name_accept": return "obj_ch1_05_name";
                case "remnant_boss_intro": return "obj_ch1_06_boss";
                case "remnant_boss_outro": return "obj_ch1_07_road";
                case "first_meal": return "obj_ch1_08_meal";
                case "chapter1_close": return "obj_ch1_09_close";
                default: return "";
            }
        }

        /// <summary>Branch objective shown only while Elyra stands
        /// in that branch zone; "" on the spine. Briarford is
        /// deliberately unmapped: the ford/orchard branch shares
        /// the spine meal zone, so a zone check cannot tell branch
        /// from spine there and must not hide the meal objective.
        /// Clearing/ignoring a branch never moves the spine chain.</summary>
        public static string BranchObjectiveIdForZone(string zoneId)
        {
            switch (zoneId)
            {
                case "millow": return "obj_ch1_b_millow";
                case "veywatch": return "obj_ch1_b_veywatch";
                case "banner_road": return "obj_ch1_b_banner_shrine";
                case "graves": return "obj_ch1_b_graves";
                case "corruption_front":
                    return "obj_ch1_b_corruption_front";
                default: return "";
            }
        }

        /// <summary>Environment text for a level prop Elyra stands
        /// near (signpost/plaque/grave/shrine props in
        /// WestMapLevel); "" for unmapped props. Notice-board,
        /// helmet, register and fresh-flowers entries have no prop
        /// in the level yet and stay catalog-only until level work
        /// adds one - they are never shown from the wrong place.</summary>
        public static string SignTextIdForProp(string propId)
        {
            switch (propId)
            {
                case "signpost_crater_sw":
                    return "env_ch1_sign_battlefield";
                case "signpost_clear_south":
                case "signpost_shrine_road":
                    return "env_ch1_sign_causeway";
                case "signpost_briarford":
                    return "env_ch1_sign_briarford";
                case "signpost_millow":
                    return "env_ch1_sign_millow";
                case "signpost_veywatch":
                    return "env_ch1_sign_veywatch";
                case "signpost_alden_vista":
                    return "env_ch1_sign_aldenmere_gate";
                case "shrine":
                    return "env_ch1_plaque_sanctuary";
                case "shrine_banner_road":
                    return "env_ch1_plaque_banner_shrine";
                case "signpost_graves_w":
                    return "env_ch1_grave_01";
                case "signpost_graves_e":
                    return "env_ch1_grave_02";
                case "signpost_corruption":
                    return "env_ch1_pool_edge";
                default: return "";
            }
        }

        /// <summary>Codex/bestiary unlock gate. Unknown IDs and
        /// non-journal kinds never unlock. Bestiary entries unlock
        /// only after their encounter; the analysis note only
        /// after analysis reveals it.</summary>
        public static bool IsUnlocked(string id, WorldTextFacts facts)
        {
            switch (id)
            {
                case "item_ch1_soup_recipe": return facts.MealSeen;
                case "item_ch1_herb_bundle": return facts.HerbBundleSeen;
                case "item_ch1_crystal_shard":
                    return facts.CrystalShardSeen;
                case "item_ch1_dawnbrand_codex":
                    return facts.DawnbrandUnlocked;
                case "best_ch1_remnant": return facts.FirstFightDone;
                case "best_ch1_remnant_weak":
                    return facts.FirstFightDone && facts.AnalysisDone;
                case "best_ch1_boss_remnant": return facts.BossDefeated;
                default: return false;
            }
        }

        /// <summary>Unlocked journal entries (codex then bestiary,
        /// catalog order) for the pause-menu journal page.</summary>
        public static List<WorldTextEntry> UnlockedJournal(
            WorldTextFacts facts)
        {
            var list = new List<WorldTextEntry>();
            for (int i = 0; i < Entries.Length; i++)
            {
                WorldTextEntry e = Entries[i];
                if ((e.Kind == WorldTextKind.Codex
                        || e.Kind == WorldTextKind.Bestiary)
                    && IsUnlocked(e.Id, facts))
                    list.Add(e);
            }
            return list;
        }

        /// <summary>Catalog validation: 41 entries in the authored
        /// kind counts, unique IDs, non-empty text within the
        /// 100-char box budget. Empty list = valid.</summary>
        public static List<string> Validate()
        {
            var errors = new List<string>();
            if (Entries.Length != 41)
                errors.Add("world text count " + Entries.Length
                    + " != 41");
            if (CountOfKind(WorldTextKind.SpineObjective) != 9
                || CountOfKind(WorldTextKind.BranchObjective) != 6
                || CountOfKind(WorldTextKind.Environment) != 19
                || CountOfKind(WorldTextKind.Codex) != 4
                || CountOfKind(WorldTextKind.Bestiary) != 3)
                errors.Add("world text kind counts drifted "
                    + "(want 9/6/19/4/3)");
            var seen = new HashSet<string>();
            for (int i = 0; i < Entries.Length; i++)
            {
                WorldTextEntry e = Entries[i];
                if (string.IsNullOrEmpty(e.Id) || !seen.Add(e.Id))
                    errors.Add("duplicate/empty world text id at " + i);
                if (string.IsNullOrEmpty(e.Text))
                    errors.Add(e.Id + " has no text");
                else if (e.Text.Length > 100)
                    errors.Add(e.Id + " over 100 chars ("
                        + e.Text.Length + ")");
            }
            return errors;
        }
    }
}
