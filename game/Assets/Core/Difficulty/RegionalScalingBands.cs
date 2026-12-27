// Regional scaling bands (OW-5, Ch.1 West). Pure C#, no UnityEngine.
//
// Canon: gdd-canon 6.3 (enemy levels always displayed; enemies and ALL
// bosses scale with Elyra; regional min/max limit scaling; optional
// bosses may carry a +N level offset within/above the band) and 30.3
// (open world: everything scales WITHIN regional bands - danger gates
// the route, but no fixed-danger pocket stays deadly regardless of
// progression, and no invisible walls / "come back later" UI).
//
// Model: enemy level = clamp(playerLevel + offset, localMin, localMax)
// where the local window slides inside the regional band along an
// authored danger gradient (0 = safest ground, e.g. crater/Briarford
// side of the West; 1 = deepest ground, e.g. corruption front /
// Aldenmere approach). Early on, deep ground floors the enemy level
// above Elyra (danger teaches the route); as Elyra grows the same
// ground scales with her up to the band cap, and safe ground caps
// lower, so growth is felt on a revisit without any pocket staying
// fixed-deadly or fixed-trivial-by-design at intended level.
//
// ASSUMPTION tuning (labelled, playtest to confirm; change here only):
//   West band 1-10. Ch.1 starts at L1 and ends ~L6 at story pace
//   (gdd 6.1 chapter-end table); the cap leaves headroom for open-
//   world exploration/completionist levelling and an early West
//   return, while still capping a late-game revisit. Other regions
//   are deliberately UNAUTHORED here (TryGetBand returns false) -
//   their bands land with their own region tickets, never a silent
//   fallback to the West numbers.
//   Gradient window: localMin slides bandMin -> bandMin+55% of span,
//   localMax slides that same point -> bandMax. West: safe 1-6,
//   mid 3-8, deep 6-10. An L1 Elyra walking deep meets L6 (delta +5,
//   Deadly display, TTK stretched ~1.25x - dangerous, not a sponge
//   wall); an L6 Elyra there meets L6 (even); an L20 revisit caps
//   at L6 safe / L10 deep (growth felt, band honoured).
//   Strike % scales by HpGrowthPerLevel^delta (level-power proxy),
//   then DifficultyRules/telegraph band ceilings still cap it, so
//   scaling can never manufacture a one-shot. TTK scales by
//   ApGrowthPerLevel^delta because enemy HP is priced from realised
//   DPS at the ENEMY level (EnemyPricing) while Elyra deals DPS at
//   her own level.
using System;
using Eclipsia.Core.Combat;

namespace Eclipsia.Core.Difficulty
{
    /// <summary>The five canon regions. Only West is authored in OW-5.</summary>
    public enum RegionId
    {
        West = 0,
        South = 1,
        East = 2,
        North = 3,
        Center = 4,
    }

    /// <summary>
    /// Display danger class from the level delta (enemy - player).
    /// Data only: the HUD hook (later ticket) renders label + tier;
    /// meaning must never ride on colour alone.
    /// </summary>
    public enum EnemyDangerTier
    {
        Favourable = 0, // delta <= -2: growth felt, still a fight
        Even = 1,       // delta -1..+1: intended fight
        Dangerous = 2,  // delta +2..+3: warning before engagement
        Deadly = 3,     // delta >= +4: deep ground / boss offset early
    }

    /// <summary>One region's scaling band. Immutable authored data.</summary>
    public readonly struct RegionalBand
    {
        public readonly RegionId Region;
        public readonly int MinLevel;
        public readonly int MaxLevel;

        public RegionalBand(RegionId region, int minLevel, int maxLevel)
        {
            // Authored data is validated at construction: a bad band is
            // a build-time bug, never silently repaired at spawn time.
            if (minLevel < ElyraStats.MinLevel || maxLevel > ElyraStats.LevelCap
                || minLevel > maxLevel)
                throw new ArgumentOutOfRangeException(
                    "minLevel/maxLevel",
                    "band must satisfy 1 <= min <= max <= " + ElyraStats.LevelCap);
            Region = region;
            MinLevel = minLevel;
            MaxLevel = maxLevel;
        }

        public int Span { get { return MaxLevel - MinLevel; } }
    }

    /// <summary>
    /// Everything the HUD needs to show an enemy level (canon 6.3:
    /// always displayed). Pure data; no HUD files touched by OW-5.
    /// </summary>
    public readonly struct EnemyLevelDisplay
    {
        public readonly int EnemyLevel;
        public readonly int PlayerLevel;
        public readonly int LevelDelta;          // enemy - player
        public readonly EnemyDangerTier Danger;
        public readonly double DangerGradient;   // authored 0..1 input, clamped
        public readonly string Label;            // e.g. "Lv 6"

        public EnemyLevelDisplay(int enemyLevel, int playerLevel, double dangerGradient)
        {
            EnemyLevel = enemyLevel;
            PlayerLevel = playerLevel;
            LevelDelta = enemyLevel - playerLevel;
            Danger = RegionalScaling.DangerForDelta(LevelDelta);
            DangerGradient = RegionalScaling.ClampGradient(dangerGradient);
            Label = "Lv " + enemyLevel;
        }

        /// <summary>Environmental-warning hook: warn before engagement at Dangerous+.</summary>
        public bool ShowWarning
        {
            get { return Danger == EnemyDangerTier.Dangerous
                      || Danger == EnemyDangerTier.Deadly; }
        }
    }

    public static class RegionalScaling
    {
        /// <summary>Where the gradient window pivots inside the span (see header).</summary>
        public const double GradientPivotFraction = 0.55;

        // Authored bands. West only (OW-5); see header for rationale.
        private static readonly RegionalBand WestBand =
            new RegionalBand(RegionId.West, 1, 10);

        /// <summary>
        /// The authored band for a region. False = not authored yet;
        /// callers must not invent or borrow another region's band.
        /// </summary>
        public static bool TryGetBand(RegionId region, out RegionalBand band)
        {
            if (region == RegionId.West)
            {
                band = WestBand;
                return true;
            }
            band = default(RegionalBand);
            return false;
        }

        /// <summary>Band or throw: for call sites that require authored data.</summary>
        public static RegionalBand BandFor(RegionId region)
        {
            RegionalBand band;
            if (!TryGetBand(region, out band))
                throw new ArgumentOutOfRangeException(
                    "region", "no authored scaling band for " + region + " yet");
            return band;
        }

        public static double ClampGradient(double gradient)
        {
            if (double.IsNaN(gradient) || double.IsInfinity(gradient)) return 0.0;
            if (gradient < 0.0) return 0.0;
            if (gradient > 1.0) return 1.0;
            return gradient;
        }

        /// <summary>
        /// Local scaling window at a danger gradient. Both edges are
        /// monotonic non-decreasing in the gradient and always inside
        /// the regional band, so deeper ground is never safer-scaled
        /// than shallow ground at the same player level.
        /// </summary>
        public static void LocalWindow(
            RegionalBand band, double dangerGradient,
            out int localMin, out int localMax)
        {
            double g = ClampGradient(dangerGradient);
            double pivot = band.MinLevel + band.Span * GradientPivotFraction;
            localMin = RoundLevel(band.MinLevel + (pivot - band.MinLevel) * g);
            localMax = RoundLevel(pivot + (band.MaxLevel - pivot) * g);
            if (localMin < band.MinLevel) localMin = band.MinLevel;
            if (localMax > band.MaxLevel) localMax = band.MaxLevel;
            if (localMax < localMin) localMax = localMin;
        }

        /// <summary>
        /// Scaled enemy level: everything scales with Elyra, limited
        /// by the local window. <paramref name="levelOffset"/> is the
        /// authored +N for elites/optional bosses (canon 6.3); with
        /// <paramref name="allowAboveBand"/> (bosses) the band cap is
        /// lifted so the offset above the scaled baseline survives a
        /// high-level revisit (L20 +2 = L22), but the level still
        /// tracks the player - it is never a fixed wall. The gradient
        /// floor still applies early. Result within [1, LevelCap].
        /// </summary>
        public static int EnemyLevelFor(
            RegionalBand band, double dangerGradient, int playerLevel,
            int levelOffset = 0, bool allowAboveBand = false)
        {
            int player = ElyraStats.ClampLevel(playerLevel);
            int offset = levelOffset < 0 ? 0 : levelOffset;
            int localMin, localMax;
            LocalWindow(band, dangerGradient, out localMin, out localMax);
            int level = player + offset;
            if (level < localMin) level = localMin;
            if (!allowAboveBand && level > localMax) level = localMax;
            return ElyraStats.ClampLevel(level);
        }

        /// <summary>Display data for one enemy (HUD hook consumes this later).</summary>
        public static EnemyLevelDisplay DisplayFor(
            RegionalBand band, double dangerGradient, int playerLevel,
            int levelOffset = 0, bool allowAboveBand = false)
        {
            int player = ElyraStats.ClampLevel(playerLevel);
            int enemy = EnemyLevelFor(
                band, dangerGradient, player, levelOffset, allowAboveBand);
            return new EnemyLevelDisplay(enemy, player, dangerGradient);
        }

        public static EnemyDangerTier DangerForDelta(int levelDelta)
        {
            if (levelDelta <= -2) return EnemyDangerTier.Favourable;
            if (levelDelta <= 1) return EnemyDangerTier.Even;
            if (levelDelta <= 3) return EnemyDangerTier.Dangerous;
            return EnemyDangerTier.Deadly;
        }

        /// <summary>
        /// TTK stretch from the level delta: enemy HP priced at the
        /// enemy level, Elyra's DPS at hers (AP growth per level).
        /// Delta 0 = exactly the authored TTK band; +5 (L1 deep West)
        /// = ~1.25x; capped revisit delta -10 = ~0.64x, felt growth
        /// without deleting the fight.
        /// </summary>
        public static double TtkMultiplier(int enemyLevel, int playerLevel)
        {
            int delta = ElyraStats.ClampLevel(enemyLevel)
                      - ElyraStats.ClampLevel(playerLevel);
            return Math.Pow(ElyraStats.ApGrowthPerLevel, delta);
        }

        /// <summary>Expected TTK for an authored in-band TTK at this delta.</summary>
        public static double ExpectedTtkSeconds(
            double authoredTtkSeconds, int enemyLevel, int playerLevel)
        {
            if (authoredTtkSeconds <= 0.0) return 0.0;
            return authoredTtkSeconds * TtkMultiplier(enemyLevel, playerLevel);
        }

        /// <summary>
        /// Strike damage as a fraction of Elyra's max HP after level
        /// scaling, before difficulty sliders. Still capped at the
        /// telegraph tier's band ceiling (fairness invariant): a
        /// higher-level enemy hits harder up to the ceiling, never
        /// past it, so scaling alone cannot one-shot from full HP.
        /// DifficultyRules.StrikeDamagePercent applies sliders on top
        /// of this authored-and-scaled percent.
        /// </summary>
        public static double ScaledStrikeDamagePercent(
            TelegraphTier tier, double authoredPercentOfMaxHp,
            int enemyLevel, int playerLevel)
        {
            if (authoredPercentOfMaxHp <= 0.0) return 0.0;
            int delta = ElyraStats.ClampLevel(enemyLevel)
                      - ElyraStats.ClampLevel(playerLevel);
            double scaled = authoredPercentOfMaxHp
                * Math.Pow(ElyraStats.HpGrowthPerLevel, delta);
            double bandMin, bandMax;
            TelegraphRules.DamagePercentBand(tier, out bandMin, out bandMax);
            double cap = Math.Min(bandMax, DifficultyRules.MaxSingleStrikePercent);
            return scaled > cap ? cap : scaled;
        }

        private static int RoundLevel(double value)
        {
            return (int)Math.Round(value, MidpointRounding.AwayFromZero);
        }
    }
}
