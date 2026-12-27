// Q-5 VFX registry self-tests (pure C#, headless). Maker tests only:
// passing here is NOT independent QC, playtest, or device proof.
using System.Collections.Generic;

namespace Eclipsia.Gameplay.Vfx
{
    public static class VfxRegistrySelfTests
    {
        public static List<string> RunAll()
        {
            var f = new List<string>();
            void Check(string name, bool ok) { if (!ok) f.Add(name); }

            List<string> errors = VfxRegistry.Validate();
            Check("registry validates: " + string.Join("; ", errors.ToArray()),
                errors.Count == 0);
            Check("24 registry rows V-01..V-04", VfxRegistry.All.Length == 24);

            // Element identity law.
            foreach (VfxSpec s in VfxRegistry.All)
            {
                bool friendly = s.Element == VfxElement.Radiance
                    || s.Element == VfxElement.WhiteCrystal
                    || s.Element == VfxElement.RadianceMint;
                if (friendly)
                {
                    Check(s.Id + " friendly has no red",
                        (s.Colours & VfxColourKeys.RedDanger) == 0);
                    Check(s.Id + " friendly has no purple",
                        (s.Colours & VfxColourKeys.PurpleCorruption) == 0);
                }
            }
            Check("hurt is the only red flipbook",
                VfxRegistry.Get("VFX-HURT-01").Element
                    == VfxElement.DangerRed);
            Check("boss impact purple corruption, no red",
                (VfxRegistry.Get("VFX-BOSS-02").Colours
                    & VfxColourKeys.RedDanger) == 0);

            // Timing: peak = damage tick, anticipation floors, dash/hit fast.
            VfxSpec dawn = VfxRegistry.Get("VFX-DAWN-01");
            Check("dawnbrand peak frame at peak tick",
                dawn.FrameAtTick(dawn.PeakTick, false) == dawn.PeakFrame);
            Check("dawnbrand origin pivot (not centre)", dawn.PivotX < 0.3f);
            Check("boss anticipation >=700ms",
                VfxRegistry.Get("VFX-BOSS-01").AnticipationMs >= 700);
            Check("telegraph anticipation >=500ms, external mesh",
                VfxRegistry.Get("VFX-TEL-01").AnticipationMs >= 500
                && VfxRegistry.Get("VFX-TEL-01").Sheet == null);
            Check("dash gone <=250ms",
                VfxRegistry.Get("VFX-DASH-01").DurationMs <= 250);
            Check("hit feedback <=250ms",
                VfxRegistry.Get("VFX-HIT-01").DurationMs <= 250);
            Check("one-shot cleans up after duration",
                dawn.FrameAtTick(dawn.DurationTicks, false) == -1);

            // Sorting ladder.
            Check("shadow below telegraph fill",
                (int)VfxBand.Shadow < 1);
            Check("ground/ambient/dash below telegraph edge",
                (int)VfxBand.Ground < VfxRegistry.TelegraphEdgeOffset
                && (int)VfxBand.AmbientDash
                    < VfxRegistry.TelegraphEdgeOffset);
            Check("actor VFX above body, contact above edge",
                (int)VfxBand.ActorVfx > VfxRegistry.ActorBodyOffset
                && (int)VfxBand.Contact
                    > VfxRegistry.TelegraphEdgeOffset);
            Check("heal splits ring ground / motes actor",
                VfxRegistry.Get("VFX-HEAL-01").Band == VfxBand.Ground
                && VfxRegistry.Get("VFX-HEAL-01").SplitRow == 1
                && VfxRegistry.Get("VFX-HEAL-01").SplitBand
                    == VfxBand.ActorVfx);
            Check("cleanse splits pool ground / edge actor",
                VfxRegistry.Get("VFX-CLEANSE-01").SplitRow == 1);

            // Reduced effects: peak never shown, ambient off, heal static,
            // telegraph fairness unchanged.
            foreach (VfxSpec s in VfxRegistry.All)
            {
                if (s.Loop || s.Sheet == null) continue;
                Check(s.Id + " reduced skips peak",
                    s.FrameAtTick(s.PeakTick, true) != s.PeakFrame);
            }
            Check("ambient suppressed when reduced",
                VfxRegistry.Get("VFX-AMB-01").ReducedSuppress
                && VfxRegistry.Get("VFX-AMB-01").ParticlesReduced == 0);
            Check("heal rotation stops when reduced",
                VfxRegistry.Get("VFX-HEAL-01").FrameAtTick(999, true) == 0);
            Check("telegraph reduced never skips lock/peak",
                !VfxRegistry.Get("VFX-TEL-01").ReducedSkipsPeak);
            Check("shadow unchanged when reduced",
                !VfxRegistry.Get("VFX-AMB-04").ReducedSkipsPeak);

            // Budgets.
            Check("worst-case particles <=300 normal",
                VfxRegistry.WorstCaseParticles(false) <= 300);
            Check("worst-case particles reduced < normal",
                VfxRegistry.WorstCaseParticles(true)
                    < VfxRegistry.WorstCaseParticles(false));
            return f;
        }
    }
}
