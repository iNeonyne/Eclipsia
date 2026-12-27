// Ch1 city-world view (2026-12-26): renders the independent-QC
// city-world / art-256 candidate subset in Briarford + Alba
// interior (data: CityWorld256). Self-installs after scene load
// when the Ch1 candidate integration is present, so no bootstrap /
// story-staging / scene files are touched (disjoint-files rule,
// same pattern as EnvAnimationView). Candidate, not final.
//
// Collision: house/stall overlays sit on authored blocking
// footprints (already in CollisionWorld). New blockers (pottery
// stall, village shrine) are registered into the live
// CollisionWorld, reached via ElyraController's private field
// because no public registration API exists and bootstrap files
// are owned by other teams; failure is logged loudly, never
// silent. Interior group mirrors the existing Alba alcove
// visibility (cand_int_table) and registers no live blockers
// (visual-only alcove precedent).
//
// Level+Integrator pass: band-aware render/sorting (Aldenmere
// shelf), InteriorDay group for the Alba 256 swap-ins (meal stage
// only; HD night variants return at night), and HD swap-in
// suppression by GameObject name (precedent: alcove probe above) -
// village shrine always, Alba hearth/shelves/bed/table + HD
// floorboard tiles during the day stage. Suppression runs in
// LateUpdate so it wins over CandidateIntegrationView.ApplyStage
// regardless of script order. Candidate, not final.
using System.Collections.Generic;
using System.Reflection;
using Eclipsia.Core;
using Eclipsia.Gameplay;
using UnityEngine;

namespace Eclipsia.Presentation
{
    public sealed class CityWorld256View : MonoBehaviour
    {
        /// <summary>Capture hook: force interior group visible.</summary>
        public static bool ForceInterior;

        private readonly List<GameObject> _interior =
            new List<GameObject>();
        private readonly List<GameObject> _interiorDay =
            new List<GameObject>();
        private readonly Dictionary<string, GameObject> _hdCache =
            new Dictionary<string, GameObject>();
        private GameObject _alcoveProbe;
        private bool _blockersRegistered;
        private bool _interiorShown;
        private bool _interiorDayShown;

        [RuntimeInitializeOnLoadMethod(
            RuntimeInitializeLoadType.AfterSceneLoad)]
        private static void AutoInstall()
        {
            if (FindFirstObjectByType<CityWorld256View>() != null) return;
            if (FindFirstObjectByType<CandidateIntegrationView>() == null)
                return; // menus/capture scenes: nothing to place
            new GameObject("CityWorld256")
                .AddComponent<CityWorld256View>();
        }

        private void Awake()
        {
            var root = new GameObject("CityWorld256Placements");
            root.transform.SetParent(transform, false);
            int placed = 0, missing = 0;
            for (int i = 0; i < CityWorld256.Placements.Length; i++)
            {
                CityWorldPlacement p = CityWorld256.Placements[i];
                Sprite sprite = Resources.Load<Sprite>(p.Sprite);
                if (sprite == null)
                {
                    Debug.LogError("[CityWorld256] missing sprite "
                        + p.Sprite + " for " + p.Id);
                    missing++;
                    continue;
                }
                var go = new GameObject(p.Id);
                go.transform.SetParent(root.transform, false);
                Vec2 render = IsoMath.GroundToRender(
                    new Vec2(p.X, p.Y), p.Band);
                go.transform.position =
                    new Vector3(render.X, render.Y, 0f);
                go.transform.localScale =
                    new Vector3(p.ScaleMul, p.ScaleMul, 1f);
                var sr = go.AddComponent<SpriteRenderer>();
                sr.sprite = sprite;
                sr.sortingOrder = IsoMath.SortingOrder(
                    new Vec2(p.X, p.Y), p.Band) + p.Layer;
                if (p.Group == CityWorldGroup.Interior)
                {
                    _interior.Add(go);
                    go.SetActive(false);
                }
                else if (p.Group == CityWorldGroup.InteriorDay)
                {
                    _interiorDay.Add(go);
                    go.SetActive(false);
                }
                placed++;
            }
            Debug.Log("[CityWorld256] placed " + placed
                + " candidate placements (" + missing
                + " missing; candidate, QC decides final)");
        }

        private void Update()
        {
            if (!_blockersRegistered) RegisterBlockers();
        }

        // LateUpdate: after CandidateIntegrationView.ApplyStage,
        // so swap-in suppression is the final word each frame.
        private void LateUpdate()
        {
            bool alcove = AlcoveVisible();
            bool night = alcove && AlcoveNight();
            bool show = ForceInterior || alcove;
            bool showDay = ForceInterior || (alcove && !night);
            if (show != _interiorShown)
            {
                _interiorShown = show;
                for (int i = 0; i < _interior.Count; i++)
                    _interior[i].SetActive(show);
            }
            if (showDay != _interiorDayShown)
            {
                _interiorDayShown = showDay;
                for (int i = 0; i < _interiorDay.Count; i++)
                    _interiorDay[i].SetActive(showDay);
            }
            SuppressHd(showDay);
        }

        private bool AlcoveVisible()
        {
            if (_alcoveProbe == null)
                _alcoveProbe = GameObject.Find("cand_int_table");
            return _alcoveProbe != null
                && _alcoveProbe.activeInHierarchy;
        }

        // Night stage swaps the HD table to its night sprite;
        // that is the alcove's own stage signal (no dialogue
        // polling duplicated here). ForceInterior captures are
        // the day/meal stage.
        private bool AlcoveNight()
        {
            if (ForceInterior || _alcoveProbe == null) return false;
            var sr = _alcoveProbe.GetComponent<SpriteRenderer>();
            return sr != null && sr.sprite != null
                && sr.sprite.name.Contains("night");
        }

        private GameObject Hd(string id)
        {
            GameObject go;
            if (_hdCache.TryGetValue(id, out go) && go != null)
                return go;
            go = GameObject.Find(id);
            if (go != null) _hdCache[id] = go;
            return go;
        }

        // Swap-ins never double-draw: hide the HD originals the
        // 256 placements replace. Interior HD returns at night
        // (no 256 night set) and when the alcove hides,
        // ApplyStage owns visibility again - but it only toggles
        // on stage change, so restore explicitly on day exit.
        private void SuppressHd(bool dayStage)
        {
            for (int i = 0;
                 i < CityWorld256.SuppressedHdWorld.Length; i++)
            {
                GameObject go = Hd(CityWorld256.SuppressedHdWorld[i]);
                if (go != null && go.activeSelf) go.SetActive(false);
            }
            for (int i = 0;
                 i < CityWorld256.SuppressedHdInteriorDay.Length; i++)
            {
                GameObject go =
                    Hd(CityWorld256.SuppressedHdInteriorDay[i]);
                if (go == null) continue;
                if (dayStage && go.activeSelf) go.SetActive(false);
                else if (!dayStage && AlcoveVisible()
                         && !go.activeSelf) go.SetActive(true);
            }
            // HD floorboard tiles: hidden on the day stage except
            // rug diamonds (no 256 rug exists).
            for (int dx = -3; dx <= 3; dx++)
                for (int dy = -2; dy <= 2; dy++)
                {
                    if (CandidateIntegration.InteriorTile(dx, dy)
                        == "tile_hd_rug") continue;
                    GameObject go = Hd("alba_floor_" + dx + "_" + dy);
                    if (go == null) continue;
                    if (dayStage && go.activeSelf)
                        go.SetActive(false);
                    else if (!dayStage && AlcoveVisible()
                             && !go.activeSelf) go.SetActive(true);
                }
        }

        private void RegisterBlockers()
        {
            ElyraController elyra =
                FindFirstObjectByType<ElyraController>();
            if (elyra == null) return; // retry next frame
            FieldInfo field = typeof(ElyraController).GetField(
                "_collision",
                BindingFlags.NonPublic | BindingFlags.Instance);
            var collision = field != null
                ? field.GetValue(elyra) as CollisionWorld : null;
            if (collision == null) return; // not initialised yet
            int added = 0;
            for (int i = 0; i < CityWorld256.Placements.Length; i++)
            {
                CityWorldPlacement p = CityWorld256.Placements[i];
                if (!p.RegisterBlocker) continue;
                if (collision.Find(p.Id) != null) continue;
                collision.Add(new Blocker(p.Id, p.Footprint,
                    p.Band, true));
                added++;
            }
            _blockersRegistered = true;
            Debug.Log("[CityWorld256] registered " + added
                + " new foot-box blockers in live CollisionWorld");
        }
    }
}
