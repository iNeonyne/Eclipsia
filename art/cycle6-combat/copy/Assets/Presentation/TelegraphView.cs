// TelegraphView: pooled ground-space polygon mesh for one telegraph
// (A2 audit §4-§5). The outline comes from TelegraphVolume.WriteOutline
// - the same geometry the strike resolves with - projected vertex by
// vertex through IsoMath.GroundToRender, so cone/line direction is
// exact at every angle (no bitmap rotation/shear, no tier-by-radius
// sheet pick, no reach/0.625 scale factor).
//
// Two meshes per slot:
//   fill - GroundDecals band (above floor, below actors), coral
//          checker pattern quantised to a 1/16u ground grid; pattern
//          density is tier-keyed (TelegraphTierStyle), footprint is not.
//   edge - two-tone boundary strip drawn INSIDE the outline, fixed
//          sorting band 8500+slot (QC P1, see EdgeSortingBase), (dark plum
//          outer half + bright coral inner half, so one tone contrasts
//          on every ground family), above decorative VFX/weather and
//          above every telegraph fill; tick marks + signature double
//          edge carry tier without colour alone.
// Progress only recolours via material property blocks (GameFeelRules
// alpha/pulse/lock); the footprint never grows or pulses. Buffers are
// pre-sized and reused: Show() rebuilds geometry only when the volume,
// tier or clip changes, SetProgress() allocates nothing.
using System.Collections.Generic;
using Eclipsia.Core;
using Eclipsia.Core.Combat;
using UnityEngine;

namespace Eclipsia.Presentation
{
    public sealed class TelegraphView : MonoBehaviour
    {
        /// <summary>Arc subdivisions (audit §6: >=48 circle/ring, >=32 cone).</summary>
        public const int Segments = 96;
        /// <summary>Fill sorting offset from IsoMath.SortingOrder(origin):
        /// GroundDecals band, below actor bodies (body = order + 2).</summary>
        public const int FillSortingOffset = 1;
        /// <summary>Edge sorting: FIXED band, not origin-relative
        /// (QC P1). IsoMath.SortingOrder moves 50 per ground unit, so
        /// origin+4 was out-sorted by any actor/fill ~0.12u in front.
        /// West world sorting max is 7403 (bounds -64..64 -> order
        /// 1000+128*50=7400, +3 prop offset); 8500+slot sits above all
        /// world/fills/actors and below the 9000 foreground/night
        /// grade. Re-derive if world bounds or sorting layers change.
        /// Slot = progress rank (most imminent on top), clamped 0..2.</summary>
        public const int EdgeSortingBase = 8500;

        // Two-tone edge carries the read (fill alone is hue-carried on
        // grass/dirt). Cycle-3 visual-QA fix: the old tones (internal
        // contrast 7.0) left mid-luminance grounds (grass-like, rel.
        // lum. 0.374-0.439) where BOTH tones fell under 3:1, and fill
        // read 1.106:1 on grass. New tones: internal contrast 10.9
        // (>=9 is the no-gap condition), best tone >=3.9:1 on every
        // core ground incl. white/near-black, CVD worst 3.71:1, fill
        // single-tone worst 1.251:1, under the 1.4 area-support
        // target; two-tone checker cells (bright / fill x0.20, cycle-5
        // parity fix so every tier actually has dark cells) lift area
        // metric to >=2.40:1 (>=1.69 best cell vs ground). Headless proxy only;
        // in-engine/device/human read NOT RUN. Signature palette
        // (Q-9 patch) stays distinct: magenta-pink fill, double edge.
        // Palette values live in Core TelegraphPalette (single source,
        // cycle-4 D1 pin fix); these are aliases, never literals, so
        // the Core self-tests measure exactly what is drawn.
        public static readonly Color FillColor = new Color(
            TelegraphPalette.FillR, TelegraphPalette.FillG,
            TelegraphPalette.FillB, 1f);
        public static readonly Color EdgeDark = new Color(
            TelegraphPalette.EdgeDarkR, TelegraphPalette.EdgeDarkG,
            TelegraphPalette.EdgeDarkB, 1f);
        public static readonly Color EdgeBright = new Color(
            TelegraphPalette.EdgeBrightR, TelegraphPalette.EdgeBrightG,
            TelegraphPalette.EdgeBrightB, 1f);
        public const float FillAlphaCap = TelegraphPalette.FillAlphaCap;
        /// <summary>Signature fill alias (cycle-6 Q-9 fix): drawn only
        /// for TelegraphTier.Signature; every other tier draws
        /// FillColor. Aliases Core, never a view literal.</summary>
        public static readonly Color SignatureFillColor = new Color(
            TelegraphPalette.SignatureFillR,
            TelegraphPalette.SignatureFillG,
            TelegraphPalette.SignatureFillB, 1f);

        private MeshFilter _fillFilter;
        private MeshRenderer _fillRenderer;
        private MeshFilter _edgeFilter;
        private MeshRenderer _edgeRenderer;
        private Mesh _fillMesh;
        private Mesh _edgeMesh;
        private readonly MaterialPropertyBlock _block = new MaterialPropertyBlock();

        private readonly Vec2[] _outline =
            new Vec2[TelegraphVolume.MaxOutlinePoints(Segments)];
        private readonly Vec2[] _clipped =
            new Vec2[TelegraphVolume.MaxOutlinePoints(Segments) + 8];
        private readonly List<Vector3> _verts = new List<Vector3>(512);
        private readonly List<Vector2> _uvs = new List<Vector2>(512);
        private readonly List<Color> _colors = new List<Color>(512);
        private readonly List<int> _tris = new List<int>(1024);

        // Rebuild cache key.
        private bool _hasKey;
        private TelegraphVolume _keyVolume;
        private TelegraphTier _keyTier;
        private TelegraphTier _tier = TelegraphTier.Standard;
        private float _keyClip;
        private Vec2 _keyClipDir;
        private float _lastProgress;
        private float _lastTime;

        public bool IsShowing { get; private set; }

        public static TelegraphView Create(Transform parent, string name)
        {
            var go = new GameObject(name);
            go.transform.SetParent(parent, false);
            var view = go.AddComponent<TelegraphView>();
            view.EnsureInit();
            view.Hide();
            return view;
        }

        private void EnsureInit()
        {
            if (_fillMesh != null) return;
            _fillMesh = new Mesh { name = "TelegraphFill" };
            _fillMesh.MarkDynamic();
            _edgeMesh = new Mesh { name = "TelegraphEdge" };
            _edgeMesh.MarkDynamic();
            _fillFilter = MakeRenderer("Fill", _fillMesh, out _fillRenderer);
            _edgeFilter = MakeRenderer("Edge", _edgeMesh, out _edgeRenderer);
            _edgeRenderer.sharedMaterial = EdgeMaterial();
        }

        private MeshFilter MakeRenderer(string childName, Mesh mesh,
            out MeshRenderer renderer)
        {
            var go = new GameObject(childName);
            go.transform.SetParent(transform, false);
            var filter = go.AddComponent<MeshFilter>();
            filter.sharedMesh = mesh;
            renderer = go.AddComponent<MeshRenderer>();
            renderer.shadowCastingMode =
                UnityEngine.Rendering.ShadowCastingMode.Off;
            renderer.receiveShadows = false;
            return filter;
        }

        /// <summary>
        /// Show (or update) this slot. <paramref name="height"/> is the
        /// origin height band; <paramref name="slot"/> is the progress
        /// rank for edge tie-breaking (higher = more imminent = on top).
        /// Wall-clip: pass the occluder distance along
        /// <paramref name="clipDirection"/> (zero = volume direction);
        /// the outline is half-plane clipped so behind-wall ground reads
        /// safe and the unoccluded side never shrinks. Ring is exempt
        /// (pool/ring semantics, as today). Returns false when the clip
        /// swallows the whole shape (strike will wall-stop).
        /// </summary>
        public bool Show(TelegraphVolume volume, TelegraphTier tier,
            float height, int slot,
            float clipDistance = float.PositiveInfinity,
            Vec2 clipDirection = default(Vec2))
        {
            EnsureInit();
            _tier = tier;
            if (clipDirection.LengthSquared < 1e-8f)
                clipDirection = volume.Direction;
            bool clipped = !float.IsPositiveInfinity(clipDistance)
                && volume.Shape != TelegraphShape.Ring;
            if (clipped && clipDistance <= 0.05f)
            {
                Hide();
                return false;
            }

            Vec2 render = IsoMath.GroundToRender(volume.Origin, height);
            // No positional offset (QC P1): verts are already exact
            // ground-space; the legacy -0.04 sprite offset shifted the
            // drawn shape 0.057u off the strike (IoU 0.94-0.98,
            // false-safe strip). Sorting separates decals, not position.
            transform.position = new Vector3(render.X, render.Y, 0f);
            int order = IsoMath.SortingOrder(volume.Origin, height);
            _fillRenderer.sortingOrder = order + FillSortingOffset;
            _edgeRenderer.sortingOrder = EdgeSortingBase
                + TelegraphConcurrency.ClampSlot(slot);
            _fillRenderer.sharedMaterial = FillMaterial(tier);

            bool sameKey = _hasKey
                && SameVolume(_keyVolume, volume)
                && _keyTier == tier
                && _keyClip == clipDistance
                && _keyClipDir.Equals(clipDirection);
            if (!sameKey)
            {
                Rebuild(volume, tier, clipped ? clipDistance
                    : float.PositiveInfinity, clipDirection);
                _keyVolume = volume;
                _keyTier = tier;
                _keyClip = clipDistance;
                _keyClipDir = clipDirection;
                _hasKey = true;
            }
            IsShowing = true;
            _fillRenderer.enabled = true;
            _edgeRenderer.enabled = true;
            // Correct first frame even if the caller Shows before its
            // first SetProgress (material default would be opaque white).
            SetProgress(_lastProgress, _lastTime);
            return true;
        }

        /// <summary>Progress recolours only: fill densifies, edge pulses,
        /// lock window goes solid bright. Footprint untouched.</summary>
        public void SetProgress(float progress, float timeSeconds)
        {
            _lastProgress = progress;
            _lastTime = timeSeconds;
            if (!IsShowing) return;
            float alpha = FillAlphaCap
                * (float)GameFeelRules.TelegraphAlpha(progress);
            _block.Clear();
            Color fill = _tier == TelegraphTier.Signature
                ? SignatureFillColor : FillColor;
            _block.SetColor("_Color",
                new Color(fill.r, fill.g, fill.b, alpha));
            _fillRenderer.SetPropertyBlock(_block);

            float pulse = (float)GameFeelRules.TelegraphEdgePulse(
                progress, timeSeconds);
            float bright = GameFeelRules.TelegraphLocked(progress)
                ? 1.35f : 0.85f + 0.30f * pulse;
            _block.Clear();
            _block.SetColor("_Color", new Color(bright, bright, bright, 1f));
            _edgeRenderer.SetPropertyBlock(_block);
        }

        public void Hide()
        {
            IsShowing = false;
            _hasKey = false;
            _lastProgress = 0f;
            if (_fillRenderer != null) _fillRenderer.enabled = false;
            if (_edgeRenderer != null) _edgeRenderer.enabled = false;
        }

        private static bool SameVolume(TelegraphVolume a, TelegraphVolume b)
        {
            return a.Shape == b.Shape
                && a.Origin.Equals(b.Origin)
                && a.Direction.Equals(b.Direction)
                && a.Reach == b.Reach
                && a.ArcDegrees == b.ArcDegrees
                && a.HalfWidth == b.HalfWidth
                && a.InnerRadius == b.InnerRadius
                && a.Length == b.Length;
        }

        // ---- Geometry rebuild (begin / clip change only) -------------

        private void Rebuild(TelegraphVolume volume, TelegraphTier tier,
            float clipDistance, Vec2 clipDirection)
        {
            TelegraphTierStyle style = TelegraphTierStyle.For(tier);
            int holeStart;
            int count = volume.WriteOutline(
                TelegraphVolume.DefaultPlayerRadius, Segments,
                _outline, out holeStart);
            Vec2[] outline = _outline;
            if (!float.IsPositiveInfinity(clipDistance) && holeStart < 0)
            {
                count = TelegraphVolume.ClipOutline(_outline, count,
                    volume.Origin, clipDirection, clipDistance, _clipped);
                outline = _clipped;
            }
            BuildFill(volume, outline, count, holeStart);
            BuildEdge(volume, outline, count, holeStart, style);
        }

        private Vector3 LocalRender(Vec2 origin, Vec2 ground)
        {
            Vec2 r = IsoMath.GroundToRender(ground - origin, 0f);
            return new Vector3(r.X, r.Y, 0f);
        }

        private void BuildFill(TelegraphVolume volume, Vec2[] outline,
            int count, int holeStart)
        {
            _verts.Clear(); _uvs.Clear(); _tris.Clear();
            if (count >= 3)
            {
                if (holeStart > 0)
                {
                    // Ring: strip between outer loop and hole loop.
                    // Hole is CW from angle 0, outer CCW from angle 0,
                    // so outer[i] pairs with hole[(Segments-i)%Segments].
                    int holeCount = count - holeStart;
                    for (int i = 0; i < holeStart; i++)
                        AddFillVertex(volume.Origin, outline[i]);
                    for (int i = 0; i < holeCount; i++)
                        AddFillVertex(volume.Origin, outline[holeStart + i]);
                    for (int i = 0; i < holeStart; i++)
                    {
                        int o0 = i;
                        int o1 = (i + 1) % holeStart;
                        int h0 = holeStart + (holeCount - i) % holeCount;
                        int h1 = holeStart + (holeCount - i - 1 + holeCount) % holeCount;
                        _tris.Add(o0); _tris.Add(h0); _tris.Add(o1);
                        _tris.Add(o1); _tris.Add(h0); _tris.Add(h1);
                    }
                }
                else
                {
                    // Fan from the origin: inside every unclipped shape
                    // and inside any clip with clipDistance > 0.
                    AddFillVertex(volume.Origin, volume.Origin);
                    for (int i = 0; i < count; i++)
                        AddFillVertex(volume.Origin, outline[i]);
                    for (int i = 0; i < count; i++)
                    {
                        _tris.Add(0);
                        _tris.Add(1 + i);
                        _tris.Add(1 + (i + 1) % count);
                    }
                }
            }
            _fillMesh.Clear();
            _fillMesh.SetVertices(_verts);
            _fillMesh.SetUVs(0, _uvs);
            _fillMesh.SetTriangles(_tris, 0);
            _fillMesh.bounds = new Bounds(Vector3.zero, Vector3.one * 60f);
        }

        private void AddFillVertex(Vec2 origin, Vec2 ground)
        {
            _verts.Add(LocalRender(origin, ground));
            // UV = ground offset in units; pattern texture repeats per
            // unit with 16 texels => 1/16u checker cells, anchored to
            // the snapshot origin (stable for the whole windup).
            _uvs.Add(new Vector2(ground.X - origin.X, ground.Y - origin.Y));
        }

        private void BuildEdge(TelegraphVolume volume, Vec2[] outline,
            int count, int holeStart, TelegraphTierStyle style)
        {
            _verts.Clear(); _colors.Clear(); _tris.Clear();
            if (count >= 3)
            {
                int outerCount = holeStart > 0 ? holeStart : count;
                AddEdgeLoop(volume.Origin, outline, 0, outerCount,
                    style.EdgeWidthUnits);
                if (holeStart > 0)
                    AddEdgeLoop(volume.Origin, outline, holeStart,
                        count - holeStart, style.EdgeWidthUnits);
                if (style.DoubleEdge)
                {
                    AddEdgeLoop(volume.Origin, outline, 0, outerCount,
                        style.EdgeWidthUnits, style.EdgeWidthUnits * 1.9f);
                    // Signature ring: the inner boundary is the safe-spot
                    // read, so it gets the double edge + ticks too.
                    if (holeStart > 0)
                        AddEdgeLoop(volume.Origin, outline, holeStart,
                            count - holeStart, style.EdgeWidthUnits,
                            style.EdgeWidthUnits * 1.9f);
                }
                AddTicks(volume.Origin, outline, 0, outerCount, style);
                if (style.DoubleEdge && holeStart > 0)
                    AddTicks(volume.Origin, outline, holeStart,
                        count - holeStart, style);
            }
            _edgeMesh.Clear();
            _edgeMesh.SetVertices(_verts);
            _edgeMesh.SetColors(_colors);
            _edgeMesh.SetTriangles(_tris, 0);
            _edgeMesh.bounds = new Bounds(Vector3.zero, Vector3.one * 60f);
        }

        // Two-tone strip inside the loop: [inset, inset+w/2] dark,
        // [inset+w/2, inset+w] bright. Inward normal = left of tangent
        // (outer CCW / hole CW both put the shape on the left).
        private void AddEdgeLoop(Vec2 origin, Vec2[] outline, int start,
            int count, float width, float inset = 0f)
        {
            int baseIndex = _verts.Count;
            for (int i = 0; i < count; i++)
            {
                Vec2 p = outline[start + i];
                Vec2 inward = InwardNormal(outline, start, count, i);
                AddEdgeVertex(origin, p + inward * inset, EdgeDark);
                AddEdgeVertex(origin, p + inward * (inset + width * 0.5f), EdgeDark);
                AddEdgeVertex(origin, p + inward * (inset + width * 0.5f), EdgeBright);
                AddEdgeVertex(origin, p + inward * (inset + width), EdgeBright);
            }
            for (int i = 0; i < count; i++)
            {
                int a = baseIndex + i * 4;
                int b = baseIndex + ((i + 1) % count) * 4;
                AddQuad(a, a + 1, b + 1, b);       // dark half
                AddQuad(a + 2, a + 3, b + 3, b + 2); // bright half
            }
        }

        // Ticks spaced by perimeter arc length (not vertex index, so a
        // 4-corner line gets ticks along its lanes, not stacked corners).
        private void AddTicks(Vec2 origin, Vec2[] outline, int start,
            int count, TelegraphTierStyle style)
        {
            if (style.TickCount <= 0 || count < 3) return;
            float perimeter = 0f;
            for (int i = 0; i < count; i++)
                perimeter += (outline[start + (i + 1) % count]
                    - outline[start + i]).Length;
            if (perimeter < 1e-6f) return;
            float length = style.EdgeWidthUnits * 2.4f;
            float halfTickWidth = style.EdgeWidthUnits * 0.35f;
            for (int t = 0; t < style.TickCount; t++)
            {
                float target = perimeter * t / style.TickCount;
                float walked = 0f;
                Vec2 p = outline[start];
                Vec2 inward = InwardNormal(outline, start, count, 0);
                for (int i = 0; i < count; i++)
                {
                    Vec2 a = outline[start + i];
                    Vec2 seg = outline[start + (i + 1) % count] - a;
                    float segLen = seg.Length;
                    if (segLen < 1e-6f) continue;
                    if (walked + segLen >= target)
                    {
                        p = a + seg * ((target - walked) / segLen);
                        Vec2 tangentSeg = seg * (1f / segLen);
                        // Left of tangent = into the shape (loop winding).
                        inward = new Vec2(-tangentSeg.Y, tangentSeg.X);
                        break;
                    }
                    walked += segLen;
                }
                Vec2 tangent = new Vec2(inward.Y, -inward.X);
                int b = _verts.Count;
                AddEdgeVertex(origin, p - tangent * halfTickWidth, EdgeBright);
                AddEdgeVertex(origin, p + tangent * halfTickWidth, EdgeBright);
                AddEdgeVertex(origin,
                    p + tangent * halfTickWidth + inward * length, EdgeBright);
                AddEdgeVertex(origin,
                    p - tangent * halfTickWidth + inward * length, EdgeBright);
                AddQuad(b, b + 1, b + 2, b + 3);
            }
        }

        private static Vec2 InwardNormal(Vec2[] outline, int start,
            int count, int i)
        {
            Vec2 prev = outline[start + (i + count - 1) % count];
            Vec2 next = outline[start + (i + 1) % count];
            Vec2 tangent = next - prev;
            float len = tangent.Length;
            if (len < 1e-6f) return new Vec2(0f, 1f);
            tangent = tangent * (1f / len);
            return new Vec2(-tangent.Y, tangent.X);
        }

        private void AddEdgeVertex(Vec2 origin, Vec2 ground, Color color)
        {
            _verts.Add(LocalRender(origin, ground));
            _colors.Add(color);
        }

        private void AddQuad(int a, int b, int c, int d)
        {
            _tris.Add(a); _tris.Add(b); _tris.Add(c);
            _tris.Add(a); _tris.Add(c); _tris.Add(d);
        }

        private void OnDestroy()
        {
            if (_fillMesh != null) Destroy(_fillMesh);
            if (_edgeMesh != null) Destroy(_edgeMesh);
        }

        // ---- Shared tier materials (pattern density, never size) ------

        private static Material[] _fillMaterials;
        private static Material _edgeMaterial;

        private static Material EdgeMaterial()
        {
            if (_edgeMaterial == null)
                _edgeMaterial = new Material(Shader.Find("Sprites/Default"));
            return _edgeMaterial;
        }

        private static Material FillMaterial(TelegraphTier tier)
        {
            if (_fillMaterials == null)
            {
                _fillMaterials = new Material[4];
                for (int t = 0; t < 4; t++)
                {
                    var mat = new Material(Shader.Find("Sprites/Default"));
                    mat.mainTexture = PatternTexture(
                        TelegraphTierStyle.For((TelegraphTier)t).FillCoverage);
                    _fillMaterials[t] = mat;
                }
            }
            int index = (int)tier;
            if (index < 0 || index > 3) index = 1;
            return _fillMaterials[index];
        }

        // 16x16 checker tile, one tile per ground unit (1/16u cells).
        // Pattern logic lives in Core TelegraphFillPattern (single
        // source, self-test measured): Bayer on/off texels give the
        // tier coverage, off texels keep a faint tint, and on-texels
        // split bright / dark (FillDarkCellScale) so the fill AREA
        // carries a luminance read on mid-luminance grounds (grass)
        // where single-tone fill was hue-only (1.251:1 < 1.4).
        // Cycle-5: the cycle-4 (x + y) parity split was Bayer-
        // correlated and left Light/Standard with zero dark cells;
        // Core now assigns tone decorrelated from the threshold.
        // Tier coverage and footprint are unchanged. Signature tier
        // inherits the split under its hue.
        private static Texture2D PatternTexture(float coverage)
        {
            int size = TelegraphFillPattern.TileSize;
            var tex = new Texture2D(size, size, TextureFormat.RGBA32, false);
            tex.wrapMode = TextureWrapMode.Repeat;
            tex.filterMode = FilterMode.Point;
            for (int y = 0; y < size; y++)
                for (int x = 0; x < size; x++)
                {
                    float tone = TelegraphFillPattern.ToneScale(
                        x, y, coverage);
                    float a = TelegraphFillPattern.Alpha(x, y, coverage);
                    tex.SetPixel(x, y, new Color(tone, tone, tone, a));
                }
            tex.Apply(false, true);
            return tex;
        }
    }

    /// <summary>
    /// Fixed pool of telegraph slots (cap is 3 live telegraphs shared
    /// enemy+boss; size the pool to the view count the integrator owns,
    /// e.g. 6 enemy + 3 boss, or 3 shared). Rent/Return allocate
    /// nothing after warm-up.
    /// </summary>
    public sealed class TelegraphViewPool
    {
        private readonly TelegraphView[] _views;
        private readonly bool[] _rented;

        public TelegraphViewPool(Transform parent, int capacity)
        {
            _views = new TelegraphView[capacity];
            _rented = new bool[capacity];
            for (int i = 0; i < capacity; i++)
                _views[i] = TelegraphView.Create(parent, "TelegraphView_" + i);
        }

        public TelegraphView Rent()
        {
            for (int i = 0; i < _views.Length; i++)
            {
                if (_rented[i]) continue;
                _rented[i] = true;
                return _views[i];
            }
            return null; // cap breach upstream; never silently grow
        }

        public void Return(TelegraphView view)
        {
            for (int i = 0; i < _views.Length; i++)
            {
                if (_views[i] != view) continue;
                _rented[i] = false;
                view.Hide();
                return;
            }
        }

        public void ReturnAll()
        {
            for (int i = 0; i < _views.Length; i++)
            {
                _rented[i] = false;
                _views[i].Hide();
            }
        }
    }
}
