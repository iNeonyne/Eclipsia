# Source

- Origin: authored for Eclipsia by Muse, 2026-12-30. No upstream text copied.
- Licence: MIT.
- Installed: 2026-12-30. Docs-only (`SKILL.md` + this file), no scripts, free.
- Why: gap in installed coverage — `godot-combat-system` owns hitbox/hurtbox implementation, `gamedev-craft-encounters` owns telegraph/encounter fairness, and `game-feel` owns juice implementation, but no skill owned combat timing as data (startup/active/recovery/cooldown tables, cancel windows, hitstop duration, telegraph timing/shape encoding, device-measured tuning loop). Encodes the user's A-114 ruling (one crystal blade in Chapter 1, shards on attack only, no idle floating crystals) and the RED telegraph lock.
- Mirror: identical copy at `~/workspace/Eclipsia/studio/skills/combat-frame-data/` (verified by diff at install).
