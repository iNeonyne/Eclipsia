// OW-2 discovered-only POI markers (canon §30.4: "Optional-content
// markers are discovered-only; no icon vomit"). Pure C#.
//
// The registry is built from authored LevelDef.Pois (WestMapLevel
// for Chapter 1); discovery keys off stable PoiDef.Id, never Name.
// VisibleMarkers() is the ONLY marker source a map/compass screen
// may draw for optional content, and it structurally cannot return
// an undiscovered POI — including POIs inside a revealed map
// fragment (shape reveal never leaks icons; see MapFragments.cs)
// and including the current main-quest place (that guidance is the
// journal, plus the optional compass tick when the player enables
// it — never a free map pin).
using System.Collections.Generic;
using Eclipsia.Core;
using Eclipsia.Data;

namespace Eclipsia.Gameplay.Guidance
{
    /// <summary>A marker a map screen may draw. Only ever built for
    /// discovered POIs.</summary>
    public struct PoiMarker
    {
        public string PoiId;
        public string Name;
        public string Kind; // sanctuary|village|boss|landmark|secret|road|ruin
        public Vec2 Position;
    }

    public sealed class PoiDiscovery
    {
        private readonly List<PoiDef> _pois = new List<PoiDef>();
        private readonly HashSet<string> _discovered =
            new HashSet<string>();

        public PoiDiscovery(LevelDef level)
        {
            if (level == null) return;
            for (int i = 0; i < level.Pois.Count; i++)
                _pois.Add(level.Pois[i]);
        }

        public int TotalCount { get { return _pois.Count; } }
        public int DiscoveredCount { get { return _discovered.Count; } }

        /// <summary>Discovery radius by POI kind, world units.
        /// Settlements/sanctuaries announce themselves (light, roofs,
        /// banners) from farther than a secret does; a secret must
        /// nearly be stood on. Candidate numbers for playtest tuning
        /// against measured controller speed (level_design metrics).</summary>
        public static float DiscoveryRadiusFor(string kind)
        {
            switch (kind)
            {
                case "village":
                case "sanctuary": return 14f;
                case "boss": return 10f;
                case "landmark":
                case "ruin": return 8f;
                case "secret": return 6f;
                case "road": return 6f;
                default: return 8f;
            }
        }

        public bool IsDiscovered(string poiId)
        {
            return poiId != null && _discovered.Contains(poiId);
        }

        /// <summary>Mark one authored POI discovered (story/NPC
        /// directed discovery). Unknown IDs are refused so a typo
        /// can never mint a marker. Returns true only when newly
        /// discovered (the "discovered" toast moment).</summary>
        public bool Discover(string poiId)
        {
            if (Find(poiId) == null) return false;
            return _discovered.Add(poiId);
        }

        /// <summary>Proximity discovery sweep: call on zone entry /
        /// throttled movement ticks, not per frame. Returns the
        /// newly discovered POIs (toast/journal candidates), in
        /// authored order.</summary>
        public List<PoiDef> DiscoverNear(Vec2 position)
        {
            var found = new List<PoiDef>();
            for (int i = 0; i < _pois.Count; i++)
            {
                PoiDef poi = _pois[i];
                if (_discovered.Contains(poi.Id)) continue;
                float r = DiscoveryRadiusFor(poi.Kind);
                if ((poi.Position - position).LengthSquared <= r * r)
                {
                    _discovered.Add(poi.Id);
                    found.Add(poi);
                }
            }
            return found;
        }

        /// <summary>Every marker a map screen may show: discovered
        /// POIs only, authored order (stable, no distance sorting
        /// that would turn the map into a checklist chase).</summary>
        public List<PoiMarker> VisibleMarkers()
        {
            var markers = new List<PoiMarker>();
            for (int i = 0; i < _pois.Count; i++)
            {
                PoiDef poi = _pois[i];
                if (!_discovered.Contains(poi.Id)) continue;
                markers.Add(new PoiMarker
                {
                    PoiId = poi.Id,
                    Name = poi.Name,
                    Kind = poi.Kind,
                    Position = poi.Position,
                });
            }
            return markers;
        }

        /// <summary>Stable IDs for save/delta persistence (streaming
        /// delta-by-stable-ID rule). Sorted for deterministic saves.</summary>
        public List<string> ExportDiscoveredIds()
        {
            var ids = new List<string>(_discovered);
            ids.Sort();
            return ids;
        }

        /// <summary>Restore discovered IDs; unknown IDs are ignored
        /// (content may have moved between builds). Returns how
        /// many were accepted.</summary>
        public int RestoreDiscoveredIds(IEnumerable<string> ids)
        {
            int accepted = 0;
            if (ids == null) return 0;
            foreach (string id in ids)
                if (Find(id) != null && _discovered.Add(id)) accepted++;
            return accepted;
        }

        private PoiDef Find(string poiId)
        {
            if (poiId == null) return null;
            for (int i = 0; i < _pois.Count; i++)
                if (_pois[i].Id == poiId) return _pois[i];
            return null;
        }
    }
}
