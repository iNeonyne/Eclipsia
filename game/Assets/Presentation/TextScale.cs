// Accessibility text scale (integrator ticket C). One persisted
// setting every IMGUI text surface multiplies its base size by:
// dialogue body/hint/plate/choice, HUD label/small/bar (objective
// included), pause-menu rows, world-text sign toast, journal.
// Base sizes are authored so the DEFAULT (1.0) already meets the
// >=14dp body-text floor on POCO-class screens (31 ref-px at the
// 1080p reference; Tools/qa_perf_accessibility_audit.py checks);
// the scale then lets players go larger (up to 1.5x) or smaller.
// Persisted in PlayerPrefs; views rebuild styles when it changes
// (they fold Current into their styled-scale cache key).
using UnityEngine;

namespace Eclipsia.Presentation
{
    public static class TextScale
    {
        private const string PrefsKey = "eclipsia.accessibility.textScale";
        /// <summary>Offered steps; default 1.0 is index 1.</summary>
        public static readonly float[] Steps =
            { 0.85f, 1.0f, 1.15f, 1.3f, 1.5f };

        private static float _current = -1f;

        public static float Current
        {
            get
            {
                if (_current < 0f)
                    _current = Snap(PlayerPrefs.GetFloat(
                        PrefsKey, 1.0f));
                return _current;
            }
        }

        /// <summary>Nearest offered step (clamped to the range).</summary>
        public static float Snap(float value)
        {
            float best = Steps[1];
            float bestDelta = float.MaxValue;
            for (int i = 0; i < Steps.Length; i++)
            {
                float delta = Mathf.Abs(Steps[i] - value);
                if (delta < bestDelta)
                {
                    bestDelta = delta;
                    best = Steps[i];
                }
            }
            return best;
        }

        public static void Set(float value)
        {
            _current = Snap(value);
            PlayerPrefs.SetFloat(PrefsKey, _current);
            PlayerPrefs.Save();
        }

        /// <summary>Advance to the next step, wrapping to smallest.
        /// Returns the new scale (pause-menu cycle button).</summary>
        public static float CycleNext()
        {
            float current = Current;
            for (int i = 0; i < Steps.Length; i++)
            {
                if (Mathf.Abs(Steps[i] - current) < 0.001f)
                {
                    Set(Steps[(i + 1) % Steps.Length]);
                    return _current;
                }
            }
            Set(1.0f);
            return _current;
        }

        /// <summary>Scaled font size for a reference-pixel base.</summary>
        public static float Size(float baseRefPx, float screenScale)
        {
            return baseRefPx * screenScale * Current;
        }
    }
}
