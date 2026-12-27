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
using UnityEngine;

namespace Eclipsia.Editor
{
    /// <summary>
    /// Real Unity capture + walk-test proof for the Ch1 city-world
    /// candidate integration in the actual game scene (Briarford
    /// houses/stalls/stream/ford, or Alba interior additions).
    /// Runs CityWorld256.Validate + WalkTest first and fails the
    /// capture if either fails. Scene never saved. Candidate only.
    ///   Unity -batchmode -quit -projectPath . \
    ///     -executeMethod Eclipsia.Editor.CityWorld256Screenshot.Capture \
    ///     -stage city|interior -screenshotPath /abs/path.png
    /// </summary>
    public static class CityWorld256Screenshot
    {
        public static void Capture()
        {
            string stage = ArgValue("-stage") ?? "city";
            string outPath = ArgValue("-screenshotPath");
            if (string.IsNullOrEmpty(outPath))
                outPath = Path.Combine(Application.dataPath, "..",
                    "Docs", "city-world-256-unity-" + stage + ".png");
            outPath = Path.GetFullPath(outPath);
            try
            {
                LevelDef level = WestMapLevel.Build();
                List<string> errors = CityWorld256.Validate(level);
                List<string> walk = CityWorld256.WalkTest(level);
                for (int i = 0; i < errors.Count; i++)
                    Debug.LogError("[CityWorld256] validate: " + errors[i]);
                for (int i = 0; i < walk.Count; i++)
                    Debug.LogError("[CityWorld256] walk-test: " + walk[i]);
                if (errors.Count > 0 || walk.Count > 0)
                    throw new InvalidOperationException(
                        "validate/walk-test failed: " + errors.Count
                        + " errors, " + walk.Count + " walk failures");
                Debug.Log("[CityWorld256] validate PASS, walk-test PASS ("
                    + CityWorld256.Placements.Length + " placements)");

                EditorSceneManager.OpenScene(
                    "Assets/Scenes/GreyboxGate1A.unity",
                    OpenSceneMode.Single);
                if (stage == "interior") ForceMealStage();

                MonoBehaviour bootstrap = FindBehaviour("GreyboxBootstrap");
                if (bootstrap == null)
                    throw new InvalidOperationException(
                        "GreyboxBootstrap not found");
                InvokePrivate(bootstrap, "Awake");
                MonoBehaviour candidate =
                    FindBehaviour("CandidateIntegrationView");
                if (candidate != null) InvokePrivate(candidate, "Awake");

                // Edit-mode: RuntimeInitializeOnLoadMethod does not
                // fire, so install our view explicitly (play mode
                // self-installs via AutoInstall).
                Type viewType = FindType(
                    "Eclipsia.Presentation.CityWorld256View");
                if (viewType == null)
                    throw new InvalidOperationException(
                        "CityWorld256View type not found");
                if (stage == "interior")
                    viewType.GetField("ForceInterior",
                        BindingFlags.Public | BindingFlags.Static)
                        .SetValue(null, true);
                var viewGo = new GameObject("CityWorld256");
                MonoBehaviour view =
                    viewGo.AddComponent(viewType) as MonoBehaviour;
                InvokePrivate(view, "Awake");
                InvokePrivate(view, "Update"); // register blockers

                ElyraController elyra =
                    UnityEngine.Object.FindFirstObjectByType
                        <ElyraController>();
                Vec2 focus = stage == "interior"
                    ? new Vec2(CityWorld256.AlbaX, CityWorld256.AlbaY)
                    : new Vec2(43f, -32f);
                if (elyra != null)
                    elyra.Teleport(new Vec2(focus.X - 1.2f,
                        focus.Y - 1.6f));
                SettleStreaming();
                InvokePrivate(view, "Update");

                Camera cam = Camera.main;
                if (cam == null)
                    throw new InvalidOperationException(
                        "Camera.main missing after bootstrap");
                Vec2 render = IsoMath.GroundToRender(focus, 0f);
                cam.orthographic = true;
                cam.orthographicSize = stage == "interior" ? 5.2f : 7.6f;
                cam.transform.position = new Vector3(render.X,
                    render.Y + 1.6f, -10f);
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

                int placed = 0, active = 0;
                SpriteRenderer[] renderers =
                    UnityEngine.Object.FindObjectsByType
                        <SpriteRenderer>(FindObjectsSortMode.None);
                for (int i = 0; i < renderers.Length; i++)
                {
                    if (!renderers[i].gameObject.name
                            .StartsWith("cw_")) continue;
                    placed++;
                    if (renderers[i].gameObject.activeInHierarchy
                        && renderers[i].sprite != null)
                        active++;
                }
                Debug.Log("[CityWorld256] Screenshot written: " + outPath
                    + " (2400x1080, stage=" + stage + ", cw nodes="
                    + placed + ", active=" + active
                    + ", candidate not final)");
                if (active < 20)
                    throw new InvalidOperationException(
                        "too few active cw nodes: " + active);
                EditorApplication.Exit(0);
            }
            catch (Exception e)
            {
                Debug.LogError("[CityWorld256] Screenshot FAILED: " + e);
                EditorApplication.Exit(1);
            }
        }

        private static MonoBehaviour FindBehaviour(string typeName)
        {
            MonoBehaviour[] all =
                UnityEngine.Object.FindObjectsByType<MonoBehaviour>(
                    FindObjectsSortMode.None);
            for (int i = 0; i < all.Length; i++)
                if (all[i].GetType().Name == typeName) return all[i];
            return null;
        }

        private static Type FindType(string fullName)
        {
            Assembly[] assemblies =
                AppDomain.CurrentDomain.GetAssemblies();
            for (int i = 0; i < assemblies.Length; i++)
            {
                Type t = assemblies[i].GetType(fullName);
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

        private static void ForceMealStage()
        {
            Type viewType = FindType(
                "Eclipsia.Presentation.CandidateIntegrationView");
            if (viewType == null) return;
            object stage = Enum.Parse(
                typeof(CandidateIntegration.AlbaStage), "Meal");
            viewType.GetField("ForcedStage",
                BindingFlags.Public | BindingFlags.Static)
                .SetValue(null, stage);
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
            Debug.Log("[CityWorld256] streaming settled: "
                + "currentCellReady=" + director.CurrentCellReady);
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
