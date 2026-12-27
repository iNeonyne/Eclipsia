// Headless self-tests for EnvVfx256 placement/sheet rules
// (integrator ticket B). Pure C#, run by Tools/run_self_tests.sh.
using System.Collections.Generic;

namespace Eclipsia.Gameplay.Environment
{
    public static class EnvVfx256SelfTests
    {
        public static List<string> RunAll()
        {
            var failures = new List<string>();
            failures.AddRange(EnvVfx256.Validate());

            int shelf = 0, water = 0, foam = 0, ripple = 0;
            int ambient = 0, cleanse = 0;
            for (int i = 0; i < EnvVfx256.Placements.Length; i++)
            {
                EnvVfxPlacement p = EnvVfx256.Placements[i];
                switch (p.Kind)
                {
                    case EnvVfxKind.ShelfTile: shelf++; break;
                    case EnvVfxKind.WaterCell: water++; break;
                    case EnvVfxKind.Foam: foam++; break;
                    case EnvVfxKind.Ripple: ripple++; break;
                    case EnvVfxKind.Ambient: ambient++; break;
                    case EnvVfxKind.CleanseRing: cleanse++; break;
                }
                // Water frame files stay inside the authored loops.
                if (p.Kind == EnvVfxKind.WaterCell
                    || p.Kind == EnvVfxKind.Foam
                    || p.Kind == EnvVfxKind.Ripple)
                {
                    string f = EnvVfx256.WaterFrameFile(p, 3.7f);
                    if (!f.StartsWith(EnvVfx256.TilePrefix))
                        failures.Add(p.Id + " bad water frame " + f);
                }
            }
            // Ground overhaul (2026-12-27): shelf/water/foam/
            // ripple overlays retired; GroundField paints the
            // shelf marble and clean-water courses. Animated
            // water owed (no pack set).
            if (shelf != 0)
                failures.Add("shelf overlay returned: " + shelf);
            if (water != 0)
                failures.Add("water overlay returned: " + water);
            if (foam != 0 || ripple != 0)
                failures.Add("foam/ripple overlay returned");
            if (ambient != 7)
                failures.Add("ambient emitters " + ambient + " != 7");
            if (cleanse != 1)
                failures.Add("cleanse ring count " + cleanse);

            // Telegraph: same world diamond at every tier.
            string[] tiers = { "telegraph_light",
                "telegraph_standard", "telegraph_heavy" };
            for (int i = 0; i < tiers.Length; i++)
            {
                EnvVfxSheet s = EnvVfx256.SheetFor(tiers[i]);
                if (s == null || s.FrameW != 512 || s.FrameH != 256
                    || s.Frames != 6)
                    failures.Add(tiers[i] + " spec drifted");
            }
            // Boss sheets keep authored pivot (sweep origin).
            EnvVfxSheet sweep = EnvVfx256.SheetFor("boss_sweep");
            if (sweep == null || sweep.PivotX != 0.2f)
                failures.Add("boss sweep pivot drifted");
            return failures;
        }
    }
}
