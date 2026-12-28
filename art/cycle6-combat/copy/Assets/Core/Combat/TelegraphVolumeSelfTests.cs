// Headless acceptance for TelegraphVolume (A2 audit §6.1-6.6):
// drawn polygon vs strike-expanded shape IoU >= 0.98, false-safe = 0
// (outside a 0.02u boundary band), false-danger <= 2%, 16 rotations,
// tier footprint invariant + style monotonicity, safe-centre probes,
// legacy-formula equivalence, wall-clip half-plane. Empty = pass.
using System;
using System.Collections.Generic;

namespace Eclipsia.Core.Combat
{
    public static class TelegraphVolumeSelfTests
    {
        private const float Pr = TelegraphVolume.DefaultPlayerRadius; // 0.3
        private const int Segments = 96;

        public static List<string> RunAll()
        {
            var failures = new List<string>();
            IoUAndFalseSafe(failures);
            LegacyEquivalence(failures);
            SafeCentreProbes(failures);
            RotationAxis(failures);
            CircleScale(failures);
            TierInvariant(failures);
            WallClip(failures);
            SignatureBoss(failures);
            ConcurrencyCap(failures);
            ReadabilityStyle(failures);
            return failures;
        }

        // ---- §6.1/6.2: IoU, false-safe, false-danger ----------------
        private static void IoUAndFalseSafe(List<string> failures)
        {
            float[] radii = { 1.8f, 2.2f, 2.6f, 3.4f, 3.6f, 6.6f };
            var buffer = new Vec2[TelegraphVolume.MaxOutlinePoints(Segments)];
            for (int s = 0; s < 4; s++)
            {
                var shape = (TelegraphShape)s;
                foreach (float radius in radii)
                {
                    for (int d = 0; d < 16; d++)
                    {
                        double a = d * Math.PI / 8.0;
                        var dir = new Vec2((float)Math.Cos(a), (float)Math.Sin(a));
                        TelegraphVolume vol = VolumeFor(shape, dir, radius);
                        int holeStart;
                        int count = vol.WriteOutline(Pr, Segments, buffer, out holeStart);
                        Measure(failures, vol, buffer, count, holeStart, shape, radius, d);
                    }
                }
            }
            // Boss sweep geometry specifically: 130-degree cone, 3.6 reach.
            var sweep = TelegraphVolume.Cone(Vec2.Zero, new Vec2(0.6f, -0.8f), 3.6f, 130f);
            int hs;
            int c = sweep.WriteOutline(Pr, Segments, buffer, out hs);
            Measure(failures, sweep, buffer, c, hs, TelegraphShape.Cone, 3.6f, -1);
        }

        private static TelegraphVolume VolumeFor(TelegraphShape shape, Vec2 dir, float radius)
        {
            switch (shape)
            {
                case TelegraphShape.Ring:
                    return TelegraphVolume.Ring(Vec2.Zero, 1.2f, radius);
                case TelegraphShape.Cone:
                    return TelegraphVolume.Cone(Vec2.Zero, dir, radius, 120f);
                case TelegraphShape.Line:
                    return TelegraphVolume.Line(Vec2.Zero, dir, radius, 0.7f);
                default:
                    return TelegraphVolume.Circle(Vec2.Zero, radius);
            }
        }

        private static void Measure(List<string> failures, TelegraphVolume vol,
            Vec2[] outline, int count, int holeStart,
            TelegraphShape shape, float radius, int dirIndex)
        {
            float minX = float.MaxValue, maxX = float.MinValue;
            float minY = float.MaxValue, maxY = float.MinValue;
            for (int i = 0; i < count; i++)
            {
                minX = Math.Min(minX, outline[i].X); maxX = Math.Max(maxX, outline[i].X);
                minY = Math.Min(minY, outline[i].Y); maxY = Math.Max(maxY, outline[i].Y);
            }
            float extent = Math.Max(maxX - minX, maxY - minY);
            float step = Math.Max(0.05f, extent / 110f);
            long drawn = 0, strike = 0, both = 0, falseDanger = 0;
            int falseSafe = 0;
            var crossings = new float[count + 2];
            for (float y = minY + step * 0.5f; y < maxY; y += step)
            {
                int nc = ScanlineCrossings(outline, count, holeStart, y, crossings);
                for (float x = minX + step * 0.5f; x < maxX; x += step)
                {
                    var p = new Vec2(x, y);
                    bool inDrawn = InsideCrossings(crossings, nc, x);
                    bool inStrike = vol.Contains(p, Pr);
                    if (inDrawn) drawn++;
                    if (inStrike) strike++;
                    if (inDrawn && inStrike) both++;
                    if (inDrawn && !inStrike) falseDanger++;
                    if (inStrike && !inDrawn
                        && DistanceToOutline(outline, count, p) > 0.02f)
                        falseSafe++;
                }
            }
            string tag = shape + " r=" + radius + " dir=" + dirIndex;
            long union = drawn + strike - both;
            double iou = union > 0 ? (double)both / union : 1.0;
            if (iou < 0.98)
                failures.Add(tag + ": IoU " + iou.ToString("0.000") + " < 0.98");
            if (falseSafe > 0)
                failures.Add(tag + ": false-safe points " + falseSafe + " (must be 0)");
            double fd = drawn > 0 ? (double)falseDanger / drawn : 0.0;
            if (fd > 0.02)
                failures.Add(tag + ": false-danger " + fd.ToString("0.000") + " > 0.02");
        }

        // Even-odd scanline crossings, computed per loop (outer, then
        // hole) so no spurious outer->hole join edge is invented.
        private static int ScanlineCrossings(Vec2[] outline, int count,
            int holeStart, float y, float[] crossings)
        {
            int nc = 0;
            int outerCount = holeStart >= 0 ? holeStart : count;
            nc = LoopCrossings(outline, 0, outerCount, y, crossings, nc);
            if (holeStart >= 0)
                nc = LoopCrossings(outline, holeStart, count - holeStart,
                    y, crossings, nc);
            Array.Sort(crossings, 0, nc);
            return nc;
        }

        private static int LoopCrossings(Vec2[] outline, int start,
            int count, float y, float[] crossings, int nc)
        {
            for (int i = 0; i < count; i++)
            {
                Vec2 a = outline[start + i];
                Vec2 b = outline[start + (i + 1) % count];
                if ((a.Y <= y && b.Y > y) || (b.Y <= y && a.Y > y))
                {
                    float t = (y - a.Y) / (b.Y - a.Y);
                    crossings[nc++] = a.X + (b.X - a.X) * t;
                }
            }
            return nc;
        }

        private static bool InsideCrossings(float[] crossings, int nc, float x)
        {
            bool inside = false;
            for (int i = 0; i < nc; i++)
                if (x < crossings[i]) inside = !inside;
            return inside;
        }

        private static float DistanceToOutline(Vec2[] outline, int count, Vec2 p)
        {
            float best = float.MaxValue;
            for (int i = 0; i < count; i++)
            {
                Vec2 a = outline[i];
                Vec2 b = outline[(i + 1) % count];
                float abx = b.X - a.X, aby = b.Y - a.Y;
                float len2 = abx * abx + aby * aby;
                float t = len2 > 0f
                    ? Math.Max(0f, Math.Min(1f,
                        ((p.X - a.X) * abx + (p.Y - a.Y) * aby) / len2))
                    : 0f;
                float dx = p.X - (a.X + abx * t);
                float dy = p.Y - (a.Y + aby * t);
                best = Math.Min(best, (float)Math.Sqrt(dx * dx + dy * dy));
            }
            return best;
        }

        // Exact point-in-outline (outer minus hole) for probes.
        private static bool PointInOutline(Vec2[] outline, int count,
            int holeStart, Vec2 p)
        {
            int outerCount = holeStart >= 0 ? holeStart : count;
            if (!PointInLoop(outline, 0, outerCount, p)) return false;
            if (holeStart >= 0 && PointInLoop(outline, holeStart, count - holeStart, p))
                return false;
            return true;
        }

        private static bool PointInLoop(Vec2[] outline, int start, int count, Vec2 p)
        {
            bool inside = false;
            for (int i = 0; i < count; i++)
            {
                Vec2 a = outline[start + i];
                Vec2 b = outline[start + (i + 1) % count];
                if ((a.Y <= p.Y && b.Y > p.Y) || (b.Y <= p.Y && a.Y > p.Y))
                {
                    float t = (p.Y - a.Y) / (b.Y - a.Y);
                    if (p.X < a.X + (b.X - a.X) * t) inside = !inside;
                }
            }
            return inside;
        }

        // ---- Legacy equivalence (no balance change) ------------------
        // The pre-fix formulas from EnemyActor.EnemyStrikeVolume and
        // BossRemnant.BossTelegraph.Overlaps, reimplemented verbatim.
        private static bool LegacyEnemy(TelegraphShape shape, Vec2 origin,
            Vec2 direction, float preferredRange, Vec2 player, float pr)
        {
            float reach = preferredRange + 0.6f;
            float dist = (player - origin).Length;
            switch (shape)
            {
                case TelegraphShape.Circle: return dist <= reach + pr;
                case TelegraphShape.Ring:
                    return dist >= 1.2f - pr && dist <= reach + pr;
                case TelegraphShape.Cone:
                    return ArcHitTest.IsInArc(origin, direction, player, pr, reach, 120f);
                case TelegraphShape.Line:
                    Vec2 rel = player - origin;
                    float along = rel.X * direction.X + rel.Y * direction.Y;
                    float lateral = Math.Abs(rel.X * direction.Y - rel.Y * direction.X);
                    return along >= -pr && along <= preferredRange + 1.2f + pr
                        && lateral <= 0.7f + pr;
                default: return false;
            }
        }

        private static void LegacyEquivalence(List<string> failures)
        {
            // Placed Ch.1 preferred ranges span ~1.2 (Swarm) to 6.0
            // (Caster); sweep the whole band plus boss geometry.
            float[] ranges = { 1.2f, 1.6f, 1.8f, 2.0f, 6.0f };
            for (int s = 0; s < 4; s++)
            {
                var shape = (TelegraphShape)s;
                foreach (float range in ranges)
                {
                    for (int d = 0; d < 16; d += 3)
                    {
                        double a = d * Math.PI / 8.0;
                        var dir = new Vec2((float)Math.Cos(a), (float)Math.Sin(a));
                        var origin = new Vec2(3f, -2f);
                        TelegraphVolume vol = TelegraphVolume.ForEnemy(
                            shape, origin, dir, range);
                        CompareGrid(failures, shape + " range=" + range + " dir=" + d,
                            p => vol.Contains(p, Pr),
                            p => LegacyEnemy(shape, origin, dir, range, p, Pr),
                            p => LegacyEnemy(shape, origin, dir, range, p, Pr - 0.02f)
                                 == LegacyEnemy(shape, origin, dir, range, p, Pr + 0.02f),
                            origin, range + 2.2f);
                    }
                }
            }
            // Boss: Sweep cone 130/3.6, Slam circle 3.4, Pool filled 1.8.
            var bossOrigin = new Vec2(-1f, 4f);
            var bossDir = new Vec2(0.6f, -0.8f);
            var sweep = TelegraphVolume.Cone(bossOrigin, bossDir, 3.6f, 130f);
            CompareGrid(failures, "boss sweep",
                p => sweep.Contains(p, Pr),
                p => ArcHitTest.IsInArc(bossOrigin, bossDir, p, Pr, 3.6f, 130f),
                p => true, bossOrigin, 4.5f);
            var slam = TelegraphVolume.Circle(bossOrigin, 3.4f);
            CompareGrid(failures, "boss slam",
                p => slam.Contains(p, Pr),
                p => (p - bossOrigin).Length <= 3.4f + Pr,
                p => Math.Abs((p - bossOrigin).Length - (3.4f + Pr)) > 0.02f,
                bossOrigin, 4.5f);
            var pool = TelegraphVolume.Circle(bossOrigin, 1.8f);
            CompareGrid(failures, "boss pool",
                p => pool.Contains(p, Pr),
                p => (p - bossOrigin).Length <= 1.8f + Pr,
                p => Math.Abs((p - bossOrigin).Length - (1.8f + Pr)) > 0.02f,
                bossOrigin, 3f);
        }

        private static void CompareGrid(List<string> failures, string tag,
            Func<Vec2, bool> actual, Func<Vec2, bool> legacy,
            Func<Vec2, bool> awayFromBoundary, Vec2 centre, float extent)
        {
            int mismatches = 0;
            for (float y = centre.Y - extent; y <= centre.Y + extent; y += 0.07f)
                for (float x = centre.X - extent; x <= centre.X + extent; x += 0.07f)
                {
                    var p = new Vec2(x, y);
                    if (actual(p) != legacy(p) && awayFromBoundary(p))
                        mismatches++;
                }
            if (mismatches > 0)
                failures.Add(tag + ": " + mismatches
                    + " strike mismatches vs legacy formula");
        }

        // ---- §6.3: the two historical inversions ---------------------
        private static void SafeCentreProbes(List<string> failures)
        {
            var buffer = new Vec2[TelegraphVolume.MaxOutlinePoints(Segments)];
            int holeStart;
            var ring = TelegraphVolume.Ring(Vec2.Zero, 1.2f, 2.6f);
            int count = ring.WriteOutline(Pr, Segments, buffer, out holeStart);
            if (ring.Contains(Vec2.Zero, Pr))
                failures.Add("ring centre must be strike-safe");
            if (PointInOutline(buffer, count, holeStart, Vec2.Zero))
                failures.Add("ring centre must be drawn safe (hole)");
            if (holeStart < 0)
                failures.Add("ring outline must carry a hole loop");
            var atInner = new Vec2(0.95f, 0f); // just outside drawn inner 0.9
            if (!ring.Contains(atInner, Pr)
                || !PointInOutline(buffer, count, holeStart, atInner))
                failures.Add("ring band at 0.95u must be hit + drawn danger");

            var pool = TelegraphVolume.Circle(Vec2.Zero, 1.8f);
            count = pool.WriteOutline(Pr, Segments, buffer, out holeStart);
            if (!pool.Contains(Vec2.Zero, Pr))
                failures.Add("pool centre must be a strike hit (filled)");
            if (!PointInOutline(buffer, count, holeStart, Vec2.Zero))
                failures.Add("pool centre must be drawn danger (filled, no hole)");
        }

        // ---- §6.4: rotation axis error <= 1 degree -------------------
        private static void RotationAxis(List<string> failures)
        {
            var buffer = new Vec2[TelegraphVolume.MaxOutlinePoints(Segments)];
            for (int d = 0; d < 16; d++)
            {
                double a = d * Math.PI / 8.0;
                var dir = new Vec2((float)Math.Cos(a), (float)Math.Sin(a));
                int holeStart;
                var cone = TelegraphVolume.Cone(Vec2.Zero, dir, 2.6f, 120f);
                int count = cone.WriteOutline(Pr, Segments, buffer, out holeStart);
                // Axis = centroid of the outer-arc points (all tie for
                // farthest; their mean lies on the facing axis).
                float maxLen = 0f;
                for (int i = 0; i < count; i++)
                    maxLen = Math.Max(maxLen, buffer[i].Length);
                Vec2 axis = Vec2.Zero;
                for (int i = 0; i < count; i++)
                    if (buffer[i].Length > maxLen - 0.01f) axis += buffer[i];
                double err = AngleErrorDegrees(axis, dir);
                if (err > 1.0)
                    failures.Add("cone dir=" + d + " axis error "
                        + err.ToString("0.00") + "deg > 1");
                // Point-blank disc drawn behind the attacker.
                Vec2 behind = dir * -0.5f;
                if (!cone.Contains(behind, Pr)
                    || !PointInOutline(buffer, count, holeStart, behind))
                    failures.Add("cone dir=" + d
                        + " point-blank behind must be hit + drawn");

                var line = TelegraphVolume.Line(Vec2.Zero, dir, 3.2f, 0.7f);
                count = line.WriteOutline(Pr, Segments, buffer, out holeStart);
                Vec2 frontMid = (buffer[1] + buffer[2]) * 0.5f;
                err = AngleErrorDegrees(frontMid, dir);
                if (err > 1.0)
                    failures.Add("line dir=" + d + " axis error "
                        + err.ToString("0.00") + "deg > 1");
                if (count != 4)
                    failures.Add("line outline must be 4 square corners");
            }
        }

        private static double AngleErrorDegrees(Vec2 v, Vec2 dir)
        {
            double cos = (v.X * dir.X + v.Y * dir.Y)
                / Math.Max(1e-6, v.Length * dir.Length);
            cos = Math.Max(-1.0, Math.Min(1.0, cos));
            return Math.Acos(cos) * 180.0 / Math.PI;
        }

        // ---- §6.5: iso semi-axes, tier-independent footprint ---------
        private static void CircleScale(List<string> failures)
        {
            var buffer = new Vec2[TelegraphVolume.MaxOutlinePoints(Segments)];
            foreach (float radius in new[] { 1.8f, 3.4f, 6.6f })
            {
                var vol = TelegraphVolume.Circle(Vec2.Zero, radius);
                int holeStart;
                int count = vol.WriteOutline(Pr, Segments, buffer, out holeStart);
                float maxX = 0f, maxY = 0f;
                for (int i = 0; i < count; i++)
                {
                    Vec2 render = IsoMath.GroundToRender(buffer[i], 0f);
                    maxX = Math.Max(maxX, Math.Abs(render.X));
                    maxY = Math.Max(maxY, Math.Abs(render.Y));
                }
                float drawnR = radius + Pr;
                double wantX = Math.Sqrt(2.0) * drawnR;
                double wantY = drawnR / Math.Sqrt(2.0);
                if (Math.Abs(maxX - wantX) / wantX > 0.015)
                    failures.Add("circle r=" + radius + " render semi-axis X "
                        + maxX + " vs " + wantX.ToString("0.00"));
                if (Math.Abs(maxY - wantY) / wantY > 0.015)
                    failures.Add("circle r=" + radius + " render semi-axis Y "
                        + maxY + " vs " + wantY.ToString("0.00"));
            }
        }

        // ---- §6.5/6.6: tier never changes footprint; style rises -----
        private static void TierInvariant(List<string> failures)
        {
            var vol = TelegraphVolume.Cone(Vec2.Zero, new Vec2(1f, 0f), 2.6f, 120f);
            var reference = new Vec2[TelegraphVolume.MaxOutlinePoints(Segments)];
            var other = new Vec2[TelegraphVolume.MaxOutlinePoints(Segments)];
            int hsRef, hsOther;
            int refCount = vol.WriteOutline(Pr, Segments, reference, out hsRef);
            TelegraphTierStyle prev = TelegraphTierStyle.For(TelegraphTier.Light);
            for (int t = 0; t < 4; t++)
            {
                var tier = (TelegraphTier)t;
                TelegraphTierStyle style = TelegraphTierStyle.For(tier);
                // Footprint is a function of volume only: re-deriving it
                // "for" each tier must be byte-identical (regression pin
                // against tier-by-radius / per-tier scale factors).
                int count = vol.WriteOutline(Pr, Segments, other, out hsOther);
                if (count != refCount || hsOther != hsRef)
                    failures.Add("tier " + tier + " changed outline count");
                for (int i = 0; i < count && i < refCount; i++)
                    if (!other[i].Equals(reference[i]))
                    {
                        failures.Add("tier " + tier + " changed footprint at " + i);
                        break;
                    }
                if (t > 0)
                {
                    if (style.FillCoverage <= prev.FillCoverage)
                        failures.Add("tier " + tier + " fill coverage not rising");
                    if (style.EdgeWidthUnits <= prev.EdgeWidthUnits)
                        failures.Add("tier " + tier + " edge width not rising");
                    if (style.TickCount <= prev.TickCount)
                        failures.Add("tier " + tier + " tick count not rising");
                }
                prev = style;
            }
            if (!TelegraphTierStyle.For(TelegraphTier.Signature).DoubleEdge)
                failures.Add("signature must carry the double edge");
        }

        // ---- §6.7: wall-clip half-plane ------------------------------
        private static void WallClip(List<string> failures)
        {
            var buffer = new Vec2[TelegraphVolume.MaxOutlinePoints(Segments)];
            var clipped = new Vec2[TelegraphVolume.MaxOutlinePoints(Segments) + 8];
            var dir = new Vec2(1f, 0f);
            var cone = TelegraphVolume.Cone(Vec2.Zero, dir, 3.6f, 130f);
            int holeStart;
            int count = cone.WriteOutline(Pr, Segments, buffer, out holeStart);
            int clippedCount = TelegraphVolume.ClipOutline(
                buffer, count, Vec2.Zero, dir, 1.0f, clipped);
            if (clippedCount < 3)
            {
                failures.Add("clipped cone outline degenerate");
                return;
            }
            for (int i = 0; i < clippedCount; i++)
                if (clipped[i].X > 1.0f + 1e-4f)
                    failures.Add("clipped outline leaks past wall at x="
                        + clipped[i].X);
            if (PointInLoop(clipped, 0, clippedCount, new Vec2(2f, 0f)))
                failures.Add("behind-wall point must be drawn safe");
            if (!PointInLoop(clipped, 0, clippedCount, new Vec2(-0.4f, 0f)))
                failures.Add("clip must not shrink the unoccluded side");
            if (!PointInLoop(clipped, 0, clippedCount, new Vec2(0.9f, 0f)))
                failures.Add("in-front-of-wall point must stay drawn danger");
        }

        // ---- Q-9 Signature boss ring (1.05 s) + boss factories -------
        private static void SignatureBoss(List<string> failures)
        {
            if (Math.Abs(TelegraphRules.WindupSeconds(TelegraphTier.Signature)
                    - 1.05) > 1e-9)
                failures.Add("signature windup must be 1.05s");
            string error;
            var spec = TelegraphSpec.ProposalPercent(
                TelegraphTier.Signature, TelegraphShape.Ring, 0.28, 1000.0);
            if (!spec.ValidateAgainst(1000.0, out error))
                failures.Add("signature spec must validate in-band: " + error);

            var buffer = new Vec2[TelegraphVolume.MaxOutlinePoints(Segments)];
            var sig = TelegraphVolume.SignatureRing(new Vec2(2f, 3f));
            int holeStart;
            int count = sig.WriteOutline(Pr, Segments, buffer, out holeStart);
            Measure(failures, sig, buffer, count, holeStart,
                TelegraphShape.Ring, TelegraphVolume.SignatureOuterRadius, -2);
            if (Math.Abs(sig.DrawnInnerRadius(Pr) - 1.5f) > 1e-6f
                || Math.Abs(sig.DrawnReach(Pr) - 4.5f) > 1e-6f)
                failures.Add("signature drawn annulus must be 1.5..4.5");
            if (sig.Contains(sig.Origin, Pr)
                || PointInOutline(buffer, count, holeStart, sig.Origin))
                failures.Add("signature centre must be safe + drawn safe");
            Vec2 band = sig.Origin + new Vec2(3f, 0f);
            if (!sig.Contains(band, Pr)
                || !PointInOutline(buffer, count, holeStart, band))
                failures.Add("signature band must hit + drawn danger");
            if (sig.IsWallClippable)
                failures.Add("signature ring must be wall-clip exempt");
            var style = TelegraphTierStyle.For(TelegraphTier.Signature);
            if (!style.DoubleEdge || style.TickCount != 12)
                failures.Add("signature style must be double-edge + 12 ticks");

            // Boss factories match the legacy boss geometry exactly.
            var origin = new Vec2(-1f, 4f);
            var dir = new Vec2(0.6f, -0.8f);
            if (TelegraphVolume.BossSweep(origin, dir).ArcDegrees != 130f
                || TelegraphVolume.BossSweep(origin, dir).Reach != 3.6f
                || TelegraphVolume.BossSlam(origin).Reach != 3.4f
                || TelegraphVolume.BossPool(origin).Reach != 1.8f
                || TelegraphVolume.BossPool(origin).Shape != TelegraphShape.Circle)
                failures.Add("boss factories drifted from legacy geometry");
            if (!TelegraphVolume.BossPool(origin).Contains(origin, Pr))
                failures.Add("boss pool centre must hit (filled, no hole)");
            // Rotated sweep: danger ahead, safe behind (past point-blank).
            var sweep = TelegraphVolume.BossSweep(origin, dir);
            if (!sweep.Contains(origin + dir * 3f, Pr)
                || sweep.Contains(origin - dir * 2f, Pr))
                failures.Add("boss sweep must follow its snapshot direction");
        }

        // ---- Shared <=3 cap (enemy + boss combined) ------------------
        private static void ConcurrencyCap(List<string> failures)
        {
            if (TelegraphConcurrency.SlotsFree(0, 0) != 3)
                failures.Add("simultaneous telegraph cap must be 3");
            if (!TelegraphConcurrency.CanBegin(0, 0)
                || !TelegraphConcurrency.CanBegin(1, 1)
                || !TelegraphConcurrency.CanBegin(0, 2))
                failures.Add("cap must allow up to 3 combined");
            if (TelegraphConcurrency.CanBegin(3, 0)
                || TelegraphConcurrency.CanBegin(0, 3)
                || TelegraphConcurrency.CanBegin(1, 2)
                || TelegraphConcurrency.CanBegin(2, 2))
                failures.Add("cap must refuse a 4th combined telegraph");
            if (TelegraphConcurrency.SlotsFree(1, 1) != 1
                || TelegraphConcurrency.SlotsFree(5, 5) != 0
                || TelegraphConcurrency.ClampSlot(99) != 2
                || TelegraphConcurrency.ClampSlot(-1) != 0)
                failures.Add("cap slot arithmetic wrong");
        }

        // ---- Phone/grayscale style floors (view colours pinned here) -
        private static void ReadabilityStyle(List<string> failures)
        {
            // Edge widths never below the Light floor (spec: >=5.4px at
            // 1080p, well over the 2px phone rule); coverage capped by
            // the view alpha, density rises with tier (TierInvariant).
            for (int t = 0; t < 4; t++)
            {
                var style = TelegraphTierStyle.For((TelegraphTier)t);
                if (style.EdgeWidthUnits < 0.055f)
                    failures.Add("tier " + (TelegraphTier)t
                        + " edge below phone floor");
                if (style.FillCoverage <= 0f || style.FillCoverage > 0.85f)
                    failures.Add("tier " + (TelegraphTier)t
                        + " fill coverage out of readable band");
            }
            // Two-tone edge: read TelegraphPalette directly (cycle-4
            // D1 pin fix - the old duplicated literals let a view-side
            // colour edit pass this gate unmeasured). Dark vs bright
            // must separate in grayscale, so one tone contrasts on
            // light and dark grounds alike.
            double dark = Luminance(TelegraphPalette.EdgeDarkR,
                TelegraphPalette.EdgeDarkG, TelegraphPalette.EdgeDarkB);
            double bright = Luminance(TelegraphPalette.EdgeBrightR,
                TelegraphPalette.EdgeBrightG,
                TelegraphPalette.EdgeBrightB);
            // Ratio >=9 is the no-gap condition: below it some flat
            // ground defeats both tones at 3:1 (old 7.0 failed grass).
            if (dark > 0.05 || bright < 0.40
                || (bright + 0.05) / (dark + 0.05) < 9.0)
                failures.Add("edge tones do not separate in grayscale");
            // Two-tone fill checker (cycle-4): bright vs dark cell
            // tones must separate enough that one cell tone clears the
            // 1.4 area-support target on mid-luminance grounds. Pin the
            // scale and the raw cell-tone contrast (measured 6.04 at
            // 0.20; single-tone fill measured 1.251:1 worst ground).
            double fillBright = Luminance(TelegraphPalette.FillR,
                TelegraphPalette.FillG, TelegraphPalette.FillB);
            double s = TelegraphPalette.FillDarkCellScale;
            double fillDark = Luminance(TelegraphPalette.FillR * s,
                TelegraphPalette.FillG * s, TelegraphPalette.FillB * s);
            if (s <= 0.0 || s > 0.30
                || (fillBright + 0.05) / (fillDark + 0.05) < 4.5)
                failures.Add("fill checker cell tones do not separate");
            if (TelegraphPalette.FillAlphaCap > 0.62f)
                failures.Add("fill alpha cap above overlap ceiling");
            // Signature hue (cycle-6 Q-9 fix): the magenta fill must
            // exist in Core (the view aliases it by tier) and must
            // separate from the standard coral in luminance and in
            // the green channel, so Signature never reads as a
            // merely denser Standard in grayscale/CVD. Its dark
            // checker cell must also separate from its bright cell.
            double sigBright = Luminance(TelegraphPalette.SignatureFillR,
                TelegraphPalette.SignatureFillG,
                TelegraphPalette.SignatureFillB);
            double sigDark = Luminance(
                TelegraphPalette.SignatureFillR * s,
                TelegraphPalette.SignatureFillG * s,
                TelegraphPalette.SignatureFillB * s);
            if (Math.Abs(TelegraphPalette.SignatureFillG
                    - TelegraphPalette.FillG) < 0.20f
                || (Math.Max(sigBright, fillBright) + 0.05)
                    / (Math.Min(sigBright, fillBright) + 0.05) < 1.5
                || (sigBright + 0.05) / (sigDark + 0.05) < 3.5) // measured 3.71
                failures.Add("signature fill hue does not separate "
                    + "from standard fill / its dark cell");
            // Checker parity (cycle-5): tone separation is worthless
            // if a tier has no dark cells. The cycle-4 (x + y) parity
            // split was Bayer-correlated - Light/Standard measured
            // 0 dark on-texels, Heavy 20%, Signature 33%. Pin, per
            // tier, from Core TelegraphFillPattern (what the view
            // draws): both tones present, dark share of on-texels in
            // [1/3, 2/3], and every 4x4-texel (0.25u) window - any
            // phase offset - holds both tones with minor share >= 1/3,
            // so no local patch of a small telegraph is single-tone.
            for (int t = 0; t < 4; t++)
            {
                float coverage = TelegraphTierStyle.For(
                    (TelegraphTier)t).FillCoverage;
                int size = TelegraphFillPattern.TileSize;
                int on = 0, darkCells = 0;
                for (int y = 0; y < size; y++)
                    for (int x = 0; x < size; x++)
                    {
                        if (!TelegraphFillPattern.IsOn(x, y, coverage))
                            continue;
                        on++;
                        if (TelegraphFillPattern.IsDarkCell(x, y))
                            darkCells++;
                    }
                if (on == 0 || darkCells == 0 || darkCells == on
                    || darkCells * 3 < on || darkCells * 3 > on * 2)
                    failures.Add("tier " + (TelegraphTier)t
                        + " fill checker dark share out of [1/3, 2/3]: "
                        + darkCells + "/" + on);
                for (int oy = 0; oy < size; oy++)
                    for (int ox = 0; ox < size; ox++)
                    {
                        int wOn = 0, wDark = 0;
                        for (int y = oy; y < oy + 4; y++)
                            for (int x = ox; x < ox + 4; x++)
                            {
                                if (!TelegraphFillPattern.IsOn(
                                        x, y, coverage))
                                    continue;
                                wOn++;
                                if (TelegraphFillPattern.IsDarkCell(x, y))
                                    wDark++;
                            }
                        int minor = Math.Min(wDark, wOn - wDark);
                        if (wOn == 0 || minor == 0 || minor * 3 < wOn)
                            failures.Add("tier " + (TelegraphTier)t
                                + " fill checker 4x4 window at " + ox
                                + "," + oy + " single-tone: " + wDark
                                + "/" + wOn);
                    }
            }
        }

        private static double Luminance(double r, double g, double b)
        {
            return 0.2126 * Linear(r) + 0.7152 * Linear(g)
                + 0.0722 * Linear(b);
        }

        private static double Linear(double c)
        {
            return c <= 0.04045 ? c / 12.92
                : Math.Pow((c + 0.055) / 1.055, 2.4);
        }
    }
}
