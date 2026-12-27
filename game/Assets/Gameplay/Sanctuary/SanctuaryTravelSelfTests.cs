// Framework-free self-tests for the fast-travel presentation model
// (OW-3). Run via SanctuarySelfTests.RunAll so every existing
// harness (EditMode wrapper, Tools/run_self_tests.sh) covers them.
// Covers the refusal matrix end to end: discovered-only rows,
// current/combat/boss-room/not-at-sanctuary/disabled row states,
// attempt refusals mutating nothing, free success, and the QC-03
// pre-boss respawn hold surviving a travel + death.
using System.Collections.Generic;
using Eclipsia.Core;
using Eclipsia.Core.Combat;

namespace Eclipsia.Gameplay.Sanctuary
{
    public static class SanctuaryTravelSelfTests
    {
        private const string First = "sanctuary";
        private const string Banner = "sanctuary_banner_road";
        private const string Sealed = "sealed_shrine";
        private const string HoldNote =
            "Free travel — rest point held at First Sanctuary";

        public static List<string> RunAll()
        {
            var failures = new List<string>();
            RowsAreDiscoveredOnly(failures);
            RowStatesNameTheirReason(failures);
            MainRowStates(failures);
            AttemptRefusalMatrix(failures);
            AttemptSuccessIsFreeAndRestful(failures);
            HeldTravelPreservesDeathReturn(failures);
            RefusalTexts(failures);
            return failures;
        }

        private static SanctuaryService Network()
        {
            var service = new SanctuaryService();
            service.Register(new SanctuaryDef(
                First, "west", new Vec2(16f, 11f)));
            service.Register(new SanctuaryDef(
                Banner, "west", new Vec2(38.15f, -6.2f)));
            service.Register(new SanctuaryDef(
                Sealed, "west", new Vec2(60f, 8f))
            {
                FastTravelEnabled = false,
            });
            return service;
        }

        private static List<SanctuaryCatalogueEntry> Catalogue()
        {
            return new List<SanctuaryCatalogueEntry>
            {
                new SanctuaryCatalogueEntry(
                    First, "First Sanctuary", "West"),
                new SanctuaryCatalogueEntry(
                    Banner, "Banner Road Shrine", "West"),
                new SanctuaryCatalogueEntry(
                    Sealed, "Sealed Shrine", "West"),
                // Future/removed content + a duplicate: both skipped.
                new SanctuaryCatalogueEntry(
                    "future_shrine", "Future Shrine", "West"),
                new SanctuaryCatalogueEntry(
                    Banner, "Banner Road Shrine", "West"),
            };
        }

        private static SanctuaryTravelContext At(string id)
        {
            return new SanctuaryTravelContext
            {
                CurrentSanctuaryId = id,
            };
        }

        private static SanctuaryTravelRow Row(
            List<SanctuaryTravelRow> rows, string id)
        {
            for (int i = 0; i < rows.Count; i++)
                if (rows[i].Entry.Id == id) return rows[i];
            return null;
        }

        private static void RowsAreDiscoveredOnly(List<string> f)
        {
            SanctuaryService s = Network();
            var health = new HealthState(1000);
            s.Rest(First, health);
            List<SanctuaryTravelRow> rows = SanctuaryTravelModel
                .BuildRows(s, Catalogue(), At(First));
            Check(f, "only discovered row shown", rows.Count == 1
                && rows[0].Entry.Id == First);
            Check(f, "undiscovered banner has no row",
                Row(rows, Banner) == null);
            Check(f, "current row marked, cannot travel",
                rows[0].IsCurrent && !rows[0].CanTravel
                && rows[0].StatusText == "You are here");

            s.Discover(Banner);
            rows = SanctuaryTravelModel.BuildRows(
                s, Catalogue(), At(First));
            Check(f, "discovered banner appears once", rows.Count == 2
                && Row(rows, Banner) != null);
            SanctuaryTravelRow banner = Row(rows, Banner);
            Check(f, "banner row free travel", banner.CanTravel
                && banner.StatusText == "Free travel");
            Check(f, "sealed undiscovered still absent",
                Row(rows, Sealed) == null);
            Check(f, "unregistered catalogue entry absent",
                Row(rows, "future_shrine") == null);
        }

        private static void RowStatesNameTheirReason(List<string> f)
        {
            SanctuaryService s = Network();
            var health = new HealthState(1000);
            s.Rest(First, health);
            s.Discover(Banner);
            s.Discover(Sealed);

            List<SanctuaryTravelRow> rows = SanctuaryTravelModel
                .BuildRows(s, Catalogue(), At(First));
            SanctuaryTravelRow sealedRow = Row(rows, Sealed);
            Check(f, "travel-disabled row named", sealedRow != null
                && !sealedRow.CanTravel
                && sealedRow.StatusText
                    == "That shrine does not answer yet.");

            SanctuaryTravelContext combat = At(First);
            combat.InCombat = true;
            rows = SanctuaryTravelModel.BuildRows(
                s, Catalogue(), combat);
            Check(f, "combat disables travel rows",
                !Row(rows, Banner).CanTravel
                && Row(rows, Banner).StatusText
                    == "No fast travel in combat.");
            Check(f, "combat keeps current row honest",
                Row(rows, First).StatusText == "You are here");

            SanctuaryTravelContext boss = At(First);
            boss.InBossRoom = true;
            rows = SanctuaryTravelModel.BuildRows(s, Catalogue(), boss);
            Check(f, "boss room disables with its own reason",
                !Row(rows, Banner).CanTravel
                && Row(rows, Banner).StatusText
                    == "No fast travel from a boss arena.");

            rows = SanctuaryTravelModel.BuildRows(
                s, Catalogue(), At(""));
            Check(f, "not at sanctuary disables every row",
                rows.Count == 3
                && !Row(rows, Banner).CanTravel
                && Row(rows, Banner).StatusText
                    == "Fast travel starts at a sanctuary.");

            SanctuaryTravelContext held = At(First);
            held.HoldRespawnDestinationId = Banner;
            held.HoldRespawnNote = HoldNote;
            rows = SanctuaryTravelModel.BuildRows(
                s, Catalogue(), held);
            Check(f, "held destination still travelable, note shown",
                Row(rows, Banner).CanTravel
                && Row(rows, Banner).StatusText == HoldNote);
        }

        private static void MainRowStates(List<string> f)
        {
            SanctuaryService s = Network();
            var health = new HealthState(1000);
            string label;
            Check(f, "main row away from sanctuary",
                !SanctuaryTravelModel.MainRow(
                    s, Catalogue(), At(""), out label)
                && label == "Fast travel — stand at a sanctuary");
            s.Rest(First, health);
            Check(f, "main row with nowhere discovered",
                !SanctuaryTravelModel.MainRow(
                    s, Catalogue(), At(First), out label)
                && label
                    == "Fast travel — discover another sanctuary first");
            s.Discover(Banner);
            Check(f, "main row ready and free",
                SanctuaryTravelModel.MainRow(
                    s, Catalogue(), At(First), out label)
                && label
                    == "Fast travel — free, sanctuary to sanctuary");
        }

        private static void AttemptRefusalMatrix(List<string> f)
        {
            SanctuaryService s = Network();
            var health = new HealthState(1000);
            s.Rest(First, health);
            health.ApplyDamage(400); // 600 HP: refusals must not heal

            Check(f, "attempt undiscovered refused",
                Attempt(s, Banner, At(First), health).Refusal
                    == FastTravelRefusal.NotDiscovered);
            Check(f, "attempt unknown refused",
                Attempt(s, "nowhere", At(First), health).Refusal
                    == FastTravelRefusal.UnknownSanctuary);
            Check(f, "attempt same refused",
                Attempt(s, First, At(First), health).Refusal
                    == FastTravelRefusal.SameSanctuary);
            Check(f, "attempt from field refused",
                Attempt(s, First, At(""), health).Refusal
                    == FastTravelRefusal.NotAtSanctuary);

            s.Discover(Banner);
            s.Discover(Sealed);
            SanctuaryTravelContext combat = At(First);
            combat.InCombat = true;
            Check(f, "attempt in combat refused",
                Attempt(s, Banner, combat, health).Refusal
                    == FastTravelRefusal.InCombat);
            SanctuaryTravelContext boss = At(First);
            boss.InBossRoom = true;
            FastTravelResult bossResult =
                Attempt(s, Banner, boss, health);
            Check(f, "attempt in boss room refused as combat gate",
                bossResult.Refusal == FastTravelRefusal.InCombat
                && SanctuaryTravelModel.RefusalText(
                        bossResult.Refusal, boss)
                    == "No fast travel from a boss arena.");
            Check(f, "attempt sealed refused",
                Attempt(s, Sealed, At(First), health).Refusal
                    == FastTravelRefusal.TravelDisabledHere);

            Check(f, "refusals heal nothing", health.CurrentHp == 600);
            Check(f, "refusals move no respawn",
                s.LastSanctuaryId == First);
            Check(f, "refusals discover nothing new",
                s.DiscoveredCount == 3);
        }

        private static void AttemptSuccessIsFreeAndRestful(
            List<string> f)
        {
            SanctuaryService s = Network();
            var health = new HealthState(1000);
            s.Rest(First, health);
            s.Discover(Banner);
            health.ApplyDamage(400);
            FastTravelResult ok =
                Attempt(s, Banner, At(First), health);
            Check(f, "travel succeeds", ok.Success
                && ok.Destination != null
                && ok.Destination.Id == Banner);
            Check(f, "arrival heals (rest assumption)",
                health.CurrentHp == 1000 && ok.HealedAmount == 400);
            Check(f, "arrival moves respawn + autosave",
                ok.RespawnMoved && s.LastSanctuaryId == Banner
                && ok.AutosaveRequested);
            // And back: sanctuary-to-sanctuary both ways, still free.
            FastTravelResult back =
                Attempt(s, First, At(Banner), health);
            Check(f, "return travel succeeds", back.Success
                && s.LastSanctuaryId == First);
        }

        // QC-03: pre-boss, resting/travelling to the banner shrine
        // must not move the death return away from the first
        // sanctuary (boss runback). Travel still works; death after
        // it still returns to the held sanctuary.
        private static void HeldTravelPreservesDeathReturn(
            List<string> f)
        {
            SanctuaryService s = Network();
            var health = new HealthState(1000);
            s.Rest(First, health);
            s.Discover(Banner);
            SanctuaryTravelContext held = At(First);
            held.HoldRespawnDestinationId = Banner;
            held.HoldRespawnNote = HoldNote;
            health.ApplyDamage(400);
            FastTravelResult ok = Attempt(s, Banner, held, health);
            Check(f, "held travel succeeds and heals",
                ok.Success && health.CurrentHp == 1000);
            Check(f, "held travel reports respawn not moved",
                !ok.RespawnMoved && s.LastSanctuaryId == First);

            health.ApplyDamage(5000); // death at the banner shrine
            RespawnPlan plan = s.OnDeath(health, new Vec2(-3f, -3f));
            Check(f, "death still returns to held sanctuary",
                plan.SanctuaryId == First
                && plan.Position.Equals(new Vec2(16f, 11f)));

            // Travelling back to the held sanctuary is not held.
            FastTravelResult back =
                Attempt(s, First, At(Banner), health);
            Check(f, "travel to held sanctuary moves normally",
                back.Success && back.RespawnMoved
                && s.LastSanctuaryId == First);

            // No respawn point yet: first travel always sets it,
            // hold or not (same rule as first rest).
            SanctuaryService fresh = Network();
            fresh.Discover(First);
            fresh.Discover(Banner);
            SanctuaryTravelContext freshHeld = At(First);
            freshHeld.HoldRespawnDestinationId = Banner;
            FastTravelResult first =
                Attempt(fresh, Banner, freshHeld, health);
            Check(f, "first travel sets respawn despite hold",
                first.Success && first.RespawnMoved
                && fresh.LastSanctuaryId == Banner);
        }

        private static void RefusalTexts(List<string> f)
        {
            SanctuaryTravelContext plain = At(First);
            var seen = new HashSet<string>();
            FastTravelRefusal[] all =
            {
                FastTravelRefusal.UnknownSanctuary,
                FastTravelRefusal.NotDiscovered,
                FastTravelRefusal.TravelDisabledHere,
                FastTravelRefusal.SameSanctuary,
                FastTravelRefusal.InCombat,
                FastTravelRefusal.NotAtSanctuary,
            };
            for (int i = 0; i < all.Length; i++)
            {
                string text = SanctuaryTravelModel.RefusalText(
                    all[i], plain);
                Check(f, "refusal text for " + all[i],
                    text.Length > 0 && seen.Add(text));
            }
            Check(f, "no refusal, no text",
                SanctuaryTravelModel.RefusalText(
                    FastTravelRefusal.None, plain) == "");
        }

        private static FastTravelResult Attempt(
            SanctuaryService s, string to,
            SanctuaryTravelContext context, HealthState health)
        {
            return SanctuaryTravelModel.Attempt(s, to, context, health);
        }

        private static void Check(List<string> failures, string name,
                                  bool condition)
        {
            if (!condition) failures.Add(name);
        }
    }
}
