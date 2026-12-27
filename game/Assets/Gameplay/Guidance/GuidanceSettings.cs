// OW-2 guidance settings (canon §30.4; Neonyne, 2026-12-27):
// journal + landmarks are the default; the main-quest
// marker/compass is an OPTIONAL player toggle, default OFF.
// Optional-content markers are discovered-only — that is a design
// invariant, not a setting, so no toggle can switch it off.
// Pure C#; the integrator persists Serialize() output in the
// settings/save store (this file owns no save format).
namespace Eclipsia.Gameplay.Guidance
{
    public sealed class GuidanceSettings
    {
        /// <summary>Optional main-quest marker/compass. Default OFF:
        /// a fresh player is guided by journal + landmarks only.</summary>
        public bool MainQuestMarkerCompassEnabled;

        /// <summary>Invariant (canon §30.4): optional-content markers
        /// appear only after discovery. Read-only by design.</summary>
        public bool OptionalMarkersDiscoveredOnly
        {
            get { return true; }
        }

        public GuidanceSettings()
        {
            MainQuestMarkerCompassEnabled = false;
        }

        public void ToggleMainQuestMarkerCompass()
        {
            MainQuestMarkerCompassEnabled =
                !MainQuestMarkerCompassEnabled;
        }

        /// <summary>Stable key=value form for the settings store.
        /// Unknown keys are ignored on load so newer saves never
        /// break an older build's guidance defaults.</summary>
        public string Serialize()
        {
            return "guidance.marker_compass="
                + (MainQuestMarkerCompassEnabled ? "1" : "0");
        }

        /// <summary>Restore from Serialize() output. Anything
        /// unrecognised leaves the default (OFF) untouched — a
        /// corrupt settings blob must never silently enable the
        /// marker the design defaults off.</summary>
        public static GuidanceSettings Deserialize(string text)
        {
            var settings = new GuidanceSettings();
            if (string.IsNullOrEmpty(text)) return settings;
            string[] parts = text.Split(';');
            for (int i = 0; i < parts.Length; i++)
            {
                string part = parts[i].Trim();
                if (part == "guidance.marker_compass=1")
                    settings.MainQuestMarkerCompassEnabled = true;
                else if (part == "guidance.marker_compass=0")
                    settings.MainQuestMarkerCompassEnabled = false;
            }
            return settings;
        }
    }
}
