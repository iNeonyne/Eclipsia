using System.Collections.Generic;
using Eclipsia.Data;
using UnityEngine;
using UnityEngine.U2D;

namespace Eclipsia.Gameplay
{
    /// <summary>
    /// PRODUCTION prop loader (HD shrine + ancient tree, env/UI/VFX).
    /// Resources pattern; missing art = LogError + null (caller shows
    /// loud magenta), never a placeholder/substitute fallback.
    /// Sanctuary shrine HD (2026-12-26, Neonyne: detailed pixel
    /// look; v3 192x256 set retained as replaced set): 354x512
    /// concept-first HD sprite at PPU 128, foot pivot (0.5, 0.02),
    /// height above pivot ~497px = 3.88u (ShrineScale maps it to
    /// each prop's authored HeightUnits; main shrine 4.0u).
    /// Source of truth: Assets/Presentation/Production/
    /// SanctuaryShrine/sanctuary_shrine_hd.png; the Resources copy
    /// must stay byte-identical. Returns null if missing.
    /// State variants: Resources/Production/
    /// sanctuary_shrine_hd_{idle,resonance,secured}.png (same
    /// canvas/pivot/PPU as canonical, final-candidates); absent
    /// variant = canonical HD sprite. Never the replaced v3
    /// frames. Candle flicker is a scale/alpha pulse in
    /// ShrineStateView, not per-frame files.
    /// Footprint/collision unchanged (2.4x1.6u, SPEC E-04).
    /// </summary>
    public static class ProductionArt
    {
        public const float ShrineHeightAbovePivotUnits = 497f / 128f;

        private static Sprite _shrine;
        private static bool _shrineTried;

        public static Sprite SanctuaryShrine()
        {
            if (_shrineTried) return _shrine;
            _shrineTried = true;
            var tex = Resources.Load<Texture2D>(
                "Production/sanctuary_shrine_hd");
            if (tex == null)
            {
                Debug.LogError("[CANDIDATE] shrine HD MISSING - no placeholder fallback (Neonyne final-only scope)");
                return null;
            }
            tex.filterMode = FilterMode.Point;
            _shrine = Sprite.Create(tex,
                new Rect(0, 0, tex.width, tex.height),
                new Vector2(0.5f, 0.02f), 128f);
            return _shrine;
        }

        private static readonly Dictionary<string, Sprite> _shrineStates =
            new Dictionary<string, Sprite>();

        /// <summary>State variant: state in {idle,resonance,secured}
        /// (unknown = idle), frame 1..3 is the flicker phase only
        /// (ShrineStateView pulses scale/alpha; no per-frame files).
        /// Loads Production/sanctuary_shrine_hd_{state} if present,
        /// else the canonical HD sprite; the replaced v3 frames are
        /// never swapped back in during play. Variants must share the
        /// canonical canvas, foot pivot (0.5, 0.02) and PPU 128.</summary>
        public static Sprite SanctuaryShrine(string state, int frame)
        {
            if (state != "idle" && state != "resonance"
                && state != "secured") state = "idle";
            Sprite cached;
            if (_shrineStates.TryGetValue(state, out cached))
                return cached;
            Sprite sprite = null;
            var tex = Resources.Load<Texture2D>(
                "Production/sanctuary_shrine_hd_" + state);
            if (tex != null)
            {
                tex.filterMode = FilterMode.Point;
                sprite = Sprite.Create(tex,
                    new Rect(0, 0, tex.width, tex.height),
                    new Vector2(0.5f, 0.02f), 128f);
            }
            else
            {
                Debug.LogError("[CANDIDATE] shrine state variant MISSING: "
                    + state + " - canonical HD shown, no placeholder");
                sprite = SanctuaryShrine();
            }
            _shrineStates[state] = sprite;
            return sprite;
        }

        /// <summary>Uniform scale so the shrine's authored height
        /// matches the prop's HeightUnits (main/banner shrines:
        /// 4.0/3.88 = 1.03; smaller shrines scale down).
        /// Footprint/collision are authored data, unchanged.</summary>
        public static Vector3 ShrineScale(float heightUnits)
        {
            float s = heightUnits / ShrineHeightAbovePivotUnits;
            return new Vector3(s, s, 1f);
        }

        // ---- Ancient tree HD (2026-12-26, Neonyne: "Put the tree
        // too"; detailed pixel look, concept-first extraction) ----
        // 430x512 at PPU 128, foot pivot (0.5, 0.02), content top
        // ~506px from bottom => height above pivot ~496px = 3.88u
        // (TreeScale maps it to each prop's authored HeightUnits;
        // living trees are authored 3.0u => scale ~0.77, canopy
        // ~2.6u wide, matching the replaced prop_tree read).
        // Source of truth: Assets/Presentation/Production/
        // Environment/ancient_tree_hd.png; the Resources copy must
        // stay byte-identical. Living trees only: prop_tree_dead
        // (graves/corruption) keeps its own sprite. The replaced
        // 128x192 prop_tree set is retained as replaced set.
        // Footprint/collision unchanged (0.8x0.8u authored).
        public const float TreeHeightAbovePivotUnits = 498f / 128f;

        private static Sprite _tree;
        private static bool _treeTried;

        public static Sprite AncientTree()
        {
            if (_treeTried) return _tree;
            _treeTried = true;
            var tex = Resources.Load<Texture2D>(
                "Production/ancient_tree_hd");
            if (tex == null)
            {
                Debug.LogError("[CANDIDATE] ancient tree HD MISSING - no placeholder fallback (Neonyne final-only scope)");
                return null;
            }
            tex.filterMode = FilterMode.Point;
            _tree = Sprite.Create(tex,
                new Rect(0, 0, tex.width, tex.height),
                new Vector2(0.5f, 0.02f), 128f);
            return _tree;
        }

        /// <summary>Uniform scale so the tree's authored height
        /// matches the prop's HeightUnits (3.0/3.88 = 0.77).
        /// Footprint/collision are authored data, unchanged.</summary>
        public static Vector3 TreeScale(float heightUnits)
        {
            float s = heightUnits / TreeHeightAbovePivotUnits;
            return new Vector3(s, s, 1f);
        }

        // ---- Ch1 HD PASS props (2026-12-26, independent QC
        // your_files/ch1-hd-team/QC-REPORT.md: 8/13 props PASS;
        // FAIL tiles/VFX/props NOT integrated here) ----
        // HD SCALE STANDARD (locked, supersedes PPU48 for HD props):
        // HD props import at PPU 128, point filter, no compression,
        // foot pivot (0.5, 0.02) exactly like shrine/tree above.
        // Elyra is 1.5u tall. Each prop declares ONE base world
        // height (content height above the foot pivot, QC scale
        // table); HdPropScale = declared / (heightAbovePivotPx /
        // 128). Per-instance authored HeightUnits override that
        // base for column/wall/fence/gate/grave/rubble/crystal via
        // HdPropScaleForAuthoredHeight (slice C, below).
        // Footprint/collision/sorting are authored data in
        // WestMapLevel/Gate1ALevel, shrunk centre-preserved to the
        // measured visual base (alpha content width at declared
        // height: house ~3.7u, wagon ~3.1u, stall ~2.7u, well
        // ~2.1u, bush ~1.1u wide at 1.15u tall) so Elyra no longer bumps
        // into air beside them. Elyra is 1.5u: bush 1.15u sits below
        // her, signpost 1.9u is a readable post, not a monument.
        //   key                          file                        px      heightAbovePivot  worldH  footprint/collision (authored)
        //   prop_wagon                   war_wagon_hd                488x512 496px=3.88u       3.2u    2.4x1.3 blocking/tall
        //   prop_white_crystal_cluster   white_crystal_cluster_hd    395x512 496px=3.88u       2.4u    0.8-1.2 sq landmark
        //   prop_white_crystal_secret    white_crystal_cluster_hd    (same file)               0.7u    0.4x0.4 secret glint
        //   prop_tree_dead               dead_tree_grave_hd          437x512 499px=3.90u       3.6u    0.8x0.8 (unchanged)
        //   prop_signpost                briarford_signpost_hd       214x448 435px=3.40u       1.9u    0.3x0.3 (unchanged)
        //   prop_stall_market            briarford_market_stall_hd   435x512 498px=3.89u       3.2u    2.2x1.2 blocking/tall, kind stall
        //   prop_bush                    briar_bush_hd               370x384 372px=2.91u       1.1u    0.9x0.6 blocking
        //   prop_well                    briarford_well_hd           377x512 498px=3.89u       2.8u    1.6x1.2 blocking/tall
        //   prop_house_briarford         briarford_house_hd          472x512 496px=3.88u       4.0u    3.0x1.7 blocking/tall
        // Reference heights already in game: shrine 4.0u main
        // (3.0-3.5 variants), living tree 3.0u authored.
        // Millow/Veywatch houses, single prop_grave, purple
        // corruption crystals and every FAIL asset keep their
        // existing sprites. Source of truth:
        // Assets/Presentation/Production/Environment/<file>.png;
        // Resources/Production copies must stay byte-identical.
        // Missing HD prop = loud error, no placeholder fallback.
        private sealed class HdPropSpec
        {
            public string File;
            public float HeightAbovePivotPx;
            public float WorldHeightUnits;
        }
        private static readonly Dictionary<string, HdPropSpec> HdProps =
            new Dictionary<string, HdPropSpec>
        {
            { "prop_wagon", new HdPropSpec { File = "war_wagon_hd",
                HeightAbovePivotPx = 496f, WorldHeightUnits = 3.2f } },
            { "prop_white_crystal_cluster", new HdPropSpec {
                File = "white_crystal_cluster_hd",
                HeightAbovePivotPx = 496f, WorldHeightUnits = 2.4f } },
            // Secret glint: same cluster file at its own declared
            // small height (one height per key, never per-instance
            // scaling); landmark clusters keep 2.4u above.
            { "prop_white_crystal_secret", new HdPropSpec {
                File = "white_crystal_cluster_hd",
                HeightAbovePivotPx = 496f, WorldHeightUnits = 0.7f } },
            { "prop_tree_dead", new HdPropSpec {
                File = "dead_tree_grave_hd",
                HeightAbovePivotPx = 499f, WorldHeightUnits = 3.6f } },
            { "prop_signpost", new HdPropSpec {
                File = "briarford_signpost_hd",
                HeightAbovePivotPx = 435f, WorldHeightUnits = 1.9f } },
            { "prop_stall_market", new HdPropSpec {
                File = "briarford_market_stall_hd",
                HeightAbovePivotPx = 498f, WorldHeightUnits = 3.2f } },
            { "prop_bush", new HdPropSpec { File = "briar_bush_hd",
                HeightAbovePivotPx = 266f, WorldHeightUnits = 1.15f } },
            { "prop_well", new HdPropSpec { File = "briarford_well_hd",
                HeightAbovePivotPx = 498f, WorldHeightUnits = 2.8f } },
            { "prop_house_briarford", new HdPropSpec {
                File = "briarford_house_hd",
                HeightAbovePivotPx = 496f, WorldHeightUnits = 4.0f } },
            // HD advance batch (QC-REPORT-V2 PASS candidates, integrated
            // 2026-12-26; candidate not final, verdict/device pending):
            // banner 502px/2.6u=193, column 502/3.0=167, gate 500/3.2=156
            // (coordinator scale-table height vs authored 2.6-3.0 gate
            // props; QC landmark suggestion was 4.0), rubble 312/1.4=223,
            // pool 376/1.9=198 ground decal (builder footprint-fits it).
            // All densities in 110-240 band, semi-alpha 0, palette
            // measured (banner/rubble bright-red muted to 0% >budget).
            { "prop_banner", new HdPropSpec { File = "navy_banner_hd",
                HeightAbovePivotPx = 502f, WorldHeightUnits = 2.6f } },
            { "prop_column", new HdPropSpec { File = "marble_column_hd",
                HeightAbovePivotPx = 502f, WorldHeightUnits = 3.0f } },
            { "prop_gate_marble", new HdPropSpec { File = "marble_gate_hd",
                HeightAbovePivotPx = 500f, WorldHeightUnits = 3.2f } },
            { "prop_rubble", new HdPropSpec {
                File = "battlefield_rubble_hd",
                HeightAbovePivotPx = 312f, WorldHeightUnits = 1.4f } },
            { "prop_corruption_pool", new HdPropSpec {
                File = "corruption_pool_hd",
                HeightAbovePivotPx = 376f, WorldHeightUnits = 1.9f } },
            // NO-PLACEHOLDERS pass (2026-12-26): remaining reachable
            // PPU48 rejected env replaced by HD candidates (candidate,
            // not final, verdict/device pending). Wall/fence _ne are
            // mirrored segments for NE-running runs.
            { "prop_grave", new HdPropSpec { File = "grave_hd",
                HeightAbovePivotPx = 223f, WorldHeightUnits = 1.15f } },
            { "prop_house_millow", new HdPropSpec {
                File = "millow_house_hd",
                HeightAbovePivotPx = 380f, WorldHeightUnits = 3.6f } },
            { "prop_house_veywatch", new HdPropSpec {
                File = "veywatch_house_hd",
                HeightAbovePivotPx = 458f, WorldHeightUnits = 4.3f } },
            { "prop_wall_marble", new HdPropSpec {
                File = "marble_wall_hd",
                HeightAbovePivotPx = 302f, WorldHeightUnits = 1.55f } },
            { "prop_wall_marble_ne", new HdPropSpec {
                File = "marble_wall_hd_ne",
                HeightAbovePivotPx = 302f, WorldHeightUnits = 1.55f } },
            { "prop_fence_wood", new HdPropSpec {
                File = "wood_fence_hd",
                HeightAbovePivotPx = 223f, WorldHeightUnits = 1.05f } },
            { "prop_fence_wood_ne", new HdPropSpec {
                File = "wood_fence_hd_ne",
                HeightAbovePivotPx = 223f, WorldHeightUnits = 1.05f } },
            // Modular-wall junction post, cropped from wood_fence_hd
            // centre post (same art family/palette).
            { "prop_fence_post", new HdPropSpec {
                File = "fence_post_hd",
                HeightAbovePivotPx = 171f, WorldHeightUnits = 1.05f } },
            // Wall/fence variation set (2026-12-26, Neonyne: walls
            // repeat too much): v2 clean, v3 mossy, v4 repaired/
            // broken, v5 weathered. Derived from the base segment
            // by Tools/make_wall_variants.py; candidate, not final.
            // Builder picks per segment, no adjacent repeats.
            { "prop_wall_marble_v2", new HdPropSpec {
                File = "Props/PROP_MarbleWallV2",
                HeightAbovePivotPx = 302f, WorldHeightUnits = 1.55f } },
            { "prop_wall_marble_ne_v2", new HdPropSpec {
                File = "Props/PROP_MarbleWallV2_NE",
                HeightAbovePivotPx = 302f, WorldHeightUnits = 1.55f } },
            { "prop_wall_marble_v3", new HdPropSpec {
                File = "Props/PROP_MarbleWallV3",
                HeightAbovePivotPx = 302f, WorldHeightUnits = 1.55f } },
            { "prop_wall_marble_ne_v3", new HdPropSpec {
                File = "Props/PROP_MarbleWallV3_NE",
                HeightAbovePivotPx = 302f, WorldHeightUnits = 1.55f } },
            { "prop_wall_marble_v4", new HdPropSpec {
                File = "Props/PROP_MarbleWallV4",
                HeightAbovePivotPx = 302f, WorldHeightUnits = 1.55f } },
            { "prop_wall_marble_ne_v4", new HdPropSpec {
                File = "Props/PROP_MarbleWallV4_NE",
                HeightAbovePivotPx = 302f, WorldHeightUnits = 1.55f } },
            { "prop_wall_marble_v5", new HdPropSpec {
                File = "Props/PROP_MarbleWallV5",
                HeightAbovePivotPx = 302f, WorldHeightUnits = 1.55f } },
            { "prop_wall_marble_ne_v5", new HdPropSpec {
                File = "Props/PROP_MarbleWallV5_NE",
                HeightAbovePivotPx = 302f, WorldHeightUnits = 1.55f } },
            { "prop_fence_wood_v2", new HdPropSpec {
                File = "Props/PROP_WoodFenceV2",
                HeightAbovePivotPx = 223f, WorldHeightUnits = 1.05f } },
            { "prop_fence_wood_ne_v2", new HdPropSpec {
                File = "Props/PROP_WoodFenceV2_NE",
                HeightAbovePivotPx = 223f, WorldHeightUnits = 1.05f } },
            { "prop_fence_wood_v3", new HdPropSpec {
                File = "Props/PROP_WoodFenceV3",
                HeightAbovePivotPx = 223f, WorldHeightUnits = 1.05f } },
            { "prop_fence_wood_ne_v3", new HdPropSpec {
                File = "Props/PROP_WoodFenceV3_NE",
                HeightAbovePivotPx = 223f, WorldHeightUnits = 1.05f } },
            { "prop_fence_wood_v4", new HdPropSpec {
                File = "Props/PROP_WoodFenceV4",
                HeightAbovePivotPx = 223f, WorldHeightUnits = 1.05f } },
            { "prop_fence_wood_ne_v4", new HdPropSpec {
                File = "Props/PROP_WoodFenceV4_NE",
                HeightAbovePivotPx = 223f, WorldHeightUnits = 1.05f } },
            { "prop_fence_wood_v5", new HdPropSpec {
                File = "Props/PROP_WoodFenceV5",
                HeightAbovePivotPx = 223f, WorldHeightUnits = 1.05f } },
            { "prop_fence_wood_ne_v5", new HdPropSpec {
                File = "Props/PROP_WoodFenceV5_NE",
                HeightAbovePivotPx = 223f, WorldHeightUnits = 1.05f } },
            { "prop_crystal_corruption", new HdPropSpec {
                File = "corruption_crystal_hd",
                HeightAbovePivotPx = 302f, WorldHeightUnits = 1.55f } },
            // Grass pass: HD tuft (256x256, foot pivot) for authored
            // tuft props; tile blades carry the field read meanwhile.
            { "prop_grass_tuft", new HdPropSpec {
                File = "grass_tuft_hd",
                HeightAbovePivotPx = 231f, WorldHeightUnits = 0.55f } },
            // HD wear variants (art-sweep candidates, measured alpha
            // bbox 2026-12-26): torn banner / broken column replace
            // the disabled PPU48 hash variants in the builder.
            { "prop_banner_torn", new HdPropSpec {
                File = "navy_banner_torn_hd",
                HeightAbovePivotPx = 460f, WorldHeightUnits = 2.6f } },
            { "prop_column_broken", new HdPropSpec {
                File = "marble_column_broken_hd",
                HeightAbovePivotPx = 382f, WorldHeightUnits = 2.2f } },
        };
        private static readonly Dictionary<string, Sprite> _hdProps =
            new Dictionary<string, Sprite>();

        public static bool IsHdPropKey(string key)
        {
            return key != null && HdProps.ContainsKey(key);
        }

        /// <summary>Declared world height (units above foot pivot)
        /// for an HD prop key, 0 if not an HD key.</summary>
        public static float HdPropWorldHeight(string key)
        {
            HdPropSpec s;
            return key != null && HdProps.TryGetValue(key, out s)
                ? s.WorldHeightUnits : 0f;
        }

        /// <summary>Uniform scale mapping the HD sprite's height
        /// above pivot to its declared world height (scale table
        /// above). Base scale only: per-instance authored heights
        /// go through HdPropScaleForAuthoredHeight below.</summary>
        public static Vector3 HdPropScale(string key)
        {
            HdPropSpec s;
            if (key == null || !HdProps.TryGetValue(key, out s))
                return Vector3.one;
            float scale = s.WorldHeightUnits
                / (s.HeightAbovePivotPx / 128f);
            return new Vector3(scale, scale, 1f);
        }

        // ---- Per-instance height authority (Ch1 env directive,
        // slice C, 2026-12-27) ----
        // Authored PropDef.HeightUnits is the scale authority for
        // column/wall/fence/gate/grave/rubble/crystal: before this,
        // one declared height per kind rendered every instance the
        // same (column 3.0u whether authored 2.6 or 8, marble wall
        // 1.55u whether 1.6/2.2/3.5, fence 1.05u whether 1.1 garden
        // or 1.8 palisade, grave 1.15 vs 0.8, rubble 1.4 vs 0.9,
        // corruption crystal 1.55 vs 2.6), so towers/spires read as
        // pillars. Rendered height = authored, clamped to a sane
        // per-family range (column cap 7.0: the 8.0 vista spire
        // stays the tallest landmark without dwarfing the shelf).
        // Broken column = authored x 2.2/3.0 (the declared broken/
        // intact ratio), capped, so a broken ordinary column reads
        // broken at its own authored class; the builder never
        // hash-breaks authored >= 5 landmarks. Houses keep their
        // declared heights (Millow 3.6/Veywatch 4.3 vs authored
        // 3.2 is a settlement-silhouette choice, not trivially
        // honourable without re-QC); every other family keeps its
        // declared height exactly.
        // Width handling keeps the foot pivot/footprint anchor and
        // foot-Y sorting untouched: wall/fence segments and graves
        // scale uniformly (segment diagonal must keep tiling along
        // its iso axis; grave uniform lands on its 0.6u footprint),
        // column/crystal width grows at sqrt(height ratio) so a
        // 7u spire is a tower, not a 2.6u-wide card, and gate/
        // rubble keep declared width (gate line and rubble pile
        // read by footprint width; only height was wrong).
        public static float HdPropRenderedHeight(string key,
                                                 float authoredHeightUnits)
        {
            HdPropSpec s;
            if (key == null || !HdProps.TryGetValue(key, out s))
                return authoredHeightUnits;
            float h = authoredHeightUnits;
            if (key == "prop_column")
                return Mathf.Clamp(h, 1.8f, 7.0f);
            if (key == "prop_column_broken")
                return Mathf.Clamp(h * (2.2f / 3.0f), 1.4f, 2.4f);
            if (key.StartsWith("prop_wall_marble"))
                return Mathf.Clamp(h, 1.2f, 3.5f);
            if (key.StartsWith("prop_fence_"))
                return Mathf.Clamp(h, 0.8f, 2.0f);
            if (key == "prop_gate_marble")
                return Mathf.Clamp(h, 2.2f, 3.6f);
            if (key == "prop_grave")
                return Mathf.Clamp(h, 0.55f, 1.0f);
            if (key == "prop_rubble")
                return Mathf.Clamp(h, 0.6f, 1.2f);
            if (key == "prop_crystal_corruption")
                return Mathf.Clamp(h, 1.4f, 3.0f);
            if (key == "prop_white_crystal_cluster")
                return Mathf.Clamp(h, 1.8f, 2.8f);
            if (key == "prop_white_crystal_secret")
                return Mathf.Clamp(h, 0.4f, 0.9f);
            return s.WorldHeightUnits;
        }

        /// <summary>Scale for one authored instance: Y maps the
        /// sprite's height above pivot to HdPropRenderedHeight;
        /// X follows the family width rule above (uniform for
        /// wall/fence/grave/white crystal and every family that
        /// keeps its declared height).</summary>
        public static Vector3 HdPropScaleForAuthoredHeight(
            string key, float authoredHeightUnits)
        {
            HdPropSpec s;
            if (key == null || !HdProps.TryGetValue(key, out s))
                return Vector3.one;
            float baseScale = s.WorldHeightUnits
                / (s.HeightAbovePivotPx / 128f);
            float ratio = HdPropRenderedHeight(key,
                authoredHeightUnits) / s.WorldHeightUnits;
            float widthExponent = 1f;
            if (key == "prop_column" || key == "prop_column_broken"
                || key == "prop_crystal_corruption")
                widthExponent = 0.5f;
            else if (key == "prop_gate_marble" || key == "prop_rubble")
                widthExponent = 0f;
            return new Vector3(
                baseScale * Mathf.Pow(ratio, widthExponent),
                baseScale * ratio, 1f);
        }

        /// <summary>HD PASS prop sprite by key, PPU128, foot pivot
        /// (0.5, 0.02), point filter. Null if not an HD key or the
        /// file is missing (caller fails loudly, no fallback).</summary>
        public static Sprite HdProp(string key)
        {
            HdPropSpec s;
            if (key == null || !HdProps.TryGetValue(key, out s))
            {
                Debug.LogError("[CANDIDATE] unknown HD prop key: " + key
                    + " - no placeholder fallback");
                return null;
            }
            Sprite cached;
            if (_hdProps.TryGetValue(key, out cached)) return cached;
            var tex = Resources.Load<Texture2D>("Production/" + s.File);
            Sprite sprite = null;
            if (tex != null)
            {
                tex.filterMode = FilterMode.Point;
                sprite = Sprite.Create(tex,
                    new Rect(0, 0, tex.width, tex.height),
                    new Vector2(0.5f, 0.02f), 128f);
            }
            else Debug.LogError("[CANDIDATE] HD prop MISSING: " + s.File
                + " (" + key + ") - no placeholder fallback");
            _hdProps[key] = sprite;
            return sprite;
        }

        // Layered-grass detail variants (candidate, reworked from
        // grass_tuft_hd same family): tall/short/lush/dry/flower.
        private static readonly Dictionary<string, Sprite> _grassTufts =
            new Dictionary<string, Sprite>();
        public static Sprite GrassTuft(string file)
        {
            Sprite cached;
            if (_grassTufts.TryGetValue(file, out cached)) return cached;
            var tex = Resources.Load<Texture2D>("Production/" + file);
            Sprite sprite = null;
            if (tex != null)
            {
                tex.filterMode = FilterMode.Point;
                sprite = Sprite.Create(tex,
                    new Rect(0, 0, tex.width, tex.height),
                    new Vector2(0.5f, 0.02f), 128f);
            }
            else Debug.LogError("[CANDIDATE] grass tuft MISSING: " + file);
            _grassTufts[file] = sprite;
            return sprite;
        }

        // ---- Chapter 1 HD tiles only. The rejected PPU48 env set was
        // deleted from Resources 2026-12-26 (recoverable trash) after
        // every reachable key gained an HD replacement; Environment()
        // below serves HD tiles and fails loudly for anything else.
        private static readonly Dictionary<string, Vector2> EnvPivots =
            new Dictionary<string, Vector2>
        {
            { "tile_stone", new Vector2(0.5f, 0.5f) },
            { "tile_stone_b", new Vector2(0.5f, 0.5f) },
            { "tile_dirt_path", new Vector2(0.5f, 0.5f) },
            { "tile_dirt_path_b", new Vector2(0.5f, 0.5f) },
            { "tile_crater", new Vector2(0.5f, 0.5f) },
            { "tile_grass", new Vector2(0.5f, 0.5f) },
            { "tile_grass_b", new Vector2(0.5f, 0.5f) },
            { "tile_grass_c", new Vector2(0.5f, 0.5f) },
            { "tile_grass_d", new Vector2(0.5f, 0.5f) },
            { "tile_grass_dirt_edge", new Vector2(0.5f, 0.5f) },
            { "tile_grass_road_edge", new Vector2(0.5f, 0.5f) },
            { "tile_grass_corruption_edge", new Vector2(0.5f, 0.5f) },
            { "tile_road", new Vector2(0.5f, 0.5f) },
            { "tile_sanctuary_floor", new Vector2(0.5f, 0.5f) },
            { "tile_sanctuary_floor_b", new Vector2(0.5f, 0.5f) },
            { "tile_village_plaza", new Vector2(0.5f, 0.5f) },
            { "tile_graves_ground", new Vector2(0.5f, 0.5f) },
            { "tile_corruption_ground", new Vector2(0.5f, 0.5f) },
            { "tile_field", new Vector2(0.5f, 0.5f) },
        };
        private static readonly Dictionary<string, Sprite> _env =
            new Dictionary<string, Sprite>();

        public static bool IsProductionEnvironmentKey(string key)
        {
            return key != null && EnvPivots.ContainsKey(key);
        }

        /// <summary>HD tile sprite by key, PPU128, centre pivot.
        /// Null + LogError for any non-tile/unknown key: the PPU48
        /// rejected set is gone and must never silently return.</summary>
        // HD tiles (maker-c-v2 PASS 15/18, PPU128, 256x128 = 2x1u,
        // centre pivot), incl. crater/graves HD materials.
        private static readonly Dictionary<string, string> HdTiles =
            new Dictionary<string, string>
        {
            { "tile_grass", "tile_hd_grass_a" },
            { "tile_grass_b", "tile_hd_grass_b" },
            { "tile_grass_c", "tile_hd_grass_c" },
            { "tile_grass_d", "tile_hd_grass_d" },
            { "tile_grass_dirt_edge", "tile_hd_transition_grass_dirt" },
            { "tile_grass_road_edge", "tile_hd_transition_grass_road" },
            { "tile_grass_corruption_edge",
                "tile_hd_transition_grass_corruption" },
            { "tile_field", "tile_hd_grass_field" },
            { "tile_stone", "tile_hd_stone_road_a" },
            { "tile_stone_b", "tile_hd_stone_road_b" },
            { "tile_road", "tile_hd_stone_road_b" },
            { "tile_village_plaza", "tile_hd_marble_plaza_b" },
            { "tile_sanctuary_floor", "tile_hd_marble_plaza_a" },
            { "tile_sanctuary_floor_b", "tile_hd_marble_plaza_b" },
            { "tile_dirt_path", "tile_hd_dirt_a" },
            { "tile_dirt_path_b", "tile_hd_dirt_b" },
            { "tile_corruption_ground", "tile_hd_corruption_a" },
            { "tile_crater", "tile_hd_crater" },
            { "tile_graves_ground", "tile_hd_graves" },
        };

        public static Sprite Environment(string key)
        {
            Vector2 pivot;
            if (key == null || !EnvPivots.TryGetValue(key, out pivot))
            {
                Debug.LogError("[CANDIDATE] unknown env key: " + key
                    + " - no placeholder fallback");
                return null;
            }
            _ = pivot; // centre pivot for every HD tile
            string hdTile;
            if (HdTiles.TryGetValue(key, out hdTile))
            {
                Sprite hdCached;
                if (_env.TryGetValue(key, out hdCached)) return hdCached;
                var hdTex = Resources.Load<Texture2D>(
                    "Production/" + hdTile);
                Sprite hdSprite = null;
                if (hdTex != null)
                {
                    hdTex.filterMode = FilterMode.Point;
                    hdSprite = Sprite.Create(hdTex,
                        new Rect(0, 0, hdTex.width, hdTex.height),
                        new Vector2(0.5f, 0.5f), 128f);
                }
                else Debug.LogError("[CANDIDATE] HD tile MISSING: "
                    + hdTile + " (" + key + ")");
                _env[key] = hdSprite;
                return hdSprite;
            }
            // Tile key with no HD material, or a prop key routed here
            // by mistake: fail loudly, never load rejected PPU48 art.
            Debug.LogError("[CANDIDATE] env key has no HD tile: " + key
                + " - no placeholder fallback");
            _env[key] = null;
            return null;
        }

        // ---- Ground overhaul 256 tiles (GroundField contract) ----
        // Contract names (ground_*, trans_*, decal_*, skirt_*,
        // trim_*) resolve in order: SpriteAtlas
        // Resources/Production256/GroundAtlas (REQUIRED once
        // transition art lands - the merger groups by texture, so
        // one atlas = one ground renderer per chunk x sorting;
        // unpacked, the West map measures ~4050 groups vs 180
        // legacy), then Resources/Production256/Ground/<name>,
        // then legacy Env256 base aliases (GroundField.
        // LegacyAliases). Missing = null, cached, NO LogError:
        // absence is the designed pre-art state and the builder
        // falls back to the legacy HD tile. A present-but-wrong-
        // size texture warns once and is treated as missing, so a
        // bad drop-in can never stretch or break the ground.
        private static readonly Dictionary<string, Sprite> _ground256 =
            new Dictionary<string, Sprite>();
        private static SpriteAtlas _groundAtlas;
        private static bool _groundAtlasTried;

        public static bool GroundAtlasPresent
        {
            get { EnsureGroundAtlas(); return _groundAtlas != null; }
        }

        private static void EnsureGroundAtlas()
        {
            if (_groundAtlasTried) return;
            _groundAtlasTried = true;
            _groundAtlas = Resources.Load<SpriteAtlas>(
                "Production256/GroundAtlas");
        }

        /// <summary>256 PPU ground tile by GroundField contract
        /// name, centre pivot, 512x256. Null when not landed yet.</summary>
        public static Sprite Ground256(string contractName)
        {
            if (contractName == null) return null;
            Sprite cached;
            if (_ground256.TryGetValue(contractName, out cached))
                return cached;
            Sprite sprite = null;
            EnsureGroundAtlas();
            if (_groundAtlas != null)
            {
                sprite = _groundAtlas.GetSprite(contractName);
                if (sprite != null
                    && (Mathf.RoundToInt(sprite.rect.width) != 512
                        || Mathf.RoundToInt(sprite.rect.height) != 256))
                {
                    Debug.LogWarning("[GROUND256] atlas sprite "
                        + contractName + " is " + sprite.rect.width
                        + "x" + sprite.rect.height
                        + ", contract is 512x256; ignoring");
                    sprite = null;
                }
            }
            if (sprite == null)
                sprite = Ground256Texture(
                    "Production256/Ground/" + contractName,
                    contractName);
            if (sprite == null)
            {
                // Contract aliases (concave->convex, _b->_a,
                // multi-dir decal->first dir): atlas first so
                // aliased cells stay in the atlas renderer group.
                string[] contractAliases =
                    GroundField.ContractAliases(contractName);
                for (int i = 0; i < contractAliases.Length
                        && sprite == null; i++)
                {
                    if (_groundAtlas != null)
                        sprite = _groundAtlas.GetSprite(
                            contractAliases[i]);
                    if (sprite == null)
                        sprite = Ground256Texture(
                            "Production256/Ground/"
                                + contractAliases[i],
                            contractName);
                }
            }
            if (sprite == null)
            {
                string[] aliases =
                    GroundField.LegacyAliases(contractName);
                for (int i = 0; i < aliases.Length && sprite == null; i++)
                    sprite = Ground256Texture(aliases[i], contractName);
            }
            _ground256[contractName] = sprite;
            return sprite;
        }

        private static Sprite Ground256Texture(string path,
                                               string contractName)
        {
            var tex = Resources.Load<Texture2D>(path);
            if (tex == null) return null;
            if (tex.width != 512 || tex.height != 256)
            {
                Debug.LogWarning("[GROUND256] " + path + " is "
                    + tex.width + "x" + tex.height
                    + ", contract is 512x256 at 256 PPU; ignoring ("
                    + contractName + ")");
                return null;
            }
            tex.filterMode = FilterMode.Point;
            return Sprite.Create(tex,
                new Rect(0, 0, tex.width, tex.height),
                new Vector2(0.5f, 0.5f), 256f);
        }

        // ---- VFX sheets sliced by ch1-vfx.json grid ----
        // VFX re-authored 2026-12-26 (dawnbrand/slash/heal/telegraph/boss
        // ground-plane, clipped, plum-outlined); candidate, re-QC pending.
        // structure wired so fixed sheets drop in unchanged.
        // Row 0 is the TOP row in the JSON/preview; Unity texture rects
        // are bottom-origin, so rect y = height-(row+1)*cellH.
        private sealed class SheetSpec
        {
            public string File; public int Cols, Rows, CellW, CellH;
            public Vector2 Pivot; public float Fps;
        }
        private static readonly Dictionary<string, SheetSpec> Sheets =
            new Dictionary<string, SheetSpec>
        {
            { "slash", new SheetSpec { File = "vfx_dual_blade_slash_sheet",
                Cols = 6, Rows = 4, CellW = 128, CellH = 128,
                Pivot = new Vector2(0.3f, 0.5f), Fps = 16f } },
            { "dawnbrand", new SheetSpec { File = "vfx_dawnbrand_arc_sheet",
                Cols = 8, Rows = 1, CellW = 160, CellH = 160,
                Pivot = new Vector2(0.3f, 0.5f), Fps = 14f } },
            { "telegraph", new SheetSpec { File = "vfx_enemy_telegraph_sheet",
                Cols = 4, Rows = 5, CellW = 96, CellH = 48,
                Pivot = new Vector2(0.5f, 0.5f), Fps = 8f } },
            { "boss_telegraph", new SheetSpec { File = "vfx_boss_sweep_slam_sheet",
                Cols = 8, Rows = 2, CellW = 192, CellH = 96,
                Pivot = new Vector2(0.5f, 0.5f), Fps = 10f } }, // pivot=shape centre (was 0.46: drawn!=true shift)
            { "hit_spark", new SheetSpec { File = "vfx_hit_spark_sheet",
                Cols = 5, Rows = 4, CellW = 64, CellH = 64,
                Pivot = new Vector2(0.5f, 0.5f), Fps = 18f } },
            { "heal", new SheetSpec { File = "vfx_sanctuary_heal_sheet",
                Cols = 8, Rows = 1, CellW = 96, CellH = 128,
                Pivot = new Vector2(0.5f, 0.19f), Fps = 10f } },
            { "unlock", new SheetSpec { File = "vfx_shrine_unlock_burst_sheet",
                Cols = 10, Rows = 1, CellW = 192, CellH = 192,
                Pivot = new Vector2(0.5f, 0.5f), Fps = 12f } },
        };
        private static readonly Dictionary<string, Sprite> _vfx =
            new Dictionary<string, Sprite>();

        public static int VfxFrames(string sheet)
        {
            SheetSpec s; return Sheets.TryGetValue(sheet, out s) ? s.Cols : 0;
        }
        public static float VfxFps(string sheet)
        {
            SheetSpec s; return Sheets.TryGetValue(sheet, out s) ? s.Fps : 12f;
        }

        /// <summary>One flipbook frame (row, col clamped), PPU48,
        /// JSON pivot. Telegraph rows: 0 circle,1 cone,2 lane,3 ring,
        /// 4 targeted; cols = fill 25/55/85/100%+lock. Slash rows =
        /// basic-chain hit 0..3. Null if sheet missing.</summary>
        public static Sprite VfxFrame(string sheet, int row, int col)
        {
            SheetSpec s;
            if (sheet == null || !Sheets.TryGetValue(sheet, out s))
                return null;
            row = row < 0 ? 0 : (row >= s.Rows ? s.Rows - 1 : row);
            col = col < 0 ? 0 : (col >= s.Cols ? s.Cols - 1 : col);
            string key = sheet + ":" + row + ":" + col;
            Sprite cached;
            if (_vfx.TryGetValue(key, out cached)) return cached;
            var tex = Resources.Load<Texture2D>("Production/VFX/" + s.File);
            Sprite sprite = null;
            if (tex != null)
            {
                tex.filterMode = FilterMode.Point;
                sprite = Sprite.Create(tex, new Rect(
                    col * s.CellW, tex.height - (row + 1) * s.CellH,
                    s.CellW, s.CellH), s.Pivot, 48f);
            }
            else Debug.LogError("[VFX-not-final] sheet MISSING: " + s.File + " - no placeholder fallback");
            _vfx[key] = sprite;
            return sprite;
        }

        /// <summary>Telegraph fill column for windup progress 0..1.
        /// The drawn shape is full-size from tick 0 (drawn == true
        /// radius); only the fill/lock column advances.</summary>
        public static int TelegraphColumn(float progress)
        {
            if (progress >= 0.97f) return 3;
            if (progress >= 0.70f) return 2;
            if (progress >= 0.40f) return 1;
            return 0;
        }

        // ---- Cast/enemies/boss 256 sheets (cast256 integrator
        // 2026-12-26) ---- 8-direction candidate sheets in
        // Resources/Production256 (CHAR_*_Sheet_256, registered in
        // Tools/asset_naming_manifest.json, byte-identical
        // Presentation pair), cell 512x768 at 256 PPU, foot pivot
        // (0.5,128/768), rows S,SE,E,NE,N,NW,W,SW. NPC cols
        // idle0,idle1,walk0-3,act (7); enemy/boss cols
        // idle0,idle1,walk0-3,attack,hurt,death (9) + separate
        // VFX_*Fx_Sheet_256 layer. Candidate, not final (independent
        // QC owed). CharacterScale keeps each key's previously
        // authored in-game WorldH (boss stays 3.10u) over the
        // sheet's declared body height. Legacy single-pose HD keys
        // with no 256 sheet yet (cast_vey/cast_tomas) keep their HD
        // file; a missing sheet is a loud error, NO placeholder or
        // legacy substitution for sheet keys.
        private sealed class CharSpec
        {
            public string Sheet;      // Production256 stem, null=legacy HD
            public string FxSheet;    // optional VFX layer stem
            public int Cols;          // 7 npc / 9 enemy
            public bool Split;        // sheet repacked into <=3072px
                                      // parts (Android cap / 256 PPU
                                      // density pilot, Nia 2026-12-27)
            public float DeclaredH;   // sheet body height, world units
            public string File;       // legacy HD stem (Sheet==null)
            public float AbovePx;     // legacy HD height above pivot
            public float WorldH;      // authored in-game height
        }
        private static readonly Dictionary<string, CharSpec> Characters =
            new Dictionary<string, CharSpec>
        {
            { "cast_nia", new CharSpec { Sheet = "CHAR_Nia_Sheet_256", Cols = 7, Split = true, DeclaredH = 1.125f, WorldH = 1.30f } },
            { "cast_maren", new CharSpec { Sheet = "CHAR_Maren_Sheet_256", Cols = 7, DeclaredH = 1.4375f, WorldH = 1.55f } },
            { "cast_alba", new CharSpec { Sheet = "CHAR_Alba_Sheet_256", Cols = 7, DeclaredH = 1.3125f, WorldH = 1.45f } },
            { "cast_vey", new CharSpec { File = "vey_hd", AbovePx = 302f, WorldH = 1.55f } },
            { "cast_tomas", new CharSpec { File = "tomas_hd", AbovePx = 302f, WorldH = 1.55f } },
            { "enemy_frontline", new CharSpec { Sheet = "CHAR_EnemyFrontline_Sheet_256", FxSheet = "VFX_EnemyFrontlineFx_Sheet_256", Cols = 9, DeclaredH = 1.4375f, WorldH = 1.55f } },
            { "enemy_rusher", new CharSpec { Sheet = "CHAR_EnemyRusher_Sheet_256", FxSheet = "VFX_EnemyRusherFx_Sheet_256", Cols = 9, DeclaredH = 1.4375f, WorldH = 1.50f } },
            { "enemy_swarm", new CharSpec { Sheet = "CHAR_EnemySwarm_Sheet_256", FxSheet = "VFX_EnemySwarmFx_Sheet_256", Cols = 9, DeclaredH = 0.9375f, WorldH = 0.85f } },
            { "enemy_shield", new CharSpec { Sheet = "CHAR_EnemyShield_Sheet_256", FxSheet = "VFX_EnemyShieldFx_Sheet_256", Cols = 9, DeclaredH = 1.50f, WorldH = 1.70f } },
            { "enemy_caster", new CharSpec { Sheet = "CHAR_EnemyCaster_Sheet_256", FxSheet = "VFX_EnemyCasterFx_Sheet_256", Cols = 9, DeclaredH = 1.4375f, WorldH = 1.55f } },
            { "enemy_bruiser", new CharSpec { Sheet = "CHAR_EnemyBruiser_Sheet_256", FxSheet = "VFX_EnemyBruiserFx_Sheet_256", Cols = 9, DeclaredH = 1.5625f, WorldH = 1.85f } },
            { "boss_remnant", new CharSpec { Sheet = "CHAR_BossRemnant_Sheet_256", FxSheet = "VFX_BossRemnantFx_Sheet_256", Cols = 9, DeclaredH = 1.75f, WorldH = 3.10f } },
        };
        private static readonly Dictionary<string, Sprite> _chars =
            new Dictionary<string, Sprite>();
        public static bool IsCharacterKey(string key)
        {
            return key != null && Characters.ContainsKey(key);
        }
        public static Vector3 CharacterScale(string key)
        {
            CharSpec s;
            if (key == null || !Characters.TryGetValue(key, out s))
                return Vector3.one;
            float sc = s.Sheet != null
                ? s.WorldH / s.DeclaredH
                : s.WorldH / (s.AbovePx / 128f);
            return new Vector3(sc, sc, 1f);
        }
        /// <summary>Sheet row (S,SE,E,NE,N,NW,W,SW = 0..7) for a
        /// ground-space facing vector; south is -Y in ground space
        /// (toward viewer), matching Elyra facing convention.
        /// Near-zero vector = south (0).</summary>
        public static int CharacterDirectionRow(float x, float y)
        {
            if (x * x + y * y < 0.0001f) return 0;
            float ang = Mathf.Atan2(-y, x) * Mathf.Rad2Deg; // 0=E,90=S
            int oct = Mathf.RoundToInt((90f - ang) / 45f);
            return ((oct % 8) + 8) % 8; // 0=S,1=SE,2=E,...7=SW
        }
        /// <summary>Legacy frame contract: 0 idle0, 1 idle1,
        /// 2 attack/act, south row. Directional callers use
        /// CharacterFrame.</summary>
        public static Sprite Character(string key, int frame)
        {
            int col = frame == 2 ? 6 : frame == 1 ? 1 : 0;
            return CharacterFrame(key, 0, col);
        }
        /// <summary>One 8-dir sheet cell (row 0..7 S..SW, col per
        /// NPC/enemy layout above), sliced at 256 PPU with foot
        /// pivot; downscaled imports keep world size/pivot.
        /// Legacy HD keys ignore row/col beyond frame mapping.
        /// Null + LogError if missing/unknown; no fallback.</summary>
        public static Sprite CharacterFrame(string key, int row, int col)
        {
            CharSpec s;
            if (key == null || !Characters.TryGetValue(key, out s))
            {
                Debug.LogError("[CANDIDATE] unknown character key: "
                    + key + " - no placeholder fallback");
                return null;
            }
            if (s.Sheet == null)
            {
                string suffix = col == 6 ? "_attack"
                    : col == 1 ? "_idle" : "";
                return LegacyCharacter(key, s, suffix);
            }
            return SheetCell(s.Sheet, s.Cols, row, col, key, s.Split);
        }
        /// <summary>Separate FX-layer cell matching CharacterFrame
        /// row/col (attack/death effects); null if key has no FX
        /// sheet or it is missing (logged).</summary>
        public static Sprite CharacterFxFrame(string key, int row, int col)
        {
            CharSpec s;
            if (key == null || !Characters.TryGetValue(key, out s)
                || s.FxSheet == null) return null;
            return SheetCell(s.FxSheet, s.Cols, row, col, key + " fx");
        }
        private static Sprite SheetCell(string sheet, int cols,
            int row, int col, string label, bool split = false)
        {
            row = Mathf.Clamp(row, 0, 7);
            col = Mathf.Clamp(col, 0, cols - 1);
            if (split) return SplitSheetCell(sheet, cols, row, col, label);
            string cacheKey = sheet + ":" + row + ":" + col;
            Sprite cached;
            if (_chars.TryGetValue(cacheKey, out cached)) return cached;
            var tex = Resources.Load<Texture2D>("Production256/" + sheet);
            Sprite sprite = null;
            if (tex != null && tex.width % cols == 0
                && tex.height % 8 == 0)
            {
                int cw = tex.width / cols, ch = tex.height / 8;
                if (cw * 768 == ch * 512)
                {
                    tex.filterMode = FilterMode.Point;
                    // Cached cells must survive scene/streaming
                    // unused-asset unloads (fake-null sprites).
                    tex.hideFlags |= HideFlags.DontUnloadUnusedAsset;
                    sprite = Sprite.Create(tex, new Rect(
                        col * cw, tex.height - (row + 1) * ch, cw, ch),
                        new Vector2(0.5f, 128f / 768f),
                        256f * cw / 512f);
                    sprite.hideFlags |=
                        HideFlags.DontUnloadUnusedAsset;
                }
            }
            if (sprite == null)
                Debug.LogError("[CANDIDATE] cast256 sheet MISSING/invalid: "
                    + sheet + " (" + label + ") - no placeholder fallback");
            _chars[cacheKey] = sprite;
            return sprite;
        }
        /// <summary>Split-sheet cell: the 3584/4608x6144 source
        /// exceeds the 3072 Android texture cap and would import
        /// at ~128 effective PPU, so cells are repacked row-major
        /// (index=row*cols+col) into <=3072x3072 parts of 6x4
        /// cells (Tools/split_cast256_sheet.py, byte-verified).
        /// Part stem = sheet stem with _P&lt;n&gt; before _256.
        /// Cells stay 512x768 at 256 PPU on Android; a downscaled
        /// import (smaller cap) still keeps world size/pivot via
        /// the proportional PPU below. Null + LogError if a part
        /// is missing/invalid; no fallback to the capped source.
        /// </summary>
        private static Sprite SplitSheetCell(string sheet, int cols,
            int row, int col, string label)
        {
            string cacheKey = sheet + ":split:" + row + ":" + col;
            Sprite cached;
            if (_chars.TryGetValue(cacheKey, out cached)) return cached;
            int index = row * cols + col;
            int part = index / 24, local = index % 24;
            int lx = local % 6, ly = local / 6;
            string stem = sheet.Substring(0, sheet.Length - 4)
                + "_P" + part + "_256";
            var tex = Resources.Load<Texture2D>("Production256/" + stem);
            Sprite sprite = null;
            if (tex != null && tex.width % 6 == 0
                && tex.height % 768 == 0)
            {
                int cw = tex.width / 6;
                int ch = cw * 768 / 512;
                if (cw * 768 == ch * 512 && (ly + 1) * ch <= tex.height)
                {
                    tex.filterMode = FilterMode.Point;
                    tex.hideFlags |= HideFlags.DontUnloadUnusedAsset;
                    sprite = Sprite.Create(tex, new Rect(
                        lx * cw, tex.height - (ly + 1) * ch, cw, ch),
                        new Vector2(0.5f, 128f / 768f),
                        256f * cw / 512f);
                    sprite.hideFlags |=
                        HideFlags.DontUnloadUnusedAsset;
                }
            }
            if (sprite == null)
                Debug.LogError("[CANDIDATE] cast256 split part "
                    + "MISSING/invalid: " + stem + " (" + label
                    + ") - no placeholder fallback");
            _chars[cacheKey] = sprite;
            return sprite;
        }
        private static Sprite LegacyCharacter(string key, CharSpec s,
            string suffix)
        {
            string cacheKey = key + suffix;
            Sprite cached;
            if (_chars.TryGetValue(cacheKey, out cached)) return cached;
            var tex = Resources.Load<Texture2D>(
                "Production/" + s.File + suffix);
            Sprite sprite = null;
            if (tex != null)
            {
                tex.filterMode = FilterMode.Point;
                sprite = Sprite.Create(tex,
                    new Rect(0, 0, tex.width, tex.height),
                    new Vector2(0.5f, 0.02f), 128f);
            }
            else Debug.LogError("[CANDIDATE] HD character MISSING: "
                + s.File + suffix + " - no placeholder fallback");
            _chars[cacheKey] = sprite;
            return sprite;
        }

        // ---- Crystal form weapons + depth layers + cliff texture ----
        private static readonly Dictionary<string, Sprite> _misc =
            new Dictionary<string, Sprite>();
        private static Sprite MiscSprite(string file, Vector2 pivot)
        {
            Sprite cached;
            if (_misc.TryGetValue(file, out cached)) return cached;
            var tex = Resources.Load<Texture2D>("Production/" + file);
            Sprite sprite = null;
            if (tex != null)
            {
                tex.filterMode = FilterMode.Point;
                sprite = Sprite.Create(tex,
                    new Rect(0, 0, tex.width, tex.height), pivot, 128f);
            }
            else Debug.LogError("[CANDIDATE] HD sprite MISSING: " + file
                + " - no placeholder fallback");
            _misc[file] = sprite;
            return sprite;
        }
        /// <summary>White-crystal form weapon (dual/sword/scythe).</summary>
        public static Sprite FormWeapon(string form)
        {
            string file = form == "sword" ? "form_sword_hd"
                : form == "scythe" ? "form_scythe_hd"
                : form == "dual" ? "form_dual_blades_hd" : null;
            if (file == null)
            {
                Debug.LogError("[CANDIDATE] unknown crystal form: "
                    + form + " - no placeholder fallback");
                return null;
            }
            return MiscSprite(file, new Vector2(0.5f, 0.5f));
        }
        /// <summary>HD contact-shadow decal (centre pivot), replacing
        /// the procedural diamond under actors. Null + LogError if
        /// missing; callers keep the loud error, no diamond returns.</summary>
        public static Sprite ContactShadow(bool large)
        {
            return MiscSprite(large ? "contact_shadow_large_hd"
                : "contact_shadow_small_hd", new Vector2(0.5f, 0.5f));
        }
        public static Sprite DepthSkyline()
        { return MiscSprite("depth_skyline_hd", new Vector2(0.5f, 0f)); }
        public static Sprite DepthForeground()
        { return MiscSprite("depth_foreground_hd", new Vector2(0.5f, 1f)); }
        private static Texture2D _cliffTex;
        public static Texture2D CliffTexture()
        {
            if (_cliffTex == null)
            {
                _cliffTex = Resources.Load<Texture2D>(
                    "Production/cliff_strata_hd");
                if (_cliffTex != null)
                {
                    _cliffTex.filterMode = FilterMode.Point;
                    _cliffTex.wrapMode = TextureWrapMode.Repeat;
                }
                else Debug.LogError("[CANDIDATE] cliff texture MISSING");
            }
            return _cliffTex;
        }

        // ---- Ground fix round 2 loaders (candidate) ----
        private static readonly Dictionary<char, Texture2D>
            _poolDecals = new Dictionary<char, Texture2D>();

        /// <summary>Corruption pool footprint decal texture
        /// (1280x1024 ground-rect UV: u = footprint x fraction,
        /// v = footprint y fraction, image top = +y). Lives in
        /// Resources/Production, never Ground256/atlas (the
        /// 512x256 contract loader rejects it). Variant c is
        /// the cleansed-sector scar. Null + LogError if
        /// missing; builder falls back to a dark footprint
        /// diamond, never the old lavender wash.</summary>
        public static Texture2D PoolDecalTexture(char variant)
        {
            Texture2D cached;
            if (_poolDecals.TryGetValue(variant, out cached))
                return cached;
            var tex = Resources.Load<Texture2D>(
                "Production/decal_pool_corruption_" + variant);
            if (tex != null) tex.filterMode = FilterMode.Point;
            else Debug.LogError("[CANDIDATE] pool decal MISSING: "
                + variant);
            _poolDecals[variant] = tex;
            return tex;
        }

        private static readonly Dictionary<char, Texture2D>
            _marshDecals = new Dictionary<char, Texture2D>();

        /// <summary>Cycle3 S-1: border-marsh footprint decal
        /// (Production256/Ground/ground_marsh_pool_{a,b}, 512x256
        /// candidate). Null + LogError if missing; builder falls
        /// back to a dark teal footprint diamond, never purple
        /// corruption and never nothing (invisible wall).</summary>
        public static Texture2D MarshDecalTexture(char variant)
        {
            Texture2D cached;
            if (_marshDecals.TryGetValue(variant, out cached))
                return cached;
            var tex = Resources.Load<Texture2D>(
                "Production256/Ground/ground_marsh_pool_"
                + variant);
            if (tex != null)
            {
                tex.filterMode = FilterMode.Point;
                // Cycle4 QC fix: FootprintQuad UVs repeat per
                // 2u (uRepeat = W*0.5, vRepeat = H*0.5, so UV
                // exceeds 1 on any segment over 2u), but the
                // imported .meta wrapU/wrapV = 1 (Clamp) would
                // stretch the edge texels across the rest of
                // the quad (smear) instead of tiling. Force
                // Repeat on both axes at load, same pattern
                // as CliffTexture above; do not rely on the
                // import setting. Sprite use of the same
                // texture samples UV in [0,1] and is
                // unaffected by the wrap mode.
                tex.wrapMode = TextureWrapMode.Repeat;
                tex.wrapModeU = TextureWrapMode.Repeat;
                tex.wrapModeV = TextureWrapMode.Repeat;
            }
            else Debug.LogError("[CANDIDATE] marsh decal MISSING: "
                + variant);
            _marshDecals[variant] = tex;
            return tex;
        }

        private static readonly Dictionary<string, Sprite>
            _piece256 = new Dictionary<string, Sprite>();

        /// <summary>Slope/terrace face piece (Production256/
        /// Pieces, 512x384, 256 PPU, bottom-centre pivot) or
        /// diamond piece (512x256, centre pivot). Null when
        /// not landed; builder keeps cliff-mesh fallback.</summary>
        public static Sprite Piece256(string name)
        {
            if (name == null) return null;
            Sprite cached;
            if (_piece256.TryGetValue(name, out cached))
                return cached;
            Sprite sprite = null;
            var tex = Resources.Load<Texture2D>(
                "Production256/Pieces/" + name);
            if (tex != null
                && ((tex.width == 512 && tex.height == 384)
                    || (tex.width == 512 && tex.height == 256)))
            {
                tex.filterMode = FilterMode.Point;
                sprite = Sprite.Create(tex,
                    new Rect(0, 0, tex.width, tex.height),
                    tex.height == 384
                        ? new Vector2(0.5f, 0f)
                        : new Vector2(0.5f, 0.5f), 256f);
            }
            else if (tex != null)
                Debug.LogWarning("[PIECE256] " + name + " is "
                    + tex.width + "x" + tex.height
                    + ", contract 512x384/512x256; ignoring");
            _piece256[name] = sprite;
            return sprite;
        }

        // ---- UI textures (OnGUI DrawTexture; visuals only) ----
        private static readonly Dictionary<string, Texture2D> _ui =
            new Dictionary<string, Texture2D>();
        public static Texture2D UiTexture(string name)
        {
            Texture2D cached;
            if (name == null) return null;
            if (_ui.TryGetValue(name, out cached)) return cached;
            var tex = Resources.Load<Texture2D>("Production/UI/" + name);
            if (tex != null) tex.filterMode = FilterMode.Point;
            else Debug.LogError("[CANDIDATE] UI texture MISSING: " + name
                + " - no placeholder fallback");
            _ui[name] = tex;
            return tex;
        }
    }
}
