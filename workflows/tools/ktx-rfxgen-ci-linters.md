# KTX-Software + rfxgen + CI linters — Playbook (Eclipsia)

> Locks: BOUNDARIES PB-D1–PB-D15 — HD-2D 256×384 8/16, 12 shards separate, navy violation, RED telegraphs, gl_compatibility, pitch −35.264°, mobile-only Android.
> Owner: KTX-Software + rfxgen + CI linters. Status (verified 2026-12-28): INSTALLED. KTX-Software 4.4.2, rfxgen 5.0, actionlint 1.7.12, shellcheck 0.12.0, pre-commit 4.7.0. Precedence: `../../studio/OPERATING-CONTRACT.md` §1 (7-step order) — exact pointer, variants are defects. Tool status: `../BOUNDARIES.md`.

## Verified commands (2026-12-28)

```sh
export PATH="$HOME/workspace/tools/bin:$PATH"
ktx --version               # ktx version: v4.4.2 (also toktx/ktxinfo/ktx2check/ktxsc/ktx2ktx2)
actionlint --version        # 1.7.12 — lint GitHub Actions workflows
shellcheck --version        # 0.12.0 — lint shell scripts
pre-commit --version        # 4.7.0 — hook runner (gdtoolkit hooks available)
rfxgen --generate coin --output coin.wav   # retro SFX preset (ENV.md route)
```

## Eclipsia use

- KTX2/Basis encoding only where topic 41/52 budgets call for it;
  never blanket VRAM compression on pixel atlases/UI/hero sprites,
  and never KTX2/WebP inside engine GLBs until Blazium smoke proof
  (BOUNDARIES GLB rule: only `gltfpack -noq -kn -km`).
- rfxgen: SFX generation route (jsfxr/Audacity/LMMS/SoX NOT
  installed); listening verdict = Neonyne, NOT RUN until heard.
- actionlint/shellcheck/pre-commit: pipeline hygiene (role 12);
  lint-clean is not proof the workflow/game works. `.github/` changes
  remain core-owned; these tools only check.

## Sources

- Installed `--version` outputs (2026-12-28); `~/workspace/tools/ENV.md`.
