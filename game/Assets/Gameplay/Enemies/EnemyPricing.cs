// Integrator wiring: enemy HP / strike damage / rewards, priced from
// Core tables instead of the old placeholder 1.0. Pure C# (no
// UnityEngine). Everything scales: HP derives from Elyra's AP at the
// area level via TtkBalance realised DPS; strike damage is authored as
// % of Elyra's max HP inside the TelegraphRules tier band and re-priced
// at strike time, so neither number is a flat absolute that scaling
// silently breaks.
//
// ASSUMPTION tuning (labelled, playtest to confirm; change here only):
//   realised DPS = (basic nominal + Dawnbrand on cooldown) x 0.90 hit
//     rate x 0.72 offensive uptime - the Ch.1 loadout (Dawnbrand only),
//     matching Tools/greybox.json basic_uptime 0.72.
//   role -> tier mapping and per-role HP position inside the TTK band
//     (teach-pack roles sit at the band floor so the crater pack reads
//     as a lesson, not a wall).
//   strike % per telegraph tier: light 6 / standard 11 / heavy 18 /
//     signature 28 (all inside their legal bands).
//   affinities: corrupted battlefield things are weak to Radiance
//     (Dawnbrand is the Ch.1 answer); Shield resists Radiance so its
//     flank/mark answer stays distinct. Corruption is not an element.
//   rewards: repair/ult fill per landed hit + kill bonus, sized so a
//     skilled ult fill lands in the design 45-75 s window and one
//     repair (25) takes roughly a pack clear, not one enemy.
using System;
using System.Collections.Generic;
using Eclipsia.Core.Combat;
using Eclipsia.Core.Difficulty;

namespace Eclipsia.Gameplay.Enemies
{
    public static class EnemyPricing
    {
        public const double AssumedHitRate = 0.90;
        public const double AssumedOffensiveUptime = 0.72;

        /// <summary>Ch.1 realised DPS at a level: basics + Dawnbrand, discounted honestly.</summary>
        public static double RealisedDpsCh1(int elyraLevel)
        {
            double ap = ElyraStats.AttackPower(elyraLevel);
            double nominal = TtkBalance.NominalBasicDps(ap)
                + TtkBalance.SkillApPerSecond(SkillId.Dawnbrand) * ap;
            return TtkBalance.RealisedDps(
                nominal, AssumedHitRate, AssumedOffensiveUptime, 1.0);
        }

        public static EnemyTier TierFor(EnemyRole role, EnemyModifier modifier)
        {
            EnemyTier tier;
            switch (role)
            {
                case EnemyRole.Swarm:
                case EnemyRole.Rusher:
                    tier = EnemyTier.Fodder;
                    break;
                case EnemyRole.Bruiser:
                case EnemyRole.Summoner:
                    tier = EnemyTier.Bruiser;
                    break;
                default: // FrontLine, Kiter, Caster, Shield, Support, Sniper
                    tier = EnemyTier.Standard;
                    break;
            }
            if ((modifier & EnemyModifier.Elite) != 0 && tier < EnemyTier.Elite)
                tier = EnemyTier.Elite;
            return tier;
        }

        /// <summary>Where inside the TTK band this role's HP sits (0 = floor, 1 = ceiling).</summary>
        public static double BandPositionFor(EnemyRole role)
        {
            switch (role)
            {
                case EnemyRole.Swarm: return 0.0;
                case EnemyRole.Rusher: return 0.25;
                case EnemyRole.FrontLine: return 0.0;
                case EnemyRole.Shield: return 0.5;
                case EnemyRole.Caster: return 0.25;
                case EnemyRole.Support: return 0.25;
                default: return 0.5;
            }
        }

        /// <summary>Max HP that lands this role in its TTK band at Ch.1 realised DPS.</summary>
        public static double MaxHpFor(EnemyRole role, EnemyModifier modifier, int elyraLevel)
        {
            TtkBand band = TtkBalance.BandFor(TierFor(role, modifier));
            double seconds = band.MinSeconds
                + (band.MaxSeconds - band.MinSeconds) * BandPositionFor(role);
            return RealisedDpsCh1(elyraLevel) * seconds;
        }

        // ---- regional scaling (OW-5): price at the ENEMY level ----
        // Enemy level comes from the regional band + danger gradient
        // (Core RegionalScaling); HP is then priced from realised DPS
        // at that enemy level, so equal-level TTK is exactly the
        // authored band, deep ground early stretches TTK by the level
        // delta, and a capped revisit shrinks it. Display data is
        // returned alongside for the HUD hook (later ticket); this
        // file renders nothing.

        /// <summary>Scaled enemy level + display data for a spawn in a region.</summary>
        public static EnemyLevelDisplay DisplayFor(
            RegionId region, double dangerGradient, int elyraLevel,
            int levelOffset = 0, bool allowAboveBand = false)
        {
            return RegionalScaling.DisplayFor(
                RegionalScaling.BandFor(region), dangerGradient,
                elyraLevel, levelOffset, allowAboveBand);
        }

        /// <summary>
        /// Max HP for a regionally scaled enemy. Elite modifier carries
        /// the authored +1 offset inside the band (its TTK tier already
        /// prices the fight length; the offset prices the level delta).
        /// </summary>
        public static double MaxHpForScaled(
            EnemyRole role, EnemyModifier modifier, int elyraLevel,
            RegionId region, double dangerGradient)
        {
            int offset = (modifier & EnemyModifier.Elite) != 0 ? 1 : 0;
            int enemyLevel = DisplayFor(
                region, dangerGradient, elyraLevel, offset).EnemyLevel;
            return MaxHpFor(role, modifier, enemyLevel);
        }

        /// <summary>
        /// Remnant boss HP under regional scaling: main-quest boss, so
        /// it scales with Elyra inside the West band (deep gradient,
        /// no above-band offset - that is for optional bosses).
        /// ASSUMPTION gradient 0.75 (causeway/remnant ground).
        /// </summary>
        public const double RemnantBossDangerGradient = 0.75;

        public static double RemnantBossMaxHpScaled(int elyraLevel)
        {
            int enemyLevel = DisplayFor(
                RegionId.West, RemnantBossDangerGradient, elyraLevel).EnemyLevel;
            return RemnantBossMaxHp(enemyLevel);
        }

        /// <summary>Expected TTK (s) of a scaled enemy vs Elyra's realised DPS.</summary>
        public static double ExpectedTtkSecondsScaled(
            EnemyRole role, EnemyModifier modifier, int elyraLevel,
            RegionId region, double dangerGradient)
        {
            double hp = MaxHpForScaled(
                role, modifier, elyraLevel, region, dangerGradient);
            return TtkBalance.TtkSeconds(hp, RealisedDpsCh1(elyraLevel));
        }

        /// <summary>
        /// First-boss HP: 60 s at Ch.1 realised DPS. ASSUMPTION exception:
        /// the core boss band is 90-150 s, the greybox validator band for
        /// this remnant is 35-60 s; a first boss with one unlocked skill
        /// sits at the greybox ceiling, and Dawnbrand weakness pulls the
        /// felt TTK below 60 s. Playtest decides; change here only.
        /// </summary>
        public const double RemnantBossTtkSeconds = 60.0;

        public static double RemnantBossMaxHp(int elyraLevel)
        {
            return RealisedDpsCh1(elyraLevel) * RemnantBossTtkSeconds;
        }

        /// <summary>Authored strike damage as % of Elyra max HP, per telegraph tier.</summary>
        public static double StrikeDamagePercent(TelegraphTier tier)
        {
            switch (tier)
            {
                case TelegraphTier.Light: return 0.06;
                case TelegraphTier.Standard: return 0.11;
                case TelegraphTier.Heavy: return 0.18;
                case TelegraphTier.Signature: return 0.28;
                default: return 0.11;
            }
        }

        /// <summary>
        /// Strike % after regional level scaling (before difficulty
        /// sliders; DifficultyRules applies those and re-caps). A
        /// higher-level enemy hits harder up to the telegraph band
        /// ceiling, never past it - scaling cannot one-shot.
        /// </summary>
        public static double StrikeDamagePercentScaled(
            TelegraphTier tier, int enemyLevel, int elyraLevel)
        {
            return RegionalScaling.ScaledStrikeDamagePercent(
                tier, StrikeDamagePercent(tier), enemyLevel, elyraLevel);
        }

        public static AffinityProfile AffinitiesFor(EnemyRole role)
        {
            switch (role)
            {
                case EnemyRole.Shield:
                    return new AffinityProfile(
                        Affinity.Resistant, Affinity.Neutral, Affinity.Weak);
                case EnemyRole.FrontLine:
                case EnemyRole.Bruiser:
                case EnemyRole.Caster:
                case EnemyRole.Summoner:
                    return AffinityProfile.WeakTo(Element.Radiance);
                case EnemyRole.Swarm:
                    return AffinityProfile.WeakTo(Element.Ember);
                case EnemyRole.Support:
                    return AffinityProfile.WeakTo(Element.Void);
                default:
                    return AffinityProfile.Neutral;
            }
        }

        /// <summary>Corrupted battlefield remnant: Radiance is the answer Elyra just resonated with.</summary>
        public static AffinityProfile RemnantBossAffinities
        {
            get { return AffinityProfile.WeakTo(Element.Radiance); }
        }

        /// <summary>Foot radius for arc/overlap tests (greybox placeholder bodies).</summary>
        public static float RadiusFor(EnemyRole role)
        {
            switch (role)
            {
                case EnemyRole.Swarm: return 0.32f;
                case EnemyRole.Bruiser: return 0.55f;
                case EnemyRole.Shield: return 0.48f;
                default: return 0.42f;
            }
        }

        // ---- rewards: the two non-cooldown pools fill from landed hits ----
        public const double RepairPerLandedHit = 0.8;
        public const double UltimatePerLandedHit = 0.55;
        public const double RepairPerKill = 6.0;
        public const double UltimatePerKill = 4.0;
        public const double RepairPerBossKill = 25.0;   // exactly one repair
        public const double UltimatePerBossKill = 20.0;

        public static void KillReward(EnemyTier tier, out double repair, out double ultimate)
        {
            if (tier == EnemyTier.Boss)
            {
                repair = RepairPerBossKill;
                ultimate = UltimatePerBossKill;
            }
            else
            {
                repair = RepairPerKill;
                ultimate = UltimatePerKill;
            }
        }

        /// <summary>
        /// OW-5 integration self-tests: scaled HP/TTK at the West band
        /// edges through the real pricing path. Empty = pass.
        /// Integrator hook: call from EnemySelfTests/EditMode wrapper
        /// (outside OW-5 file ownership); Core band maths is already
        /// covered via DifficultySelfTests.
        /// </summary>
        public static List<string> RegionalPricingSelfTests()
        {
            var f = new List<string>();
            // Equal level at both edges: TTK inside the tier band for
            // every role (L1 safe gradient 0; L10 deep gradient 1).
            foreach (EnemyRole role in Enum.GetValues(typeof(EnemyRole)))
            {
                TtkBand band = TtkBalance.BandFor(TierFor(role, EnemyModifier.None));
                double lowEdge = ExpectedTtkSecondsScaled(
                    role, EnemyModifier.None, 1, RegionId.West, 0.0);
                double highEdge = ExpectedTtkSecondsScaled(
                    role, EnemyModifier.None, 10, RegionId.West, 1.0);
                if (!band.Contains(lowEdge))
                    f.Add("ttk in band L1 safe edge " + role + " got " + lowEdge);
                if (!band.Contains(highEdge))
                    f.Add("ttk in band L10 deep edge " + role + " got " + highEdge);
                // Under-level edge (L1 deep, enemy L6): stretched,
                // bounded, never spongy (>1.35x band ceiling).
                double deep = ExpectedTtkSecondsScaled(
                    role, EnemyModifier.None, 1, RegionId.West, 1.0);
                if (!(deep > lowEdge && deep <= band.MaxSeconds * 1.35))
                    f.Add("ttk L1 deep bounded " + role + " got " + deep);
                // Capped revisit (L20 deep, enemy L10): growth felt.
                double revisit = ExpectedTtkSecondsScaled(
                    role, EnemyModifier.None, 20, RegionId.West, 1.0);
                if (!(revisit > 0.0 && revisit < highEdge))
                    f.Add("ttk revisit shrinks " + role + " got " + revisit);
            }
            // Elite +1 offset stays in its (elite) TTK band at L6 deep.
            double eliteTtk = ExpectedTtkSecondsScaled(
                EnemyRole.FrontLine, EnemyModifier.Elite, 6, RegionId.West, 1.0);
            if (!TtkBalance.BandFor(EnemyTier.Elite).Contains(eliteTtk))
                f.Add("elite ttk in band got " + eliteTtk);
            if (DisplayFor(RegionId.West, 1.0, 6, 1).EnemyLevel != 7)
                f.Add("elite display level 7 at L6 deep");
            // Boss scales inside the band: gradient 0.75 window is
            // 5-9, so L1 floors to 5, L6 is even, L20 caps at 9.
            if (!(Math.Abs(RemnantBossMaxHpScaled(1) - RemnantBossMaxHp(5)) < 1e-9
                  && Math.Abs(RemnantBossMaxHpScaled(6) - RemnantBossMaxHp(6)) < 1e-9
                  && Math.Abs(RemnantBossMaxHpScaled(20) - RemnantBossMaxHp(9)) < 1e-9))
                f.Add("remnant boss hp scales within west band");
            // Scaled strike: equal = authored, deep-early capped.
            if (Math.Abs(StrikeDamagePercentScaled(TelegraphTier.Standard, 6, 6)
                    - StrikeDamagePercent(TelegraphTier.Standard)) > 1e-9)
                f.Add("scaled strike equal-level = authored");
            if (StrikeDamagePercentScaled(TelegraphTier.Signature, 10, 1) > 0.35)
                f.Add("scaled signature strike capped at 35%");
            return f;
        }
    }
}
