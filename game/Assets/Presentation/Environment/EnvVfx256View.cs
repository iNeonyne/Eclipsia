// Ch1 env/VFX 256 view (integrator ticket B, 2026-12-26):
// renders EnvVfx256 placements - Aldenmere shelf marble cover
// (grass-checkerboard fix), animated clean water/foam/ripples on
// the millrace/marsh/wilds ponds, canon banner pair, restrained
// ambient loops, sanctuary cleanse ring - and provides the 256
// telegraph frames GreyboxBootstrap swaps in for enemy
// telegraphs. Self-installs after scene load when the Ch1
// candidate integration is present (CityWorld256View pattern),
// so no bootstrap/scene/level files are touched except the
// one-line telegraph sprite call. Candidate only; independent
// QC decides final. No blockers, no collision/save/combat state.
//
// Perf: shelf tiles merge into one mesh per texture (not ~240
// renderers); animated water/ambient renderers distance-cull
// against the camera every 0.25 s, so the active-renderer budget
// only pays for what is on screen. Sheets slice proportionally
// from the imported texture, so the 2048 max-size clamp (see
// Docs/CH1-ENV-VFX-256-INTEGRATION.md) never breaks frame math
// and pivots stay exact in normalised sheet space.
using System.Collections.Generic;
using Eclipsia.Core;
using Eclipsia.Gameplay.Environment;
using UnityEngine;

namespace Eclipsia.Presentation.Environment
{
    public sealed class EnvVfx256View : MonoBehaviour
    {
        /// <summary>Capture hook: show everything, no culling.</summary>
        public static bool ForceVisible;

        private sealed class Anim
        {
            public EnvVfxPlacement Data;
            public SpriteRenderer Renderer;
            public string CurrentFile;
        }

        private readonly List<Anim> _anims = new List<Anim>();
        private readonly Dictionary<string, Sprite> _sprites =
            new Dictionary<string, Sprite>();
        private readonly Dictionary<string, Sprite[]> _frames =
            new Dictionary<string, Sprite[]>();
        private float _cullAt;
        private bool _bannerLoaded;

        [RuntimeInitializeOnLoadMethod(
            RuntimeInitializeLoadType.AfterSceneLoad)]
        private static void AutoInstall()
        {
            if (FindFirstObjectByType<EnvVfx256View>() != null)
                return;
            if (FindFirstObjectByType<CandidateIntegrationView>()
                == null)
                return; // menus/capture scenes: nothing to place
            new GameObject("EnvVfx256")
                .AddComponent<EnvVfx256View>();
        }

        // ---- Shared sprite/sheet loading (also telegraphs) ----

        private static readonly Dictionary<string, Sprite>
            SharedSprites = new Dictionary<string, Sprite>();
        private static readonly Dictionary<string, Sprite[]>
            SharedFrames = new Dictionary<string, Sprite[]>();

        public static Sprite LoadSprite(string resourcesPath,
            float pivotX, float pivotY)
        {
            string key = resourcesPath + "@" + pivotX + "," + pivotY;
            Sprite cached;
            if (SharedSprites.TryGetValue(key, out cached))
                return cached;
            Sprite sprite = null;
            var tex = Resources.Load<Texture2D>(resourcesPath);
            if (tex != null)
            {
                tex.filterMode = FilterMode.Point;
                sprite = Sprite.Create(tex,
                    new Rect(0, 0, tex.width, tex.height),
                    new Vector2(pivotX, pivotY), EnvVfx256.Ppu);
            }
            else
                Debug.LogError("[EnvVfx256] missing texture "
                    + resourcesPath + " - no placeholder fallback");
            SharedSprites[key] = sprite;
            return sprite;
        }

        /// <summary>Flipbook frames sliced proportionally: frame
        /// rects derive from the imported texture size, so the
        /// 2048 clamp scales frames uniformly and the authored
        /// pivot (normalised) is preserved exactly.</summary>
        public static Sprite[] LoadFrames(string sheetKey)
        {
            Sprite[] cached;
            if (SharedFrames.TryGetValue(sheetKey, out cached))
                return cached;
            EnvVfxSheet spec = EnvVfx256.SheetFor(sheetKey);
            Sprite[] frames = null;
            if (spec != null)
            {
                var tex = Resources.Load<Texture2D>(spec.File);
                if (tex != null)
                {
                    tex.filterMode = FilterMode.Point;
                    frames = new Sprite[spec.Frames];
                    float fw = tex.width / (float)spec.Frames;
                    // Effective PPU keeps world size authored even
                    // when the import clamp shrank the sheet.
                    float ppu = EnvVfx256.Ppu * fw / spec.FrameW;
                    for (int i = 0; i < spec.Frames; i++)
                        frames[i] = Sprite.Create(tex,
                            new Rect(i * fw, 0, fw, tex.height),
                            new Vector2(spec.PivotX, spec.PivotY),
                            ppu);
                }
                else
                    Debug.LogError("[EnvVfx256] missing sheet "
                        + spec.File + " - no placeholder fallback");
            }
            SharedFrames[sheetKey] = frames;
            return frames;
        }

        /// <summary>256 telegraph frame for GreyboxBootstrap:
        /// same 2x1u diamond as the retired PPU48 sheet, tier by
        /// true radius, frame by windup progress. Null = caller
        /// keeps its loud magenta fallback.</summary>
        public static Sprite TelegraphSprite(float radius,
            float progress)
        {
            Sprite[] frames = LoadFrames(
                EnvVfx256.TelegraphSheetForRadius(radius));
            if (frames == null) return null;
            return frames[EnvVfx256.TelegraphFrame(progress)];
        }

        // ---- Placement build ----

        private void Awake()
        {
            List<string> errors = EnvVfx256.Validate();
            for (int i = 0; i < errors.Count; i++)
                Debug.LogError("[EnvVfx256] validate: " + errors[i]);

            var root = new GameObject("EnvVfx256Placements");
            root.transform.SetParent(transform, false);
            BuildTileMesh(root.transform,
                EnvVfxKind.ShelfTile, EnvVfx256.ShelfSorting);
            BuildUnderlayMeshes(root.transform);

            int placed = 0, missing = 0;
            for (int i = 0; i < EnvVfx256.Placements.Length; i++)
            {
                EnvVfxPlacement p = EnvVfx256.Placements[i];
                if (p.Kind == EnvVfxKind.ShelfTile
                    || p.Kind == EnvVfxKind.WaterUnderlay)
                    continue;
                var go = new GameObject(p.Id);
                go.transform.SetParent(root.transform, false);
                Vec2 render = IsoMath.GroundToRender(
                    new Vec2(p.X, p.Y), p.Band);
                go.transform.position =
                    new Vector3(render.X, render.Y, 0f);
                go.transform.localScale =
                    new Vector3(p.Scale, p.Scale, 1f);
                var sr = go.AddComponent<SpriteRenderer>();
                sr.sortingOrder = SortingFor(p);
                if (p.Kind == EnvVfxKind.Banner)
                {
                    sr.sprite = LoadSprite(p.Sprite, 0.5f, 0.02f);
                    if (sr.sprite != null) _bannerLoaded = true;
                }
                else if (p.Kind == EnvVfxKind.Ambient
                    || p.Kind == EnvVfxKind.CleanseRing)
                {
                    Sprite[] frames = LoadFrames(p.Sheet);
                    if (frames != null) sr.sprite = frames[0];
                }
                else // water / foam / ripple single-frame files
                    sr.sprite = LoadSprite(p.Sprite, 0.5f, 0.5f);
                if (sr.sprite == null) { missing++; continue; }
                _anims.Add(new Anim
                {
                    Data = p, Renderer = sr,
                    CurrentFile = p.Sprite,
                });
                placed++;
            }
            Debug.Log("[EnvVfx256] placed " + placed
                + " env/VFX candidates + shelf mesh ("
                + missing + " missing; candidate, QC decides final)");
            Cull(true);
        }

        private static int SortingFor(EnvVfxPlacement p)
        {
            // Water sits above the corruption-pool sprite it
            // replaces (pool sorting = foot order -299) and below
            // prop shadows/actors at the same ground point.
            if (p.Kind == EnvVfxKind.WaterCell
                || p.Kind == EnvVfxKind.Foam
                || p.Kind == EnvVfxKind.Ripple)
                return IsoMath.SortingOrder(
                    new Vec2(p.X, p.Y), p.Band) - 290 + p.Layer;
            return IsoMath.SortingOrder(
                new Vec2(p.X, p.Y), p.Band) + p.Layer;
        }

        // Water underlay merged per rect sorting (Layer holds
        // the absolute sorting order from the data).
        private void BuildUnderlayMeshes(Transform root)
        {
            var sortings = new HashSet<int>();
            for (int i = 0; i < EnvVfx256.Placements.Length; i++)
                if (EnvVfx256.Placements[i].Kind
                    == EnvVfxKind.WaterUnderlay)
                    sortings.Add(EnvVfx256.Placements[i].Layer);
            foreach (int sorting in sortings)
                BuildTileMesh(root, EnvVfxKind.WaterUnderlay,
                    sorting);
        }

        // Ground tiles merged by texture: one mesh per variant
        // instead of one renderer per 1x1 cell.
        private void BuildTileMesh(Transform root,
            EnvVfxKind kind, int sorting)
        {
            var groups =
                new Dictionary<Texture, List<EnvVfxPlacement>>();
            for (int i = 0; i < EnvVfx256.Placements.Length; i++)
            {
                EnvVfxPlacement p = EnvVfx256.Placements[i];
                if (p.Kind != kind) continue;
                if (kind == EnvVfxKind.WaterUnderlay
                    && p.Layer != sorting) continue;
                Sprite s = LoadSprite(p.Sprite, 0.5f, 0.5f);
                if (s == null) continue;
                List<EnvVfxPlacement> list;
                if (!groups.TryGetValue(s.texture, out list))
                {
                    list = new List<EnvVfxPlacement>();
                    groups[s.texture] = list;
                }
                list.Add(p);
            }
            var shader = Shader.Find("Sprites/Default");
            foreach (KeyValuePair<Texture,
                List<EnvVfxPlacement>> kv in groups)
            {
                var verts = new List<Vector3>();
                var uvs = new List<Vector2>();
                var tris = new List<int>();
                for (int i = 0; i < kv.Value.Count; i++)
                {
                    EnvVfxPlacement p = kv.Value[i];
                    Vec2 c = IsoMath.GroundToRender(
                        new Vec2(p.X, p.Y), p.Band);
                    // 1x1 ground cell diamond = 2x1 render units.
                    int b = verts.Count;
                    verts.Add(new Vector3(c.X - 1f, c.Y, 0f));
                    verts.Add(new Vector3(c.X, c.Y - 0.5f, 0f));
                    verts.Add(new Vector3(c.X + 1f, c.Y, 0f));
                    verts.Add(new Vector3(c.X, c.Y + 0.5f, 0f));
                    // Diamond tips at texture edge midpoints.
                    uvs.Add(new Vector2(0f, 0.5f));
                    uvs.Add(new Vector2(0.5f, 0f));
                    uvs.Add(new Vector2(1f, 0.5f));
                    uvs.Add(new Vector2(0.5f, 1f));
                    tris.Add(b); tris.Add(b + 1); tris.Add(b + 2);
                    tris.Add(b); tris.Add(b + 2); tris.Add(b + 3);
                }
                var mesh = new Mesh();
                mesh.SetVertices(verts);
                mesh.SetUVs(0, uvs);
                mesh.SetTriangles(tris, 0);
                mesh.RecalculateBounds();
                var go = new GameObject(
                    (kind == EnvVfxKind.ShelfTile
                        ? "env256_shelf_mesh_"
                        : "env256_underlay_mesh_") + kv.Key.name);
                go.transform.SetParent(root, false);
                go.AddComponent<MeshFilter>().sharedMesh = mesh;
                var mr = go.AddComponent<MeshRenderer>();
                mr.sharedMaterial = new Material(shader)
                {
                    mainTexture = kv.Key,
                };
                mr.sortingOrder = sorting;
                mr.shadowCastingMode =
                    UnityEngine.Rendering.ShadowCastingMode.Off;
                mr.receiveShadows = false;
            }
        }

        // ---- Animation + culling + banner suppression ----

        private void Update()
        {
            float t = Time.time;
            for (int i = 0; i < _anims.Count; i++)
            {
                Anim a = _anims[i];
                if (!a.Renderer.enabled) continue;
                EnvVfxPlacement p = a.Data;
                if (p.Kind == EnvVfxKind.WaterCell
                    || p.Kind == EnvVfxKind.Foam
                    || p.Kind == EnvVfxKind.Ripple)
                {
                    string file = EnvVfx256.WaterFrameFile(p, t);
                    if (file != a.CurrentFile)
                    {
                        Sprite s = LoadSprite(file, 0.5f, 0.5f);
                        if (s != null)
                        {
                            a.Renderer.sprite = s;
                            a.CurrentFile = file;
                        }
                    }
                }
                else if (p.Kind == EnvVfxKind.Ambient
                    || p.Kind == EnvVfxKind.CleanseRing)
                {
                    Sprite[] frames = LoadFrames(p.Sheet);
                    if (frames == null) continue;
                    EnvVfxSheet spec =
                        EnvVfx256.SheetFor(p.Sheet);
                    int f = (int)(t * spec.Fps) + p.Phase;
                    f %= frames.Length;
                    if (f < 0) f += frames.Length;
                    if (a.Renderer.sprite != frames[f])
                        a.Renderer.sprite = frames[f];
                }
            }
            if (t >= _cullAt)
            {
                _cullAt = t + 0.25f;
                Cull(false);
            }
        }

        private void Cull(bool force)
        {
            Camera cam = Camera.main;
            if (cam == null && !force) return;
            Vector3 at = cam != null
                ? cam.transform.position : Vector3.zero;
            for (int i = 0; i < _anims.Count; i++)
            {
                Anim a = _anims[i];
                bool show = ForceVisible || cam == null
                    || (a.Renderer.transform.position - at)
                        .sqrMagnitude < 28f * 28f;
                if (a.Renderer.enabled != show)
                    a.Renderer.enabled = show;
            }
        }

        // LateUpdate: streaming rebuilds banner prop nodes on
        // cell load; suppression must be the final word so the
        // HD banner and the canon 256 banner never double-draw.
        private void LateUpdate()
        {
            if (!_bannerLoaded) return;
            Suppress("banner_briar_gate_a_hd");
            Suppress("banner_briar_gate_b_hd");
        }

        private static void Suppress(string nodeName)
        {
            GameObject go = GameObject.Find(nodeName);
            if (go != null && go.activeSelf) go.SetActive(false);
        }
    }
}
