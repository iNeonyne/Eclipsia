# Workspace optimization scout — 2026-12-27

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


Disk: 150 GB total, 11 GB used (8%), 139 GB free. Workspace 7.3 GB, 92,931 files.
No urgency — optimizations are about agent speed/clarity, not space pressure.
Playbooks used: 22 tools, 41 asset pipeline, 08 performance (via find_playbook.py).

## Applied (safe, verified)
- Deleted hash-identical duplicate Blazium template APKs in
  `tools/blazium/downloads/` (android_debug 147 MB + android_release 126 MB);
  identical copies remain in `tools/blazium/export_templates/0.9.149.release/`
  (md5 verified before deletion). Freed ~273 MB.
- Deleted 164 `__pycache__` directories (regenerated automatically).

## Proposals — need naming/decision, NOT applied
1. Old 2D reference art: `your_files/ch1-assets` 604 MB + `Eclipsia-Godot/assets`
   188 MB. Keep as reference/palette or delete — Neonyne names it (unique art).
2. Stale staging dirs: `.eclipsia-github-stage` 261 MB, `eclipsia-upload` 109 MB,
   `studio-prep` 73 MB, `gamedev-skills-review` 17 MB, `agents/` 32 MB.
   Delete only when named (canon/unique-source rule).
3. Android toolchain duplicates: cmdline-tools 16.0 (159 MB) + latest (147 MB);
   build-tools 34/35/36/36.1 (~595 MB); platforms 34/35/36 (~393 MB).
   Keep only target API 36 set after a build proof — saves ~700 MB.
4. `Eclipsia-Godot/.godot` import cache 157 MB: prune between cycles only,
   never while agents build (regeneration cost > space saved).
5. `space-versions` 473 MB: system-managed, do not touch manually.
6. Kept on purpose: Blazium editor zip + Material Maker tarball (provenance/
   reinstall), all AppImages (Krita/Inkscape/LMMS/Audacity), Blender/Blazium.

## Agent-speed rules going forward
- Search with find_playbook.py / targeted paths, never whole-workspace grep
  (92,931 files, mostly tools).
- One copy of every installer/template; hash-verify before deleting duplicates.
- Model work: max ~3-4 parallel Blender jobs (4 CPU / 7.8 GB RAM VM).
