// Framework-free self-tests for the Chapter 1 world-text catalog
// and its runtime resolvers (objectives/signs/codex/bestiary).
using System.Collections.Generic;

namespace Eclipsia.Gameplay.Content
{
    public static class WorldTextSelfTests
    {
        public static List<string> RunAll()
        {
            var f = new List<string>();
            Check(f, "catalog validates (41, 9/6/19/4/3, <=100 chars)",
                WorldText.Validate().Count == 0);
            Check(f, "unknown id resolves empty, never invented",
                WorldText.Text("obj_ch1_nope") == ""
                && WorldText.Find(null) == null);
            string[] triggers =
            {
                "game_start", "first_combat", "meet_nia_maren",
                "sanctuary_resonance", "name_accept",
                "remnant_boss_intro", "remnant_boss_outro",
                "first_meal", "chapter1_close",
            };
            var spineIds = new HashSet<string>();
            for (int i = 0; i < triggers.Length; i++)
            {
                string id = WorldText.SpineObjectiveIdForTrigger(
                    triggers[i]);
                spineIds.Add(id);
                Check(f, "spine objective for " + triggers[i],
                    WorldText.Find(id) != null
                    && WorldText.Find(id).Kind
                        == WorldTextKind.SpineObjective);
            }
            Check(f, "9 triggers map to 9 distinct spine objectives",
                spineIds.Count == 9);
            Check(f, "unknown trigger has no objective",
                WorldText.SpineObjectiveIdForTrigger("nope") == "");
            Check(f, "branch zones resolve, spine zones do not",
                WorldText.BranchObjectiveIdForZone("millow")
                    == "obj_ch1_b_millow"
                && WorldText.BranchObjectiveIdForZone("veywatch")
                    == "obj_ch1_b_veywatch"
                && WorldText.BranchObjectiveIdForZone("banner_road")
                    == "obj_ch1_b_banner_shrine"
                && WorldText.BranchObjectiveIdForZone("graves")
                    == "obj_ch1_b_graves"
                && WorldText.BranchObjectiveIdForZone(
                    "corruption_front")
                    == "obj_ch1_b_corruption_front"
                && WorldText.BranchObjectiveIdForZone("briarford")
                    == ""
                && WorldText.BranchObjectiveIdForZone("crater") == "");
            Check(f, "sign props resolve to environment text",
                WorldText.Text(WorldText.SignTextIdForProp(
                    "signpost_briarford")).StartsWith("BRIARFORD.")
                && WorldText.SignTextIdForProp("signpost_alden_vista")
                    == "env_ch1_sign_aldenmere_gate"
                && WorldText.SignTextIdForProp("shrine_banner_road")
                    == "env_ch1_plaque_banner_shrine"
                && WorldText.SignTextIdForProp("tree_whatever") == "");
            var none = new WorldTextFacts();
            Check(f, "journal empty before any beat",
                WorldText.UnlockedJournal(none).Count == 0);
            var early = new WorldTextFacts
            {
                FirstFightDone = true,
                CrystalShardSeen = true,
            };
            Check(f, "remnant + shard unlock, analysis note gated",
                WorldText.IsUnlocked("best_ch1_remnant", early)
                && !WorldText.IsUnlocked(
                    "best_ch1_remnant_weak", early)
                && WorldText.IsUnlocked(
                    "item_ch1_crystal_shard", early)
                && !WorldText.IsUnlocked(
                    "item_ch1_dawnbrand_codex", early)
                && !WorldText.IsUnlocked(
                    "best_ch1_boss_remnant", early));
            var all = new WorldTextFacts
            {
                FirstFightDone = true, AnalysisDone = true,
                BossDefeated = true, DawnbrandUnlocked = true,
                MealSeen = true, HerbBundleSeen = true,
                CrystalShardSeen = true,
            };
            Check(f, "all 7 journal entries unlock when earned",
                WorldText.UnlockedJournal(all).Count == 7);
            Check(f, "objectives/signs are not journal entries",
                !WorldText.IsUnlocked("obj_ch1_01_wake", all)
                && !WorldText.IsUnlocked(
                    "env_ch1_sign_briarford", all));
            // Every chain step objective is a catalog spine entry.
            for (int i = 0; i < Chapter1Content.Steps.Length; i++)
            {
                Chapter1Step s = Chapter1Content.Steps[i];
                Check(f, "step " + s.Id + " objective in catalog",
                    s.ObjectiveText.Length > 0
                    && s.ObjectiveText
                        == WorldText.Text(s.ObjectiveTextId));
            }
            return f;
        }

        private static void Check(List<string> f, string name, bool ok)
        {
            if (!ok) f.Add(name);
        }
    }
}
