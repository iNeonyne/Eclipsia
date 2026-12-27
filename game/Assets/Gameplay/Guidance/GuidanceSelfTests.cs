// Framework-free self-tests for OW-2 guidance (canon §30.4).
// Call RunAll() from an EditMode test or headless harness; empty = pass.
// Integrator: register beside Chapter1SelfTests in
// Tests/EditMode/SelfTestWrappers.cs + Tools/run_self_tests.sh
// (outside this ticket's file ownership, so not edited here).
using System;
using System.Collections.Generic;
using Eclipsia.Core;
using Eclipsia.Data;
using Eclipsia.Gameplay.Content;

namespace Eclipsia.Gameplay.Guidance
{
    public static class GuidanceSelfTests
    {
        public static List<string> RunAll()
        {
            var failures = new List<string>();
            JournalCatalogComplete(failures);
            JournalNeverLeaksFuture(failures);
            MarkerToggleDefaultsOff(failures);
            SettingsRoundTrip(failures);
            MarkersDiscoveredOnly(failures);
            DiscoveryRadiiAndPersistence(failures);
            FragmentShapeNotIcons(failures);
            CompassRules(failures);
            CompassMath(failures);
            ServiceFacade(failures);
            return failures;
        }

        private static void JournalCatalogComplete(List<string> f)
        {
            List<string> errors = Chapter1Journal.Validate();
            for (int i = 0; i < errors.Count; i++)
                f.Add("journal validation: " + errors[i]);
            Check(f, "one journal entry per chapter step",
                Chapter1Journal.Entries.Length
                    == Chapter1Content.Steps.Length);
            for (int i = 0; i < Chapter1Journal.Entries.Length; i++)
            {
                JournalEntry e = Chapter1Journal.Entries[i];
                Check(f, e.StepId + " has place+person+reason+landmark",
                    e.Place.Length > 0 && e.Person.Length > 0
                    && e.Reason.Length > 0 && e.LandmarkHint.Length > 0);
                string[] lines = e.FormatLines();
                Check(f, e.StepId + " formats 4 labelled lines",
                    lines.Length == 4
                    && lines[0].StartsWith("Place: ")
                    && lines[1].StartsWith("Person: ")
                    && lines[2].StartsWith("Why: "));
            }
            // Canon spot-checks: Dawnbrand by resonance, Alba at the
            // meal, no creator/entity reveal anywhere in Ch.1 journal.
            JournalEntry dawn =
                Chapter1Journal.EntryForStep("ch1_dawnbrand_unlock");
            Check(f, "Dawnbrand journal says resonance",
                dawn != null && dawn.Reason.Contains("resonance"));
            JournalEntry meal =
                Chapter1Journal.EntryForStep(Chapter1Content.MealStepId);
            Check(f, "meal journal names Alba + Briarford",
                meal != null && meal.Person.Contains("Alba")
                && meal.Place.Contains("Briarford"));
            for (int i = 0; i < Chapter1Journal.Entries.Length; i++)
            {
                string all = (Chapter1Journal.Entries[i].Place + " "
                    + Chapter1Journal.Entries[i].Person + " "
                    + Chapter1Journal.Entries[i].Reason)
                    .ToLowerInvariant();
                Check(f, Chapter1Journal.Entries[i].StepId
                    + " no early reveal",
                    !all.Contains("aevon") && !all.Contains("created her")
                    && !all.Contains("outside entity"));
            }
            Check(f, "unknown step has no journal entry",
                Chapter1Journal.EntryForStep("ch9_nope") == null);
        }

        private static void JournalNeverLeaksFuture(List<string> f)
        {
            List<JournalEntry> atStart =
                Chapter1Journal.EntriesUpTo("ch1_awakening");
            Check(f, "at awakening only the awakening entry is readable",
                atStart.Count == 1
                && atStart[0].StepId == "ch1_awakening");
            List<JournalEntry> atBoss =
                Chapter1Journal.EntriesUpTo("ch1_remnant_boss");
            Check(f, "at boss, meal/close entries still hidden",
                atBoss.Count == 5
                && atBoss[atBoss.Count - 1].StepId == "ch1_remnant_boss");
            List<JournalEntry> atEnd = Chapter1Journal.EntriesUpTo(
                Chapter1Content.CompleteStepId);
            Check(f, "at complete, whole chapter journal readable",
                atEnd.Count == Chapter1Content.Steps.Length);
            Check(f, "unknown step exposes no journal",
                Chapter1Journal.EntriesUpTo("nope").Count == 0);
        }

        private static void MarkerToggleDefaultsOff(List<string> f)
        {
            var settings = new GuidanceSettings();
            Check(f, "marker/compass defaults OFF",
                !settings.MainQuestMarkerCompassEnabled);
            Check(f, "optional markers discovered-only invariant",
                settings.OptionalMarkersDiscoveredOnly);
            settings.ToggleMainQuestMarkerCompass();
            Check(f, "toggle turns marker/compass on",
                settings.MainQuestMarkerCompassEnabled);
            settings.ToggleMainQuestMarkerCompass();
            Check(f, "toggle turns marker/compass back off",
                !settings.MainQuestMarkerCompassEnabled);
            var service = new GuidanceService(WestMapLevel.Build());
            Check(f, "fresh service defaults marker/compass OFF",
                !service.Settings.MainQuestMarkerCompassEnabled);
        }

        private static void SettingsRoundTrip(List<string> f)
        {
            var on = new GuidanceSettings
                { MainQuestMarkerCompassEnabled = true };
            Check(f, "settings round-trip ON",
                GuidanceSettings.Deserialize(on.Serialize())
                    .MainQuestMarkerCompassEnabled);
            var off = new GuidanceSettings();
            Check(f, "settings round-trip OFF",
                !GuidanceSettings.Deserialize(off.Serialize())
                    .MainQuestMarkerCompassEnabled);
            Check(f, "corrupt settings fall back to OFF",
                !GuidanceSettings.Deserialize("garbage;;=1")
                    .MainQuestMarkerCompassEnabled
                && !GuidanceSettings.Deserialize(null)
                    .MainQuestMarkerCompassEnabled
                && !GuidanceSettings.Deserialize("")
                    .MainQuestMarkerCompassEnabled);
        }

        private static void MarkersDiscoveredOnly(List<string> f)
        {
            LevelDef west = WestMapLevel.Build();
            var discovery = new PoiDiscovery(west);
            Check(f, "west POIs registered", discovery.TotalCount > 0);
            Check(f, "no markers before any discovery",
                discovery.VisibleMarkers().Count == 0);
            Check(f, "unknown POI cannot be discovered",
                !discovery.Discover("poi_nope")
                && discovery.VisibleMarkers().Count == 0);
            Check(f, "discover Briarford",
                discovery.Discover("briarford"));
            Check(f, "re-discover is not new",
                !discovery.Discover("briarford"));
            List<PoiMarker> markers = discovery.VisibleMarkers();
            Check(f, "exactly the discovered marker is visible",
                markers.Count == 1 && markers[0].PoiId == "briarford"
                && markers[0].Name == "Briarford");
            Check(f, "undiscovered secret stays unmarked",
                !discovery.IsDiscovered("graves_secret")
                && !HasMarker(markers, "graves_secret"));
            // Even the main-quest place gets no free pin: discovery
            // is the only marker source.
            Check(f, "main-quest sanctuary unmarked until discovered",
                !HasMarker(markers, "sanctuary_awakening"));
        }

        private static bool HasMarker(List<PoiMarker> markers, string id)
        {
            for (int i = 0; i < markers.Count; i++)
                if (markers[i].PoiId == id) return true;
            return false;
        }

        private static void DiscoveryRadiiAndPersistence(List<string> f)
        {
            Check(f, "settlements discover from farther than secrets",
                PoiDiscovery.DiscoveryRadiusFor("village")
                    > PoiDiscovery.DiscoveryRadiusFor("secret")
                && PoiDiscovery.DiscoveryRadiusFor("sanctuary")
                    > PoiDiscovery.DiscoveryRadiusFor("road"));
            LevelDef west = WestMapLevel.Build();
            var discovery = new PoiDiscovery(west);
            // Standing on Briarford's POI discovers it, not Millow.
            List<PoiDef> found =
                discovery.DiscoverNear(new Vec2(42f, -30f));
            Check(f, "proximity discovers Briarford only nearby",
                discovery.IsDiscovered("briarford")
                && !discovery.IsDiscovered("millow")
                && found.Count >= 1);
            Check(f, "second sweep finds nothing new at same spot",
                discovery.DiscoverNear(new Vec2(42f, -30f)).Count == 0);
            // Far corner of the wilds discovers nothing.
            var fresh = new PoiDiscovery(west);
            Check(f, "empty wilds discover nothing",
                fresh.DiscoverNear(new Vec2(-70f, 60f)).Count == 0
                && fresh.VisibleMarkers().Count == 0);
            // Persistence: export/restore by stable ID, unknowns dropped.
            List<string> ids = discovery.ExportDiscoveredIds();
            var restored = new PoiDiscovery(west);
            int accepted = restored.RestoreDiscoveredIds(
                new List<string>(ids) { "poi_nope" });
            Check(f, "discovery restore accepts known, drops unknown",
                accepted == ids.Count
                && restored.DiscoveredCount == discovery.DiscoveredCount
                && restored.IsDiscovered("briarford"));
            Check(f, "null restore is safe",
                new PoiDiscovery(west).RestoreDiscoveredIds(null) == 0);
        }

        private static void FragmentShapeNotIcons(List<string> f)
        {
            List<string> errors = Chapter1MapFragments.Validate();
            for (int i = 0; i < errors.Count; i++)
                f.Add("fragment validation: " + errors[i]);
            var held = new MapFragmentCollection();
            Check(f, "nothing revealed without fragments",
                !held.IsRevealed(new Vec2(2f, -3f))
                && held.HeldFragments().Count == 0);
            Check(f, "unknown fragment cannot be granted",
                !held.Grant("frag_nope") && held.HeldCount == 0);
            Check(f, "grant battlefield fragment",
                held.Grant("frag_west_battlefield"));
            Check(f, "re-grant is not new",
                !held.Grant("frag_west_battlefield"));
            Check(f, "crater shape revealed by fragment",
                held.IsRevealed(new Vec2(2f, -3f)));
            Check(f, "Briarford shape not revealed by battlefield fragment",
                !held.IsRevealed(new Vec2(42f, -30f)));
            // Shape-not-icons: revealing the graves area must not
            // mark the graves secret (or anything) on the map.
            var service = new GuidanceService(WestMapLevel.Build());
            service.Fragments.Grant("frag_west_millow_graves");
            Check(f, "graves shape revealed",
                service.Fragments.IsRevealed(new Vec2(6f, -38f)));
            Check(f, "revealed shape grants zero POI markers",
                service.VisibleMarkers().Count == 0
                && !service.Discovery.IsDiscovered("graves_secret"));
            // Point-in-polygon edges: boundary revealed, degenerate safe.
            MapFragmentDef frag =
                Chapter1MapFragments.Find("frag_west_battlefield");
            Check(f, "fragment boundary counts as revealed",
                frag.Contains(new Vec2(-14f, -14f)));
            Check(f, "degenerate polygon reveals nothing",
                !MapFragmentMath.PointInPolygon(
                    Vec2.Zero, new[] { Vec2.Zero, Vec2.Zero })
                && !MapFragmentMath.PointInPolygon(Vec2.Zero, null));
            // Persistence round-trip.
            var restored = new MapFragmentCollection();
            int accepted = restored.RestoreHeldIds(
                new List<string>(held.ExportHeldIds()) { "frag_nope" });
            Check(f, "fragment restore accepts known, drops unknown",
                accepted == 1 && restored.Has("frag_west_battlefield")
                && restored.IsRevealed(new Vec2(2f, -3f)));
        }

        private static void CompassRules(List<string> f)
        {
            LevelDef west = WestMapLevel.Build();
            var off = new GuidanceSettings();
            var on = new GuidanceSettings
                { MainQuestMarkerCompassEnabled = true };
            Vec2 far = new Vec2(-60f, -50f);
            CompassSnapshot snap = MainQuestCompass.Snapshot(
                off, west, "ch1_sanctuary_nia_maren", far, 0f);
            Check(f, "compass invisible by default (toggle OFF)",
                !snap.Visible);
            snap = MainQuestCompass.Snapshot(
                on, west, "ch1_sanctuary_nia_maren", far, 0f);
            Check(f, "compass visible when player opts in",
                snap.Visible && !snap.Arrived
                && snap.Cardinal.Length > 0);
            // Arrival hides the tick even with the toggle on.
            Vec2 target;
            Check(f, "sanctuary step has an authored target",
                MainQuestCompass.TryTargetForStep(
                    west, "ch1_sanctuary_nia_maren", out target));
            snap = MainQuestCompass.Snapshot(
                on, west, "ch1_sanctuary_nia_maren", target, 0f);
            Check(f, "compass hides on arrival",
                !snap.Visible && snap.Arrived);
            // Terminal + unknown steps never get a pin.
            Check(f, "chapter-complete step has no compass target",
                !MainQuestCompass.TryTargetForStep(
                    west, Chapter1Content.CompleteStepId, out target)
                && !MainQuestCompass.Snapshot(on, west,
                    Chapter1Content.CompleteStepId, far, 0f).Visible);
            Check(f, "unknown step has no compass target",
                !MainQuestCompass.TryTargetForStep(
                    west, "ch9_nope", out target));
            Check(f, "null settings/level are safe and invisible",
                !MainQuestCompass.Snapshot(
                    null, west, "ch1_awakening", far, 0f).Visible
                && !MainQuestCompass.Snapshot(
                    on, null, "ch1_awakening", far, 0f).Visible);
            // Every non-terminal Ch.1 step resolves a target in the
            // live West level (anchor prop or zone centre).
            for (int i = 0; i < Chapter1Content.Steps.Length - 1; i++)
            {
                string id = Chapter1Content.Steps[i].Id;
                Check(f, id + " compass target resolves in West",
                    MainQuestCompass.TryTargetForStep(west, id, out target));
            }
        }

        private static void CompassMath(List<string> f)
        {
            Check(f, "bearing north", Near(
                MainQuestCompass.BearingDeg(
                    Vec2.Zero, new Vec2(0f, 10f)), 0f));
            Check(f, "bearing east", Near(
                MainQuestCompass.BearingDeg(
                    Vec2.Zero, new Vec2(10f, 0f)), 90f));
            Check(f, "bearing south", Near(
                MainQuestCompass.BearingDeg(
                    Vec2.Zero, new Vec2(0f, -10f)), 180f));
            Check(f, "bearing west", Near(
                MainQuestCompass.BearingDeg(
                    Vec2.Zero, new Vec2(-10f, 0f)), 270f));
            Check(f, "cardinals",
                MainQuestCompass.CardinalFor(0f) == "N"
                && MainQuestCompass.CardinalFor(44f) == "NE"
                && MainQuestCompass.CardinalFor(90f) == "E"
                && MainQuestCompass.CardinalFor(359f) == "N");
            Check(f, "relative bearing wraps",
                Near(MainQuestCompass.RelativeBearing(350f, 10f), 20f)
                && Near(MainQuestCompass.RelativeBearing(10f, 350f), -20f)
                && Near(MainQuestCompass.RelativeBearing(0f, 180f), 180f));
            Check(f, "strip offset centre/edges/pinned",
                Near(MainQuestCompass.StripOffsetFraction(0f), 0f)
                && Near(MainQuestCompass.StripOffsetFraction(90f), 1f)
                && Near(MainQuestCompass.StripOffsetFraction(-90f), -1f)
                && Near(MainQuestCompass.StripOffsetFraction(179f), 1f)
                && Near(MainQuestCompass.StripOffsetFraction(-179f), -1f));
            float frac;
            Check(f, "cardinal ahead drawn at centre",
                MainQuestCompass.TryCardinalStripOffset(0f, 0f, out frac)
                && Near(frac, 0f));
            Check(f, "cardinal behind not drawn",
                !MainQuestCompass.TryCardinalStripOffset(
                    0f, 180f, out frac));
            Check(f, "east cardinal at right edge facing north",
                MainQuestCompass.TryCardinalStripOffset(0f, 90f, out frac)
                && Near(frac, 1f));
        }

        private static void ServiceFacade(List<string> f)
        {
            var service = new GuidanceService(WestMapLevel.Build());
            GuidanceHudSnapshot snap =
                service.HudSnapshot(new Vec2(-60f, -50f), 0f);
            Check(f, "unsynced service: no journal, no compass",
                snap.JournalPlace == "" && !snap.Compass.Visible
                && service.JournalEntries().Count == 0);
            service.SyncStep("ch1_sanctuary_nia_maren");
            snap = service.HudSnapshot(new Vec2(-60f, -50f), 0f);
            Check(f, "synced journal place+person+reason in snapshot",
                snap.JournalPlace.Length > 0
                && snap.JournalPerson.Contains("Nia")
                && snap.JournalReason.Length > 0
                && snap.JournalLandmarkHint.Length > 0);
            Check(f, "compass still off until player opts in",
                !snap.Compass.Visible);
            service.Settings.ToggleMainQuestMarkerCompass();
            snap = service.HudSnapshot(new Vec2(-60f, -50f), 0f);
            Check(f, "compass on after opt-in",
                snap.Compass.Visible);
            // Discovery through the facade + persistence exports.
            List<PoiDef> found =
                service.OnPlayerMoved(new Vec2(42f, -30f));
            Check(f, "facade discovery sweep finds Briarford",
                found.Count >= 1
                && service.VisibleMarkers().Count >= 1);
            string settings = service.ExportSettings();
            var restored = new GuidanceService(WestMapLevel.Build());
            restored.RestoreSettings(settings);
            restored.RestoreDiscoveredPoiIds(
                service.ExportDiscoveredPoiIds());
            service.Fragments.Grant("frag_west_banner_briarford");
            restored.RestoreHeldFragmentIds(
                service.ExportHeldFragmentIds());
            Check(f, "facade persistence round-trip",
                restored.Settings.MainQuestMarkerCompassEnabled
                && restored.Discovery.IsDiscovered("briarford")
                && restored.Fragments.Has("frag_west_banner_briarford"));
        }

        private static bool Near(float a, float b)
        {
            return Math.Abs(a - b) < 0.01f;
        }

        private static void Check(List<string> f, string name, bool ok)
        {
            if (!ok) f.Add(name);
        }
    }
}
