# Local tree vs GitHub mirror 27b6615 (staging compare only, no fetch/push)

Staging clone: `~/workspace/.eclipsia-stage-upload` at
`27b6615c4839dbb3d11402ebb73726c29a11b16b` "Archive sync 2026-12-27:
studio cycles, writer lead, skills, game/docs (candidate, Gate 1A
0/2)", working tree clean. No routine fetch performed; comparison
is local files vs local staging checkout of the mirrored commit.

## Result (SHA-256 manifest compare, 2026-12-27 Cycle 3)
- **game/ vs ~/workspace/Eclipsia** (Assets, Tools, ProjectSettings,
  Packages, Docs, Maps, ArtSource256, README, THIRD_PARTY):
  mirror 5,138 files, local 5,137, **same 5,137, changed 0,
  only-local 0, only-mirror 1** (`.gitignore`).
  → Local game tree is byte-identical to mirror 27b6615 at compare
  time. Cycle-3 prep lives in `studio-prep/`, not yet integrated —
  nothing local is ahead of the mirror in game scope.
- **docs/ vs handoff docs**: mirror 62 files (broader collection:
  PROGRESS, CHANGELOG, canon, bible, etc.), handoff 12; all 12
  handoff files **identical** in mirror, changed 0, only-local 0.
  Doc 06 + mirror + staging all SHA-256 `36436ebb…`;
  gdd-canon local = staging `303ed39f…`.
- Mirror is **source only** (no APK/draft release in this commit
  per coordinator context); nothing here authorises publish.

Caveat: other leads were prepping in parallel; if any integrate
into the live tree after this compare, re-run before quoting.
