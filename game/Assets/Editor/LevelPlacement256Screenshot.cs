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
    /// Real Unity capture + proof for the 10 ready Production256
    /// level placements (Docs/CH1-LEVEL-PLACEMENT-256.md) in the
    /// actual game scene. Runs CityWorld256.Validate + WalkTest
    /// first, then asserts per stage: the 256 nodes are active
    /// with sprites, HD swap-in originals are suppressed (day) or
    /// restored (night), and the village-shrine blocker is in the
    /// live CollisionWorld. Scene never saved. Candidate only -
    /// maker capture, not independent QC, not final.
    ///   Unity -batchmode -quit -projectPath . \
    ///     -executeMethod Eclipsia.Editor.LevelPlacement256Screenshot.Capture \
    ///     -stage well|shrine|tree|wall|interior|night \
    ///     -screenshotPath /abs/path.png
    /// </summary>
    public static class LevelPlacement256Screenshot
    {
        public static void Capture()
        {
            string stage = ArgValue("-stage") ?? "well";
            string outPath = ArgValue("-screenshotPath");
            if (string.IsNullOrEmpty(outPath))
                outPath = Path.Combine(Application.dataPath, "..",
                    "Docs", "level-placement-256-unity-" + stage
                    + ".png");
            outPath = Path.GetFullPath(outPath);
            try
            {
                LevelDef level = WestMapLevel.Build();
                List<string> errors = CityWorld256.Validate(level);
                List<string> walk = CityWorld256.WalkTest(level);
                for (int i = 0; i < errors.Count; i++)
                    Debug.LogError("[Level256] validate: " + errors[i]);
                for (int i = 0; i < walk.Count; i++)
                    Debug.LogError("[Level256] walk-test: " + walk[i]);
                if (errors.Count > 0 || walk.Count > 0)
                    throw new InvalidOperationException(
                        "validate/walk-test failed: " + errors.Count
                        + " errors, " + walk.Count + " walk failures");
                Debug.Log("[Level256] validate PASS, walk-test PASS ("
                    + CityWorld256.Placements.Length + " placements)");

                EditorSceneManager.OpenScene(
                    "Assets/Scenes/GreyboxGate1A.unity",
                    OpenSceneMode.Single);
                if (stage == "interior") ForceStage("Meal");
                if (stage == "night") ForceStage("Night");

                MonoBehaviour bootstrap = FindBehaviour("GreyboxBootstrap");
                if (bootstrap == null)
                    throw new InvalidOperationException(
                        "GreyboxBootstrap not found");
                InvokePrivate(bootstrap, "Awake");
                MonoBehaviour candidate =
                    FindBehaviour("CandidateIntegrationView");
                if (candidate != null) InvokePrivate(candidate, "Awake");

                // Edit-mode: RuntimeInitializeOnLoadMethod does not
                // fire, so install the view explicitly (play mode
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

                Vec2 focus; Vec2 elyraAt; float ortho; float band = 0f;
                switch (stage)
                {
                    case "shrine":
                        focus = new Vec2(52.6f, -38.6f);
                        elyraAt = new Vec2(52.6f, -40.4f);
                        ortho = 5.5f; break;
                    case "tree":
                        focus = new Vec2(-19.6f, -27.6f);
                        elyraAt = new Vec2(-19.6f, -29.6f);
                        ortho = 6.5f; break;
                    case "wall":
                        // Frame broken-wall flank + plaza strip +
                        // shelf drop edge, Elyra on the plaza.
                        focus = new Vec2(10f, 53.8f);
                        elyraAt = new Vec2(15f, 52.9f);
                        ortho = 4.6f; band = 1f; break;
                    case "interior":
                    case "night":
                        focus = new Vec2(CityWorld256.AlbaX,
                            CityWorld256.AlbaY);
                        elyraAt = new Vec2(CityWorld256.AlbaX - 1.2f,
                            CityWorld256.AlbaY - 1.6f);
                        ortho = 5.2f; break;
                    default: // well
                        focus = new Vec2(40.1f, -27.7f);
                        elyraAt = new Vec2(40.1f, -29.5f);
                        ortho = 5.5f; break;
                }

                ElyraController elyra =
                    UnityEngine.Object.FindFirstObjectByType
                        <ElyraController>();
                if (elyra != null) elyra.Teleport(elyraAt);
                SettleStreaming();
                InvokePrivate(view, "Update");
                InvokePrivate(view, "LateUpdate"); // suppression

                AssertStage(stage, elyra);

                Camera cam = Camera.main;
                if (cam == null)
                    throw new InvalidOperationException(
                        "Camera.main missing after bootstrap");
                Vec2 render = IsoMath.GroundToRender(focus, band);
                cam.orthographic = true;
                cam.orthographicSize = ortho;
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
                Debug.Log("[Level256] Screenshot written: " + outPath
                    + " (2400x1080, stage=" + stage
                    + ", candidate not final)");
                EditorApplication.Exit(0);
            }
            catch (Exception e)
            {
                Debug.LogError("[Level256] Screenshot FAILED: " + e);
                EditorApplication.Exit(1);
            }
        }

        private static void AssertStage(string stage,
            ElyraController elyra)
        {
            // Village-shrine blocker live in CollisionWorld.
            if (elyra != null)
            {
                FieldInfo field = typeof(ElyraController).GetField(
                    "_collision",
                    BindingFlags.NonPublic | BindingFlags.Instance);
                var collision = field != null
                    ? field.GetValue(elyra) as CollisionWorld : null;
                if (collision == null
                    || collision.Find("cw_village_shrine") == null)
                    throw new InvalidOperationException(
                        "cw_village_shrine blocker not registered");
            }
            // HD village shrine suppressed in every stage.
            ExpectActive("cand_briar_village_shrine", false);
            ExpectActive("cw_village_shrine", true);
            ExpectActive("cw_well", true);
            ExpectActive("cw_ancient_tree", true);
            ExpectActive("cw_marble_wall_broken", true);
            // cw_marble_plaza strip retired 2026-12-27: shelf
            // ground is the GroundField field (GROUND-OVERHAUL).

            if (stage == "interior")
            {
                ExpectActive("cw_int_hearth", true);
                ExpectActive("cw_int_table", true);
                ExpectActive("cw_int_bed", true);
                ExpectActive("cw_int_shelves", true);
                ExpectActive("cw_int_floor_0_0", true);
                ExpectActive("cand_int_hearth", false);
                ExpectActive("cand_int_table", false);
                ExpectActive("cand_int_bed", false);
                ExpectActive("cand_int_shelves", false);
                // HD floorboards suppressed; rug diamonds stay HD
                // ((0,0) and (0,-1) are rug cells per InteriorTile).
                ExpectActive("alba_floor_-3_-2", false);
                ExpectActive("alba_floor_0_0", true);
                ExpectActive("alba_floor_0_-1", true);
            }
            if (stage == "night")
            {
                // No 256 night set: HD night interior restored,
                // 256 day swap-ins hidden.
                ExpectActive("cw_int_hearth", false);
                ExpectActive("cw_int_table", false);
                ExpectActive("cw_int_floor_0_0", false);
                ExpectActive("cand_int_hearth", true);
                ExpectActive("cand_int_table", true);
                ExpectActive("alba_floor_-3_-2", true);
            }
            Debug.Log("[Level256] stage assertions PASS: " + stage);
        }

        private static void ExpectActive(string id, bool active)
        {
            // GameObject.Find cannot see inactive (suppressed)
            // nodes; search including inactive.
            GameObject go = null;
            GameObject[] all = UnityEngine.Object
                .FindObjectsByType<GameObject>(
                    FindObjectsInactive.Include,
                    FindObjectsSortMode.None);
            for (int i = 0; i < all.Length; i++)
                if (all[i].name == id) { go = all[i]; break; }
            if (go == null)
                throw new InvalidOperationException(
                    "node missing: " + id);
            if (go.activeInHierarchy != active)
                throw new InvalidOperationException(
                    "node " + id + " active=" + go.activeInHierarchy
                    + " expected " + active);
            if (active)
            {
                var sr = go.GetComponent<SpriteRenderer>();
                if (sr == null || sr.sprite == null)
                    throw new InvalidOperationException(
                        "node " + id + " has no sprite");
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

        private static void ForceStage(string name)
        {
            Type viewType = FindType(
                "Eclipsia.Presentation.CandidateIntegrationView");
            if (viewType == null) return;
            object stage = Enum.Parse(
                typeof(CandidateIntegration.AlbaStage), name);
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
            Debug.Log("[Level256] streaming settled: "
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
