// Chapter 1 slice content wiring (Ticket B, Framework V2). Pure C#, no
// UnityEngine. Objective chain for the Western Awakening Battlefield:
//
//   awakening (crater) -> first fight -> meet Nia/Maren on the
//   approach road -> sanctuary/Dawnbrand resonance at the shrine
//   -> naming -> causeway -> corrupted battlefield
//   remnant (clearing boss) -> Briarford first meal with Sister Alba
//   -> quiet chapter close -> Chapter 1 complete. The chain owns the
//   whole story-linear spine including the closing beats; dialogue
//   seen-flags alone no longer carry chapter completion.
//
// Canon guardrails: Dawnbrand unlocks by sanctuary/shrine resonance in
// Ch.1 (never by protecting Nia; that is Cinder Halo in Ch.2), the boss
// is the corrupted battlefield remnant, corruption is not an element,
// death returns Elyra to the last sanctuary as gameplay only (the chain
// never regresses on death and no step references respawning).
// Step dialogue labels stay "dialogue:ch1_..." IDs only: authored
// lines live in the Ink content (DialogueSession triggers), never here.
//
// Wiring: feed OnZoneEntered(elyra.CurrentZoneId) on zone change, call
// NotifyDawnbrandResonated() where shrine resonance is granted,
// NotifyRemnantDefeated() on boss death, and
// NotifyDialogueSceneFinished(triggerId) when a dialogue scene ends
// (first_meal / chapter1_close advance the closing steps; every other
// trigger is ignored). Push ObjectiveText into the HUD snapshot.
// Persist CurrentStepId; restore with TryRestoreStepId() plus
// AdvanceToAtLeast() reconciliation from harder save facts. Spine
// zone/prop IDs are Gate1ALevel IDs; closing IDs (briarford /
// marker_alba) are WestMapLevel IDs, validated when the level under
// check contains Briarford (the live bootstrap level does).
using System.Collections.Generic;
using Eclipsia.Core.Combat;
using Eclipsia.Data;

namespace Eclipsia.Gameplay.Content
{
    /// <summary>Things gameplay can report to the chain. Out-of-order reports are ignored.</summary>
    public enum Chapter1Event
    {
        LeftCrater = 0,          // awakening beat done, approach reached
        SanctuaryReached = 1,    // Nia/Maren sanctuary terrace entered
        DawnbrandResonated = 2,  // shrine resonance granted Dawnbrand
        ClearingReached = 3,     // remnant arena entered
        RemnantDefeated = 4,     // boss broken; Briarford leg begins
        FirstMealFinished = 5,   // Alba first-meal scene ended/skipped
        ChapterCloseFinished = 6,// quiet close scene ended/skipped
    }

    /// <summary>One authored objective step. Stable string ID; HUD text is one line.</summary>
    public sealed class Chapter1Step
    {
        public string Id;
        /// <summary>Gate1ALevel zone this step plays in ("" = no single zone).</summary>
        public string ZoneId;
        /// <summary>Gate1ALevel prop the step points at ("" = none).</summary>
        public string AnchorPropId;
        /// <summary>WorldText spine-objective ID for this step
        /// (chapter1-world-text.md); HUD text resolves from the
        /// catalog, never a second copy here.</summary>
        public string ObjectiveTextId;
        /// <summary>One-line HUD objective while this step is current.</summary>
        public string ObjectiveText
        {
            get { return WorldText.Text(ObjectiveTextId); }
        }
        /// <summary>Dialogue label ID, shown once on step entry. Authored text lives in Ink.</summary>
        public string DialogueLabelId;
        /// <summary>Event that completes this step (null on the terminal step).</summary>
        public Chapter1Event? CompletesOn;
        /// <summary>Skill this step unlocks (BasicChain = none).</summary>
        public SkillId UnlocksSkill;

        public Chapter1Step(string id, string zoneId, string anchorPropId,
            string objectiveTextId, string dialogueLabelId,
            Chapter1Event? completesOn, SkillId unlocksSkill)
        {
            Id = id;
            ZoneId = zoneId;
            AnchorPropId = anchorPropId;
            ObjectiveTextId = objectiveTextId;
            DialogueLabelId = dialogueLabelId;
            CompletesOn = completesOn;
            UnlocksSkill = unlocksSkill;
        }
    }

    public static class Chapter1Content
    {
        public const int ChapterNumber = 1;
        /// <summary>Working outline: 12 chapters / 3 arcs (not locked canon).</summary>
        public const int CampaignChapterCount = 12;
        public const string BossDisplayName = "Corrupted Battlefield Remnant";
        public const string BossPropId = "remnant_boss";
        public const string ShrinePropId = "shrine";
        public const string NiaMarkerPropId = "marker_nia";
        public const string MarenMarkerPropId = "marker_maren";
        /// <summary>WestMapLevel closing zone + Alba marker prop.</summary>
        public const string BriarfordZoneId = "briarford";
        public const string AlbaMarkerPropId = "marker_alba";
        public const string MealStepId = "ch1_briarford_meal";
        public const string CloseStepId = "ch1_chapter_close";
        public const string CompleteStepId = "ch1_slice_complete";

        /// <summary>The authored chain, in order. Last step is terminal.</summary>
        public static readonly Chapter1Step[] Steps =
        {
            new Chapter1Step(
                "ch1_awakening", "crater", "crater_heart",
                "obj_ch1_01_wake",
                "dialogue:ch1_awakening",
                Chapter1Event.LeftCrater, SkillId.BasicChain),
            new Chapter1Step(
                "ch1_sanctuary_nia_maren", "approach", NiaMarkerPropId,
                "obj_ch1_03_meet",
                "dialogue:ch1_sanctuary_nia_maren",
                Chapter1Event.SanctuaryReached, SkillId.BasicChain),
            new Chapter1Step(
                "ch1_dawnbrand_unlock", "sanctuary", ShrinePropId,
                "obj_ch1_04_sanctuary",
                "dialogue:ch1_dawnbrand_unlock",
                Chapter1Event.DawnbrandResonated, SkillId.Dawnbrand),
            new Chapter1Step(
                "ch1_causeway", "causeway", Gate1ALevel.ResonanceGateId,
                "obj_ch1_06_boss",
                "dialogue:ch1_causeway",
                Chapter1Event.ClearingReached, SkillId.BasicChain),
            new Chapter1Step(
                "ch1_remnant_boss", "clearing", BossPropId,
                "obj_ch1_06_boss",
                "dialogue:ch1_remnant_boss",
                Chapter1Event.RemnantDefeated, SkillId.BasicChain),
            new Chapter1Step(
                MealStepId, BriarfordZoneId, AlbaMarkerPropId,
                "obj_ch1_07_road",
                "dialogue:ch1_briarford_meal",
                Chapter1Event.FirstMealFinished, SkillId.BasicChain),
            new Chapter1Step(
                CloseStepId, BriarfordZoneId, AlbaMarkerPropId,
                "obj_ch1_09_close",
                "dialogue:ch1_chapter_close",
                Chapter1Event.ChapterCloseFinished, SkillId.BasicChain),
            new Chapter1Step(
                CompleteStepId, BriarfordZoneId, "",
                "obj_ch1_09_close",
                "dialogue:ch1_slice_complete",
                null, SkillId.BasicChain),
        };

        public static Chapter1Step StepById(string id)
        {
            for (int i = 0; i < Steps.Length; i++)
                if (Steps[i].Id == id) return Steps[i];
            return null;
        }

        /// <summary>
        /// Content validation against the authored level: unique stable
        /// IDs, every zone/anchor exists, sanctuary before Dawnbrand
        /// before boss, only Dawnbrand unlocks in Ch.1, dialogue stays
        /// labelled dialogue:ch1_*. Empty list = valid.
        /// </summary>
        public static List<string> Validate(LevelDef level)
        {
            var errors = new List<string>();
            if (level == null) { errors.Add("level is null"); return errors; }

            var zoneIds = new HashSet<string>();
            for (int i = 0; i < level.Zones.Count; i++) zoneIds.Add(level.Zones[i].Id);
            var propIds = new HashSet<string>();
            for (int i = 0; i < level.Props.Count; i++) propIds.Add(level.Props[i].Id);

            var seen = new HashSet<string>();
            int sanctuaryAt = -1, dawnbrandAt = -1, bossAt = -1;
            int mealAt = -1, closeAt = -1;
            // Gate1ALevel is the greybox spine only (no Briarford);
            // WestMapLevel is the live chapter level. Closing-step
            // zone/anchor checks apply exactly when Briarford exists
            // in the level under check, so neither level can silently
            // lose its anchors.
            bool hasBriarford = zoneIds.Contains(BriarfordZoneId);
            for (int i = 0; i < Steps.Length; i++)
            {
                Chapter1Step s = Steps[i];
                if (string.IsNullOrEmpty(s.Id) || !seen.Add(s.Id))
                    errors.Add("duplicate/empty step id at " + i);
                if (WorldText.Find(s.ObjectiveTextId) == null
                    || WorldText.Find(s.ObjectiveTextId).Kind
                        != WorldTextKind.SpineObjective)
                    errors.Add("step " + s.Id
                        + " objective is not a spine world-text ID: "
                        + s.ObjectiveTextId);
                if (s.DialogueLabelId == null
                    || !s.DialogueLabelId.StartsWith("dialogue:"))
                    errors.Add("step " + s.Id + " dialogue label is not a dialogue:ch1_* ID");
                bool closingStep = s.ZoneId == BriarfordZoneId;
                if (!string.IsNullOrEmpty(s.ZoneId) && !zoneIds.Contains(s.ZoneId)
                    && (!closingStep || hasBriarford))
                    errors.Add("step " + s.Id + " zone not in level: " + s.ZoneId);
                if (!string.IsNullOrEmpty(s.AnchorPropId) && !propIds.Contains(s.AnchorPropId)
                    && (!closingStep || hasBriarford))
                    errors.Add("step " + s.Id + " anchor prop not in level: " + s.AnchorPropId);
                if (s.UnlocksSkill != SkillId.BasicChain && s.UnlocksSkill != SkillId.Dawnbrand)
                    errors.Add("step " + s.Id + " unlocks a later-chapter skill: " + s.UnlocksSkill);
                if (i < Steps.Length - 1 && !s.CompletesOn.HasValue)
                    errors.Add("step " + s.Id + " can never complete");
                if (s.Id == "ch1_sanctuary_nia_maren") sanctuaryAt = i;
                if (s.UnlocksSkill == SkillId.Dawnbrand) dawnbrandAt = i;
                if (s.Id == "ch1_remnant_boss") bossAt = i;
                if (s.Id == MealStepId) mealAt = i;
                if (s.Id == CloseStepId) closeAt = i;
            }
            if (Steps[Steps.Length - 1].CompletesOn.HasValue)
                errors.Add("terminal step must not complete further");
            if (sanctuaryAt < 0 || dawnbrandAt < 0 || bossAt < 0
                || mealAt < 0 || closeAt < 0
                || !(sanctuaryAt < dawnbrandAt && dawnbrandAt < bossAt
                     && bossAt < mealAt && mealAt < closeAt))
                errors.Add("chain order must be sanctuary -> Dawnbrand -> remnant boss -> meal -> close");
            if (hasBriarford && !propIds.Contains(AlbaMarkerPropId))
                errors.Add("Alba marker missing from Briarford level");
            if (!propIds.Contains(NiaMarkerPropId) || !propIds.Contains(MarenMarkerPropId))
                errors.Add("Nia/Maren sanctuary markers missing from level");
            if (!propIds.Contains(BossPropId))
                errors.Add("remnant boss prop missing from level");
            return errors;
        }
    }

    /// <summary>
    /// Runtime chain state. Advances only on the expected event, in
    /// order; duplicates and out-of-order reports are ignored, so zone
    /// re-entry, death/respawn and backtracking can never regress or
    /// skip the slice. DawnbrandUnlocked is true from the resonance
    /// step's completion onward (integrator mirrors it into SkillUnlocks).
    /// </summary>
    public sealed class Chapter1Slice
    {
        private int _index;
        private bool _dialoguePending;

        public Chapter1Slice()
        {
            _index = 0;
            _dialoguePending = true;
        }

        public Chapter1Step CurrentStep { get { return Chapter1Content.Steps[_index]; } }
        public string CurrentStepId { get { return CurrentStep.Id; } }
        public int CurrentStepIndex { get { return _index; } }
        public bool IsComplete
        {
            get { return _index >= Chapter1Content.Steps.Length - 1; }
        }
        /// <summary>HUD-ready one-line objective for the current step.</summary>
        public string ObjectiveText { get { return CurrentStep.ObjectiveText; } }
        /// <summary>WorldText ID behind ObjectiveText.</summary>
        public string ObjectiveTextId
        {
            get { return CurrentStep.ObjectiveTextId; }
        }
        /// <summary>Boss bar name while the boss step is current; "" otherwise.</summary>
        public string BossName
        {
            get
            {
                return CurrentStep.Id == "ch1_remnant_boss"
                    ? Chapter1Content.BossDisplayName : "";
            }
        }
        /// <summary>True once shrine resonance has granted Dawnbrand.</summary>
        public bool DawnbrandUnlocked
        {
            get
            {
                for (int i = 0; i < _index; i++)
                    if (Chapter1Content.Steps[i].UnlocksSkill == SkillId.Dawnbrand)
                        return true;
                return false;
            }
        }
        /// <summary>Resonance flag for the level gate, once Dawnbrand is unlocked.</summary>
        public string GrantedFlag
        {
            get { return DawnbrandUnlocked ? Gate1ALevel.ResonanceFlag : ""; }
        }

        /// <summary>
        /// Report a gameplay event. Returns true only if it completed the
        /// current step and advanced the chain.
        /// </summary>
        public bool Notify(Chapter1Event evt)
        {
            Chapter1Step step = CurrentStep;
            if (!step.CompletesOn.HasValue || step.CompletesOn.Value != evt)
                return false;
            _index++;
            _dialoguePending = true;
            return true;
        }

        /// <summary>
        /// Zone-entry wiring against Gate1ALevel zone IDs. Leaving the
        /// crater (approach) ends awakening; entering sanctuary, then
        /// clearing, advance their steps. The Dawnbrand step completes
        /// only via NotifyDawnbrandResonated (shrine interaction), never
        /// by merely standing in the sanctuary.
        /// </summary>
        public bool OnZoneEntered(string zoneId)
        {
            switch (zoneId)
            {
                case "approach": return Notify(Chapter1Event.LeftCrater);
                case "sanctuary":
                    // Reaching the sanctuary proves the crater was left,
                    // even if the approach zone change was never observed.
                    bool left = Notify(Chapter1Event.LeftCrater);
                    return Notify(Chapter1Event.SanctuaryReached) || left;
                case "clearing": return Notify(Chapter1Event.ClearingReached);
                default: return false; // crater / causeway / unknown: no advance
            }
        }

        /// <summary>Shrine resonance granted (call where the unlock fires).</summary>
        public bool NotifyDawnbrandResonated()
        {
            return Notify(Chapter1Event.DawnbrandResonated);
        }

        /// <summary>Remnant boss death. Advances to the Briarford
        /// meal step, never straight to complete: the closing beats
        /// are mandatory spine, not optional branches.</summary>
        public bool NotifyRemnantDefeated()
        {
            return Notify(Chapter1Event.RemnantDefeated);
        }

        /// <summary>Alba first-meal scene finished or skipped
        /// (skipping is a UI choice; the beat still happened).</summary>
        public bool NotifyFirstMealFinished()
        {
            return Notify(Chapter1Event.FirstMealFinished);
        }

        /// <summary>Quiet chapter-close scene finished or skipped.</summary>
        public bool NotifyChapterCloseFinished()
        {
            return Notify(Chapter1Event.ChapterCloseFinished);
        }

        /// <summary>
        /// Dialogue-scene feed for the bootstrap: only the two Alba
        /// closing triggers move the chain; every other scene
        /// (wake/fight/meet/resonance/naming/boss intro/outro) is
        /// owned by its own zone/resonance/boss feed and is ignored
        /// here, so a replayed or recovered scene can never skip a
        /// step. Returns true only on an actual advance.
        /// </summary>
        public bool NotifyDialogueSceneFinished(string triggerId)
        {
            if (triggerId == "first_meal")
                return NotifyFirstMealFinished();
            if (triggerId == "chapter1_close")
                return NotifyChapterCloseFinished();
            return false;
        }

        /// <summary>
        /// Forward-only reconciliation from harder save facts (boss
        /// cleared, dialogue seen-flags): move to stepId only if it
        /// is ahead of the current step. Never regresses, unknown
        /// IDs refused. Returns true on an actual move.
        /// </summary>
        public bool AdvanceToAtLeast(string stepId)
        {
            for (int i = 0; i < Chapter1Content.Steps.Length; i++)
            {
                if (Chapter1Content.Steps[i].Id != stepId) continue;
                if (i <= _index) return false;
                _index = i;
                _dialoguePending = true;
                return true;
            }
            return false;
        }

        /// <summary>
        /// Death/respawn never regresses the chain (sanctuary return is
        /// gameplay only). Present so the integrator has an explicit
        /// no-op hook instead of resetting content state.
        /// </summary>
        public void OnDeath()
        {
        }

        /// <summary>
        /// Dialogue label ID for the current step, once per step
        /// entry. Returns false when already shown. The label is an ID
        /// for the dialogue system, not drafted text.
        /// </summary>
        public bool TryConsumeDialogueLabel(out string label)
        {
            if (!_dialoguePending)
            {
                label = "";
                return false;
            }
            _dialoguePending = false;
            label = CurrentStep.DialogueLabelId;
            return true;
        }

        /// <summary>
        /// Restore from a persisted step ID (save integration is the
        /// integrator's; unknown IDs are refused and state is kept).
        /// Restoring past the Dawnbrand step also restores the unlock.
        /// </summary>
        public bool TryRestoreStepId(string stepId)
        {
            for (int i = 0; i < Chapter1Content.Steps.Length; i++)
            {
                if (Chapter1Content.Steps[i].Id != stepId) continue;
                _index = i;
                _dialoguePending = true;
                return true;
            }
            return false;
        }
    }
}
