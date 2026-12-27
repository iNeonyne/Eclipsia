// Framework-free self-tests for the Chapter 1 objective chain.
// Call RunAll() from an EditMode test or headless harness; empty = pass.
using System.Collections.Generic;
using Eclipsia.Data;

namespace Eclipsia.Gameplay.Content
{
    public static class Chapter1SelfTests
    {
        public static List<string> RunAll()
        {
            var failures = new List<string>();
            ContentValidatesAgainstLevel(failures);
            FullChainWalk(failures);
            OutOfOrderIgnored(failures);
            DeathNeverRegresses(failures);
            DialogueLabelOncePerStep(failures);
            RestoreByStepId(failures);
            ClosingSceneReconcilesLaggingChain(failures);
            return failures;
        }

        private static void ContentValidatesAgainstLevel(List<string> f)
        {
            List<string> errors = Chapter1Content.Validate(Gate1ALevel.Build());
            for (int i = 0; i < errors.Count; i++)
                f.Add("content validation (greybox spine): " + errors[i]);
            // Live chapter level: closing zone/anchor must exist too.
            List<string> westErrors =
                Chapter1Content.Validate(WestMapLevel.Build());
            for (int i = 0; i < westErrors.Count; i++)
                f.Add("content validation (west): " + westErrors[i]);
            Check(f, "chapter 1 of 12-chapter outline",
                Chapter1Content.ChapterNumber == 1
                && Chapter1Content.CampaignChapterCount == 12);
            // Order is the authored chain, not just any valid order.
            string[] expected =
            {
                "ch1_awakening",
                "ch1_sanctuary_nia_maren",
                "ch1_dawnbrand_unlock",
                "ch1_causeway",
                "ch1_remnant_boss",
                "ch1_briarford_meal",
                "ch1_chapter_close",
                "ch1_slice_complete",
            };
            Check(f, "chain length", Chapter1Content.Steps.Length == expected.Length);
            for (int i = 0; i < expected.Length && i < Chapter1Content.Steps.Length; i++)
                Check(f, "chain step " + i + " is " + expected[i],
                    Chapter1Content.Steps[i].Id == expected[i]);
        }

        private static void FullChainWalk(List<string> f)
        {
            var slice = new Chapter1Slice();
            Check(f, "starts at awakening",
                slice.CurrentStepId == "ch1_awakening" && !slice.IsComplete
                && !slice.DawnbrandUnlocked && slice.BossName == "");
            Check(f, "awakening objective shown", slice.ObjectiveText.Length > 0);

            Check(f, "leaving crater advances", slice.OnZoneEntered("approach"));
            Check(f, "now sanctuary step",
                slice.CurrentStepId == "ch1_sanctuary_nia_maren");
            Check(f, "sanctuary entry advances", slice.OnZoneEntered("sanctuary"));
            Check(f, "now Dawnbrand step, still locked",
                slice.CurrentStepId == "ch1_dawnbrand_unlock"
                && !slice.DawnbrandUnlocked);
            // Standing in the sanctuary again must not grant resonance.
            Check(f, "sanctuary re-entry does not unlock",
                !slice.OnZoneEntered("sanctuary") && !slice.DawnbrandUnlocked);
            Check(f, "resonance advances", slice.NotifyDawnbrandResonated());
            Check(f, "Dawnbrand unlocked + gate flag granted",
                slice.DawnbrandUnlocked
                && slice.GrantedFlag == Gate1ALevel.ResonanceFlag);
            Check(f, "now causeway step", slice.CurrentStepId == "ch1_causeway");
            Check(f, "causeway zone does not skip boss",
                !slice.OnZoneEntered("causeway"));
            Check(f, "clearing advances to boss", slice.OnZoneEntered("clearing"));
            Check(f, "boss step + boss bar name",
                slice.CurrentStepId == "ch1_remnant_boss"
                && slice.BossName == Chapter1Content.BossDisplayName);
            Check(f, "remnant defeat starts Briarford leg, not complete",
                slice.NotifyRemnantDefeated() && !slice.IsComplete
                && slice.CurrentStepId == "ch1_briarford_meal"
                && slice.BossName == "");
            Check(f, "meal objective is world-text road objective",
                slice.ObjectiveTextId == "obj_ch1_07_road"
                && slice.ObjectiveText
                    == WorldText.Text("obj_ch1_07_road"));
            // Zone entry alone never plays the closing scenes.
            Check(f, "briarford entry does not skip meal",
                !slice.OnZoneEntered("briarford")
                && slice.CurrentStepId == "ch1_briarford_meal");
            Check(f, "non-closing dialogue does not advance chain",
                !slice.NotifyDialogueSceneFinished("remnant_boss_outro")
                && !slice.NotifyDialogueSceneFinished("game_start"));
            Check(f, "meal scene advances to close step",
                slice.NotifyDialogueSceneFinished("first_meal")
                && slice.CurrentStepId == "ch1_chapter_close"
                && !slice.IsComplete);
            Check(f, "duplicate meal scene ignored",
                !slice.NotifyDialogueSceneFinished("first_meal"));
            Check(f, "close scene completes chapter",
                slice.NotifyDialogueSceneFinished("chapter1_close")
                && slice.IsComplete
                && slice.ObjectiveText
                    == WorldText.Text("obj_ch1_09_close"));
            Check(f, "terminal step accepts nothing further",
                !slice.NotifyRemnantDefeated()
                && !slice.NotifyDialogueSceneFinished("chapter1_close")
                && !slice.OnZoneEntered("clearing"));
        }

        private static void OutOfOrderIgnored(List<string> f)
        {
            var slice = new Chapter1Slice();
            Check(f, "boss defeat before boss ignored",
                !slice.NotifyRemnantDefeated()
                && slice.CurrentStepId == "ch1_awakening");
            Check(f, "resonance before sanctuary ignored",
                !slice.NotifyDawnbrandResonated() && !slice.DawnbrandUnlocked);
            Check(f, "clearing before unlock ignored",
                !slice.OnZoneEntered("clearing")
                && slice.CurrentStepId == "ch1_awakening");
            Check(f, "unknown zone ignored", !slice.OnZoneEntered("nowhere"));
            // Sanctuary reached without an observed approach crossing:
            // awakening is implied, chain lands on the Dawnbrand step.
            Check(f, "sanctuary implies crater left",
                slice.OnZoneEntered("sanctuary")
                && slice.CurrentStepId == "ch1_dawnbrand_unlock");
            Check(f, "duplicate resonance ignored after unlock",
                slice.NotifyDawnbrandResonated()
                && !slice.NotifyDawnbrandResonated());
            // Closing scenes before the boss can never skip the spine.
            var early = new Chapter1Slice();
            Check(f, "meal/close before boss ignored",
                !early.NotifyDialogueSceneFinished("first_meal")
                && !early.NotifyDialogueSceneFinished("chapter1_close")
                && early.CurrentStepId == "ch1_awakening");
            // Forward-only reconciliation helper.
            Check(f, "advance-to-at-least moves forward once",
                early.AdvanceToAtLeast("ch1_briarford_meal")
                && !early.AdvanceToAtLeast("ch1_briarford_meal")
                && !early.AdvanceToAtLeast("ch1_causeway")
                && !early.AdvanceToAtLeast("ch9_nowhere")
                && early.CurrentStepId == "ch1_briarford_meal"
                && early.DawnbrandUnlocked);
        }

        private static void DeathNeverRegresses(List<string> f)
        {
            var slice = new Chapter1Slice();
            slice.OnZoneEntered("approach");
            slice.OnZoneEntered("sanctuary");
            slice.NotifyDawnbrandResonated();
            slice.OnZoneEntered("clearing");
            slice.OnDeath();
            Check(f, "death at boss keeps boss step + unlock",
                slice.CurrentStepId == "ch1_remnant_boss"
                && slice.DawnbrandUnlocked);
            // Respawn walk back through earlier zones changes nothing.
            slice.OnZoneEntered("sanctuary");
            slice.OnZoneEntered("approach");
            Check(f, "backtracking does not regress",
                slice.CurrentStepId == "ch1_remnant_boss");
        }

        private static void DialogueLabelOncePerStep(List<string> f)
        {
            var slice = new Chapter1Slice();
            string label;
            Check(f, "awakening dialogue label once",
                slice.TryConsumeDialogueLabel(out label)
                && label == "dialogue:ch1_awakening");
            Check(f, "same step label not repeated",
                !slice.TryConsumeDialogueLabel(out label));
            slice.OnZoneEntered("approach");
            Check(f, "next step label fires",
                slice.TryConsumeDialogueLabel(out label)
                && label == "dialogue:ch1_sanctuary_nia_maren");
            for (int i = 0; i < Chapter1Content.Steps.Length; i++)
                Check(f, "dialogue label stays dialogue:ch1_* " + i,
                    Chapter1Content.Steps[i].DialogueLabelId
                        .StartsWith("dialogue:"));
        }

        private static void RestoreByStepId(List<string> f)
        {
            var slice = new Chapter1Slice();
            Check(f, "restore to boss step",
                slice.TryRestoreStepId("ch1_remnant_boss")
                && slice.CurrentStepId == "ch1_remnant_boss"
                && slice.DawnbrandUnlocked);
            Check(f, "unknown step id refused, state kept",
                !slice.TryRestoreStepId("ch9_nowhere")
                && slice.CurrentStepId == "ch1_remnant_boss");
            Check(f, "restore to meal step keeps unlock, not complete",
                slice.TryRestoreStepId("ch1_briarford_meal")
                && slice.DawnbrandUnlocked && !slice.IsComplete);
            Check(f, "restore to start relocks Dawnbrand",
                slice.TryRestoreStepId("ch1_awakening")
                && !slice.DawnbrandUnlocked && slice.GrantedFlag == "");
        }


        // Objective stick regression: a closing scene that
        // finished while the chain lagged (boss step) must move
        // the objective forward, never stick on a played beat.
        private static void ClosingSceneReconcilesLaggingChain(
            List<string> f)
        {
            var slice = new Chapter1Slice();
            slice.TryRestoreStepId("ch1_remnant_boss");
            // Slice alone stays strict (meal before boss ignored);
            // the bootstrap heals a lagging chain with
            // AdvanceToAtLeast on the finished-scene fact.
            Check(f, "meal at boss step ignored by slice",
                !slice.NotifyDialogueSceneFinished("first_meal"));
            Check(f, "bootstrap heal advances lagging chain",
                slice.AdvanceToAtLeast(
                    Chapter1Content.CloseStepId)
                && slice.CurrentStepId
                    == Chapter1Content.CloseStepId);
            var slice3 = new Chapter1Slice();
            Check(f, "non-closing scene never skips chain",
                !slice3.NotifyDialogueSceneFinished(
                    "meet_nia_maren")
                && slice3.CurrentStepId == "ch1_awakening");
        }

        private static void Check(List<string> f, string name, bool ok)
        {
            if (!ok) f.Add(name);
        }
    }
}
