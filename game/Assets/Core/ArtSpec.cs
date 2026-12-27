using System;

namespace Eclipsia.Core
{
    /// <summary>
    /// Central art-density contract (256-PPU port, Docs/ART-256-PORT.md;
    /// authority: PIXEL_ART_PRODUCTION_BIBLE + PIXEL-ART-UNITY-PIPELINE).
    ///
    /// WorldPpu = 256 is the SOLE density for newly authored world-space
    /// production art. The standard 2x1 world-unit ground diamond is
    /// therefore 512x256 px. UI is screen-space and excluded.
    ///
    /// SAFETY RULE — why this file alone changes nothing on screen:
    /// existing 48/128 PPU assets are LEGACY migration inputs. A family
    /// flips to 256 only when its natively re-authored art lands, by
    /// changing that family's per-spec SourcePpu (see SpriteArtSpec)
    /// together with its texture, canvas px, Sprite.Create PPU, scale
    /// denominator, manifest, .meta and validator. Until then legacy
    /// stays wired at its own SourcePpu, so world size (px / PPU) is
    /// preserved exactly and nothing shrinks/grows. Never point a
    /// legacy texture at WorldPpu, and never blindly upscale legacy
    /// art and call it 256 (nearest x2 from 128 is scaffold only).
    ///
    /// Pure C# (no UnityEngine) so every conversion is headless-tested
    /// in ArtSpecSelfTests via Tools/run_self_tests.sh.
    /// </summary>
    public static class ArtSpec
    {
        /// <summary>New world-space production density. The only PPU a
        /// new production sprite may declare.</summary>
        public const int WorldPpu = 256;

        /// <summary>Legacy tiers: migration inputs only, never new art.
        /// Kept as named constants so un-migrated families keep their
        /// exact current world size until their re-author lands.</summary>
        public const int LegacyBasePpu = 48;   // characters/tiles/VFX
        public const int LegacyHdPpu = 128;    // declared HD props/tiles

        // Standard ground diamond: 2x1 world units at each density.
        public const int GroundDiamondWidthPx = 512;   // 2 u * 256
        public const int GroundDiamondHeightPx = 256;  // 1 u * 256

        // Elyra declared 256 canvas (ART-256-PORT batch 2): the legacy
        // 96x128 cell at 48 PPU has no exact 256 canvas (512x682.67),
        // so the cell is declared 512x768 with the body unchanged at
        // 1.0x1.5 u (256x384 px) and pivotY preserving the legacy
        // 0.333 u foot offset (256/768 = 0.333...). Canvas decision
        // only — no Elyra art is migrated by this constant.
        public const int ElyraCellWidthPx = 512;
        public const int ElyraCellHeightPx = 768;
        public const int ElyraBodyWidthPx = 256;   // 1.0 u
        public const int ElyraBodyHeightPx = 384;  // 1.5 u
        public const float ElyraPivotY = 256f / 768f;

        /// <summary>True for a density a sprite spec may declare at
        /// all: the 256 production tier or a tracked legacy tier.
        /// Anything else (32, 64, 100-default meta, ...) is drift and
        /// must fail validation loudly.</summary>
        public static bool IsKnownSourcePpu(int ppu)
        {
            return ppu == WorldPpu || ppu == LegacyBasePpu
                || ppu == LegacyHdPpu;
        }

        /// <summary>True only for the density new production art must
        /// use. Legacy tiers return false even though they are known.</summary>
        public static bool IsNewProductionPpu(int ppu)
        {
            return ppu == WorldPpu;
        }

        /// <summary>World units covered by px authored at sourcePpu.
        /// This is the invariant every migration preserves.</summary>
        public static float WorldUnits(int px, int sourcePpu)
        {
            if (sourcePpu <= 0) return 0f;
            return px / (float)sourcePpu;
        }

        /// <summary>Exact pixel size at targetPpu for the same world
        /// size as px at sourcePpu. Returns false when the conversion
        /// is not a whole number of pixels (e.g. most 48->256 sizes,
        /// x16/3): the caller must then declare a chosen canvas and
        /// pivot (as Elyra's 512x768 does), never round silently.</summary>
        public static bool TryExactPixelSize(int px, int sourcePpu,
                                             int targetPpu, out int targetPx)
        {
            targetPx = 0;
            if (px < 0 || sourcePpu <= 0 || targetPpu <= 0) return false;
            long numerator = (long)px * targetPpu;
            if (numerator % sourcePpu != 0) return false;
            long result = numerator / sourcePpu;
            if (result > int.MaxValue) return false;
            targetPx = (int)result;
            return true;
        }

        /// <summary>Screen pixels one source texel occupies at a given
        /// camera density. At the solved phone view (~96 screen px/u)
        /// a 256 texel is ~0.375 screen px: integer texels are
        /// impossible at 256 on phones, so the camera's snapped
        /// fallback is the normal 256 mode (recorded decision,
        /// ART-256-PORT). Clusters must be authored >=3-4 px.</summary>
        public static float TexelScreenPixels(float screenPixelsPerUnit,
                                              int sourcePpu)
        {
            if (sourcePpu <= 0 || screenPixelsPerUnit <= 0f) return 0f;
            return screenPixelsPerUnit / sourcePpu;
        }

        /// <summary>True when one texel maps to a whole number of
        /// screen pixels (>=1) at this camera density.</summary>
        public static bool HasIntegerTexels(float screenPixelsPerUnit,
                                            int sourcePpu)
        {
            float texel = TexelScreenPixels(screenPixelsPerUnit, sourcePpu);
            if (texel < 1f) return false;
            return Math.Abs(texel - (float)Math.Round(texel)) < 1e-4f;
        }
    }

    /// <summary>
    /// Per-family/per-sprite declared art spec. SourcePpu is the
    /// density the CURRENT wired texture was authored at: legacy
    /// families declare 48/128 and keep rendering at exactly their
    /// current world size; a family flips SourcePpu to
    /// ArtSpec.WorldPpu only in the same change that lands its
    /// natively re-authored 256 texture + canvas + meta + validator.
    /// Loaders must create sprites at SourcePpu, never blindly at
    /// WorldPpu.
    /// </summary>
    public struct SpriteArtSpec
    {
        public int SourcePpu;
        public int WidthPx;
        public int HeightPx;
        public float PivotX; // 0..1, foot/sort anchor
        public float PivotY; // 0..1 from bottom (Unity sprite pivot)

        public SpriteArtSpec(int sourcePpu, int widthPx, int heightPx,
                             float pivotX, float pivotY)
        {
            SourcePpu = sourcePpu;
            WidthPx = widthPx;
            HeightPx = heightPx;
            PivotX = pivotX;
            PivotY = pivotY;
        }

        /// <summary>True once this family has actually migrated to
        /// native 256 art. False = legacy still wired (expected for
        /// every family until its port batch lands).</summary>
        public bool IsMigrated { get { return SourcePpu == ArtSpec.WorldPpu; } }

        public float WorldWidthUnits
        {
            get { return ArtSpec.WorldUnits(WidthPx, SourcePpu); }
        }

        public float WorldHeightUnits
        {
            get { return ArtSpec.WorldUnits(HeightPx, SourcePpu); }
        }

        /// <summary>World-space offset of the pivot from the sprite's
        /// bottom-left corner; migrations must preserve this (foot
        /// position), not just total size.</summary>
        public float PivotWorldX { get { return WorldWidthUnits * PivotX; } }
        public float PivotWorldY { get { return WorldHeightUnits * PivotY; } }

        /// <summary>Validate this spec against the world size the
        /// gameplay/level data expects. Null = pass; otherwise the
        /// exact defect. Catches the classic port bug — flipping PPU
        /// without the canvas (sprite silently shrinks x2/x5.33) —
        /// before it reaches a scene.</summary>
        public string Validate(float expectedWorldWidthUnits,
                               float expectedWorldHeightUnits)
        {
            if (!ArtSpec.IsKnownSourcePpu(SourcePpu))
                return "undeclared SourcePpu " + SourcePpu
                     + " (known: 256 production, 48/128 legacy)";
            if (WidthPx <= 0 || HeightPx <= 0)
                return "non-positive canvas " + WidthPx + "x" + HeightPx;
            if (PivotX < 0f || PivotX > 1f || PivotY < 0f || PivotY > 1f)
                return "pivot outside 0..1: (" + PivotX + "," + PivotY + ")";
            const float eps = 1e-4f;
            if (Math.Abs(WorldWidthUnits - expectedWorldWidthUnits) > eps
                || Math.Abs(WorldHeightUnits - expectedWorldHeightUnits) > eps)
                return "world size " + WorldWidthUnits + "x" + WorldHeightUnits
                     + " u at SourcePpu " + SourcePpu + " (" + WidthPx + "x"
                     + HeightPx + " px), expected " + expectedWorldWidthUnits
                     + "x" + expectedWorldHeightUnits + " u";
            return null;
        }
    }
}
