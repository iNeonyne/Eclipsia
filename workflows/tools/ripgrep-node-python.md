# ripgrep + Node + Python — Playbook (Eclipsia)

> Locks: BOUNDARIES PB-D1–PB-D15 — HD-2D 256×384 8/16, 12 shards separate, navy violation, RED telegraphs, gl_compatibility, pitch −35.264°, mobile-only Android.
> Owner: ripgrep + Node + Python. Status (verified 2026-12-28): INSTALLED. ripgrep 14.1.0 (`/usr/bin/rg`), Node v24.22.1 (`/usr/bin/node`), Python 3.12.3 (`/usr/bin/python3`, Pillow 10.2.0). Precedence: `../../studio/OPERATING-CONTRACT.md` §1 (7-step order) — exact pointer, variants are defects. Tool status: `../BOUNDARIES.md`.

## Verified commands (2026-12-28)

```sh
rg --version; node --version; python3 --version
rg -n 'pattern' workflows/roles workflows/tools   # audit greps (banned-colour, dead refs, lock drift); banned-colour grep must stay zero
python3 -c "import PIL; print(PIL.__version__)"
python3 script.py args   # pipeline scripts: independent code QC (role 11)
node script.js           # only for ticketed JS tooling; game code is GDScript
```

Heredoc rule (bug fixed 2026-12-28): arguments go **before** the
heredoc operator — `python3 - input.png <<'PY'`, never after the
terminating `PY` (that runs the argument as a shell command and
`sys.argv` is empty).

## Eclipsia use

- ripgrep: playbook audits (overlap, lock violations, dead refs),
  codebase search; respect `.gitignore`/LFS — never grep binary asset
  trees as proof of anything.
- Python: asset validators/packers (Pillow), manifest checks, studio
  validation; venv tools in `~/workspace/tools/python-tools`
  (gdtoolkit, spritepacker, pre-commit — see their files).
- Node: glTF-Transform CLI runtime + ticketed JS utilities only;
  jsfxr is NOT installed (rfxgen is the SFX route). No npm installs
  without a role-12 ticket (licence/version recorded).
- uv/uvx are NOT installed (uv.md stub truth); system Python + the
  python-tools venv is the route.

## Sources

- Installed `--version` outputs (2026-12-28); `~/workspace/tools/ENV.md`.
