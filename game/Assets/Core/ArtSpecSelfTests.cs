// Framework-free self-tests for the central 256-PPU art contract.
// Call RunAll() from an EditMode test or Tools/run_self_tests.sh;
// empty list = pass. These prove the migration arithmetic and the
// safety rule (legacy world size preserved, flip-without-canvas
// rejected); they do NOT prove any art is migrated or final.
using System;
using System.Collections.Generic;
using Eclipsia.Core.Terrain;

namespace Eclipsia.Core
{
    public static class ArtSpecSelfTests
    {
        public static List<string> RunAll()
        {
            var failures = new List<string>();
            TestCentralConstants(failures);
            TestLegacyWorldSizePreserved(failures);
            TestExactConversion(failures);
            TestSpecValidation(failures);
            TestGroundDiamondAllTiers(failures);
            TestCameraTexelReality(failures);
            return failures;
        }

        private static void Check(List<string> failures, string name, bool ok)
        {
            if (!ok) failures.Add(name);
        }

        private static bool Near(float a, float b, float eps)
        {
            return Math.Abs(a - b) <= eps;
        }

        private static void TestCentralConstants(List<string> failures)
        {
            Check(failures, "WorldPpu is 256", ArtSpec.WorldPpu == 256);
            Check(failures, "ground diamond 512x256 = 2x1 u",
                ArtSpec.GroundDiamondWidthPx == 512
                && ArtSpec.GroundDiamondHeightPx == 256
                && Near(ArtSpec.WorldUnits(512, 256), 2f, 1e-6f)
                && Near(ArtSpec.WorldUnits(256, 256), 1f, 1e-6f));
            Check(failures, "only 256 is new-production density",
                ArtSpec.IsNewProductionPpu(256)
                && !ArtSpec.IsNewProductionPpu(48)
                && !ArtSpec.IsNewProductionPpu(128));
            Check(failures, "known SourcePpu set is exactly 48/128/256",
                ArtSpec.IsKnownSourcePpu(48) && ArtSpec.IsKnownSourcePpu(128)
                && ArtSpec.IsKnownSourcePpu(256)
                && !ArtSpec.IsKnownSourcePpu(32)
                && !ArtSpec.IsKnownSourcePpu(64)
                && !ArtSpec.IsKnownSourcePpu(100)
                && !ArtSpec.IsKnownSourcePpu(0));
            // Existing code constants now derive from ArtSpec, same values.
            Check(failures, "ElyraMetrics legacy PPU unchanged (48)",
                Near(ElyraMetrics.PixelsPerUnit, 48f, 1e-6f));
            Check(failures, "camera legacy tiers unchanged (48/128)",
                PixelPerfectCameraMath.BasePpu == 48
                && PixelPerfectCameraMath.HdPpu == 128
                && PixelPerfectCameraMath.WorldPpu == 256);
            Check(failures, "Elyra declared 256 cell keeps body 1x1.5 u",
                Near(ArtSpec.WorldUnits(ArtSpec.ElyraBodyWidthPx, 256),
                     ElyraMetrics.BodyWidthUnits, 1e-6f)
                && Near(ArtSpec.WorldUnits(ArtSpec.ElyraBodyHeightPx, 256),
                        ElyraMetrics.BodyHeightUnits, 1e-6f)
                && Near(ArtSpec.ElyraCellHeightPx * ArtSpec.ElyraPivotY,
                        256f, 0.01f)); // 0.333 u foot offset preserved
        }

        private static void TestLegacyWorldSizePreserved(List<string> failures)
        {
            // Same world size at every tier: the migration invariant.
            Check(failures, "2 u at 48/128/256",
                Near(ArtSpec.WorldUnits(96, 48), 2f, 1e-6f)
                && Near(ArtSpec.WorldUnits(256, 128), 2f, 1e-6f)
                && Near(ArtSpec.WorldUnits(512, 256), 2f, 1e-6f));
            var legacy = new SpriteArtSpec(128, 256, 128, 0.5f, 0.5f);
            var migrated = new SpriteArtSpec(256, 512, 256, 0.5f, 0.5f);
            Check(failures, "legacy spec not migrated, 256 spec migrated",
                !legacy.IsMigrated && migrated.IsMigrated);
            Check(failures, "migration preserves world size + pivot offset",
                Near(legacy.WorldWidthUnits, migrated.WorldWidthUnits, 1e-6f)
                && Near(legacy.WorldHeightUnits, migrated.WorldHeightUnits, 1e-6f)
                && Near(legacy.PivotWorldX, migrated.PivotWorldX, 1e-6f)
                && Near(legacy.PivotWorldY, migrated.PivotWorldY, 1e-6f));
        }

        private static void TestExactConversion(List<string> failures)
        {
            int px;
            Check(failures, "128->256 exact x2",
                ArtSpec.TryExactPixelSize(256, 128, 256, out px) && px == 512);
            Check(failures, "48->256 body 48px exact (256)",
                ArtSpec.TryExactPixelSize(48, 48, 256, out px) && px == 256);
            // Elyra legacy cell height 128 @48 -> 682.67 @256: must
            // refuse, forcing the declared-canvas decision.
            Check(failures, "48->256 cell 128px refused (non-integer)",
                !ArtSpec.TryExactPixelSize(128, 48, 256, out px));
            Check(failures, "degenerate conversion refused",
                !ArtSpec.TryExactPixelSize(96, 0, 256, out px)
                && !ArtSpec.TryExactPixelSize(-1, 48, 256, out px));
        }

        private static void TestSpecValidation(List<string> failures)
        {
            Check(failures, "valid legacy spec passes",
                new SpriteArtSpec(48, 96, 48, 0.5f, 0.5f).Validate(2f, 1f) == null);
            Check(failures, "valid 256 spec passes",
                new SpriteArtSpec(256, 512, 256, 0.5f, 0.5f).Validate(2f, 1f) == null);
            // The classic port bug: PPU flipped, canvas not re-authored.
            Check(failures, "PPU flip without canvas rejected (shrink guard)",
                new SpriteArtSpec(256, 256, 128, 0.5f, 0.5f).Validate(2f, 1f) != null);
            Check(failures, "undeclared SourcePpu rejected",
                new SpriteArtSpec(100, 200, 100, 0.5f, 0.5f).Validate(2f, 1f) != null);
            Check(failures, "pivot outside canvas rejected",
                new SpriteArtSpec(256, 512, 256, 0.5f, 1.2f).Validate(2f, 1f) != null);
        }

        private static void TestGroundDiamondAllTiers(List<string> failures)
        {
            Check(failures, "IsoTileSpec 256 tier is 512x256",
                IsoTileSpec.Tier256Ppu == 256
                && IsoTileSpec.ValidateTilePixels(512, 256, 256) == null);
            Check(failures, "IsoTileSpec legacy tiers still pass",
                IsoTileSpec.ValidateTilePixels(96, 48, 48) == null
                && IsoTileSpec.ValidateTilePixels(256, 128, 128) == null);
            Check(failures, "IsoTileSpec 256 PPU with legacy canvas rejected",
                IsoTileSpec.ValidateTilePixels(256, 128, 256) != null);
            Check(failures, "IsoTileSpec reference 32 still rejected",
                IsoTileSpec.ValidateTilePixels(64, 32, 32) != null);
        }

        private static void TestCameraTexelReality(List<string> failures)
        {
            // Solved phone view ~96 screen px/u (POCO k=2 at 48 tier).
            PixelPerfectSolution poco = PixelPerfectCameraMath.Solve(1220);
            Check(failures, "256 texel sub-screen-pixel on phone (snapped normal)",
                poco.WorldTexelScreenPixels > 0f
                && poco.WorldTexelScreenPixels < 1f
                && !ArtSpec.HasIntegerTexels(poco.ScreenPixelsPerUnit, 256));
            Check(failures, "legacy 48 texel still integer at POCO solve",
                ArtSpec.HasIntegerTexels(poco.ScreenPixelsPerUnit, 48)
                && Near(poco.TexelScreenPixels, 2f, 1e-6f));
            Check(failures, "camera solve behaviour unchanged (ortho 6.354)",
                poco.IsIntegerScale && Near(poco.OrthoHalfHeight, 6.3542f, 0.001f));
        }
    }
}
