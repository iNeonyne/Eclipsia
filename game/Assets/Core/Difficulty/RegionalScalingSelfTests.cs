// Framework-free self-tests for regional scaling bands (OW-5).
// Run via DifficultySelfTests.RunAll(); empty = pass. TTK checks use
// the same TtkBalance bands combat prices from (EnemyPricing prices
// HP at the enemy level; the multiplier identity is checked here and
// the EnemyPricing integration in EnemyPricing.RegionalPricingSelfTests).
using System;
using System.Collections.Generic;
using Eclipsia.Core.Combat;

namespace Eclipsia.Core.Difficulty
{
    public static class RegionalScalingSelfTests
    {
        public static List<string> RunAll()
        {
            var failures = new List<string>();
            WestBandAuthoredOthersNot(failures);
            GradientWindows(failures);
            EverythingScalesWithinBand(failures);
            BossOffsetScalesNotFixed(failures);
            DisplayData(failures);
            TtkAtBandEdges(failures);
            StrikeScalingStaysFair(failures);
            InvalidInputsSafe(failures);
            return failures;
        }

        private static RegionalBand West
        {
            get { return RegionalScaling.BandFor(RegionId.West); }
        }

        private static void WestBandAuthoredOthersNot(List<string> f)
        {
            Check(f, "west band 1-10", West.MinLevel == 1 && West.MaxLevel == 10);
            foreach (RegionId region in Enum.GetValues(typeof(RegionId)))
            {
                RegionalBand band;
                bool authored = RegionalScaling.TryGetBand(region, out band);
                Check(f, "authored only west: " + region,
                    authored == (region == RegionId.West));
            }
            bool threw = false;
            try { RegionalScaling.BandFor(RegionId.Center); }
            catch (ArgumentOutOfRangeException) { threw = true; }
            Check(f, "unauthored region throws, no silent fallback", threw);
            threw = false;
            try { new RegionalBand(RegionId.West, 10, 1); }
            catch (ArgumentOutOfRangeException) { threw = true; }
            Check(f, "inverted band rejected", threw);
        }

        private static void GradientWindows(List<string> f)
        {
            int min, max;
            RegionalScaling.LocalWindow(West, 0.0, out min, out max);
            Check(f, "safe window 1-6", min == 1 && max == 6);
            RegionalScaling.LocalWindow(West, 0.5, out min, out max);
            Check(f, "mid window 3-8", min == 3 && max == 8);
            RegionalScaling.LocalWindow(West, 1.0, out min, out max);
            Check(f, "deep window 6-10", min == 6 && max == 10);
            // Monotonic + inside band across the whole gradient.
            int prevMin = 0, prevMax = 0;
            for (int i = 0; i <= 20; i++)
            {
                RegionalScaling.LocalWindow(West, i / 20.0, out min, out max);
                Check(f, "window monotonic/in-band g=" + i,
                    min >= prevMin && max >= prevMax
                    && min >= West.MinLevel && max <= West.MaxLevel
                    && min <= max);
                prevMin = min; prevMax = max;
            }
        }

        private static void EverythingScalesWithinBand(List<string> f)
        {
            // Scales with Elyra inside the window (not fixed).
            Check(f, "safe scales L1->1 L3->3 L6->6",
                RegionalScaling.EnemyLevelFor(West, 0.0, 1) == 1
                && RegionalScaling.EnemyLevelFor(West, 0.0, 3) == 3
                && RegionalScaling.EnemyLevelFor(West, 0.0, 6) == 6);
            // Band caps a high-level revisit; safe caps below deep.
            Check(f, "revisit caps safe 6 deep 10",
                RegionalScaling.EnemyLevelFor(West, 0.0, 20) == 6
                && RegionalScaling.EnemyLevelFor(West, 1.0, 20) == 10
                && RegionalScaling.EnemyLevelFor(West, 1.0, 50) == 10);
            // Danger gradient floors deep ground early (soft gating),
            // then the same ground scales evenly once Elyra catches up:
            // no pocket stays fixed-deadly (canon 30.3).
            Check(f, "L1 deep floored to 6", RegionalScaling.EnemyLevelFor(West, 1.0, 1) == 6);
            Check(f, "L6 deep even at 6", RegionalScaling.EnemyLevelFor(West, 1.0, 6) == 6);
            Check(f, "L8 deep scales to 8", RegionalScaling.EnemyLevelFor(West, 1.0, 8) == 8);
            // Deeper is never safer-scaled at any player level.
            for (int player = 1; player <= 20; player++)
            {
                int prev = 0;
                for (int i = 0; i <= 10; i++)
                {
                    int level = RegionalScaling.EnemyLevelFor(West, i / 10.0, player);
                    Check(f, "gradient monotonic p=" + player + " g=" + i, level >= prev);
                    prev = level;
                }
            }
        }

        private static void BossOffsetScalesNotFixed(List<string> f)
        {
            // Optional-boss +2 above band (canon 6.3): tracks player,
            // offset survives revisit, never a fixed level.
            Check(f, "boss +2 at L6 deep = 8",
                RegionalScaling.EnemyLevelFor(West, 1.0, 6, 2, true) == 8);
            Check(f, "boss +2 at L20 = 22 (above band, still scales)",
                RegionalScaling.EnemyLevelFor(West, 1.0, 20, 2, true) == 22);
            Check(f, "boss +2 early floored by gradient, not fixed",
                RegionalScaling.EnemyLevelFor(West, 1.0, 1, 2, true) == 6);
            // Without allowAboveBand the offset is band-capped (elites).
            Check(f, "elite +2 capped at band max",
                RegionalScaling.EnemyLevelFor(West, 1.0, 20, 2, false) == 10);
            Check(f, "negative offset ignored",
                RegionalScaling.EnemyLevelFor(West, 0.0, 3, -5) == 3);
        }

        private static void DisplayData(List<string> f)
        {
            EnemyLevelDisplay even = RegionalScaling.DisplayFor(West, 0.0, 1);
            Check(f, "display even Lv 1 no warning",
                even.EnemyLevel == 1 && even.Label == "Lv 1"
                && even.LevelDelta == 0 && even.Danger == EnemyDangerTier.Even
                && !even.ShowWarning);
            EnemyLevelDisplay deadly = RegionalScaling.DisplayFor(West, 1.0, 1);
            Check(f, "display L1 deep Lv 6 deadly + warning",
                deadly.EnemyLevel == 6 && deadly.Label == "Lv 6"
                && deadly.LevelDelta == 5
                && deadly.Danger == EnemyDangerTier.Deadly && deadly.ShowWarning);
            EnemyLevelDisplay revisit = RegionalScaling.DisplayFor(West, 0.0, 20);
            Check(f, "display revisit favourable",
                revisit.EnemyLevel == 6 && revisit.LevelDelta == -14
                && revisit.Danger == EnemyDangerTier.Favourable
                && !revisit.ShowWarning);
            Check(f, "danger delta thresholds",
                RegionalScaling.DangerForDelta(-2) == EnemyDangerTier.Favourable
                && RegionalScaling.DangerForDelta(-1) == EnemyDangerTier.Even
                && RegionalScaling.DangerForDelta(1) == EnemyDangerTier.Even
                && RegionalScaling.DangerForDelta(2) == EnemyDangerTier.Dangerous
                && RegionalScaling.DangerForDelta(3) == EnemyDangerTier.Dangerous
                && RegionalScaling.DangerForDelta(4) == EnemyDangerTier.Deadly);
        }

        private static void TtkAtBandEdges(List<string> f)
        {
            // Equal level at both band edges (L1 safe, L10 deep cap):
            // authored TTK sits inside its tier band unchanged.
            foreach (EnemyTier tier in Enum.GetValues(typeof(EnemyTier)))
            {
                TtkBand band = TtkBalance.BandFor(tier);
                double mid = band.MidSeconds;
                Check(f, "ttk in band at min edge " + tier,
                    band.Contains(RegionalScaling.ExpectedTtkSeconds(mid, 1, 1)));
                Check(f, "ttk in band at max edge " + tier,
                    band.Contains(RegionalScaling.ExpectedTtkSeconds(mid, 10, 10)));
            }
            Near(f, "ttk multiplier delta 0 = 1",
                RegionalScaling.TtkMultiplier(6, 6), 1.0);
            // Under-level edge: L1 deep West (enemy 6, delta +5).
            // Stretched but bounded - dangerous, not a sponge wall:
            // every tier stays within 1.35x its band ceiling.
            double stretch = RegionalScaling.TtkMultiplier(6, 1);
            Check(f, "L1 deep ttk stretch ~1.25x bounded",
                stretch > 1.20 && stretch < 1.30);
            foreach (EnemyTier tier in Enum.GetValues(typeof(EnemyTier)))
            {
                TtkBand band = TtkBalance.BandFor(tier);
                double ttk = RegionalScaling.ExpectedTtkSeconds(band.MaxSeconds, 6, 1);
                Check(f, "under-level ttk not spongy " + tier,
                    ttk <= band.MaxSeconds * 1.35);
            }
            // Over-level capped edge: L20 revisit deep (enemy 10).
            // Growth felt (TTK shrinks) but the fight is not deleted:
            // standard mid stays above the fodder floor.
            double shrink = RegionalScaling.TtkMultiplier(10, 20);
            Check(f, "revisit ttk shrink ~0.64x", shrink > 0.60 && shrink < 0.70);
            Check(f, "revisit standard still a fight",
                RegionalScaling.ExpectedTtkSeconds(
                    TtkBalance.BandFor(EnemyTier.Standard).MidSeconds, 10, 20)
                > TtkBalance.BandFor(EnemyTier.Fodder).MinSeconds);
            // Monotonic in delta.
            Check(f, "ttk multiplier monotonic",
                RegionalScaling.TtkMultiplier(1, 6) < RegionalScaling.TtkMultiplier(6, 6)
                && RegionalScaling.TtkMultiplier(6, 6) < RegionalScaling.TtkMultiplier(10, 6));
        }

        private static void StrikeScalingStaysFair(List<string> f)
        {
            // Authored percents (EnemyPricing): 6/11/18/28%.
            var authored = new Dictionary<TelegraphTier, double>
            {
                { TelegraphTier.Light, 0.06 },
                { TelegraphTier.Standard, 0.11 },
                { TelegraphTier.Heavy, 0.18 },
                { TelegraphTier.Signature, 0.28 },
            };
            foreach (KeyValuePair<TelegraphTier, double> kv in authored)
            {
                Near(f, "equal-level strike = authored " + kv.Key,
                    RegionalScaling.ScaledStrikeDamagePercent(kv.Key, kv.Value, 6, 6),
                    kv.Value);
                // Worst West delta (L1 vs deep L6) and absurd delta:
                // never past the tier ceiling, never a one-shot.
                foreach (int enemy in new[] { 6, 10, 50 })
                {
                    double pct = RegionalScaling.ScaledStrikeDamagePercent(
                        kv.Key, kv.Value, enemy, 1);
                    double bandMin, bandMax;
                    TelegraphRules.DamagePercentBand(kv.Key, out bandMin, out bandMax);
                    Check(f, "scaled strike capped " + kv.Key + " e=" + enemy,
                        pct <= bandMax + 1e-9
                        && pct <= DifficultyRules.MaxSingleStrikePercent);
                }
                // Capped revisit hits softer, not zero.
                double soft = RegionalScaling.ScaledStrikeDamagePercent(
                    kv.Key, kv.Value, 6, 20);
                Check(f, "revisit strike softer but present " + kv.Key,
                    soft > 0.0 && soft < kv.Value);
            }
            // L1 deep standard strike reaches ~band ceiling, the
            // danger signal, without crossing it.
            double deep = RegionalScaling.ScaledStrikeDamagePercent(
                TelegraphTier.Standard, 0.11, 6, 1);
            Check(f, "L1 deep standard strike near ceiling",
                deep > 0.13 && deep <= 0.14 + 1e-9);
        }

        private static void InvalidInputsSafe(List<string> f)
        {
            Check(f, "gradient NaN -> safe window",
                RegionalScaling.EnemyLevelFor(West, double.NaN, 1) == 1);
            Check(f, "gradient clamped high",
                RegionalScaling.EnemyLevelFor(West, 99.0, 1) == 6);
            Check(f, "player level clamped low",
                RegionalScaling.EnemyLevelFor(West, 0.0, -10) == 1);
            Check(f, "player level clamped high then band-capped",
                RegionalScaling.EnemyLevelFor(West, 1.0, 999) == 10);
        }

        private static void Check(List<string> f, string name, bool ok)
        {
            if (!ok) f.Add(name);
        }

        private static void Near(List<string> f, string name, double actual, double expected)
        {
            if (Math.Abs(actual - expected) > 1e-9)
                f.Add(name + " (got " + actual + ", want " + expected + ")");
        }
    }
}
