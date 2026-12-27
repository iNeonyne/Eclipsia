// OW-2 guidance (canon §30.4, roadmap doc 06 §4.5): the main-quest
// journal is the DEFAULT guidance — place + person + story reason,
// never a pin-chase. Pure C#, no UnityEngine. Candidate only.
//
// One entry per Chapter1Content step (Chapter 1 / West only; later
// chapters add their own catalog when authored). The journal knows no
// more than Elyra: entries for future steps are never exposed, no
// entry reveals creator/entity truth, Dawnbrand is sanctuary
// resonance (never "protect Nia" — that is Cinder Halo, Ch.2), and
// no entry references death/respawn (gameplay-only rule). Text here
// is candidate journal prose for story QC; authored dialogue stays
// in Ink and one-line HUD objectives stay in WorldText — this file
// must not duplicate either.
using System.Collections.Generic;
using Eclipsia.Gameplay.Content;

namespace Eclipsia.Gameplay.Guidance
{
    /// <summary>One main-quest journal entry: where, who, and why.</summary>
    public sealed class JournalEntry
    {
        /// <summary>Chapter1Content step ID this entry belongs to.</summary>
        public string StepId;
        /// <summary>Place the main quest waits (named, diegetic).</summary>
        public string Place;
        /// <summary>Person the quest waits with/at; explicit "no one"
        /// wording when the beat is solitary — never blank.</summary>
        public string Person;
        /// <summary>Story reason to go, in Elyra's current knowledge.</summary>
        public string Reason;
        /// <summary>Landmark/road/light cue a player can navigate by
        /// without any marker (level_design: guidance without arrows).</summary>
        public string LandmarkHint;

        public JournalEntry(string stepId, string place, string person,
            string reason, string landmarkHint)
        {
            StepId = stepId;
            Place = place;
            Person = person;
            Reason = reason;
            LandmarkHint = landmarkHint;
        }

        /// <summary>Journal page lines, labelled so place/person/reason
        /// survive screen-reader and localisation passes as fields.</summary>
        public string[] FormatLines()
        {
            return new[]
            {
                "Place: " + Place,
                "Person: " + Person,
                "Why: " + Reason,
                "Look for: " + LandmarkHint,
            };
        }
    }

    public static class Chapter1Journal
    {
        public static readonly JournalEntry[] Entries =
        {
            new JournalEntry(
                "ch1_awakening",
                "The awakening crater, on the Western battlefield",
                "No one — the field is empty",
                "She woke among the graves with no name she trusts. "
                    + "First, a way out of the field.",
                "The stone road and its banners, beyond the crater rim"),
            new JournalEntry(
                "ch1_sanctuary_nia_maren",
                "The approach road, toward the first sanctuary",
                "Nia, and Maren Holt the travelling healer",
                "They found her on the road and did not leave her to "
                    + "the remnants. Walk with them.",
                "Sanctuary light and the banner road, past the graves"),
            new JournalEntry(
                "ch1_dawnbrand_unlock",
                "The shrine of the first sanctuary",
                "Nia and Maren, waiting by the shrine",
                "The shrine answers her white shards. Whatever "
                    + "Dawnbrand is, it wakes here, by resonance.",
                "The golden shrine on the sanctuary terrace"),
            new JournalEntry(
                "ch1_causeway",
                "The causeway beyond the sanctuary gate",
                "No one beyond the gate — the road is held",
                "The way onward is blocked by what the battlefield "
                    + "left standing. The road to Briarford runs through it.",
                "The causeway stones, and the clearing beyond them"),
            new JournalEntry(
                "ch1_remnant_boss",
                "The remnant clearing, at the causeway's end",
                "The corrupted battlefield remnant",
                "It wears the war like armour and will not let the "
                    + "road reopen. Break it.",
                "The banner-shrouded shape in the clearing"),
            new JournalEntry(
                Chapter1Content.MealStepId,
                "Briarford, at Sister Alba's table",
                "Sister Alba",
                "The road is open and Briarford is the first roof "
                    + "that offers food instead of questions. Eat.",
                "The ford, then Briarford's roofs south of the banner road"),
            new JournalEntry(
                Chapter1Content.CloseStepId,
                "Briarford, under Alba's roof",
                "Sister Alba, with Nia and Maren near",
                "Rest, and take the name Elyra into a quiet room "
                    + "before the West asks anything else of her.",
                "Alba's door, off the Briarford green"),
            new JournalEntry(
                Chapter1Content.CompleteStepId,
                "Briarford — and the open West beyond it",
                "Alba, Nia and Maren",
                "Chapter 1 closes here. The West is open to wander; "
                    + "the main road will wait until she takes it.",
                "Millow's lane, Veywatch's shoulder, the graves, "
                    + "and the closed Aldenmere road"),
        };

        public static JournalEntry EntryForStep(string stepId)
        {
            for (int i = 0; i < Entries.Length; i++)
                if (Entries[i].StepId == stepId) return Entries[i];
            return null;
        }

        /// <summary>
        /// Entries Elyra may read at a chain position: completed steps
        /// plus the current one, in authored order. Future entries are
        /// structurally unreachable, so the journal can never spoil a
        /// beat (bounded knowledge). Unknown step = empty.
        /// </summary>
        public static List<JournalEntry> EntriesUpTo(string currentStepId)
        {
            var visible = new List<JournalEntry>();
            for (int i = 0; i < Chapter1Content.Steps.Length; i++)
            {
                JournalEntry entry =
                    EntryForStep(Chapter1Content.Steps[i].Id);
                if (entry != null) visible.Add(entry);
                if (Chapter1Content.Steps[i].Id == currentStepId)
                    return visible;
            }
            return new List<JournalEntry>();
        }

        /// <summary>Catalog validation: exactly one complete entry per
        /// Chapter 1 step, in chain order, no pin-chase language
        /// (distances/coordinates) in player-facing fields.
        /// Empty list = valid.</summary>
        public static List<string> Validate()
        {
            var errors = new List<string>();
            if (Entries.Length != Chapter1Content.Steps.Length)
                errors.Add("journal has " + Entries.Length
                    + " entries for " + Chapter1Content.Steps.Length
                    + " chapter steps");
            int n = Entries.Length < Chapter1Content.Steps.Length
                ? Entries.Length : Chapter1Content.Steps.Length;
            for (int i = 0; i < n; i++)
            {
                JournalEntry e = Entries[i];
                string stepId = Chapter1Content.Steps[i].Id;
                if (e.StepId != stepId)
                    errors.Add("journal entry " + i + " is " + e.StepId
                        + ", chain step is " + stepId);
                if (string.IsNullOrEmpty(e.Place))
                    errors.Add(stepId + ": journal place is empty");
                if (string.IsNullOrEmpty(e.Person))
                    errors.Add(stepId + ": journal person is empty");
                if (string.IsNullOrEmpty(e.Reason))
                    errors.Add(stepId + ": journal reason is empty");
                if (string.IsNullOrEmpty(e.LandmarkHint))
                    errors.Add(stepId + ": journal landmark hint is empty");
                string all = (e.Place + " " + e.Person + " " + e.Reason
                    + " " + e.LandmarkHint).ToLowerInvariant();
                if (all.Contains("respawn") || all.Contains("metres")
                    || all.Contains("meters") || all.Contains("waypoint"))
                    errors.Add(stepId
                        + ": journal must not pin-chase or name respawn");
            }
            return errors;
        }
    }
}
