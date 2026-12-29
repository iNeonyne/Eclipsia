# 83 — Front-End & Game-Flow Screens (title/pause/settings)

> Locks: BOUNDARIES PB-D1–PB-D15 (3D detailed anime, RED telegraphs, Unity URP proof, Android-only).
> Owner: this file owns front-end screens/flow incl. chapter-select screen (94 NG+/replay rules, 16 UI/HUD, 20 save impl). Precedence: `../studio/OPERATING-CONTRACT.md` §1 (7-step order). Tool status: BOUNDARIES.
> Gates: NOT RUN 2026-12-28; owner = 83 maker; unblock = body evidence.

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
                        └ Chapter select — screen/flow owned HERE (83), post-Ch1; NG+/replay rules → 94
Game ⇄ Pause (resume / journal / map / settings / save&title)
Game → Death → sanctuary respawn (no game-over screen, Canon loop)
Game → Chapter end → recap/continue (62) → Title or next chapter
```

- One flow state machine owns screens (40/66 pattern): exactly one
  screen active, transitions declared, back stack explicit. HUD,
  dialogue, shop, map are in-game layers (16/42/46/82), not
  front-end screens — pause must compose with them safely (§3).
- Title shows: game logo/icon identity (51), Continue (if save),
  version/build number small (support, 27 QA — topic 36 cut), no news/ads/store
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
  input grace = 200 ms buffer flushed on resume so buffered taps don't fire (25/42).
- Pause from dialogue/shop/map: pause layer stacks above, back
  returns to that layer, never dumps player to title accidentally.
  Save & Title from pause confirms if unsaved progress exists.
- Android lifecycle: background/call/low-memory → autosave attempt
  (D27: no hard RAM cap — 12 GB class first, ~512 MiB sprite /
  ~1.5–2 GB game guides, over-guide = WARN debt; quality presets
  in §4 are calibration, never a hard-cap fail that blocks Continue)
  + freeze; return → resume exactly or title with Continue, never
  a half-loaded scene (20/57 interruption tests). Rotation locked
  landscape in game; title/settings usable in landscape only too
  [Proposal, 29] to avoid layout doubling.

## 4. Settings (few, honest, immediate)

| Group | Settings | Owner of values |
|---|---|---|
| Graphics | quality preset (Low/Med/High), FPS cap 60/90/120-gated, render scale | 52/29 |
| Audio | master/music/SFX/voice-bark volumes, mute on background | 14 |
| Controls | aim assist strength, lock toggle/hold, joystick size/opacity, haptics on/off+strength (no form-swap/Sword/Scythe control — paused, D26; live kit = Dual daggers only) | 77/29 |
| Game/accessibility | marker mode Full/Direction/Off, damage numbers, camera shake (incl. reduced), text speed+size, flash reduction, touch-zone size | roles/09 owner (PB-D11), 16 implements; values 46/55 |

Rules: every setting applies immediately or says why not; defaults
are the designed experience; no setting required to finish Ch1;
settings persist separate from save slots (20); reset-to-defaults
per group. Accessibility is IN SCOPE baseline (PB-D11; owner
roles/09, implementation 16, this file only hosts the settings
screen): text size, reduced shake/flash, telegraph shape+colour
(never colour alone, 07), touch-zone/joystick size+opacity,
haptics off — all in Settings from Ch1. Localization/marketing stay
excluded unless reopened.

## 5. Credits, licences, legal

Credits screen: studio roles (agents named as studio), tool/engine
licences (Blazium MIT, Blender, addons), asset provenance summary
(41 manifest), font licences. Reachable from title and pause.
Version + build + save-format version shown for bug reports (27 QA; topic 36 cut);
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

Front-end uses art bible (30): colour law PB-D4/PB-D5 (white=Elyra/sanctuary/Dual daggers, purple=corruption + Elyra scarf/inside lining <15%, red=danger/telegraph, blue/navy allowed — Elyra blue spine core back only),
pixel-texture panels, Elyra/key-art framing that matches in-game
look — title is a promise the game keeps: D25 locked refs (purple
scarf + inside lining <15%, no ear units, no chest/side core, blue
segmented spine core on back, 8 orbs as drawn), idle **0 floating
crystals (D24)**, Dual crystal daggers shown only as a combat-layer
pose (D26), Sword/Scythe never in key art while paused. Buttons ≥ touch targets
(29), text legible at arm's length, greyscale-safe hierarchy (16).
No store-style banners, no fake "limited offer" anything.

## 8. Anti-patterns

Login wall · fake loading bar · settings that need restart silently ·
overwrite without naming the save · pause that doesn't pause timers ·
back button quitting the app from settings · credits buried/missing
licences · title art the game doesn't resemble.

## 9. Gates (all NOT RUN)
Owner: 83 maker; checker ≠ maker (independent code QC for code/proof; art look = Neonyne, no art-QC gate). NOT RUN as of 2026-12-28; unblock = evidence named below.

- FE1 cold boot → Continue → gameplay ≤10 s on device class (29), timed capture.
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
Chapter-select screen (owned here; NG+/replay rules 94, trials 88) and chapter-end recap arrive with Chapter 2 — a menu screen only, never a traversal border or story-flag load gate (D28: in-world regions stay proximity-load-eligible and walkable-around regardless of chapter flags),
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

## 12. Worked example, failure modes, evidence [Proposal]

### Worked example [Proposal] — returning player, interrupted
- Cold boot shows honest loading stages, then title with
  Continue highlighted and labelled as the most recent save
  (§2/§6); one tap path reaches gameplay, timed against FE1.
- In game, pause stacks above the map layer; back returns to
  the map, not to title, and timers/status/buffs stay frozen
  while paused (§3). Resume flushes buffered taps per the
  §3 input grace.
- A call backgrounds the app mid-dialogue: autosave attempt
  plus freeze, then resume exactly or title with Continue —
  never a half-loaded scene (§3, FE4).
- Settings changed in pause (e.g. reduced shake, text size)
  apply immediately, persist apart from save slots, and
  reset per group (§4, FE5).
- Chapter select does not appear in this Ch1 example: the
  screen is owned here but arrives post-Ch1 (§1/§10), with
  NG+/replay rules DEFERRED to 94.

### Failure modes [Proposal]
- Back button quits from settings, or pause dumps the player
  to title. Catch: FE2 every-screen/back-path and pause-stack
  tests against the §1 state machine.
- Overwrite/delete on an unnamed or same-target tap, or New
  Game silently replacing a save. Catch: FE3 two-step named
  confirm flows (§2).
- Corrupt/old-version slot crashes or silently wipes instead
  of showing its honest state + recovery path. Catch: FE3
  against 20 goldens (recovery policy 104).
- Pause that does not pause: timers, status durations, meal
  buff or enemy AI advancing under the pause layer. Catch:
  §3 freeze audit in FE2/FE4.
- Interruption loses progress beyond the autosave point, or
  a setting needs a silent restart. Catch: FE4 interruption
  matrix and FE5 apply/persist/reset audit.
- Credits/licences incomplete against the 41 manifest, or
  title art promising a look the game does not keep (§7).
  Catch: FE6 manifest check; art look verdict = Neonyne.

### Evidence pack (NOT RUN)
NOT RUN as of 2026-12-28. To unblock FE1–FE6, attach: timed
boot-to-play capture on the 29 device class, flow/back-path
and pause-stack test output, slot-flow results vs 20
goldens, interruption-matrix record, settings
apply/persist/reset audit, and credits/licences check vs the
41 manifest. Chapter-select and chapter-end recap legs are
DEFERRED to the post-Ch1 scope in §10. No asset is approved
or included by this section; PB-D1–PB-D15 locks apply.
