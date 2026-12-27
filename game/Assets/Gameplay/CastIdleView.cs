using UnityEngine;

namespace Eclipsia.Gameplay
{
    /// <summary>
    /// cast256 cast view: 8-direction candidate sheet via
    /// ProductionArt.CharacterFrame. Row follows movement (render
    /// delta converted back to ground space; last row kept when
    /// still), walk cols 2-5 while moving, breath idle cols 0/1
    /// otherwise. Legacy HD keys (vey/tomas) map through the same
    /// call. Attached by GreyboxLevelBuilder/GreyboxBootstrap to
    /// cast_* props and companions; no placeholder fallback.
    /// </summary>
    public sealed class CastIdleView : MonoBehaviour
    {
        public string CharacterKey;
        private SpriteRenderer _sr;
        private float _phase;
        private Vector3 _lastPos;
        private int _row; // S

        private void Awake()
        {
            _sr = GetComponent<SpriteRenderer>();
            _phase = (GetInstanceID() & 0xff) / 255f * 6.28f;
            _lastPos = transform.position;
        }

        private void Update()
        {
            if (_sr == null || string.IsNullOrEmpty(CharacterKey)) return;
            Vector3 pos = transform.position;
            Vector3 d = pos - _lastPos;
            _lastPos = pos;
            // Render delta -> ground delta (inverse iso, height 0):
            // rx = gx-gy, ry = (gx+gy)/2.
            float gx = d.y + d.x * 0.5f;
            float gy = d.y - d.x * 0.5f;
            bool moving = gx * gx + gy * gy > 0.0000001f;
            if (moving)
                _row = ProductionArt.CharacterDirectionRow(gx, gy);
            int col = moving
                ? 2 + (int)(Time.time * 7f + _phase) % 4
                : (Mathf.Sin(Time.time * 1.6f + _phase) > 0f ? 1 : 0);
            Sprite s = ProductionArt.CharacterFrame(
                CharacterKey, _row, col);
            if (s != null && _sr.sprite != s) _sr.sprite = s;
        }
    }
}
