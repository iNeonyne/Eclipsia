# 83 — Front-End & Game-Flow Screens (title/pause/settings)

> **Current direction (2026-12-28 lock — wins over older text below):**
> HD-2D detailed 2D cast in an isometric 3D town; Elyra/NPC gameplay
> sprite 256×384, 8 directions guaranteed / 16 stretch; ortho ~9 m,
> 128 px/m town; mobile-only Android; Blazium 0.9.149 + GDScript;
> 12 white crystal shards = separate 2D sprites (not MeshInstance3D).
> Pixel Snapper BANNED; Unfaker allowed (Track B only, 120). QC:
> independent code QC; no independent art-QC gate — Neonyne's look
> verdict decides art. Draw tiers are single-source in
> [BOUNDARIES.md](BOUNDARIES.md) (design ≤120 / target ≤150 /
> ship-block >300) — point there, do not restate as new numbers.
> Renderer: verify-current before quoting (project.godot read
> `gl_compatibility` on 2026-12-28; BOUNDARIES names Mobile primary).
> Local tools only: Blazium + Blender + Git LFS (machine-local
> `~/workspace/tools/blazium|blender`); other tools named below are
> NOT INSTALLED unless a dated record proves otherwise.
> **Owner/precedence:** latest Neonyne direction > canon
> (`../story/gdd-canon.md`) > BOUNDARIES owner Playbook > this file.
> Topics own rules/numbers; roles own RACI/handoffs. Older numbers,
> directions and snapshots below are superseded/historical where
> they conflict with this header. NOT RUN gates: owner is this
> topic's owner (BOUNDARIES) with the companion role; unblock =
> named evidence (in-engine capture / device run / Neonyne verdict
> as the gate states), never intention.

> Owner (BOUNDARIES): screen flow/state machine, title/pause/settings/
> credits/save-slot screens, boot-to-game path. 16 owns UI system/
> HUD, 20 save implementation, 52 graphics presets, 29 touch/safe
> areas, 35 store/release. Scout gap 2026-12-27: "title screen" in
> only 2 files, "front-end" in none. Labels: [Proposal]. Gates NOT RUN.

## 0. Verdict

First tap to playing in under ~10 seconds on a returning save
[Proposal]: boot → title (Continue highlighted) → game. Every
screen exists to get out of the way; settings are few, honest, and
take effect immediately. Mobile-only Android [Canon direction]:
landscape, safe areas, back-button/gesture always does the expected
thing, interruption (call, background) never loses progress.

## 1. Screen inventory & flow

```
Boot (logo, loading) → Title ─ Continue → Game
                        ├ New Game → slot pick → opening (55/33)
                        ├ Load → slot list → Game
                        ├ Settings → (graphics/audio/controls/game)
                        ├ Credits / Licences
                        └ (Chapter select — post-Ch1 only, 68)
Game ⇄ Pause (resume / journal / map / settings / save&title)
Game → Death → sanctuary respawn (no game-over screen, Canon loop)
Game → Chapter end → recap/continue (62) → Title or next chapter
```

- One flow state machine owns screens (40/66 pattern): exactly one
  screen active, transitions declared, back stack explicit. HUD,
  dialogue, shop, map are in-game layers (16/42/46/82), not
  front-end screens — pause must compose with them safely (§3).
- Title shows: game logo/icon identity (51), Continue (if save),
  version/build number small (support, 36), no news/ads/store
  banners (marketing/monetization excluded).

## 2. Save slots & continue

- [Proposal] 3 manual slots + 1 autosave, each card: chapter/place,
  playtime, Elyra level, sanctuary, timestamp, thumbnail capture.
  Slot rules, atomic writes, migration: 20 owns; this file owns
  presentation and confirmation flows.
- Overwrite/delete = two-step confirm naming the slot's chapter/
  playtime; delete never on the same tap target as load.
- Continue = most recent save (manual or autosave, labelled).
  Corrupt/old-version slot shows honest state + recovery path
  (20 goldens), never a crash or silent wipe.
- New Game with existing saves never overwrites without slot pick.

## 3. Pause & interruption

- Pause freezes gameplay, timers, status durations (76), meal buff
  (78), enemy AI; audio ducks/stops per 14. Resume has a short
  input grace so buffered taps don't fire (25/42).
- Pause from dialogue/shop/map: pause layer stacks above, back
  returns to that layer, never dumps player to title accidentally.
  Save & Title from pause confirms if unsaved progress exists.
- Android lifecycle: background/call/low-memory → autosave attempt
  + freeze; return → resume exactly or title with Continue, never
  a half-loaded scene (20/57 interruption tests). Rotation locked
  landscape in game; title/settings usable in landscape only too
  [Proposal, 29] to avoid layout doubling.

## 4. Settings (few, honest, immediate)

| Group | Settings | Owner of values |
|---|---|---|
| Graphics | quality preset (Low/Med/High), FPS cap 60/90/120-gated, render scale | 52/29 |
| Audio | master/music/SFX/voice-bark volumes, mute on background | 14 |
| Controls | aim assist strength, lock toggle/hold, joystick size/opacity, haptics on/off+strength | 77/29 |
| Game | marker mode Full/Direction/Off, damage numbers, camera shake, text speed | 46/16/55 |

Rules: every setting applies immediately or says why not; defaults
are the designed experience; no setting required to finish Ch1;
settings persist separate from save slots (20); reset-to-defaults
per group. Excluded topics stay excluded — no localization/
accessibility/marketing settings invented here; if Neonyne reopens
them, they get their own Playbook first.

## 5. Credits, licences, legal

Credits screen: studio roles (agents named as studio), tool/engine
licences (Blazium MIT, Blender, addons), asset provenance summary
(41 manifest), font licences. Reachable from title and pause.
Version + build + save-format version shown for bug reports (36);
copy-to-clipboard diagnostics button [Proposal] — no account, no
telemetry consent dark patterns (38/23).

## 6. Boot & loading presentation

Cold boot: logo → loading with progress honesty (real stages, not
fake bar) → title. Chapter/area loads use 20 streaming + 43
transition rules; loading tips only from taught mechanics (33),
never lore spoilers (59). First-ever boot goes title → New Game
highlighted; no account/login/permission walls before play —
permissions requested in context only (38).

## 7. Visual identity

Front-end uses art bible (30): navy/white-crystal/red accent law,
pixel-texture panels, Elyra/key-art framing that matches in-game
look — title is a promise the game keeps. Buttons ≥ touch targets
(29), text legible at arm's length, greyscale-safe hierarchy (16).
No store-style banners, no fake "limited offer" anything.

## 8. Anti-patterns

Login wall · fake loading bar · settings that need restart silently ·
overwrite without naming the save · pause that doesn't pause timers ·
back button quitting the app from settings · credits buried/missing
licences · title art the game doesn't resemble.

## 9. Gates (all NOT RUN)

- FE1 cold boot → Continue → gameplay timed on device class (29).
- FE2 flow state machine tests: every screen/back path, pause stack.
- FE3 slot overwrite/delete/corrupt/migration flows (20 goldens).
- FE4 interruption matrix: call/background/kill during game/pause/
  shop/dialogue — no progress loss beyond autosave point.
- FE5 settings apply immediately + persist + reset; defaults audit.
- FE6 credits/licences complete vs 41 manifest; version visible.

## 10. Worked Chapter 1 slice [Proposal]

Ship shape for vertical slice: boot → title (Continue/New/Settings/
Credits) → game; pause with journal/map/settings/save&title; 3+1
slots with thumbnails; settings groups as §4 with designed
defaults; credits/licences from 41 manifest; interruption autosave.
Chapter select and chapter-end recap arrive with Chapter 2 (68),
flow machine already has the states reserved.

## 11. Ticket checklist

- [ ] Flow state machine: one screen, declared transitions/back stack
- [ ] Continue most-recent labelled; overwrite/delete two-step named
- [ ] Pause freezes timers/status/buffs/AI; resume input grace
- [ ] Pause stacks over dialogue/shop/map; back returns correctly
- [ ] Interruption matrix tested (call/background/kill/low-memory)
- [ ] Settings immediate/persist/reset; defaults are the design
- [ ] Credits/licences/version/diagnostics complete and reachable
- [ ] Boot-to-play timed on device; gates FE1–FE6 stated
