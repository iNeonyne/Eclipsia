using System;
using System.IO;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;

namespace Eclipsia.Editor
{
    /// <summary>
    /// Real Unity capture of the Ch1 256-PPU pure-2D candidates
    /// (city/world + Alba interior) staged in-engine at declared world
    /// sizes. Capture-only staging, labelled candidate, not final and
    /// not placed in the authored level (integrator owns placement).
    ///   Unity -batchmode -quit -projectPath . \
    ///     -executeMethod Eclipsia.Editor.Art256Screenshot.Capture \
    ///     -screenshotPath /abs/path/ch1-256-unity-city.png -stage city|interior
    /// </summary>
    public static class Art256Screenshot
    {
        public static void Capture()
        {
            string stage = ArgValue("-stage") ?? "city";
            string outPath = ArgValue("-screenshotPath");
            if (string.IsNullOrEmpty(outPath))
                outPath = Path.Combine(Application.dataPath, "..",
                    "Docs", "ch1-256-unity-" + stage + ".png");
            outPath = Path.GetFullPath(outPath);
            try
            {
                EditorSceneManager.NewScene(
                    NewSceneSetup.EmptyScene, NewSceneMode.Single);
                var camGo = new GameObject("CaptureCamera");
                var cam = camGo.AddComponent<Camera>();
                cam.orthographic = true;
                cam.orthographicSize = 4.6f;
                cam.transform.position = new Vector3(0f, 2.2f, -10f);
                cam.backgroundColor = new Color(0.13f, 0.15f, 0.18f);
                cam.clearFlags = CameraClearFlags.SolidColor;

                if (stage == "interior")
                {
                    for (int ix = -4; ix <= 4; ix++)
                        for (int iy = -3; iy <= 3; iy++)
                            Place("TIL_Floorboards_256",
                                ix * 1.0f + iy * 1.0f, (iy - ix) * 0.5f - 1.2f,
                                -40 + iy - ix);
                    Place("ENV_AlbaHearth_256", -4.4f, -0.4f, 0);
                    Place("ENV_AlbaShelves_256", -1.7f, -0.4f, 0);
                    Place("ENV_AlbaTable_256", 1.2f, -1.5f, 4);
                    Place("ENV_AlbaBed_256", 4.3f, -0.7f, 2);
                }
                else
                {
                    for (int ix = -5; ix <= 5; ix++)
                        for (int iy = -4; iy <= 4; iy++)
                        {
                            string tile = (iy == 0 || iy == -1)
                                ? "TIL_DirtRoad_256" : "TIL_Grass_256";
                            Place(tile, ix * 1.0f + iy * 1.0f,
                                (iy - ix) * 0.5f - 1.6f, -40 + iy - ix);
                        }
                    Place("ENV_AncientTree_256", -6.2f, 0.2f, -2);
                    Place("ENV_BriarfordHouse_256", -3.6f, 0.0f, 0);
                    Place("ENV_AlbaHouse_256", 0.2f, 0.4f, -1);
                    Place("ENV_MarbleWallBroken_256", 3.4f, 0.6f, -2);
                    Place("ENV_NavyBanner_256", 5.6f, 0.2f, 0);
                    Place("ENV_MarketStall_256", -3.4f, -2.2f, 6);
                    Place("ENV_VillageWell_256", 0.4f, -2.4f, 7);
                    Place("ENV_VillageShrine_256", 3.9f, -2.1f, 6);
                }

                var rt = new RenderTexture(2400, 1080, 24,
                    RenderTextureFormat.ARGB32);
                cam.aspect = 2400f / 1080f;
                cam.targetTexture = rt;
                cam.Render();
                RenderTexture.active = rt;
                var tex = new Texture2D(2400, 1080,
                    TextureFormat.RGB24, false);
                tex.ReadPixels(new Rect(0, 0, 2400, 1080), 0, 0);
                tex.Apply();
                RenderTexture.active = null;
                cam.targetTexture = null;
                Directory.CreateDirectory(Path.GetDirectoryName(outPath));
                File.WriteAllBytes(outPath, tex.EncodeToPNG());
                Debug.Log("[Art256] Screenshot written: " + outPath
                    + " (2400x1080, stage=" + stage + ", candidate)");
                EditorApplication.Exit(0);
            }
            catch (Exception e)
            {
                Debug.LogError("[Art256] Screenshot FAILED: " + e);
                EditorApplication.Exit(1);
            }
        }

        private static void Place(string name, float x, float y, int order)
        {
            Sprite s = Resources.Load<Sprite>("Production256/" + name);
            if (s == null) throw new InvalidOperationException(
                "missing 256 candidate sprite " + name);
            var go = new GameObject("Art256_" + name);
            go.transform.position = new Vector3(x, y, 0f);
            var sr = go.AddComponent<SpriteRenderer>();
            sr.sprite = s;
            sr.sortingOrder = order;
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
