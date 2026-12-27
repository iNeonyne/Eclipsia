// Chapter 1 story staging (staging-gaps ticket). Pure C#, no
// UnityEngine: owns WHERE Nia/Maren stand for every beat and WHEN a
// scene may fire, so a speaker is never staged somewhere else.
//
// Spine (chapter1.ink beats, story-linear with branches):
//   wake (crater) -> first fight (approach) -> MEET ON THE ROAD
//   (approach, south of the sanctuary stairs: the lines say "stay
//   on the road" / "then they can be not-birds at the sanctuary",
//   so the meet must not play on the sanctuary terrace) ->
//   companions escort Elyra up the stairs and wait at the shrine
//   markers for resonance + naming -> after naming they walk the
//   causeway and wait at the clearing edge, where Maren's boss-
//   intro line is spoken -> after the remnant falls they come to
//   Elyra for the outro, then follow her to Briarford and take
//   their places beside Alba for the meal + quiet close.
//
// Before this, marker_nia/marker_maren were static sanctuary props
// and meet/boss-intro fired on zone entry alone: the road meet
// played at the sanctuary, Maren spoke in the clearing and both
// spoke in Briarford while their sprites stood at the shrine, and
// the boss intro fired on any clearing entry (even before the
// naming that gives Elyra the name Maren uses).
//
// Anchor coordinates are staging data read against Gate1ALevel /
// WestMapLevel geometry (stairs, walls, marker centres); the map
// files themselves are not edited here. DialogueSelfTests proves
// every anchor sits in its authored zone and outside blocking
// props, so a map move fails the test instead of silently
// mis-staging a scene. Movement is authored waypoint escort +
// follow; companions are story actors (no combat, they never
// block Elyra), but follow/Briarford-wait movement resolves
// against the same CollisionWorld/HeightField Elyra uses (when
// the bootstrap supplies them via SetCollision), so trailing her
// around a corner slides along walls instead of clipping through
// them. Escorts keep their authored, test-sampled waypoint paths
// but resolve each step through the same collision/height rules,
// so a displaced start can never cut a wall corner; a waypoint
// geometry-stuck for 2 s is skipped (authored path, next point)
// rather than holding the shrine/boss gate shut forever.
// Catch-up teleports only in follow stage: far off-screen, or
// after being geometry-stuck while separated from Elyra beyond
// outro range (never during an authored escort the player watches).
using System.Collections.Generic;
using Eclipsia.Core;

namespace Eclipsia.Gameplay.Dialogue
{
    public enum CompanionStage
    {
        RoadMeet = 0,          // waiting on the approach road
        EscortToSanctuary = 1, // walking the stairs after the meet
        SanctuaryWait = 2,     // at the shrine markers (resonance/naming)
        EscortToClearing = 3,  // walking the causeway after naming
        ClearingWait = 4,      // clearing south edge (boss intro/outro)
        FollowToBriarford = 5, // following Elyra after the remnant
        BriarfordWait = 6,     // beside Alba (meal/close)
    }

    public sealed class Chapter1Staging
    {
        // ---- Anchors (ground units; see header) ----
        // Road meet: west of the sanctuary stairs foot (stairs
        // x14-16, side walls x13.4-14 / 16-16.6), clear of the
        // approach rubble (x10-12, y6.2-7.2). Approach zone.
        public static readonly Vec2 RoadNia = new Vec2(12.4f, 5.2f);
        public static readonly Vec2 RoadMaren = new Vec2(13.0f, 6.6f);
        /// <summary>Meet trigger centre between the two road anchors.</summary>
        public static readonly Vec2 RoadMeetCentre = new Vec2(12.7f, 5.9f);
        /// <summary>Generous: covers the whole stairs-foot corridor
        /// (x14-16) so Elyra cannot slip past the meet into the
        /// sanctuary, still firmly on the road south of the terrace.</summary>
        public const float MeetRadius = 3.4f;

        // Sanctuary wait = authored marker centres (marker_nia
        // 15.5,10.5 + 0.5 box; marker_maren 18.5,10.5 + 0.5 box).
        public static readonly Vec2 SanctuaryNia = new Vec2(15.75f, 10.75f);
        public static readonly Vec2 SanctuaryMaren = new Vec2(18.75f, 10.75f);

        // Clearing wait: south edge inside the arena (band 2),
        // clear of the SW/SE pillars, behind Elyra's stair-crest
        // entry so Maren's intro line comes from beside her.
        public static readonly Vec2 ClearingNia = new Vec2(-2.2f, 23.6f);
        public static readonly Vec2 ClearingMaren = new Vec2(3.4f, 23.6f);

        // Briarford wait: west of marker_alba (44.75,-27.25),
        // clear of Alba's house (x46-49, y-26.8..-25.1).
        public static readonly Vec2 BriarfordNia = new Vec2(43.6f, -28.2f);
        public static readonly Vec2 BriarfordMaren = new Vec2(43.6f, -26.3f);
        public static readonly Vec2 AlbaAnchor = new Vec2(44.75f, -27.25f);

        /// <summary>Boss intro fires inside this range of the boss:
        /// just outside BossRemnant.AggroRange (7.5), so the scene
        /// plays at the arena read, before the fight engages.</summary>
        public const float BossIntroRadius = 9.5f;
        /// <summary>Boss intro also requires both speakers within
        /// this ground distance of Elyra: at BossIntroRadius from
        /// the boss on a side entry, Maren at the clearing edge
        /// could be ~10 ground units away (render dx beyond the
        /// landscape half-view), i.e. speaking off-screen. 5.0
        /// keeps the worst render offset (~7.1) plus deadzone/
        /// lookahead inside the 16:9 half-width (~10.7 at ortho
        /// half-height 6), and the authored stair-crest entry
        /// passes it naturally (crest is 2.5/3.6 from the anchors).
        /// A rush past them engages the boss instead; the outro
        /// supersedes an unseen intro, so nothing soft-locks.</summary>
        public const float BossIntroCompanionRadius = 5.0f;
        /// <summary>Outro waits until the companions have reached
        /// Elyra (they walk in from the clearing edge).</summary>
        public const float OutroCompanionRadius = 4.0f;

        private const float EscortSpeed = 4.2f; // between walk/run
        private const float FollowTeleportDistance = 16f;
        /// <summary>Geometry-stuck this long while separated from
        /// Elyra beyond OutroCompanionRadius: catch-up teleport to
        /// the (free) follow spot, so a wall can never hold the
        /// outro gate shut. Near Elyra they simply wait at the wall.</summary>
        private const float FollowStuckTeleportSeconds = 2.0f;

        private readonly List<Vec2> _niaPath = new List<Vec2>();
        private readonly List<Vec2> _marenPath = new List<Vec2>();
        private int _niaStep;
        private int _marenStep;
        // Shared world rules for follow movement (bootstrap-owned;
        // gate blockers toggled there apply here too). Null in
        // headless fixtures that do not exercise clipping: movement
        // then falls back to the old straight-line behaviour.
        private CollisionWorld _collision;
        private HeightField _heightField;
        private float _niaStuckSeconds;
        private float _marenStuckSeconds;
        private float _niaEscortStuckSeconds;
        private float _marenEscortStuckSeconds;

        public CompanionStage Stage { get; private set; }
        public Vec2 NiaPosition { get; private set; }
        public Vec2 MarenPosition { get; private set; }

        /// <summary>Both companions have reached the clearing edge
        /// (boss intro may fire; Maren is actually there to speak).</summary>
        public bool AtClearingEdge
        {
            get { return Stage == CompanionStage.ClearingWait; }
        }

        /// <summary>
        /// Initial placement from restored progress: companions start
        /// at the anchor set their furthest beat implies, never
        /// walking the whole map on load. In-session transitions
        /// (NotifySceneFinished) walk the authored paths instead.
        /// </summary>
        public Chapter1Staging(bool meetSeen, bool namingSeen,
            bool bossDead, bool mealSeen, string elyraZone)
        {
            if (mealSeen)
            {
                Stage = CompanionStage.BriarfordWait;
                NiaPosition = BriarfordNia;
                MarenPosition = BriarfordMaren;
            }
            else if (bossDead)
            {
                Stage = CompanionStage.FollowToBriarford;
                bool inBriarford = elyraZone == AlbaInteraction.ZoneId;
                NiaPosition = inBriarford ? BriarfordNia : ClearingNia;
                MarenPosition = inBriarford ? BriarfordMaren : ClearingMaren;
            }
            else if (namingSeen)
            {
                if (elyraZone == "causeway" || elyraZone == "clearing")
                {
                    Stage = CompanionStage.ClearingWait;
                    NiaPosition = ClearingNia;
                    MarenPosition = ClearingMaren;
                }
                else
                {
                    // Naming done, remnant ahead: they head for the
                    // clearing edge and wait there (the naming lines
                    // send everyone to the causeway fight).
                    NiaPosition = SanctuaryNia;
                    MarenPosition = SanctuaryMaren;
                    BeginEscortToClearing();
                }
            }
            else if (meetSeen)
            {
                Stage = CompanionStage.SanctuaryWait;
                NiaPosition = SanctuaryNia;
                MarenPosition = SanctuaryMaren;
            }
            else
            {
                Stage = CompanionStage.RoadMeet;
                NiaPosition = RoadNia;
                MarenPosition = RoadMaren;
            }
        }

        /// <summary>Supply the shared collision/height rules follow
        /// movement resolves against (the bootstrap's global world,
        /// so resonance/checkpoint gate toggles apply to companions
        /// exactly as to Elyra). Call once at build; nulls restore
        /// straight-line movement.</summary>
        public void SetCollision(CollisionWorld collision,
            HeightField heightField)
        {
            _collision = collision;
            _heightField = heightField;
        }

        /// <summary>Scene-finish transitions (finished or skipped:
        /// the beat happened either way). Unknown triggers ignored.</summary>
        public void NotifySceneFinished(string triggerId)
        {
            switch (triggerId)
            {
                case "meet_nia_maren":
                    if (Stage == CompanionStage.RoadMeet)
                        BeginEscortToSanctuary();
                    break;
                case "name_accept":
                    if (Stage == CompanionStage.SanctuaryWait
                        || Stage == CompanionStage.EscortToSanctuary)
                        BeginEscortToClearing();
                    break;
                case "first_meal":
                case "chapter1_close":
                    Stage = CompanionStage.BriarfordWait;
                    _niaPath.Clear(); _marenPath.Clear();
                    break;
            }
        }

        /// <summary>Remnant broken: companions leave the clearing
        /// edge, come to Elyra for the outro, then follow her to
        /// Briarford. No-op once the meal has happened.</summary>
        public void NotifyBossDefeated()
        {
            if (Stage == CompanionStage.BriarfordWait) return;
            Stage = CompanionStage.FollowToBriarford;
            _niaPath.Clear(); _marenPath.Clear();
            _niaStuckSeconds = 0f; _marenStuckSeconds = 0f;
        }

        /// <summary>Advance companion movement. Bootstrap ticks this
        /// only while no dialogue is open (the sim is paused then,
        /// and speakers hold their marks during a scene).</summary>
        public void Tick(float dt, Vec2 elyra, string elyraZone)
        {
            if (dt <= 0f) return;
            switch (Stage)
            {
                case CompanionStage.EscortToSanctuary:
                    if (WalkPaths(dt)) Stage = CompanionStage.SanctuaryWait;
                    break;
                case CompanionStage.EscortToClearing:
                    if (WalkPaths(dt)) Stage = CompanionStage.ClearingWait;
                    break;
                case CompanionStage.FollowToBriarford:
                    Follow(dt, elyra, elyraZone);
                    break;
                case CompanionStage.BriarfordWait:
                    NiaPosition = MoveCompanion(NiaPosition,
                        BriarfordNia, EscortSpeed * dt);
                    MarenPosition = MoveCompanion(MarenPosition,
                        BriarfordMaren, EscortSpeed * dt);
                    break;
                default:
                    break; // waiting stages hold their anchors
            }
        }

        // ---- Scene gates (bootstrap queues only when true) ----

        /// <summary>Meet: on the road, after the first fight, near
        /// the staged companions. Never in the sanctuary (the lines
        /// send everyone TO the sanctuary), never before the fight
        /// beat that precedes it in the spine.</summary>
        public static bool ShouldFireMeet(DialogueSession session,
            string zoneId, Vec2 elyra)
        {
            return session != null && !session.IsOpen
                && !session.HasSeen("meet_nia_maren")
                && session.HasSeen("first_combat")
                && zoneId == "approach"
                && (elyra - RoadMeetCentre).Length <= MeetRadius;
        }

        /// <summary>Companions present for a sanctuary scene
        /// (resonance/naming): they have finished the escort and
        /// wait at the shrine markers (SanctuaryWait - also where
        /// a meet-seen recovery save stages them, so recovery
        /// never waits on a walk that already happened), or, in
        /// follow recovery (remnant already broken with the
        /// sanctuary beats still owed), both have actually
        /// reached Elyra, same 4.0 radius as the outro gate.
        /// Follow catch-up (far/stuck teleport) guarantees the
        /// second branch opens, so neither branch soft-locks.
        /// Elyra outrunning the escort up the stairs therefore
        /// holds the unlock and both scenes until Nia/Maren
        /// arrive - they are the speakers, they must be there.</summary>
        public static bool CompanionsPresentForSanctuaryScene(
            Chapter1Staging staging, Vec2 elyra)
        {
            if (staging == null) return false;
            if (staging.Stage == CompanionStage.SanctuaryWait)
                return true;
            return staging.Stage == CompanionStage.FollowToBriarford
                && (staging.NiaPosition - elyra).Length
                    <= OutroCompanionRadius
                && (staging.MarenPosition - elyra).Length
                    <= OutroCompanionRadius;
        }

        /// <summary>Mechanical shrine unlock gate: Dawnbrand
        /// resonance may be granted only after the road meet has
        /// played (spine: meet -> sanctuary/Dawnbrand) and the
        /// companions are present (above). Standing at the shrine
        /// before the meet, or ahead of the escort, grants
        /// nothing - no flag, no skill, no causeway gate -
        /// however she got there (branch, shortcut, drop, sprint).
        /// ElyraController checks proximity every tick, so waiting
        /// at the shrine grants the moment the escort arrives.
        /// The bootstrap feeds this verdict in as its
        /// ResonanceGate, so the unlock and the scene below share
        /// one spine order. A null session (dialogue failed to
        /// load) never opens the gate here; the bootstrap's
        /// degraded-mode bypass is the only exception and is
        /// explicit there.</summary>
        public static bool ResonanceUnlockAllowed(
            DialogueSession session, Chapter1Staging staging,
            Vec2 elyra, bool hasResonance)
        {
            return session != null && !hasResonance
                && session.HasSeen("meet_nia_maren")
                && CompanionsPresentForSanctuaryScene(staging, elyra);
        }

        /// <summary>Resonance scene: at the sanctuary, meet already
        /// played, shrine resonance actually granted, companions
        /// present. The mechanical grant is gated on the same
        /// meet + presence (ResonanceUnlockAllowed), so scene and
        /// unlock can no longer split out of order or ahead of
        /// the escort.</summary>
        public static bool ShouldFireResonance(DialogueSession session,
            Chapter1Staging staging, string zoneId, Vec2 elyra,
            bool hasResonance)
        {
            return session != null && !session.IsOpen
                && !session.HasSeen("sanctuary_resonance")
                && session.HasSeen("meet_nia_maren")
                && hasResonance
                && zoneId == "sanctuary"
                && CompanionsPresentForSanctuaryScene(staging, elyra);
        }

        /// <summary>Naming: at the sanctuary after the resonance
        /// scene, companions present (bootstrap queues it directly
        /// behind resonance when both are owed; this gate covers
        /// quit-mid-naming recovery).</summary>
        public static bool ShouldFireNaming(DialogueSession session,
            Chapter1Staging staging, string zoneId, Vec2 elyra)
        {
            return session != null && !session.IsOpen
                && !session.HasSeen("name_accept")
                && session.HasSeen("sanctuary_resonance")
                && zoneId == "sanctuary"
                && CompanionsPresentForSanctuaryScene(staging, elyra);
        }

        /// <summary>Boss intro: clearing, naming done (Maren calls
        /// her Elyra), companions arrived at the clearing edge AND
        /// within voice/frame distance of Elyra (above), boss
        /// alive and not yet engaged, Elyra at the arena read.
        /// Entering the clearing early / from a branch fires nothing.</summary>
        public static bool ShouldFireBossIntro(DialogueSession session,
            Chapter1Staging staging, string zoneId, Vec2 elyra,
            Vec2 bossPosition, bool bossAlive, bool bossEngaged)
        {
            return session != null && !session.IsOpen
                && staging != null && staging.AtClearingEdge
                && !session.HasSeen("remnant_boss_intro")
                && session.HasSeen("name_accept")
                && zoneId == "clearing"
                && bossAlive && !bossEngaged
                && (elyra - bossPosition).Length <= BossIntroRadius
                && (staging.NiaPosition - elyra).Length
                    <= BossIntroCompanionRadius
                && (staging.MarenPosition - elyra).Length
                    <= BossIntroCompanionRadius;
        }

        /// <summary>Meal/close speakers present: Nia/Maren have
        /// actually reached Elyra at Alba (same 4.0 radius as the
        /// outro gate). The interior cutaway alcove is staged at
        /// marker_alba and the Briarford anchors sit inside its
        /// floor footprint, but Elyra can reach Alba's 1.4 interact
        /// radius while the follow escort is still walking - the
        /// meal must not start with its speakers off-screen.
        /// Follow catch-up (far/stuck teleport onto a free spot)
        /// guarantees arrival, so holding cannot soft-lock; the
        /// chained close inherits presence from the meal.</summary>
        public static bool CompanionsPresentForAlbaScene(
            Chapter1Staging staging, Vec2 elyra)
        {
            return staging != null
                && (staging.NiaPosition - elyra).Length
                    <= OutroCompanionRadius
                && (staging.MarenPosition - elyra).Length
                    <= OutroCompanionRadius;
        }

        /// <summary>Boss outro: in the clearing after the fall, once
        /// Nia/Maren have actually reached Elyra. Supersedes an
        /// unseen intro (boss charged before it could play); never
        /// fires after the meal, so a late return cannot replay the
        /// beats out of order.</summary>
        public static bool ShouldFireBossOutro(DialogueSession session,
            Chapter1Staging staging, string zoneId, Vec2 elyra,
            bool bossDead)
        {
            return session != null && !session.IsOpen
                && staging != null
                && !session.HasSeen("remnant_boss_outro")
                && !session.HasSeen("first_meal")
                && session.HasSeen("name_accept")
                && zoneId == "clearing" && bossDead
                && (staging.NiaPosition - elyra).Length
                    <= OutroCompanionRadius
                && (staging.MarenPosition - elyra).Length
                    <= OutroCompanionRadius;
        }

        /// <summary>Zone a trigger's speakers are staged in, for
        /// filtering boot recovery: an owed scene only re-queues at
        /// boot when Elyra is already where it plays; otherwise the
        /// per-frame gates above fire it when she arrives there.
        /// "" = no fixed staging zone.</summary>
        public static string StagingZoneForTrigger(string triggerId)
        {
            switch (triggerId)
            {
                case "meet_nia_maren": return "approach";
                case "sanctuary_resonance":
                case "name_accept": return "sanctuary";
                case "remnant_boss_intro":
                case "remnant_boss_outro": return "clearing";
                case "first_meal":
                case "chapter1_close": return AlbaInteraction.ZoneId;
                default: return "";
            }
        }

        // ---- Movement internals ----

        private void BeginEscortToSanctuary()
        {
            Stage = CompanionStage.EscortToSanctuary;
            // South around the stair side-walls to the stair foot,
            // up the corridor (x14-16), then to the shrine markers.
            SetPath(_niaPath, ref _niaStep,
                new Vec2(12.6f, 3.6f), new Vec2(14.5f, 3.9f),
                new Vec2(14.5f, 8.8f), SanctuaryNia);
            SetPath(_marenPath, ref _marenStep,
                new Vec2(13.2f, 3.8f), new Vec2(15.4f, 4.2f),
                new Vec2(15.4f, 8.8f), SanctuaryMaren);
        }

        private void BeginEscortToClearing()
        {
            Stage = CompanionStage.EscortToClearing;
            // West through the (now open) resonance gate, along the
            // causeway north lane clear of the causeway column
            // (x5-5.7, y15.6-16.3), up the clearing stairs corridor
            // (x0-2.4), then split to the clearing-edge anchors.
            // Final leg detours north of banner_clear_south_a
            // (-1.8,23.2): the straight y=23.6 line foot-box
            // clips its banner pole now escort steps resolve
            // through collision.
            SetPath(_niaPath, ref _niaStep,
                new Vec2(13f, 13f), new Vec2(10.8f, 16.2f),
                new Vec2(1.2f, 17.2f), new Vec2(1.2f, 23.6f),
                new Vec2(-1.65f, 24.35f), ClearingNia);
            SetPath(_marenPath, ref _marenStep,
                new Vec2(16f, 13.8f), new Vec2(11f, 15.8f),
                new Vec2(1.9f, 16.9f), new Vec2(1.9f, 23.6f),
                ClearingMaren);
        }

        private static void SetPath(List<Vec2> path, ref int step,
            params Vec2[] points)
        {
            path.Clear();
            for (int i = 0; i < points.Length; i++) path.Add(points[i]);
            step = 0;
        }

        /// <summary>Walk both escort paths; true when both arrived.</summary>
        private bool WalkPaths(float dt)
        {
            float budget = EscortSpeed * dt;
            NiaPosition = WalkPath(NiaPosition, _niaPath,
                ref _niaStep, budget, dt,
                ref _niaEscortStuckSeconds);
            MarenPosition = WalkPath(MarenPosition, _marenPath,
                ref _marenStep, budget, dt,
                ref _marenEscortStuckSeconds);
            return _niaStep >= _niaPath.Count
                && _marenStep >= _marenPath.Count;
        }

        private Vec2 WalkPath(Vec2 pos, List<Vec2> path,
            ref int step, float budget, float dt,
            ref float stuckSeconds)
        {
            while (step < path.Count && budget > 0f)
            {
                float dist = (path[step] - pos).Length;
                float want = dist < budget ? dist : budget;
                // Same foot-box collision + no-climb rule as
                // follow/Elyra: an escort step slides along a
                // wall instead of clipping through it (the old
                // straight-line walk cut corners whenever the
                // start was displaced from the authored line).
                Vec2 moved = MoveCompanion(pos, path[step], want);
                float got = (moved - pos).Length;
                if (got < want * 0.25f && dist > 0.15f)
                {
                    // Geometry-stuck on this waypoint: after the
                    // follow stuck budget, skip it - the next
                    // authored point is past the obstruction, and
                    // holding here would soft-lock the scene gate
                    // this escort feeds.
                    stuckSeconds += dt;
                    if (stuckSeconds
                        >= FollowStuckTeleportSeconds
                        && step < path.Count - 1)
                    {
                        // Intermediate waypoint only: skipping the
                        // final anchor would complete the stage at
                        // the wrong place and strand the speakers.
                        stuckSeconds = 0f;
                        step++;
                        continue;
                    }
                    if (stuckSeconds
                        >= FollowStuckTeleportSeconds)
                        stuckSeconds = 0f;
                    return moved;
                }
                stuckSeconds = 0f;
                pos = moved;
                budget -= want;
                if (dist <= want + 0.001f) step++;
                else budget = 0f;
            }
            return pos;
        }

        private void Follow(float dt, Vec2 elyra, string elyraZone)
        {
            // Near Alba they take their meal places beside her;
            // otherwise they trail Elyra at story distance.
            bool atAlba = elyraZone == AlbaInteraction.ZoneId
                && (elyra - AlbaAnchor).Length <= 8f;
            Vec2 niaTarget = atAlba ? BriarfordNia
                : elyra + new Vec2(-1.1f, -0.9f);
            Vec2 marenTarget = atAlba ? BriarfordMaren
                : elyra + new Vec2(1.1f, -0.9f);
            NiaPosition = FollowStep(NiaPosition, niaTarget, elyra,
                dt, ref _niaStuckSeconds);
            MarenPosition = FollowStep(MarenPosition, marenTarget,
                elyra, dt, ref _marenStuckSeconds);
        }

        private Vec2 FollowStep(Vec2 pos, Vec2 target, Vec2 elyra,
            float dt, ref float stuckSeconds)
        {
            float dist = (target - pos).Length;
            if (dist > FollowTeleportDistance && IsFreeSpot(target))
            {
                stuckSeconds = 0f;
                return target; // far off-screen catch-up, never seen
            }
            if (dist <= 0.15f)
            {
                stuckSeconds = 0f;
                return pos;
            }
            float speed = dist * 1.4f;
            if (speed < 3.4f) speed = 3.4f;
            if (speed > 6.5f) speed = 6.5f; // outruns Elyra's run
            float step = speed * dt;
            Vec2 moved = MoveCompanion(pos, target, step);
            // Geometry-stuck: intended a real step, collision let
            // through almost none of it. Only a separation that
            // would hold a scene gate shut (beyond outro range)
            // earns the catch-up teleport, and only onto a free
            // spot; beside Elyra they wait at the wall face.
            float intended = dist < step ? dist : step;
            if ((moved - pos).Length < intended * 0.25f
                && (elyra - pos).Length > OutroCompanionRadius)
            {
                stuckSeconds += dt;
                if (stuckSeconds >= FollowStuckTeleportSeconds
                    && IsFreeSpot(target))
                {
                    stuckSeconds = 0f;
                    return target;
                }
            }
            else stuckSeconds = 0f;
            return moved;
        }

        /// <summary>One follow/wait step resolved like Elyra's:
        /// foot-box collision with axis slide, height gained only
        /// on stairs (a terrace edge is a one-way drop, never a
        /// climb through the retaining wall). Without supplied
        /// world rules this is the old straight-line step.</summary>
        private Vec2 MoveCompanion(Vec2 pos, Vec2 target,
            float maxStep)
        {
            Vec2 desired = MoveToward(pos, target, maxStep);
            if (_collision == null) return desired;
            Vec2 delta = desired - pos;
            if (delta.LengthSquared < 1e-10f) return pos;
            int band = _heightField != null
                ? _heightField.BandAt(pos) : 0;
            Vec2 moved = _collision.Move(pos, delta, band);
            if (_heightField != null
                && _heightField.HeightAt(moved)
                    > _heightField.HeightAt(pos) + 0.1f
                && !_heightField.IsOnStair(moved))
            {
                float fromHeight = _heightField.HeightAt(pos);
                Vec2 slideX = _collision.Move(pos,
                    new Vec2(delta.X, 0f), band);
                Vec2 slideY = _collision.Move(pos,
                    new Vec2(0f, delta.Y), band);
                moved = _heightField.HeightAt(slideX)
                        <= fromHeight + 0.1f
                    ? slideX
                    : (_heightField.HeightAt(slideY)
                            <= fromHeight + 0.1f
                        ? slideY : pos);
            }
            return moved;
        }

        /// <summary>Catch-up landing spot must itself be standable:
        /// never teleport a companion inside a wall Elyra is
        /// hugging (her follow offset can sit inside one).</summary>
        private bool IsFreeSpot(Vec2 spot)
        {
            if (_collision == null) return true;
            int band = _heightField != null
                ? _heightField.BandAt(spot) : 0;
            return _collision.IsFree(spot, band);
        }

        private static Vec2 MoveToward(Vec2 pos, Vec2 target,
            float maxStep)
        {
            Vec2 delta = target - pos;
            float dist = delta.Length;
            if (dist <= maxStep || dist <= 1e-6f) return target;
            return pos + delta * (maxStep / dist);
        }
    }
}
