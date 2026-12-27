// Framework-free dialogue self-tests: Ink runtime + session contract
// on a tiny compiled fixture (inklecate output, knots renamed to the
// Chapter 1 trigger map). Real chapter1.json is walked by
// Tools/validate_dialogue.py; empty list = pass.
using System.Collections.Generic;
using Eclipsia.Core;
using Eclipsia.Data;

namespace Eclipsia.Gameplay.Dialogue
{
    public static class DialogueSelfTests
    {
        private const string FixtureJson = @"{""inkVersion"":21,""root"":[[{""->"":""ch1_wake""},[""done"",{""#n"":""g-0""}],null],""done"",{""ch1_wake"":[[""^Wind. "",""#"",""^speaker:stage "",""/#"",""#"",""^id:test_001 "",""/#"",""#"",""^trigger:game_start"",""/#"",""\n"",""^Elyra. "",""#"",""^speaker:nia "",""/#"",""#"",""^id:test_002"",""/#"",""\n"",""ev"",""str"",""^Accept the name"",""/str"",""/ev"",{""*"":"".^.c-0"",""flg"":20},{""c-0"":[""\n"",""^Elyra. "",""#"",""^speaker:elyra "",""/#"",""#"",""^id:test_003"",""/#"",""\n"",{""->"":"".^.^.g-0""},{""#f"":5}],""g-0"":[""^Good. "",""#"",""^speaker:nia "",""/#"",""#"",""^id:test_004"",""/#"",""\n"",""done"",null]}],null],""ch1_first_fight"":[""^Later. "",""#"",""^speaker:elyra "",""/#"",""#"",""^id:test_005 "",""/#"",""#"",""^trigger:first_combat"",""/#"",""\n"",""done"",null]}],""listDefs"":{}}";

        public static List<string> RunAll()
        {
            var f = new List<string>();
            FormatBudgets(f);
            TriggerMap(f);
            WalkChoiceAndSeen(f);
            SkipAndQueue(f);
            AlbaStagingGate(f);
            ChainFromSceneFinished(f);
            SpineTriggerGates(f);
            StagingAnchorsAndGates(f);
            StagingMovement(f);
            FollowClipping(f);
            BacklogAndEscortClipping(f);
            return f;
        }

        private static void FormatBudgets(List<string> f)
        {
            Check(f, "short line fits",
                DialogueFormat.LineProblem("elyra", "Damage.") == null);
            Check(f, "long line refused",
                DialogueFormat.LineProblem("elyra", new string('x', 101)) != null);
            Check(f, "wordy line refused",
                DialogueFormat.LineProblem("nia",
                    "one two three four five six seven eight nine ten "
                    + "eleven twelve thirteen fourteen fifteen sixteen "
                    + "seventeen eighteen nineteen") != null);
            Check(f, "unknown speaker refused",
                DialogueFormat.LineProblem("nobody", "Hi.") != null);
            Check(f, "stage has no plate",
                DialogueFormat.SpeakerName("stage") == "");
            Check(f, "maren plate",
                DialogueFormat.SpeakerName("maren") == "Maren Holt");
        }

        private static void TriggerMap(List<string> f)
        {
            Check(f, "9 triggers", Chapter1Dialogue.Triggers.Length == 9);
            var seen = new HashSet<string>();
            for (int i = 0; i < Chapter1Dialogue.Triggers.Length; i++)
            {
                var t = Chapter1Dialogue.Triggers[i];
                Check(f, "unique trigger " + t.Key, seen.Add(t.Key));
                Check(f, "knot for " + t.Key,
                    Chapter1Dialogue.KnotForTrigger(t.Key) == t.Value);
            }
            Check(f, "unknown trigger", Chapter1Dialogue.KnotForTrigger("nope") == null);
            Check(f, "seen flag id",
                Chapter1Dialogue.SeenFlag("game_start") == "dialogue_seen.game_start");
        }

        private static void WalkChoiceAndSeen(List<string> f)
        {
            var s = new DialogueSession(FixtureJson, null);
            var finished = new List<string>();
            s.SceneFinished += finished.Add;
            Check(f, "queue wake", s.QueueTrigger("game_start"));
            Check(f, "duplicate queue refused", !s.QueueTrigger("game_start"));
            Check(f, "unknown queue refused", !s.QueueTrigger("nope"));
            Check(f, "open", s.IsOpen && s.Current != null);
            Check(f, "stage line", s.Current.IsStage
                && s.Current.LineId == "test_001" && s.Current.Text == "Wind.");
            s.Advance();
            Check(f, "nia line", s.Current.SpeakerId == "nia"
                && s.Current.SpeakerName == "Nia");
            Check(f, "choice pending", s.AwaitingChoice
                && s.Choices.Count == 1 && s.Choices[0] == "Accept the name");
            s.Advance(); // must not skip a pending choice
            Check(f, "advance blocked by choice", s.AwaitingChoice);
            s.Choose(0);
            Check(f, "acceptance line", s.Current.SpeakerId == "elyra"
                && s.Current.Text == "Elyra.");
            s.Advance();
            Check(f, "closing line", s.Current.Text == "Good.");
            s.Advance();
            Check(f, "scene closed", !s.IsOpen && s.Current == null);
            Check(f, "finished once", finished.Count == 1
                && finished[0] == "game_start");
            Check(f, "seen after finish", s.HasSeen("game_start"));
            Check(f, "seen never replays", !s.QueueTrigger("game_start"));
            Check(f, "backlog records shown lines in order",
                s.Backlog.Count == 4
                && s.Backlog[0].LineId == "test_001"
                && s.Backlog[3].LineId == "test_004");
        }

        private static void SkipAndQueue(List<string> f)
        {
            var s = new DialogueSession(FixtureJson,
                new[] { "dialogue_seen.game_start" });
            Check(f, "restored seen", s.HasSeen("game_start")
                && !s.QueueTrigger("game_start"));
            Check(f, "queue second", s.QueueTrigger("first_combat"));
            Check(f, "second open", s.IsOpen
                && s.Current.Text == "Later.");
            s.SkipScene();
            Check(f, "skip closes + seen", !s.IsOpen
                && s.HasSeen("first_combat"));
        }

        // Alba gate: meal only after naming + remnant, close only
        // after meal, seen-once, zone + radius respected. Seen flags
        // are injected the way a restored save presents them.
        private static void AlbaStagingGate(List<string> f)
        {
            var alba = new Vec2(44.75f, -27.25f); // marker_alba centre
            var atAlba = new Vec2(44f, -27.25f);
            var far = new Vec2(42f, -30f); // Briarford POI, out of range

            var early = new DialogueSession(FixtureJson, null);
            Check(f, "alba early visit fires nothing",
                AlbaInteraction.NextTrigger(early, "briarford",
                    atAlba, alba, false, false) == null);
            Check(f, "alba early blocked on naming",
                AlbaInteraction.BlockedReason(early, "briarford",
                    atAlba, alba, false, false).Contains("naming"));
            Check(f, "alba naming alone is not enough",
                AlbaInteraction.NextTrigger(early, "briarford",
                    atAlba, alba, true, false) == null);
            Check(f, "alba blocked on remnant after naming",
                AlbaInteraction.BlockedReason(early, "briarford",
                    atAlba, alba, true, false).Contains("remnant"));
            Check(f, "alba remnant alone is not enough",
                AlbaInteraction.NextTrigger(early, "briarford",
                    atAlba, alba, false, true) == null);
            Check(f, "alba meal after naming + remnant (world proofs)",
                AlbaInteraction.NextTrigger(early, "briarford",
                    atAlba, alba, true, true)
                    == AlbaInteraction.MealTrigger);
            Check(f, "alba wrong zone fires nothing",
                AlbaInteraction.NextTrigger(early, "banner_road",
                    atAlba, alba, true, true) == null);
            Check(f, "alba out of range fires nothing",
                AlbaInteraction.NextTrigger(early, "briarford",
                    far, alba, true, true) == null);
            Check(f, "alba radius is the interact metric",
                AlbaInteraction.InRange(atAlba, alba)
                && !AlbaInteraction.InRange(far, alba)
                && AlbaInteraction.Radius == ElyraMetrics.InteractRadius);

            var seenBeats = new DialogueSession(FixtureJson, new[]
            {
                "dialogue_seen.name_accept",
                "dialogue_seen.remnant_boss_outro",
            });
            Check(f, "alba meal after naming + outro seen flags",
                AlbaInteraction.NextTrigger(seenBeats, "briarford",
                    atAlba, alba, false, false)
                    == AlbaInteraction.MealTrigger);
            Check(f, "objective points to Briarford after remnant",
                AlbaInteraction.ObjectiveOverride(seenBeats, false)
                    == Eclipsia.Gameplay.Content.WorldText.Text(
                        "obj_ch1_07_road"));
            Check(f, "no objective override before remnant",
                AlbaInteraction.ObjectiveOverride(early, false) == "");

            var mealSeen = new DialogueSession(FixtureJson, new[]
            {
                "dialogue_seen.name_accept",
                "dialogue_seen.remnant_boss_outro",
                "dialogue_seen.first_meal",
            });
            Check(f, "alba close recovery after meal seen",
                AlbaInteraction.NextTrigger(mealSeen, "briarford",
                    atAlba, alba, false, false)
                    == AlbaInteraction.CloseTrigger);
            Check(f, "chain close only from meal finish",
                AlbaInteraction.ShouldChainClose("first_meal",
                    seenBeats)
                && !AlbaInteraction.ShouldChainClose("first_meal",
                    new DialogueSession(FixtureJson,
                        new[] { "dialogue_seen.chapter1_close" }))
                && !AlbaInteraction.ShouldChainClose(
                    "chapter1_close", seenBeats));

            var done = new DialogueSession(FixtureJson, new[]
            {
                "dialogue_seen.first_meal",
                "dialogue_seen.chapter1_close",
            });
            Check(f, "alba seen-once: both seen fires nothing",
                AlbaInteraction.NextTrigger(done, "briarford",
                    atAlba, alba, true, true) == null);
            Check(f, "objective after close",
                AlbaInteraction.ObjectiveOverride(done, true)
                    == Eclipsia.Gameplay.Content.WorldText.Text(
                        "obj_ch1_09_close"));

            var open = new DialogueSession(FixtureJson, null);
            open.QueueTrigger("game_start");
            Check(f, "alba never interrupts an open scene",
                open.IsOpen && AlbaInteraction.NextTrigger(open,
                    "briarford", atAlba, alba, true, true) == null);
        }

        // Bootstrap chains chapter1_close from the SceneFinished
        // handler; the session must not clobber that scene when the
        // outer FinishScene resumes (reentrancy regression test,
        // wake -> first fight standing in for meal -> close).
        private static void ChainFromSceneFinished(List<string> f)
        {
            var s = new DialogueSession(FixtureJson, null);
            s.SceneFinished += finished =>
            {
                if (finished == "game_start")
                    s.QueueTrigger("first_combat");
            };
            Check(f, "chain queue first", s.QueueTrigger("game_start"));
            s.SkipScene(); // skip still chains, like meal -> close
            Check(f, "chained scene survives handler queue",
                s.IsOpen && s.ActiveTrigger == "first_combat"
                && s.Current != null && s.Current.Text == "Later.");
            s.SkipScene();
            Check(f, "chained scene closes cleanly",
                !s.IsOpen && s.HasSeen("game_start")
                && s.HasSeen("first_combat"));
        }

        // Spine order gates (CODE ticket): first fight at the fight,
        // never at boot or after meet/naming; boot recovery re-queues
        // quit-mid-scene beats in canon order, meal/close excluded.
        private static void SpineTriggerGates(List<string> f)
        {
            var fresh = new DialogueSession(FixtureJson, null);
            Check(f, "first combat needs engagement",
                !Chapter1Dialogue.ShouldFireFirstCombat(fresh, false));
            Check(f, "first combat fires on engagement",
                Chapter1Dialogue.ShouldFireFirstCombat(fresh, true));
            var met = new DialogueSession(FixtureJson,
                new[] { "dialogue_seen.meet_nia_maren" });
            Check(f, "first combat never after meet",
                !Chapter1Dialogue.ShouldFireFirstCombat(met, true));
            var fought = new DialogueSession(FixtureJson,
                new[] { "dialogue_seen.first_combat" });
            Check(f, "first combat exactly once",
                !Chapter1Dialogue.ShouldFireFirstCombat(fought, true));
            var open = new DialogueSession(FixtureJson, null);
            open.QueueTrigger("game_start");
            Check(f, "first combat never interrupts wake",
                open.IsOpen
                && !Chapter1Dialogue.ShouldFireFirstCombat(open, true));

            Check(f, "recovery empty when nothing proved",
                Chapter1Dialogue.RecoveryTriggers(fresh, false, false)
                    .Count == 0);
            var quitNaming = new DialogueSession(FixtureJson, new[]
            {
                "dialogue_seen.game_start",
                "dialogue_seen.first_combat",
                "dialogue_seen.meet_nia_maren",
                "dialogue_seen.sanctuary_resonance",
            });
            var owed = Chapter1Dialogue.RecoveryTriggers(
                quitNaming, true, false);
            Check(f, "quit mid-naming recovers naming only",
                owed.Count == 1 && owed[0] == "name_accept");
            var quitOutro = new DialogueSession(FixtureJson, new[]
            {
                "dialogue_seen.meet_nia_maren",
                "dialogue_seen.sanctuary_resonance",
                "dialogue_seen.name_accept",
                "dialogue_seen.remnant_boss_intro",
            });
            owed = Chapter1Dialogue.RecoveryTriggers(
                quitOutro, true, true);
            Check(f, "quit mid-outro recovers outro only",
                owed.Count == 1 && owed[0] == "remnant_boss_outro");
            // Earliest owed only: queueing the whole chain let the
            // bootstrap's staging-zone filter play a later beat
            // (resonance/naming/outro) while an earlier beat was
            // held in another zone - speakers out of spine order.
            owed = Chapter1Dialogue.RecoveryTriggers(fresh, true, true);
            Check(f, "recovery earliest only, no meal/close",
                owed.Count == 1 && owed[0] == "meet_nia_maren");
            var quitResonance = new DialogueSession(FixtureJson,
                new[] { "dialogue_seen.meet_nia_maren" });
            owed = Chapter1Dialogue.RecoveryTriggers(
                quitResonance, true, true);
            Check(f, "recovery resonance before naming/outro",
                owed.Count == 1
                && owed[0] == "sanctuary_resonance");
            var quitNamingAfterBoss = new DialogueSession(FixtureJson,
                new[]
                {
                    "dialogue_seen.meet_nia_maren",
                    "dialogue_seen.sanctuary_resonance",
                });
            owed = Chapter1Dialogue.RecoveryTriggers(
                quitNamingAfterBoss, true, true);
            Check(f, "recovery naming before outro (name first)",
                owed.Count == 1 && owed[0] == "name_accept");
            var allSeen = new DialogueSession(FixtureJson, new[]
            {
                "dialogue_seen.meet_nia_maren",
                "dialogue_seen.sanctuary_resonance",
                "dialogue_seen.name_accept",
                "dialogue_seen.remnant_boss_outro",
            });
            Check(f, "recovery empty when all seen",
                Chapter1Dialogue.RecoveryTriggers(allSeen, true, true)
                    .Count == 0);
            Check(f, "recovery null session safe",
                Chapter1Dialogue.RecoveryTriggers(null, true, true)
                    .Count == 0);
        }

        // Staging anchors vs authored map + scene gates: meet on
        // the road (not sanctuary), resonance/naming at sanctuary
        // after meet, boss intro gated on naming + companions
        // arrived + not engaged, outro only once companions reach
        // Elyra and never after the meal.
        private static void StagingAnchorsAndGates(List<string> f)
        {
            LevelDef west = WestMapLevel.Build();
            AnchorInZone(f, west, "road nia", Chapter1Staging.RoadNia,
                "approach");
            AnchorInZone(f, west, "road maren",
                Chapter1Staging.RoadMaren, "approach");
            AnchorInZone(f, west, "sanctuary nia",
                Chapter1Staging.SanctuaryNia, "sanctuary");
            AnchorInZone(f, west, "sanctuary maren",
                Chapter1Staging.SanctuaryMaren, "sanctuary");
            AnchorInZone(f, west, "clearing nia",
                Chapter1Staging.ClearingNia, "clearing");
            AnchorInZone(f, west, "clearing maren",
                Chapter1Staging.ClearingMaren, "clearing");
            AnchorInZone(f, west, "briarford nia",
                Chapter1Staging.BriarfordNia, "briarford");
            AnchorInZone(f, west, "briarford maren",
                Chapter1Staging.BriarfordMaren, "briarford");

            var fought = new DialogueSession(FixtureJson,
                new[] { "dialogue_seen.first_combat" });
            var atRoad = new Vec2(15.2f, 5.6f); // stairs foot corridor
            Check(f, "meet fires on road after first fight",
                Chapter1Staging.ShouldFireMeet(fought, "approach",
                    atRoad));
            Check(f, "meet never plays in sanctuary",
                !Chapter1Staging.ShouldFireMeet(fought, "sanctuary",
                    new Vec2(14f, 8.2f))); // in radius, wrong zone
            var unfought = new DialogueSession(FixtureJson, null);
            Check(f, "meet held before first fight",
                !Chapter1Staging.ShouldFireMeet(unfought, "approach",
                    atRoad));
            Check(f, "meet held far from road anchors",
                !Chapter1Staging.ShouldFireMeet(fought, "approach",
                    new Vec2(9f, -3f)));

            var met = new DialogueSession(FixtureJson, new[]
            {
                "dialogue_seen.first_combat",
                "dialogue_seen.meet_nia_maren",
            });
            // Companions present: meet-seen recovery staging waits
            // at the shrine markers (SanctuaryWait), so recovery
            // saves pass the presence gate immediately, wherever
            // in the sanctuary Elyra stands.
            var atShrine = new Chapter1Staging(true, false, false,
                false, "sanctuary");
            var elyraShrine = new Vec2(17f, 11f);
            Check(f, "recovery staging waits at sanctuary markers",
                atShrine.Stage == CompanionStage.SanctuaryWait
                && Chapter1Staging
                    .CompanionsPresentForSanctuaryScene(atShrine,
                        new Vec2(21f, 17f)));
            Check(f, "resonance fires at sanctuary after meet",
                Chapter1Staging.ShouldFireResonance(met, atShrine,
                    "sanctuary", elyraShrine, true));
            Check(f, "resonance held before meet",
                !Chapter1Staging.ShouldFireResonance(fought, atShrine,
                    "sanctuary", elyraShrine, true));
            Check(f, "resonance held without shrine resonance",
                !Chapter1Staging.ShouldFireResonance(met, atShrine,
                    "sanctuary", elyraShrine, false));
            Check(f, "resonance held on road",
                !Chapter1Staging.ShouldFireResonance(met, atShrine,
                    "approach", elyraShrine, true));
            // Mechanical unlock gate (ElyraController.ResonanceGate
            // verdict): shrine proximity before the road meet must
            // grant nothing, however she reached the sanctuary.
            Check(f, "shrine unlock held before road meet",
                !Chapter1Staging.ResonanceUnlockAllowed(fought,
                    atShrine, elyraShrine, false));
            Check(f, "shrine unlock held before first fight",
                !Chapter1Staging.ResonanceUnlockAllowed(unfought,
                    atShrine, elyraShrine, false));
            Check(f, "shrine unlock allowed after road meet",
                Chapter1Staging.ResonanceUnlockAllowed(met, atShrine,
                    elyraShrine, false));
            Check(f, "shrine unlock not re-granted",
                !Chapter1Staging.ResonanceUnlockAllowed(met, atShrine,
                    elyraShrine, true));
            Check(f, "shrine unlock held without session",
                !Chapter1Staging.ResonanceUnlockAllowed(null,
                    atShrine, elyraShrine, false));
            Check(f, "shrine unlock held without staging",
                !Chapter1Staging.ResonanceUnlockAllowed(met, null,
                    elyraShrine, false));
            Check(f, "naming held before resonance scene",
                !Chapter1Staging.ShouldFireNaming(met, atShrine,
                    "sanctuary", elyraShrine));
            var resonated = new DialogueSession(FixtureJson, new[]
            {
                "dialogue_seen.meet_nia_maren",
                "dialogue_seen.sanctuary_resonance",
            });
            Check(f, "naming fires at sanctuary after resonance",
                Chapter1Staging.ShouldFireNaming(resonated, atShrine,
                    "sanctuary", elyraShrine));

            // Elyra outruns the escort: meet finished, companions
            // still walking the stairs, Elyra already at the
            // shrine. Unlock + resonance + naming all hold until
            // the escort arrives (SanctuaryWait), then open - the
            // authored escort always arrives, so no soft-lock.
            var escorting = new Chapter1Staging(false, false, false,
                false, "approach");
            escorting.NotifySceneFinished("meet_nia_maren");
            Check(f, "escort in progress holds shrine unlock",
                escorting.Stage
                    == CompanionStage.EscortToSanctuary
                && !Chapter1Staging.ResonanceUnlockAllowed(met,
                    escorting, elyraShrine, false));
            Check(f, "escort in progress holds resonance scene",
                !Chapter1Staging.ShouldFireResonance(met, escorting,
                    "sanctuary", elyraShrine, true));
            Check(f, "escort in progress holds naming scene",
                !Chapter1Staging.ShouldFireNaming(resonated,
                    escorting, "sanctuary", elyraShrine));
            for (int i = 0; i < 3600
                && escorting.Stage
                    == CompanionStage.EscortToSanctuary; i++)
                escorting.Tick(1f / 60f, elyraShrine, "sanctuary");
            Check(f, "escort arrival opens unlock+resonance+naming",
                escorting.Stage == CompanionStage.SanctuaryWait
                && Chapter1Staging.ResonanceUnlockAllowed(met,
                    escorting, elyraShrine, false)
                && Chapter1Staging.ShouldFireResonance(met,
                    escorting, "sanctuary", elyraShrine, true)
                && Chapter1Staging.ShouldFireNaming(resonated,
                    escorting, "sanctuary", elyraShrine));

            // Follow recovery: remnant broken with resonance/
            // naming still owed stages companions in follow, far
            // from a shrine-respawned Elyra. Beats hold until both
            // reach her (within the outro radius), then open -
            // follow catch-up guarantees they arrive.
            var followRecovery = new Chapter1Staging(true, false,
                true, false, "sanctuary");
            Check(f, "follow recovery holds naming while far",
                followRecovery.Stage
                    == CompanionStage.FollowToBriarford
                && !Chapter1Staging.ShouldFireNaming(resonated,
                    followRecovery, "sanctuary", elyraShrine)
                && !Chapter1Staging.ShouldFireResonance(met,
                    followRecovery, "sanctuary", elyraShrine, true));
            for (int i = 0; i < 3600; i++)
                followRecovery.Tick(1f / 60f, elyraShrine,
                    "sanctuary");
            Check(f, "follow recovery opens once companions arrive",
                (followRecovery.NiaPosition - elyraShrine).Length
                    <= Chapter1Staging.OutroCompanionRadius
                && (followRecovery.MarenPosition - elyraShrine)
                    .Length
                    <= Chapter1Staging.OutroCompanionRadius
                && Chapter1Staging.ShouldFireNaming(resonated,
                    followRecovery, "sanctuary", elyraShrine)
                && Chapter1Staging.ShouldFireResonance(met,
                    followRecovery, "sanctuary", elyraShrine, true));

            var named = new DialogueSession(FixtureJson, new[]
            {
                "dialogue_seen.meet_nia_maren",
                "dialogue_seen.sanctuary_resonance",
                "dialogue_seen.name_accept",
            });
            var bossPos = new Vec2(0f, 30.5f);
            var crest = new Vec2(1.2f, 22.5f);
            var atEdge = new Chapter1Staging(true, true, false,
                false, "clearing");
            Check(f, "staging restore naming+clearing waits at edge",
                atEdge.Stage == CompanionStage.ClearingWait
                && atEdge.AtClearingEdge);
            Check(f, "boss intro fires at crest after naming",
                Chapter1Staging.ShouldFireBossIntro(named, atEdge,
                    "clearing", crest, bossPos, true, false));
            Check(f, "boss intro held before naming",
                !Chapter1Staging.ShouldFireBossIntro(resonated,
                    atEdge, "clearing", crest, bossPos, true, false));
            Check(f, "boss intro held once engaged",
                !Chapter1Staging.ShouldFireBossIntro(named, atEdge,
                    "clearing", crest, bossPos, true, true));
            Check(f, "boss intro held when boss dead",
                !Chapter1Staging.ShouldFireBossIntro(named, atEdge,
                    "clearing", crest, bossPos, false, false));
            var stillRoad = new Chapter1Staging(false, false, false,
                false, "crater");
            Check(f, "boss intro held while companions not staged",
                !Chapter1Staging.ShouldFireBossIntro(named, stillRoad,
                    "clearing", crest, bossPos, true, false));
            Check(f, "boss intro held far from boss",
                !Chapter1Staging.ShouldFireBossIntro(named, atEdge,
                    "clearing", new Vec2(-7f, 23f), bossPos, true,
                    false));
            // Voice/frame distance: inside BossIntroRadius of the
            // boss on a west side entry, but Maren at the clearing
            // edge is ~9.7 ground units away (off-screen in iso
            // render x) - held until Elyra is near her speakers.
            Check(f, "boss intro held far from companions",
                !Chapter1Staging.ShouldFireBossIntro(named, atEdge,
                    "clearing", new Vec2(-6f, 26f), bossPos, true,
                    false)
                && (new Vec2(-6f, 26f) - bossPos).Length
                    <= Chapter1Staging.BossIntroRadius);

            var afterBoss = new Chapter1Staging(true, true, true,
                false, "clearing");
            Check(f, "outro held until companions reach Elyra",
                !Chapter1Staging.ShouldFireBossOutro(named, afterBoss,
                    "clearing", bossPos, true));
            for (int i = 0; i < 600; i++)
                afterBoss.Tick(1f / 60f, bossPos, "clearing");
            Check(f, "outro fires once companions arrive",
                Chapter1Staging.ShouldFireBossOutro(named, afterBoss,
                    "clearing", bossPos, true));
            var mealSeen = new DialogueSession(FixtureJson, new[]
            {
                "dialogue_seen.name_accept",
                "dialogue_seen.first_meal",
            });
            Check(f, "outro never after meal",
                !Chapter1Staging.ShouldFireBossOutro(mealSeen,
                    afterBoss, "clearing", bossPos, true));

            Check(f, "recovery staging zones",
                Chapter1Staging.StagingZoneForTrigger(
                    "meet_nia_maren") == "approach"
                && Chapter1Staging.StagingZoneForTrigger(
                    "name_accept") == "sanctuary"
                && Chapter1Staging.StagingZoneForTrigger(
                    "remnant_boss_outro") == "clearing"
                && Chapter1Staging.StagingZoneForTrigger(
                    "first_meal") == "briarford"
                && Chapter1Staging.StagingZoneForTrigger(
                    "game_start") == "");
        }

        private static void AnchorInZone(List<string> f,
            LevelDef level, string name, Vec2 anchor, string zone)
        {
            ZoneDef at = level.ZoneAt(anchor);
            Check(f, "anchor " + name + " in " + zone,
                at != null && at.Id == zone);
            string blocker = BlockingPropAt(level, anchor);
            Check(f, "anchor " + name + " outside blocking props"
                + (blocker == "" ? "" : " (in " + blocker + ")"),
                blocker == "");
        }

        private static string BlockingPropAt(LevelDef level, Vec2 p)
        {
            for (int i = 0; i < level.Props.Count; i++)
            {
                PropDef prop = level.Props[i];
                // Resonance gate is open by the time companions
                // walk the causeway; markers/boss are actors.
                if (!prop.Blocking || prop.Id == "gate_resonance")
                    continue;
                if (prop.Footprint.Contains(p)) return prop.Id;
            }
            return "";
        }

        // Escort/follow movement end to end, sampling every tick
        // against blocking map props so the authored paths cannot
        // silently clip walls/columns if the map moves.
        private static void StagingMovement(List<string> f)
        {
            LevelDef west = WestMapLevel.Build();
            var staging = new Chapter1Staging(false, false, false,
                false, "crater");
            // Same world rules the bootstrap supplies: follow
            // movement below resolves against real map collision.
            staging.SetCollision(BuildCollision(west),
                BuildHeightField(west));
            Check(f, "fresh staging waits on road",
                staging.Stage == CompanionStage.RoadMeet
                && staging.NiaPosition.Equals(Chapter1Staging.RoadNia)
                && staging.MarenPosition.Equals(
                    Chapter1Staging.RoadMaren));

            staging.NotifySceneFinished("meet_nia_maren");
            Check(f, "meet finish starts sanctuary escort",
                staging.Stage == CompanionStage.EscortToSanctuary);
            string clip = EscortUntil(f, west, staging,
                CompanionStage.SanctuaryWait, new Vec2(16f, 11f),
                "sanctuary");
            Check(f, "escort to sanctuary arrives at markers"
                + (clip == "" ? "" : " (clipped " + clip + ")"),
                staging.Stage == CompanionStage.SanctuaryWait
                && staging.NiaPosition.Equals(
                    Chapter1Staging.SanctuaryNia)
                && staging.MarenPosition.Equals(
                    Chapter1Staging.SanctuaryMaren) && clip == "");

            staging.NotifySceneFinished("name_accept");
            Check(f, "naming finish starts clearing escort",
                staging.Stage == CompanionStage.EscortToClearing);
            clip = EscortUntil(f, west, staging,
                CompanionStage.ClearingWait, new Vec2(1.2f, 22.5f),
                "clearing");
            Check(f, "escort to clearing arrives at edge anchors"
                + (clip == "" ? "" : " (clipped " + clip + ")"),
                staging.Stage == CompanionStage.ClearingWait
                && staging.NiaPosition.Equals(
                    Chapter1Staging.ClearingNia)
                && staging.MarenPosition.Equals(
                    Chapter1Staging.ClearingMaren) && clip == "");

            staging.NotifyBossDefeated();
            Check(f, "boss defeat starts Briarford follow",
                staging.Stage == CompanionStage.FollowToBriarford);
            // Elyra at Alba: companions take meal places (far
            // catch-up is off-screen only, positions land on the
            // Briarford anchors beside Alba).
            for (int i = 0; i < 120; i++)
                staging.Tick(1f / 60f, Chapter1Staging.AlbaAnchor,
                    "briarford");
            Check(f, "follow stages companions beside Alba",
                staging.NiaPosition.Equals(
                    Chapter1Staging.BriarfordNia)
                && staging.MarenPosition.Equals(
                    Chapter1Staging.BriarfordMaren));
            // Meal/close presence gate: open beside Alba once the
            // escort has arrived, held while companions are still
            // at the clearing edge (interior speakers on-screen).
            Check(f, "meal presence opens beside Alba",
                Chapter1Staging.CompanionsPresentForAlbaScene(
                    staging, Chapter1Staging.AlbaAnchor));
            var stillClearing = new Chapter1Staging(true, true,
                true, false, "clearing");
            Check(f, "meal presence held while companions far",
                !Chapter1Staging.CompanionsPresentForAlbaScene(
                    stillClearing, Chapter1Staging.AlbaAnchor));
            staging.NotifySceneFinished("first_meal");
            Check(f, "meal finish holds Briarford wait",
                staging.Stage == CompanionStage.BriarfordWait);

            var restoredMeal = new Chapter1Staging(true, true, true,
                true, "briarford");
            Check(f, "restore after meal waits beside Alba",
                restoredMeal.Stage == CompanionStage.BriarfordWait
                && restoredMeal.NiaPosition.Equals(
                    Chapter1Staging.BriarfordNia));
            var restoredMeet = new Chapter1Staging(true, false,
                false, false, "sanctuary");
            Check(f, "restore after meet waits at sanctuary",
                restoredMeet.Stage == CompanionStage.SanctuaryWait);
        }

        // Follow movement vs walls: a companion trailing Elyra on
        // the far side of a wall slides/waits at the wall face
        // instead of clipping through it; separated beyond outro
        // range and geometry-stuck, the catch-up teleport lands
        // her beside Elyra (never inside the wall) so a scene gate
        // cannot be held shut by geometry.
        private static void FollowClipping(List<string> f)
        {
            // Horizontal wall north of both clearing-edge anchors.
            var wall = new Rect2(-4f, 25f, 10f, 1f);
            // Elyra just north of the wall: her follow offsets sit
            // inside it, so companions must wait at the south face
            // (and the stuck catch-up must refuse to land in it).
            var near = new Chapter1Staging(true, true, true,
                false, "clearing");
            near.SetCollision(WallWorld(wall), null);
            bool clipped = false;
            for (int i = 0; i < 600; i++)
            {
                near.Tick(1f / 60f, new Vec2(0.6f, 26.8f),
                    "clearing");
                if (wall.Contains(near.NiaPosition)
                    || wall.Contains(near.MarenPosition))
                    clipped = true;
            }
            Check(f, "follow never clips through wall", !clipped);
            Check(f, "follow waits south of wall near Elyra",
                near.NiaPosition.Y < wall.Y
                && near.MarenPosition.Y < wall.Y);

            // Elyra further north: beyond outro range, still inside
            // far-teleport distance, wall between. Stuck catch-up
            // must deliver both companions to her side.
            var far = new Chapter1Staging(true, true, true,
                false, "clearing");
            far.SetCollision(WallWorld(wall), null);
            clipped = false;
            for (int i = 0; i < 900; i++)
            {
                far.Tick(1f / 60f, new Vec2(0.6f, 30f), "clearing");
                if (wall.Contains(far.NiaPosition)
                    || wall.Contains(far.MarenPosition))
                    clipped = true;
            }
            Check(f, "stuck follow never samples inside wall",
                !clipped);
            Check(f, "stuck follow catches up beside Elyra",
                (far.NiaPosition - new Vec2(0.6f, 30f)).Length
                    <= Chapter1Staging.OutroCompanionRadius
                && (far.MarenPosition - new Vec2(0.6f, 30f)).Length
                    <= Chapter1Staging.OutroCompanionRadius);
        }

        private static CollisionWorld WallWorld(Rect2 wall)
        {
            var world = new CollisionWorld();
            world.Add(new Blocker("test_wall", wall, 0, true));
            return world;
        }

        // Mirrors GreyboxLevelBuilder.AddGlobalRules (Unity-facing,
        // cannot run headless): blocking props become foot-box
        // blockers with their authored band/tall. The resonance
        // gate is disabled, mirroring live state: the clearing
        // escort only begins after naming, which only happens
        // after shrine resonance opened the gate (bootstrap
        // toggles the shared blocker for Elyra + companions).
        private static CollisionWorld BuildCollision(LevelDef level)
        {
            var world = new CollisionWorld();
            for (int i = 0; i < level.Props.Count; i++)
            {
                PropDef prop = level.Props[i];
                if (prop.Blocking)
                    world.Add(new Blocker(prop.Id, prop.Footprint,
                        prop.Band, prop.Tall));
            }
            Blocker gate = world.Find(
                Gate1ALevel.ResonanceGateId);
            if (gate != null) gate.Enabled = false;
            return world;
        }

        private static HeightField BuildHeightField(LevelDef level)
        {
            var field = new HeightField();
            for (int i = 0; i < level.Terraces.Count; i++)
                field.AddTerrace(level.Terraces[i]);
            for (int i = 0; i < level.Stairs.Count; i++)
                field.AddStair(level.Stairs[i]);
            return field;
        }

        private static string EscortUntil(List<string> f,
            LevelDef level, Chapter1Staging staging,
            CompanionStage done, Vec2 elyra, string zone)
        {
            for (int i = 0; i < 3600 && staging.Stage != done; i++)
            {
                staging.Tick(1f / 60f, elyra, zone);
                string clip = BlockingPropAt(level,
                    staging.NiaPosition);
                if (clip != "") return "nia in " + clip;
                clip = BlockingPropAt(level, staging.MarenPosition);
                if (clip != "") return "maren in " + clip;
            }
            return "";
        }

        // Escort steps resolve through collision like follow: a
        // wall over the first waypoint must neither be clipped
        // through nor hold the sanctuary gate shut forever (the
        // stuck waypoint is skipped after the stuck budget).
        private static void BacklogAndEscortClipping(List<string> f)
        {
            var wall = new Rect2(11.8f, 3.0f, 1.6f, 1.2f);
            var staging = new Chapter1Staging(false, false,
                false, false, "approach");
            staging.SetCollision(WallWorld(wall), null);
            staging.NotifySceneFinished("meet_nia_maren");
            bool clipped = false;
            for (int i = 0; i < 3600
                 && staging.Stage
                     != CompanionStage.SanctuaryWait; i++)
            {
                staging.Tick(1f / 60f, new Vec2(14.5f, 5f),
                    "approach");
                if (wall.Contains(staging.NiaPosition)
                    || wall.Contains(staging.MarenPosition))
                    clipped = true;
            }
            Check(f, "escort never clips through wall", !clipped);
            Check(f, "escort reaches sanctuary past wall",
                staging.Stage == CompanionStage.SanctuaryWait);
        }

        private static void Check(List<string> f, string name, bool ok)
        {
            if (!ok) f.Add(name);
        }
    }
}
