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
    /// (candidate, registered in Tools/asset_naming_manifest.json with a
    /// byte-identical Presentation pair), rows S,SE,E,NE,N,NW,W,SW;
    /// cols idle0,idle1,walk0-3. White shards: CRY_ElyraWhiteShards_Sheet_256.
    /// Cell 512x768 at 256 PPU (2x3 world units), foot pivot (0.5, 128/768), measured foot row y=640.
    /// No fallback sheet: a missing/invalid candidate sheet is a loud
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

            _frames = TryBuildFrames(PreferredSheetPath, PreferredCellWidth,
                PreferredCellHeight, PreferredPixelsPerUnit, PreferredPivotY);
            if (_frames != null)
            {
                Debug.Log("[Elyra] using approved C hood-off sheet: " + PreferredSheetPath);
                _shardFrames = TryBuildFrames(ShardSheetPath, PreferredCellWidth,
                    PreferredCellHeight, PreferredPixelsPerUnit, PreferredPivotY);
                if (_shardFrames != null)
                {
                    var shardGo = new GameObject("ElyraWhiteShards");
                    shardGo.transform.SetParent(transform, false);
                    _shardSr = shardGo.AddComponent<SpriteRenderer>();
                    _shardSr.sprite = _shardFrames[0, 0];
                }
            }
            if (_frames == null)
            {
                Debug.LogError("[Elyra] candidate sheet missing/invalid: "
                    + PreferredSheetPath + " - no fallback");
                return;
            }

            _lastPos = transform.position;
            _sr.sprite = _frames[0, 0]; // S idle, visible before first Update
            if (_controller != null)
                _sr.sortingOrder = IsoMath.SortingOrder(_controller.GroundPosition,
                    _controller.HeightUnits) + 2;
        }

        /// <summary>
        /// Loads a sheet and slices the 8x6 grid, or returns null if the
        /// texture is missing or does not match the contracted cell aspect.
        /// Cell size/PPU are derived from the imported texture size relative
        /// to the contracted cell, so a uniformly downscaled import (e.g.
        /// max-texture-size) still preserves world size and pivot; at full
        /// contracted size this is exactly cellWidth x cellHeight at
        /// pixelsPerUnit.
        /// </summary>
        private static Sprite[,] TryBuildFrames(string path, int cellWidth,
            int cellHeight, float pixelsPerUnit, float pivotY)
        {
            var tex = Resources.Load<Texture2D>(path);
            if (tex == null) return null;
            if (tex.width % Cols != 0 || tex.height % Rows != 0) return null;

            int actualCellWidth = tex.width / Cols;
            int actualCellHeight = tex.height / Rows;
            // Contracted cell aspect must hold (512x768).
            if (actualCellWidth * cellHeight != actualCellHeight * cellWidth)
                return null;

            float actualPixelsPerUnit =
                pixelsPerUnit * actualCellWidth / cellWidth;
            tex.filterMode = FilterMode.Point;
            var frames = new Sprite[Rows, Cols];
            for (int row = 0; row < Rows; row++)
                for (int col = 0; col < Cols; col++)
                    frames[row, col] = Sprite.Create(tex,
                        new Rect(col * actualCellWidth,
                            tex.height - (row + 1) * actualCellHeight,
                            actualCellWidth, actualCellHeight),
                        new Vector2(0.5f, pivotY), actualPixelsPerUnit);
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
