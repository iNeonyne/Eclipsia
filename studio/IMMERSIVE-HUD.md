# Immersive HUD/UI (owner, 2026-12-31)

Owner: "I want immersive HUD and UI." Research first (Hyper Light,
Eastward, CrossCode, Octopath/Sea of Stars, Genshin mobile):
**minimal HUD, diegetic echoes** — pure diegetic fails at iso zoom
(halo/cores too small to read as HP), pure icon-only fails JRPG
objectives/touch onboarding, persistent party/stat dashboards are
the generic-mobile trap.

## Implemented in demo (candidate, iso 35/45)

- **No permanent dashboard.** Old 196px panel (objective+Elyra+
  Enemy+Stagger+status) and MENU/SAVE/UPDATE top row removed.
- **Elyra vitals** top-left only: ✦ mark + slim bar + numbers,
  translucent plate, pulses at low HP.
- **Objective whisper** top-centre: ◆ + one line, full alpha 3.5s
  after change, then recedes to 38% ghost.
- **Enemy/stagger plate** bottom-centre, contextual: hidden while
  exploring, appears only when combat is live (damage/telegraph/
  broken/counter/shards/stagger).
- **Status banner** centre: ⚠ TELEGRAPH — DODGE! (red, pulsing),
  ✦ BROKEN, ◎ COUNTER — labelled text, never colour-alone.
- **One menu chip** top-right (≡); Save / Check update live inside
  pause menu. Status toast small under vitals, hidden when empty.
- **Touch**: drawn glyph smaller than hit area (hit unchanged),
  translucent discs, distinct parametric verb marks (ATK slash,
  DODGE chevrons, USE diamond — no generic lightning sprite),
  labels outlined for bright ground, USE contextual only (absent
  until interactable), joystick recedes to 38% when idle.
- Centre third clear; plates `MOUSE_FILTER_IGNORE`; purple =
  corruption/enemy only, never UI trim.

## Proof / gates

- Tests 34/34 PASS incl. contextual enemy/status plate assertions.
- In-engine proof 640×360 (shown 1280×720): combat + market stills,
  telegraph/shards/aggro true, draws median ~125.
- Independent QC vs 85+85 and owner look verdict owed; candidate ≠
  done. POCO thumb/feel/safe-area NOT RUN, not blocking lanes.
- Next: halo-segment HP + spine-core dodge pips, HUD scale/opacity/
  mirror settings, dialogue hides touch cluster, coverage ≤8%
  exploration measured on screenshot.
