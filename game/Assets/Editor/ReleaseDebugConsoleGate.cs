using System;
using System.IO;
using UnityEditor;
using UnityEditor.Build;
using UnityEditor.Build.Reporting;
using UnityEngine;

namespace Eclipsia.Editor
{
    /// <summary>
    /// Release gate for the dev-only in-game debug console
    /// (com.yasirkula.ingamedebugconsole, MIT, pinned git).
    ///
    /// The package is never referenced by game code, scenes or
    /// prefabs, but its runtime assembly is auto-referenced and its
    /// Android AAR/manifest merge into any player build while it sits
    /// in Packages/manifest.json. It must therefore never reach a
    /// release build. Package removal is a separate, deliberate step
    /// (fresh packaging proof afterwards); this gate makes forgetting
    /// it a loud build failure instead of a silent ship.
    ///
    /// A build counts as "release" here when any of these is true:
    ///   - environment variable ECLIPSIA_RELEASE_BUILD=1
    ///   - command-line flag -eclipsiaRelease
    ///   - command-line flag -requireFullWestCells (the strict
    ///     release-candidate flag AndroidBuild already honours)
    ///   - environment variable ECLIPSIA_REQUIRE_FULL_WEST_CELLS=1
    /// Development builds and ordinary proof builds only log a
    /// warning, so local packaging proofs keep working.
    /// </summary>
    public sealed class ReleaseDebugConsoleGate
        : IPreprocessBuildWithReport
    {
        private const string DebugConsolePackage =
            "com.yasirkula.ingamedebugconsole";

        // Run early, before Addressables content or player data is
        // produced, so a blocked release fails in seconds.
        public int callbackOrder => -1000;

        public void OnPreprocessBuild(BuildReport report)
        {
            if (report.summary.platform != BuildTarget.Android)
                return;

            bool development =
                (report.summary.options & BuildOptions.Development) != 0;
            bool packagePresent = DebugConsoleInManifest();

            if (!packagePresent)
            {
                Debug.Log("[EclipsiaReleaseGate] Debug console package "
                    + "absent from Packages/manifest.json - release "
                    + "gate clean.");
                return;
            }

            if (!development && IsReleaseBuild())
            {
                throw new BuildFailedException(
                    "[EclipsiaReleaseGate] Refusing release build: "
                    + "dev-only package " + DebugConsolePackage
                    + " is still in Packages/manifest.json. Remove "
                    + "the package, re-resolve, and run a fresh "
                    + "packaging proof before any release build. "
                    + "Proof/development builds are unaffected.");
            }

            Debug.LogWarning("[EclipsiaReleaseGate] Dev-only package "
                + DebugConsolePackage + " is present and will merge "
                + "into this build. Fine for proof/development; a "
                + "release build (ECLIPSIA_RELEASE_BUILD=1, "
                + "-eclipsiaRelease or -requireFullWestCells) will "
                + "be refused until the package is removed.");
        }

        private static bool IsReleaseBuild()
        {
            if (EnvIsOne("ECLIPSIA_RELEASE_BUILD")
                || EnvIsOne("ECLIPSIA_REQUIRE_FULL_WEST_CELLS"))
                return true;

            foreach (string arg in Environment.GetCommandLineArgs())
            {
                if (arg == "-eclipsiaRelease"
                    || arg == "-requireFullWestCells")
                    return true;
            }
            return false;
        }

        private static bool EnvIsOne(string name)
        {
            return Environment.GetEnvironmentVariable(name) == "1";
        }

        private static bool DebugConsoleInManifest()
        {
            string projectRoot = Path.GetFullPath(
                Path.Combine(Application.dataPath, ".."));
            string manifest = Path.Combine(
                projectRoot, "Packages", "manifest.json");
            if (!File.Exists(manifest))
                return false;
            return File.ReadAllText(manifest)
                .Contains(DebugConsolePackage);
        }
    }
}
