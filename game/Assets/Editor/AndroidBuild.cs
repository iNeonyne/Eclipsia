using System;
using System.Collections.Generic;
using System.IO;
using Eclipsia.Gameplay.Streaming;
using UnityEditor;
using UnityEditor.AddressableAssets;
using UnityEditor.AddressableAssets.Build;
using UnityEditor.AddressableAssets.Settings;
using UnityEditor.Build;
using UnityEditor.Build.Reporting;
using UnityEngine;

namespace Eclipsia.Editor
{
    /// <summary>
    /// Permanent Android APK build entry point (integrator ticket).
    /// Menu: Eclipsia/Build/Android APK. Batchmode:
    ///   Unity -batchmode -quit -projectPath . \
    ///     -executeMethod Eclipsia.Editor.AndroidBuild.BuildAndroidApk \
    ///     -apkPath /abs/path/Eclipsia.apk
    /// Default output: Builds/Eclipsia-&lt;bundleVersion&gt;.apk (gitignored).
    /// Exit code 0 only on a succeeded build; 1 on failure. This script
    /// never publishes, uploads or sends the APK anywhere - publishing
    /// or sending a build needs Neonyne's explicit go for that build.
    ///
    /// GRADLE_USER_HOME note (learned from the first APK proof): Unity's
    /// bundled Gradle must use a writable, persistent GRADLE_USER_HOME
    /// or dependency resolution re-downloads (and can fail outright in
    /// sandboxed/CI homes where ~/.gradle is not writable). If the
    /// variable is unset, this script points it at
    /// ~/.gradle-eclipsia for the build process and logs that it did.
    /// In restricted-network environments the proxy/mirror config also
    /// lives in $GRADLE_USER_HOME/gradle.properties - that file is
    /// machine-local toolchain state, never committed to this repo.
    /// Set GRADLE_USER_HOME explicitly in CI to control the cache.
    ///
    /// Addressables (2026-12-27): every Android build first validates
    /// the WestCells group against the cell scenes on disk, then runs
    /// AddressableAssetSettings.BuildPlayerContent and fails the whole
    /// build if that errors - an APK must never silently ship stale or
    /// missing cell bundles. The West partition is 16 cells; today only
    /// the 4-cell proof subset is generated (the other 12 use the
    /// runtime fallback loader), so a proof build logs that loudly as
    /// a warning. A release-candidate build must pass
    /// -requireFullWestCells (or ECLIPSIA_REQUIRE_FULL_WEST_CELLS=1),
    /// which turns &lt;16 cells into a hard failure. The same strict
    /// flag also fails the build while the dev-only in-game debug
    /// console package is still in Packages/manifest.json.
    /// </summary>
    public static class AndroidBuild
    {
        /// <summary>West partition size (4x4 cells of 32u). Keep in
        /// sync with AddressablesWestCells / CellPartition.</summary>
        private const int ExpectedWestCells = 16;

        private const string DebugConsolePackage =
            "com.yasirkula.ingamedebugconsole";

        [MenuItem("Eclipsia/Build/Android APK")]
        public static void BuildAndroidApkMenu()
        {
            BuildResult result = Build(DefaultApkPath());
            if (result != BuildResult.Succeeded)
                EditorUtility.DisplayDialog("Eclipsia Android build",
                    "Build " + result + ". See Console for the report.",
                    "OK");
        }

        /// <summary>Batchmode entry point; exits with the build verdict.</summary>
        public static void BuildAndroidApk()
        {
            string apkPath = ArgValue("-apkPath");
            if (string.IsNullOrEmpty(apkPath)) apkPath = DefaultApkPath();
            apkPath = Path.GetFullPath(apkPath);
            BuildResult result;
            try
            {
                result = Build(apkPath);
            }
            catch (Exception e)
            {
                Debug.LogError("[EclipsiaBuild] Android build threw: " + e);
                result = BuildResult.Failed;
            }
            Debug.Log("[EclipsiaBuild] Android APK build " + result
                + ": " + apkPath);
            EditorApplication.Exit(result == BuildResult.Succeeded ? 0 : 1);
        }

        private static BuildResult Build(string apkPath)
        {
            EnsureGradleUserHome();
            Directory.CreateDirectory(Path.GetDirectoryName(apkPath));

            bool strict = StrictReleaseChecks();

            // Deterministic Android config, set on every build so a
            // drifted ProjectSettings cannot silently change the proof:
            // IL2CPP + ARM64, no AAB (APK proof builds). ProjectSettings
            // also pins scriptingBackend Android=IL2CPP and
            // AndroidTargetArchitectures=ARM64 so manual editor builds
            // cannot drift; the readback assert catches either drifting.
            PlayerSettings.SetScriptingBackend(
                NamedBuildTarget.Android, ScriptingImplementation.IL2CPP);
            PlayerSettings.Android.targetArchitectures =
                AndroidArchitecture.ARM64;
            EditorUserBuildSettings.buildAppBundle = false;
            if (PlayerSettings.GetScriptingBackend(NamedBuildTarget.Android)
                    != ScriptingImplementation.IL2CPP
                || PlayerSettings.Android.targetArchitectures
                    != AndroidArchitecture.ARM64)
            {
                Debug.LogError("[EclipsiaBuild] Android config drift: "
                    + "backend=" + PlayerSettings.GetScriptingBackend(
                        NamedBuildTarget.Android)
                    + " arch=" + PlayerSettings.Android.targetArchitectures
                    + "; refusing to build (expected IL2CPP + ARM64).");
                return BuildResult.Failed;
            }

            if (!CheckDebugConsoleGate(strict))
                return BuildResult.Failed;

            // Fresh Addressables content or no APK: never ship stale
            // WestCells bundles because nobody rebuilt content.
            if (!BuildAddressablesContentOrFail(strict))
                return BuildResult.Failed;

            string[] scenes = EnabledScenes();
            if (scenes.Length == 0)
            {
                Debug.LogError("[EclipsiaBuild] No enabled scenes in "
                    + "EditorBuildSettings; refusing to build an empty APK.");
                return BuildResult.Failed;
            }

            var options = new BuildPlayerOptions
            {
                scenes = scenes,
                locationPathName = apkPath,
                target = BuildTarget.Android,
                options = BuildOptions.None,
            };
            BuildReport report = BuildPipeline.BuildPlayer(options);
            BuildSummary summary = report.summary;
            Debug.Log("[EclipsiaBuild] result=" + summary.result
                + " size=" + summary.totalSize + " bytes"
                + " errors=" + summary.totalErrors
                + " warnings=" + summary.totalWarnings
                + " time=" + summary.totalTime);
            return summary.result;
        }

        /// <summary>Strict release checks are opt-in per build:
        /// -requireFullWestCells on the command line, or
        /// ECLIPSIA_REQUIRE_FULL_WEST_CELLS=1 in the environment.
        /// Proof builds stay possible with the 4-cell subset, but
        /// they log the shortfall loudly instead of hiding it.</summary>
        private static bool StrictReleaseChecks()
        {
            string[] args = Environment.GetCommandLineArgs();
            for (int i = 0; i < args.Length; i++)
                if (args[i] == "-requireFullWestCells") return true;
            string env = Environment.GetEnvironmentVariable(
                "ECLIPSIA_REQUIRE_FULL_WEST_CELLS");
            return env == "1"
                || string.Equals(env, "true",
                    StringComparison.OrdinalIgnoreCase);
        }

        /// <summary>The in-game debug console is dev-only and must
        /// never ship. It is still in Packages/manifest.json, so a
        /// strict (release-candidate) build fails while it is there;
        /// proof builds warn loudly. Removing the package is a
        /// separate ticket - this gate only refuses to hide it.</summary>
        private static bool CheckDebugConsoleGate(bool strict)
        {
            string manifestPath = Path.Combine(
                Application.dataPath, "..", "Packages", "manifest.json");
            if (!File.Exists(manifestPath))
            {
                Debug.LogError("[EclipsiaBuild] Packages/manifest.json "
                    + "not found; refusing to build blind.");
                return false;
            }
            string manifest = File.ReadAllText(manifestPath);
            if (!manifest.Contains(DebugConsolePackage)) return true;
            if (strict)
            {
                Debug.LogError("[EclipsiaBuild] Dev-only debug console "
                    + "package " + DebugConsolePackage + " is still in "
                    + "Packages/manifest.json; strict build refused. "
                    + "Remove/gate the package before a release build.");
                return false;
            }
            Debug.LogWarning("[EclipsiaBuild] Dev-only debug console "
                + "package " + DebugConsolePackage + " is in "
                + "Packages/manifest.json - acceptable for a proof "
                + "build only, never for release. Pass "
                + "-requireFullWestCells for strict checks.");
            return true;
        }

        /// <summary>Validate the WestCells Addressables group against
        /// the cell scenes on disk, then rebuild Addressables player
        /// content. Any problem fails the whole build: an APK must
        /// never silently ship stale or missing cell bundles.
        /// Fewer than 16 cells is the known proof-subset state
        /// (runtime fallback covers the rest) - loud warning, or a
        /// hard failure under strict release checks.</summary>
        private static bool BuildAddressablesContentOrFail(bool strict)
        {
            AddressableAssetSettings settings =
                AddressableAssetSettingsDefaultObject.GetSettings(false);
            if (settings == null)
            {
                Debug.LogError("[EclipsiaBuild] No "
                    + "AddressableAssetSettings; refusing to build "
                    + "without Addressables content.");
                return false;
            }
            AddressableAssetGroup group =
                settings.FindGroup(WestCellAddressing.GroupName);
            if (group == null)
            {
                Debug.LogError("[EclipsiaBuild] Addressables group '"
                    + WestCellAddressing.GroupName + "' missing; "
                    + "refusing to build without West cell bundles.");
                return false;
            }

            var seen = new HashSet<string>();
            int cells = 0;
            foreach (AddressableAssetEntry entry in group.entries)
            {
                if (entry == null) continue;
                Eclipsia.Core.Streaming.CellCoord cell;
                if (!WestCellAddressing.TryParseAddress(
                        entry.address, out cell))
                {
                    Debug.LogError("[EclipsiaBuild] WestCells entry "
                        + "with unparseable address '" + entry.address
                        + "'; catalog is stale/corrupt, build refused.");
                    return false;
                }
                if (!seen.Add(entry.address))
                {
                    Debug.LogError("[EclipsiaBuild] Duplicate "
                        + "WestCells address '" + entry.address
                        + "'; catalog is stale/corrupt, build refused.");
                    return false;
                }
                string assetPath = entry.AssetPath;
                if (string.IsNullOrEmpty(assetPath)
                    || !File.Exists(assetPath))
                {
                    Debug.LogError("[EclipsiaBuild] WestCells entry '"
                        + entry.address + "' points at missing asset '"
                        + assetPath + "'; catalog is stale, "
                        + "build refused.");
                    return false;
                }
                cells++;
            }

            if (cells == 0)
            {
                Debug.LogError("[EclipsiaBuild] WestCells group is "
                    + "empty; refusing to ship an APK with no cell "
                    + "bundles.");
                return false;
            }
            if (cells > ExpectedWestCells)
            {
                Debug.LogError("[EclipsiaBuild] WestCells has " + cells
                    + " cells, more than the " + ExpectedWestCells
                    + "-cell West partition; catalog does not match "
                    + "the partition, build refused.");
                return false;
            }
            if (cells < ExpectedWestCells)
            {
                string message = "WestCells catalog has " + cells
                    + "/" + ExpectedWestCells + " cells (proof subset; "
                    + "the other " + (ExpectedWestCells - cells)
                    + " use the runtime fallback loader).";
                if (strict)
                {
                    Debug.LogError("[EclipsiaBuild] " + message
                        + " Strict build refused: generate all "
                        + ExpectedWestCells + " cell scenes first "
                        + "(Eclipsia/Addressables/Generate West Cell "
                        + "Scenes (All 16)).");
                    return false;
                }
                Debug.LogWarning("[EclipsiaBuild] " + message
                    + " Proof build only - pass "
                    + "-requireFullWestCells to make this a failure.");
            }

            // Addressables bundles are platform-specific: content
            // must be built for Android, not whatever target the
            // editor happens to have active.
            if (EditorUserBuildSettings.activeBuildTarget
                    != BuildTarget.Android
                && !EditorUserBuildSettings.SwitchActiveBuildTarget(
                    BuildTargetGroup.Android, BuildTarget.Android))
            {
                Debug.LogError("[EclipsiaBuild] Could not switch "
                    + "active build target to Android; refusing to "
                    + "build Addressables content for the wrong "
                    + "platform.");
                return false;
            }

            AddressableAssetSettings.BuildPlayerContent(
                out AddressablesPlayerBuildResult result);
            if (result == null || !string.IsNullOrEmpty(result.Error))
            {
                Debug.LogError("[EclipsiaBuild] Addressables content "
                    + "build failed: "
                    + (result == null ? "no result" : result.Error)
                    + "; refusing to ship stale bundles.");
                return false;
            }
            Debug.Log("[EclipsiaBuild] Addressables content built: "
                + cells + "/" + ExpectedWestCells + " West cells, "
                + result.Duration + "s, output " + result.OutputPath);
            return true;
        }

        private static string[] EnabledScenes()
        {
            var scenes = new System.Collections.Generic.List<string>();
            foreach (EditorBuildSettingsScene scene
                     in EditorBuildSettings.scenes)
                if (scene.enabled) scenes.Add(scene.path);
            return scenes.ToArray();
        }

        private static string DefaultApkPath()
        {
            string projectRoot = Path.GetFullPath(
                Path.Combine(Application.dataPath, ".."));
            return Path.Combine(projectRoot, "Builds",
                "Eclipsia-" + PlayerSettings.bundleVersion + ".apk");
        }

        private static void EnsureGradleUserHome()
        {
            string current = Environment.GetEnvironmentVariable(
                "GRADLE_USER_HOME");
            if (!string.IsNullOrEmpty(current))
            {
                Debug.Log("[EclipsiaBuild] GRADLE_USER_HOME=" + current);
                return;
            }
            string home = Environment.GetFolderPath(
                Environment.SpecialFolder.UserProfile);
            string fallback = Path.Combine(home, ".gradle-eclipsia");
            Directory.CreateDirectory(fallback);
            Environment.SetEnvironmentVariable("GRADLE_USER_HOME", fallback);
            Debug.LogWarning("[EclipsiaBuild] GRADLE_USER_HOME was unset; "
                + "using " + fallback + " for this build. Set it "
                + "explicitly to control the Gradle cache (see "
                + "AndroidBuild.cs header).");
        }

        private static string ArgValue(string flag)
        {
            string[] args = Environment.GetCommandLineArgs();
            for (int i = 0; i + 1 < args.Length; i++)
                if (args[i] == flag) return args[i + 1];
            return null;
        }
    }
}
