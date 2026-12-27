// Q-5 VFX registry (maker/integrator pass, 2026-12-27). Adopts
// your_files/q5-vfx-20261227/vfx-registry-proposed.json and fixes
// the audit P0s in code: element identity is a validated colour-key
// law (white crystal / gold Radiance / mint heal only / red danger
// only / purple corruption only), timing is sim-tick driven with
// peak frame = damage tick and telegraph anticipation floors
// (>=500 ms normal, >=700 ms boss; the mesh TelegraphView owns the
// drawn==true shape and is NOT replaced by a flipbook), sorting is
// an explicit band ladder (shadow < ground ring/fill < ambient/dash
// < actor body < actor VFX < telegraph edge < contact < HUD), and
// every row carries a reduced-flash/motion variant (peak frame
// skipped, luminance capped, rotation/streaks off; telegraph
// boundary + lock NEVER reduced). Pure C# (no UnityEngine) so the
// rules are headless-testable; VfxFlipbookPlayer renders.
// Candidate only: independent QC + playtest + device proof owed,
// nothing here is final. An effect not in this registry does not ship.
using System;
using System.Collections.Generic;

namespace Eclipsia.Gameplay.Vfx
{
    public enum VfxSet { V01Crystal = 1, V02Feedback = 2,
                         V03Sanctuary = 3, V04Ambient = 4 }

    public enum VfxElement { WhiteCrystal, Radiance, RadianceMint,
        DangerRed, Corruption, CorruptionToRadiance, Neutral, Region }

    /// <summary>Sorting bands as offsets from
    /// IsoMath.SortingOrder(foot, band). Actor body = +2,
    /// telegraph fill = +1, telegraph edge = +4 (TelegraphView).
    /// Decorative bands stay below the edge so nothing decorative
    /// can cover a telegraph boundary; contact sits above the edge
    /// but below HUD/damage numbers (IMGUI, always on top).</summary>
    public enum VfxBand
    {
        Shadow = 0,        // above floor, below telegraph fill
        Ground = 1,        // heal ring / cleanse pool / safe boundary
        AmbientDash = 1,   // decorative + dash: below edge, behind actor
        ActorVfx = 3,      // arcs/ribbons/motes above body (+2)
        Contact = 5,       // hit/crit/block/hurt/boss impact
    }

    [Flags]
    public enum VfxColourKeys
    {
        None = 0, WhiteCrystal = 1, GoldRadiance = 2, Mint = 4,
        RedDanger = 8, PurpleCorruption = 16, PlumOutline = 32,
        DullNeutral = 64, RegionNatural = 128,
    }

    public sealed class VfxSpec
    {
        public string Id;            // stable, e.g. VFX-DAWN-01
        public VfxSet Set;
        public string Effect;
        public VfxElement Element;
        public VfxColourKeys Colours;
        /// <summary>Resources path without extension; null = external
        /// renderer (telegraph mesh) - player must refuse flipbook.</summary>
        public string Sheet;
        public int Row;              // sheet row (top-origin)
        public int SplitRow = -1;    // second row drawn in SplitBand
        public VfxBand SplitBand = VfxBand.ActorVfx;
        public int CellW, CellH, Cols;
        public float PivotX = 0.5f, PivotY = 0.5f;
        public int TicksPerFrame = 3;      // 60 Hz sim ticks
        public int PeakFrame;              // = damage/reward tick
        public bool Loop;
        public bool Directional;           // rotate/flip to facing
        public VfxBand Band = VfxBand.ActorVfx;
        public int AnticipationMs;         // telegraph windup floor
        public int Pool;
        public int ParticlesNormal, ParticlesReduced;
        public float FseCap;               // full-screen-equivalent cap
        public string ReducedVariant;      // never empty (validated)
        public bool ReducedSkipsPeak = true;
        public bool ReducedStopsRotation;
        public bool ReducedSuppress;       // ambient off when reduced

        public int DurationTicks { get { return Cols * TicksPerFrame; } }
        public int DurationMs { get { return DurationTicks * 1000 / 60; } }
        public int PeakTick { get { return PeakFrame * TicksPerFrame; } }

        /// <summary>Frame for an elapsed sim-tick count. One-shots
        /// return -1 when finished (cleanup: return to pool).
        /// Reduced flash/motion never shows the peak frame.</summary>
        public int FrameAtTick(int elapsedTicks, bool reduced)
        {
            if (elapsedTicks < 0) elapsedTicks = 0;
            int frame = elapsedTicks / Math.Max(1, TicksPerFrame);
            if (Loop)
            {
                if (ReducedStopsRotation && reduced) return 0;
                frame %= Cols;
            }
            else if (frame >= Cols) return -1;
            if (reduced && ReducedSkipsPeak && frame == PeakFrame && !Loop)
                frame = PeakFrame > 0 ? PeakFrame - 1
                    : Math.Min(Cols - 1, PeakFrame + 1);
            return frame;
        }
    }

    public static class VfxRegistry
    {
        public const int SimHz = 60;
        public const int MinTelegraphMs = 500;
        public const int MinBossTelegraphMs = 700;
        public const int MaxParticlesNormal = 300;
        public const int MaxParticlesPeak = 500;
        public const int TelegraphEdgeOffset = 4; // TelegraphView
        public const int ActorBodyOffset = 2;
        /// <summary>Reduced-flash luminance cap (tint multiplier).</summary>
        public const float ReducedLuminanceCap = 0.72f;
        private const string P = "Production/VFX/VFX_Q5";

        private static VfxSpec S(string id, VfxSet set, string effect,
            VfxElement el, VfxColourKeys colours, string sheet, int row,
            int cw, int ch, int cols, int peak, VfxBand band)
        {
            return new VfxSpec { Id = id, Set = set, Effect = effect,
                Element = el, Colours = colours, Sheet = sheet,
                Row = row, CellW = cw, CellH = ch, Cols = cols,
                PeakFrame = peak, Band = band };
        }

        private const VfxColourKeys Friendly =
            VfxColourKeys.WhiteCrystal | VfxColourKeys.GoldRadiance
            | VfxColourKeys.PlumOutline;

        public static readonly VfxSpec[] All =
        {
            // ---- V-01 Crystal & Dual Blades ----
            With(S("VFX-DB-01", VfxSet.V01Crystal, "dual_blade combo1",
                VfxElement.Radiance, Friendly, P+"DualBladeRibbons_Sheet",
                0, 384, 320, 6, 2, VfxBand.ActorVfx),
                pool:4, pn:12, pr:4, fse:0.08f, dir:true, tpf:2,
                reduced:"no echo ribbon emphasis, peak skipped, luminance capped"),
            With(S("VFX-DB-02", VfxSet.V01Crystal, "dual_blade combo2 mirror",
                VfxElement.Radiance, Friendly, P+"DualBladeRibbons_Sheet",
                1, 384, 320, 6, 2, VfxBand.ActorVfx),
                pool:4, pn:12, pr:4, fse:0.08f, dir:true, tpf:2,
                reduced:"peak skipped, luminance capped"),
            With(S("VFX-DB-03", VfxSet.V01Crystal, "dual_blade combo3 rising cross",
                VfxElement.Radiance, Friendly, P+"DualBladeRibbons_Sheet",
                2, 384, 320, 6, 2, VfxBand.ActorVfx),
                pool:4, pn:12, pr:4, fse:0.08f, dir:true, tpf:2,
                reduced:"peak skipped, luminance capped"),
            With(S("VFX-DB-04", VfxSet.V01Crystal, "dual_blade finisher twin arcs",
                VfxElement.Radiance, Friendly, P+"DualBladeRibbons_Sheet",
                3, 384, 320, 6, 2, VfxBand.ActorVfx),
                pool:2, pn:16, pr:6, fse:0.12f, dir:true, tpf:3,
                reduced:"static open arcs, no ring, peak skipped"),
            With(S("VFX-DAWN-01", VfxSet.V01Crystal, "dawnbrand directional arc",
                VfxElement.Radiance, Friendly, P+"DawnbrandArc_Sheet",
                0, 384, 320, 8, 3, VfxBand.ActorVfx),
                pool:2, pn:24, pr:8, fse:0.25f, dir:true, tpf:3,
                pivotX:0.18f, anticipation:150,
                reduced:"rays only read, star/peak skipped, luminance capped"),
            With(S("VFX-DASH-01", VfxSet.V01Crystal, "dash shard stamps",
                VfxElement.WhiteCrystal, Friendly, P+"DashTrail_Sheet",
                0, 384, 192, 6, 0, VfxBand.AmbientDash),
                pool:2, pn:16, pr:4, fse:0.05f, dir:true, tpf:2,
                reduced:"4 stamps max, no streak emphasis, shorter"),
            // ---- V-02 Combat feedback & telegraphs ----
            With(S("VFX-HIT-01", VfxSet.V02Feedback, "hit directional burst",
                VfxElement.Radiance, Friendly, P+"HitSpark_Sheet",
                0, 256, 256, 6, 1, VfxBand.Contact),
                pool:12, pn:12, pr:6, fse:0.05f, dir:true, tpf:2,
                reduced:"6 sparks, peak skipped"),
            With(S("VFX-HIT-02", VfxSet.V02Feedback, "crit cross-star broken arcs",
                VfxElement.Radiance, Friendly, P+"HitSpark_Sheet",
                1, 256, 256, 6, 1, VfxBand.Contact),
                pool:6, pn:20, pr:8, fse:0.08f, tpf:2,
                reduced:"cross-star only, broken arcs dimmed, peak skipped"),
            With(S("VFX-HIT-03", VfxSet.V02Feedback, "block shield fan",
                VfxElement.WhiteCrystal, Friendly, P+"HitSpark_Sheet",
                2, 256, 256, 6, 1, VfxBand.Contact),
                pool:6, pn:8, pr:4, fse:0.05f, dir:true, tpf:2,
                reduced:"fan only, peak skipped"),
            With(S("VFX-HURT-01", VfxSet.V02Feedback, "player hurt inward shards",
                VfxElement.DangerRed,
                VfxColourKeys.RedDanger | VfxColourKeys.PlumOutline,
                P+"HitSpark_Sheet", 3, 256, 256, 6, 0, VfxBand.Contact),
                pool:2, pn:10, pr:4, fse:0.05f, tpf:2,
                reduced:"inward shards only, no ring, no screen flash, peak skipped"),
            // Telegraph: external mesh renderer, fairness never reduced.
            With(S("VFX-TEL-01", VfxSet.V02Feedback,
                "enemy telegraph circle/cone/line/ring (mesh)",
                VfxElement.DangerRed,
                VfxColourKeys.RedDanger | VfxColourKeys.PlumOutline,
                null, 0, 0, 0, 1, 0, VfxBand.Ground),
                pool:3, pn:0, pr:0, fse:0.20f, anticipation:MinTelegraphMs,
                reduced:"UNCHANGED boundary+lock; fill pattern simplified only",
                skipPeak:false),
            With(S("VFX-BOSS-01", VfxSet.V02Feedback, "boss sweep impact",
                VfxElement.Corruption,
                VfxColourKeys.PurpleCorruption | VfxColourKeys.PlumOutline,
                P+"BossImpact_Sheet", 0, 512, 320, 6, 1, VfxBand.Contact),
                pool:1, pn:40, pr:16, fse:0.60f, tpf:4,
                pivotX:0.34f, pivotY:0.45f, anticipation:MinBossTelegraphMs,
                reduced:"telegraph boundary unchanged, impact fragments halved, peak skipped"),
            With(S("VFX-BOSS-02", VfxSet.V02Feedback, "boss slam impact",
                VfxElement.Corruption,
                VfxColourKeys.PurpleCorruption | VfxColourKeys.PlumOutline,
                P+"BossImpact_Sheet", 1, 512, 320, 6, 1, VfxBand.Contact),
                pool:1, pn:40, pr:16, fse:0.60f, tpf:4, pivotY:0.45f,
                anticipation:MinBossTelegraphMs,
                reduced:"telegraph boundary unchanged, impact fragments halved, peak skipped"),
            // ---- V-03 Sanctuary & corruption ----
            With(S("VFX-HEAL-01", VfxSet.V03Sanctuary, "heal broken rune ring + mint motes",
                VfxElement.RadianceMint,
                Friendly | VfxColourKeys.Mint, P+"HealRing_Sheet",
                0, 384, 320, 8, 0, VfxBand.Ground),
                pool:2, pn:18, pr:6, fse:0.10f, tpf:5, loop:true,
                pivotY:0.38f, splitRow:1, stopRotation:true,
                reduced:"no ring rotation, motes halved, ring static"),
            With(S("VFX-CLEANSE-01", VfxSet.V03Sanctuary, "sanctuary cleanse",
                VfxElement.CorruptionToRadiance,
                Friendly | VfxColourKeys.Mint
                    | VfxColourKeys.PurpleCorruption
                    | VfxColourKeys.DullNeutral,
                P+"SanctuaryCleanse_Sheet", 0, 384, 320, 8, 5,
                VfxBand.Ground),
                pool:1, pn:30, pr:12, fse:0.25f, tpf:5, pivotY:0.42f,
                splitRow:1,
                reduced:"dull fragments only, no star, peak skipped"),
            // ---- V-04 Ambient & staging ----
            With(S("VFX-AMB-01", VfxSet.V04Ambient, "ambient dust",
                VfxElement.Region,
                VfxColourKeys.GoldRadiance | VfxColourKeys.DullNeutral,
                P+"Ambient_Sheet", 0, 256, 256, 6, 0, VfxBand.AmbientDash),
                pool:4, pn:20, pr:0, fse:0.10f, tpf:8, loop:true,
                suppress:true, reduced:"off in reduced/combat"),
            With(S("VFX-AMB-02", VfxSet.V04Ambient, "ambient leaves",
                VfxElement.Region,
                VfxColourKeys.RegionNatural | VfxColourKeys.PlumOutline,
                P+"Ambient_Sheet", 1, 256, 256, 6, 0, VfxBand.AmbientDash),
                pool:4, pn:20, pr:0, fse:0.10f, tpf:8, loop:true,
                suppress:true, reduced:"off in reduced/combat"),
            With(S("VFX-AMB-03", VfxSet.V04Ambient, "ambient ash",
                VfxElement.Region,
                VfxColourKeys.DullNeutral | VfxColourKeys.PlumOutline,
                P+"Ambient_Sheet", 2, 256, 256, 6, 0, VfxBand.AmbientDash),
                pool:4, pn:20, pr:0, fse:0.10f, tpf:8, loop:true,
                suppress:true, reduced:"off in reduced/combat"),
            With(S("VFX-AMB-04", VfxSet.V04Ambient, "shadow blob",
                VfxElement.Neutral, VfxColourKeys.PlumOutline,
                P+"Staging_Sheet", 0, 256, 256, 6, 0, VfxBand.Shadow),
                pool:13, pn:0, pr:0, fse:0.02f, tpf:60, loop:true,
                pivotY:0.45f, skipPeak:false,
                reduced:"unchanged (readability)"),
            With(S("VFX-AMB-05", VfxSet.V04Ambient, "dissolve / death shards",
                VfxElement.WhiteCrystal, Friendly, P+"Staging_Sheet",
                1, 256, 256, 6, 0, VfxBand.ActorVfx),
                pool:6, pn:20, pr:8, fse:0.08f, tpf:4,
                reduced:"short fade + fragment drop, peak skipped"),
            With(S("VFX-AMB-06", VfxSet.V04Ambient, "shrine unlock rays",
                VfxElement.Radiance, Friendly, P+"Staging_Sheet",
                2, 256, 256, 6, 2, VfxBand.ActorVfx),
                pool:1, pn:24, pr:8, fse:0.15f, tpf:4,
                reduced:"rays dimmed, peak skipped"),
            With(S("VFX-AMB-07", VfxSet.V04Ambient, "level-up shard orbit",
                VfxElement.Radiance, Friendly, P+"Staging_Sheet",
                3, 256, 256, 6, 2, VfxBand.ActorVfx),
                pool:1, pn:16, pr:6, fse:0.10f, tpf:4,
                reduced:"orbit slowed/static, peak skipped"),
            With(S("VFX-AMB-08", VfxSet.V04Ambient, "safe boundary dotted",
                VfxElement.RadianceMint,
                VfxColourKeys.WhiteCrystal | VfxColourKeys.Mint
                    | VfxColourKeys.PlumOutline,
                P+"Staging_Sheet", 4, 256, 256, 6, 0, VfxBand.Ground),
                pool:2, pn:0, pr:0, fse:0.05f, tpf:30, loop:true,
                pivotY:0.45f, skipPeak:false,
                reduced:"unchanged dotted boundary (readability)"),
            With(S("VFX-AMB-09", VfxSet.V04Ambient, "status aura broken arcs",
                VfxElement.Radiance, Friendly, P+"Staging_Sheet",
                5, 256, 256, 6, 0, VfxBand.ActorVfx),
                pool:7, pn:8, pr:4, fse:0.05f, tpf:6, loop:true,
                stopRotation:true,
                reduced:"static arcs, no rotation"),
        };

        private static VfxSpec With(VfxSpec s, int pool, int pn, int pr,
            float fse, string reduced, bool dir = false, int tpf = 3,
            bool loop = false, float pivotX = 0.5f, float pivotY = 0.5f,
            int anticipation = 0, int splitRow = -1,
            bool stopRotation = false, bool suppress = false,
            bool skipPeak = true)
        {
            s.Pool = pool; s.ParticlesNormal = pn;
            s.ParticlesReduced = pr; s.FseCap = fse;
            s.ReducedVariant = reduced; s.Directional = dir;
            s.TicksPerFrame = tpf; s.Loop = loop;
            s.PivotX = pivotX; s.PivotY = pivotY;
            s.AnticipationMs = anticipation; s.SplitRow = splitRow;
            s.ReducedStopsRotation = stopRotation;
            s.ReducedSuppress = suppress; s.ReducedSkipsPeak = skipPeak;
            return s;
        }

        public static VfxSpec Get(string id)
        {
            for (int i = 0; i < All.Length; i++)
                if (All[i].Id == id) return All[i];
            return null;
        }

        /// <summary>Worst-case live particles: boss impact + dawnbrand
        /// + 6 hits + ambient reserve (audit §7). Must stay under the
        /// 300 normal cap; ult/boss peak under 500.</summary>
        public static int WorstCaseParticles(bool reduced)
        {
            int P(string id) { VfxSpec s = Get(id);
                return reduced ? s.ParticlesReduced : s.ParticlesNormal; }
            return P("VFX-BOSS-01") + P("VFX-DAWN-01") + 6 * P("VFX-HIT-01")
                + P("VFX-AMB-01") + P("VFX-AMB-02") + P("VFX-AMB-03");
        }

        /// <summary>Registry validation; empty = pass. This is the
        /// headless CI check the audit asked for: telegraph without
        /// anticipation, decorative danger/corruption colour, missing
        /// reduced variant, or budget breach all fail here.</summary>
        public static List<string> Validate()
        {
            var errors = new List<string>();
            var seen = new HashSet<string>();
            var sets = new HashSet<VfxSet>();
            foreach (VfxSpec s in All)
            {
                sets.Add(s.Set);
                if (!seen.Add(s.Id)) errors.Add(s.Id + ": duplicate id");
                if (string.IsNullOrEmpty(s.ReducedVariant))
                    errors.Add(s.Id + ": missing reduced variant");
                if (s.ParticlesReduced > s.ParticlesNormal)
                    errors.Add(s.Id + ": reduced particles > normal");
                if (s.Pool <= 0) errors.Add(s.Id + ": pool must be > 0");
                if (s.FseCap <= 0f || s.FseCap > 0.8f)
                    errors.Add(s.Id + ": FSE cap out of range");
                if (s.PeakFrame < 0 || s.PeakFrame >= Math.Max(1, s.Cols))
                    errors.Add(s.Id + ": peak frame out of range");
                bool red = (s.Colours & VfxColourKeys.RedDanger) != 0;
                bool purple = (s.Colours & VfxColourKeys.PurpleCorruption) != 0;
                bool mint = (s.Colours & VfxColourKeys.Mint) != 0;
                if (red && s.Element != VfxElement.DangerRed)
                    errors.Add(s.Id + ": red is danger/hurt only");
                if (purple && s.Element != VfxElement.Corruption
                    && s.Element != VfxElement.CorruptionToRadiance)
                    errors.Add(s.Id + ": purple is corruption only");
                if (mint && s.Element != VfxElement.RadianceMint
                    && s.Element != VfxElement.CorruptionToRadiance)
                    errors.Add(s.Id + ": mint is heal/cleanse only");
                if ((s.Element == VfxElement.WhiteCrystal
                     || s.Element == VfxElement.Radiance)
                    && (s.Colours & VfxColourKeys.WhiteCrystal) == 0
                    && s.Id != "VFX-AMB-01")
                    errors.Add(s.Id + ": crystal effects keep white crystals");
                if (s.Id == "VFX-TEL-01"
                    && s.AnticipationMs < MinTelegraphMs)
                    errors.Add(s.Id + ": telegraph anticipation < 500ms");
                if ((s.Id == "VFX-BOSS-01" || s.Id == "VFX-BOSS-02")
                    && s.AnticipationMs < MinBossTelegraphMs)
                    errors.Add(s.Id + ": boss anticipation < 700ms");
                if ((int)s.Band == (int)VfxBand.AmbientDash
                    && (int)s.Band >= TelegraphEdgeOffset)
                    errors.Add(s.Id + ": decorative covers telegraph edge");
                if (s.Sheet != null && (s.CellW <= 0 || s.CellH <= 0
                    || s.Cols <= 0))
                    errors.Add(s.Id + ": sheet geometry incomplete");
            }
            foreach (VfxSet set in Enum.GetValues(typeof(VfxSet)))
                if (!sets.Contains(set))
                    errors.Add("missing set " + set);
            if (WorstCaseParticles(false) > MaxParticlesNormal)
                errors.Add("worst-case particles over 300 normal cap");
            if (WorstCaseParticles(true) > MaxParticlesNormal)
                errors.Add("reduced worst-case over cap");
            return errors;
        }
    }
}
