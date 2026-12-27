using System;
using System.Collections.Generic;
using System.IO;
using System.Reflection;
using Eclipsia.Core;
using Eclipsia.Data;
using Eclipsia.Gameplay;
using Eclipsia.Gameplay.Streaming;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEditor.U2D;
using UnityEngine;
using UnityEngine.U2D;

namespace Eclipsia.Editor
{
    /// <summary>
    /// Ground overhaul integrator tooling (2026-12-27, candidate):
    ///  * BuildAtlas: pack Resources/Production256/Ground into
    ///    Resources/Production256/GroundAtlas.spriteatlas.
    ///    No rotation, no tight packing/trimming (the merged
    ///    ground renderer uses axis-aligned textureRect UVs and
    ///    centre-pivot bounds; trimming would stretch tiles),
    ///    padding 8, point filter, no mipmaps, Android ASTC 6x6,
    ///    max 8192. Folder packable: new Ground files pack on
    ///    reimport.
    ///  * CaptureFixtures: real Unity captures of the benchmark
    ///    fixtures (your_files/ground-overhaul-benchmark/
    ///    fixtures.json) in the actual game scene with all views
    ///    installed as in play mode. Briarford market uses the
    ///    exact legacy before camera (focus 43,-32, ortho 7.6,
    ///    +1.6) for a same-camera before/after; the rest use the
    ///    canonical benchmark camera (ortho 6.0, +1.2).
    ///  * CaptureShowcase: ground boards S1 material fields,
    ///    S2 transitions/corners/T/three-material/water/marble/
    ///    corruption, S3 bent roads, S4 bent water, S5 real
    ///    slope/cliff/stairs/foundations/sorting lane, S6
    ///    combat-quiet telegraph board, resolved through
    ///    GroundField where the field owns it.
    ///  * Every capture writes a JSON sidecar (camera, Elyra
    ///    staging, active/merged renderer counts, ground
    ///    groups/quads, magenta pixel count, candidate label).
    ///    Fix round 2026-12-27 after independent review FAIL.
    /// Scene is never saved. Candidate only, not final, no device.
    ///   Unity -batchmode -quit -projectPath . -executeMethod \
    ///     Eclipsia.Editor.GroundOverhaulScreenshot.BuildAtlas
    ///     ...CaptureFixtures -outDir /abs/dir
    ///     ...CaptureShowcase -outDir /abs/dir
    /// </summary>
    public static class GroundOverhaulScreenshot
    {
        private const string AtlasPath =
            "Assets/Resources/Production256/GroundAtlas.spriteatlas";
        private const string GroundFolder =
            "Assets/Resources/Production256/Ground";

        public static void BuildAtlas()
        {
            try
            {
                AssetDatabase.Refresh();
                EditorSettings.spritePackerMode =
                    UnityEditor.SpritePackerMode.AlwaysOn;
                var folder = AssetDatabase.LoadAssetAtPath<
                    UnityEngine.Object>(GroundFolder);
                if (folder == null)
                    throw new InvalidOperationException(
                        "ground folder missing: " + GroundFolder);
                // V1 .spriteatlas (the GroundField contract
                // name): packs 378 sprites and binds packed
                // pages in player builds. Edit-mode captures
                // use unpacked source textures (measured:
                // probe texture stays 512x256, groups
                // 74-93/cell in editor); a V2 .spriteatlasv2
                // authored the same way produced spriteCount
                // 0 in editor and PlayMode tests, so V1 is
                // the integrated form. Docs/GROUND-OVERHAUL.md.
                var atlas = AssetDatabase.LoadAssetAtPath<SpriteAtlas>(
                    AtlasPath);
                if (atlas == null)
                {
                    atlas = new SpriteAtlas();
                    AssetDatabase.CreateAsset(atlas, AtlasPath);
                }
#pragma warning disable CS0618
                // Preserve importer defaults (maxTextureSize,
                // compressionQuality): replacing the whole
                // settings struct zeroes them and packing
                // crashes (format 0, measured).
                SpriteAtlasPackingSettings packing =
                    SpriteAtlasExtensions.GetPackingSettings(atlas);
                packing.blockOffset = 1;
                packing.enableRotation = false;
                packing.enableTightPacking = false;
                packing.padding = 8;
                SpriteAtlasExtensions.SetPackingSettings(atlas,
                    packing);
                SpriteAtlasTextureSettings texture =
                    SpriteAtlasExtensions.GetTextureSettings(atlas);
                texture.anisoLevel = 1;
                texture.filterMode = FilterMode.Point;
                texture.generateMipMaps = false;
                texture.readable = false;
                texture.sRGB = true;
                SpriteAtlasExtensions.SetTextureSettings(atlas,
                    texture);
#pragma warning restore CS0618
                atlas.SetPlatformSettings(
                    new TextureImporterPlatformSettings
                    {
                        name = "DefaultTexturePlatform",
                        overridden = true,
                        maxTextureSize = 8192,
                        format = TextureImporterFormat.RGBA32,
                        textureCompression =
                            TextureImporterCompression.Uncompressed,
                    });
                atlas.SetPlatformSettings(
                    new TextureImporterPlatformSettings
                    {
                        name = "Android",
                        overridden = true,
                        maxTextureSize = 8192,
                        format = TextureImporterFormat.ASTC_6x6,
                        textureCompression =
                            TextureImporterCompression.Compressed,
                        compressionQuality = 50,
                    });
                atlas.SetPlatformSettings(
                    new TextureImporterPlatformSettings
                    {
                        name = "Standalone",
                        overridden = true,
                        maxTextureSize = 8192,
                        format = TextureImporterFormat.RGBA32,
                        textureCompression =
                            TextureImporterCompression.Uncompressed,
                    });
                UnityEngine.Object[] existing =
                    SpriteAtlasExtensions.GetPackables(atlas);
                if (existing != null && existing.Length > 0)
                    SpriteAtlasExtensions.Remove(atlas, existing);
                // Fix round 2: pack contract sprites only
                // (ground_/trans_/decal_/skirt_/trim_/anim_/
                // piece_). The 117 original-name showcase
                // pieces stay in Resources for placement but
                // out of the atlas (recorded exclusions in
                // Docs/GROUND-FIX2-MANIFEST.json); pool decals
                // and slope pieces live outside Ground.
                var packables = new List<UnityEngine.Object>();
                foreach (string guid in AssetDatabase.FindAssets(
                             "t:Sprite", new[] { GroundFolder }))
                {
                    string path = AssetDatabase.GUIDToAssetPath(guid);
                    string stem = Path.GetFileNameWithoutExtension(path);
                    if (stem.StartsWith("ground_")
                        || stem.StartsWith("trans_")
                        || stem.StartsWith("decal_")
                        || stem.StartsWith("skirt_")
                        || stem.StartsWith("trim_")
                        || stem.StartsWith("anim_")
                        || stem.StartsWith("piece_"))
                        packables.Add(AssetDatabase
                            .LoadAssetAtPath<Sprite>(path));
                }
                Debug.Log("[GroundAtlas] contract packables="
                    + packables.Count);
                SpriteAtlasExtensions.Add(atlas,
                    packables.ToArray());
                EditorUtility.SetDirty(atlas);
                AssetDatabase.SaveAssets();
                // Standalone pack only: PackAtlases(Android)
                // crashes this Linux batchmode editor (FPE,
                // measured 2026-12-27); the Android build packs
                // ASTC_6x6 from the platform settings above.
                Debug.Log("[GroundAtlas] packing standalone");
                SpriteAtlasUtility.PackAtlases(
                    new[] { atlas }, BuildTarget.StandaloneLinux64);
                Debug.Log("[GroundAtlas] packed standalone sprites="
                    + atlas.spriteCount);
                AssetDatabase.SaveAssets();
                Sprite probe = atlas.GetSprite("ground_grass_a");
                // GetPreviewTextures is internal; reflect it to
                // log packed page count/size as atlas proof.
                var preview = typeof(SpriteAtlasExtensions)
                    .GetMethod("GetPreviewTextures",
                        System.Reflection.BindingFlags.Static
                        | System.Reflection.BindingFlags.NonPublic
                        | System.Reflection.BindingFlags.Public);
                Texture2D[] pages = preview == null ? null
                    : preview.Invoke(null, new object[] { atlas })
                        as Texture2D[];
                string pageInfo = pages == null ? "null"
                    : pages.Length + " page(s)";
                if (pages != null)
                    foreach (Texture2D page in pages)
                        pageInfo += " " + page.width + "x"
                            + page.height;
                Debug.Log("[GroundAtlas] packerMode="
                    + EditorSettings.spritePackerMode
                    + " packed sprites=" + atlas.spriteCount
                    + " probe ground_grass_a="
                    + (probe == null ? "NULL"
                        : probe.rect.width + "x" + probe.rect.height
                          + " tex=" + probe.texture.name
                          + " " + probe.texture.width + "x"
                          + probe.texture.height)
                    + " pages=" + pageInfo
                    + " candidate not final");
                if (probe == null || atlas.spriteCount < 300
                    || Mathf.RoundToInt(probe.rect.width) != 512
                    || Mathf.RoundToInt(probe.rect.height) != 256)
                    throw new InvalidOperationException(
                        "atlas probe failed (missing/trimmed sprite)");
                EditorApplication.Exit(0);
            }
            catch (Exception e)
            {
                Debug.LogError("[GroundAtlas] FAILED: " + e);
                EditorApplication.Exit(1);
            }
        }

        private struct Fixture
        {
            public string Id; public float X, Y, Band, Ortho, CamLift;
            public float ElyraX, ElyraY; public bool ElyraOverride;
            public Fixture(string id, float x, float y, float band,
                           float ortho, float lift)
            {
                Id = id; X = x; Y = y; Band = band;
                Ortho = ortho; CamLift = lift;
                ElyraX = ElyraY = 0f; ElyraOverride = false;
            }
            public Fixture(string id, float x, float y, float band,
                           float ortho, float lift,
                           float elyraX, float elyraY)
            {
                Id = id; X = x; Y = y; Band = band;
                Ortho = ortho; CamLift = lift;
                ElyraX = elyraX; ElyraY = elyraY;
                ElyraOverride = true;
            }
        }

        private static readonly Fixture[] Fixtures =
        {
            // Exact legacy before camera (CityWorld256Screenshot).
            new Fixture("briarford-market", 43f, -32f, 0f, 7.6f, 1.6f),
            new Fixture("briarford-ford-stream", 50.7f, -31.5f, 0f, 6f, 1.2f),
            // Elyra override: default focus+(-1.2,-1.6) lands
            // inside wagon_millow_grain (-44.8,-31.8, 2.4x1.3)
            // and read as standing on the stall/wagon roof in
            // review captures. (-41.5,-32.5) is clear yard.
            new Fixture("millow-yard", -42f, -30f, 0f, 6f, 1.2f,
                        -41.5f, -32.5f),
            new Fixture("millow-millrace", -51.9f, -24f, 0f, 6f, 1.2f),
            new Fixture("millow-fields", -36f, -36f, 0f, 6f, 1.2f),
            new Fixture("veywatch-parade", 44f, 29.5f, 0f, 6f, 1.2f),
            new Fixture("battlefield-crater-approach", 7f, 1f, 0f, 6f, 1.2f),
            new Fixture("battlefield-clearing", 0f, 27f, 2f, 6f, 1.2f),
            new Fixture("sanctuary-court", 16f, 13f, 1f, 6f, 1.2f),
            new Fixture("banner-road", 42f, -16f, 0f, 6f, 1.2f),
            new Fixture("aldenmere-shelf", 12f, 56f, 1f, 6f, 1.2f),
            new Fixture("wilds-spire-rocky", -31f, 8.5f, 1f, 6f, 1.2f),
            new Fixture("briar-marsh", 50.6f, -51f, 0f, 6f, 1.2f),
            new Fixture("corruption-front", -44f, 40f, 0f, 6f, 1.2f),
            new Fixture("graves-pocket", 6f, -37.5f, 0f, 6f, 1.2f),
        };

        public static void CaptureFixtures()
        {
            string outDir = ArgValue("-outDir")
                ?? Path.Combine(Application.dataPath, "..",
                    "Docs", "ground-overhaul-after");
            string only = ArgValue("-fixture");
            try
            {
                Directory.CreateDirectory(outDir);
                EditorSceneManager.OpenScene(
                    "Assets/Scenes/GreyboxGate1A.unity",
                    OpenSceneMode.Single);
                MonoBehaviour bootstrap =
                    FindBehaviour("GreyboxBootstrap");
                if (bootstrap == null)
                    throw new InvalidOperationException(
                        "GreyboxBootstrap not found");
                GreyboxLevelBuilder.ResetGroundStats();
                InvokePrivate(bootstrap, "Awake");
                MonoBehaviour candidate =
                    FindBehaviour("CandidateIntegrationView");
                if (candidate != null)
                    InvokePrivate(candidate, "Awake");
                MonoBehaviour city = InstallView(
                    "Eclipsia.Presentation.CityWorld256View");
                MonoBehaviour env = InstallView(
                    "Eclipsia.Presentation.Environment"
                    + ".EnvVfx256View");
                Type envType = env.GetType();
                envType.GetField("ForceVisible",
                    BindingFlags.Public | BindingFlags.Static)
                    .SetValue(null, true);
                InvokePrivate(city, "Update");
                InvokePrivate(env, "Update");
                InvokePrivate(env, "LateUpdate");

                Sprite probe =
                    ProductionArt.Ground256("ground_grass_a");
                Debug.Log("[GroundCapture] atlasPresent="
                    + ProductionArt.GroundAtlasPresent
                    + " probeTex="
                    + (probe == null ? "NULL"
                        : probe.texture.name + " "
                          + probe.texture.width + "x"
                          + probe.texture.height
                          + " rect=" + probe.textureRect)
                    + " groundGroupsAfterBootstrap="
                    + GreyboxLevelBuilder.LastGroundGroupCount
                    + " groundQuads="
                    + GreyboxLevelBuilder.LastGroundQuadCount);

                ElyraController elyra =
                    UnityEngine.Object.FindFirstObjectByType
                        <ElyraController>();
                Camera cam = Camera.main;
                if (cam == null)
                    throw new InvalidOperationException(
                        "Camera.main missing");

                foreach (Fixture f in Fixtures)
                {
                    if (only != null && only != f.Id) continue;
                    float elyraX = f.ElyraOverride
                        ? f.ElyraX : f.X - 1.2f;
                    float elyraY = f.ElyraOverride
                        ? f.ElyraY : f.Y - 1.6f;
                    if (elyra != null)
                        elyra.Teleport(new Vec2(elyraX, elyraY));
                    SettleStreaming();
                    InvokePrivate(city, "Update");
                    InvokePrivate(city, "LateUpdate");
                    InvokePrivate(env, "Update");
                    InvokePrivate(env, "LateUpdate");
                    Vec2 render = IsoMath.GroundToRender(
                        new Vec2(f.X, f.Y), f.Band);
                    cam.orthographic = true;
                    cam.orthographicSize = f.Ortho;
                    cam.transform.position = new Vector3(
                        render.X, render.Y + f.CamLift, -10f);
                    string path = Path.Combine(outDir,
                        f.Id + "__after__candidate.png");
                    int magenta = RenderToPng(cam, path, 2400, 1080);
                    int active, merged;
                    CountRenderers(out active, out merged);
                    WriteSidecar(path, f.Id, f.X, f.Y, f.Band,
                        f.Ortho, f.CamLift, elyraX, elyraY,
                        active, merged, magenta,
                        f.ElyraOverride
                            ? "elyra fixture override (clear yard)"
                            : "canonical elyra focus+(-1.2,-1.6)");
                    Debug.Log("[GroundCapture] " + f.Id + " -> "
                        + path + " activeRenderers=" + active
                        + " mergedGroundRenderers=" + merged
                        + " magenta=" + magenta
                        + " groundGroupsTotal="
                        + GreyboxLevelBuilder.LastGroundGroupCount
                        + " candidate not final/phone");
                }
                EditorApplication.Exit(0);
            }
            catch (Exception e)
            {
                Debug.LogError("[GroundCapture] FAILED: " + e);
                EditorApplication.Exit(1);
            }
        }

        // ---- Ground-only showcase (S1-S5) ----

        private static Transform _showRoot;
        private static int _placed, _missing;

        private static void Place(string name, float gx, float gy,
                                  int sorting, bool flipX = false,
                                  bool flipY = false)
        {
            Sprite sprite = ProductionArt.Ground256(name);
            if (sprite == null)
            {
                _missing++;
                Debug.LogWarning("[Showcase] missing sprite " + name);
                return;
            }
            var go = new GameObject("show_" + name);
            go.transform.SetParent(_showRoot, false);
            Vec2 c = IsoMath.GroundToRender(
                new Vec2(gx + 0.5f, gy + 0.5f), 0f);
            go.transform.position = new Vector3(c.X, c.Y, 0f);
            if (flipX || flipY)
                go.transform.localScale = new Vector3(
                    flipX ? -1f : 1f, flipY ? -1f : 1f, 1f);
            var sr = go.AddComponent<SpriteRenderer>();
            sr.sprite = sprite;
            sr.sortingOrder = sorting;
            _placed++;
        }

        // Material field resolved exactly like the builder
        // (transition -> canonical+flip -> base -> base a, plus
        // overlay decal), over a cell->material dictionary.
        private static void PlaceField(
            Dictionary<long, int> field, int defaultMaterial)
        {
            Func<int, int, int> materialAt = delegate(int x, int y)
            {
                int m;
                return field.TryGetValue(Key(x, y), out m)
                    ? m : defaultMaterial;
            };
            foreach (KeyValuePair<long, int> cell in field)
            {
                int gx = (int)(cell.Key >> 32) - 512;
                int gy = (int)(cell.Key & 0xffffffff) - 512;
                var plan = GroundField.Resolve(gx, gy, "tile_grass",
                    cell.Value, materialAt, null);
                bool flipX = false, flipY = false;
                string name = plan.Transition256;
                if (ProductionArt.Ground256(name) == null)
                {
                    name = plan.Canonical256;
                    flipX = plan.FlipX; flipY = plan.FlipY;
                }
                if (ProductionArt.Ground256(name) == null)
                {
                    name = plan.Base256; flipX = flipY = false;
                }
                if (ProductionArt.Ground256(name) == null)
                    name = plan.Base256A;
                Place(name, gx, gy, -1000, flipX, flipY);
                if (plan.Overlay256 != null
                    && ProductionArt.Ground256(plan.Overlay256)
                        != null)
                    Place(plan.Overlay256, gx, gy, -999);
            }
        }

        private static long Key(int x, int y)
        {
            return ((long)(x + 512) << 32) | (uint)(y + 512);
        }

        private static void Block(Dictionary<long, int> field,
            int x0, int y0, int w, int h, int material)
        {
            for (int x = x0; x < x0 + w; x++)
            for (int y = y0; y < y0 + h; y++)
                field[Key(x, y)] = material;
        }

        public static void CaptureShowcase()
        {
            string outDir = ArgValue("-outDir")
                ?? Path.Combine(Application.dataPath, "..",
                    "Docs", "ground-overhaul-showcase");
            try
            {
                Directory.CreateDirectory(outDir);
                EditorSceneManager.NewScene(
                    NewSceneSetup.EmptyScene, NewSceneMode.Single);
                var camGo = new GameObject("ShowcaseCamera");
                Camera cam = camGo.AddComponent<Camera>();
                cam.orthographic = true;
                cam.clearFlags = CameraClearFlags.SolidColor;
                cam.backgroundColor = new Color(0.08f, 0.09f, 0.08f);
                _showRoot = new GameObject("Showcase").transform;
                _placed = 0; _missing = 0;

                // Sections far apart in ground space; each is
                // framed by its own capture below.
                BuildS1(0, 0);
                BuildS2(0, 40);
                BuildS3(0, 80);
                BuildS4(0, 120);
                BuildS5(0, 160);
                BuildS6(0, 200);

                Debug.Log("[Showcase] placed=" + _placed
                    + " missing=" + _missing
                    + " atlasPresent="
                    + ProductionArt.GroundAtlasPresent);
                if (_missing > 0)
                    throw new InvalidOperationException(
                        "showcase missing sprites: " + _missing);

                // Ortho from render extent: x=gx-gy, y=(gx+gy)/2.
                Shot(cam, outDir, "showcase-s1-material-fields",
                    15f, 9f, 13.5f);
                Shot(cam, outDir, "showcase-s2-transitions-corners",
                    16f, 49f, 14f);
                Shot(cam, outDir, "showcase-s3-road-hierarchy",
                    13f, 87f, 11.5f);
                Shot(cam, outDir, "showcase-s4-water-chain",
                    12f, 127f, 11f);
                Shot(cam, outDir, "showcase-s5-slope-foundations",
                    13f, 167f, 11.5f);
                Shot(cam, outDir, "showcase-s6-telegraph-board",
                    26f, 205f, 17f);
                Shot(cam, outDir, "showcase-s2-detail-junction",
                    24f, 47f, 6f);
                Shot(cam, outDir, "showcase-s6-detail-corruption",
                    45f, 205f, 6f);
                EditorApplication.Exit(0);
            }
            catch (Exception e)
            {
                Debug.LogError("[Showcase] FAILED: " + e);
                EditorApplication.Exit(1);
            }
        }

        private static void Shot(Camera cam, string outDir,
            string id, float focusX, float focusY, float ortho)
        {
            Vec2 render = IsoMath.GroundToRender(
                new Vec2(focusX, focusY), 0f);
            cam.orthographicSize = ortho;
            cam.transform.position = new Vector3(
                render.X, render.Y + 1.2f, -10f);
            string path = Path.Combine(outDir,
                id + "__candidate.png");
            int magenta = RenderToPng(cam, path, 2400, 1080);
            int active, merged;
            CountRenderers(out active, out merged);
            WriteSidecar(path, id, focusX, focusY, 0f, ortho,
                1.2f, 0f, 0f, active, merged, magenta,
                "showcase board, candidate not final");
            Debug.Log("[Showcase] " + id + " -> " + path
                + " magenta=" + magenta);
        }

        // ---- showcase helpers (fix round) ----

        private static void PlaceBand(string name, float gx, float gy,
                                      float band, int sorting)
        {
            Sprite sprite = ProductionArt.Ground256(name);
            if (sprite == null)
            {
                _missing++;
                Debug.LogWarning("[Showcase] missing sprite " + name);
                return;
            }
            var go = new GameObject("show_" + name);
            go.transform.SetParent(_showRoot, false);
            Vec2 c = IsoMath.GroundToRender(
                new Vec2(gx + 0.5f, gy + 0.5f), band);
            go.transform.position = new Vector3(c.X, c.Y, 0f);
            var sr = go.AddComponent<SpriteRenderer>();
            sr.sprite = sprite;
            sr.sortingOrder = sorting;
            _placed++;
        }

        private static void PlaceFieldBand(
            Dictionary<long, int> field, int defaultMaterial,
            float band, int sorting)
        {
            Func<int, int, int> materialAt = delegate(int x, int y)
            {
                int m;
                return field.TryGetValue(Key(x, y), out m)
                    ? m : defaultMaterial;
            };
            foreach (KeyValuePair<long, int> cell in field)
            {
                int gx = (int)(cell.Key >> 32) - 512;
                int gy = (int)(cell.Key & 0xffffffff) - 512;
                var plan = GroundField.Resolve(gx, gy, "tile_grass",
                    cell.Value, materialAt, null);
                bool flipX = false, flipY = false;
                string name = plan.Transition256;
                if (ProductionArt.Ground256(name) == null)
                {
                    name = plan.Canonical256;
                    flipX = plan.FlipX; flipY = plan.FlipY;
                }
                if (ProductionArt.Ground256(name) == null)
                {
                    name = plan.Base256; flipX = flipY = false;
                }
                if (ProductionArt.Ground256(name) == null)
                    name = plan.Base256A;
                if (band == 0f)
                    Place(name, gx, gy, sorting, flipX, flipY);
                else
                    PlaceBand(name, gx, gy, band, sorting);
                if (plan.Overlay256 != null
                    && ProductionArt.Ground256(plan.Overlay256)
                        != null)
                    PlaceBand(plan.Overlay256, gx, gy, band,
                              sorting + 1);
            }
        }

        private static Material _flatMat;
        private static void FlatQuad(Vector3 a, Vector3 b,
            Vector3 c, Vector3 d, Color color, int sorting)
        {
            if (_flatMat == null)
                _flatMat = new Material(
                    Shader.Find("Sprites/Default"));
            var go = new GameObject("show_flat");
            go.transform.SetParent(_showRoot, false);
            var mesh = new Mesh();
            mesh.vertices = new[] { a, b, c, d };
            mesh.triangles = new[] { 0, 1, 2, 0, 2, 3 };
            mesh.colors = new[] { color, color, color, color };
            mesh.RecalculateBounds();
            go.AddComponent<MeshFilter>().mesh = mesh;
            var mr = go.AddComponent<MeshRenderer>();
            mr.sharedMaterial = _flatMat;
            mr.sortingOrder = sorting;
            _placed++;
        }

        private static Vector3 R(float gx, float gy, float band,
                                 float lift = 0f)
        {
            Vec2 v = IsoMath.GroundToRender(new Vec2(gx, gy), band);
            return new Vector3(v.X, v.Y + lift, 0f);
        }

        // Flat diamond over a ground rect (shadow / foundation).
        private static void FlatDiamond(float x, float y, float w,
            float h, float band, Color color, int sorting)
        {
            FlatQuad(R(x, y, band), R(x + w, y, band),
                     R(x + w, y + h, band), R(x, y + h, band),
                     color, sorting);
        }

        // Vertical face along a ground edge (cliff / riser /
        // foundation wall), neutral strata bands.
        private static void WallFace(float x0, float y0, float x1,
            float y1, float band, float height, Color top,
            int sorting)
        {
            Color mid = top * 0.82f; mid.a = top.a;
            Color low = top * 0.64f; low.a = top.a;
            float h1 = height * 0.45f, h2 = height * 0.78f;
            FlatQuad(R(x0, y0, band), R(x1, y1, band),
                     R(x1, y1, band, h1), R(x0, y0, band, h1),
                     low, sorting);
            FlatQuad(R(x0, y0, band, h1), R(x1, y1, band, h1),
                     R(x1, y1, band, h2), R(x0, y0, band, h2),
                     mid, sorting);
            FlatQuad(R(x0, y0, band, h2), R(x1, y1, band, h2),
                     R(x1, y1, band, height),
                     R(x0, y0, band, height), top, sorting);
        }

        private static readonly Dictionary<string, Sprite> _shapes =
            new Dictionary<string, Sprite>();
        private static Sprite ShapeSprite(string kind)
        {
            Sprite cached;
            if (_shapes.TryGetValue(kind, out cached)) return cached;
            const int n = 256;
            var tex = new Texture2D(n, n, TextureFormat.RGBA32,
                                    false);
            for (int py = 0; py < n; py++)
            for (int px = 0; px < n; px++)
            {
                float u = (px + 0.5f) / n * 2f - 1f;
                float v = (py + 0.5f) / n * 2f - 1f;
                // Ground-space coords of the diamond sprite:
                // render (u, v/2) -> ground (u/2+v/2... ) use
                // gx = u/2 + v/2, gy = v/2 - u/2 scaled.
                float gx = (u + v) * 0.5f, gy = (v - u) * 0.5f;
                float r = Mathf.Sqrt(gx * gx + gy * gy) * 2f;
                Color col = new Color(0, 0, 0, 0);
                bool inside = false, rim = false;
                if (kind == "circle")
                { inside = r < 0.92f; rim = r > 0.80f; }
                else if (kind == "ring")
                { inside = r > 0.55f && r < 0.92f; rim = r > 0.80f; }
                else if (kind == "cone")
                {
                    float ang = Mathf.Atan2(gy, gx);
                    inside = r < 1.05f && Mathf.Abs(ang) < 0.62f;
                    rim = inside && (r > 0.92f
                        || Mathf.Abs(ang) > 0.52f);
                }
                else if (kind == "line")
                {
                    inside = gx > -0.05f && gx < 1.0f
                        && Mathf.Abs(gy) < 0.20f;
                    rim = inside && (Mathf.Abs(gy) > 0.14f
                        || gx > 0.9f);
                }
                else if (kind == "silhouette")
                {
                    // Actor silhouette: body ellipse + head,
                    // in sprite space (u right, v up).
                    float body = (u * u) / 0.10f
                        + Mathf.Pow(v + 0.25f, 2f) / 0.42f;
                    float head = u * u
                        + Mathf.Pow(v - 0.62f, 2f);
                    inside = body < 1f || head < 0.09f;
                    col = inside
                        ? new Color(0.10f, 0.10f, 0.11f, 0.92f)
                        : col;
                    tex.SetPixel(px, py, col);
                    continue;
                }
                if (inside)
                    col = rim
                        ? new Color(0.95f, 0.25f, 0.10f, 0.85f)
                        : new Color(0.90f, 0.30f, 0.12f, 0.38f);
                tex.SetPixel(px, py, col);
            }
            tex.filterMode = FilterMode.Point;
            tex.Apply();
            Sprite sprite = Sprite.Create(tex,
                new Rect(0, 0, n, n), new Vector2(0.5f, 0.5f),
                128f);
            _shapes[kind] = sprite;
            return sprite;
        }

        private static void PlaceShape(string kind, float gx,
            float gy, float band, int sorting, float scale)
        {
            var go = new GameObject("show_shape_" + kind);
            go.transform.SetParent(_showRoot, false);
            Vec2 c = IsoMath.GroundToRender(new Vec2(gx, gy), band);
            float lift = kind == "silhouette" ? 0.62f * scale : 0f;
            go.transform.position = new Vector3(c.X, c.Y + lift, 0f);
            go.transform.localScale =
                new Vector3(scale, scale, 1f);
            var sr = go.AddComponent<SpriteRenderer>();
            sr.sprite = ShapeSprite(kind);
            sr.sortingOrder = sorting;
            _placed++;
        }

        private static void ActorSilhouette(float gx, float gy,
                                            float band, int sorting)
        {
            // Neutral contact shadow + dark actor silhouette:
            // the value-read test subject for S1/S5/S6.
            FlatDiamond(gx - 0.42f, gy - 0.42f, 0.84f, 0.84f,
                band, new Color(0.035f, 0.03f, 0.026f, 0.40f),
                sorting);
            PlaceShape("silhouette", gx, gy, band, sorting + 1,
                       1.15f);
        }

        private static float SegDist(float px, float py,
            float ax, float ay, float bx, float by)
        {
            float dx = bx - ax, dy = by - ay;
            float t = Mathf.Clamp01(
                ((px - ax) * dx + (py - ay) * dy)
                / (dx * dx + dy * dy));
            float ex = ax + dx * t - px, ey = ay + dy * t - py;
            return Mathf.Sqrt(ex * ex + ey * ey);
        }

        // S1: six 8x8 material fields, grass gutters, scale
        // silhouette (spec-true; repetition read).
        private static void BuildS1(int ox, int oy)
        {
            var field = new Dictionary<long, int>();
            Block(field, ox, oy, 30, 19, GroundField.Grass);
            Block(field, ox + 1, oy + 10, 8, 8, GroundField.Dirt);
            Block(field, ox + 11, oy + 10, 8, 8,
                GroundField.Cobble);
            Block(field, ox + 21, oy + 10, 8, 8,
                GroundField.Marble);
            Block(field, ox + 1, oy + 1, 8, 8, GroundField.Rock);
            Block(field, ox + 11, oy + 1, 8, 8, GroundField.Ash);
            Block(field, ox + 21, oy + 1, 8, 8,
                GroundField.Corrupted);
            PlaceField(field, GroundField.Grass);
            ActorSilhouette(ox + 15f, oy + 9.5f, 0f, -980);
        }

        // S2: spec board - grass-dirt straight/convex/concave/
        // pinch/T, dirt-cobble, grass-packed-cobble chain,
        // water bank chain, marble-cracked, corruption-
        // cleansed, three-material junction. All resolved
        // through GroundField boundary ownership.
        private static void BuildS2(int ox, int oy)
        {
            var field = new Dictionary<long, int>();
            Block(field, ox, oy, 32, 20, GroundField.Grass);
            // Dirt block: notch (concave), protrusion (convex/
            // pinch), T stem south.
            Block(field, ox + 2, oy + 13, 7, 5, GroundField.Dirt);
            field[Key(ox + 5, oy + 15)] = GroundField.Grass;
            Block(field, ox + 5, oy + 11, 2, 2, GroundField.Dirt);
            field[Key(ox + 10, oy + 12)] = GroundField.Dirt;
            // Dirt-cobble boundary + cobble plaza.
            Block(field, ox + 12, oy + 13, 7, 5,
                GroundField.Cobble);
            Block(field, ox + 12, oy + 12, 7, 1, GroundField.Dirt);
            // Grass-packed-cobble chain: cobble inset in packed.
            Block(field, ox + 22, oy + 12, 8, 6,
                GroundField.Packed);
            Block(field, ox + 24, oy + 14, 4, 3,
                GroundField.Cobble);
            // Water bank chain grass-silt-shallow-deep.
            Block(field, ox + 2, oy + 2, 1, 7, GroundField.Silt);
            Block(field, ox + 3, oy + 2, 1, 7,
                GroundField.WaterShallow);
            Block(field, ox + 4, oy + 2, 3, 7,
                GroundField.WaterDeep);
            Block(field, ox + 7, oy + 2, 1, 7,
                GroundField.WaterShallow);
            Block(field, ox + 8, oy + 2, 1, 7, GroundField.Silt);
            // Marble with cracked inset + cobble apron south.
            Block(field, ox + 11, oy + 3, 6, 6,
                GroundField.Marble);
            Block(field, ox + 13, oy + 5, 3, 2,
                GroundField.MarbleCracked);
            Block(field, ox + 11, oy + 2, 6, 1,
                GroundField.Cobble);
            // Corruption with cleansed inset.
            Block(field, ox + 19, oy + 3, 6, 6,
                GroundField.Corrupted);
            Block(field, ox + 21, oy + 5, 3, 2,
                GroundField.Cleansed);
            // Three-material junction: dirt / cobble / marble
            // meeting at one corner (dominant-foreign read).
            Block(field, ox + 27, oy + 6, 3, 3, GroundField.Dirt);
            Block(field, ox + 27, oy + 3, 3, 3,
                GroundField.Cobble);
            Block(field, ox + 30, oy + 3, 2, 6,
                GroundField.Marble);
            PlaceField(field, GroundField.Grass);
        }

        // S3: bent road ribbons by class + flared junction,
        // material field (in-game read), directional pieces
        // row kept for placement read.
        private static void BuildS3(int ox, int oy)
        {
            var field = new Dictionary<long, int>();
            for (int x = 0; x < 26; x++)
            for (int y = 0; y < 16; y++)
            {
                float px = ox + x + 0.5f, py = oy + y + 0.5f;
                int material = GroundField.Grass;
                // Regional: bent ribbon west->north-east.
                float dReg = Mathf.Min(
                    SegDist(px, py, ox, oy + 12, ox + 12, oy + 10),
                    SegDist(px, py, ox + 12, oy + 10,
                            ox + 26, oy + 13));
                // Local: bent ribbon joining at the junction,
                // flared near it.
                float dLoc = Mathf.Min(
                    SegDist(px, py, ox + 2, oy, ox + 9, oy + 6),
                    SegDist(px, py, ox + 9, oy + 6,
                            ox + 12, oy + 10));
                float jdx = px - (ox + 12), jdy = py - (oy + 10);
                float flare = Mathf.Max(0f, 1.6f
                    - Mathf.Sqrt(jdx * jdx + jdy * jdy));
                float dDes = SegDist(px, py, ox + 16, oy,
                                     ox + 22, oy + 9);
                float dSvc = SegDist(px, py, ox + 20, oy + 15,
                                     ox + 25, oy + 8);
                if (dSvc < 0.8f) material = GroundField.RoadService;
                if (dDes < 0.7f) material = GroundField.RoadDesire;
                if (dLoc < 1.0f + flare * 0.8f)
                    material = GroundField.RoadLocal;
                if (dReg < 1.3f + flare * 0.6f)
                    material = GroundField.RoadRegional;
                field[Key(ox + x, oy + y)] = material;
            }
            PlaceField(field, GroundField.Grass);
            string[] classes =
                { "regional", "local", "desire", "service" };
            for (int i = 0; i < classes.Length; i++)
            {
                string c = classes[i];
                int y = oy + 1;
                int x = ox + 1 + i * 6;
                Place("road_" + c + "_straight_se_a", x, y, -990);
                Place("road_" + c + "_corner_es", x + 1, y, -990);
                Place("road_" + c + "_straight_sw_a", x + 1,
                      y - 1, -990);
                Place("road_" + c + "_cross", x + 3, y, -990);
                Place("road_" + c + "_end_e", x + 4, y, -990);
            }
        }

        // S4: bent channel grass-silt-shallow-deep, ford
        // crossing, irregular marsh blob.
        private static void BuildS4(int ox, int oy)
        {
            var field = new Dictionary<long, int>();
            for (int x = 0; x < 24; x++)
            for (int y = 0; y < 16; y++)
            {
                float px = ox + x + 0.5f, py = oy + y + 0.5f;
                float dChan = Mathf.Min(
                    SegDist(px, py, ox + 8, oy, ox + 11, oy + 8),
                    SegDist(px, py, ox + 11, oy + 8,
                            ox + 9, oy + 16));
                int material = GroundField.Grass;
                if (dChan < 2.6f) material = GroundField.Silt;
                if (dChan < 1.8f)
                    material = GroundField.WaterShallow;
                if (dChan < 1.1f) material = GroundField.WaterDeep;
                // Ford gravel crossing band.
                if (Mathf.Abs(py - (oy + 7.5f)) < 1.1f
                    && dChan < 3.4f)
                    material = GroundField.FordGravel;
                // Irregular marsh blob east.
                float mx = (px - (ox + 19)) / 3.4f;
                float my = (py - (oy + 11)) / 2.6f;
                float wob = VisualKeyMap.PatchNoise(
                    px, py, 4f, 55);
                if (mx * mx + my * my < 0.55f + wob * 0.55f)
                    material = GroundField.MarshPool;
                field[Key(ox + x, oy + y)] = material;
            }
            PlaceField(field, GroundField.Grass);
        }

        // S5: real height board - raised terrace (band 1) with
        // cliff faces, slope skirt foot, stair run, house/
        // stall/wall/shrine foundations + threshold + neutral
        // contact shadows, behind/in-front sorting lane.
        private static void BuildS5(int ox, int oy)
        {
            var lower = new Dictionary<long, int>();
            Block(lower, ox, oy, 26, 16, GroundField.Grass);
            Block(lower, ox + 16, oy + 1, 9, 6,
                GroundField.Cobble);
            Block(lower, ox + 16, oy + 9, 9, 6,
                GroundField.Packed);
            PlaceField(lower, GroundField.Grass);
            // Raised terrace west, band 1 (render offset up).
            var upper = new Dictionary<long, int>();
            Block(upper, ox + 1, oy + 8, 11, 7, GroundField.Dirt);
            Block(upper, ox + 3, oy + 10, 5, 3,
                GroundField.Marble);
            Block(upper, ox + 8, oy + 12, 3, 2,
                GroundField.Grass);
            PlaceFieldBand(upper, GroundField.Grass, 1f, -940);
            float cliffH = 0.85f; // one band lift
            // Cliff faces on the terrace SE/SW front edges.
            WallFace(ox + 12, oy + 8, ox + 12, oy + 15, 0f,
                     cliffH, new Color(0.13f, 0.12f, 0.10f),
                     -930);
            WallFace(ox + 1, oy + 8, ox + 12, oy + 8, 0f,
                     cliffH, new Color(0.11f, 0.10f, 0.09f),
                     -930);
            // Slope skirt foot along the south cliff base.
            for (int i = 0; i < 5; i++)
                Place("slope_skirt_edge_se", ox + 2 + i * 2,
                      oy + 7, -935);
            Place("cliff_trim_edge_se", ox + 12, oy + 10, -935);
            Place("cliff_trim_corner_s", ox + 12, oy + 8, -935);
            // Stair run up the east cliff: 4 treads + risers.
            for (int i = 0; i < 4; i++)
            {
                float sx = ox + 12 + (3 - i) * 0.55f;
                float sy = oy + 11f;
                float lift = cliffH * (i + 1) / 4f;
                FlatQuad(R(sx, sy, 0f, lift),
                         R(sx + 0.55f, sy, 0f, lift),
                         R(sx + 0.55f, sy + 2f, 0f, lift),
                         R(sx, sy + 2f, 0f, lift),
                         new Color(0.30f, 0.28f, 0.25f), -925);
                WallFace(sx, sy, sx, sy + 2f, 0f, lift,
                         new Color(0.24f, 0.22f, 0.20f), -926);
            }
            Place("terrace_steps_edge_se", ox + 13, oy + 13, -935);
            // Foundations: house (cobble), stall (packed),
            // wall, shrine (marble) + thresholds + shadows.
            Foundation(ox + 17, oy + 3, 4f, 2.4f,
                       "foundation_apron_stone");
            Foundation(ox + 17, oy + 11, 3.4f, 2f,
                       "foundation_apron_packed");
            Foundation(ox + 22, oy + 11, 2.2f, 2.2f,
                       "foundation_apron_stone_inset");
            WallFace(ox + 17, oy + 8.2f, ox + 24, oy + 8.2f, 0f,
                     0.5f, new Color(0.26f, 0.24f, 0.22f), -920);
            Place("threshold_slab", ox + 19, oy + 2, -918);
            Place("threshold_slab", ox + 18, oy + 10, -918);
            Place("contact_shadow_l", ox + 23, oy + 4, -918);
            Place("contact_shadow_m", ox + 23, oy + 12, -918);
            // Sorting lane: silhouette behind the wall (north)
            // and in front (south), same wall height.
            ActorSilhouette(ox + 19f, oy + 9.2f, 0f, -915);
            ActorSilhouette(ox + 21.5f, oy + 7.2f, 0f, -910);
            ActorSilhouette(ox + 6f, oy + 12f, 1f, -905);
        }

        private static void Foundation(float x, float y, float w,
                                       float h, string apron)
        {
            // Neutral contact shadow, stone plinth face, apron.
            FlatDiamond(x - 0.18f, y - 0.18f, w + 0.36f,
                        h + 0.36f, 0f,
                        new Color(0.035f, 0.03f, 0.026f, 0.38f),
                        -922);
            WallFace(x, y, x + w, y, 0f, 0.34f,
                     new Color(0.28f, 0.26f, 0.24f), -921);
            WallFace(x + w, y, x + w, y + h, 0f, 0.34f,
                     new Color(0.23f, 0.21f, 0.19f), -921);
            FlatDiamond(x, y, w, h, 0f,
                        new Color(0.22f, 0.21f, 0.19f, 0.55f),
                        -920);
            Place(apron, (int)x + 1, (int)y, -919);
        }

        // S6: combat-quiet telegraph board - circle/cone/line/
        // ring over grass, ash, cobble, corruption-rim arenas
        // with actor silhouettes + neutral shadows.
        private static void BuildS6(int ox, int oy)
        {
            int[] arenaMats =
            {
                GroundField.Grass, GroundField.Ash,
                GroundField.Cobble, GroundField.Corrupted,
            };
            string[] shapes = { "circle", "cone", "line", "ring" };
            for (int a = 0; a < 4; a++)
            {
                int ax = ox + a * 13;
                var field = new Dictionary<long, int>();
                Block(field, ax, oy, 12, 12, arenaMats[a]);
                if (a == 3)
                {
                    // Corruption rim, cleansed centre.
                    Block(field, ax + 3, oy + 3, 6, 6,
                          GroundField.Cleansed);
                }
                if (a == 1)
                    Block(field, ax + 8, oy + 8, 3, 3,
                          GroundField.Dirt);
                PlaceField(field, arenaMats[a]);
                float cx = ax + 6f, cy = oy + 6f;
                PlaceShape(shapes[a], cx, cy, 0f, -900, 5.2f);
                // Second shape small, opposite corner read.
                PlaceShape(shapes[(a + 1) % 4], ax + 3f, oy + 9f,
                           0f, -900, 3.0f);
                ActorSilhouette(cx + 1.6f, cy - 1.2f, 0f, -890);
                ActorSilhouette(cx - 2.2f, cy + 1.8f, 0f, -890);
            }
        }

        // ---- shared capture helpers ----

        private static void CountRenderers(out int active,
                                           out int merged)
        {
            active = 0; merged = 0;
            foreach (Renderer r in
                UnityEngine.Object.FindObjectsByType<Renderer>(
                    FindObjectsSortMode.None))
            {
                if (!r.gameObject.activeInHierarchy) continue;
                active++;
                if (r.gameObject.name.StartsWith("ground_merged_"))
                    merged++;
            }
        }

        private static void WriteSidecar(string pngPath, string id,
            float focusX, float focusY, float band, float ortho,
            float camLift, float elyraX, float elyraY,
            int active, int merged, int magenta, string note)
        {
            string json = "{\n"
                + "  \"id\": \"" + id + "\",\n"
                + "  \"label\": \"candidate-not-final\",\n"
                + "  \"tool\": \"GroundOverhaulScreenshot fix-round 2026-12-27\",\n"
                + "  \"focus\": [" + focusX + ", " + focusY + "],\n"
                + "  \"band\": " + band + ",\n"
                + "  \"ortho\": " + ortho + ",\n"
                + "  \"camLift\": " + camLift + ",\n"
                + "  \"resolution\": [2400, 1080],\n"
                + "  \"elyra\": [" + elyraX + ", " + elyraY + "],\n"
                + "  \"activeRenderers\": " + active + ",\n"
                + "  \"mergedGroundRenderers\": " + merged + ",\n"
                + "  \"groundGroupsTotal\": "
                + GreyboxLevelBuilder.LastGroundGroupCount + ",\n"
                + "  \"groundQuads\": "
                + GreyboxLevelBuilder.LastGroundQuadCount + ",\n"
                + "  \"magentaPixels\": " + magenta + ",\n"
                + "  \"showcasePlaced\": " + _placed + ",\n"
                + "  \"showcaseMissing\": " + _missing + ",\n"
                + "  \"note\": \"" + note + "\"\n}\n";
            File.WriteAllText(
                Path.ChangeExtension(pngPath, ".json"), json);
        }

        private static int RenderToPng(Camera cam, string path,
                                        int w, int h)
        {
            cam.aspect = (float)w / h;
            var rt = new RenderTexture(w, h, 24,
                RenderTextureFormat.ARGB32);
            cam.targetTexture = rt;
            cam.Render();
            RenderTexture.active = rt;
            var tex = new Texture2D(w, h, TextureFormat.RGB24,
                false);
            tex.ReadPixels(new Rect(0, 0, w, h), 0, 0);
            tex.Apply();
            RenderTexture.active = null;
            cam.targetTexture = null;
            Directory.CreateDirectory(Path.GetDirectoryName(path));
            File.WriteAllBytes(path, tex.EncodeToPNG());
            int magenta = 0;
            Color32[] pixels = tex.GetPixels32();
            foreach (Color32 px in pixels)
                if (px.r > 200 && px.g < 70 && px.b > 200)
                    magenta++;
            return magenta;
        }

        private static MonoBehaviour InstallView(string typeName)
        {
            Type type = FindType(typeName);
            if (type == null)
                throw new InvalidOperationException(
                    typeName + " type not found");
            var go = new GameObject(type.Name);
            MonoBehaviour view =
                go.AddComponent(type) as MonoBehaviour;
            InvokePrivate(view, "Awake");
            return view;
        }

        private static MonoBehaviour FindBehaviour(string typeName)
        {
            foreach (MonoBehaviour b in
                UnityEngine.Object.FindObjectsByType<MonoBehaviour>(
                    FindObjectsSortMode.None))
                if (b.GetType().Name == typeName) return b;
            return null;
        }

        private static Type FindType(string fullName)
        {
            foreach (Assembly a in
                AppDomain.CurrentDomain.GetAssemblies())
            {
                Type t = a.GetType(fullName);
                if (t != null) return t;
            }
            return null;
        }

        private static void InvokePrivate(MonoBehaviour target,
                                          string method)
        {
            MethodInfo m = target.GetType().GetMethod(method,
                BindingFlags.Instance | BindingFlags.NonPublic);
            if (m != null) m.Invoke(target, null);
        }

        private static void SettleStreaming()
        {
            StreamingDirector director =
                UnityEngine.Object.FindFirstObjectByType
                    <StreamingDirector>();
            if (director == null) return;
            if (director.Manager == null)
                InvokePrivate(director, "Awake");
            GameObject worldRoot = GameObject.Find("GreyboxWorld");
            LevelDef level = WestMapLevel.Build();
            var cells = CellPartition.Partition(level, 32f);
            director.SetLoader(new WestCellLoader(cells,
                worldRoot != null ? worldRoot.transform : null,
                level.Zones));
            MethodInfo tickOnce = typeof(StreamingDirector)
                .GetMethod("TickOnce", BindingFlags.Instance
                    | BindingFlags.NonPublic);
            FieldInfo simTime = typeof(StreamingDirector).GetField(
                "_simTime", BindingFlags.Instance
                    | BindingFlags.NonPublic);
            for (int i = 0; i < 1200; i++)
            {
                simTime.SetValue(director,
                    (float)simTime.GetValue(director)
                    + ElyraMetrics.SimStep);
                tickOnce.Invoke(director, null);
                if (i > 180 && director.CurrentCellReady) break;
            }
        }

        private static string ArgValue(string key)
        {
            string[] args = Environment.GetCommandLineArgs();
            for (int i = 0; i + 1 < args.Length; i++)
                if (args[i] == key) return args[i + 1];
            return null;
        }
    }
}
