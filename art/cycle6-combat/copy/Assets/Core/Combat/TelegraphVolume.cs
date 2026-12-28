// Telegraph geometry: the SINGLE source for strike truth and drawn shape
// (A2 telegraph audit, 2026-12-27). Pure C#, no UnityEngine.
//
// Semantics (presentation-only decision, NO balance change): the drawn
// shape is the strike volume expanded by PlayerRadius, so
//   "Elyra's foot centre inside the drawn shape  <=>  strike hits"
// (wall-clip and dash i-frames excepted; both are communicated
// separately). Contains(centre, playerRadius) reproduces today's
// EnemyStrikeVolume.Overlaps / BossTelegraph.Overlaps / ArcHitTest
// exactly; WriteOutline returns the ground-space polygon of that same
// expanded shape. Strike code and TelegraphView both read this struct,
// so drawn-vs-strike drift is impossible by construction.
//
// Per shape, expanded by pr = playerRadius:
//   Circle: disc radius Reach + pr.
//   Ring:   annulus InnerRadius - pr .. Reach + pr (centre stays safe).
//   Cone:   sector ArcDegrees at Reach + pr, union point-blank disc
//           pr + ArcHitTest.PointBlankUnits (0.25) - the disc behind
//           the attacker is drawn too, it really hits.
//   Line:   rectangle along [-pr, Length + pr] x lateral
//           +/-(HalfWidth + pr), square corners (code has square
//           corners, so the drawing must too).
using System;

namespace Eclipsia.Core.Combat
{
    /// <summary>Telegraph palette: SINGLE source (cycle-4, D1 pin fix).
    /// Presentation aliases these values and the self-tests read them
    /// directly, so a colour edit cannot drift past the readability
    /// gates the way the old duplicated literals in the self-test could
    /// (Core cannot reference Presentation; the palette lives here).
    /// Standard fill is warm coral; Signature (Q-9 patch) overrides the
    /// fill hue to magenta-pink but reuses the edge tones and the
    /// two-tone fill checker. Dark red = danger only; white crystals
    /// and purple corruption stay distinct families.</summary>
    public static class TelegraphPalette
    {
        public const float FillR = 1f, FillG = 0.44f, FillB = 0.20f;
        /// <summary>Signature (Q-9) fill hue, cycle-6: magenta-pink.
        /// Until cycle-6 this hue existed only in the Python contrast
        /// model - the view drew Signature in the standard coral, so
        /// the measured 1.724:1 Signature area metric described a
        /// colour nothing rendered. Cycle-6 also retuned the hue
        /// (0.85/0.08/0.35 -> 0.80/0.22/0.45): the old hue's CVD
        /// fill-area metric measured 1.231 (protan, near-black),
        /// under the 1.4 target; the new hue measures 1.46 CVD /
        /// 1.80 area / 1.74 grayscale vs coral. Candidate hue -
        /// dark-magenta vs corruption-purple human read NOT RUN.
        /// It now lives here (single source)
        /// and TelegraphView selects it by tier; the self-tests pin
        /// its separation from the standard fill and its dark-cell
        /// tone split under TelegraphFillPattern.</summary>
        public const float SignatureFillR = 0.80f,
            SignatureFillG = 0.22f, SignatureFillB = 0.45f;
        public const float EdgeDarkR = 0.14f, EdgeDarkG = 0.01f,
            EdgeDarkB = 0.04f;
        public const float EdgeBrightR = 1f, EdgeBrightG = 0.88f,
            EdgeBrightB = 0.72f;
        /// <summary>Two-tone fill checker (cycle-4 fill fix): on-texels
        /// alternate bright fill and fill x this scale, so one cell tone
        /// contrasts on every ground family. At 0.20 the best cell tone
        /// measures >=2.40:1 area metric (>=1.69:1 best cell vs ground)
        /// on every core ground at progress-0 alpha
        /// (was 1.251:1 single-tone, under the 1.4 area-support target;
        /// amber fill rejected - Ember/danger identity risk). Those
        /// numbers only hold where a dark cell exists: cycle-5 fixed
        /// the parity correlation that left Light/Standard with none
        /// (see TelegraphFillPattern).</summary>
        public const float FillDarkCellScale = 0.20f;
        /// <summary>Fill alpha cap: three overlaps must not white out.</summary>
        public const float FillAlphaCap = 0.62f;
    }

    /// <summary>
    /// Fill pattern: SINGLE source (cycle-5 checker-parity fix).
    /// Presentation builds its 16x16 tile from these functions and the
    /// Core self-tests measure them directly, so pattern logic cannot
    /// drift past the readability gates in view-only code (the cycle-4
    /// D1 lesson, applied to pattern as well as palette).
    ///
    /// The cycle-4 tile split on-texel tone by (x + y) parity, but the
    /// Bayer on-set is parity-correlated: every low Bayer value sits
    /// on an even-parity cell, so Light (coverage 0.17) and Standard
    /// (0.33) got ZERO dark cells (single-tone fill, 1.251:1 on grass,
    /// under the 1.4 target) and Heavy/Signature only 20%/33% dark.
    /// The cycle-4 contrast numbers assumed a dark cell exists; for
    /// two of four tiers it did not. Dark assignment here uses
    /// (x + (y >> 1)) parity, which is decorrelated from the Bayer
    /// threshold: measured dark share of on-texels is Light 16/48,
    /// Standard 48/80, Heavy 80/160, Signature 96/192, and every
    /// 4x4-texel (0.25u) window of every tier holds both tones with
    /// minor share >= 1/3 (self-test pinned). Coverage, footprint,
    /// alpha and tier density are unchanged; only tone assignment
    /// moves. Coordinates are tile texels; x/y may be any int (the
    /// functions are periodic), so origin-anchored UV phase is stable.
    /// </summary>
    public static class TelegraphFillPattern
    {
        /// <summary>Tile edge in texels; one tile per ground unit, so
        /// cells are 1/16u.</summary>
        public const int TileSize = 16;
        /// <summary>Alpha of an on-texel (before FillAlphaCap/progress).</summary>
        public const float OnAlpha = 1f;
        /// <summary>Alpha of an off-texel: faint tint so the whole
        /// footprint reads, never a second boundary.</summary>
        public const float OffAlpha = 0.22f;

        // 4x4 Bayer ordered-dither ranks.
        private static readonly int[,] Bayer =
        {
            { 0, 8, 2, 10 }, { 12, 4, 14, 6 },
            { 3, 11, 1, 9 }, { 15, 7, 13, 5 },
        };

        /// <summary>Is texel (x, y) an on-texel at this tier coverage?</summary>
        public static bool IsOn(int x, int y, float coverage)
        {
            float threshold = (Bayer[y & 3, x & 3] + 0.5f) / 16f;
            return threshold < coverage;
        }

        /// <summary>Does an on-texel at (x, y) take the dark cell tone?
        /// NEVER (x + y) parity: it is Bayer-correlated (see above).</summary>
        public static bool IsDarkCell(int x, int y)
        {
            return ((x + (y >> 1)) & 1) == 1;
        }

        /// <summary>RGB tone scale for a texel (1 = bright fill,
        /// FillDarkCellScale = dark cell; off-texels stay bright-tinted
        /// at OffAlpha).</summary>
        public static float ToneScale(int x, int y, float coverage)
        {
            return IsOn(x, y, coverage) && IsDarkCell(x, y)
                ? TelegraphPalette.FillDarkCellScale : 1f;
        }

        /// <summary>Texel alpha for a texel at this tier coverage.</summary>
        public static float Alpha(int x, int y, float coverage)
        {
            return IsOn(x, y, coverage) ? OnAlpha : OffAlpha;
        }
    }

    /// <summary>One telegraph's ground-space strike volume, snapshotted
    /// at windup begin (origin + direction never re-aimed).</summary>
    public readonly struct TelegraphVolume
    {
        /// <summary>Elyra foot radius the drawn shape is expanded by.
        /// GreyboxBootstrap.PlayerRadius must stay equal to this.</summary>
        public const float DefaultPlayerRadius = 0.3f;

        // Enemy geometry constants, formerly duplicated in
        // EnemyStrikeVolume (EnemyActor.cs). They live here now; the
        // integrator swap deletes the copies there.
        public const float EnemyReachOffset = 0.6f;   // reach = preferred + 0.6
        public const float EnemyRingInner = 1.2f;     // ring safe inside 1.2
        public const float EnemyConeArcDegrees = 120f;
        public const float EnemyLineExtraLength = 1.2f; // length = preferred + 1.2
        public const float EnemyLineHalfWidth = 0.7f;

        // Boss geometry (Q-3/Q-9 spec): single source for the boss
        // integrator; BossRemnant constants must match these (or be
        // replaced by the factories below). Signature is the proposed
        // phase-3 ring: 1.05 s windup (TelegraphRules), inner 1.8 /
        // outer 4.2, drawn annulus 1.5..4.5 at pr=0.3, replacing one
        // pool slot so the shared <=3 cap holds. No new canon/name:
        // naming/encounter sign-off stays with design (spec section 5).
        public const float BossSweepReach = 3.6f;
        public const float BossSweepArcDegrees = 130f;
        public const float BossSlamRadius = 3.4f;
        public const float BossPoolRadius = 1.8f;
        public const float SignatureInnerRadius = 1.8f;
        public const float SignatureOuterRadius = 4.2f;

        public readonly TelegraphShape Shape;
        public readonly Vec2 Origin;
        /// <summary>Unit facing for Cone/Line; (0,-1) fallback if the
        /// snapshot direction was degenerate (unreachable in play:
        /// EnemyBrain keeps the last valid facing).</summary>
        public readonly Vec2 Direction;
        /// <summary>Circle/Ring outer radius, Cone reach. Unused by Line.</summary>
        public readonly float Reach;
        /// <summary>Cone only, total arc in degrees.</summary>
        public readonly float ArcDegrees;
        /// <summary>Line only, half-width before player-radius expansion.</summary>
        public readonly float HalfWidth;
        /// <summary>Ring only, safe-centre radius before expansion.</summary>
        public readonly float InnerRadius;
        /// <summary>Line only, forward length from origin.</summary>
        public readonly float Length;

        public TelegraphVolume(TelegraphShape shape, Vec2 origin, Vec2 direction,
            float reach, float arcDegrees, float halfWidth,
            float innerRadius, float length)
        {
            Shape = shape;
            Origin = origin;
            Direction = direction.LengthSquared > 1e-8f
                ? direction.Normalized : new Vec2(0f, -1f);
            Reach = reach > 0f ? reach : 0f;
            ArcDegrees = arcDegrees > 0f ? arcDegrees : 0f;
            HalfWidth = halfWidth > 0f ? halfWidth : 0f;
            InnerRadius = innerRadius > 0f ? innerRadius : 0f;
            Length = length > 0f ? length : 0f;
        }

        public static TelegraphVolume Circle(Vec2 origin, float radius)
        {
            return new TelegraphVolume(TelegraphShape.Circle, origin,
                new Vec2(0f, -1f), radius, 0f, 0f, 0f, 0f);
        }

        public static TelegraphVolume Ring(Vec2 origin, float innerRadius, float outerRadius)
        {
            return new TelegraphVolume(TelegraphShape.Ring, origin,
                new Vec2(0f, -1f), outerRadius, 0f, 0f, innerRadius, 0f);
        }

        public static TelegraphVolume Cone(Vec2 origin, Vec2 direction,
            float reach, float arcDegrees)
        {
            return new TelegraphVolume(TelegraphShape.Cone, origin, direction,
                reach, arcDegrees, 0f, 0f, 0f);
        }

        public static TelegraphVolume Line(Vec2 origin, Vec2 direction,
            float length, float halfWidth)
        {
            return new TelegraphVolume(TelegraphShape.Line, origin, direction,
                0f, 0f, halfWidth, 0f, length);
        }

        /// <summary>Enemy volume from role shape + preferred range,
        /// exactly the geometry EnemyStrikeVolume used to re-derive.</summary>
        public static TelegraphVolume ForEnemy(TelegraphShape shape, Vec2 origin,
            Vec2 direction, float preferredRange)
        {
            float reach = preferredRange + EnemyReachOffset;
            switch (shape)
            {
                case TelegraphShape.Ring:
                    return Ring(origin, EnemyRingInner, reach);
                case TelegraphShape.Cone:
                    return Cone(origin, direction, reach, EnemyConeArcDegrees);
                case TelegraphShape.Line:
                    return Line(origin, direction,
                        preferredRange + EnemyLineExtraLength, EnemyLineHalfWidth);
                default:
                    return Circle(origin, reach);
            }
        }

        /// <summary>Boss sweep: 130-degree cone, rotated to the snapshot
        /// direction (the legacy sheet was never rotated).</summary>
        public static TelegraphVolume BossSweep(Vec2 origin, Vec2 direction)
        {
            return Cone(origin, direction, BossSweepReach, BossSweepArcDegrees);
        }

        /// <summary>Boss slam: filled circle around the remnant.</summary>
        public static TelegraphVolume BossSlam(Vec2 origin)
        {
            return Circle(origin, BossSlamRadius);
        }

        /// <summary>Boss pool: FILLED circle at Elyra's snapshot position
        /// (centre hits; drawing it as a ring was the false-safe hole).</summary>
        public static TelegraphVolume BossPool(Vec2 snapshotPosition)
        {
            return Circle(snapshotPosition, BossPoolRadius);
        }

        /// <summary>Signature (Q-9): phase-3 ring, safe centre ("step
        /// in"), tier Signature / 1.05 s windup via TelegraphRules.
        /// Wall-clip exempt like pool/ring.</summary>
        public static TelegraphVolume SignatureRing(Vec2 origin)
        {
            return Ring(origin, SignatureInnerRadius, SignatureOuterRadius);
        }

        /// <summary>
        /// Strike truth: does the strike hit Elyra whose foot centre is
        /// <paramref name="centre"/> with foot radius
        /// <paramref name="playerRadius"/>? Identical semantics to the
        /// legacy per-site formulas (self-test pinned).
        /// </summary>
        public bool Contains(Vec2 centre, float playerRadius)
        {
            float pr = playerRadius > 0f ? playerRadius : 0f;
            Vec2 rel = centre - Origin;
            float dist = rel.Length;
            switch (Shape)
            {
                case TelegraphShape.Circle:
                    return dist <= Reach + pr;
                case TelegraphShape.Ring:
                    return dist >= InnerRadius - pr && dist <= Reach + pr;
                case TelegraphShape.Cone:
                    return ArcHitTest.IsInArc(Origin, Direction, centre,
                        pr, Reach, ArcDegrees);
                case TelegraphShape.Line:
                    float along = rel.X * Direction.X + rel.Y * Direction.Y;
                    float lateral = Math.Abs(
                        rel.X * Direction.Y - rel.Y * Direction.X);
                    return along >= -pr && along <= Length + pr
                        && lateral <= HalfWidth + pr;
                default:
                    return false;
            }
        }

        /// <summary>Drawn outer radius (Reach expanded). Line: 0.</summary>
        public float DrawnReach(float playerRadius)
        {
            return Reach + (playerRadius > 0f ? playerRadius : 0f);
        }

        /// <summary>Drawn safe-centre radius (Ring only; 0 = no hole).</summary>
        public float DrawnInnerRadius(float playerRadius)
        {
            if (Shape != TelegraphShape.Ring) return 0f;
            float inner = InnerRadius
                - (playerRadius > 0f ? playerRadius : 0f);
            return inner > 0f ? inner : 0f;
        }

        /// <summary>Drawn extent along Direction from Origin, for the
        /// wall-clip lane length: Line = Length+pr, others Reach+pr.</summary>
        public float ClipReach(float playerRadius)
        {
            float pr = playerRadius > 0f ? playerRadius : 0f;
            return (Shape == TelegraphShape.Line ? Length : Reach) + pr;
        }

        /// <summary>Ring volumes are never half-plane wall-clipped
        /// (safe centre must stay readable). Boss Pool is also exempt,
        /// but by attack kind, not shape - it is a Circle here, so the
        /// boss integrator must not clip it (BossTelegraph.IsWallClippable).</summary>
        public bool IsWallClippable
        {
            get { return Shape != TelegraphShape.Ring; }
        }

        /// <summary>Upper bound on outline points for a segment count,
        /// so callers can pre-size pooled buffers once.</summary>
        public static int MaxOutlinePoints(int segments)
        {
            // Cone: outer arc (segments+1) + point-blank arc (segments+1).
            // Ring: outer + hole. Circle/Line fit inside both.
            return (segments + 1) * 2 + 4;
        }

        /// <summary>
        /// Write the drawn outline (ground space, absolute coords) into
        /// <paramref name="buffer"/>; returns the point count.
        /// <paramref name="holeStart"/> is the index where the Ring hole
        /// loop begins, or -1 when there is no hole. Outer loop is CCW,
        /// hole loop is CW, so "left of tangent" is always into the
        /// shape (edge-strip normals rely on this). No allocation.
        /// Segments: arc subdivisions for the full circle / cone arc;
        /// use &gt;= 48 (circle/ring) and &gt;= 32 (cone) per audit §6.
        /// </summary>
        public int WriteOutline(float playerRadius, int segments,
            Vec2[] buffer, out int holeStart)
        {
            holeStart = -1;
            if (buffer == null || segments < 8) return 0;
            float pr = playerRadius > 0f ? playerRadius : 0f;
            int n = 0;
            switch (Shape)
            {
                case TelegraphShape.Circle:
                    n = WriteArc(buffer, n, Origin, Reach + pr,
                        0.0, Math.PI * 2.0, segments, false);
                    break;
                case TelegraphShape.Ring:
                {
                    n = WriteArc(buffer, n, Origin, Reach + pr,
                        0.0, Math.PI * 2.0, segments, false);
                    float inner = InnerRadius - pr;
                    if (inner > 0.001f)
                    {
                        holeStart = n;
                        // CW hole, same segment count/phase as outer so
                        // the view can strip-triangulate index-aligned.
                        n = WriteArc(buffer, n, Origin, inner,
                            0.0, -Math.PI * 2.0, segments, false);
                    }
                    break;
                }
                case TelegraphShape.Cone:
                    n = WriteConeOutline(pr, segments, buffer);
                    break;
                case TelegraphShape.Line:
                {
                    Vec2 perp = new Vec2(-Direction.Y, Direction.X);
                    float hw = HalfWidth + pr;
                    Vec2 back = Origin - Direction * pr;
                    Vec2 front = Origin + Direction * (Length + pr);
                    buffer[n++] = back - perp * hw;
                    buffer[n++] = front - perp * hw;
                    buffer[n++] = front + perp * hw;
                    buffer[n++] = back + perp * hw;
                    break;
                }
            }
            return n;
        }

        private int WriteConeOutline(float pr, int segments, Vec2[] buffer)
        {
            float drawnReach = Reach + pr;
            float pointBlank = pr + ArcHitTest.PointBlankUnits;
            double halfArc = ArcDegrees * 0.5 * Math.PI / 180.0;
            // Full-circle cone, or point-blank disc swallows the sector:
            // the union is just the bigger disc.
            if (ArcDegrees >= 360f || drawnReach <= pointBlank)
            {
                float r = Math.Max(drawnReach, pointBlank);
                return WriteArc(buffer, 0, Origin, r,
                    0.0, Math.PI * 2.0, segments, false);
            }
            double facing = Math.Atan2(Direction.Y, Direction.X);
            int n = 0;
            // Outer arc, -half -> +half (CCW).
            n = WriteArc(buffer, n, Origin, drawnReach,
                facing - halfArc, halfArc * 2.0, segments, true);
            // Radial edge inward is implicit (next point), then the
            // point-blank disc the long way around the back:
            // +half -> 2pi-half (CCW through facing+pi).
            int discSegments = Math.Max(8, segments / 2);
            n = WriteArc(buffer, n, Origin, pointBlank,
                facing + halfArc, Math.PI * 2.0 - halfArc * 2.0,
                discSegments, true);
            return n;
        }

        // Arc points from startAngle sweeping sweepRadians (signed).
        // includeEnd=false for closed loops (last point would duplicate
        // the first); true for open arc runs inside a larger outline.
        private static int WriteArc(Vec2[] buffer, int n, Vec2 centre,
            float radius, double startAngle, double sweepRadians,
            int segments, bool includeEnd)
        {
            int steps = includeEnd ? segments : segments - 1;
            for (int i = 0; i <= steps; i++)
            {
                if (n >= buffer.Length) return n;
                double a = startAngle + sweepRadians * i / segments;
                buffer[n++] = new Vec2(
                    centre.X + (float)(Math.Cos(a) * radius),
                    centre.Y + (float)(Math.Sin(a) * radius));
            }
            return n;
        }

        /// <summary>
        /// Clip an outline loop (ground space) to the half-plane
        /// dot(p - origin, direction) &lt;= clipDistance - the wall-clip
        /// read: everything past the occluder along the strike lane is
        /// drawn safe, the unoccluded side is never shrunk (audit §6.7).
        /// Sutherland-Hodgman into a caller buffer; returns new count.
        /// Apply to the outer loop only; Ring holes are not clipped
        /// (pool/ring exempt, as today).
        /// </summary>
        public static int ClipOutline(Vec2[] input, int count,
            Vec2 origin, Vec2 direction, float clipDistance, Vec2[] output)
        {
            if (input == null || output == null || count <= 0) return 0;
            Vec2 dir = direction.LengthSquared > 1e-8f
                ? direction.Normalized : new Vec2(0f, -1f);
            int n = 0;
            for (int i = 0; i < count; i++)
            {
                Vec2 cur = input[i];
                Vec2 prev = input[(i + count - 1) % count];
                float curD = (cur.X - origin.X) * dir.X
                    + (cur.Y - origin.Y) * dir.Y - clipDistance;
                float prevD = (prev.X - origin.X) * dir.X
                    + (prev.Y - origin.Y) * dir.Y - clipDistance;
                bool curIn = curD <= 0f;
                bool prevIn = prevD <= 0f;
                if (curIn != prevIn)
                {
                    float t = prevD / (prevD - curD);
                    if (n < output.Length)
                        output[n++] = new Vec2(
                            prev.X + (cur.X - prev.X) * t,
                            prev.Y + (cur.Y - prev.Y) * t);
                }
                if (curIn && n < output.Length) output[n++] = cur;
            }
            return n;
        }
    }

    /// <summary>
    /// Shared simultaneous-telegraph cap (spec section 1/4): at most 3
    /// live telegraphs across enemies AND boss combined. The boss is
    /// currently outside AttackTokenPool, so boss TryBegin and enemy
    /// token acquisition must both gate on the combined count through
    /// here (boss main + 2 pools already = 3; no adds telegraph then).
    /// If 3 overlaps would hide the safe lane, stagger attacks - never
    /// shrink a warning.
    /// </summary>
    public static class TelegraphConcurrency
    {
        public const int MaxSimultaneous =
            TelegraphRules.MaxConcurrentTelegraphs;

        public static int SlotsFree(int activeEnemy, int activeBoss)
        {
            int used = (activeEnemy > 0 ? activeEnemy : 0)
                + (activeBoss > 0 ? activeBoss : 0);
            int free = MaxSimultaneous - used;
            return free > 0 ? free : 0;
        }

        public static bool CanBegin(int activeEnemy, int activeBoss)
        {
            return SlotsFree(activeEnemy, activeBoss) > 0;
        }

        /// <summary>Edge sorting slot for a progress rank, clamped to
        /// the cap so a stray rank can never push an edge into HUD.</summary>
        public static int ClampSlot(int progressRank)
        {
            if (progressRank < 0) return 0;
            return progressRank >= MaxSimultaneous
                ? MaxSimultaneous - 1 : progressRank;
        }
    }

    /// <summary>
    /// Tier-keyed presentation (audit §5): tier changes pattern density,
    /// edge width and tick count - NEVER the footprint. Keyed by
    /// TelegraphSpec.Tier, never by radius (the old tier-by-radius sheet
    /// pick is the defect this replaces). Coverage starting points are
    /// the measured sheet coverages; Signature is new and densest.
    /// Pure data so monotonicity is headless-testable; TelegraphView
    /// is the only consumer.
    /// </summary>
    public readonly struct TelegraphTierStyle
    {
        /// <summary>Fill pattern coverage fraction 0..1.</summary>
        public readonly float FillCoverage;
        /// <summary>Edge strip width in ground units (drawn inside the
        /// outline, so the footprint is unchanged).</summary>
        public readonly float EdgeWidthUnits;
        /// <summary>Boundary tick marks (shape/pattern read, not colour).</summary>
        public readonly int TickCount;
        /// <summary>Signature: second inner edge ring.</summary>
        public readonly bool DoubleEdge;

        private TelegraphTierStyle(float coverage, float edgeWidth,
            int ticks, bool doubleEdge)
        {
            FillCoverage = coverage;
            EdgeWidthUnits = edgeWidth;
            TickCount = ticks;
            DoubleEdge = doubleEdge;
        }

        public static TelegraphTierStyle For(TelegraphTier tier)
        {
            switch (tier)
            {
                case TelegraphTier.Light:
                    return new TelegraphTierStyle(0.17f, 0.055f, 0, false); // cycle-3: 0.045 = 0.95px/tone @720p min orientation (sub-pixel); 0.055 = 1.16px
                case TelegraphTier.Heavy:
                    return new TelegraphTierStyle(0.61f, 0.080f, 8, false);
                case TelegraphTier.Signature:
                    return new TelegraphTierStyle(0.78f, 0.105f, 12, true);
                default: // Standard
                    return new TelegraphTierStyle(0.33f, 0.060f, 4, false);
            }
        }
    }
}
