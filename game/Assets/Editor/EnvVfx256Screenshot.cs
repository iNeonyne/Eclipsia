using System;
using System.Collections.Generic;
using System.IO;
using System.Reflection;
using Eclipsia.Core;
using Eclipsia.Gameplay;
using Eclipsia.Gameplay.Environment;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;

namespace Eclipsia.Editor
{
    /// <summary>
    /// Real Unity capture + proof for the env/VFX 256 integration
    /// (Docs/CH1-ENV-VFX-256-INTEGRATION.md): Aldenmere shelf
    /// marble cover, millrace animated water, Briarford gate
    /// banner pair + ambient. Asserts EnvVfx256.Validate, placed
    /// nodes with sprites, HD banner suppression and a live
    /// telegraph frame. Scene never saved. Candidate only -
    /// maker capture, not independent QC, not final.
    ///   Unity -batchmode -quit -projectPath . \
    ///     -executeMethod Eclipsia.Editor.EnvVfx256Screenshot.Capture \
    ///     -stage shelf|millrace|banner -screenshotPath /abs.png
    /// </summary>
    public static class EnvVfx256Screenshot
    {
        public static void Capture()
        {
            string stage = ArgValue("-stage") ?? "shelf";
            string outPath = ArgValue("-screenshotPath");
            if (string.IsNullOrEmpty(outPath))
                outPath = Path.Combine(Application.dataPath, "..",
                    "Docs", "env-vfx-256-unity-" + stage + ".png");
            outPath = Path.GetFullPath(outPath);
            try
            {
                List<string> errors = EnvVfx256.Validate();
                for (int i = 0; i < errors.Count; i++)
                    Debug.LogError("[EnvVfx256] validate: "
                        + errors[i]);
                if (errors.Count > 0)
                    throw new InvalidOperationException(
                        "validate failed: " + errors.Count);
                Debug.Log("[EnvVfx256] validate PASS ("
                    + EnvVfx256.Placements.Length + " placements)");

                EditorSceneManager.OpenScene(
                    "Assets/Scenes/GreyboxGate1A.unity",
                    OpenSceneMode.Single);
                MonoBehaviour bootstrap =
                    FindBehaviour("GreyboxBootstrap");
                if (bootstrap == null)
                    throw new InvalidOperationException(
                        "GreyboxBootstrap not found");
                InvokePrivate(bootstrap, "Awake");
                MonoBehaviour candidate =
                    FindBehaviour("CandidateIntegrationView");
                if (candidate != null)
                    InvokePrivate(candidate, "Awake");

                // Edit-mode: RuntimeInitializeOnLoadMethod does
                // not fire, so install views explicitly (play
                // mode self-installs via AutoInstall).
                InstallView("Eclipsia.Presentation.CityWorld256View");
                Type viewType = FindType(
                    "Eclipsia.Presentation.Environment"
                    + ".EnvVfx256View");
                if (viewType == null)
                    throw new InvalidOperationException(
                        "EnvVfx256View type not found");
                viewType.GetField("ForceVisible",
                    BindingFlags.Public | BindingFlags.Static)
                    .SetValue(null, true);
                var viewGo = new GameObject("EnvVfx256");
                MonoBehaviour view =
                    viewGo.AddComponent(viewType) as MonoBehaviour;
                InvokePrivate(view, "Awake");
                InvokePrivate(view, "Update");
                InvokePrivate(view, "LateUpdate");

                Vec2 focus; Vec2 elyraAt; float ortho;
                float band = 0f;
                switch (stage)
                {
                    case "millrace":
                        focus = new Vec2(-51.9f, -24f);
                        elyraAt = new Vec2(-49.5f, -26f);
                        ortho = 5.5f; break;
                    case "banner":
                        focus = new Vec2(42f, -21.5f);
                        elyraAt = new Vec2(42f, -24f);
                        ortho = 5.5f; break;
                    default: // shelf
                        focus = new Vec2(12f, 56f);
                        elyraAt = new Vec2(15f, 53.5f);
                        ortho = 5.2f; band = 1f; break;
                }
                ElyraController elyra =
                    UnityEngine.Object.FindFirstObjectByType
                        <ElyraController>();
                if (elyra != null) elyra.Teleport(elyraAt);
                SettleStreaming();
                InvokePrivate(view, "Update");
                InvokePrivate(view, "LateUpdate");

                AssertStage(stage);

                Camera cam = Camera.main;
                if (cam == null)
                    throw new InvalidOperationException(
                        "Camera.main missing after bootstrap");
                Vec2 render = IsoMath.GroundToRender(focus, band);
                cam.orthographic = true;
                cam.orthographicSize = ortho;
                cam.transform.position = new Vector3(render.X,
                    render.Y + 1.2f, -10f);
                cam.aspect = 2400f / 1080f;
                var rt = new RenderTexture(2400, 1080, 24,
                    RenderTextureFormat.ARGB32);
                cam.targetTexture = rt;
                cam.Render();
                RenderTexture.active = rt;
                var tex = new Texture2D(2400, 1080,
                    TextureFormat.RGB24, false);
                tex.ReadPixels(new Rect(0, 0, 2400, 1080), 0, 0);
                tex.Apply();
                RenderTexture.active = null;
                cam.targetTexture = null;
                Directory.CreateDirectory(
                    Path.GetDirectoryName(outPath));
                File.WriteAllBytes(outPath, tex.EncodeToPNG());
                Debug.Log("[EnvVfx256] Screenshot written: "
                    + outPath + " (2400x1080, stage=" + stage
                    + ", candidate not final)");
                EditorApplication.Exit(0);
            }
            catch (Exception e)
            {
                Debug.LogError("[EnvVfx256] Screenshot FAILED: "
                    + e);
                EditorApplication.Exit(1);
            }
        }

        private static void AssertStage(string stage)
        {
            int shelfMeshes = 0, water = 0, banners = 0;
            SpriteRenderer[] all =
                UnityEngine.Object
                    .FindObjectsByType<SpriteRenderer>(
                        FindObjectsSortMode.None);
            for (int i = 0; i < all.Length; i++)
            {
                string n = all[i].gameObject.name;
                if (n.StartsWith("env256_water_")
                    && all[i].sprite != null) water++;
                if (n.StartsWith("env256_banner_")
                    && all[i].sprite != null) banners++;
            }
            MeshRenderer[] meshes =
                UnityEngine.Object
                    .FindObjectsByType<MeshRenderer>(
                        FindObjectsSortMode.None);
            for (int i = 0; i < meshes.Length; i++)
                if (meshes[i].gameObject.name
                    .StartsWith("env256_shelf_mesh_"))
                    shelfMeshes++;
            // Ground overhaul (2026-12-27): shelf/water
            // overlays retired, GroundField paints both.
            if (shelfMeshes != 0)
                throw new InvalidOperationException(
                    "shelf overlay mesh returned: " + shelfMeshes);
            if (water != 0)
                throw new InvalidOperationException(
                    "water overlay cells returned: " + water);
            if (banners != 2)
                throw new InvalidOperationException(
                    "banner pair sprites: " + banners);
            GameObject hd = GameObject.Find(
                "banner_briar_gate_a_hd");
            if (hd != null && hd.activeSelf)
                throw new InvalidOperationException(
                    "HD banner not suppressed (double draw)");
            // Telegraph provider returns a real frame per tier.
            var tele = FindType(
                "Eclipsia.Presentation.Environment"
                + ".EnvVfx256View")
                .GetMethod("TelegraphSprite",
                    BindingFlags.Public | BindingFlags.Static);
            foreach (float radius in new[] { 1f, 1.8f, 3f })
            {
                object sprite = tele.Invoke(null,
                    new object[] { radius, 0.5f });
                if (sprite == null)
                    throw new InvalidOperationException(
                        "telegraph frame null at radius " + radius);
            }
            Debug.Log("[EnvVfx256] assert PASS stage=" + stage
                + " shelfMeshes=" + shelfMeshes + " water=" + water
                + " banners=" + banners);
        }

        private static void InstallView(string typeName)
        {
            Type t = FindType(typeName);
            if (t == null) return;
            var go = new GameObject(t.Name);
            MonoBehaviour view =
                go.AddComponent(t) as MonoBehaviour;
            InvokePrivate(view, "Awake");
            InvokePrivate(view, "Update");
            InvokePrivate(view, "LateUpdate");
        }

        private static void SettleStreaming()
        {
            // Same settle the level-placement capture uses:
            // pump the streaming director until cells activate.
            var director =
                UnityEngine.Object.FindFirstObjectByType
                    <Eclipsia.Gameplay.Streaming
                        .StreamingDirector>();
            if (director == null) return;
            if (director.Manager == null)
                InvokePrivate(director, "Awake");
            GameObject worldRoot = GameObject.Find("GreyboxWorld");
            var level = Eclipsia.Data.WestMapLevel.Build();
            var cells = Eclipsia.Data.CellPartition
                .Partition(level, 32f);
            director.SetLoader(
                new Eclipsia.Gameplay.Streaming.WestCellLoader(
                    cells,
                    worldRoot != null ? worldRoot.transform : null,
                    level.Zones));
            MethodInfo tickOnce = director.GetType().GetMethod(
                "TickOnce", BindingFlags.Instance
                    | BindingFlags.NonPublic);
            FieldInfo simTime = director.GetType().GetField(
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
            Debug.Log("[EnvVfx256] streaming settled: "
                + "currentCellReady=" + director.CurrentCellReady);
        }

        private static string ArgValue(string name)
        {
            string[] args = Environment.GetCommandLineArgs();
            for (int i = 0; i + 1 < args.Length; i++)
                if (args[i] == name) return args[i + 1];
            return null;
        }

        private static Type FindType(string fullName)
        {
            foreach (Assembly asm in
                AppDomain.CurrentDomain.GetAssemblies())
            {
                Type t = asm.GetType(fullName);
                if (t != null) return t;
            }
            return null;
        }

        private static MonoBehaviour FindBehaviour(string typeName)
        {
            MonoBehaviour[] all =
                UnityEngine.Object
                    .FindObjectsByType<MonoBehaviour>(
                        FindObjectsSortMode.None);
            for (int i = 0; i < all.Length; i++)
                if (all[i].GetType().Name == typeName)
                    return all[i];
            return null;
        }

        private static void InvokePrivate(MonoBehaviour target,
            string method)
        {
            MethodInfo m = target.GetType().GetMethod(method,
                BindingFlags.NonPublic | BindingFlags.Instance);
            if (m != null) m.Invoke(target, null);
        }
    }
}
