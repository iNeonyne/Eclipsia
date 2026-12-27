// Q-5 VFX flipbook player (candidate wiring, 2026-12-27).
// Pooled, registry-driven (VfxRegistry is the only source of sheet,
// pivot, timing, band, pool and reduced variant), sampled on 60 Hz
// sim ticks accumulated from unscaled time - never render-rate
// dependent, so dash/hit timing holds at 120 FPS and in hitstop.
// Split effects (heal ring/motes, cleanse pool/edge) draw a second
// renderer in the split band. Telegraphs are refused here: the mesh
// TelegraphView owns drawn==true fairness and its boundary/lock are
// never reduced. Reduced flash/motion: peak frame skipped (registry
// FrameAtTick), luminance capped, ambient suppressed, heal/aura
// rotation stopped. Missing sheet = loud error, no placeholder.
// Integrator calls Play(id, ground, bandHeight, facing) from combat
// events; GreyboxBootstrap's legacy single-sprite path is untouched
// by this ticket. Candidate only - QC/playtest/device proof owed.
using System.Collections.Generic;
using Eclipsia.Core;
using Eclipsia.Gameplay.Vfx;
using UnityEngine;

namespace Eclipsia.Presentation.Vfx
{
    public sealed class VfxFlipbookPlayer : MonoBehaviour
    {
        public bool ReduceFlash;
        public bool ReduceMotion;
        private bool Reduced { get { return ReduceFlash || ReduceMotion; } }

        private sealed class Slot
        {
            public VfxSpec Spec;
            public SpriteRenderer Main, Split;
            public int ElapsedTicks;
            public bool Active;
            public int BaseOrder;
        }

        private readonly Dictionary<string, List<Slot>> _pools =
            new Dictionary<string, List<Slot>>();
        private readonly Dictionary<string, Sprite> _sprites =
            new Dictionary<string, Sprite>();
        private float _tickAccumulator;

        /// <summary>Prewarm every registry pool (sanctuary/load), so
        /// first boss/ultimate never compiles or allocates mid-fight.</summary>
        public void Prewarm()
        {
            foreach (VfxSpec spec in VfxRegistry.All)
                if (spec.Sheet != null) PoolFor(spec);
        }

        private List<Slot> PoolFor(VfxSpec spec)
        {
            List<Slot> pool;
            if (_pools.TryGetValue(spec.Id, out pool)) return pool;
            pool = new List<Slot>(spec.Pool);
            for (int i = 0; i < spec.Pool; i++)
            {
                var go = new GameObject("Vfx_" + spec.Id + "_" + i);
                go.transform.SetParent(transform, false);
                var slot = new Slot { Spec = spec,
                    Main = go.AddComponent<SpriteRenderer>() };
                slot.Main.enabled = false;
                if (spec.SplitRow >= 0)
                {
                    var splitGo = new GameObject("Split");
                    splitGo.transform.SetParent(go.transform, false);
                    slot.Split = splitGo.AddComponent<SpriteRenderer>();
                    slot.Split.enabled = false;
                }
                pool.Add(slot);
            }
            _pools[spec.Id] = pool;
            return pool;
        }

        /// <summary>Play a registry effect at a ground position.
        /// facingAngleDeg rotates directional arcs/ribbons/sparks to
        /// facing (authored pointing +x); ground effects never rotate
        /// (iso ellipse is authored). Returns false when refused
        /// (telegraph mesh row, reduced-suppressed ambient, pool
        /// exhausted - cap breach is logged, never silently grown).</summary>
        public bool Play(string id, Vec2 ground, float bandHeight,
            float facingAngleDeg = 0f)
        {
            VfxSpec spec = VfxRegistry.Get(id);
            if (spec == null)
            {
                Debug.LogError("[VFX-Q5] unknown effect id: " + id
                    + " (not in registry = does not ship)");
                return false;
            }
            if (spec.Sheet == null)
            {
                Debug.LogError("[VFX-Q5] " + id
                    + " is mesh-telegraph owned; flipbook refused");
                return false;
            }
            if (Reduced && spec.ReducedSuppress) return false;
            foreach (Slot slot in PoolFor(spec))
            {
                if (slot.Active) continue;
                slot.Active = true;
                slot.ElapsedTicks = 0;
                slot.BaseOrder = IsoMath.SortingOrder(ground, bandHeight);
                Vec2 render = IsoMath.GroundToRender(ground, bandHeight);
                slot.Main.transform.position =
                    new Vector3(render.X, render.Y, 0f);
                slot.Main.transform.rotation = spec.Directional
                    ? Quaternion.Euler(0f, 0f, facingAngleDeg)
                    : Quaternion.identity;
                slot.Main.sortingOrder = slot.BaseOrder + (int)spec.Band;
                if (slot.Split != null)
                    slot.Split.sortingOrder =
                        slot.BaseOrder + (int)spec.SplitBand;
                ApplyFrame(slot);
                return slot.Main.enabled;
            }
            Debug.LogWarning("[VFX-Q5] pool exhausted: " + id
                + " (cap " + spec.Pool + ")");
            return false;
        }

        public void StopAll()
        {
            foreach (List<Slot> pool in _pools.Values)
                foreach (Slot slot in pool) Release(slot);
        }

        private void Update()
        {
            // 60 Hz sim-tick sampling regardless of render rate.
            _tickAccumulator += Time.unscaledDeltaTime * VfxRegistry.SimHz;
            int ticks = Mathf.FloorToInt(_tickAccumulator);
            if (ticks <= 0) return;
            _tickAccumulator -= ticks;
            AdvanceTicks(ticks);
        }

        /// <summary>Advance all live effects by sim ticks (also the
        /// headless/integrator entry point).</summary>
        public void AdvanceTicks(int ticks)
        {
            foreach (List<Slot> pool in _pools.Values)
                foreach (Slot slot in pool)
                {
                    if (!slot.Active) continue;
                    slot.ElapsedTicks += ticks;
                    if (slot.Spec.FrameAtTick(slot.ElapsedTicks, Reduced) < 0)
                        Release(slot);
                    else ApplyFrame(slot);
                }
        }

        private void ApplyFrame(Slot slot)
        {
            int frame = slot.Spec.FrameAtTick(slot.ElapsedTicks, Reduced);
            if (frame < 0) { Release(slot); return; }
            slot.Main.sprite = FrameSprite(slot.Spec, slot.Spec.Row, frame);
            slot.Main.enabled = slot.Main.sprite != null;
            float lum = Reduced ? VfxRegistry.ReducedLuminanceCap : 1f;
            slot.Main.color = new Color(lum, lum, lum, 1f);
            if (slot.Split != null)
            {
                slot.Split.sprite =
                    FrameSprite(slot.Spec, slot.Spec.SplitRow, frame);
                slot.Split.enabled = slot.Split.sprite != null;
                slot.Split.color = slot.Main.color;
            }
        }

        private void Release(Slot slot)
        {
            slot.Active = false;
            if (slot.Main != null) slot.Main.enabled = false;
            if (slot.Split != null) slot.Split.enabled = false;
        }

        /// <summary>Slice one frame at 256 PPU with the registry pivot
        /// (origin/foot/contact, never blanket centre). Row 0 is the
        /// TOP row in the sheet; Unity rects are bottom-origin.</summary>
        private Sprite FrameSprite(VfxSpec spec, int row, int col)
        {
            string key = spec.Id + ":" + row + ":" + col;
            Sprite cached;
            if (_sprites.TryGetValue(key, out cached)) return cached;
            Sprite sprite = null;
            var tex = Resources.Load<Texture2D>(spec.Sheet);
            if (tex == null)
                Debug.LogError("[VFX-Q5] sheet MISSING: " + spec.Sheet
                    + " - no placeholder fallback");
            else
            {
                tex.filterMode = FilterMode.Point;
                sprite = Sprite.Create(tex, new Rect(
                    col * spec.CellW,
                    tex.height - (row + 1) * spec.CellH,
                    spec.CellW, spec.CellH),
                    new Vector2(spec.PivotX, spec.PivotY), 256f);
            }
            _sprites[key] = sprite;
            return sprite;
        }
    }
}
