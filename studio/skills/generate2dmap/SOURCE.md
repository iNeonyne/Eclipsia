# Source

- Repo: https://github.com/0x0funky/agent-sprite-forge
- Path: `skills/generate2dmap`
- Commit: `3cb9cd672c4b35dc4fa20a07774a9f82e4fe438a`
- Licence: MIT (full text in `LICENSE-upstream.txt`)
- Installed: 2026-12-29, user approved "Install generate2dmap script
  skill" after warning (script-bearing + credit generation routes).
  Cherry-pick only, Eclipsia override appended to SKILL.md.
- Script review 2026-12-29: 40 Python scripts + JS page assets.
  No direct network/API-key code in this skill's scripts; generation is
  delegated to generate2dmedia route_media.py via printed "next" steps
  (top_down, side_view, scene_words) — gated by override.
  subprocess: hd2d_stage (Blender), side_view. Deletes: scene_motion
  rmtree own work/stage dirs, side_view_bake/map_bundle unlink temp.
  No script executed at install; no credit spend.
