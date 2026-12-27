using System;
using System.Collections.Generic;
using System.IO;
using Eclipsia.Core;
using Eclipsia.Core.Combat;
using Eclipsia.Core.Difficulty;
using Eclipsia.Core.Save;
using Eclipsia.Data;
using Eclipsia.Gameplay;
using Eclipsia.Gameplay.Combat;
using Eclipsia.Gameplay.Content;
using Eclipsia.Gameplay.Dialogue;
using Eclipsia.Gameplay.Enemies;
using Eclipsia.Gameplay.Performance;
using Eclipsia.Core.Streaming;
using Eclipsia.Gameplay.Sanctuary;
using Eclipsia.Gameplay.Streaming;
using Eclipsia.Presentation.Dialogue;
using Eclipsia.Presentation.Environment;
using Eclipsia.Presentation.Feel;
using Eclipsia.Presentation.Hud;
using UnityEngine;
using UnityEngine.InputSystem;

namespace Eclipsia.Presentation
{
    /// <summary>
    /// Scene entry point + integrator: builds the Gate 1A greybox from
    /// authored data and drives the whole combat loop at 60 Hz -
    /// buffered input (touch + keyboard/gamepad, 200 ms, priority
    /// dash > ultimate > form > skill > basic) -> CombatLoop (crystal
    /// forms CF-2: Dual Blades basic chain + Dawnbrand in Gate 1A,
    /// Sword/Scythe/ultimates locked with reasons, morph switching,
    /// dash i-frames, hitstop freeze) ->
    /// movement -> enemy pack (tokens, burn/mark ticking, death/
    /// rewards, leash reset) -> remnant boss (phases, <=3 telegraphs,
    /// clearing arena band 2) -> HUD (HP/repair/ult, cooldowns + locked
    /// icons, boss bar, objective). Candidate art only; no placeholders.
    ///
    /// Save wiring (ticket A): GameSaveSession loads the newest valid
    /// autosave/manual save before the loop is built (level, unlocks,
    /// sanctuary, resonance/gate, safe position, boss-cleared all
    /// restore), and autosaves only at safe boundaries - sanctuary
    /// rest, shrine resonance, death respawn, boss clear, pause/quit
    /// while safe. A newer-schema or all-corrupt save blocks writes
    /// and applies nothing until a menu can offer update/new-game;
    /// editor edit-mode (screenshot tool) never touches saves.
    ///
    /// Line of sight (ticket A): per-enemy eye-line perception (a
    /// packmate behind a wall does not aggro), enemy/boss strikes
    /// wall-clipped at resolve (WallStopped, telegraph drawn shortened
    /// to the blocking wall). Boss pools are exempt - the hazard is
    /// placed at Elyra's snapshot position; leaving it is the answer.
    ///
    /// Chapter 1 + difficulty wiring (integrator, Ticket B hooks): the
    /// Chapter1Slice chain drives the HUD objective / boss name /
    /// dialogue label ID (zone entry, shrine resonance, boss
    /// death; death never regresses it), and DifficultySelection prices
    /// strikes at resolve (band-capped, same-tick melt guard), windups
    /// at telegraph begin (floor-held), enemy/boss HP at spawn/reset,
    /// attack tokens (Ch.1 always 1) and Elyra's damage/soft-aim.
    /// Pending difficulty changes apply only at encounter boundaries
    /// (sanctuary rest, resonance, respawn, encounter cleared, boss
    /// clear). CurrentStepId + difficulty persist via GameSaveSession.
    /// No settings UI yet: selection restores from save, default
    /// Standard; presets are still pending Neonyne's decision.
    ///
    /// Honest greybox limits: no enemy-vs-prop collision (brains can
    /// be shoved into props; LOS endpoint-inside exemption covers
    /// their strikes), Elyra's own attacks are not wall-clipped yet
    /// (enemy/boss only, per ticket), the boss still decides attacks
    /// without LOS (pools keep pressure behind pillars), no enemy
    /// projectiles for Cinder to clear yet.
    /// </summary>
    public sealed class GreyboxBootstrap : MonoBehaviour
    {
        private const int ElyraLevel = 1;
        private const float PlayerRadius = 0.3f; // foot radius (metrics)

        private ElyraController _elyra;
        private TouchHud _hud;
        private GreyboxCamera _camera;
        private CombatLoop _loop;
        private readonly List<EnemyEncounter> _encounters =
            new List<EnemyEncounter>();
        private BossRemnant _boss;
        private SanctuaryService _sanctuary;
        private StreamingDirector _streaming;
        private LevelDef _level;
        private HeightField _heightField;
        private CollisionWorld _collision;
        private LineOfSightWorld _los;
        private GameSaveSession _save;
        private Chapter1Slice _chapter1;
        private DialogueSession _dialogue;
        private DialogueBox _dialogueBox;
        private Vec2 _albaPosition;
        private bool _albaFound;
        private bool _albaHintLogged;
        // Ch.1 companion staging (Chapter1Staging owns anchors,
        // escort/follow movement and scene gates; these are only
        // the runtime views replacing the static sanctuary markers).
        private Chapter1Staging _staging;
        private SpriteRenderer _niaView;
        private SpriteRenderer _marenView;
        private SpriteRenderer _niaShadow;
        private SpriteRenderer _marenShadow;
        private float _staticMarkerHideTimer;
        private DifficultySelection _difficulty;
        private string _dialogueLabel = "";
        private string _lastZoneId = "";
        private bool _encounterWasCleared;
        private double _sameTickStrikePercent; // melt guard accumulator
        private Func<EnemyBrain, EnemyPerception> _perceptionFor;
        private float _playtimeSeconds;
        private bool _bossClearAutosaved;
        private bool _saveBlockedLogged;
        private IElyraInputSource _input;
        // CF-2 candidate crystal-form visual (white shards, element
        // edge glow only; candidate, not final).
        private Transform _formVisualRoot;
        private SpriteRenderer _formEdge;
        private SpriteRenderer _formCrystal;
        private readonly List<EnemyView> _enemyViews = new List<EnemyView>();
        private readonly List<IAttackTarget> _targets = new List<IAttackTarget>();
        private readonly List<SpriteRenderer> _bossTelegraphViews =
            new List<SpriteRenderer>();
        private float _simAccumulator;
        private bool _inSanctuary;
        // VFX flipbook view (slash/dawnbrand; sheets NOT final - re-QC
        // FAIL, fix running - structure only) + final audio/shrine hooks.
        private SpriteRenderer _vfxSr;
        private string _vfxSheet = "";
        private int _vfxRow;
        private float _vfxStart;
        private int _slashRow;
        private int _deathTicksLeft;
        // Performance wiring: pool host (cell prop/shadow nodes),
        // frame stats + FrameTimingManager capture, quality ladder
        // (120 -> 60 -> 40 panel-divisor caps, render scale first;
        // sim/input/telegraph fairness never degrade). Ladder
        // auto-steps only on mobile from CPU work time, never from
        // the vsync interval and never in the editor.
        private PerformancePoolHost _poolHost;
        private FrameTimingCapture _frameTiming;
        private QualityLadder _qualityLadder;
        private readonly FrameStats _frameStats = new FrameStats(7200);
        private bool _dialogueFpsCapped;
        private int _dialogueFpsCap = 60; // panel divisor (45 on 90 Hz)
        // Sanctuary POIs cached at Awake (CurrentSanctuaryId runs
        // per tick; previously scanned every POI + a service lookup).
        private readonly List<PoiDef> _sanctuaryPois = new List<PoiDef>();
        private readonly List<float> _sanctuaryRadii = new List<float>();
        // OW-3 fast travel: menu catalogue (authored POI names) +
        // pending streaming-gated teleport. TryFastTravel is only
        // called at commit, so an aborted wait mutates nothing.
        private readonly List<SanctuaryCatalogueEntry>
            _sanctuaryCatalogue = new List<SanctuaryCatalogueEntry>();
        private string _pendingTravelTo = "";
        private float _pendingTravelDeadline;
        private readonly List<CellCoord> _travelPins =
            new List<CellCoord>();
        // Game feel (presentation only): shake/flash/banners/numbers/
        // fades + AV sync cues, priced by GameFeelRules canon bands.
        private GameFeelDirector _feel;
        private PauseMenu _pauseMenu;
        private ElyraSprite _elyraSprite;
        private float _bossFlashUntil;
        private readonly List<string> _packIds =
            new List<string>();
        private bool _bossWasEngaged;
        private int _bossPhaseSeen = 1;
        private double _bossLastHp = -1.0;
        private bool _dawnbrandWasReady;
        // Audio-wiring observation state (presentation only; every
        // cue below keys off a real sim/HUD state edge, never an
        // invented event): last basic swing heard, dash-end edge,
        // low-HP warn latch, combat-stem aggro hold (hysteresis
        // the ProductionAudio.SetCombatLayer contract leaves to
        // the caller), Alba companion-wait log latch.
        private int _audioSwingIdSeen = -1;
        private bool _wasDashing;
        private bool _lowHpWarned;
        private float _combatLayerHoldUntil;
        private bool _albaCompanionWaitLogged;
        private readonly HashSet<BossTelegraph> _bossTelegraphsSeen =
            new HashSet<BossTelegraph>();

        private sealed class EnemyView
        {
            public EnemyActor Actor;
            public Transform Root;
            public SpriteRenderer Body;
            public Transform TelegraphRoot;
            public SpriteRenderer Telegraph;
            public Color BaseColour;
            public double LastHp;
            public float FlashUntil;
            public bool WasTelegraphing;
            public EnemyState LastState; // alert-cue edge (audio)
            public int LastInterrupts; // stagger-break cue edge (audio)
        }

        private void Awake()
        {
            SetupPerformance();

            // Bigger West map greybox (Neonyne 2026-12-26): Gate 1A
            // opening embedded in a 128x128 region, 16 streaming cells.
            // Candidate staging; Gate 1A scope/verdict unchanged.
            _level = WestMapLevel.Build();
            List<string> errors = LevelGraphValidator.Validate(_level);
            for (int i = 0; i < errors.Count; i++)
                Debug.LogError("[Gate1A] Level validation: " + errors[i]);
            if (errors.Count == 0)
                Debug.Log("[WestMap] Level graph OK: crater -> sanctuary -> clearing + villages/roads, resonance gate ordered.");

            var worldRoot = new GameObject("GreyboxWorld");
            // This scene (GreyboxGate1A) is the persistent base scene:
            // Elyra, camera, HUD, managers and global collision live
            // here and are never unloaded. Cell visuals stream per 32u
            // cell additively on top of it (Addressables proof loader;
            // cells without a built Addressable scene, or a missing
            // catalog, fall back to WestCellLoader activation — see
            // Docs/ADDRESSABLES-PROOF.md).
            GreyboxLevelBuilder.BuiltLevel built =
                GreyboxLevelBuilder.BuildGlobalRules(_level);
            var cells = CellPartition.Partition(_level, 32f);
            List<string> cellErrors = CellPartition.Validate(_level, cells);
            for (int i = 0; i < cellErrors.Count; i++)
                Debug.LogError("[WestMap] Cell partition: " + cellErrors[i]);
            Debug.Log("[WestMap] " + cells.Count + " streaming cells, "
                      + _level.Zones.Count + " zones, " + _level.Pois.Count
                      + " POIs (candidate level).");
            _streaming = gameObject.AddComponent<StreamingDirector>();
            _streaming.Configure(new AddressableCellLoaderCore(
                new AddressablesCellSceneBackend(),
                new WestCellLoader(cells, worldRoot.transform, _level.Zones),
                new HashSet<CellCoord>(cells.Keys),
                delegate(string message) { Debug.LogWarning(message); }));
            _heightField = built.HeightField;
            _collision = built.Collision;
            _los = LevelLineOfSight.Build(_level);

            // Save first: level/unlocks/sanctuary/restore all read it.
            _save = LoadSaveSession();
            _difficulty = _save.RestoreDifficulty();
            _chapter1 = new Chapter1Slice();
            string restoredStep = _save.RestoreChapter1(_chapter1);
            List<string> chapterErrors = Chapter1Content.Validate(_level);
            for (int i = 0; i < chapterErrors.Count; i++)
                Debug.LogError("[Gate1A] Chapter1 content: " + chapterErrors[i]);
            Debug.Log("[Gate1A] Chapter1 step: " + restoredStep
                + " | difficulty: " + _difficulty.ActiveLabel
                + " (" + DifficultyPresets.Describe(_difficulty.ActiveLabel) + ")");
            int elyraLevel = _save.HasLoadedSave
                ? ElyraStats.ClampLevel(_save.Data.PlayerLevel)
                : ElyraLevel;
            _loop = new CombatLoop(elyraLevel, _difficulty);
            _save.ApplyUnlocks(_loop);
            _sanctuary = new SanctuaryService();
            _sanctuary.Register(new SanctuaryDef(
                SanctuaryService.Gate1ASanctuaryId, "western_battlefield",
                new Vec2(16f, 11f)) { Radius = 3f });
            // Menu name is the authored POI name; the POI id
            // (sanctuary_awakening) is not the service id.
            _sanctuaryCatalogue.Add(new SanctuaryCatalogueEntry(
                SanctuaryService.Gate1ASanctuaryId,
                "First Sanctuary", "West"));
            for (int i = 0; i < _level.Pois.Count; i++)
            {
                PoiDef poi = _level.Pois[i];
                if (poi.Kind != "sanctuary" || poi.Id == "sanctuary_awakening")
                    continue;
                _sanctuary.Register(new SanctuaryDef(
                    poi.Id, WestMapLevel.RegionId, poi.Position) { Radius = 3f });
                // Cache for the per-tick CurrentSanctuaryId check,
                // with the authored SanctuaryDef radius.
                SanctuaryDef def;
                _sanctuaryPois.Add(poi);
                _sanctuaryRadii.Add(_sanctuary.TryGet(poi.Id, out def)
                    ? def.Radius : 3f);
                _sanctuaryCatalogue.Add(new SanctuaryCatalogueEntry(
                    poi.Id, poi.Name, "West"));
            }
            if (_save.HasLoadedSave) _sanctuary.LoadFromSave(_save.Data);

            _elyra = BuildElyra();
            _elyraSprite =
                _elyra.GetComponentInChildren<ElyraSprite>();
            BuildFormVisual(_elyra.transform);
            BuildVfxView();
            if (Application.isPlaying)
            {
                ProductionAudio.Ensure(transform);
                ProductionAudio.PlayMusic("music_west_explore_stem");
                ProductionAudio.PlayAmbience("amb_battlefield_loop");
            }
            _elyra.Initialise(_level, built.Collision, built.HeightField);
            _elyra.DrivenExternally = true;
            _elyra.ResonanceGranted += OnResonanceGranted;
            ApplyLoadedSave();
            if (_streaming != null)
                _streaming.GroundPositionProvider = () => _elyra.GroundPosition;
            _perceptionFor = PerceptionFor;

            _hud = new GameObject("TouchHud").AddComponent<TouchHud>();
            _input = new CompositeInputSource(_hud, new InputSystemAdapter());
            BuildDialogue();
            // Mechanical shrine unlock shares the scene's spine
            // order: no Dawnbrand flag/skill/gate before the road
            // meet has played and the companions have arrived at
            // the shrine, however fast Elyra reached it (the
            // lambda reads _staging live; BuildCompanions below
            // stages them before the first tick).
            // Degraded mode only: if dialogue failed to load the
            // meet can never be seen, so proximity grants as before
            // rather than soft-locking the causeway.
            _elyra.ResonanceGate = () => _dialogue == null
                || Chapter1Staging.ResonanceUnlockAllowed(
                    _dialogue, _staging, _elyra.GroundPosition,
                    _elyra.HasResonance);

            BuildEncounters();
            BuildBoss();
            BuildCompanions();
            _encounterWasCleared = AllEncountersCleared();
            ConsumeDialogueLabel();
            // Chapter 1 opening scene, fresh chain only: a restored
            // save past awakening never replays the wake even if its
            // seen-flags predate dialogue wiring. first_combat is NOT
            // queued here - it fires on the first enemy engagement
            // (QueueFirstCombatDialogue), so the fight scene plays at
            // the fight, not at boot.
            if (_chapter1.CurrentStepId == "ch1_awakening")
                QueueDialogue("game_start");
            // Boot recovery: resonance/boss-clear autosaves land
            // before their scenes queue, so quitting mid-naming or
            // mid-outro left those beats unseen with nothing to
            // re-queue them. Re-queue what the world state proves is
            // owed, in canon order (meal/close recover at Alba) -
            // but only where the speakers are staged: an owed meet
            // must not play at the sanctuary, nor the outro wherever
            // Elyra respawned. Sanctuary beats additionally need
            // the companions present (same gate as the per-frame
            // scenes): a follow-recovery save respawning at the
            // shrine must not play resonance/naming to an empty
            // terrace - held beats fire from QueueStagingDialogue
            // once the companions reach her. Scenes owed elsewhere
            // likewise fire from the per-frame staging gates when
            // she arrives there.
            List<string> owed = Chapter1Dialogue.RecoveryTriggers(
                _dialogue, _elyra.HasResonance, _save.IsBossCleared);
            for (int i = 0; i < owed.Count; i++)
            {
                string stagedZone =
                    Chapter1Staging.StagingZoneForTrigger(owed[i]);
                bool sanctuaryBeat = owed[i] == "sanctuary_resonance"
                    || owed[i] == "name_accept";
                bool speakersPresent = !sanctuaryBeat
                    || Chapter1Staging
                        .CompanionsPresentForSanctuaryScene(
                            _staging, _elyra.GroundPosition);
                if ((stagedZone == ""
                        || stagedZone == _elyra.CurrentZoneId)
                    && speakersPresent)
                    QueueDialogue(owed[i]);
                else
                    Debug.Log("[Gate1A] Dialogue recovery held: "
                        + owed[i] + " plays in " + stagedZone
                        + ", Elyra is in " + _elyra.CurrentZoneId
                        + (speakersPresent ? "."
                            : ", companions not present yet."));
            }
            if (_save.IsBossCleared)
            {
                _boss.MarkClearedFromSave();
                _bossClearAutosaved = true; // already persisted; no boot write
                Debug.Log("[Gate1A] Save restore: remnant already broken.");
            }
            PushHudState();
            Debug.Log("[Gate1A] Combat wired: Dual Blades chain + dash i-frames live, "
                      + "Dawnbrand locked until shrine resonance, "
                      + "Sword/Scythe/ultimates locked (later chapters), "
                      + "Form button hidden until a second form unlocks.");

            Camera cam = Camera.main;
            if (cam == null)
            {
                var camGo = new GameObject("Main Camera");
                camGo.tag = "MainCamera";
                cam = camGo.AddComponent<Camera>();
            }
            _camera = cam.GetComponent<GreyboxCamera>();
            if (_camera == null) _camera = cam.gameObject.AddComponent<GreyboxCamera>();
            // Dynamic resolution is the ladder's first lever (game
            // view scales, UI stays native). Built-in RP: camera
            // opt-in + ScalableBufferManager in ApplyQualityStep.
            cam.allowDynamicResolution = true;
            _camera.Initialise(_elyra, built.RenderBounds);
            _feel = gameObject.AddComponent<GameFeelDirector>();
            _feel.Initialise(_camera); // boot fade-in transition
            // Depth layers (background ruins/mist + foreground edge
            // occluders, parallax) so the greybox never reads flat.
            if (GetComponent<DepthLayers>() == null)
                gameObject.AddComponent<DepthLayers>();
            // Ch1 candidate integrator: HD candidate placements,
            // Alba interior cutaway + night close, ambient VFX,
            // map/card UI, zone/footstep audio hooks (candidates,
            // QC decides final; see Docs/CH1-CANDIDATE-INTEGRATION.md).
            CandidateIntegrationView candidateView =
                GetComponent<CandidateIntegrationView>();
            if (candidateView == null)
                candidateView =
                    gameObject.AddComponent<CandidateIntegrationView>();
            candidateView.ClearedPacksProvider = ClearedPackIds;
            _pauseMenu = gameObject.AddComponent<PauseMenu>();
            _pauseMenu.Bind(_hud, _feel);
            _pauseMenu.FastTravelRequested = RequestFastTravel;
        }

        /// <summary>Performance budgets/pooling/frame-stats/ladder
        /// wiring. Pool prewarm happens here, at the load boundary,
        /// never mid-combat. Edit-mode capture creates no pools and
        /// never steps the ladder.</summary>
        private void SetupPerformance()
        {
            int panelHz = Mathf.RoundToInt(
                (float)Screen.currentResolution.refreshRateRatio.value);
            if (panelHz <= 0) panelHz = 120; // POCO target; divisor caps stay safe
            _qualityLadder = new QualityLadder(panelHz);
            int[] caps = QualityLadder.FpsCapLadder(panelHz);
            _dialogueFpsCap = caps.Length > 1
                ? System.Math.Min(60, caps[1] == 45 ? 45 : 60)
                : caps[0];
            if (_dialogueFpsCap > caps[0]) _dialogueFpsCap = caps[0];
            Application.targetFrameRate = _qualityLadder.CurrentFpsCap;
            if (!Application.isPlaying) return;
            _poolHost = gameObject.AddComponent<PerformancePoolHost>();
            GreyboxLevelBuilder.SetPoolHost(_poolHost);
            _poolHost.PrewarmAll();
            _frameTiming = gameObject.AddComponent<FrameTimingCapture>();
            Debug.Log("[Perf] panel " + panelHz + " Hz, fps cap "
                + _qualityLadder.CurrentFpsCap + " (ladder "
                + string.Join("->", QualityLadder.FpsCapLadder(panelHz))
                + "), pools prewarmed sprite "
                + _poolHost.SpriteNodes.CountInactive + " mesh "
                + _poolHost.MeshNodes.CountInactive
                + ", budgets: active renderers <= "
                + PerformanceBudgets.MaxActiveRenderers
                + ", resident built cells <= "
                + PerformanceBudgets.MaxResidentBuiltCells
                + ", cell build slice "
                + PerformanceBudgets.CellBuildNodesPerFrame + " work/tick.");
        }

        /// <summary>Apply the ladder's current step: render scale
        /// (GPU-bound lever), then cosmetic caps (no particle system
        /// yet — cap is recorded for its admission check), shadow/
        /// post steps are no-ops today (blob shadows, no post), FPS
        /// cap last by panel divisor. Sim 60 Hz, input buffer and
        /// telegraph/enemy caps are never touched. Every step logs.</summary>
        private void ApplyQualityStep()
        {
            if (_qualityLadder == null) return;
            float scale = _qualityLadder.CurrentRenderScale;
            ScalableBufferManager.ResizeBuffers(scale, scale);
            if (!_dialogueFpsCapped)
                Application.targetFrameRate = _qualityLadder.CurrentFpsCap;
            Debug.Log("[Perf] quality step " + _qualityLadder.Step
                + ": renderScale " + scale.ToString("0.00")
                + ", fpsCap " + _qualityLadder.CurrentFpsCap
                + ", cosmeticParticleCap " + _qualityLadder.CosmeticParticleCap
                + " (sim " + _qualityLadder.SimHz + " Hz, buffer "
                + _qualityLadder.InputBufferMs + " ms unchanged)"
                + (_frameTiming != null
                    ? " | " + _frameTiming.Summarise(
                        1000f / _qualityLadder.CurrentFpsCap)
                    : ""));
        }

        /// <summary>Per rendered frame: frame-interval stats
        /// (missed-refresh/hitch census) + FrameTimingManager
        /// capture; the ladder observes CPU main-thread work time
        /// on mobile only. Editor/desktop timings never step it.</summary>
        private void ObservePerformance()
        {
            _frameStats.Record(Time.unscaledDeltaTime * 1000f);
            if (_frameTiming == null) return;
            _frameTiming.CaptureFrame();
            if (!Application.isMobilePlatform || !_frameTiming.HasTimings)
                return;
            float cpuMs = _frameTiming.LastCpuMainMs;
            if (cpuMs >= 0f && _qualityLadder.ObserveFrame(cpuMs))
                ApplyQualityStep();
        }

        private void OnDestroy()
        {
            if (_poolHost != null)
                GreyboxLevelBuilder.ClearPoolHost(_poolHost);
        }

        private void OnResonanceGranted()
        {
            // Resonance fires inside SimulateTick, before this tick's
            // FeedChapterZone: feed the sanctuary entry first, or a
            // restore beside the shrine would notify Dawnbrand while
            // the chain still expects SanctuaryReached and the
            // objective would stick on "Resonate" forever.
            FeedChapterZone();
            _loop.Unlock(SkillId.Dawnbrand);
            // Resonance is a harder fact than the chain: if the
            // chain lagged (degraded dialogue, early branch), it
            // reconciles to the causeway instead of sticking on
            // "Resonate" with Dawnbrand already granted.
            if (_chapter1.NotifyDawnbrandResonated()
                || _chapter1.AdvanceToAtLeast("ch1_causeway"))
                OnChapterStepAdvanced("shrine resonance");
            ApplyDifficultyBoundary("shrine resonance");
            // Gate opens for movement and sight together, always.
            _los.SetEnabled(Gate1ALevel.ResonanceGateId, false);
            Debug.Log("[Gate1A] Dawnbrand Arc unlocked by shrine resonance.");
            ShrineStateView.SetAllState("resonance");
            ProductionAudio.Play("sfx_sanctuary_resonance", 0.9f, true);
            if (_feel != null)
            {
                _feel.PlayEvent(FeelEvent.Resonance);
                _feel.ShowBanner("DAWNBRAND",
                    "Crystal shards remember the dawn",
                    (float)GameFeelRules.SanctuaryBannerSeconds,
                    new Color(1f, 0.85f, 0.45f));
            }
            PlayVfx("unlock", 0);
            AutosaveAtSafeBoundary(_elyra.GroundPosition, true, "shrine resonance");
            // Resonance/naming scenes are NOT queued here: the
            // staging gates (QueueStagingDialogue) fire them at the
            // sanctuary after the road meet has played, with
            // Nia/Maren escorted to the shrine markers. The
            // mechanical grant itself is gated on the same meet
            // (ResonanceGate above), so this handler cannot run
            // before it except in dialogue-failed degraded mode.
        }

        private GameSaveSession LoadSaveSession()
        {
            if (Application.isEditor && !Application.isPlaying)
                return GameSaveSession.Disabled(
                    "editor edit-mode: save load/write disabled");
            var store = new SaveStore(
                Path.Combine(Application.persistentDataPath, "saves"));
            GameSaveSession session = GameSaveSession.Load(store);
            string line = "[Gate1A] Save: " + session.State
                + " (" + session.Detail + ").";
            if (session.WritesBlocked) Debug.LogError(line
                + " Progress this session will NOT be saved.");
            else if (session.State == SaveSessionState.LoadedFromBackup)
                Debug.LogWarning(line
                    + " Primary save was unusable; backup restored.");
            else Debug.Log(line);
            return session;
        }

        /// <summary>Apply loaded progress that lives outside the pure
        /// systems: resonance flag + gate (collision and LOS), and the
        /// safe-boundary position. A stored position that is outside
        /// the level or inside a blocker falls back to the sanctuary
        /// respawn, then to level spawn - never a stuck restore.</summary>
        private void ApplyLoadedSave()
        {
            if (!_save.HasLoadedSave) return;
            // Resonance scene / naming seen also proves the grant
            // (legacy save missing the unlock id): without this,
            // staging escorts companions to the clearing and the
            // shrine gate can never open again - a soft-lock.
            if (_save.HasStoryFlag(Gate1ALevel.ResonanceFlag)
                || _save.HasStoryFlag(
                    "dialogue_seen.sanctuary_resonance")
                || _save.HasStoryFlag("dialogue_seen.name_accept")
                || _save.IsBossCleared
                || _loop.IsUnlocked(SkillId.Dawnbrand))
            {
                _elyra.Flags.Add(Gate1ALevel.ResonanceFlag);
                _loop.Unlock(SkillId.Dawnbrand);
                Blocker gate = _collision.Find(Gate1ALevel.ResonanceGateId);
                if (gate != null) gate.Enabled = false;
                _los.SetEnabled(Gate1ALevel.ResonanceGateId, false);
            }
            // remnant_broken restores only from a cleared remnant,
            // never from the flag alone (GameSaveSession strips a
            // legacy entry-granted flag on load): checkpoint gate
            // opens for movement and sight together.
            if (_save.IsBossCleared)
            {
                _elyra.GrantRemnantBroken();
                _los.SetEnabled(WestMapLevel.AldenmereCheckpointGateId, false);
            }

            Vec2 restore = _level.Spawn;
            bool haveRestore = false;
            if (_save.Data.CurrentRegionId == _level.Id)
            {
                var stored = new Vec2((float)_save.Data.PositionX,
                                      (float)_save.Data.PositionY);
                if (_level.GroundBounds.Contains(stored)
                    && _collision.IsFree(stored, _heightField.BandAt(stored)))
                {
                    restore = stored;
                    haveRestore = true;
                }
            }
            SanctuaryDef sanctuary;
            if (!haveRestore
                && _sanctuary.TryGet(_save.Data.LastSanctuaryId, out sanctuary))
            {
                restore = sanctuary.RespawnPoint;
                haveRestore = true;
            }
            if (haveRestore)
            {
                _elyra.Teleport(restore);
                Debug.Log("[Gate1A] Save restore: Elyra at " + restore
                    + ", deaths " + _sanctuary.Deaths + ".");
            }
        }

        /// <summary>Capture + autosave at a moment the caller has
        /// established is safe (rest/resonance/respawn/boss clear).
        /// Never mid-combat: restore teleports Elyra to this position.</summary>
        private void AutosaveAtSafeBoundary(Vec2 safePosition, bool force, string why)
        {
            if (_save == null || _elyra == null || _loop == null) return;
            _save.CaptureProgress(_chapter1, _difficulty);
            _save.CaptureSafeBoundary(_level.Id, safePosition, _sanctuary,
                _loop, _elyra.Flags,
                _boss != null ? _boss.IsDead : _save.IsBossCleared,
                (long)_playtimeSeconds);
            string detail;
            SaveWriteResult result = _save.Autosave(force, out detail);
            if (result == SaveWriteResult.Written)
                Debug.Log("[Gate1A] Autosave (" + why + "): " + detail + ".");
            else if (result == SaveWriteResult.Failed)
                Debug.LogError("[Gate1A] Autosave (" + why + "): " + detail);
            else if (result == SaveWriteResult.Blocked && !_saveBlockedLogged)
            {
                _saveBlockedLogged = true;
                Debug.LogError("[Gate1A] Autosave blocked (" + why + "): "
                    + detail);
            }
            // Throttled is silent: the next boundary writes newer data.
        }

        private void OnApplicationPause(bool paused)
        {
            if (paused) AutosaveIfSafe("pause");
        }

        private void OnApplicationQuit()
        {
            AutosaveIfSafe("quit");
        }

        /// <summary>Backgrounding must not invent a safe boundary:
        /// pause/quit autosaves only from sanctuary, a cleared arena,
        /// or Briarford (rest village, no authored enemies; this is
        /// what persists the first_meal/chapter1_close seen flags).
        /// Mid-field progress since the last boundary is lost if the
        /// process dies - the same contract as death return.</summary>
        private void AutosaveIfSafe(string why)
        {
            if (_elyra == null || _loop == null || _loop.IsDead) return;
            bool safe = CurrentSanctuaryId().Length > 0
                || _elyra.CurrentZoneId == AlbaInteraction.ZoneId
                || (_boss != null && _boss.IsDead
                    && _elyra.CurrentZoneId == "clearing");
            if (safe) AutosaveAtSafeBoundary(_elyra.GroundPosition, true, why);
            else Debug.Log("[Gate1A] " + why
                + " outside a safe boundary; no autosave.");
        }

        /// <summary>Per-enemy perception: PlayerVisible is that brain's
        /// own eye-line to Elyra, so cover breaks aggro/search honestly
        /// per packmate. Range, sanctuary and leash stay the brain's.</summary>
        private EnemyPerception PerceptionFor(EnemyBrain brain)
        {
            return new EnemyPerception
            {
                PlayerPosition = _elyra.GroundPosition,
                PlayerVisible = LevelLineOfSight.Sight(
                    _los, _heightField, brain.Position,
                    _elyra.GroundPosition).Clear,
                // Any sanctuary (terrace zone or shrine radius, kept
                // current by UpdateSanctuary before the encounter tick).
                PlayerInSanctuary = _inSanctuary,
                PlayerDead = _loop.IsDead,
            };
        }

        /// <summary>
        /// Authored West packs (WestEncounterPlacement, QC-01/QC-02):
        /// teach-safe spine pack + banner/graves/corruption/aldenmere
        /// pockets. Each pack is its own EnemyEncounter (own token
        /// pool); placement separation beyond combined aggro ranges
        /// means only one pool can engage at once, so the Ch.1
        /// single-attacker rule stays structural. Actor ids are unique
        /// across packs via cumulative idBase. Placement only here:
        /// candidate views.
        /// HP/strike damage priced by EnemyPricing (no placeholder 1.0).
        /// </summary>
        private void BuildEncounters()
        {
            var root = new GameObject("Enemies");
            int idBase = 0;
            int liveTotal = 0;
            List<WestPack> packs = WestEncounterPlacement.Build();
            for (int p = 0; p < packs.Count; p++)
            {
                var encounter = new EnemyEncounter(
                    Chapter1Content.ChapterNumber, _difficulty, idBase);
                string error;
                if (!encounter.TrySpawnPack(packs[p].Roles, null,
                        packs[p].Homes, false,
                        _loop.Level, _loop.Health.MaxHp, out error))
                {
                    Debug.LogError("[WestMap] Pack " + packs[p].Id
                                   + " refused: " + error);
                    continue;
                }
                idBase += packs[p].Roles.Count;
                liveTotal += encounter.LiveCount;
                _encounters.Add(encounter);
                _packIds.Add(packs[p].Id);
                BuildEnemyViews(root, encounter);
            }
            SyncEnemyViews();
            Debug.Log("[WestMap] Enemies wired: " + _encounters.Count
                      + " packs, " + liveTotal + " live, attack tokens "
                      + (_encounters.Count > 0
                          ? _encounters[0].Tokens.TokenCap : 0)
                      + " per pack (Ch.1, difficulty "
                      + _difficulty.ActiveLabel
                      + "), HP priced from TTK bands x difficulty.");
        }

        private HashSet<string> ClearedPackIds()
        {
            var cleared = new HashSet<string>();
            for (int i = 0; i < _encounters.Count
                 && i < _packIds.Count; i++)
                if (_encounters[i].Cleared)
                    cleared.Add(_packIds[i]);
            return cleared;
        }

        private bool AllEncountersCleared()
        {
            for (int i = 0; i < _encounters.Count; i++)
                if (!_encounters[i].Cleared) return false;
            return _encounters.Count > 0;
        }

        private int LiveEnemyCount()
        {
            int n = 0;
            for (int i = 0; i < _encounters.Count; i++)
                n += _encounters[i].LiveCount;
            return n;
        }

        private void BuildEnemyViews(GameObject root,
                                     EnemyEncounter encounter)
        {
            for (int i = 0; i < encounter.Actors.Count; i++)
            {
                EnemyActor actor = encounter.Actors[i];
                var view = new EnemyView
                {
                    Actor = actor,
                    BaseColour = Color.white, // HD sprite colours
                    LastHp = actor.Vitals.CurrentHp,
                    LastInterrupts = actor.Interrupts,
                };

                var go = new GameObject("Enemy_" + actor.Brain.Role + "_" + actor.Id);
                go.transform.SetParent(root.transform, false);
                view.Root = go.transform;

                var shadow = new GameObject("Shadow");
                shadow.transform.SetParent(go.transform, false);
                shadow.transform.localPosition = new Vector3(0f, -0.05f, 0f);
                shadow.transform.localScale = new Vector3(0.8f, 0.8f, 1f);
                var shadowSr = shadow.AddComponent<SpriteRenderer>();
                shadowSr.sprite = ProductionArt.ContactShadow(false);
                shadowSr.sortingOrder = 0;

                var body = new GameObject("Body");
                body.transform.SetParent(go.transform, false);
                string roleKey = RoleKey(actor.Brain.Role);
                view.Body = body.AddComponent<SpriteRenderer>();
                if (roleKey == null)
                {
                    // Missing role art: loud magenta marker (RoleKey
                    // already logged), never a substitute sprite.
                    view.BaseColour = new Color(1f, 0f, 1f);
                    view.Body.sprite = GreyboxLevelBuilder.WhiteQuadSprite;
                    view.Body.color = view.BaseColour;
                    body.transform.localScale =
                        new Vector3(0.55f, 1.4f, 1f);
                }
                else
                {
                    body.transform.localScale =
                        ProductionArt.CharacterScale(roleKey);
                    view.Body.sprite =
                        ProductionArt.Character(roleKey, 0);
                    if (view.Body.sprite == null)
                        Debug.LogError("[CANDIDATE] enemy HD missing: "
                            + roleKey + " - no placeholder fallback");
                }
                view.Body.sortingOrder = 2;

                var telegraphGo = new GameObject("Telegraph_" + actor.Id);
                telegraphGo.transform.SetParent(root.transform, false);
                view.TelegraphRoot = telegraphGo.transform;
                view.Telegraph = telegraphGo.AddComponent<SpriteRenderer>();
                view.Telegraph.color = new Color(0.95f, 0.35f, 0.15f, 0.55f);
                view.Telegraph.enabled = false;

                _enemyViews.Add(view);
            }
        }

        private void BuildBoss()
        {
            Vec2 bossPos = new Vec2(0f, 30f);
            Rect2 arena = new Rect2(-8f, 22f, 16f, 12f); // clearing, band 2
            for (int i = 0; i < _level.Props.Count; i++)
                if (_level.Props[i].Id == "remnant_boss")
                    bossPos = _level.Props[i].Footprint.Center;
            for (int i = 0; i < _level.Zones.Count; i++)
                if (_level.Zones[i].Id == "clearing")
                    arena = _level.Zones[i].Rect;

            _boss = new BossRemnant(bossPos, arena, _loop.Level,
                _loop.Health.MaxHp, _difficulty);
            var root = new GameObject("BossTelegraphs");
            for (int i = 0; i < TelegraphRules.MaxConcurrentTelegraphs; i++)
            {
                var go = new GameObject("BossTelegraph_" + i);
                go.transform.SetParent(root.transform, false);
                var sr = go.AddComponent<SpriteRenderer>();
                sr.enabled = false;
                _bossTelegraphViews.Add(sr);
            }
            Debug.Log("[Gate1A] Boss wired: corrupted battlefield remnant at "
                      + bossPos + ", HP " + (int)_boss.MaxHp
                      + ", arena clearing band 2, telegraph cap "
                      + TelegraphRules.MaxConcurrentTelegraphs + ".");
        }


        private static readonly HashSet<EnemyRole> _missingRoleArt =
            new HashSet<EnemyRole>();

        /// <summary>cast256 sheet key per role (candidate art,
        /// incl. Caster/Bruiser 2026-12-26). Roles without a sheet
        /// return null (loud magenta body + LogError once per role)
        /// instead of silently substituting another role.</summary>
        private static string RoleKey(EnemyRole role)
        {
            switch (role)
            {
                case EnemyRole.Swarm: return "enemy_swarm";
                case EnemyRole.Rusher: return "enemy_rusher";
                case EnemyRole.Shield: return "enemy_shield";
                case EnemyRole.FrontLine: return "enemy_frontline";
                case EnemyRole.Caster: return "enemy_caster";
                case EnemyRole.Bruiser: return "enemy_bruiser";
                default:
                    if (_missingRoleArt.Add(role))
                        Debug.LogError("[CANDIDATE] enemy role art MISSING: "
                            + role + " - magenta marker, no placeholder"
                            + " substitution");
                    return null;
            }
        }

        /// <summary>Per-role audio key; all six roles have their
        /// own authored takes (no frontline substitution).</summary>
        private static string EnemyAudioKey(EnemyRole role, string ev)
        {
            string who = role == EnemyRole.Swarm ? "swarm"
                : role == EnemyRole.Rusher ? "rusher"
                : role == EnemyRole.Shield ? "shield"
                : role == EnemyRole.Caster ? "caster"
                : role == EnemyRole.Bruiser ? "bruiser" : "frontline";
            return "sfx_enemy_" + who + "_" + ev;
        }

        /// <summary>Stereo pan for a ground-space source: iso render
        /// x is (ground x - ground y), so direction is judged in
        /// render space, scaled so a source ~6 render units away
        /// sits near the ProductionAudio +/-0.7 clamp.</summary>
        private float AudioPanFor(Vec2 ground)
        {
            float dx = (ground.X - ground.Y)
                - (_elyra.GroundPosition.X - _elyra.GroundPosition.Y);
            return Mathf.Clamp(dx / 8f, -0.7f, 0.7f);
        }

        /// <summary>Adaptive combat stem caller (was hook-only):
        /// layers over the explore stem while any pack enemy is
        /// Alert/Combat, holds 4 s after aggro clears so a pack
        /// boundary does not pump the mix, and stays off under
        /// dialogue (sim paused), the boss stem (boss engaged)
        /// and any non-explore stem (sanctuary/close own the mix;
        /// ProductionAudio also auto-offs there).</summary>
        private void UpdateCombatLayer()
        {
            bool aggro = false;
            for (int p = 0; p < _encounters.Count && !aggro; p++)
                for (int i = 0; i < _encounters[p].Actors.Count; i++)
                {
                    EnemyState state =
                        _encounters[p].Actors[i].Brain.State;
                    if (state == EnemyState.Alert
                        || state == EnemyState.Combat)
                    {
                        aggro = true;
                        break;
                    }
                }
            float now = Time.unscaledTime;
            if (aggro) _combatLayerHoldUntil = now + 4f;
            bool on = now < _combatLayerHoldUntil
                && (_dialogue == null || !_dialogue.IsOpen)
                && (_boss == null || !_boss.Engaged)
                && ProductionAudio.CurrentMusicKey
                    == "music_west_explore_stem";
            ProductionAudio.SetCombatLayer(on ? 1f : 0f);
        }

        private void Update()
        {
            Keyboard kb = Keyboard.current;
            if (kb != null && kb.f1Key.wasPressedThisFrame)
                _showDebug = !_showDebug;
            if (_elyra == null || _loop == null) return;
            if (_pauseMenu != null)
            {
                _pauseMenu.Blocked =
                    (_dialogue != null && _dialogue.IsOpen)
                    || _pendingTravelTo.Length > 0;
                _pauseMenu.SanctuaryId = CurrentSanctuaryId();
                RefreshTravelMenu();
                // Journal facts: only beats Elyra has reached.
                // Analysis/herb-bundle have no runtime system yet,
                // so those entries stay locked (honest, not faked).
                _pauseMenu.JournalObjective = Objective();
                _pauseMenu.JournalFacts = new WorldTextFacts
                {
                    FirstFightDone = _dialogue != null
                        && _dialogue.HasSeen("first_combat"),
                    BossDefeated = _boss != null && _boss.IsDead,
                    DawnbrandUnlocked = _chapter1 != null
                        && _chapter1.DawnbrandUnlocked,
                    MealSeen = _dialogue != null
                        && _dialogue.HasSeen("first_meal"),
                    CrystalShardSeen = true, // her own white shards
                };
                // Paused: sim, staging and dialogue gates stand
                // down (timeScale 0 also freezes deltaTime reads).
                if (_pauseMenu.IsOpen) return;
            }
            // Fast-travel transition: Elyra waits at the origin
            // sanctuary under the fade while destination cells
            // stream in; sim/staging/dialogue stand down.
            if (PollPendingTravel()) return;
            ProductionAudio.SetDialogueDuck(
                _dialogue != null && _dialogue.IsOpen);
            UpdateCombatLayer();
            ObservePerformance();
            // Dialogue pauses the sim and hides combat HUD: taps are
            // advance/choose/skip only, never attack/dash/stick.
            // Static dialogue caps at 60 FPS (heat); combat/exploration
            // restore the ladder cap. Input stays responsive either way.
            if (_dialogue != null && _dialogue.IsOpen)
            {
                _hud.Visible = false;
                SyncCompanions(); // speakers hold their marks
                if (!_dialogueFpsCapped)
                {
                    _dialogueFpsCapped = true;
                    Application.targetFrameRate = _dialogueFpsCap;
                }
                return;
            }
            // Companions move only while the sim runs (never during
            // a scene), then the staging gates judge arrival.
            if (_staging != null)
                _staging.Tick(Mathf.Min(Time.deltaTime, 0.25f),
                    _elyra.GroundPosition, _elyra.CurrentZoneId);
            SyncCompanions();
            QueueFirstCombatDialogue();
            QueueStagingDialogue();
            QueueAlbaDialogue();
            if (_dialogue != null && _dialogue.IsOpen)
            {
                _hud.Visible = false;
                if (!_dialogueFpsCapped)
                {
                    _dialogueFpsCapped = true;
                    Application.targetFrameRate = _dialogueFpsCap;
                }
                return;
            }
            if (_dialogueFpsCapped)
            {
                _dialogueFpsCapped = false;
                if (_qualityLadder != null)
                    Application.targetFrameRate = _qualityLadder.CurrentFpsCap;
            }
            _hud.Visible = true;
            ElyraInput input = _input.Read();
            QueuePresses(input);

            _simAccumulator += Mathf.Min(Time.deltaTime, 0.25f);
            while (_simAccumulator >= ElyraMetrics.SimStep)
            {
                _simAccumulator -= ElyraMetrics.SimStep;
                using (PerfMarkers.SimTick.Auto())
                    TickSim(input);
            }
            _elyra.Render(_simAccumulator / ElyraMetrics.SimStep);
            SyncFormVisual();
            SyncVfxView();
            SyncEnemyViews();
            SyncBossViews();
            using (PerfMarkers.HudUpdate.Auto())
                PushHudState();
        }

        private void QueuePresses(ElyraInput input)
        {
            if (input.DashPressed) _loop.QueueAction(CombatAction.Dash);
            if (input.AttackPressed) _loop.QueueAction(CombatAction.Attack);
            if (input.Skill1Pressed) _loop.QueueAction(CombatAction.Skill1);
            if (input.Skill2Pressed) _loop.QueueAction(CombatAction.Skill2);
            if (input.Skill3Pressed) _loop.QueueAction(CombatAction.Skill3);
            if (input.UltimatePressed) _loop.QueueAction(CombatAction.Ultimate);
            if (input.RepairPressed) _loop.QueueAction(CombatAction.Repair);
            if (input.FormPressed) _loop.QueueAction(CombatAction.Form);
        }

        private void TickSim(ElyraInput input)
        {
            _playtimeSeconds += ElyraMetrics.SimStep;
            _sameTickStrikePercent = 0.0; // melt guard is per sim tick
            if (_deathTicksLeft > 0)
            {
                _deathTicksLeft--;
                if (_deathTicksLeft == 0) Respawn();
                return;
            }

            RebuildTargets();
            // Repair signature snapshot: crystal repair is the only
            // same-tick repair-pool spend + HP gain (sanctuary heal
            // spends nothing, kill rewards only add), so the
            // complete cue keys off real pool/HP state. Repair is
            // instant in the sim (no channel), so repair_start
            // stays unwired rather than faking a channel.
            double hpBeforeTick = _loop.Health.CurrentHp;
            double repairBeforeTick = _loop.Repair.Current;
            CombatTickResult result = _loop.Tick(
                _elyra.GroundPosition, _elyra.FacingGround, _targets,
                input.AttackHeld, input.RunHeld);
            if (result.Frozen) return; // hitstop: world holds, cooldowns kept time
            if (repairBeforeTick - _loop.Repair.Current > 0.01
                && _loop.Health.CurrentHp > hpBeforeTick)
                ProductionAudio.Play(
                    "sfx_repair_complete", 0.65f, true);
            if (result.Refusal != null)
            {
                // Never silent: denied tick + HUD reason (toast).
                // Repair refusals (the only "HP full" / repair-energy
                // strings in CombatLoop) get their own cue instead
                // of stacking the generic denied knock under it.
                if (result.Refusal == "HP full"
                    || result.Refusal.Contains("repair energy"))
                    ProductionAudio.Play(
                        "sfx_repair_denied", 0.55f);
                else if (_feel != null)
                    _feel.PlayEvent(FeelEvent.Refused);
                Debug.Log("[Gate1A] Refused: " + result.Refusal);
            }
            if (result.HasFacingOverride)
                _elyra.SetFacingGround(result.FacingOverride);
            if (result.DashStarted)
            {
                ProductionAudio.PlayVariant("sfx_dash", 2, 0.65f);
                _elyra.BeginDash(input.Move.LengthSquared > 0.01f
                    ? input.Move : _elyra.FacingGround);
            }
            // Landing = dash-end edge (registry "fall/dash end";
            // there is no fall/skid state to key a skid cue off).
            bool dashingNow = _loop.Dash.IsDashing;
            if (_wasDashing && !dashingNow && !_loop.IsDead)
                ProductionAudio.Play("sfx_landing", 0.4f);
            _wasDashing = dashingNow;
            if (result.HasDisplacement)
                _elyra.Displace(result.Displacement); // step-in/Twinfall, no i-frames
            if (result.FormSwitchStarted)
            {
                ProductionAudio.Play(
                    "sfx_crystal_morph", 0.7f, true);
                Debug.Log("[Gate1A] Crystal form morph -> "
                    + _loop.Verb.Forms.PendingForm + " (candidate shards).");
            }
            if (result.FormSwitchCompleted)
                Debug.Log("[Gate1A] Crystal form: " + _loop.CurrentForm + ".");
            // Basic swing whiff: SwingId increments per swing and
            // HitIndex names the chain hit, so swing_1..4 play at
            // swing start (startup, before the hit window) for the
            // Dual Blades form the clips were authored for. Other
            // forms have no swing clips yet and stay silent here
            // rather than borrowing the wrong weapon's voice.
            if (_loop.Verb.Chain.SwingId != _audioSwingIdSeen)
            {
                _audioSwingIdSeen = _loop.Verb.Chain.SwingId;
                if (_loop.Verb.Chain.IsSwinging
                    && _loop.CurrentForm == FormId.DualBlades)
                    ProductionAudio.Play(
                        _loop.Verb.Chain.HitIndex == 0
                            ? "sfx_blade_swing_1"
                            : _loop.Verb.Chain.HitIndex == 1
                                ? "sfx_blade_swing_2"
                                : _loop.Verb.Chain.HitIndex == 2
                                    ? "sfx_blade_swing_3"
                                    : "sfx_blade_swing_4", 0.45f);
            }
            bool dawnbrandCast = _loop.Verb.CurrentFormCast
                == FormSkillId.DawnbrandArc;
            if (result.HitsLanded > 0)
            {
                PlayVfx("slash", _slashRow);
                _slashRow = (_slashRow + 1) % 4;
                // Contact cue by what actually landed: Dawnbrand
                // impact on its resolve tick, finisher ring on the
                // 4th chain hit's open window, blade hit otherwise
                // (was: blade_hit for every source, incl. casts).
                if (result.CastResolved && dawnbrandCast)
                    ProductionAudio.Play(
                        "sfx_dawnbrand_impact", 0.85f, true);
                else if (_loop.Verb.Chain.IsHitWindowOpen
                    && _loop.Verb.Chain.HitIndex == 3
                    && _loop.CurrentForm == FormId.DualBlades)
                    ProductionAudio.Play(
                        "sfx_blade_finisher", 0.8f, true);
                else
                    ProductionAudio.PlayVariant(
                        "sfx_blade_hit", 4, 0.7f);
                // Affinity layer over the contact cue, from the
                // sim's own quote (Dawnbrand Radiance: weak vs
                // FrontLine/Caster/Bruiser/remnant, resisted by
                // Shield). Once per tick; same-key cooldown in
                // ProductionAudio stops multi-hit stacking.
                if (result.WeaknessHits > 0)
                    ProductionAudio.Play(
                        "sfx_weakness_hit", 0.6f);
                else if (result.ResistedHits > 0)
                    ProductionAudio.Play(
                        "sfx_resist_hit", 0.55f);
                // One bundle per contact: a kill is the Kill
                // bundle alone (was Finisher + Kill stacked).
                if (_feel != null) _feel.PlayEvent(
                    result.Kills > 0 ? FeelEvent.Kill
                        : FeelEvent.Hit);
            }
            if (result.CastStarted)
            {
                PlayVfx("dawnbrand", 0);
                // Cast cue at activation; the arc itself sounds on
                // the resolve tick below (was: arc at cast start).
                if (dawnbrandCast)
                    ProductionAudio.Play(
                        "sfx_dawnbrand_cast", 0.7f, true);
                if (_feel != null) _feel.PlayEvent(FeelEvent.Cast);
            }
            if (result.CastResolved && dawnbrandCast)
                ProductionAudio.Play(
                    "sfx_dawnbrand_arc", 0.75f, true);
            // Per-role defeat cue fires from SyncEnemyViews on
            // the HP-to-zero edge (role known there; burn kills
            // included). No generic frontline cue here.
            if (result.Kills > 0)
                Debug.Log("[Gate1A] Kill x" + result.Kills
                          + " (repair " + (int)_loop.Repair.Current
                          + ", ult " + (int)_loop.Ultimate.Current + ").");

            _elyra.SimulateTick(input, _loop.MoveSpeedScaleFor(input.RunHeld), _loop.Dash.IsDashing);
            FeedChapterZone();
            UpdateSignWorldText();
            UpdateSanctuary();

            bool bossBurnKilled;
            using (PerfMarkers.EnemyLoop.Auto())
            {
                for (int i = 0; i < _encounters.Count; i++)
                    _encounters[i].Tick(_perceptionFor, OnEnemyStrike,
                                        OnEnemyDeath);
                bool allCleared = AllEncountersCleared();
                if (allCleared && !_encounterWasCleared)
                    ApplyDifficultyBoundary("encounter cleared");
                _encounterWasCleared = allCleared;

                bossBurnKilled = _boss.Tick(
                    _elyra.GroundPosition,
                    _elyra.CurrentZoneId == "clearing",
                    _loop.IsDead,
                    OnBossStrike);
            }
            if (bossBurnKilled) ClaimBossReward();
            // Boss moment: first engage = rise cue + banner + boss stem;
            // phase applied at a decision boundary = stagger cue bundle.
            if (_boss.Engaged && !_bossWasEngaged && !_boss.IsDead)
            {
                if (_feel != null)
                {
                    _feel.PlayEvent(FeelEvent.BossIntro);
                    _feel.ShowBanner(
                        _chapter1.BossName != ""
                            ? _chapter1.BossName
                            : Chapter1Content.BossDisplayName,
                        "Break the remnant",
                        (float)GameFeelRules.BossBannerSeconds,
                        new Color(0.85f, 0.70f, 1f));
                }
                ProductionAudio.PlayMusic("music_west_boss_stem");
                _bossPhaseSeen = _boss.Phase;
            }
            _bossWasEngaged = _boss.Engaged;
            if (_boss.Engaged && _boss.Phase > _bossPhaseSeen)
            {
                _bossPhaseSeen = _boss.Phase;
                if (_feel != null) _feel.PlayEvent(FeelEvent.BossPhase);
                Debug.Log("[Gate1A] Remnant phase " + _boss.Phase + ".");
            }
            if (_boss.IsDead && !_bossClearAutosaved)
            {
                // However the remnant died (basic/cast/burn), the clear
                // is a safe boundary and must persist exactly once.
                _bossClearAutosaved = true;
                // remnant_broken is granted here, on boss defeat -
                // never on clearing entry. Opens the Aldenmere
                // checkpoint gate (movement via controller, sight
                // here) before the boss-clear autosave captures it.
                _elyra.GrantRemnantBroken();
                _los.SetEnabled(WestMapLevel.AldenmereCheckpointGateId, false);
                // The checkpoint gate really opens on this tick;
                // gate-denied has no event (the gate blocks
                // silently) and stays unwired.
                ProductionAudio.Play(
                    "sfx_gate_resonance_open", 0.55f);
                Debug.Log("[Gate1A] remnant_broken granted; "
                          + "Aldenmere checkpoint gate open.");
                // Boss death is a harder fact than the chain
                // (early clearing entry can leave it a step
                // behind): reconcile to the Briarford leg so the
                // objective never sticks in the arena.
                if (_chapter1.NotifyRemnantDefeated()
                    || _chapter1.AdvanceToAtLeast(
                        Chapter1Content.MealStepId))
                    OnChapterStepAdvanced("remnant defeated");
                ApplyDifficultyBoundary("boss clear");
                ClaimBossReward();
                AutosaveAtSafeBoundary(_elyra.GroundPosition, true, "boss clear");
                ProductionAudio.Play("sfx_boss_defeat", 0.9f, true);
                if (_feel != null)
                {
                    _feel.PlayEvent(FeelEvent.BossDefeated);
                    _feel.ShowBanner("REMNANT BROKEN",
                        "The battlefield breathes again",
                        (float)GameFeelRules.BossBannerSeconds,
                        new Color(1f, 0.85f, 0.45f));
                }
                ProductionAudio.PlayMusic(
                    "music_west_sanctuary_stem");
                // Outro is staged, not instant: Nia/Maren leave the
                // clearing edge and come to Elyra, and
                // QueueStagingDialogue fires the scene once they
                // have actually reached her in the clearing.
                if (_staging != null) _staging.NotifyBossDefeated();
            }

            if (_loop.IsDead && _deathTicksLeft == 0)
            {
                _deathTicksLeft = 72; // 1.2 s death beat, then sanctuary return
                ProductionAudio.Play("sfx_death_transition", 0.85f, true);
                if (_feel != null)
                {
                    _feel.PlayEvent(FeelEvent.Death);
                    // Fade inside the 1.2 s beat; respawn fades back in.
                    _feel.FadeToBlack(
                        (float)GameFeelRules.DeathFadeOutSeconds);
                }
                Debug.Log("[Gate1A] Elyra down. Returning to sanctuary.");
            }
        }

        private void RebuildTargets()
        {
            _targets.Clear();
            for (int p = 0; p < _encounters.Count; p++)
                for (int i = 0; i < _encounters[p].Actors.Count; i++)
                    _targets.Add(_encounters[p].Actors[i]);
            if (!_boss.IsDead) _targets.Add(_boss);
        }

        private string CurrentSanctuaryId()
        {
            if (_elyra.CurrentZoneId == "sanctuary")
                return SanctuaryService.Gate1ASanctuaryId;
            // Cached sanctuary POIs + authored radii (Awake); this
            // runs per tick, so no full POI scan or service lookup.
            for (int i = 0; i < _sanctuaryPois.Count; i++)
            {
                float radius = _sanctuaryRadii[i];
                if ((_sanctuaryPois[i].Position - _elyra.GroundPosition)
                        .LengthSquared <= radius * radius)
                    return _sanctuaryPois[i].Id;
            }
            return "";
        }

        private void UpdateSanctuary()
        {
            string sanctuaryId = CurrentSanctuaryId();
            bool inSanctuary = sanctuaryId.Length > 0;
            if (inSanctuary && !_inSanctuary && !_loop.IsDead)
            {
                bool holdRespawn = HoldRespawnFor(sanctuaryId);
                RestResult rest = _sanctuary.Rest(sanctuaryId, _loop.Health,
                                                  !holdRespawn);
                _loop.ResetForSanctuary();
                ApplyDifficultyBoundary("sanctuary rest");
                if (rest != null)
                {
                    Debug.Log("[Gate1A] Sanctuary rest: healed "
                              + (int)rest.HealedAmount
                              + (rest.RespawnMoved
                                  ? ", respawn set."
                                  : ", respawn held at first sanctuary "
                                    + "until the remnant is broken."));
                    SanctuaryDef def;
                    string safeId = rest.RespawnMoved
                        ? sanctuaryId : _sanctuary.LastSanctuaryId;
                    Vec2 safe = _sanctuary.TryGet(safeId, out def)
                        ? def.RespawnPoint : _elyra.GroundPosition;
                    AutosaveAtSafeBoundary(safe, true, "sanctuary rest");
                    ShrineStateView.SetAllState("secured");
                    ProductionAudio.Play("sfx_sanctuary_heal", 0.8f, true);
                    if (_feel != null)
                    {
                        _feel.PlayEvent(FeelEvent.SanctuaryRest);
                        _feel.ShowBanner("SANCTUARY",
                            rest.HealedAmount > 0.5
                                ? "Restored +" + (int)rest.HealedAmount
                                : "Safe ground",
                            (float)GameFeelRules.SanctuaryBannerSeconds,
                            new Color(1f, 0.85f, 0.45f));
                    }
                    ProductionAudio.Play(
                        "sfx_sanctuary_secured", 0.7f, true);
                }
            }
            _inSanctuary = inSanctuary;
        }

        /// <summary>QC-03 respawn-regression guard, shared by rest
        /// and fast-travel arrival: reaching the banner shrine
        /// before the remnant is broken heals/discovers/travels but
        /// must not silently move the death point away from the
        /// boss (runback would double). Once the remnant is broken,
        /// banner arrival moves respawn normally (Alba leg).</summary>
        private bool HoldRespawnFor(string sanctuaryId)
        {
            return sanctuaryId == "sanctuary_banner_road"
                && (_boss == null || !_boss.IsDead)
                && _sanctuary.LastSanctuaryId
                    == SanctuaryService.Gate1ASanctuaryId;
        }

        private SanctuaryTravelContext TravelContext()
        {
            bool inCombat = _boss != null && _boss.Engaged
                && !_boss.IsDead;
            for (int p = 0; p < _encounters.Count && !inCombat; p++)
                for (int i = 0; i < _encounters[p].Actors.Count; i++)
                {
                    EnemyState state =
                        _encounters[p].Actors[i].Brain.State;
                    if (state == EnemyState.Alert
                        || state == EnemyState.Combat)
                    {
                        inCombat = true;
                        break;
                    }
                }
            bool hold = HoldRespawnFor("sanctuary_banner_road");
            return new SanctuaryTravelContext
            {
                CurrentSanctuaryId = CurrentSanctuaryId(),
                InCombat = inCombat,
                InBossRoom = _elyra.CurrentZoneId == "clearing"
                    && (_boss == null || !_boss.IsDead),
                HoldRespawnDestinationId =
                    hold ? "sanctuary_banner_road" : "",
                HoldRespawnNote = hold
                    ? "Free travel — rest point held at "
                        + "First Sanctuary until the remnant "
                        + "is broken"
                    : "",
            };
        }

        private void RefreshTravelMenu()
        {
            if (_pauseMenu == null || _sanctuary == null) return;
            SanctuaryTravelContext context = TravelContext();
            string label;
            _pauseMenu.TravelMainEnabled =
                SanctuaryTravelModel.MainRow(_sanctuary,
                    _sanctuaryCatalogue, context, out label);
            _pauseMenu.TravelMainLabel = label;
            if (_pauseMenu.IsOpen)
                _pauseMenu.TravelRows =
                    SanctuaryTravelModel.BuildRows(_sanctuary,
                        _sanctuaryCatalogue, context);
        }

        /// <summary>PauseMenu confirm callback. Validates against
        /// the same rows the player saw, then starts the streaming
        /// transition; returns "" when accepted or the refusal line
        /// to show in the menu. SanctuaryService is not called yet:
        /// it judges at commit, after the destination is resident,
        /// so a timed-out wait leaves all state untouched.</summary>
        private string RequestFastTravel(string toSanctuaryId)
        {
            if (_pendingTravelTo.Length > 0)
                return "Already travelling.";
            SanctuaryTravelContext context = TravelContext();
            List<SanctuaryTravelRow> rows =
                SanctuaryTravelModel.BuildRows(_sanctuary,
                    _sanctuaryCatalogue, context);
            SanctuaryTravelRow row = null;
            for (int i = 0; i < rows.Count; i++)
                if (rows[i].Entry.Id == toSanctuaryId) row = rows[i];
            if (row == null)
                return SanctuaryTravelModel.RefusalText(
                    FastTravelRefusal.NotDiscovered, context);
            if (!row.CanTravel) return row.StatusText;
            SanctuaryDef def;
            if (!_sanctuary.TryGet(toSanctuaryId, out def))
                return SanctuaryTravelModel.RefusalText(
                    FastTravelRefusal.UnknownSanctuary, context);

            _pendingTravelTo = toSanctuaryId;
            // Assumed load latency is 1.5 s (StreamingConfig); 4 s
            // bounds the wait honestly instead of fading forever.
            _pendingTravelDeadline = Time.unscaledTime + 4f;
            if (_streaming != null)
            {
                _streaming.PrepareTeleport(def.RespawnPoint);
                PinTravelViewCells(def.RespawnPoint);
            }
            if (_feel != null)
                _feel.FadeToBlack(
                    (float)GameFeelRules.DeathFadeOutSeconds);
            Debug.Log("[Gate1A] Fast travel: "
                + context.CurrentSanctuaryId + " -> "
                + toSanctuaryId + " (preparing destination).");
            return "";
        }

        /// <summary>PrepareTeleport pins only the destination cell;
        /// ViewReady also needs its camera-view neighbours, which
        /// the origin load ring may not desire (future long hops).
        /// Pin the view rect too; released on commit/abort.</summary>
        private void PinTravelViewCells(Vec2 destination)
        {
            if (_streaming == null || _streaming.Manager == null)
                return;
            StreamingConfig config = _streaming.Manager.Config;
            CellCoord min = CellCoord.FromWorld(new Vec2(
                destination.X - config.CameraHalfWidth,
                destination.Y - config.CameraHalfHeight),
                config.CellSize);
            CellCoord max = CellCoord.FromWorld(new Vec2(
                destination.X + config.CameraHalfWidth,
                destination.Y + config.CameraHalfHeight),
                config.CellSize);
            for (int y = min.Y; y <= max.Y; y++)
                for (int x = min.X; x <= max.X; x++)
                {
                    var cell = new CellCoord(x, y);
                    _streaming.Manager.SetPinned(cell, true);
                    _travelPins.Add(cell);
                }
        }

        private void ReleaseTravelPins()
        {
            if (_streaming != null)
            {
                _streaming.CommitTeleport();
                if (_streaming.Manager != null)
                    for (int i = 0; i < _travelPins.Count; i++)
                        _streaming.Manager.SetPinned(
                            _travelPins[i], false);
            }
            _travelPins.Clear();
        }

        /// <summary>True while a travel transition owns the frame.
        /// Commits the hard cut once the destination view is
        /// resident; aborts cleanly (no service call was made) if
        /// streaming cannot ready it inside the deadline.</summary>
        private bool PollPendingTravel()
        {
            if (_pendingTravelTo.Length == 0) return false;
            SanctuaryDef def;
            if (!_sanctuary.TryGet(_pendingTravelTo, out def))
            {
                AbortFastTravel("That sanctuary is not on "
                    + "the network.");
                return true;
            }
            bool ready = _streaming == null
                || _streaming.ViewReady(def.RespawnPoint);
            if (ready)
            {
                CommitFastTravel(def);
                return true;
            }
            if (Time.unscaledTime >= _pendingTravelDeadline)
            {
                AbortFastTravel("The way is not clear yet — "
                    + "try again.");
                return true;
            }
            return true;
        }

        private void CommitFastTravel(SanctuaryDef def)
        {
            string toId = _pendingTravelTo;
            _pendingTravelTo = "";
            ReleaseTravelPins();
            SanctuaryTravelContext context = TravelContext();
            FastTravelResult result = SanctuaryTravelModel.Attempt(
                _sanctuary, toId, context, _loop.Health);
            if (!result.Success)
            {
                // State changed under the transition (combat found
                // Elyra at the origin): service refused, nothing
                // mutated, fade back where she stands.
                string text = SanctuaryTravelModel.RefusalText(
                    result.Refusal, context);
                Debug.Log("[Gate1A] Fast travel refused at commit: "
                    + result.Refusal + ".");
                if (_feel != null)
                {
                    _feel.FadeIn(
                        (float)GameFeelRules.RespawnFadeInSeconds);
                    _feel.ShowBanner("SANCTUARY", text,
                        (float)GameFeelRules.SanctuaryBannerSeconds,
                        new Color(1f, 0.85f, 0.45f));
                }
                ProductionAudio.Play("sfx_ui_cancel", 0.5f, true);
                return;
            }

            // Arrival counts as rest, exactly like UpdateSanctuary:
            // hard cut, camera snap, sanctuary reset, difficulty
            // boundary, autosave at the safe point (the held
            // respawn point when QC-03 held it).
            _elyra.Teleport(result.Destination.RespawnPoint);
            if (_camera != null) _camera.Snap();
            _loop.ResetForSanctuary();
            ApplyDifficultyBoundary("fast travel");
            _inSanctuary = true;
            _wasDashing = false;
            _lowHpWarned = false;
            SanctuaryDef safeDef;
            string safeId = result.RespawnMoved
                ? toId : _sanctuary.LastSanctuaryId;
            Vec2 safe = _sanctuary.TryGet(safeId, out safeDef)
                ? safeDef.RespawnPoint
                : result.Destination.RespawnPoint;
            if (result.AutosaveRequested)
                AutosaveAtSafeBoundary(safe, true, "fast travel");
            ShrineStateView.SetAllState("secured");
            ProductionAudio.Play("sfx_sanctuary_heal", 0.8f, true);
            ProductionAudio.Play("sfx_sanctuary_secured", 0.7f, true);
            string name = toId;
            for (int i = 0; i < _sanctuaryCatalogue.Count; i++)
                if (_sanctuaryCatalogue[i].Id == toId)
                    name = _sanctuaryCatalogue[i].DisplayName;
            if (_feel != null)
            {
                _feel.ResetFeel();
                _feel.FadeIn(
                    (float)GameFeelRules.RespawnFadeInSeconds);
                _feel.PlayEvent(FeelEvent.SanctuaryRest);
                _feel.ShowBanner("SANCTUARY",
                    result.RespawnMoved
                        ? name
                        : name + " — rest point held at "
                            + "First Sanctuary",
                    (float)GameFeelRules.SanctuaryBannerSeconds,
                    new Color(1f, 0.85f, 0.45f));
            }
            Debug.Log("[Gate1A] Fast travel arrived: " + toId
                + ", healed " + (int)result.HealedAmount
                + (result.RespawnMoved
                    ? ", respawn set."
                    : ", respawn held at first sanctuary "
                        + "until the remnant is broken."));
        }

        private void AbortFastTravel(string reason)
        {
            Debug.Log("[Gate1A] Fast travel aborted: " + reason);
            _pendingTravelTo = "";
            ReleaseTravelPins();
            if (_feel != null)
            {
                _feel.FadeIn(
                    (float)GameFeelRules.RespawnFadeInSeconds);
                _feel.ShowBanner("SANCTUARY", reason,
                    (float)GameFeelRules.SanctuaryBannerSeconds,
                    new Color(1f, 0.85f, 0.45f));
            }
            ProductionAudio.Play("sfx_ui_cancel", 0.5f, true);
        }

        private void Respawn()
        {
            _chapter1.OnDeath(); // chain never regresses (gameplay-only return)
            ApplyDifficultyBoundary("death respawn");
            RespawnPlan plan = _sanctuary.OnDeath(_loop.Health, _level.Spawn);
            _loop.ResetForSanctuary();
            _elyra.Teleport(plan.Position);
            if (_camera != null) _camera.Snap();
            for (int i = 0; i < _encounters.Count; i++)
                _encounters[i].ResetAll();
            _encounterWasCleared = AllEncountersCleared();
            _boss.ResetEncounter();
            _bossWasEngaged = false;
            _bossPhaseSeen = 1;
            _bossTelegraphsSeen.Clear();
            if (_feel != null)
            {
                _feel.ResetFeel(); // rest state across the hard cut
                _feel.FadeIn((float)GameFeelRules.RespawnFadeInSeconds);
            }
            ProductionAudio.PlayMusic("music_west_explore_stem");
            _wasDashing = false; // no landing cue across the cut
            _lowHpWarned = false;
            _inSanctuary = _elyra.CurrentZoneId == "sanctuary";
            Debug.Log("[Gate1A] Respawn at "
                      + (plan.UsedFallbackSpawn ? "level spawn" : plan.SanctuaryId)
                      + " (deaths " + plan.Deaths + ").");
            if (plan.AutosaveRequested)
                AutosaveAtSafeBoundary(plan.Position, true, "death respawn");
        }

        private void OnEnemyStrike(EnemyBrain brain)
        {
            // Attack cue at telegraph resolve (hit, dash-dodged or
            // wall-stopped: the attack really happened). Every
            // role incl. Caster/Bruiser has its own authored take.
            ProductionAudio.Play(
                EnemyAudioKey(brain.Role, "attack"),
                0.6f, false, 0f, AudioPanFor(brain.Position));
            bool overlaps = EnemyStrikeVolume.Overlaps(
                brain, _elyra.GroundPosition, PlayerRadius);
            LineOfSightResult line = LevelLineOfSight.StrikeLine(
                _los, _heightField, brain.TelegraphOrigin,
                _elyra.GroundPosition);
            StrikeOutcome outcome = brain.PendingStrike != null
                ? LevelLineOfSight.ResolveWallClippedStrike(
                    brain.PendingStrike, overlaps,
                    _loop.Dash.IsInvulnerable, line.Clear)
                : StrikeOutcome.AlreadyConsumed;
            if (outcome == StrikeOutcome.CleanHit)
            {
                double damage = PricedStrikeDamage(
                    brain.ActiveTelegraph.Spec);
                double shieldBefore = _loop.Health.ShieldHp;
                double toHp = _loop.TakeDamage(damage);
                // Shield absorb is a real block: block spark cue,
                // and no HP-hit cue when nothing reached HP.
                if (shieldBefore > _loop.Health.ShieldHp)
                    ProductionAudio.Play(
                        "sfx_shield_block", 0.7f, true);
                if (toHp > 0.0)
                    ProductionAudio.Play(
                        "sfx_player_hit", 0.85f, true);
                if (_elyraSprite != null) _elyraSprite.Flash();
                if (_feel != null)
                {
                    _feel.PlayEvent(FeelEvent.PlayerHurt);
                    _feel.SpawnDamageNumber(
                        new Vector3(_elyra.RenderPosition.X,
                                    _elyra.RenderPosition.Y + 1.1f, 0f),
                        damage, _loop.Health.MaxHp,
                        DamageNumberKind.Player);
                }
                Debug.Log("[Gate1A] Enemy strike " + brain.Role + " #" + brain.Id
                          + " clean hit " + (int)damage + " (Elyra HP "
                          + (int)_loop.Health.CurrentHp + ").");
            }
            else
            {
                Debug.Log("[Gate1A] Enemy strike " + brain.Role + " #" + brain.Id
                          + ": " + outcome
                          + (outcome == StrikeOutcome.WallStopped
                              ? " (cover: " + line.BlockerId + ")" : "")
                          + ".");
            }
        }

        private void OnBossStrike(BossTelegraph telegraph)
        {
            // Impact at resolve for every kind (the ground/arc/
            // pool is hit whether Elyra is): slam/sweep/pool each
            // have their own authored clip, priority + panned.
            ProductionAudio.Play(
                telegraph.Kind == BossAttackKind.Slam
                    ? "sfx_boss_slam"
                    : telegraph.Kind == BossAttackKind.Sweep
                        ? "sfx_boss_sweep" : "sfx_boss_pool",
                0.85f, true, 0f, AudioPanFor(telegraph.Origin));
            bool overlaps = telegraph.Overlaps(_elyra.GroundPosition, PlayerRadius);
            // Sweep/Slam travel from the remnant and stop on cover;
            // Pool is placed at Elyra's snapshot and is exempt.
            LineOfSightResult line = BossTelegraph.IsWallClippable(telegraph.Kind)
                ? LevelLineOfSight.StrikeLine(_los, _heightField,
                      telegraph.Origin, _elyra.GroundPosition)
                : new LineOfSightResult { Blocked = false, ClipFraction = 1f };
            StrikeOutcome outcome = LevelLineOfSight.ResolveWallClippedStrike(
                telegraph.Strike, overlaps, _loop.Dash.IsInvulnerable,
                line.Clear);
            if (outcome == StrikeOutcome.CleanHit)
            {
                double damage = PricedStrikeDamage(telegraph.Telegraph.Spec);
                double shieldBefore = _loop.Health.ShieldHp;
                double toHp = _loop.TakeDamage(damage);
                if (shieldBefore > _loop.Health.ShieldHp)
                    ProductionAudio.Play(
                        "sfx_shield_block", 0.75f, true);
                if (toHp > 0.0)
                    ProductionAudio.Play(
                        "sfx_player_heavy_hit", 0.9f, true);
                if (_elyraSprite != null) _elyraSprite.Flash();
                if (_feel != null)
                {
                    _feel.PlayEvent(FeelEvent.PlayerHeavyHurt);
                    _feel.SpawnDamageNumber(
                        new Vector3(_elyra.RenderPosition.X,
                                    _elyra.RenderPosition.Y + 1.1f, 0f),
                        damage, _loop.Health.MaxHp,
                        DamageNumberKind.Player);
                }
                Debug.Log("[Gate1A] Boss " + telegraph.Kind + " clean hit "
                          + (int)damage + " (Elyra HP "
                          + (int)_loop.Health.CurrentHp + ").");
            }
            else
            {
                Debug.Log("[Gate1A] Boss " + telegraph.Kind + ": " + outcome
                          + (outcome == StrikeOutcome.WallStopped
                              ? " (cover: " + line.BlockerId + ")" : "")
                          + ".");
            }
        }

        private void OnEnemyDeath(EnemyActor actor)
        {
            double repair, ultimate;
            if (actor.TryClaimKillReward(out repair, out ultimate))
            {
                _loop.GrantReward(repair, ultimate);
                Debug.Log("[Gate1A] " + actor.Brain.Role + " #" + actor.Id
                          + " died (burn/status): +" + (int)repair + " repair, +"
                          + (int)ultimate + " ult.");
            }
        }

        private void ClaimBossReward()
        {
            double repair, ultimate;
            if (_boss.TryClaimKillReward(out repair, out ultimate))
            {
                _loop.GrantReward(repair, ultimate);
                Debug.Log("[Gate1A] Remnant broken: +" + (int)repair
                          + " repair, +" + (int)ultimate + " ult.");
            }
        }

        /// <summary>HUD objective is the Chapter 1 chain's current
        /// step for the whole spine, closing beats included (meal /
        /// close / complete are chain steps now). The Alba override
        /// remains only as a legacy fallback for a save whose dialogue
        /// seen-flags are ahead of a chain that could not reconcile
        /// (e.g. dialogue JSON failed to load at boot).</summary>
        private string Objective()
        {
            string chain = _chapter1 != null
                ? _chapter1.ObjectiveText : "";
            // World-text refinements for spine beats the 8-step
            // chain folds together: first fight (obj 02) while
            // still in the crater, naming (obj 05) between
            // resonance and the name scene, meal (obj 08) once
            // the road leg (obj 07) reaches Briarford.
            if (_chapter1 != null && _dialogue != null)
            {
                string step = _chapter1.CurrentStepId;
                if (step == "ch1_awakening"
                    && _dialogue.HasSeen("first_combat"))
                    chain = WorldText.Text("obj_ch1_02_fight");
                else if (step == "ch1_causeway"
                    && !_dialogue.HasSeen("name_accept"))
                    chain = WorldText.Text("obj_ch1_05_name");
                else if (step == Chapter1Content.MealStepId
                    && _elyra != null
                    && _elyra.CurrentZoneId
                        == Chapter1Content.BriarfordZoneId)
                    chain = WorldText.Text("obj_ch1_08_meal");
            }
            string closing = AlbaInteraction.ObjectiveOverride(
                _dialogue, _boss != null && _boss.IsDead);
            // Chain wins once it has reached the closing leg; before
            // that, a closing override can only mean legacy state.
            string spine;
            if (_chapter1 != null
                && _chapter1.CurrentStepIndex
                    >= Chapter1Content.Steps.Length - 3)
                spine = chain;
            else
                spine = closing != "" ? closing : chain;
            // Branch objective only while standing in the branch
            // zone; it never moves or hides progress on the spine
            // chain itself (leaving restores the spine objective).
            if (_elyra != null && _chapter1 != null
                && !_chapter1.IsComplete)
            {
                string branchId = WorldText
                    .BranchObjectiveIdForZone(_elyra.CurrentZoneId);
                if (branchId != "")
                    return WorldText.Text(branchId);
            }
            return spine;
        }

        private string _signTextShownId = "";

        /// <summary>Sign/plaque/grave world text: proximity toast
        /// for mapped props (WorldText.SignTextIdForProp), shown
        /// once per approach and re-armed after leaving radius.
        /// Called every tick beside FeedChapterZone; the mapped
        /// prop list is small, so the scan is trivial.</summary>
        private void UpdateSignWorldText()
        {
            if (_elyra == null || _level == null || _hud == null)
                return;
            string nearestId = "";
            float nearestSq = 2.2f * 2.2f;
            Vec2 pos = _elyra.GroundPosition;
            for (int i = 0; i < _level.Props.Count; i++)
            {
                PropDef prop = _level.Props[i];
                string textId = WorldText.SignTextIdForProp(prop.Id);
                if (textId == "") continue;
                Vec2 c = prop.Footprint.Center;
                float dx = c.X - pos.X, dy = c.Y - pos.Y;
                float dSq = dx * dx + dy * dy;
                if (dSq < nearestSq)
                {
                    nearestSq = dSq;
                    nearestId = textId;
                }
            }
            if (nearestId == "")
            {
                _signTextShownId = "";
                return;
            }
            if (nearestId != _signTextShownId)
            {
                _signTextShownId = nearestId;
                _hud.ShowWorldText(WorldText.Text(nearestId));
                ProductionAudio.Play(
                    "sfx_interact_prompt", 0.35f);
            }
        }

        /// <summary>
        /// Zone-entry feed for the objective chain. Called every tick
        /// (chain ignores out-of-order/duplicate reports), so teleports
        /// and respawns cannot miss a transition.
        /// </summary>
        private void FeedChapterZone()
        {
            // Report the current zone every tick, not only on
            // change: entering the clearing before the chain
            // reached the causeway step used to latch _lastZoneId
            // and the step never completed while Elyra stayed in
            // the arena (objective stick). The chain ignores
            // duplicate/out-of-order reports, so re-reporting is
            // free and self-healing after teleports/restores.
            string zone = _elyra.CurrentZoneId;
            _lastZoneId = zone;
            if (_chapter1.OnZoneEntered(zone))
                OnChapterStepAdvanced("zone " + zone);
        }

        private void OnChapterStepAdvanced(string why)
        {
            Debug.Log("[Gate1A] Chapter1 step -> " + _chapter1.CurrentStepId
                + " (" + why + "): " + _chapter1.ObjectiveText);
            ConsumeDialogueLabel();
        }

        /// <summary>
        /// Ink runtime + dialogue box. Compiled chapter1.json ships
        /// in Resources/Dialogue (inklecate gate: validate_dialogue.py);
        /// seen scenes restore from story flags and never replay.
        /// Missing/corrupt JSON logs and disables dialogue, never
        /// blocks gameplay.
        /// </summary>
        private void BuildDialogue()
        {
            // Alba interaction anchor: authored marker prop, read
            // once (West map data itself is not edited here).
            for (int i = 0; i < _level.Props.Count; i++)
            {
                if (_level.Props[i].Id != AlbaInteraction.MarkerPropId)
                    continue;
                _albaPosition = _level.Props[i].Footprint.Center;
                _albaFound = true;
            }
            if (!_albaFound)
                Debug.LogError("[Gate1A] Alba marker missing from level: "
                    + AlbaInteraction.MarkerPropId
                    + " (first_meal/chapter1_close cannot fire)");
            TextAsset asset = Resources.Load<TextAsset>(
                Chapter1Dialogue.ResourcePath);
            if (asset == null)
            {
                Debug.LogError("[Gate1A] Dialogue JSON missing at Resources/"
                    + Chapter1Dialogue.ResourcePath);
                return;
            }
            try
            {
                _dialogue = new DialogueSession(
                    asset.text, _save.Data.StoryFlags);
            }
            catch (Exception e)
            {
                Debug.LogError("[Gate1A] Dialogue load failed: " + e.Message);
                return;
            }
            _dialogue.SceneFinished += OnDialogueSceneFinished;
            _dialogueBox = new GameObject("DialogueBox")
                .AddComponent<DialogueBox>();
            _dialogueBox.Bind(_dialogue);
            Debug.Log("[Gate1A] Dialogue ready: Ink runtime, "
                + Chapter1Dialogue.Triggers.Length + " Ch.1 triggers.");
        }

        private void QueueDialogue(string triggerId)
        {
            if (_dialogue == null) return;
            if (_dialogue.QueueTrigger(triggerId))
            {
                _hud.Visible = false;
                Debug.Log("[Gate1A] Dialogue scene: " + triggerId);
            }
        }

        /// <summary>
        /// First-fight scene on first enemy engagement (Alert =
        /// "armour stands up wrong"): checked before the sim ticks,
        /// so the scene pauses the fight it introduces. The gate
        /// (Chapter1Dialogue.ShouldFireFirstCombat) keeps it out of
        /// order after meet/naming and exactly-once.
        /// </summary>
        private void QueueFirstCombatDialogue()
        {
            if (_dialogue == null || _dialogue.IsOpen
                || _dialogue.HasSeen("first_combat"))
                return;
            bool engaged = false;
            for (int p = 0; p < _encounters.Count && !engaged; p++)
                for (int i = 0; i < _encounters[p].Actors.Count; i++)
                {
                    EnemyState state = _encounters[p].Actors[i].Brain.State;
                    if (state == EnemyState.Alert
                        || state == EnemyState.Combat)
                    {
                        engaged = true;
                        break;
                    }
                }
            if (Chapter1Dialogue.ShouldFireFirstCombat(_dialogue, engaged))
                QueueDialogue("first_combat");
        }

        /// <summary>
        /// Staged story triggers (exactly-once in session). Every
        /// gate is Chapter1Staging's: speakers present, spine order
        /// kept, zone + proximity judged - never zone entry alone.
        /// Meet on the approach road after the first fight;
        /// resonance + naming at the sanctuary after the meet;
        /// boss intro at the clearing edge after naming, before
        /// engage; outro once the companions reach Elyra.
        /// </summary>
        private void QueueStagingDialogue()
        {
            if (_dialogue == null || _dialogue.IsOpen) return;
            string zone = _elyra.CurrentZoneId;
            Vec2 pos = _elyra.GroundPosition;
            if (Chapter1Staging.ShouldFireMeet(_dialogue, zone, pos))
            {
                QueueDialogue("meet_nia_maren");
                return;
            }
            if (Chapter1Staging.ShouldFireResonance(
                    _dialogue, _staging, zone, pos,
                    _elyra.HasResonance))
            {
                QueueDialogue("sanctuary_resonance");
                // Naming chains directly behind resonance (same
                // sanctuary staging, §25.7 order); the session
                // queue keeps the order and seen-once per scene.
                if (!_dialogue.HasSeen("name_accept"))
                    QueueDialogue("name_accept");
                return;
            }
            if (Chapter1Staging.ShouldFireNaming(
                    _dialogue, _staging, zone, pos))
            {
                QueueDialogue("name_accept");
                return;
            }
            if (_boss != null && Chapter1Staging.ShouldFireBossIntro(
                    _dialogue, _staging, zone, pos, _boss.Position,
                    !_boss.IsDead, _boss.Engaged))
            {
                QueueDialogue("remnant_boss_intro");
                return;
            }
            if (_boss != null && Chapter1Staging.ShouldFireBossOutro(
                    _dialogue, _staging, zone, pos, _boss.IsDead))
                QueueDialogue("remnant_boss_outro");
        }

        /// <summary>
        /// Runtime Nia/Maren views driven by Chapter1Staging. The
        /// authored marker_nia/marker_maren props stay in the map
        /// data (anchors/objective), but their static cell sprites
        /// are hidden so the companions exist exactly once, where
        /// the staging puts them. Candidate cast art, same keys and
        /// scale the static markers used; no new art.
        /// </summary>
        private void BuildCompanions()
        {
            bool meetSeen = _dialogue != null
                && _dialogue.HasSeen("meet_nia_maren");
            bool namingSeen = _dialogue != null
                && _dialogue.HasSeen("name_accept");
            bool mealSeen = _dialogue != null
                && _dialogue.HasSeen("first_meal");
            _staging = new Chapter1Staging(meetSeen, namingSeen,
                _save.IsBossCleared, mealSeen, _elyra.CurrentZoneId);
            // Follow movement resolves against the same global
            // collision/height rules as Elyra (gate toggles shared),
            // so companions slide along walls instead of clipping.
            _staging.SetCollision(_collision, _heightField);
            var root = new GameObject("Companions");
            _niaView = BuildCompanionView(root.transform,
                "Nia", "cast_nia", out _niaShadow);
            _marenView = BuildCompanionView(root.transform,
                "Maren", "cast_maren", out _marenShadow);
            SyncCompanions();
            Debug.Log("[Gate1A] Companions staged: " + _staging.Stage
                + " (Nia " + _staging.NiaPosition
                + ", Maren " + _staging.MarenPosition + ").");
        }

        private static SpriteRenderer BuildCompanionView(
            Transform parent, string name, string characterKey,
            out SpriteRenderer shadow)
        {
            var go = new GameObject(name);
            go.transform.SetParent(parent, false);
            var sr = go.AddComponent<SpriteRenderer>();
            sr.sprite = ProductionArt.Character(characterKey, 0);
            go.transform.localScale =
                ProductionArt.CharacterScale(characterKey);
            var idle = go.AddComponent<CastIdleView>();
            idle.CharacterKey = characterKey;
            var shadowGo = new GameObject(name + "Shadow");
            shadowGo.transform.SetParent(parent, false);
            shadow = shadowGo.AddComponent<SpriteRenderer>();
            shadow.sprite = ProductionArt.ContactShadow(false);
            shadowGo.transform.localScale = new Vector3(0.8f, 0.8f, 1f);
            return sr;
        }

        private void SyncCompanions()
        {
            if (_staging == null || _niaView == null) return;
            PlaceCompanion(_niaView, _niaShadow, _staging.NiaPosition);
            PlaceCompanion(_marenView, _marenShadow,
                _staging.MarenPosition);
            // Static marker sprites stream in with their cell and
            // pooled nodes reset renderer.enabled on reuse, so
            // re-hide on a slow timer instead of once at boot.
            _staticMarkerHideTimer -= Time.deltaTime;
            if (_staticMarkerHideTimer <= 0f)
            {
                _staticMarkerHideTimer = 0.5f;
                HideStaticCompanionMarkers();
            }
        }

        private void PlaceCompanion(SpriteRenderer view,
            SpriteRenderer shadow, Vec2 ground)
        {
            float height = _heightField != null
                ? _heightField.HeightAt(ground) : 0f;
            Vec2 render = IsoMath.GroundToRender(ground, height);
            view.transform.position =
                new Vector3(render.X, render.Y, 0f);
            int order = IsoMath.SortingOrder(ground, height);
            view.sortingOrder = order;
            shadow.transform.position =
                new Vector3(render.X, render.Y, 0f);
            shadow.sortingOrder = order - 1;
        }

        private static void HideStaticCompanionMarkers()
        {
            string[] names =
            {
                "marker_nia_hd", "marker_nia_shadow",
                "marker_nia_cast_shadow",
                "marker_maren_hd", "marker_maren_shadow",
                "marker_maren_cast_shadow",
            };
            for (int i = 0; i < names.Length; i++)
            {
                GameObject go = GameObject.Find(names[i]);
                if (go == null) continue;
                Renderer r = go.GetComponent<Renderer>();
                if (r != null) r.enabled = false;
            }
        }

        /// <summary>
        /// Alba interaction: proximity to marker_alba in Briarford
        /// (greybox idiom, like shrine resonance; no talk verb yet).
        /// AlbaInteraction owns the canon gate - naming before meal,
        /// remnant before meal, close after meal - so an early
        /// open-world visit fires nothing and invents no lines; the
        /// reason logs once per approach. Firing here inherits the
        /// Update contract: sim paused, combat HUD hidden, Skip in
        /// the box, seen-once in the session.
        /// </summary>
        private void QueueAlbaDialogue()
        {
            if (_dialogue == null || !_albaFound || _dialogue.IsOpen)
                return;
            bool namingReached = _elyra.HasResonance;
            bool remnantDefeated = _boss != null && _boss.IsDead;
            string next = AlbaInteraction.NextTrigger(
                _dialogue, _elyra.CurrentZoneId,
                _elyra.GroundPosition, _albaPosition,
                namingReached, remnantDefeated);
            if (next != null)
            {
                // Interior framing: the meal/close play in the
                // cutaway alcove at Alba, so Nia/Maren must have
                // reached Elyra there - not still walking the
                // follow escort while their lines play. Follow
                // catch-up guarantees they arrive (staging doc).
                if (!Chapter1Staging.CompanionsPresentForAlbaScene(
                        _staging, _elyra.GroundPosition))
                {
                    if (!_albaCompanionWaitLogged)
                    {
                        _albaCompanionWaitLogged = true;
                        Debug.Log("[Gate1A] Alba: " + next
                            + " held - companions still arriving.");
                    }
                    return;
                }
                _albaHintLogged = false;
                _albaCompanionWaitLogged = false;
                QueueDialogue(next);
                return;
            }
            string blocked = AlbaInteraction.BlockedReason(
                _dialogue, _elyra.CurrentZoneId,
                _elyra.GroundPosition, _albaPosition,
                namingReached, remnantDefeated);
            if (blocked == "")
            {
                _albaHintLogged = false;
                return;
            }
            if (!_albaHintLogged)
            {
                _albaHintLogged = true;
                Debug.Log("[Gate1A] Alba: first_meal held - " + blocked
                    + ".");
            }
        }

        private void OnDialogueSceneFinished(string triggerId)
        {
            // Companions move to their next marks (meet -> escort to
            // sanctuary, naming -> causeway/clearing edge, meal/
            // close -> beside Alba).
            if (_staging != null)
                _staging.NotifySceneFinished(triggerId);
            // Persist seen-state with the next safe-boundary autosave
            // (story flags union); autosave now when already safe.
            _elyra.Flags.Add(Chapter1Dialogue.SeenFlag(triggerId));
            // Closing beats advance the objective chain itself, so
            // CurrentStepId persists meal/close/complete and chapter
            // completion is save state, not just a dialogue flag.
            // Advance BEFORE the autosaves below capture progress.
            // A finished closing scene is a harder fact than the
            // chain: heal a lagging chain forward (the slice alone
            // stays strict so out-of-order reports never skip).
            bool chainMoved = _chapter1 != null
                && (_chapter1.NotifyDialogueSceneFinished(triggerId)
                    || (triggerId == AlbaInteraction.MealTrigger
                        && _chapter1.AdvanceToAtLeast(
                            Chapter1Content.CloseStepId))
                    || (triggerId == AlbaInteraction.CloseTrigger
                        && _chapter1.AdvanceToAtLeast(
                            Chapter1Content.CompleteStepId)));
            if (chainMoved)
                OnChapterStepAdvanced("dialogue " + triggerId);
            Debug.Log("[Gate1A] Dialogue finished: " + triggerId);
            if (AlbaInteraction.ShouldChainClose(triggerId, _dialogue))
            {
                // Quiet close follows the meal (finished or skipped).
                // Autosave between scenes first, while no scene is
                // open, so first_meal seen-state persists even if
                // the player quits mid-close; Briarford is a safe
                // boundary, and returning to Alba recovers the close.
                AutosaveIfSafe("dialogue " + triggerId);
                QueueDialogue(AlbaInteraction.CloseTrigger);
                return;
            }
            if (_dialogue != null && !_dialogue.IsOpen)
                AutosaveIfSafe("dialogue " + triggerId);
        }

        /// <summary>Dialogue label ID, once per step entry.
        /// ID only - authored lines live in the Ink content.</summary>
        private void ConsumeDialogueLabel()
        {
            string label;
            if (_chapter1 != null
                && _chapter1.TryConsumeDialogueLabel(out label))
            {
                _dialogueLabel = label;
                Debug.Log("[Gate1A] Dialogue label: " + label
                    + " (label ID, authored text in Ink)");
            }
        }

        /// <summary>
        /// Encounter boundary: pending difficulty applies here, never
        /// mid-telegraph. Token cap re-derives inside the encounter.
        /// </summary>
        private void ApplyDifficultyBoundary(string why)
        {
            bool applied = false;
            for (int i = 0; i < _encounters.Count; i++)
                applied |= _encounters[i]
                    .ApplyDifficultyAtEncounterBoundary();
            if (applied)
                Debug.Log("[Gate1A] Difficulty applied at " + why + ": "
                    + _difficulty.ActiveLabel + ", attack tokens "
                    + (_encounters.Count > 0
                        ? _encounters[0].Tokens.TokenCap : 0) + ".");
            else if (_difficulty != null
                     && _difficulty.ApplyAtEncounterBoundary())
                Debug.Log("[Gate1A] Difficulty applied at " + why + ": "
                    + _difficulty.ActiveLabel + ".");
        }

        /// <summary>
        /// Enemy/boss strike damage after difficulty: authored percent
        /// re-priced by DifficultyRules (band ceiling caps Hard, Story
        /// may go below the band floor), then the same-tick melt guard
        /// caps combined strikes landing in one sim tick.
        /// </summary>
        private double PricedStrikeDamage(TelegraphSpec spec)
        {
            double maxHp = _loop.Health.MaxHp;
            double percent = DifficultyRules.StrikeDamagePercent(
                spec.Tier, spec.DamagePercentOfMaxHp, _difficulty.Active);
            double allowed = DifficultyRules.CapSameTickDamagePercent(
                _sameTickStrikePercent + percent) - _sameTickStrikePercent;
            if (allowed < 0.0) allowed = 0.0;
            _sameTickStrikePercent += allowed;
            return maxHp * allowed;
        }

        private void PushHudState()
        {
            if (_hud == null || _elyra == null) return;
            bool bossBar = _boss.Engaged && !_boss.IsDead;
            HudState hudState = HudState.FromCombat(
                _loop.Health, _loop.Repair, _loop.Ultimate,
                _loop.Verb.Cooldowns, _loop.Verb.Eclipse,
                _loop.Verb.Forms, _loop.Verb.Unlocks,
                (float)_loop.Dash.CooldownRemainingSeconds,
                (float)_loop.DashCooldownTotalSeconds,
                Objective(),
                bossBar ? (_chapter1.BossName != ""
                    ? _chapter1.BossName
                    : Chapter1Content.BossDisplayName) : "",
                bossBar ? (float)_boss.Vitals.CurrentHp : 0f,
                bossBar ? (float)_boss.MaxHp : 0f,
                _boss.Phase);
            _hud.SetState(hudState);
            // Cooldown-ready owns its frequency: tick lands with the
            // HUD ready-pop, not a quiet fill (Dawnbrand = Ch.1 skill).
            bool dawnReady = hudState.Skill1.Ready;
            if (dawnReady && !_dawnbrandWasReady && _feel != null)
                _feel.PlayEvent(FeelEvent.DawnbrandReady);
            _dawnbrandWasReady = dawnReady;
            // Low-HP warn on entering the HUD's own LowHp state
            // (<=30%, LOW label + pulse are its visual twin),
            // re-armed only above 35% so threshold oscillation
            // cannot spam it. Priority: it must survive combat.
            if (hudState.LowHp && !_lowHpWarned)
            {
                _lowHpWarned = true;
                ProductionAudio.Play(
                    "sfx_low_hp_warn", 0.6f, true);
            }
            else if (hudState.HpFraction > 0.35f)
                _lowHpWarned = false;
        }

        private void SyncEnemyViews()
        {
            for (int i = 0; i < _enemyViews.Count; i++)
            {
                EnemyView view = _enemyViews[i];
                EnemyBrain brain = view.Actor.Brain;
                Vec2 ground = brain.Position;
                float height = _heightField != null ? _heightField.HeightAt(ground) : 0f;
                Vec2 render = IsoMath.GroundToRender(ground, height);
                view.Root.position = new Vector3(render.X, render.Y, 0f);
                int order = IsoMath.SortingOrder(ground, height);
                view.Body.sortingOrder = order + 2;
                view.Body.enabled = brain.State != EnemyState.Dead;

                // Alert cue once per aggro (Idle/Return -> Alert
                // edge; registry "once per aggro"), panned to the
                // enemy. Caster/Bruiser takes owed (loud missing).
                if (brain.State == EnemyState.Alert
                    && view.LastState != EnemyState.Alert
                    && view.LastState != EnemyState.Combat)
                    ProductionAudio.Play(
                        EnemyAudioKey(brain.Role, "alert"),
                        0.55f, false, 0f, AudioPanFor(ground));
                view.LastState = brain.State;

                // Stagger-break: channel interrupt landed (Caster
                // interrupt points reached; Brain.OnHit returned
                // true). Priority + panned: the telegraph the
                // player was reading just died, say so by ear.
                if (view.Actor.Interrupts > view.LastInterrupts)
                    ProductionAudio.Play(
                        "sfx_stagger_break", 0.75f, true, 0f,
                        AudioPanFor(ground));
                view.LastInterrupts = view.Actor.Interrupts;

                double hp = view.Actor.Vitals.CurrentHp;
                if (hp < view.LastHp)
                {
                    // White/hot flash 70 ms + pooled number, same frame
                    // as hitstop/SFX at the contact point.
                    view.FlashUntil = Time.unscaledTime
                        + (float)GameFeelRules.FlashSeconds;
                    if (_feel != null && view.LastHp > 0.0)
                        _feel.SpawnDamageNumber(
                            new Vector3(render.X, render.Y + 1.0f, 0f),
                            view.LastHp - hp, view.Actor.MaxHp,
                            DamageNumberKind.Enemy);
                    // Body layer under the weapon contact cue:
                    // per-role hit, or defeat on the HP-to-zero
                    // edge (burn kills included; exactly once
                    // because LastHp then sits at/below zero).
                    if (view.LastHp > 0.0 && hp <= 0.0)
                        ProductionAudio.Play(
                            EnemyAudioKey(brain.Role, "defeat"),
                            0.7f, false, 0f, AudioPanFor(ground));
                    else if (view.LastHp > 0.0)
                        ProductionAudio.Play(
                            EnemyAudioKey(brain.Role, "hit"),
                            0.45f, false, 0f, AudioPanFor(ground));
                }
                view.LastHp = hp;
                // Hot flash must read against the HD sprite's own
                // colours: overbright warm tint (values >1 lift
                // the sprite toward white), 70 ms, same frame as
                // the damage number. Was (1,0.92,0.85) on a white
                // base - effectively invisible.
                view.Body.color = Time.unscaledTime < view.FlashUntil
                    ? new Color(2.2f, 1.9f, 1.6f) : view.BaseColour;
                // cast256 frame: 8-dir row from telegraph/move
                // facing; attack col while telegraphing, walk cycle
                // while moving, breath idle otherwise. No flipX:
                // directions are authored rows.
                Vec2 face = brain.IsTelegraphing
                    ? brain.TelegraphDirection : brain.MoveIntent;
                string syncKey = RoleKey(brain.Role);
                if (syncKey != null)
                {
                    int row = ProductionArt.CharacterDirectionRow(
                        face.X, face.Y);
                    int col = brain.IsTelegraphing ? 6
                        : brain.MoveIntent.LengthSquared > 0.01f
                            ? 2 + (int)(Time.time * 7f
                                + view.Actor.Id) % 4
                            : (Mathf.Sin(Time.time * 2.2f
                                + view.Actor.Id) > 0f ? 1 : 0);
                    Sprite es = ProductionArt.CharacterFrame(
                        syncKey, row, col);
                    if (es != null && view.Body.sprite != es)
                        view.Body.sprite = es;
                    view.Body.flipX = false;
                }

                bool telegraphing = brain.IsTelegraphing;
                view.Telegraph.enabled = telegraphing;
                if (!telegraphing) view.WasTelegraphing = false;
                if (telegraphing)
                {
                    Vec2 origin = brain.TelegraphOrigin;
                    float reach = brain.Profile.PreferredRange + 0.6f;
                    // Wall-clipped read: the diamond shortens to the
                    // cover that will stop the strike, so standing
                    // behind the wall visibly leaves the telegraph.
                    Vec2 centre;
                    float clippedReach;
                    ClipTelegraph(origin, brain.TelegraphDirection, reach,
                        out centre, out clippedReach);
                    float originHeight = _heightField != null
                        ? _heightField.HeightAt(centre) : 0f;
                    Vec2 originRender = IsoMath.GroundToRender(centre, originHeight);
                    view.TelegraphRoot.position =
                        new Vector3(originRender.X, originRender.Y - 0.04f, 0f);
                    float progress = (float)brain.ActiveTelegraph.Progress;
                    // DRAWN == TRUE: full true radius from tick 0 (no
                    // grow-in); only the fill/lock column advances.
                    // Circle true radius 30 ground px = 0.625u at PPU48
                    // (ch1-vfx.json true_geometry); scale = radius/0.625.
                    float radius = Mathf.Max(0.2f, clippedReach);
                    // 256 telegraph sheets (env/VFX ticket B):
                    // same 2x1u diamond, tier by true radius.
                    Sprite tele = EnvVfx256View.TelegraphSprite(
                        radius, progress);
                    if (tele != null)
                    {
                        view.Telegraph.sprite = tele;
                        // Fill densifies + edge pulses to lock; the
                        // footprint itself never pulses (drawn = true).
                        view.Telegraph.color =
                            GameFeelDirector.TelegraphTint(progress);
                        float sc = radius / 0.625f;
                        view.TelegraphRoot.localScale =
                            new Vector3(sc, sc, 1f);
                    }
                    else
                    {
                        view.Telegraph.sprite =
                            GreyboxLevelBuilder.IsoDiamondSprite;
                        view.Telegraph.color = new Color(1f, 0f, 1f, 0.8f);
                        view.TelegraphRoot.localScale =
                            new Vector3(radius * 2f, radius * 2f, 1f);
                    }
                    view.Telegraph.sortingOrder =
                        IsoMath.SortingOrder(origin, originHeight) + 1;
                    if (!view.WasTelegraphing)
                    {
                        view.WasTelegraphing = true;
                        // Per-role telegraph identity (was frontline
                        // for every role), priority + panned so the
                        // warn reads by ear as well as shape.
                        // Caster/Bruiser takes owed (loud missing).
                        ProductionAudio.Play(
                            EnemyAudioKey(brain.Role, "telegraph"),
                            0.75f, true, 0f, AudioPanFor(ground));
                    }
                }
            }
        }

        private void SyncBossViews()
        {
            // Boss damage numbers on HP drop (ghost bar lags in HUD).
            double bossHp = _boss.Vitals.CurrentHp;
            if (_bossLastHp > bossHp && bossHp >= 0.0)
                _bossFlashUntil = Time.unscaledTime
                    + (float)GameFeelRules.FlashSeconds;
            if (_feel != null && _bossLastHp > bossHp && bossHp >= 0.0
                && GreyboxLevelBuilder.BossRenderer != null)
            {
                Vector3 bp = GreyboxLevelBuilder.BossRenderer
                    .transform.position;
                _feel.SpawnDamageNumber(
                    new Vector3(bp.x, bp.y + 1.4f, 0f),
                    _bossLastHp - bossHp, _boss.MaxHp,
                    DamageNumberKind.Boss);
            }
            _bossLastHp = bossHp;
            // New boss telegraph = its own warn cue, same frame the
            // shape appears (was silent; shape+sound, never colour alone).
            for (int i = 0; i < _boss.LiveTelegraphs.Count; i++)
            {
                BossTelegraph live = _boss.LiveTelegraphs[i];
                if (_bossTelegraphsSeen.Add(live) && _feel != null)
                    _feel.PlayEvent(
                        live.Kind == BossAttackKind.Slam
                            ? FeelEvent.BossTelegraphSlam
                            : live.Kind == BossAttackKind.Pool
                                ? FeelEvent.BossTelegraphPool
                                : FeelEvent.BossTelegraphSweep);
            }
            if (_boss.LiveTelegraphs.Count == 0)
                _bossTelegraphsSeen.Clear();
            // HD boss body: attack lean while telegraphing, breath
            // idle otherwise, hidden once dead (was: static
            // prop that stayed after death).
            SpriteRenderer bossSr = GreyboxLevelBuilder.BossRenderer;
            if (bossSr != null)
            {
                bossSr.enabled = !_boss.IsDead;
                if (!_boss.IsDead)
                {
                    Vec2 bface = _boss.LiveTelegraphs.Count > 0
                        ? _boss.LiveTelegraphs[0].Direction
                        : (_elyra.GroundPosition - _boss.Position);
                    int brow = ProductionArt.CharacterDirectionRow(
                        bface.X, bface.Y);
                    int bcol = _boss.LiveTelegraphs.Count > 0 ? 6
                        : (Mathf.Sin(Time.time * 1.4f) > 0f ? 1 : 0);
                    Sprite bs = ProductionArt.CharacterFrame(
                        "boss_remnant", brow, bcol);
                    if (bs != null && bossSr.sprite != bs)
                        bossSr.sprite = bs;
                    bossSr.color =
                        Time.unscaledTime < _bossFlashUntil
                            ? new Color(2.2f, 1.9f, 1.6f)
                            : Color.white;
                }
            }
            for (int i = 0; i < _bossTelegraphViews.Count; i++)
            {
                SpriteRenderer sr = _bossTelegraphViews[i];
                if (i >= _boss.LiveTelegraphs.Count)
                {
                    sr.enabled = false;
                    continue;
                }
                BossTelegraph t = _boss.LiveTelegraphs[i];
                Vec2 centre;
                float clippedReach = t.Radius;
                if (BossTelegraph.IsWallClippable(t.Kind))
                {
                    // Sweep clips along its cone direction; Slam clips
                    // toward Elyra (the lane the strike must travel).
                    // Pool is exempt and always draws in full.
                    Vec2 clipDir = t.Kind == BossAttackKind.Sweep
                        ? t.Direction
                        : (_elyra.GroundPosition - t.Origin).Normalized;
                    if (clipDir.LengthSquared < 1e-6f) clipDir = t.Direction;
                    ClipTelegraph(t.Origin, clipDir, t.Radius,
                        out centre, out clippedReach);
                    if (t.Kind == BossAttackKind.Sweep)
                        centre = centre + t.Direction * (t.Radius * 0.5f);
                }
                else centre = t.Origin;
                float height = _heightField != null ? _heightField.HeightAt(centre) : 2f;
                Vec2 render = IsoMath.GroundToRender(centre, height);
                sr.transform.position = new Vector3(render.X, render.Y - 0.04f, 0f);
                float progress = (float)t.Telegraph.Progress;
                // DRAWN == TRUE radius from tick 0; fill column only
                // advances. Pool = ring row, sweep = cone row, slam =
                // circle row (ch1-vfx.json true_geometry).
                int row = t.Kind == BossAttackKind.Pool ? 3
                    : t.Kind == BossAttackKind.Sweep ? 1 : 0;
                float trueRadius = row == 1 ? 52f / 48f : 0.625f;
                Sprite tele = ProductionArt.VfxFrame("telegraph", row,
                    ProductionArt.TelegraphColumn(progress));
                float radius = Mathf.Max(0.2f, clippedReach);
                if (tele != null)
                {
                    sr.sprite = tele;
                    sr.color = GameFeelDirector.TelegraphTint(progress);
                    float sc = radius / trueRadius;
                    sr.transform.localScale = new Vector3(sc, sc, 1f);
                }
                else
                {
                    sr.sprite = GreyboxLevelBuilder.IsoDiamondSprite;
                    sr.color = new Color(1f, 0f, 1f, 0.8f);
                    sr.transform.localScale =
                        new Vector3(radius * 2f, radius * 2f, 1f);
                }
                sr.sortingOrder = IsoMath.SortingOrder(centre, height) + 1;
                sr.enabled = true;
            }
        }

        /// <summary>
        /// Shorten a telegraph diamond to the first occluder along its
        /// strike lane: centre shifts back toward the origin and the
        /// forward reach becomes the clip distance. Unclipped, centre
        /// is the origin and reach is whole (the previous drawing).
        /// Greybox approximation of the clipped volume - the strike
        /// itself resolves on the exact origin->Elyra line.
        /// </summary>
        private void ClipTelegraph(Vec2 origin, Vec2 direction, float reach,
            out Vec2 centre, out float clippedReach)
        {
            centre = origin;
            clippedReach = reach;
            if (_los == null || direction.LengthSquared < 1e-6f) return;
            Vec2 dir = direction.Normalized;
            LineOfSightResult line = LevelLineOfSight.StrikeLine(
                _los, _heightField, origin, origin + dir * reach);
            if (line.Clear) return;
            clippedReach = reach * line.ClipFraction;
            centre = origin + dir * ((clippedReach - reach) * 0.5f);
        }

        /// <summary>
        /// HD white-crystal form weapon sprite (dual/sword/scythe
        /// candidates), element-tinted edge glow behind. Morph =
        /// shrink/orbit pulse. Candidate, not final.
        /// </summary>
        private void BuildFormVisual(Transform parent)
        {
            var root = new GameObject("CrystalForm");
            root.transform.SetParent(parent, false);
            _formVisualRoot = root.transform;
            _formEdge = MakeFormQuad(root.transform, "EdgeGlow", 3);
            _formCrystal = MakeFormQuad(root.transform, "WhiteCrystal", 4);
            SyncFormVisual();
        }

        private static SpriteRenderer MakeFormQuad(
            Transform parent, string name, int sortingOrder)
        {
            var go = new GameObject(name);
            go.transform.SetParent(parent, false);
            var sr = go.AddComponent<SpriteRenderer>();
            sr.sortingOrder = sortingOrder;
            return sr;
        }

        private void SyncFormVisual()
        {
            if (_formVisualRoot == null || _loop == null || _elyra == null)
                return;
            FormId form = _loop.Verb.IsMorphing
                ? _loop.Verb.Forms.PendingForm : _loop.CurrentForm;
            Color edge;
            switch (CrystalFormCatalog.GetForm(form).Element)
            {
                case Element.Radiance: edge = new Color(1f, 0.85f, 0.45f); break;
                case Element.Ember: edge = new Color(1f, 0.45f, 0.15f); break;
                case Element.Void: edge = new Color(0.42f, 0.16f, 0.72f); break;
                default: edge = Color.white; break;
            }
            float morphPulse = _loop.Verb.IsMorphing
                ? 0.55f + 0.45f * Mathf.Sin(Time.unscaledTime * 28f) : 1f;
            Vec2 facing = _elyra.FacingGround;
            _formVisualRoot.localPosition = new Vector3(
                facing.X * 0.55f, 0.75f + facing.Y * 0.28f, 0f);
            _formVisualRoot.localRotation = Quaternion.identity;
            string formKey = form == FormId.Sword ? "sword"
                : form == FormId.Scythe ? "scythe" : "dual";
            Sprite weapon = ProductionArt.FormWeapon(formKey);
            float wscale = (form == FormId.Scythe ? 0.62f : 0.52f)
                * morphPulse;
            _formCrystal.sprite = weapon;
            _formCrystal.transform.localScale =
                new Vector3(wscale, wscale, 1f);
            _formCrystal.transform.localPosition = Vector3.zero;
            _formCrystal.flipX = facing.X < -0.05f;
            _formCrystal.color = Color.white; // white crystal
            _formEdge.sprite = weapon;
            _formEdge.transform.localScale =
                new Vector3(wscale * 1.10f, wscale * 1.10f, 1f);
            _formEdge.transform.localPosition = Vector3.zero;
            _formEdge.flipX = _formCrystal.flipX;
            edge.a = 0.45f;
            _formEdge.color = edge; // element = edge glow only
        }

        private void BuildVfxView()
        {
            var go = new GameObject("VfxFlipbook");
            go.transform.SetParent(_elyra.transform, false);
            go.transform.localPosition = new Vector3(0f, 0.75f, 0f);
            _vfxSr = go.AddComponent<SpriteRenderer>();
            _vfxSr.enabled = false;
        }

        /// <summary>Play a VFX flipbook row at Elyra (slash/dawnbrand/
        /// unlock). Sheets are NOT final (re-QC FAIL); fixed sheets
        /// drop in via Resources copies with no code change.</summary>
        private void PlayVfx(string sheet, int row)
        {
            if (_vfxSr == null) return;
            _vfxSheet = sheet; _vfxRow = row;
            _vfxStart = Time.unscaledTime;
            _vfxSr.sprite = ProductionArt.VfxFrame(sheet, row, 0);
            _vfxSr.enabled = _vfxSr.sprite != null;
        }

        private void SyncVfxView()
        {
            if (_vfxSr == null || !_vfxSr.enabled) return;
            int frames = ProductionArt.VfxFrames(_vfxSheet);
            int frame = Mathf.FloorToInt((Time.unscaledTime - _vfxStart)
                * ProductionArt.VfxFps(_vfxSheet));
            if (frame >= frames) { _vfxSr.enabled = false; return; }
            _vfxSr.sprite = ProductionArt.VfxFrame(_vfxSheet, _vfxRow, frame);
            _vfxSr.sortingOrder = IsoMath.SortingOrder(
                _elyra.GroundPosition, _elyra.Band) + 6;
        }

        private static ElyraController BuildElyra()
        {
            var root = new GameObject("Elyra");
            var controller = root.AddComponent<ElyraController>();

                        // HD contact-shadow decal under the body (replaces the
            // procedural diamond), sorted under the body.
            var shadow = new GameObject("Shadow");
            shadow.transform.SetParent(root.transform, false);
            shadow.transform.localPosition = new Vector3(0f, -0.05f, 0f);
            shadow.transform.localScale = new Vector3(0.86f, 0.86f, 1f);
            var shadowSr = shadow.AddComponent<SpriteRenderer>();
            shadowSr.sprite = ProductionArt.ContactShadow(false);
            shadowSr.sortingOrder = 1;

            // Body: approved Elyra C hood-off candidate sheet (256),
            // loaded by ElyraSprite with no fallback sheet.
            var body = new GameObject("Body");
            body.transform.SetParent(root.transform, false);
            var bodySr = body.AddComponent<SpriteRenderer>();
            bodySr.sortingOrder = 2;
            ElyraSprite sprite = body.AddComponent<ElyraSprite>();
            sprite.EnsureInitialized();

            return controller;
        }

        private bool _showDebug;

        /// <summary>Candidate enemy HP bars + status icons over
        /// engaged/damaged enemies (bar_enemy_frame/fill,
        /// status_burn/mark). World-anchored, under the HUD;
        /// full-HP idle packs stay clean.</summary>
        private void DrawEnemyBars()
        {
            Camera cam = Camera.main;
            if (cam == null || _dialogue != null
                && _dialogue.IsOpen) return;
            float s = Mathf.Max(0.6f, Screen.height / 1080f);
            Texture2D frame = ProductionArt.UiTexture(
                "bar_enemy_frame");
            Texture2D fill = ProductionArt.UiTexture(
                "bar_enemy_fill");
            int previousDepth = GUI.depth;
            GUI.depth = 5; // under HUD (-10), over world
            for (int i = 0; i < _enemyViews.Count; i++)
            {
                EnemyView view = _enemyViews[i];
                EnemyBrain brain = view.Actor.Brain;
                if (brain.State == EnemyState.Dead) continue;
                double frac = view.Actor.MaxHp > 0.0
                    ? view.Actor.Vitals.CurrentHp
                        / view.Actor.MaxHp : 1.0;
                bool show = frac < 0.999
                    || brain.State == EnemyState.Alert
                    || brain.State == EnemyState.Combat;
                if (!show) continue;
                Vec2 ground = brain.Position;
                float height = _heightField != null
                    ? _heightField.HeightAt(ground) : 0f;
                Vec2 render = IsoMath.GroundToRender(
                    ground, height);
                Vector3 sp = cam.WorldToScreenPoint(new Vector3(
                    render.X, render.Y + 1.85f, 0f));
                if (sp.z < 0f) continue;
                float w = 110f * s, h = 17f * s;
                var bar = new Rect(sp.x - w * 0.5f,
                    Screen.height - sp.y - h * 0.5f, w, h);
                GUI.color = Color.white;
                if (frame != null) GUI.DrawTexture(bar, frame);
                if (fill != null && frac > 0.0)
                    GUI.DrawTextureWithTexCoords(
                        new Rect(bar.x, bar.y,
                            bar.width * (float)frac, bar.height),
                        fill, new Rect(0f, 0f, (float)frac, 1f));
                float iconX = bar.xMax + 4f * s;
                if (view.Actor.Vitals.IsBurning)
                {
                    Texture2D icon = ProductionArt.UiTexture(
                        "status_burn");
                    if (icon != null)
                    {
                        GUI.DrawTexture(new Rect(iconX, bar.y,
                            h, h), icon);
                        iconX += h + 2f * s;
                    }
                }
                if (view.Actor.Vitals.IsMarked)
                {
                    Texture2D icon = ProductionArt.UiTexture(
                        "status_mark");
                    if (icon != null)
                        GUI.DrawTexture(new Rect(iconX, bar.y,
                            h, h), icon);
                }
            }
            GUI.depth = previousDepth;
            GUI.color = Color.white;
        }

        private void OnGUI()
        {
            DrawEnemyBars();
            if (!_showDebug || _elyra == null) return;
            // Debug line sits below the HUD bars + objective (top-left).
            string flags = _elyra.HasResonance ? "dawnbrand_resonance" : "-";
            GUI.Label(new Rect(12, 190, 1100, 24),
                "Gate1A greybox | zone: " + _elyra.CurrentZoneId
                + " | band: " + _elyra.Band
                + " | HP " + (int)_loop.Health.CurrentHp + "/" + (int)_loop.Health.MaxHp
                + " | enemies: " + LiveEnemyCount()
                + " | boss: " + (_boss.IsDead ? "dead"
                    : (int)_boss.Vitals.CurrentHp + "hp p" + _boss.Phase)
                + " | form: " + _loop.CurrentForm
                + (_loop.Verb.IsMorphing
                    ? "->" + _loop.Verb.Forms.PendingForm : "")
                + " | flags: " + flags
                + " | step: " + (_chapter1 != null ? _chapter1.CurrentStepId : "-")
                + " | dialogue: " + (_dialogue != null && _dialogue.IsOpen
                    ? _dialogue.ActiveTrigger : _dialogueLabel)
                + " | difficulty: " + (_difficulty != null
                    ? _difficulty.ActiveLabel.ToString() : "-")
                + " | save: " + (_save != null ? _save.State.ToString() : "-")
                + " | WASD move, Shift run, Space dash, J attack, 1/2/3 form skills, Q ult, R repair, Tab form");
        }
    }
}
