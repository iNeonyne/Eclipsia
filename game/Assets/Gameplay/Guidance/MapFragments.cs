// OW-2 map-fragment reveal (canon §30.4 + roadmap doc 06 §4.5:
// "map fragments (shape, not icons)"). Pure C#.
//
// A fragment reveals TERRAIN SHAPE only: a polygon of the West the
// map screen may draw (roads/coast/settlement footprints as shape).
// It deliberately carries no POI list and grants no markers — a
// secret inside a revealed shape stays unmarked until discovered
// on foot (PoiDiscovery). Benchmark note: Elden Ring-style fragment
// shape reveal, without its wiki-opacity; Breath of the Wild tower
// ritual explicitly rejected by the roadmap.
//
// Chapter 1 fragments below are candidate shapes over WestMapLevel
// coordinates; who hands each fragment over (NPC/explorer/reward)
// is integrator/story wiring, not decided here.
using System.Collections.Generic;
using Eclipsia.Core;

namespace Eclipsia.Gameplay.Guidance
{
    /// <summary>One obtainable map fragment: stable ID + reveal
    /// polygon in world units. No icons, by construction.</summary>
    public sealed class MapFragmentDef
    {
        public string Id;
        public string RegionId; // "west" for Chapter 1
        /// <summary>Player-facing name, e.g. for the pickup toast.</summary>
        public string DisplayName;
        /// <summary>Reveal polygon vertices, world units, either winding.</summary>
        public Vec2[] Shape;

        public MapFragmentDef(string id, string regionId,
            string displayName, Vec2[] shape)
        {
            Id = id;
            RegionId = regionId;
            DisplayName = displayName;
            Shape = shape;
        }

        public bool Contains(Vec2 point)
        {
            return MapFragmentMath.PointInPolygon(point, Shape);
        }
    }

    public static class MapFragmentMath
    {
        /// <summary>Even-odd point-in-polygon; boundary counts as
        /// revealed (a fragment edge should not eat the road it
        /// was drawn along). Degenerate shapes reveal nothing.</summary>
        public static bool PointInPolygon(Vec2 p, Vec2[] polygon)
        {
            if (polygon == null || polygon.Length < 3) return false;
            bool inside = false;
            for (int i = 0, j = polygon.Length - 1;
                 i < polygon.Length; j = i++)
            {
                Vec2 a = polygon[i];
                Vec2 b = polygon[j];
                if (OnSegment(p, b, a)) return true;
                bool crosses = (a.Y > p.Y) != (b.Y > p.Y)
                    && p.X < (b.X - a.X) * (p.Y - a.Y) / (b.Y - a.Y) + a.X;
                if (crosses) inside = !inside;
            }
            return inside;
        }

        private static bool OnSegment(Vec2 p, Vec2 a, Vec2 b)
        {
            float cross = (p.X - a.X) * (b.Y - a.Y)
                        - (p.Y - a.Y) * (b.X - a.X);
            if (cross > 0.001f || cross < -0.001f) return false;
            float dot = (p.X - a.X) * (p.X - b.X)
                      + (p.Y - a.Y) * (p.Y - b.Y);
            return dot <= 0.001f;
        }
    }

    public static class Chapter1MapFragments
    {
        private static Vec2 V(float x, float y) { return new Vec2(x, y); }

        /// <summary>Candidate West fragments. Shapes follow authored
        /// WestMapLevel geography (crater/sanctuary/clearing spine,
        /// banner road to Briarford, Millow lane + graves, north
        /// road to Veywatch/Aldenmere vista). Grant points are
        /// integrator wiring; nothing here auto-grants.</summary>
        public static readonly MapFragmentDef[] Fragments =
        {
            new MapFragmentDef(
                "frag_west_battlefield", "west",
                "Map fragment — the awakening battlefield",
                new[]
                {
                    V(-14f, -14f), V(24f, -10f), V(26f, 18f),
                    V(12f, 36f), V(-14f, 34f), V(-18f, 8f),
                }),
            new MapFragmentDef(
                "frag_west_banner_briarford", "west",
                "Map fragment — banner road to Briarford",
                new[]
                {
                    V(18f, 20f), V(52f, 18f), V(54f, -24f),
                    V(52f, -56f), V(20f, -56f), V(26f, -20f),
                }),
            new MapFragmentDef(
                "frag_west_millow_graves", "west",
                "Map fragment — Millow lane and the graves",
                new[]
                {
                    V(-68f, -16f), V(-16f, -20f), V(-2f, -30f),
                    V(14f, -34f), V(12f, -60f), V(-40f, -60f),
                    V(-68f, -52f),
                }),
            new MapFragmentDef(
                "frag_west_north_road", "west",
                "Map fragment — the north road",
                new[]
                {
                    V(-52f, 58f), V(30f, 62f), V(58f, 44f),
                    V(56f, 14f), V(30f, 16f), V(8f, 34f),
                    V(-30f, 36f), V(-52f, 30f),
                }),
        };

        public static MapFragmentDef Find(string fragmentId)
        {
            for (int i = 0; i < Fragments.Length; i++)
                if (Fragments[i].Id == fragmentId) return Fragments[i];
            return null;
        }

        /// <summary>Catalog validation: unique stable IDs, West-only
        /// for Chapter 1, real polygons. Empty list = valid.</summary>
        public static List<string> Validate()
        {
            var errors = new List<string>();
            var seen = new HashSet<string>();
            for (int i = 0; i < Fragments.Length; i++)
            {
                MapFragmentDef f = Fragments[i];
                if (string.IsNullOrEmpty(f.Id) || !seen.Add(f.Id))
                    errors.Add("duplicate/empty fragment id at " + i);
                if (f.RegionId != "west")
                    errors.Add(f.Id + ": chapter 1 fragments are west-only");
                if (string.IsNullOrEmpty(f.DisplayName))
                    errors.Add(f.Id + ": display name is empty");
                if (f.Shape == null || f.Shape.Length < 3)
                    errors.Add(f.Id + ": reveal shape is not a polygon");
            }
            return errors;
        }
    }

    /// <summary>Which fragments the player holds. Reveal queries are
    /// shape-only; this type has no marker API on purpose.</summary>
    public sealed class MapFragmentCollection
    {
        private readonly HashSet<string> _held = new HashSet<string>();

        public int HeldCount { get { return _held.Count; } }

        public bool Has(string fragmentId)
        {
            return fragmentId != null && _held.Contains(fragmentId);
        }

        /// <summary>Grant a catalog fragment (NPC/explorer/reward
        /// wiring calls this). Unknown IDs refused; returns true
        /// only on first grant (pickup-toast moment).</summary>
        public bool Grant(string fragmentId)
        {
            if (Chapter1MapFragments.Find(fragmentId) == null)
                return false;
            return _held.Add(fragmentId);
        }

        /// <summary>May the map draw terrain shape at this point?
        /// True only inside a held fragment's polygon.</summary>
        public bool IsRevealed(Vec2 point)
        {
            for (int i = 0; i < Chapter1MapFragments.Fragments.Length; i++)
            {
                MapFragmentDef f = Chapter1MapFragments.Fragments[i];
                if (_held.Contains(f.Id) && f.Contains(point))
                    return true;
            }
            return false;
        }

        /// <summary>Held fragment defs, catalog order, for the map
        /// screen to draw as shapes.</summary>
        public List<MapFragmentDef> HeldFragments()
        {
            var held = new List<MapFragmentDef>();
            for (int i = 0; i < Chapter1MapFragments.Fragments.Length; i++)
            {
                MapFragmentDef f = Chapter1MapFragments.Fragments[i];
                if (_held.Contains(f.Id)) held.Add(f);
            }
            return held;
        }

        /// <summary>Stable IDs for save persistence, sorted.</summary>
        public List<string> ExportHeldIds()
        {
            var ids = new List<string>(_held);
            ids.Sort();
            return ids;
        }

        /// <summary>Restore held IDs; unknown IDs ignored.
        /// Returns how many were accepted.</summary>
        public int RestoreHeldIds(IEnumerable<string> ids)
        {
            int accepted = 0;
            if (ids == null) return 0;
            foreach (string id in ids)
                if (Grant(id)) accepted++;
            return accepted;
        }
    }
}
