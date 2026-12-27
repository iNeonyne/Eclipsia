// OW-2 guidance facade (canon §30.4). Pure C#; candidate only.
//
// One object the integrator owns beside Chapter1Slice:
//   var guidance = new GuidanceService(WestMapLevel.Build());
//   // on step change: guidance.SyncStep(slice.CurrentStepId);
//   // on movement tick / zone entry:
//   //   guidance.OnPlayerMoved(elyraPos);   // POI discovery sweep
//   // HUD push: var snap = guidance.HudSnapshot(elyraPos, headingDeg);
//   //   hudState.GuidanceCompassVisible = snap.Compass.Visible; ...
//   // journal page: guidance.JournalLines();
//   // map screen: guidance.VisibleMarkers() + guidance.HeldFragments()
//   // settings toggle: guidance.Settings.ToggleMainQuestMarkerCompass()
// Persistence is export/restore of stable IDs + the settings
// string; the save format itself stays with the integrator.
using System.Collections.Generic;
using Eclipsia.Core;
using Eclipsia.Data;

namespace Eclipsia.Gameplay.Guidance
{
    /// <summary>Everything the HUD hook needs in one push. Journal
    /// fields are for the journal page/objective tooltip; the HUD
    /// strip itself draws only the compass fields, and only when
    /// Compass.Visible (toggle on, target exists, not arrived).</summary>
    public struct GuidanceHudSnapshot
    {
        public CompassSnapshot Compass;
        public string JournalPlace;
        public string JournalPerson;
        public string JournalReason;
        public string JournalLandmarkHint;
    }

    public sealed class GuidanceService
    {
        private readonly LevelDef _level;
        private string _stepId = "";

        public GuidanceSettings Settings { get; private set; }
        public PoiDiscovery Discovery { get; private set; }
        public MapFragmentCollection Fragments { get; private set; }

        public GuidanceService(LevelDef level)
        {
            _level = level;
            Settings = new GuidanceSettings(); // marker/compass OFF
            Discovery = new PoiDiscovery(level);
            Fragments = new MapFragmentCollection();
        }

        /// <summary>Current main-quest step the journal/compass
        /// describe ("" before first sync).</summary>
        public string CurrentStepId { get { return _stepId; } }

        /// <summary>Follow the ordered main-quest chain. Guidance
        /// never advances the chain itself (canon §30.2: beats fire
        /// in authored order, exploration cannot skip them).</summary>
        public void SyncStep(string stepId)
        {
            _stepId = stepId ?? "";
        }

        /// <summary>Current journal entry, or null before sync /
        /// for an unknown step (never a future entry).</summary>
        public JournalEntry CurrentJournalEntry
        {
            get { return Chapter1Journal.EntryForStep(_stepId); }
        }

        /// <summary>Journal page: completed + current entries,
        /// oldest first. Empty before sync.</summary>
        public List<JournalEntry> JournalEntries()
        {
            return Chapter1Journal.EntriesUpTo(_stepId);
        }

        /// <summary>Proximity POI discovery sweep; returns newly
        /// discovered POIs for the toast. Throttle at the call site
        /// (zone entry / movement ticks), never per frame.</summary>
        public List<PoiDef> OnPlayerMoved(Vec2 playerPosition)
        {
            return Discovery.DiscoverNear(playerPosition);
        }

        /// <summary>Map-screen markers: discovered POIs only.</summary>
        public List<PoiMarker> VisibleMarkers()
        {
            return Discovery.VisibleMarkers();
        }

        /// <summary>Map-screen terrain shapes: held fragments only.
        /// Shape reveal never adds markers (see MapFragments).</summary>
        public List<MapFragmentDef> HeldFragments()
        {
            return Fragments.HeldFragments();
        }

        public GuidanceHudSnapshot HudSnapshot(
            Vec2 playerPosition, float headingDeg)
        {
            JournalEntry entry = CurrentJournalEntry;
            return new GuidanceHudSnapshot
            {
                Compass = MainQuestCompass.Snapshot(
                    Settings, _level, _stepId,
                    playerPosition, headingDeg),
                JournalPlace = entry != null ? entry.Place : "",
                JournalPerson = entry != null ? entry.Person : "",
                JournalReason = entry != null ? entry.Reason : "",
                JournalLandmarkHint =
                    entry != null ? entry.LandmarkHint : "",
            };
        }

        // ---- persistence (stable IDs + settings string) ----

        public string ExportSettings()
        {
            return Settings.Serialize();
        }

        public void RestoreSettings(string text)
        {
            Settings = GuidanceSettings.Deserialize(text);
        }

        public List<string> ExportDiscoveredPoiIds()
        {
            return Discovery.ExportDiscoveredIds();
        }

        public int RestoreDiscoveredPoiIds(IEnumerable<string> ids)
        {
            return Discovery.RestoreDiscoveredIds(ids);
        }

        public List<string> ExportHeldFragmentIds()
        {
            return Fragments.ExportHeldIds();
        }

        public int RestoreHeldFragmentIds(IEnumerable<string> ids)
        {
            return Fragments.RestoreHeldIds(ids);
        }
    }
}
