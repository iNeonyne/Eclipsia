# gdtoolkit (gdlint/gdformat/gdparse/gdradon) — Playbook (Eclipsia)

> Locks: BOUNDARIES PB-D1–PB-D15 — HD-2D 256×384 8/16, 12 shards separate, navy violation, RED telegraphs, gl_compatibility, pitch −35.264°, mobile-only Android.
> Owner: gdtoolkit (gdlint/gdformat/gdparse/gdradon). Status (verified 2026-12-28): INSTALLED. gdtoolkit 4.8.0. Precedence: `../../studio/OPERATING-CONTRACT.md` §1 (7-step order) — exact pointer, variants are defects. Tool status: `../BOUNDARIES.md`.

## Verified commands (2026-12-28)

```sh
export PATH="$HOME/workspace/tools/bin:$PATH"
gdlint --version            # gdlint 4.8.0
gdlint path/to/script.gd    # lint; exit 0 = clean, non-zero = problems
gdlint -d                   # dump default config to gdlintrc
gdformat --check path/to/script.gd   # check only, do not write
gdformat --diff path/to/script.gd    # show diff, do not write
gdformat path/to/script.gd           # format in place (ticket scope only)
gdparse --version; gdradon --version # parser / complexity metrics
```

## Eclipsia use

- GDScript lint/format gate for Blazium code tickets; run on changed
  files, report PASS/FAIL honestly — lint-clean is not gameplay proof.
- `gdformat` in place only inside a ticket's declared file scope;
  never reformat the tree as a side effect. Config (`gdlintrc`/
  `gdformatrc`) changes are pipeline decisions (role 12).
- Independent code QC (role 11) re-runs lint on the integrated tree;
  makers never self-QC code. pre-commit 4.7.0 (installed, tools/bin)
  may wire gdtoolkit hooks — see ktx-rfxgen-ci-linters.md.

## Sources

- Installed `--help`/`--version` (2026-12-28); `~/workspace/tools/ENV.md`.
- Internal: `../40-coding-gdscript-architecture-testing-optimization.md`.
