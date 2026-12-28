using Eclipsia.Core;
using Eclipsia.Gameplay;
using UnityEngine;

namespace Eclipsia.Presentation
{
    /// <summary>
    /// PRODUCTION Elyra sprite — approved C design, hood off: short white bob,
    /// red eyes and red gems, gold halo circlet and round gold ear units,
    /// hood-down tattered cloak, purple scarf/lining, and white crystal shards
    /// as a separate layer (never baked into these body frames).
    /// Sheet: Resources/Production256/CHAR_ElyraCHoodOff_Sheet_256
    /// (candidate, registered in Tools/asset_naming_manifest.json),
    /// rows S,SE,E,NE,N,NW,W,SW; cols idle0,idle1,walk0-3.
    /// White shards: CRY_ElyraWhiteShards_Sheet_256.
    /// Both sheets load via their <=3072px split parts
    /// (<stem>_P0/_P1_256, Docs/CAST256-DENSITY-SPLIT.md): the
    /// 3072x6144 source exceeds the 3072 Android texture cap and
    /// would import at ~128 effective PPU; parts keep cells
    /// 512x768 at true 256 PPU. Source sheets are authoring
    /// sources only and are never loaded at runtime.
    /// Cell 512x768 at 256 PPU (2x3 world units), foot pivot (0.5, 128/768), measured foot row y=640.
    /// No fallback sheet: a missing/invalid candidate part is a loud
    /// error, never a silent placeholder/legacy substitution.
    /// </summary>
    public sealed class ElyraSprite : MonoBehaviour
    {
        // Preferred (approved C, hood off) sheet contract.
        private const string PreferredSheetPath = "Production256/CHAR_ElyraCHoodOff_Sheet_256";
        private const int PreferredCellWidth = 512;
        private const int PreferredCellHeight = 768;
        private const float PreferredPixelsPerUnit = 256f;

        // Measured on delivered sheet: foot row y=640 from cell top,
        // i.e. 128 px above bottom; pivot at feet for ground sorting.
        private const float PreferredPivotY = 128f / 768f;
        private const string ShardSheetPath = "Production256/CRY_ElyraWhiteShards_Sheet_256";


        private const int Rows = 8; // S,SE,E,NE,N,NW,W,SW
        private const int Cols = 6; // idle0,idle1,walk0-3

        // Split-part contract (same as ProductionArt.SplitSheetCell):
        // cells repacked row-major (index = row*Cols + col) into
        // parts of 6x4 cells = 3072x3072 px. 48 cells -> 2 full
        // parts: P0 = rows S,SE,E,NE; P1 = rows N,NW,W,SW.
        private const int PartCols = 6;
        private const int PartRows = 4;
        private const int CellsPerPart = PartCols * PartRows; // 24
        private const int PartCount = (Rows * Cols + CellsPerPart - 1)
            / CellsPerPart; // 2

        private SpriteRenderer _sr;
        private ElyraController _controller;
        private Sprite[,] _frames;
        private Sprite[,] _shardFrames;
        private SpriteRenderer _shardSr;
        private Vector3 _lastPos;
        private float _flashUntil;
        private float _timer;
        private int _frame;

        // 16-facing index (E,ESE,SE,SSE,S,SSW,SW,WSW,W,WNW,NW,NNW,N,NNE,NE,ENE)
        // -> sheet row (S,SE,E,NE,N,NW,W,SW)
        private static readonly int[] RowForFacing =
            { 2, 2, 1, 0, 0, 0, 7, 6, 6, 6, 5, 4, 4, 4, 3, 2 };

        private void Awake() { EnsureInitialized(); }

        public void EnsureInitialized()
        {
            if (_frames != null) return;
            _sr = GetComponent<SpriteRenderer>();
            _controller = GetComponentInParent<ElyraController>();
            if (_sr == null)
            {
                Debug.LogError("[Elyra] SpriteRenderer missing");
                return;
            }

            _frames = TryBuildSplitFrames(PreferredSheetPath);
            if (_frames != null)
            {
                Debug.Log("[Elyra] using approved C hood-off split parts: "
                    + PreferredSheetPath + " P0/P1");
                _shardFrames = TryBuildSplitFrames(ShardSheetPath);
                if (_shardFrames != null)
                {
                    var shardGo = new GameObject("ElyraWhiteShards");
                    shardGo.transform.SetParent(transform, false);
                    _shardSr = shardGo.AddComponent<SpriteRenderer>();
                    _shardSr.sprite = _shardFrames[0, 0];
                }
                else
                {
                    // Body still runs; the missing shard layer is
                    // loud, never a silent fallback (was silent
                    // before the split migration).
                    Debug.LogError("[Elyra] white-shard split parts "
                        + "missing/invalid: " + ShardSheetPath
                        + " - shard layer absent, no fallback");
                }
            }
            if (_frames == null)
            {
                Debug.LogError("[Elyra] candidate split parts "
                    + "missing/invalid: " + PreferredSheetPath
                    + " - no fallback");
                return;
            }

            _lastPos = transform.position;
            _sr.sprite = _frames[0, 0]; // S idle, visible before first Update
            if (_controller != null)
                _sr.sortingOrder = IsoMath.SortingOrder(_controller.GroundPosition,
                    _controller.HeightUnits) + 2;
        }

        /// <summary>
        /// Loads the split parts of a sheet ("Production256/<stem>_256"
        /// -> "<stem>_P0_256", "<stem>_P1_256") and slices the 8x6
        /// grid, or returns null if any part is missing or does not
        /// match the contracted cell aspect. No fallback to the
        /// capped 3072x6144 source sheet. Cell size/PPU are derived
        /// from the imported part size relative to the contracted
        /// cell, so a uniformly downscaled import (smaller texture
        /// cap) still preserves world size and pivot; at full part
        /// size this is exactly 512x768 at 256 PPU. Internal (not
        /// private) so ElyraSplitSelfTests in this assembly can
        /// assert every cell without a scene.
        /// </summary>
        internal static Sprite[,] TryBuildSplitFrames(string sheetPath)
        {
            // "Production256/CHAR_ElyraCHoodOff_Sheet_256"
            //   -> "Production256/CHAR_ElyraCHoodOff_Sheet_P<n>_256"
            if (!sheetPath.EndsWith("_256")) return null;
            string stem = sheetPath.Substring(0, sheetPath.Length - 4);
            var frames = new Sprite[Rows, Cols];
            for (int part = 0; part < PartCount; part++)
            {
                string partPath = stem + "_P" + part + "_256";
                var tex = Resources.Load<Texture2D>(partPath);
                if (tex == null || tex.width % PartCols != 0)
                {
                    Debug.LogError("[Elyra] split part missing/invalid: "
                        + partPath + " - no fallback");
                    return null;
                }
                int actualCellWidth = tex.width / PartCols;
                int actualCellHeight = actualCellWidth
                    * PreferredCellHeight / PreferredCellWidth;
                // Contracted cell aspect (512x768) and a full
                // 4-row part canvas must hold.
                if (actualCellWidth * PreferredCellHeight
                        != actualCellHeight * PreferredCellWidth
                    || tex.height != PartRows * actualCellHeight)
                {
                    Debug.LogError("[Elyra] split part geometry "
                        + "invalid: " + partPath + " " + tex.width
                        + "x" + tex.height + " - no fallback");
                    return null;
                }
                float actualPixelsPerUnit = PreferredPixelsPerUnit
                    * actualCellWidth / PreferredCellWidth;
                tex.filterMode = FilterMode.Point;
                // Cached frames must survive scene/streaming
                // unused-asset unloads (fake-null sprites); same
                // guard as ProductionArt.SplitSheetCell.
                tex.hideFlags |= HideFlags.DontUnloadUnusedAsset;
                for (int local = 0; local < CellsPerPart; local++)
                {
                    int index = part * CellsPerPart + local;
                    if (index >= Rows * Cols) break;
                    int row = index / Cols, col = index % Cols;
                    int lx = local % PartCols, ly = local / PartCols;
                    Sprite sprite = Sprite.Create(tex,
                        new Rect(lx * actualCellWidth,
                            tex.height - (ly + 1) * actualCellHeight,
                            actualCellWidth, actualCellHeight),
                        new Vector2(0.5f, PreferredPivotY),
                        actualPixelsPerUnit);
                    sprite.hideFlags |= HideFlags.DontUnloadUnusedAsset;
                    frames[row, col] = sprite;
                }
            }
            return frames;
        }

        /// <summary>70 ms overbright hurt flash (bootstrap calls
        /// on a clean enemy/boss hit, same frame as the damage
        /// number + edge flash). Presentation only.</summary>
        public void Flash()
        {
            _flashUntil = Time.unscaledTime + 0.07f;
        }

        private void Update()
        {
            if (_frames == null || _controller == null) return;
            Vector3 pos = transform.position;
            bool moving = (pos - _lastPos).sqrMagnitude > 0.000001f;
            _lastPos = pos;
            _timer += Time.deltaTime;
            float step = moving ? 0.14f : 0.45f;
            if (_timer >= step) { _timer = 0f; _frame++; }
            int row = RowForFacing[Mathf.Clamp(_controller.FacingIndex, 0, 15)];
            int col = moving ? 2 + (_frame % 4) : _frame % 2;
            _sr.sprite = _frames[row, col];
            _sr.color = Time.unscaledTime < _flashUntil
                ? new Color(2.2f, 1.4f, 1.4f) : Color.white;
            if (_shardSr != null && _shardFrames != null) _shardSr.sprite = _shardFrames[row, col];
            _sr.sortingOrder = IsoMath.SortingOrder(_controller.GroundPosition,
                    _controller.HeightUnits) + 2;
            if (_shardSr != null) _shardSr.sortingOrder = _sr.sortingOrder + 1;
        }
    }
}
