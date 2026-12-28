# Playbook: uv / uvx — agent Python runner for Eclipsia

> ⚠️ **NOT INSTALLED (2026-12-28):** this tool is not on the current machine — the earlier toolchain was wiped. Installed locally only: **Blazium, Blender, Git LFS** (machine-local). This file is a historical reference: do **not** run its commands, do not assume its paths/versions exist, and treat every KEEP/REVIVED/default verdict below as superseded unless struck text says otherwise. Reinstall only via an approved ticket with licence/version/hash recorded.


> Context: Eclipsia (3D isometric, pixel-texture, mobile-only Android,
> Blazium/Godot, agents headless). Agents write lots of small Python:
> asset validators/packers (PIL), manifest checks, texture/atlas QA,
> log/report crunching. uv runs those reproducibly without polluting the
> VM or the game repo. Game code is GDScript — uv never ships in the APK.

## Version / path / licence

| Item | Value |
|---|---|
| uv / uvx | **0.14.0** (both verified `--version` 2026-12-27), MIT/Apache-2.0 (Astral) |
| Binaries | `tools/bin/uv (machine-local, wiped)`, `tools/bin/uvx (machine-local, wiped)` (38 MB; SHA-256 verified at install per APPS.md) |
| System Python | python3 with PIL 10.2.0 + fontTools 4.46.0 already present (APPS.md) |
| Rule | Nothing else preinstalled: tools come on demand via uvx, pinned |

```bash
export PATH=$HOME/workspace/tools/bin:$PATH
uv --version; uvx --version; python3 --version
```

## Eclipsia use

- **On-demand tools (`uvx`):** linters/formatters/QA CLIs (e.g. `ruff`)
  without installing them into the VM or repo.
- **Single-file scripts (PEP 723):** validator/packer scripts declare
  their own deps inline; any agent runs them identically with `uv run`.
- **Project envs:** a tools subproject with `pyproject.toml` + `uv.lock`
  when a pipeline (atlas pack, manifest generation) needs a stable,
  locked dependency set.
- Reproducibility for QC: pinned tool + pinned Python = same verdict on
  re-run, which is what PASS/FAIL evidence needs.

## When NOT to use

- Not to install Python packages system-wide, into the game project, or
  as a Blazium addon — Python is agent-side tooling only.
- Not for paid-API/provider tools or anything needing signup/spend:
  `uvx <tool>` downloads from PyPI — free/open tools only, licence-check
  anything new (same rule as skills/apps).
- Not to run unreviewed code: `uvx` executes a downloaded package.
  Pin exact versions, prefer known publishers, and treat a brand-new
  tool like any new app (check first, record in APPS.md if it stays).
- Not when system python3+PIL already does it: a plain
  `python3 script.py` with stdlib/PIL is simpler and offline-safe.
- Not to manage the Android/Gradle/JDK world (see
  `android-toolchain.md`) or GDScript tests (Autowork headless).

## Pinning rules (the whole point)

1. **Tools:** always `uvx name@x.y.z`, never bare `uvx name` in tickets,
   scripts or QC commands (bare = whatever is cached/latest = drift).
2. **Scripts:** PEP 723 header with `requires-python` and exact-ish deps
   (`pillow==10.2.0` style pins for anything affecting pixels/output).
3. **Projects:** commit `pyproject.toml` **and** `uv.lock`; run with
   `uv run --locked` (fail if lock is stale) or `--frozen` in QC so a
   check never silently re-resolves.
4. **Python:** pin per script/project (`requires-python = ">=3.12,<3.13"`
   or `.python-version` via `uv python pin`); record `uv run python -VV`
   in evidence when output matters.
5. Upgrades are tickets: bump pin → re-run the validator suite → record
   in APPS.md/digest. No `@latest` in anything that gates quality.

## Step workflow

1. Decide shape: one-off tool → `uvx`; reusable script → PEP 723 file;
   multi-module pipeline → uv project with lockfile.
2. Write/run with pins (below). First run downloads into uv cache
   (`uv cache dir`) — network needed once; afterwards cache serves.
3. For QC evidence, re-run with `--locked`/`--frozen` + pinned tool and
   paste command + versions into the ticket.
4. If a tool becomes a standing dependency, record it (name, version,
   licence, why) in `tools/APPS.md (machine-local record, wiped/not in repo)`.

## Exact agent commands

```bash
export PATH=$HOME/workspace/tools/bin:$PATH

# --- one-off tools, pinned (uvx = uv tool run, ephemeral env) ---
uvx ruff@0.14.0 --version            # example pin — use the ticket's pinned version
uvx ruff@0.14.0 check game (historical name Eclipsia-Godot; machine-local, not a current repo path)/tools/
uvx --from httpie@3.2.4 http --version   # command name != package name
uvx --isolated ruff@0.14.0 check .       # ignore any installed-tool env

# --- single-file script with inline deps (PEP 723) ---
cat > /tmp/check_atlas.py <<'PY'
# /// script
# requires-python = ">=3.12,<3.13"
# dependencies = ["pillow==10.2.0"]
# ///
from PIL import Image
import sys
im = Image.open(sys.argv[1]); print(im.size, im.mode)
PY
uv run /tmp/check_atlas.py assets/atlas.png
uv add --script /tmp/check_atlas.py "numpy==2.0.0"   # edit header deps properly
uv lock --script /tmp/check_atlas.py                 # optional script lockfile

# --- ad-hoc deps without a header (exploration only, not QC) ---
uv run --no-project --with pillow==10.2.0 python -c "import PIL; print(PIL.__version__)"

# --- project with lockfile (standing pipeline) ---
cd tools/eclipsia-pipeline (machine-local, wiped)    # example location, ticket decides
uv init --python 3.12                    # only when creating; writes pyproject.toml
uv add "pillow==10.2.0"                  # updates pyproject + uv.lock + .venv
uv lock                                  # re-resolve after manual edits
uv sync --locked                         # env exactly per lock (CI/QC)
uv run --locked python pack_atlas.py     # run in synced env, no re-resolve
uv tree                                  # dependency tree for review

# --- python versions ---
uv python list --only-installed
uv python pin 3.12                       # writes .python-version (project dir)
# uv python install 3.12                 # downloads a managed CPython — ticket/network

# --- cache hygiene ---
uv cache dir; du -sh "$(uv cache dir)"
uv cache prune                           # drop stale entries when disk matters
```

Offline note: after first download, `uv run --offline` / cached `uvx`
work without network; a cold cache + no network = BLOCKED, report it
instead of falling back to unpinned system installs.

## Gotchas

- Bare `uvx ruff` runs an installed-tool copy if present, else latest —
  two agents can get different versions and different verdicts. Pin.
- `uv run` in a project dir syncs the env first (may hit network, may
  change `.venv`); `--locked`/`--frozen`/`--no-sync` for evidence runs.
- Script header must include `dependencies` even if empty, and
  `requires-python`; malformed PEP 723 blocks are silently ignored as
  comments — then imports fail confusingly. Test the exact command.
- uv may download a managed Python if the pin isn't satisfied locally —
  that's a network fetch of an interpreter; acceptable when ticketed,
  surprising otherwise. `--no-python-downloads` to forbid.
- Cache growth: uv cache + tool envs accumulate; check `du` before
  blaming disk, prune deliberately (pruning forces re-download).
- Env files: uv reads `.env` in some modes (`--env-file`/`--no-env-file`
  on tool run). Never let a stray `.env` inject config/secrets into a QC
  run; `--no-env-file` when it matters.
- Pixel-output determinism: PIL/numpy version changes can change bytes.
  Pin them in anything producing committed assets, and hash outputs.

## QC checklist

- [ ] PASS/FAIL/NOT RUN — `uv --version`/`uvx --version` = 0.14.0 recorded
- [ ] PASS/FAIL/NOT RUN — every uvx tool pinned `name@x.y.z` (no bare/@latest)
- [ ] PASS/FAIL/NOT RUN — scripts carry PEP 723 header (python + deps pinned)
- [ ] PASS/FAIL/NOT RUN — projects: `uv.lock` committed, QC ran `--locked`/`--frozen`
- [ ] PASS/FAIL/NOT RUN — new tool licence-checked + recorded in APPS.md if standing
- [ ] PASS/FAIL/NOT RUN — no system-wide installs; game repo/APK untouched by Python deps
- [ ] PASS/FAIL/NOT RUN — offline/cold-cache behaviour stated honestly if relevant

## Verdict

~~**KEEP — default agent Python runner.** uv/uvx 0.14.0, pinned tools,~~ — SUPERSEDED: NOT INSTALLED 2026-12-28 (historical verdict only).
PEP 723 scripts, locked projects. System python3+PIL stays for trivial
offline jobs; everything else goes through uv with pins.

## Sources

- Local: `tools/APPS.md (machine-local record, wiped/not in repo)`; `uv/uvx --version`, `uv tool run --help` verified 2026-12-27.
- uv docs: https://docs.astral.sh/uv/
- PEP 723 inline script metadata: https://peps.python.org/pep-0723/
