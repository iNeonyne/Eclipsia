// OW-2 optional main-quest marker/compass (canon §30.4; Neonyne,
// 2026-12-27). Pure C#, no UnityEngine. Candidate only.
//
// Rules encoded here, not left to the view:
//  - Default OFF (GuidanceSettings); snapshot is invisible until
//    the player opts in. Journal + landmarks lead by default.
//  - Direction only: the snapshot carries a bearing tick and a
//    cardinal label, never a distance — no pin-chase readout.
//  - The tick hides on arrival (within ArriveRadius) so the last
//    metres belong to the place/person, not the marker.
//  - Terminal step (chapter complete) has no target at all.
// Bearings: 0 = north (+Y world), 90 = east (+X), clockwise.
// The HUD hook passes Elyra's heading in the same convention; the
// isometric screen rotation is the integrator's one conversion.
using System;
using Eclipsia.Core;
using Eclipsia.Data;
using Eclipsia.Gameplay.Content;

namespace Eclipsia.Gameplay.Guidance
{
    /// <summary>What the HUD compass strip may draw this push.
    /// Visible=false means draw nothing (default state).</summary>
    public struct CompassSnapshot
    {
        public bool Visible;
        /// <summary>Target bearing relative to heading, -180..180.
        /// 0 = straight ahead, + = to the right (east of heading).</summary>
        public float RelativeBearingDeg;
        /// <summary>Elyra's heading, 0..360, for cardinal ticks.</summary>
        public float HeadingDeg;
        /// <summary>Cardinal label of the target bearing: N/NE/E/SE/S/SW/W/NW.</summary>
        public string Cardinal;
        /// <summary>True when inside ArriveRadius (tick hidden).</summary>
        public bool Arrived;
    }

    public static class MainQuestCompass
    {
        /// <summary>Within this many world units of the anchor the
        /// tick hides: the journal's place/person has been reached.
        /// Candidate number for playtest tuning.</summary>
        public const float ArriveRadius = 3f;

        /// <summary>Compass strip shows bearings within ±this of
        /// heading; beyond it the tick pins to the strip edge.</summary>
        public const float StripHalfAngleDeg = 90f;

        public static float Normalize360(float deg)
        {
            deg %= 360f;
            return deg < 0f ? deg + 360f : deg;
        }

        /// <summary>Signed smallest turn from heading to bearing,
        /// -180..180.</summary>
        public static float RelativeBearing(float headingDeg, float bearingDeg)
        {
            float rel = Normalize360(bearingDeg - headingDeg);
            return rel > 180f ? rel - 360f : rel;
        }

        /// <summary>Bearing from one world point to another,
        /// 0 = north (+Y), clockwise. Coincident points = 0.</summary>
        public static float BearingDeg(Vec2 from, Vec2 to)
        {
            Vec2 d = to - from;
            if (d.LengthSquared < 1e-6f) return 0f;
            return Normalize360(
                (float)(Math.Atan2(d.X, d.Y) * 180.0 / Math.PI));
        }

        public static string CardinalFor(float bearingDeg)
        {
            string[] names =
                { "N", "NE", "E", "SE", "S", "SW", "W", "NW" };
            int i = (int)Math.Floor(
                (Normalize360(bearingDeg) + 22.5f) / 45f) % 8;
            return names[i];
        }

        /// <summary>
        /// Main-quest anchor for a chain step: the step's authored
        /// anchor prop centre, else its zone centre. False when the
        /// step has no target (terminal step, unknown step, or the
        /// level lacks the anchor — never invent a pin).
        /// </summary>
        public static bool TryTargetForStep(
            LevelDef level, string stepId, out Vec2 target)
        {
            target = Vec2.Zero;
            if (level == null) return false;
            Chapter1Step step = Chapter1Content.StepById(stepId);
            if (step == null || !step.CompletesOn.HasValue) return false;
            if (!string.IsNullOrEmpty(step.AnchorPropId))
            {
                for (int i = 0; i < level.Props.Count; i++)
                {
                    if (level.Props[i].Id != step.AnchorPropId) continue;
                    target = level.Props[i].Footprint.Center;
                    return true;
                }
            }
            for (int i = 0; i < level.Zones.Count; i++)
            {
                if (level.Zones[i].Id != step.ZoneId) continue;
                target = level.Zones[i].Rect.Center;
                return true;
            }
            return false;
        }

        /// <summary>The one snapshot builder. Invisible when the
        /// toggle is off, the step has no target, or Elyra has
        /// arrived — the view never re-decides these rules.</summary>
        public static CompassSnapshot Snapshot(
            GuidanceSettings settings, LevelDef level, string stepId,
            Vec2 playerPosition, float headingDeg)
        {
            var snap = new CompassSnapshot
            {
                Visible = false,
                RelativeBearingDeg = 0f,
                HeadingDeg = Normalize360(headingDeg),
                Cardinal = "",
                Arrived = false,
            };
            Vec2 target;
            if (!TryTargetForStep(level, stepId, out target))
                return snap;
            float distSq = (target - playerPosition).LengthSquared;
            snap.Arrived = distSq <= ArriveRadius * ArriveRadius;
            float bearing = BearingDeg(playerPosition, target);
            snap.RelativeBearingDeg =
                RelativeBearing(headingDeg, bearing);
            snap.Cardinal = CardinalFor(bearing);
            snap.Visible = settings != null
                && settings.MainQuestMarkerCompassEnabled
                && !snap.Arrived;
            return snap;
        }

        /// <summary>
        /// Strip layout math for the HUD hook: x offset as a
        /// fraction of strip half-width (-1..1) for a relative
        /// bearing, pinned at the edge beyond ±StripHalfAngleDeg.
        /// Pure so the view is draw-only and this is testable.
        /// </summary>
        public static float StripOffsetFraction(float relativeBearingDeg)
        {
            float f = relativeBearingDeg / StripHalfAngleDeg;
            return f < -1f ? -1f : (f > 1f ? 1f : f);
        }

        /// <summary>Strip offset for a cardinal tick (N=0, E=90,
        /// S=180, W=270) given heading; false when the cardinal is
        /// behind Elyra and should not be drawn.</summary>
        public static bool TryCardinalStripOffset(
            float headingDeg, float cardinalBearingDeg, out float fraction)
        {
            float rel = RelativeBearing(headingDeg, cardinalBearingDeg);
            fraction = StripOffsetFraction(rel);
            return rel >= -StripHalfAngleDeg
                && rel <= StripHalfAngleDeg;
        }
    }
}
