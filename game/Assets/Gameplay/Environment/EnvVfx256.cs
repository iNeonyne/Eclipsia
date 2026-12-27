// Ch1 env/VFX 256 integration data (integrator ticket B,
// 2026-12-26): placement + sheet specs for the 122 candidates in
// your_files/ch1-env-vfx-256 (109 copies in
// Resources/Production/{Tiles,VFX,Environment}/*Env256*,
// renamed to the naming standard on integration). Pure C# (no UnityEngine) so the
// placement rules are headless-testable; EnvVfx256View renders.
// Candidate only - independent QC decides final. Gate 1A not
// passed. No collision/level-graph/story change: every placement
// overlays an authored footprint/rect and registers no blocker.
//
// What is wired here, and why only this:
//  * Aldenmere marble shelf (band 1, rect 4,52.6,24x10.4 from
//    Docs/CH1-LEVEL-PLACEMENT-256.md): terrace-top zone tiles read
//    grass-checkerboard in the wall capture. Marble a/b +
//    cracked-marble west flank + marble<->cracked transitions now
//    cover the shelf top (merged mesh in the view, sorting above
//    terrace tiles, below the CityWorld256 plaza strip/props).
//  * Animated clean water where CityWorld256 did not already
//    place it: Millow millrace + west stream + south outflow,
//    Briar marsh south of the reeds edge, and the three wilds
//    ponds. These authored "pool" footprints otherwise render
//    the corruption-pool sprite (WestMapLevel header follow-up);
//    clean water must never read purple. Briar stream proper is
//    skipped: CityWorld256 already placed stream/water there.
//  * No gate banners here: the authored Briarford gate banner
//    pair (banner_briar_gate_a/b) owns that read. An earlier
//    EnvVfx duplicate pair over the gate was removed in the fix
//    round; with no Banner placement the view's HD-banner
//    suppression stays dormant and the authored pair draws.
//  * Restrained ambient loops at authored anchors: chimney smoke
//    over Alba house, lanterns at the authored gate banner pair,
//    laundry + sign at Briarford market/signpost, grass sway on the
//    market-green margin. One emitter each - no scatter.
//  * Sanctuary cleanse ring loop at the banner-road shrine POI
//    (38.15,-6.2) and the 256 telegraph sheets (light/standard/
//    heavy by true radius) for enemy telegraphs. Dawnbrand /
//    dual-blade / boss / hit-spark / dash / heal sheets are
//    registered in Sheets for the combat integrator: swapping
//    those flipbooks changes combat timing reads and is not done
//    blind here. Night/interior variants are registered too but
//    not swapped: CandidateIntegrationView/CityWorld256View own
//    the night stage, and a second night owner would fight them.
using System;
using System.Collections.Generic;
using Eclipsia.Core;
using Eclipsia.Data;

namespace Eclipsia.Gameplay.Environment
{
    public enum EnvVfxKind
    {
        ShelfTile, WaterCell, WaterUnderlay, Foam, Ripple,
        Banner, Ambient,
        CleanseRing,
    }

    public sealed class EnvVfxPlacement
    {
        public string Id;
        public EnvVfxKind Kind;
        /// <summary>Resources path without extension.</summary>
        public string Sprite;
        /// <summary>Ground centre (foot for upright sprites).</summary>
        public float X, Y;
        public float Band;
        public float Scale = 1f;
        /// <summary>Sorting offset vs the kind's base rule.</summary>
        public int Layer;
        /// <summary>Animation phase seed (stable per placement).</summary>
        public int Phase;
        /// <summary>Sheet key when Sprite is a flipbook sheet.</summary>
        public string Sheet;
    }

    public sealed class EnvVfxSheet
    {
        public string Key;
        public string File;      // Resources/Production/<File>
        public int Frames;
        public int FrameW, FrameH; // authored px at 256 PPU
        public float PivotX, PivotY;
        public float Fps;
    }

    public static class EnvVfx256
    {
        public const string TilePrefix =
            "Production/Tiles/TIL_Env256";
        public const string VfxPrefix =
            "Production/VFX/VFX_Env256";
        public const string EnvPrefix =
            "Production/Environment/ENV_Env256";
        public const float Ppu = 256f;

        // Aldenmere shelf (authored terrace rect, band 1).
        public const float ShelfX = 4f, ShelfY = 52.6f;
        public const float ShelfW = 24f, ShelfH = 10.4f;
        public const int ShelfSorting = -885; // terrace tiles -889

        public static readonly EnvVfxSheet[] Sheets =
        {
            S("telegraph_light", "TelegraphLight_Sheet",
                6, 512, 256, 0.5f, 0.5f, 12f),
            S("telegraph_standard", "TelegraphStandard_Sheet",
                6, 512, 256, 0.5f, 0.5f, 12f),
            S("telegraph_heavy", "TelegraphHeavy_Sheet",
                6, 512, 256, 0.5f, 0.5f, 12f),
            S("dawnbrand_arc", "DawnbrandArc_Sheet",
                8, 384, 384, 0.5f, 0.5f, 16f),
            S("dual_blade_ribbon", "DualBladeRibbon_Sheet",
                8, 384, 384, 0.5f, 0.5f, 18f),
            S("heal_ring", "HealRing_Sheet",
                8, 512, 256, 0.5f, 0.5f, 12f),
            S("boss_sweep", "BossSweep_Sheet",
                8, 768, 384, 0.2f, 0.5f, 14f),
            S("boss_slam", "BossSlam_Sheet",
                8, 768, 384, 0.5f, 0.5f, 14f),
            S("sanctuary_cleanse", "SanctuaryCleanse_Sheet",
                8, 512, 256, 0.5f, 0.5f, 12f),
            S("hit_spark", "HitSpark_Sheet",
                6, 256, 256, 0.43f, 0.5f, 20f),
            S("dash_trail", "DashTrail_Sheet",
                6, 384, 192, 0.86f, 0.5f, 18f),
            S("ambient_smoke", "AmbientSmoke_Sheet",
                8, 256, 384, 0.5f, 0f, 8f),
            S("ambient_lantern", "AmbientLantern_Sheet",
                6, 256, 512, 0.5f, 0f, 8f),
            S("ambient_laundry", "AmbientLaundry_Sheet",
                6, 512, 256, 0.5f, 1f, 6f),
            S("ambient_sign", "AmbientSignSwing_Sheet",
                6, 256, 384, 0.5f, 0f, 6f),
            S("ambient_grass", "AmbientGrassSway_Sheet",
                6, 256, 256, 0.5f, 0f, 6f),
        };

        private static EnvVfxSheet S(string key, string file,
            int frames, int fw, int fh, float px, float py, float fps)
        {
            return new EnvVfxSheet
            {
                Key = key, File = VfxPrefix + file, Frames = frames,
                FrameW = fw, FrameH = fh, PivotX = px, PivotY = py,
                Fps = fps,
            };
        }

        public static EnvVfxSheet SheetFor(string key)
        {
            for (int i = 0; i < Sheets.Length; i++)
                if (Sheets[i].Key == key) return Sheets[i];
            return null;
        }

        /// <summary>Telegraph tier by true radius (drawn == true:
        /// every tier frame is the same 2x1u diamond, only the
        /// dither density/ticks differ, so tier never changes the
        /// footprint read).</summary>
        public static string TelegraphSheetForRadius(float radius)
        {
            if (radius >= 2.2f) return "telegraph_heavy";
            if (radius <= 1.4f) return "telegraph_light";
            return "telegraph_standard";
        }

        /// <summary>Flipbook frame for windup progress: full-size
        /// shape from frame 0, inner ring shrinks to impact.</summary>
        public static int TelegraphFrame(float progress)
        {
            int f = (int)Math.Floor(progress * 6f);
            return f < 0 ? 0 : (f > 5 ? 5 : f);
        }

        // Authored clean-water pool footprints not already dressed
        // by CityWorld256 (WestMapLevel Prop rects, min corner):
        // id, x, y, w, h, stream(1)/open water(0).
        private static readonly object[][] WaterRects =
        {
            new object[] { "pool_millow_stream_north",
                -52.8f, -16f, 1.8f, 7f, 1 },
            new object[] { "pool_millrace_a",
                -52.8f, -28f, 1.8f, 12f, 1 },
            new object[] { "pool_millrace_b",
                -52.8f, -44f, 1.8f, 12f, 1 },
            new object[] { "pool_millow_stream_south",
                -52.5f, -63f, 2.2f, 19f, 0 },
            // Briar marsh south of the CityWorld256 reeds edge
            // (reeds at y -50.5/-51.5); full rect y -63..-48.5.
            new object[] { "pool_briar_marsh_south",
                49f, -63f, 3.2f, 11f, 0 },
            new object[] { "pool_wilds_a", -18f, 34f, 2.6f, 1.8f, 0 },
            new object[] { "pool_wilds_b", 54f, -43f, 2.4f, 1.6f, 0 },
            new object[] { "pool_wilds_c", -28f, -50f, 3f, 2f, 0 },
            // Briar stream: underlay only (flag 2). CityWorld256
            // placed the animated stream/water, but the authored
            // pool footprint diamond still shows purple between
            // its sprites; a base-water underlay fills it without
            // doubling the animated layer.
            new object[] { "pool_briar_stream_north",
                50f, -15f, 1.8f, 6.5f, 2 },
            new object[] { "pool_briar_stream_a",
                49.8f, -28f, 1.8f, 13f, 2 },
            new object[] { "pool_briar_stream_b",
                49.8f, -48.5f, 1.8f, 13.5f, 2 },
            new object[] { "pool_briar_marsh_north",
                49f, -52f, 3.2f, 3.5f, 2 },
        };

        public static readonly EnvVfxPlacement[] Placements = Build();

        private static int Hash(int x, int y, int salt)
        {
            unchecked
            {
                uint h = (uint)(x * 374761393 + y * 668265263
                    + salt * 2246822519u);
                h = (h ^ (h >> 13)) * 1274126177u;
                return (int)((h ^ (h >> 16)) & 0x7fffffff);
            }
        }

        private static EnvVfxPlacement[] Build()
        {
            var list = new List<EnvVfxPlacement>();

            // Ground overhaul (2026-12-27): ShelfTile marble
            // cover and WaterUnderlay/WaterCell/Foam/Ripple
            // placements retired. The GroundField material
            // field now paints the Aldenmere shelf top and
            // every clean-water course (bank transitions +
            // foam decals) in the pack palette; the Env256
            // overlays double-painted brighter teal/marble
            // rectangles over it (Briarford after capture).
            // Animated water is owed: the pack has no animated
            // water/foam set. Ambient/cleanse placements below
            // are unchanged. Validate asserts zero retired
            // kinds so the overlays cannot silently return.

            // No gate banner placements: authored banner_briar_gate
            // pair owns the gate (see header). Validate asserts 0.

            // --- Ambient loops at authored anchors (one each) ---
            // Smoke over Alba house (CityWorld256 cw_house_d_alba
            // centre 47.5,-25.95; chimney toward the back roof).
            list.Add(Ambient("env256_smoke_alba", "ambient_smoke",
                47.9f, -24.9f, 0.8f, 4));
            // Lanterns flanking the authored gate banner pair.
            list.Add(Ambient("env256_lantern_gate_a",
                "ambient_lantern", 40.3f, -20.6f, 0.55f, 3));
            list.Add(Ambient("env256_lantern_gate_b",
                "ambient_lantern", 43.8f, -20.6f, 0.55f, 3));
            // Laundry over the market-green south margin, sign at
            // the authored Briarford signpost (39.35,-23.85).
            list.Add(Ambient("env256_laundry_market",
                "ambient_laundry", 42f, -33.2f, 0.8f, 3));
            list.Add(Ambient("env256_sign_briarford",
                "ambient_sign", 39.35f, -23.6f, 0.7f, 3));
            // Grass sway patches on the green margin (not combat
            // ground, not the cobble plaza cells).
            list.Add(Ambient("env256_grass_green_a",
                "ambient_grass", 38.5f, -31.5f, 0.9f, 1));
            list.Add(Ambient("env256_grass_green_b",
                "ambient_grass", 45.5f, -29.5f, 0.9f, 1));

            // --- Sanctuary cleanse ring (banner-road shrine) ---
            list.Add(new EnvVfxPlacement
            {
                Id = "env256_cleanse_banner_road",
                Kind = EnvVfxKind.CleanseRing,
                Sprite = VfxPrefix + "SanctuaryCleanse_Sheet",
                Sheet = "sanctuary_cleanse",
                X = 38.15f, Y = -6.2f, Scale = 1.4f, Layer = 1,
            });

            return list.ToArray();
        }

        private static EnvVfxPlacement Ambient(string id,
            string sheet, float x, float y, float scale, int layer)
        {
            return new EnvVfxPlacement
            {
                Id = id, Kind = EnvVfxKind.Ambient, Sheet = sheet,
                Sprite = SheetFor(sheet).File,
                X = x, Y = y, Scale = scale, Layer = layer,
                Phase = Hash((int)(x * 10), (int)(y * 10), 29),
            };
        }

        /// <summary>Frame file for an animated water/foam/ripple
        /// cell at time t (loop lengths from the manifest:
        /// water_clean 8f@8fps, stream 6f@8, foam 4f@6,
        /// ripple 4f@8). Phase from the placement hash so
        /// neighbours never pulse in lockstep.</summary>
        public static string WaterFrameFile(EnvVfxPlacement p,
            float timeSec)
        {
            int frames, fps;
            string stem;
            switch (p.Sheet)
            {
                case "stream":
                    frames = 6; fps = 8;
                    stem = "StreamSegment_F0"; break;
                case "foam":
                    frames = 4; fps = 6;
                    stem = "BankFoamOverlay_F0"; break;
                case "ripple":
                    frames = 4; fps = 8;
                    stem = "Ripple_F0"; break;
                default:
                    frames = 8; fps = 8;
                    stem = "WaterClean_F0"; break;
            }
            int f = (int)Math.Floor(timeSec * fps) + p.Phase;
            f %= frames; if (f < 0) f += frames;
            return TilePrefix + stem + (f + 1);
        }

        /// <summary>Self-test cross-check: every WaterRect must
        /// match an authored WestMapLevel pool rect exactly (same
        /// id, same min-corner rect). One documented exception:
        /// pool_briar_marsh is split into _south (animated) and
        /// _north (underlay-only, CityWorld256 reeds edge) rects;
        /// each split must sit inside the authored rect at full
        /// width and together they must tile it exactly. Authored
        /// pools with no WaterRect (corruption/clearing/crater)
        /// are intentionally not clean-water dressed.</summary>
        public static List<string> ValidateWaterRects(LevelDef level)
        {
            var errors = new List<string>();
            const float eps = 0.001f;
            // base pool id -> [minY covered, maxY covered]
            var splitCover = new Dictionary<string, float[]>();
            for (int r = 0; r < WaterRects.Length; r++)
            {
                string id = (string)WaterRects[r][0];
                float x = (float)WaterRects[r][1];
                float y = (float)WaterRects[r][2];
                float w = (float)WaterRects[r][3];
                float hh = (float)WaterRects[r][4];
                PropDef authored = FindProp(level, id);
                if (authored != null)
                {
                    Rect2 a = authored.Footprint;
                    if (authored.Kind != "pool"
                        || Math.Abs(a.X - x) > eps
                        || Math.Abs(a.Y - y) > eps
                        || Math.Abs(a.W - w) > eps
                        || Math.Abs(a.H - hh) > eps)
                        errors.Add(id + " WaterRect " + x + "," + y
                            + " " + w + "x" + hh
                            + " != authored pool rect " + a.X + ","
                            + a.Y + " " + a.W + "x" + a.H);
                    continue;
                }
                string baseId = null;
                if (id.EndsWith("_south") || id.EndsWith("_north"))
                    baseId = id.Substring(0, id.Length - 6);
                PropDef basePool = baseId == null
                    ? null : FindProp(level, baseId);
                if (basePool == null || basePool.Kind != "pool")
                {
                    errors.Add(id
                        + " WaterRect has no authored pool rect");
                    continue;
                }
                Rect2 b = basePool.Footprint;
                if (Math.Abs(b.X - x) > eps
                    || Math.Abs(b.W - w) > eps
                    || y < b.Y - eps || y + hh > b.MaxY + eps)
                    errors.Add(id + " split WaterRect " + x + "," + y
                        + " " + w + "x" + hh
                        + " not inside authored " + baseId + " rect "
                        + b.X + "," + b.Y + " " + b.W + "x" + b.H);
                float[] cover;
                if (!splitCover.TryGetValue(baseId, out cover))
                    splitCover[baseId] = cover =
                        new[] { y, y + hh };
                cover[0] = Math.Min(cover[0], y);
                cover[1] = Math.Max(cover[1], y + hh);
            }
            foreach (KeyValuePair<string, float[]> kv in splitCover)
            {
                Rect2 b = FindProp(level, kv.Key).Footprint;
                if (Math.Abs(kv.Value[0] - b.Y) > eps
                    || Math.Abs(kv.Value[1] - b.MaxY) > eps)
                    errors.Add(kv.Key + " split WaterRects cover y "
                        + kv.Value[0] + ".." + kv.Value[1]
                        + " != authored " + b.Y + ".." + b.MaxY);
            }
            return errors;
        }

        private static PropDef FindProp(LevelDef level, string id)
        {
            for (int i = 0; i < level.Props.Count; i++)
                if (level.Props[i].Id == id) return level.Props[i];
            return null;
        }

        public static List<string> Validate()
        {
            var errors = new List<string>();
            var ids = new HashSet<string>();
            int shelf = 0, water = 0, banners = 0;
            for (int i = 0; i < Placements.Length; i++)
            {
                EnvVfxPlacement p = Placements[i];
                if (!ids.Add(p.Id))
                    errors.Add("duplicate placement id " + p.Id);
                if (p.Sprite == null
                    || !p.Sprite.Contains("Env256"))
                    errors.Add(p.Id + " sprite outside env256 set");
                if (p.Kind == EnvVfxKind.ShelfTile)
                {
                    shelf++;
                    if (p.Band != 1f
                        || p.X < ShelfX || p.X > ShelfX + ShelfW
                        || p.Y < ShelfY || p.Y > ShelfY + ShelfH)
                        errors.Add(p.Id + " shelf tile off shelf");
                    if (p.Sprite.Contains("Grass"))
                        errors.Add(p.Id
                            + " grass on marble shelf (checkerboard)");
                }
                if (p.Kind == EnvVfxKind.WaterCell)
                {
                    water++;
                    if (p.Sprite.Contains("Corrupt"))
                        errors.Add(p.Id + " corruption in clean water");
                    // Briar stream animated layer is
                    // CityWorld256-owned (underlay is ours).
                    if (p.X > 49f && p.X < 53f && p.Y > -52f)
                        errors.Add(p.Id
                            + " doubles CityWorld256 Briar stream");
                }
                if (p.Kind == EnvVfxKind.Banner)
                    banners++;
                if (p.Sheet != null
                    && p.Kind != EnvVfxKind.WaterCell
                    && p.Kind != EnvVfxKind.Foam
                    && p.Kind != EnvVfxKind.Ripple
                    && SheetFor(p.Sheet) == null)
                    errors.Add(p.Id + " unknown sheet " + p.Sheet);
            }
            if (shelf != 0)
                errors.Add("shelf overlay retired by ground"
                    + " overhaul, found " + shelf);
            if (water != 0)
                errors.Add("water overlay retired by ground"
                    + " overhaul, found " + water);
            if (banners != 0)
                errors.Add("EnvVfx banner placements " + banners
                    + ": authored gate banners own the gate,"
                    + " no duplicate pair");
            // Cross-check every WaterRect against the authored
            // West pool rects so a moved pool can never silently
            // strand its clean-water overlay again (fix round:
            // pool_wilds_b/c had drifted from WestMapLevel).
            errors.AddRange(
                ValidateWaterRects(WestMapLevel.Build()));
            for (int i = 0; i < Sheets.Length; i++)
            {
                EnvVfxSheet s = Sheets[i];
                if (s.Frames <= 0 || s.FrameW <= 0 || s.Fps <= 0f)
                    errors.Add("sheet " + s.Key + " bad spec");
                if (s.PivotX < 0f || s.PivotX > 1f
                    || s.PivotY < 0f || s.PivotY > 1f)
                    errors.Add("sheet " + s.Key + " pivot outside");
            }
            if (TelegraphSheetForRadius(1f) != "telegraph_light"
                || TelegraphSheetForRadius(1.8f)
                    != "telegraph_standard"
                || TelegraphSheetForRadius(3f) != "telegraph_heavy")
                errors.Add("telegraph tier mapping broken");
            if (TelegraphFrame(0f) != 0
                || TelegraphFrame(0.99f) != 5
                || TelegraphFrame(2f) != 5)
                errors.Add("telegraph frame mapping broken");
            return errors;
        }
    }
}
