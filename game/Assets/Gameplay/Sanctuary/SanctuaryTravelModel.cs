// Fast-travel presentation model (OW-3, canon §30): turns
// SanctuaryService state into the rows the sanctuary menu draws and
// owns every player-facing refusal string, so the menu (PauseMenu)
// stays a dumb renderer and the whole matrix is headless-testable.
//
// Rules carried here (canon §30, Neonyne 2026-12-27): sanctuary to
// sanctuary only, free, discovered destinations only, never in
// combat or a boss room. SanctuaryService.TryFastTravel remains the
// authority — Attempt() delegates to it and a refusal there wins
// over anything a row predicted. Rows only predict, for honest
// disabled reasons before the tap; they never grant travel.
//
// Discovered-only is literal: an undiscovered sanctuary has no row
// at all (no greyed tease, no name leak), matching the discovered-
// only marker rule. The one generic hint allowed is the main-menu
// row saying another sanctuary must be discovered first.
//
// No story text: death return is gameplay-only canon, so strings
// here name rest/travel mechanics only, never respawn lore.
using System.Collections.Generic;
using Eclipsia.Core.Combat;

namespace Eclipsia.Gameplay.Sanctuary
{
    /// <summary>One authored sanctuary as the menu knows it. The
    /// integrator builds the catalogue from level POIs; ids must
    /// match registered SanctuaryDefs or the entry is skipped.</summary>
    public sealed class SanctuaryCatalogueEntry
    {
        public string Id;
        public string DisplayName;
        public string RegionLabel;

        public SanctuaryCatalogueEntry(string id, string displayName,
                                       string regionLabel)
        {
            Id = id;
            DisplayName = displayName;
            RegionLabel = regionLabel;
        }
    }

    /// <summary>Live facts the integrator refreshes per frame.
    /// CurrentSanctuaryId is "" when Elyra stands at no sanctuary.
    /// HoldRespawnDestinationId is the one destination whose arrival
    /// must not move the respawn point right now (QC-03 pre-boss
    /// hold), "" when no hold applies; HoldRespawnNote is shown on
    /// that row so the hold is never silent.</summary>
    public sealed class SanctuaryTravelContext
    {
        public string CurrentSanctuaryId = "";
        public bool InCombat;
        public bool InBossRoom;
        public string HoldRespawnDestinationId = "";
        public string HoldRespawnNote = "";
    }

    public sealed class SanctuaryTravelRow
    {
        public SanctuaryCatalogueEntry Entry;
        public bool IsCurrent;
        public bool CanTravel;
        /// <summary>"You are here", "Free travel", the hold note, or
        /// the refusal reason this row cannot be used.</summary>
        public string StatusText;
    }

    public static class SanctuaryTravelModel
    {
        /// <summary>Discovered sanctuaries in catalogue order.
        /// Undiscovered, unregistered and duplicate entries are
        /// absent, never shown disabled.</summary>
        public static List<SanctuaryTravelRow> BuildRows(
            SanctuaryService service,
            IList<SanctuaryCatalogueEntry> catalogue,
            SanctuaryTravelContext context)
        {
            var rows = new List<SanctuaryTravelRow>();
            if (service == null || catalogue == null) return rows;
            if (context == null) context = new SanctuaryTravelContext();
            var seen = new HashSet<string>();
            for (int i = 0; i < catalogue.Count; i++)
            {
                SanctuaryCatalogueEntry entry = catalogue[i];
                if (entry == null || string.IsNullOrEmpty(entry.Id))
                    continue;
                if (!seen.Add(entry.Id)) continue;
                SanctuaryDef def;
                if (!service.TryGet(entry.Id, out def)) continue;
                if (!service.IsDiscovered(entry.Id)) continue;

                var row = new SanctuaryTravelRow
                {
                    Entry = entry,
                    IsCurrent = entry.Id == context.CurrentSanctuaryId,
                };
                if (row.IsCurrent)
                {
                    row.StatusText = "You are here";
                }
                else if (string.IsNullOrEmpty(context.CurrentSanctuaryId))
                {
                    row.StatusText = RefusalText(
                        FastTravelRefusal.NotAtSanctuary, context);
                }
                else if (context.InBossRoom)
                {
                    row.StatusText = RefusalText(
                        FastTravelRefusal.InCombat, context);
                }
                else if (context.InCombat)
                {
                    row.StatusText = RefusalText(
                        FastTravelRefusal.InCombat, context);
                }
                else if (!def.FastTravelEnabled)
                {
                    row.StatusText = RefusalText(
                        FastTravelRefusal.TravelDisabledHere, context);
                }
                else
                {
                    row.CanTravel = true;
                    row.StatusText =
                        entry.Id == context.HoldRespawnDestinationId
                        && !string.IsNullOrEmpty(context.HoldRespawnNote)
                            ? context.HoldRespawnNote
                            : "Free travel";
                }
                rows.Add(row);
            }
            return rows;
        }

        /// <summary>The sanctuary-menu main row: enabled only when a
        /// discovered destination other than the current sanctuary
        /// exists. Every other state names its reason instead of
        /// showing a dead button.</summary>
        public static bool MainRow(
            SanctuaryService service,
            IList<SanctuaryCatalogueEntry> catalogue,
            SanctuaryTravelContext context,
            out string label)
        {
            if (context == null) context = new SanctuaryTravelContext();
            if (string.IsNullOrEmpty(context.CurrentSanctuaryId))
            {
                label = "Fast travel — stand at a sanctuary";
                return false;
            }
            List<SanctuaryTravelRow> rows =
                BuildRows(service, catalogue, context);
            for (int i = 0; i < rows.Count; i++)
                if (!rows[i].IsCurrent)
                {
                    label = "Fast travel — free, sanctuary to sanctuary";
                    return true;
                }
            label = "Fast travel — discover another sanctuary first";
            return false;
        }

        /// <summary>Commit one travel through the service authority.
        /// Boss-room presence folds into the service combat gate
        /// (§30: never in combat/dungeon boss rooms); the QC-03 hold
        /// destination travels with moveRespawn off. The caller
        /// prepares streaming first and hard-cuts on Success.</summary>
        public static FastTravelResult Attempt(
            SanctuaryService service, string toSanctuaryId,
            SanctuaryTravelContext context, HealthState health)
        {
            if (context == null) context = new SanctuaryTravelContext();
            bool moveRespawn =
                toSanctuaryId != context.HoldRespawnDestinationId;
            return service.TryFastTravel(
                context.CurrentSanctuaryId, toSanctuaryId,
                context.InCombat || context.InBossRoom, health,
                moveRespawn);
        }

        /// <summary>Player-facing refusal line. Every refusal has
        /// one; None is empty. InCombat reads as the boss-room line
        /// when that is the real reason.</summary>
        public static string RefusalText(FastTravelRefusal refusal,
                                         SanctuaryTravelContext context)
        {
            switch (refusal)
            {
                case FastTravelRefusal.None:
                    return "";
                case FastTravelRefusal.NotAtSanctuary:
                    return "Fast travel starts at a sanctuary.";
                case FastTravelRefusal.InCombat:
                    return context != null && context.InBossRoom
                        ? "No fast travel from a boss arena."
                        : "No fast travel in combat.";
                case FastTravelRefusal.SameSanctuary:
                    return "You are already here.";
                case FastTravelRefusal.NotDiscovered:
                    return "That sanctuary has not been discovered.";
                case FastTravelRefusal.TravelDisabledHere:
                    return "That shrine does not answer yet.";
                case FastTravelRefusal.UnknownSanctuary:
                default:
                    return "That sanctuary is not on the network.";
            }
        }
    }
}
