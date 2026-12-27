using System.Collections.Generic;
using UnityEngine;

namespace Eclipsia.Gameplay
{
    /// <summary>
    /// Ch1 audio hooks (production CANDIDATE, not final: Neonyne
    /// listening verdict + POCO mix test still pending, see
    /// Docs/CH1-AUDIO-AUDIT.md). No voice acting; dialogue is text.
    ///
    /// - Pooled one-shots: 12 voices, round-robin. Non-priority cues
    ///   use voices 0..8 only; priority cues (telegraphs, player
    ///   hurt, death, resonance) use reserved voices 9..11 only, so
    ///   a footstep/UI flood can never steal or cut a telegraph, and
    ///   a 4th simultaneous priority cue steals the oldest priority
    ///   voice, never a normal one. Same-key retriggers inside
    ///   45 ms (30 ms priority) are dropped so stacked hits cannot
    ///   sum into clipping; distinct telegraphs are unaffected.
    /// - Music: two looping sources crossfaded over one bar
    ///   (72 BPM = 3.333 s, registry crossfade rule); same-key
    ///   PlayMusic is a no-op, never a restart. Combat stem layers
    ///   over explore via SetCombatLayer (sample-synced to the
    ///   active stem, 1-bar fade in, slower fade out; auto-off on
    ///   any non-explore stem). Caller owns aggro hysteresis.
    /// - Ambience: one looping source, 2 s crossfade on change.
    /// - Ducking: priority SFX duck music+ambience to 35% for the
    ///   cue length (max 2.5 s); open dialogue ducks to 55%
    ///   (SetDialogueDuck). Combined duck is the minimum.
    /// - Limiter note: Unity has no built-in master limiter here, so
    ///   the mix is protected by construction - voice cap, per-voice
    ///   volume cap 0.9, music base 0.45, priority ducking. A true
    ///   DSP limiter (AudioMixer compressor) is a later mix-pass
    ///   item, not claimed here.
    /// - Volumes: master/music/SFX/ambience groups, perceptual
    ///   (squared) 0..1, persisted in PlayerPrefs and driven by the
    ///   pause/sanctuary menu Audio page. No AudioMixer asset: these
    ///   group gains ARE the mixer (music/ambience sources ride them
    ///   every frame in Update, one-shots bake them at Play time).
    ///   Master multiplies every group, so 0 master = silence.
    /// Clips load from Resources/Production/Audio (byte copies of
    /// Assets/Audio candidates, checked by Tools/validate_audio.py).
    /// Missing clip = LogError once, no placeholder beep. Created by
    /// GreyboxBootstrap; Play() before creation drops the cue.
    /// </summary>
    public sealed class ProductionAudio : MonoBehaviour
    {
        private const int Voices = 12;
        private const int ReservedVoices = 3; // priority-only tail
        private const float MusicBase = 0.45f;
        private const float AmbienceBase = 0.5f;
        private const float PriorityDuck = 0.35f;
        private const float DialogueDuck = 0.55f;
        private const float BarSeconds = 240f / 72f; // 1 bar, 72 BPM

        private static ProductionAudio _instance;
        private readonly AudioSource[] _pool = new AudioSource[Voices];
        private readonly Dictionary<string, AudioClip> _clips =
            new Dictionary<string, AudioClip>();
        private AudioSource _musicA, _musicB, _ambienceA, _ambienceB;
        private AudioSource _combatLayer;
        private float _combatTarget;       // 0..1 requested intensity
        private float _combatLevel;        // 0..1 current layer gain
        private bool _ambienceOnA = true;
        private bool _musicOnA = true;
        private float _musicFade;          // 0..1 progress to active
        private float _musicFadeSeconds = BarSeconds;
        private float _ambienceFade = 1f;
        private int _next;
        private int _nextPriority = Voices - ReservedVoices;
        private readonly Dictionary<string, float> _lastPlay =
            new Dictionary<string, float>();
        private readonly Dictionary<string, int> _variantCursors =
            new Dictionary<string, int>();
        private float _duckUntil;
        private bool _dialogueDuck;
        private string _musicKey = "";
        private string _ambienceKey = "";

        // Persisted volume groups (pause-menu Audio page).
        // Setters clamp + stage PlayerPrefs; SaveVolumes flushes
        // (slider drag must not hit disk every frame).
        private const string MasterKey = "eclipsia.audio.master";
        private const string MusicKey = "eclipsia.audio.music";
        private const string SfxKey = "eclipsia.audio.sfx";
        private const string AmbienceKey = "eclipsia.audio.ambience";
        private static bool _volumesLoaded;
        private static float _masterVolume = 1f;
        private static float _musicVolume = 1f;
        private static float _sfxVolume = 1f;
        private static float _ambienceVolume = 1f;

        private static void LoadVolumes()
        {
            if (_volumesLoaded) return;
            _volumesLoaded = true;
            _masterVolume = ClampVolume(
                PlayerPrefs.GetFloat(MasterKey, 1f));
            _musicVolume = ClampVolume(
                PlayerPrefs.GetFloat(MusicKey, 1f));
            _sfxVolume = ClampVolume(
                PlayerPrefs.GetFloat(SfxKey, 1f));
            _ambienceVolume = ClampVolume(
                PlayerPrefs.GetFloat(AmbienceKey, 1f));
        }

        public static float ClampVolume(float v)
        {
            return float.IsNaN(v) ? 1f : Mathf.Clamp01(v);
        }

        /// <summary>Perceptual group gain under master:
        /// master^2 * group^2. 0 master or 0 group = silence,
        /// 1/1 = unity. Pure; unit-checkable without a scene.</summary>
        public static float EffectiveGain(float master, float group)
        {
            return Perceptual(master) * Perceptual(group);
        }

        public static float MasterVolume
        {
            get { LoadVolumes(); return _masterVolume; }
            set
            {
                LoadVolumes();
                _masterVolume = ClampVolume(value);
                PlayerPrefs.SetFloat(MasterKey, _masterVolume);
            }
        }

        public static float MusicVolume
        {
            get { LoadVolumes(); return _musicVolume; }
            set
            {
                LoadVolumes();
                _musicVolume = ClampVolume(value);
                PlayerPrefs.SetFloat(MusicKey, _musicVolume);
            }
        }

        public static float SfxVolume
        {
            get { LoadVolumes(); return _sfxVolume; }
            set
            {
                LoadVolumes();
                _sfxVolume = ClampVolume(value);
                PlayerPrefs.SetFloat(SfxKey, _sfxVolume);
            }
        }

        public static float AmbienceVolume
        {
            get { LoadVolumes(); return _ambienceVolume; }
            set
            {
                LoadVolumes();
                _ambienceVolume = ClampVolume(value);
                PlayerPrefs.SetFloat(AmbienceKey, _ambienceVolume);
            }
        }

        /// <summary>Flush staged volume prefs to disk. Pause menu
        /// calls this on slider release and on close.</summary>
        public static void SaveVolumes()
        {
            LoadVolumes();
            PlayerPrefs.Save();
        }
        public static string CurrentMusicKey
        {
            get { return _instance != null ? _instance._musicKey : ""; }
        }
        public static string CurrentAmbienceKey
        {
            get { return _instance != null ? _instance._ambienceKey : ""; }
        }

        public static ProductionAudio Ensure(Transform parent)
        {
            if (_instance != null) return _instance;
            var go = new GameObject("ProductionAudio");
            if (parent != null) go.transform.SetParent(parent, false);
            _instance = go.AddComponent<ProductionAudio>();
            _instance.Build();
            return _instance;
        }

        private void Build()
        {
            LoadVolumes();
            for (int i = 0; i < Voices; i++)
                _pool[i] = MakeSource(false);
            _musicA = MakeSource(true);
            _musicB = MakeSource(true);
            _combatLayer = MakeSource(true);
            _ambienceA = MakeSource(true);
            _ambienceB = MakeSource(true);
        }

        private AudioSource MakeSource(bool loop)
        {
            var s = gameObject.AddComponent<AudioSource>();
            s.playOnAwake = false;
            s.loop = loop;
            s.spatialBlend = 0f;
            s.volume = 0f;
            return s;
        }

        private AudioClip Clip(string key)
        {
            AudioClip clip;
            if (_clips.TryGetValue(key, out clip)) return clip;
            clip = Resources.Load<AudioClip>("Production/Audio/" + key);
            if (clip == null)
                Debug.LogError("[audio-candidate] clip MISSING: " + key
                    + " - no placeholder sound");
            _clips[key] = clip;
            return clip;
        }

        /// <summary>Pooled one-shot. priority=true ducks music and
        /// uses a reserved voice. pitchJitter is +/- fraction.
        /// pan -1..1 (clamped +/-0.7 so a telegraph never vanishes
        /// in one earbud); callers with a direction should pass the
        /// sign of (source - player) x. Same-key retriggers inside
        /// the cooldown are dropped (anti-stack/clipping).</summary>
        public static void Play(string key, float volume = 0.8f,
                                bool priority = false,
                                float pitchJitter = 0f,
                                float pan = 0f)
        {
            if (_instance == null) return; // edit-mode capture: silent
            float now = Time.unscaledTime;
            float last;
            if (_instance._lastPlay.TryGetValue(key, out last)
                && now - last < (priority ? 0.03f : 0.045f))
                return;
            AudioClip clip = _instance.Clip(key);
            if (clip == null) return;
            _instance._lastPlay[key] = now;
            AudioSource voice;
            if (priority)
            {
                voice = _instance._pool[_instance._nextPriority];
                _instance._nextPriority = Voices - ReservedVoices
                    + (_instance._nextPriority
                       - (Voices - ReservedVoices) + 1)
                      % ReservedVoices;
            }
            else
            {
                voice = _instance._pool[_instance._next];
                _instance._next =
                    (_instance._next + 1) % (Voices - ReservedVoices);
            }
            voice.Stop();
            voice.clip = clip;
            voice.pitch = pitchJitter > 0f
                ? 1f + Random.Range(-pitchJitter, pitchJitter) : 1f;
            voice.panStereo = Mathf.Clamp(pan, -0.7f, 0.7f);
            voice.volume = Mathf.Clamp(volume, 0f, 0.9f)
                * EffectiveGain(MasterVolume, SfxVolume);
            voice.Play();
            if (priority)
                _instance._duckUntil = now
                    + Mathf.Min(clip.length, 2.5f);
        }

        /// <summary>Play baseKey_1..baseKey_count, rotating takes so
        /// repeats do not fatigue (footsteps, swings, hits, dash).
        /// Cursor is per base key: interleaved swing/hit/step calls
        /// no longer skew each other's rotation.</summary>
        public static void PlayVariant(string baseKey, int count,
                                       float volume = 0.8f,
                                       bool priority = false,
                                       float pan = 0f)
        {
            if (_instance == null || count < 1) return;
            int cursor;
            _instance._variantCursors.TryGetValue(baseKey, out cursor);
            _instance._variantCursors[baseKey] = cursor + 1;
            Play(baseKey + "_" + (cursor % count + 1),
                 volume, priority, 0.03f, pan);
        }

        /// <summary>Adaptive combat layer hook (registry G-01:
        /// combat percussion layers over explore, same 72 BPM /
        /// 8-bar loop). intensity 0..1; fades in over 1 bar, out
        /// over 2 bars. Sample-synced to the active stem on entry
        /// so bars never drift. Caller owns hysteresis (aggro on,
        /// clear + delay off) - this only moves gain. No-op gain
        /// while a non-explore stem (boss/sanctuary/close) plays.</summary>
        public static void SetCombatLayer(float intensity)
        {
            if (_instance == null) return;
            _instance._combatTarget = Mathf.Clamp01(intensity);
            if (_instance._combatTarget > 0f
                && _instance._musicKey
                    == "music_west_explore_stem"
                && !_instance._combatLayer.isPlaying)
            {
                AudioClip clip =
                    _instance.Clip("music_west_combat_stem");
                if (clip == null) return;
                AudioSource active = _instance._musicOnA
                    ? _instance._musicA : _instance._musicB;
                _instance._combatLayer.clip = clip;
                _instance._combatLayer.volume = 0f;
                _instance._combatLayer.Play();
                // Same length/rate as explore: lock phase to it.
                if (active.isPlaying && active.clip != null
                    && active.clip.frequency == clip.frequency)
                    _instance._combatLayer.timeSamples =
                        active.timeSamples % clip.samples;
            }
        }

        public static float CombatLayerLevel
        {
            get { return _instance != null
                ? _instance._combatLevel : 0f; }
        }

        public static void PlayMusic(string key)
        {
            PlayMusic(key, BarSeconds);
        }

        public static void PlayMusic(string key, float fadeSeconds)
        {
            if (_instance == null || _instance._musicKey == key) return;
            AudioClip clip = _instance.Clip(key);
            if (clip == null) return;
            _instance._musicKey = key;
            if (key != "music_west_explore_stem")
                _instance._combatTarget = 0f; // boss/sanctuary own mix
            _instance._musicOnA = !_instance._musicOnA;
            AudioSource next = _instance._musicOnA
                ? _instance._musicA : _instance._musicB;
            next.clip = clip;
            next.volume = 0f;
            next.Play();
            _instance._musicFade = 0f;
            _instance._musicFadeSeconds = Mathf.Max(0.05f, fadeSeconds);
        }

        public static void StopMusic()
        {
            if (_instance == null) return;
            _instance._musicKey = "";
            _instance._combatTarget = 0f;
            _instance._combatLevel = 0f;
            _instance._combatLayer.Stop();
            _instance._combatLayer.volume = 0f;
            _instance._musicA.Stop();
            _instance._musicB.Stop();
            _instance._musicA.volume = 0f;
            _instance._musicB.volume = 0f;
        }

        public static void PlayAmbience(string key)
        {
            if (_instance == null || _instance._ambienceKey == key)
                return;
            AudioClip clip = _instance.Clip(key);
            if (clip == null) return;
            _instance._ambienceKey = key;
            _instance._ambienceOnA = !_instance._ambienceOnA;
            AudioSource next = _instance._ambienceOnA
                ? _instance._ambienceA : _instance._ambienceB;
            next.clip = clip;
            next.volume = 0f;
            next.Play();
            _instance._ambienceFade = 0f;
        }

        public static void StopAmbience()
        {
            if (_instance == null) return;
            _instance._ambienceKey = "";
            _instance._ambienceA.Stop();
            _instance._ambienceB.Stop();
            _instance._ambienceA.volume = 0f;
            _instance._ambienceB.volume = 0f;
        }

        /// <summary>Text dialogue open: music/ambience to 55%.</summary>
        public static void SetDialogueDuck(bool open)
        {
            if (_instance != null) _instance._dialogueDuck = open;
        }

        private static float Perceptual(float v)
        {
            v = Mathf.Clamp01(v);
            return v * v;
        }

        private void Update()
        {
            if (_musicA == null) return;
            float dt = Time.unscaledDeltaTime;
            float duck = 1f;
            if (Time.unscaledTime < _duckUntil)
                duck = Mathf.Min(duck, PriorityDuck);
            if (_dialogueDuck) duck = Mathf.Min(duck, DialogueDuck);

            // Music crossfade (equal-power-ish via sqrt curves).
            if (_musicFade < 1f)
                _musicFade = Mathf.Min(1f,
                    _musicFade + dt / _musicFadeSeconds);
            float musicLevel = MusicBase
                * EffectiveGain(MasterVolume, MusicVolume) * duck;
            AudioSource active = _musicOnA ? _musicA : _musicB;
            AudioSource fading = _musicOnA ? _musicB : _musicA;
            float targetActive = musicLevel * Mathf.Sqrt(_musicFade);
            float targetFading =
                musicLevel * Mathf.Sqrt(1f - _musicFade);
            // Fast attack on duck, slower release: MoveTowards rates.
            active.volume = Move(active.volume, targetActive, dt);
            fading.volume = Move(fading.volume, targetFading, dt);
            if (_musicFade >= 1f && fading.isPlaying
                && fading.volume <= 0.001f)
                fading.Stop();

            // Combat layer: in over 1 bar, out over 2 bars (removal
            // slower than addition). Gain rides the same ducked
            // music level; explore+combat summed peak at this base
            // is ~-7 dBFS, so no limiter is needed for the layer.
            // Contract: layer sounds only over the explore stem.
            // PlayMusic zeroes the target on stem change, but a
            // caller re-asserting intensity during boss/sanctuary/
            // close (or before any stem) must not resurrect it.
            float combatGoal =
                _musicKey == "music_west_explore_stem"
                    ? _combatTarget : 0f;
            // Target asserted under another stem starts here when
            // explore returns, even if the caller does not re-call.
            if (combatGoal > 0f && !_combatLayer.isPlaying)
                SetCombatLayer(_combatTarget);
            float combatRate = combatGoal > _combatLevel
                ? dt / BarSeconds : dt / (2f * BarSeconds);
            _combatLevel = Mathf.MoveTowards(
                _combatLevel, combatGoal, combatRate);
            if (_combatLayer.isPlaying)
            {
                _combatLayer.volume =
                    musicLevel * 0.9f * _combatLevel;
                if (_combatLevel <= 0.001f && combatGoal <= 0f)
                    _combatLayer.Stop(); // inactive stems paused
            }

            if (_ambienceFade < 1f)
                _ambienceFade = Mathf.Min(1f, _ambienceFade + dt / 2f);
            float ambLevel = _ambienceKey == "" ? 0f
                : AmbienceBase
                    * EffectiveGain(MasterVolume, AmbienceVolume)
                    * duck;
            AudioSource ambActive = _ambienceOnA ? _ambienceA : _ambienceB;
            AudioSource ambFading = _ambienceOnA ? _ambienceB : _ambienceA;
            ambActive.volume = Move(ambActive.volume,
                ambLevel * Mathf.Sqrt(_ambienceFade), dt);
            ambFading.volume = Move(ambFading.volume,
                ambLevel * Mathf.Sqrt(1f - _ambienceFade), dt);
            if (_ambienceFade >= 1f && ambFading.isPlaying
                && ambFading.volume <= 0.001f)
                ambFading.Stop();
        }

        private static float Move(float current, float target, float dt)
        {
            float rate = target < current ? 2.5f : 0.8f; // duck fast
            return Mathf.MoveTowards(current, target, dt * rate);
        }

        private void OnApplicationPause(bool paused)
        {
            AudioListener.pause = paused;
        }

        private void OnDestroy()
        {
            if (_instance == this) _instance = null;
        }
    }
}
