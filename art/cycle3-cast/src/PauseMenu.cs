// Pause / sanctuary menu (candidate UI sprites, IMGUI like the
// HUD/dialogue views). Presentation only: it freezes the sim via
// Time.timeScale while open (bootstrap also stands down), exposes
// the accessibility hooks that already exist (GameFeelDirector
// shake scale / reduce-flash, TouchHud mirrored layout), and
// names the sanctuary verbs honestly - fast travel is the real
// OW-3 sanctuary network page (discovered-only rows from
// SanctuaryTravelModel, free, armed second tap to confirm), the
// crystal tree stays a locked row with its reason, never a fake
// button. This file renders rows and forwards the confirmed
// destination; SanctuaryService (via the bootstrap) decides.
// Blocked during dialogue (bootstrap sets Blocked): a scene's
// Skip/backlog/auto controls own the screen then.
using System;
using System.Collections.Generic;
using Eclipsia.Gameplay;
using Eclipsia.Gameplay.Content;
using Eclipsia.Gameplay.Sanctuary;
using Eclipsia.Presentation.Feel;
using Eclipsia.Presentation.Hud;
using UnityEngine;
using UnityEngine.InputSystem;

namespace Eclipsia.Presentation
{
    public sealed class PauseMenu : MonoBehaviour
    {
        /// <summary>Bootstrap: true while dialogue owns the screen.</summary>
        public bool Blocked;
        /// <summary>Bootstrap: sanctuary id Elyra stands in, "" else.</summary>
        public string SanctuaryId = "";
        /// <summary>Bootstrap: journal unlock facts (only beats
        /// Elyra has actually reached; see WorldTextFacts).</summary>
        public WorldTextFacts JournalFacts;
        /// <summary>Bootstrap: current HUD objective for journal.</summary>
        public string JournalObjective = "";
        /// <summary>Bootstrap: fast-travel main-row label/enabled
        /// (SanctuaryTravelModel.MainRow), refreshed per frame.</summary>
        public string TravelMainLabel =
            "Fast travel — stand at a sanctuary";
        public bool TravelMainEnabled;
        /// <summary>Bootstrap: discovered-only destination rows
        /// (SanctuaryTravelModel.BuildRows), refreshed while open.
        /// Combat/boss state is frozen while paused, so rows cannot
        /// go stale under the player; the service re-judges at
        /// commit regardless.</summary>
        public List<SanctuaryTravelRow> TravelRows;
        /// <summary>Bootstrap: confirmed destination id in, refusal
        /// line out ("" = travel accepted, menu closes and the
        /// bootstrap streaming/teleport sequence owns the screen).</summary>
        public Func<string, string> FastTravelRequested;
        private bool _journalOpen;
        private Vector2 _mainScroll; // Cycle3: 112-ref rows overflow panel; scroll, never shrink targets
        private bool _audioOpen;
        private bool _travelOpen;
        private int _travelPage;
        private string _armedTravelId = "";
        private string _travelMessage = "";
        public bool IsOpen { get; private set; }

        private TouchHud _hud;
        private GameFeelDirector _feel;
        private Texture2D _white;
        private GUIStyle _titleStyle;
        private GUIStyle _rowStyle;
        private GUIStyle _smallStyle;

        public void Bind(TouchHud hud, GameFeelDirector feel)
        {
            _hud = hud;
            _feel = feel;
        }

        private void Update()
        {
            Keyboard kb = Keyboard.current;
            bool key = kb != null
                && (kb.escapeKey.wasPressedThisFrame
                    || kb.pKey.wasPressedThisFrame);
            if (key && !Blocked) SetOpen(!IsOpen);
            else if (Blocked && IsOpen) SetOpen(false);
        }

        private void SetOpen(bool open)
        {
            if (IsOpen == open) return;
            IsOpen = open;
            // Sim accumulator + staging read deltaTime, so 0
            // freezes gameplay; unscaled feel/HUD ghost drains
            // settle harmlessly behind the panel.
            Time.timeScale = open ? 0f : 1f;
            if (Application.isPlaying)
            {
                // Sanctuary menu has its own authored open/close
                // cues; plain pause keeps the UI confirm/cancel.
                bool sanctuary = !string.IsNullOrEmpty(SanctuaryId);
                ProductionAudio.Play(open
                    ? (sanctuary ? "sfx_sanctuary_menu_open"
                                 : "sfx_ui_confirm")
                    : (sanctuary ? "sfx_sanctuary_menu_close"
                                 : "sfx_ui_cancel"), 0.5f);
            }
            if (!open)
            {
                _journalOpen = false;
                _audioOpen = false;
                _travelOpen = false;
                _travelPage = 0;
                _armedTravelId = "";
                _travelMessage = "";
                ProductionAudio.SaveVolumes();
            }
        }

        private void OnDisable()
        {
            if (IsOpen) { IsOpen = false; Time.timeScale = 1f; }
        }

        private void OnGUI()
        {
            EnsureGui();
            // Cycle3 candidate: one scale policy game-wide
            // (HudLayout match-0.5), not height/1080. POCO scale
            // 1.263; 112 ref px = 50.7dp at ~446dpi (>=48dp floor).
            // Old scale+56 ref rows were 22.7dp (FAIL).
            float s = HudLayout.ComputeScale(Screen.width, Screen.height);
            int previousDepth = GUI.depth;
            Color previous = GUI.color;
            DrawPauseButton(s);
            if (IsOpen) DrawPanel(s);
            GUI.color = previous;
            GUI.depth = previousDepth;
        }

        private Rect PauseButtonRect(float s)
        {
            // Below the map button (CandidateIntegrationView owns
            // the top-right corner slot).
            return new Rect(Screen.width - 160f * s, 150f * s,
                128f * s, 128f * s);
        }

        private void DrawPauseButton(float s)
        {
            if (Blocked) return;
            GUI.depth = -12;
            Rect rect = PauseButtonRect(s);
            Texture2D plate = ProductionArt.UiTexture(
                "menu_button_plate");
            Texture2D icon = ProductionArt.UiTexture("icon_pause");
            GUI.color = Color.white;
            if (plate != null) GUI.DrawTexture(rect, plate);
            if (icon != null) GUI.DrawTexture(rect, icon);
            Event e = Event.current;
            if (e != null && e.type == EventType.MouseDown
                && rect.Contains(e.mousePosition))
            {
                SetOpen(!IsOpen);
                e.Use();
            }
        }

        private void DrawPanel(float s)
        {
            GUI.depth = -30;
            GUI.color = new Color(0.04f, 0.03f, 0.08f, 0.88f);
            GUI.DrawTexture(new Rect(0, 0, Screen.width,
                Screen.height), _white);
            float w = Mathf.Min(Screen.width * 0.62f, 1100f * s);
            float h = Mathf.Min(Screen.height * 0.94f, 920f * s);
            var panel = new Rect((Screen.width - w) * 0.5f,
                (Screen.height - h) * 0.5f, w, h);
            bool atSanctuary = !string.IsNullOrEmpty(SanctuaryId);
            Texture2D plate = ProductionArt.UiTexture(
                atSanctuary ? "sanctuary_menu_panel" : "card_plate");
            GUI.color = Color.white;
            if (plate != null) GUI.DrawTexture(panel, plate);
            Texture2D headIcon = ProductionArt.UiTexture(
                atSanctuary ? "icon_sanctuary" : "icon_pause");
            if (headIcon != null)
                GUI.DrawTexture(new Rect(panel.x + 36f * s,
                    panel.y + 28f * s, 72f * s, 72f * s), headIcon);
            GUI.color = new Color(0.92f, 0.90f, 0.96f);
            GUI.Label(new Rect(panel.x + 124f * s,
                panel.y + 28f * s, panel.width - 220f * s,
                72f * s),
                atSanctuary ? "Sanctuary" : "Paused", _titleStyle);
            var close = new Rect(panel.xMax - 128f * s,
                panel.y + 16f * s, 112f * s, 112f * s);
            Texture2D closeIcon = ProductionArt.UiTexture(
                "icon_close");
            GUI.color = Color.white;
            if (closeIcon != null) GUI.DrawTexture(close, closeIcon);
            if (Clicked(close)) { SetOpen(false); return; }

            float x = panel.x + 48f * s;
            float rowW = panel.width - 96f * s;
            float y = panel.y + 128f * s;
            if (_journalOpen)
            {
                DrawJournal(panel, x, y, rowW, s);
                return;
            }
            if (_audioOpen)
            {
                DrawAudio(panel, x, y, rowW, s);
                return;
            }
            if (_travelOpen)
            {
                DrawTravel(panel, x, y, rowW, s);
                return;
            }
            float rowH = 112f * s; // >=48dp (see OnGUI)
            // Scroll viewport: content ~1460 ref px tall at the new
            // target height; panel is 920. Coordinates inside are
            // content-relative.
            var view = new Rect(panel.x + 24f * s, y,
                panel.width - 48f * s, panel.yMax - y - 24f * s);
            _mainScroll = GUI.BeginScrollView(view, _mainScroll,
                new Rect(0f, 0f, panel.width - 120f * s, 1460f * s));
            x = 24f * s; y = 0f; rowW = panel.width - 168f * s;

            if (Row(x, y, rowW, rowH, s, "icon_heal",
                    atSanctuary
                        ? "Resting here restores Elyra"
                        : "Rest at a sanctuary to heal",
                    atSanctuary)) { }
            y += rowH + 8f * s;
            Row(x, y, rowW, rowH, s, "icon_save",
                "Progress saves at sanctuaries and story beats",
                true);
            y += rowH + 8f * s;
            if (Row(x, y, rowW, rowH, s, "icon_fast_travel",
                    TravelMainLabel, TravelMainEnabled))
            {
                _travelOpen = true;
                _travelPage = 0;
                _armedTravelId = "";
                _travelMessage = "";
                ProductionAudio.Play("sfx_ui_tap", 0.4f);
            }
            y += rowH + 8f * s;
            Row(x, y, rowW, rowH, s, "icon_skills_tree",
                "Crystal tree — locked in Chapter 1", false);
            y += rowH + 16f * s;

            // Accessibility: shake slider + reduce-flash toggle +
            // mirrored HUD toggle, wired to the real hooks.
            float shake = _feel != null ? _feel.ShakeScale : 1f;
            float newShake = Slider(x, y, rowW, s,
                "Camera shake", shake);
            if (_feel != null && Mathf.Abs(newShake - shake) > 0.001f)
                _feel.ShakeScale = newShake;
            y += 124f * s;
            bool reduce = _feel != null && _feel.ReduceFlash;
            if (Toggle(x, y, rowW, s, "Reduce flash", reduce)
                && _feel != null)
                _feel.ReduceFlash = !reduce;
            y += 124f * s;
            bool mirrored = _hud != null && _hud.Mirrored;
            if (Toggle(x, y, rowW, s,
                    "Left-handed HUD", mirrored) && _hud != null)
                _hud.Mirrored = !mirrored;
            y += 132f * s;

            if (Row(x, y, rowW, rowH, s, "icon_objective",
                    "Journal — objective, codex, bestiary", true))
                _journalOpen = true;
            y += rowH + 8f * s;
            // Accessibility text scale: cycle 85/100/115/130/150%.
            // Every text surface multiplies by TextScale.Current
            // and restyles immediately (cache key includes it).
            if (Row(x, y, rowW, rowH, s, "icon_map",
                    "Text size: " + Mathf.RoundToInt(
                        TextScale.Current * 100f)
                        + "% (tap to change)", true))
            {
                TextScale.CycleNext();
                ProductionAudio.Play("sfx_ui_tap", 0.4f);
            }
            y += rowH + 8f * s;
            if (Row(x, y, rowW, rowH, s, null,
                    "Audio — master, music, SFX, ambience", true))
                _audioOpen = true;
            y += rowH + 8f * s;
            if (Row(x, y, rowW, rowH, s, "icon_reset",
                    "Resume", true))
                SetOpen(false);
            GUI.EndScrollView();
        }

        /// <summary>Fast-travel page (OW-3, canon §30): discovered
        /// sanctuaries only — undiscovered ones have no row, so the
        /// page never leaks a name. Travel is free and confirmed by
        /// an armed second tap (UI spec: irreversible choices get a
        /// confirm); a disabled row tap answers with its reason
        /// instead of silence. Rows are 112 ref-px (>=48dp) touch targets.
        /// Paged so the whole-game network (cap 15) still fits.</summary>
        private void DrawTravel(Rect panel, float x, float y,
            float rowW, float s)
        {
            GUI.color = new Color(0.92f, 0.90f, 0.96f);
            GUI.Label(new Rect(x, y, rowW, 56f * s),
                "Fast travel", _rowStyle);
            y += 60f * s;
            GUI.Label(new Rect(x, y, rowW, 48f * s),
                "Free, between discovered sanctuaries.",
                _smallStyle);
            y += 64f * s;

            List<SanctuaryTravelRow> rows = TravelRows;
            int count = rows != null ? rows.Count : 0;
            if (count == 0)
                GUI.Label(new Rect(x, y, rowW, 64f * s),
                    "No sanctuary discovered yet.", _smallStyle);

            float rowH = 112f * s; // >=48dp (see OnGUI)
            float listBottom = panel.yMax - 280f * s;
            int perPage = Mathf.Max(1,
                Mathf.FloorToInt((listBottom - y) / (rowH + 10f * s)));
            int pages = Mathf.Max(1,
                Mathf.CeilToInt(count / (float)perPage));
            _travelPage = Mathf.Clamp(_travelPage, 0, pages - 1);
            int first = _travelPage * perPage;
            int last = Mathf.Min(count, first + perPage);
            for (int i = first; i < last; i++)
            {
                DrawTravelRow(rows[i], x, y, rowW, rowH, s);
                y += rowH + 10f * s;
            }

            if (_travelMessage.Length > 0)
            {
                GUI.color = new Color(1f, 0.85f, 0.45f);
                GUI.Label(new Rect(x, listBottom + 8f * s, rowW,
                    56f * s), _travelMessage, _smallStyle);
            }
            if (pages > 1)
            {
                float half = (rowW - 16f * s) * 0.5f;
                if (Row(x, panel.yMax - 256f * s, half, 112f * s, s,
                        null, "Previous", _travelPage > 0))
                    _travelPage--;
                if (Row(x + half + 16f * s, panel.yMax - 256f * s,
                        half, 112f * s, s, null,
                        "Next (" + (_travelPage + 1) + "/" + pages + ")",
                        _travelPage < pages - 1))
                    _travelPage++;
            }
            if (Row(x, panel.yMax - 128f * s, rowW, 112f * s, s,
                    "icon_close", "Back", true))
            {
                _travelOpen = false;
                _armedTravelId = "";
                _travelMessage = "";
            }
        }

        private void DrawTravelRow(SanctuaryTravelRow row,
            float x, float y, float w, float h, float s)
        {
            var rect = new Rect(x, y, w, h);
            bool armed = row.CanTravel
                && _armedTravelId == row.Entry.Id;
            Texture2D plate = ProductionArt.UiTexture(
                "menu_button_plate");
            GUI.color = row.CanTravel ? Color.white
                : new Color(0.55f, 0.53f, 0.62f, 0.8f);
            if (plate != null) GUI.DrawTexture(rect, plate);
            Texture2D icon = ProductionArt.UiTexture(
                row.IsCurrent ? "icon_sanctuary"
                              : "icon_fast_travel");
            if (icon != null)
                GUI.DrawTexture(new Rect(x + 16f * s, y + 14f * s,
                    h - 28f * s, h - 28f * s), icon);
            float textX = x + h + 4f * s;
            float textW = w - h - 24f * s;
            GUI.color = row.IsCurrent
                ? new Color(1f, 0.85f, 0.45f)
                : row.CanTravel
                    ? new Color(0.92f, 0.90f, 0.96f)
                    : new Color(0.62f, 0.60f, 0.70f);
            string name = row.Entry.DisplayName;
            if (!string.IsNullOrEmpty(row.Entry.RegionLabel))
                name += "  ·  " + row.Entry.RegionLabel;
            GUI.Label(new Rect(textX, y + 8f * s, textW, 44f * s),
                name, _rowStyle);
            GUI.Label(new Rect(textX, y + 46f * s, textW, 36f * s),
                armed ? "Tap again to travel — free"
                      : row.StatusText, _smallStyle);

            if (!Clicked(rect)) return;
            if (!row.CanTravel)
            {
                _armedTravelId = "";
                _travelMessage = row.StatusText;
                ProductionAudio.Play("sfx_ui_cancel", 0.4f);
                return;
            }
            if (!armed)
            {
                _armedTravelId = row.Entry.Id;
                _travelMessage = "";
                ProductionAudio.Play("sfx_ui_tap", 0.4f);
                return;
            }
            _armedTravelId = "";
            string refusal = FastTravelRequested != null
                ? FastTravelRequested(row.Entry.Id) : "";
            if (string.IsNullOrEmpty(refusal))
            {
                // Accepted: close (restores timeScale) and let the
                // bootstrap streaming/teleport sequence run.
                SetOpen(false);
            }
            else
            {
                _travelMessage = refusal;
                ProductionAudio.Play("sfx_ui_cancel", 0.4f);
            }
        }

        /// <summary>Audio page: master/music/SFX/ambience sliders
        /// wired to the real ProductionAudio group gains and
        /// persisted in PlayerPrefs (flushed on release/close).
        /// Music/ambience react live (Update rides the gains);
        /// SFX applies from the next cue, previewed by Test sound.
        /// Master 0 = silence. No fake controls: every slider
        /// moves an audible group.</summary>
        private void DrawAudio(Rect panel, float x, float y,
            float rowW, float s)
        {
            GUI.color = new Color(0.92f, 0.90f, 0.96f);
            GUI.Label(new Rect(x, y, rowW, 56f * s),
                "Audio", _rowStyle);
            y += 124f * s;
            ProductionAudio.MasterVolume = Slider(x, y, rowW, s,
                "Master", ProductionAudio.MasterVolume);
            y += 124f * s;
            ProductionAudio.MusicVolume = Slider(x, y, rowW, s,
                "Music", ProductionAudio.MusicVolume);
            y += 124f * s;
            ProductionAudio.SfxVolume = Slider(x, y, rowW, s,
                "SFX", ProductionAudio.SfxVolume);
            y += 124f * s;
            ProductionAudio.AmbienceVolume = Slider(x, y, rowW, s,
                "Ambience", ProductionAudio.AmbienceVolume);
            y += 132f * s;
            if (Row(x, y, rowW, 112f * s, s, null,
                    "Test sound", true))
                ProductionAudio.Play("sfx_ui_tap", 0.6f);
            y += 124f * s;
            GUI.Label(new Rect(x, y, rowW, 64f * s),
                "Saved on this device. Master at 0% is silence.",
                _smallStyle);
            Event e = Event.current;
            if (e != null && e.type == EventType.MouseUp)
                ProductionAudio.SaveVolumes();
            if (Row(x, panel.yMax - 128f * s, rowW, 112f * s, s,
                    "icon_close", "Back", true))
            {
                ProductionAudio.SaveVolumes();
                _audioOpen = false;
            }
        }

        /// <summary>Journal page: current objective plus unlocked
        /// codex/bestiary entries from the WorldText catalog.
        /// Locked entries are absent, never teased with text Elyra
        /// has not earned; empty journal says so honestly.</summary>
        private void DrawJournal(Rect panel, float x, float y,
            float rowW, float s)
        {
            GUI.color = new Color(0.92f, 0.90f, 0.96f);
            GUI.Label(new Rect(x, y, rowW, 56f * s),
                "Objective", _rowStyle);
            y += 60f * s;
            GUI.Label(new Rect(x, y, rowW, 64f * s),
                string.IsNullOrEmpty(JournalObjective)
                    ? "—" : JournalObjective, _smallStyle);
            y += 124f * s;
            var entries = WorldText.UnlockedJournal(JournalFacts);
            GUI.Label(new Rect(x, y, rowW, 56f * s),
                "Codex & bestiary", _rowStyle);
            y += 60f * s;
            if (entries.Count == 0)
                GUI.Label(new Rect(x, y, rowW, 64f * s),
                    "Nothing recorded yet.", _smallStyle);
            for (int i = 0; i < entries.Count; i++)
            {
                if (y > panel.yMax - 150f * s) break;
                GUI.Label(new Rect(x, y, rowW, 92f * s),
                    entries[i].Text, _smallStyle);
                y += 96f * s;
            }
            if (Row(x, panel.yMax - 128f * s, rowW, 112f * s, s,
                    "icon_close", "Back", true))
                _journalOpen = false;
        }

        private bool Row(float x, float y, float w, float h,
            float s, string iconName, string label, bool enabled)
        {
            var rect = new Rect(x, y, w, h);
            Texture2D plate = ProductionArt.UiTexture(
                "menu_button_plate");
            GUI.color = enabled ? Color.white
                : new Color(0.55f, 0.53f, 0.62f, 0.8f);
            if (plate != null) GUI.DrawTexture(rect, plate);
            Texture2D icon = ProductionArt.UiTexture(iconName);
            if (icon != null)
                GUI.DrawTexture(new Rect(x + 16f * s,
                    y + 10f * s, h - 20f * s, h - 20f * s), icon);
            GUI.color = enabled
                ? new Color(0.92f, 0.90f, 0.96f)
                : new Color(0.62f, 0.60f, 0.70f);
            GUI.Label(new Rect(x + h + 12f * s, y,
                w - h - 24f * s, h), label, _rowStyle);
            return enabled && Clicked(rect);
        }

        private float Slider(float x, float y, float w, float s,
            string label, float value)
        {
            GUI.color = new Color(0.92f, 0.90f, 0.96f);
            GUI.Label(new Rect(x, y, 320f * s, 44f * s),
                label, _rowStyle);
            var track = new Rect(x + 330f * s, y,
                w - 430f * s, 112f * s); // hit height >=48dp
            Texture2D trackTex = ProductionArt.UiTexture(
                "slider_track");
            GUI.color = Color.white;
            if (trackTex != null) GUI.DrawTexture(track, trackTex);
            float knobX = track.x + track.width
                * Mathf.Clamp01(value);
            Texture2D knob = ProductionArt.UiTexture("slider_knob");
            if (knob != null)
                GUI.DrawTexture(new Rect(knobX - 36f * s,
                    y + 20f * s, 72f * s, 72f * s), knob);
            GUI.color = new Color(0.92f, 0.90f, 0.96f);
            GUI.Label(new Rect(track.xMax + 14f * s, y,
                90f * s, 44f * s),
                Mathf.RoundToInt(value * 100f) + "%", _rowStyle);
            Event e = Event.current;
            if (e != null && (e.type == EventType.MouseDown
                    || e.type == EventType.MouseDrag)
                && track.Contains(e.mousePosition))
            {
                value = Mathf.Clamp01(
                    (e.mousePosition.x - track.x) / track.width);
                e.Use();
            }
            return value;
        }

        private bool Toggle(float x, float y, float w, float s,
            string label, bool on)
        {
            GUI.color = new Color(0.92f, 0.90f, 0.96f);
            GUI.Label(new Rect(x, y, 420f * s, 56f * s),
                label, _rowStyle);
            var rect = new Rect(x + 440f * s, y, 160f * s,
                112f * s); // hit height >=48dp
            Texture2D tex = ProductionArt.UiTexture(
                on ? "toggle_on" : "toggle_off");
            GUI.color = Color.white;
            if (tex != null) GUI.DrawTexture(rect, tex);
            GUI.color = new Color(0.92f, 0.90f, 0.96f);
            GUI.Label(new Rect(rect.xMax + 16f * s, y,
                120f * s, 56f * s), on ? "ON" : "OFF",
                _rowStyle);
            return Clicked(rect);
        }

        private static bool Clicked(Rect rect)
        {
            Event e = Event.current;
            if (e != null && e.type == EventType.MouseDown
                && rect.Contains(e.mousePosition))
            {
                e.Use();
                return true;
            }
            return false;
        }

        private void EnsureGui()
        {
            if (_white == null)
            {
                _white = new Texture2D(1, 1, TextureFormat.RGBA32,
                    false);
                _white.SetPixel(0, 0, Color.white);
                _white.Apply(false, true);
                _white.hideFlags = HideFlags.HideAndDontSave;
            }
            float s = HudLayout.ComputeScale(Screen.width, Screen.height);
            if (_titleStyle == null)
            {
                _titleStyle = new GUIStyle(GUI.skin.label)
                {
                    alignment = TextAnchor.MiddleLeft,
                    fontStyle = FontStyle.Bold,
                };
                _rowStyle = new GUIStyle(GUI.skin.label)
                {
                    alignment = TextAnchor.MiddleLeft,
                    fontStyle = FontStyle.Bold,
                };
                _smallStyle = new GUIStyle(GUI.skin.label)
                {
                    alignment = TextAnchor.MiddleLeft,
                };
            }
            float ts = s * TextScale.Current;
            _titleStyle.fontSize = Mathf.RoundToInt(44f * ts);
            _rowStyle.fontSize = Mathf.RoundToInt(32f * ts);
            _smallStyle.fontSize = Mathf.RoundToInt(31f * ts);
            _smallStyle.wordWrap = true;
        }

        private void OnDestroy()
        {
            if (_white != null) Destroy(_white);
            if (IsOpen) Time.timeScale = 1f;
        }
    }
}
