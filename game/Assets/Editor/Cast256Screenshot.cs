using System;
using System.Collections.Generic;
using System.IO;
using Eclipsia.Gameplay;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;

namespace Eclipsia.Editor
{
    /// <summary>Real Unity capture of cast256 candidates staged
    /// in-engine at authored scales (S idle row + E attack row),
    /// plus Cast256SelfTests run. Capture-only staging, candidate
    /// not final, not level placement.
    ///   Unity -batchmode -quit -projectPath . -executeMethod
    ///     Eclipsia.Editor.Cast256Screenshot.Capture
    ///     -screenshotPath /abs/path/cast256-unity.png</summary>
    public static class Cast256Screenshot
    {
        public static void Capture()
        {
            string outPath = ArgValue("-screenshotPath")
                ?? Path.Combine(Application.dataPath, "..", "Docs",
                    "cast256-unity.png");
            outPath = Path.GetFullPath(outPath);
            try
            {
                EditorSceneManager.NewScene(
                    NewSceneSetup.EmptyScene, NewSceneMode.Single);
                var camGo = new GameObject("CaptureCamera");
                var cam = camGo.AddComponent<Camera>();
                cam.orthographic = true;
                cam.orthographicSize = 3.6f;
                cam.transform.position = new Vector3(0f, 0.4f, -10f);
                cam.backgroundColor = new Color(0.13f, 0.15f, 0.18f);
                cam.clearFlags = CameraClearFlags.SolidColor;
                // Two stages keep editor texture memory bounded
                // (17 uncompressed 4608x6144 sheets OOM the cell).
                string stage = ArgValue("-stage") ?? "a";
                string[] keys = stage == "b"
                    ? new[] { "enemy_swarm", "enemy_caster",
                        "enemy_bruiser", "boss_remnant", "cast_alba" }
                    : new[] { "cast_nia", "cast_maren",
                        "enemy_frontline", "enemy_rusher",
                        "enemy_shield" };
                for (int i = 0; i < keys.Length; i++)
                {
                    float x = -3.6f + i * 1.8f;
                    Place(keys[i], 0, 0, x, 0.9f, i);        // S idle
                    Place(keys[i], 2, 6, x, -2.9f, i);       // E attack
                    Sprite fx = ProductionArt.CharacterFxFrame(
                        keys[i], 2, 6);
                    if (fx != null)
                    {
                        var go = new GameObject("Fx_" + keys[i]);
                        go.transform.position =
                            new Vector3(x, -2.9f, 0f);
                        go.transform.localScale =
                            ProductionArt.CharacterScale(keys[i]);
                        var sr = go.AddComponent<SpriteRenderer>();
                        sr.sprite = fx; sr.sortingOrder = 20 + i;
                    }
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
                Debug.Log("[Cast256] Screenshot written: " + outPath
                    + " (2400x1080, candidate)");
                EditorApplication.Exit(0);
            }
            catch (Exception e)
            {
                Debug.LogError("[Cast256] FAILED: " + e);
                EditorApplication.Exit(1);
            }
        }

        public static void SelfTestOnly()
        {
            List<string> failures = Cast256SelfTests.RunAll();
            Debug.Log("[Cast256] self-tests failures=" + failures.Count
                + (failures.Count > 0
                    ? " " + string.Join("; ", failures.ToArray()) : ""));
            EditorApplication.Exit(failures.Count > 0 ? 2 : 0);
        }

        private static void Place(string key, int row, int col,
            float x, float y, int order)
        {
            Sprite s = ProductionArt.CharacterFrame(key, row, col);
            if (s == null) throw new InvalidOperationException(
                "missing cast256 cell " + key + " " + row + "," + col);
            var go = new GameObject("Cast256_" + key + "_" + row
                + "_" + col);
            go.transform.position = new Vector3(x, y, 0f);
            go.transform.localScale = ProductionArt.CharacterScale(key);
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
