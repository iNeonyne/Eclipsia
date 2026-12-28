# pixfix — Playbook (Eclipsia)

> ⚠️ **NOT INSTALLED (2026-12-28):** this tool is not on the current machine — the earlier toolchain was wiped. Installed locally only: **Blazium, Blender, Git LFS** (machine-local). This file is a historical reference: do **not** run its commands, do not assume its paths/versions exist, and treat every KEEP/REVIVED/default verdict below as superseded unless struck text says otherwise. Reinstall only via an approved ticket with licence/version/hash recorded.


> ⚠️ **DELETED 2026-12-27 — historical record only. Do not run, do not re-download without Neonyne go.** See BOUNDARIES.md rule 7 and `tools/APPS.md (machine-local record, wiped/not in repo)`.


## Version / path / licence
- **0.2.0** (HEAD `73ffde4`, lovelaced/pixfix), binary `tools/bin/pixfix (machine-local, wiped)` (5.8 MB, built `cargo build --release --locked -p pixfix`), **MIT**. Local record: `tools/APPS.md (machine-local record, wiped/not in repo)` (built 2026-12-27 after explicit approval despite execution-risk check).
~~- Context: **3D isometric, pixel-texture, mobile-only Android, Blazium/Godot, agents headless**. pixfix is the **default cut route** for generated/painted assets needing transparency.~~ — SUPERSEDED: NOT INSTALLED 2026-12-28 (historical verdict only).

## Eclipsia use
- **Default asset cut: pixfix chroma-key (per-asset key colour) + despill/choke.** Generate/paint the subject on a flat key colour opposite/absent from the subject, cut to transparent PNG, clean the edge, trim, binary alpha.
- Applies to: alpha-card textures (foliage, banners, fences), decal sprites, billboard/VFX elements, icon/prop cutouts, any generated asset whose model cannot emit true transparency.
- Secondary pixfix features (grid snap, palette, sheet split, analyze) only when ticketed — the cut route deliberately disables quantise/grid damage (below).

## When NOT to use
- Opaque tiling 3D textures (ground/wall albedo): no cut needed; chroma work only adds edge damage.
- Subjects whose colours unavoidably include every candidate key (then: paint/generate with real alpha, or manual mask in LibreSprite/Krita — do not force a bad key).
- Soft/alpha-gradient art (smoke, glow) where binary alpha destroys the effect — ticket must specify blended-alpha route instead.
- rembg/BiRefNet: **deleted 2026-12-27, not the route** (OOM on this VM). Do not reinstall as a shortcut.

## Per-asset key colour rule (hard rule)
Choose key **opposite/absent from subject**, record `key_colour` in the asset manifest:
- White bad for crystal/marble/white hair/highlights (white-key shrine roof got holes where highlights connected to bg).
- Magenta bad for purple/corruption subjects. Green bad for foliage. Black bad for dark cloak/outline art.
- Generate on flat key: no shadow, gradient, checkerboard, floor plane, or baked ground shadow. Neutral midday upper-left light; no baked light/shadow/base in the asset itself.

## Step workflow
1. Pick + record key colour before generation; prompt/paint flat key background.
2. Cut with pixfix chroma (command below; tolerance tuned: 0.25 starting point for noisy generated keys, upstream default 0.05 is too tight and leaves fringe).
3. **Despill/choke (mandatory second half):** choke key-tinted edge pixels ~1px (≤2 passes — more eats thin tips), despill/unmix key colour in ~2px edge band, trim to content, force binary alpha 0/255. (Studio PIL step; pixfix alone left 400–701 magenta edge px on shrine test, combined route = 0 fringe / 0 interior, ~1.4 s/asset.)
4. Validate: fringe count = 0, interior key-colour count = 0, previews on dark + light + saturated backgrounds, silhouette intact (thin tips, holes where intended only).
5. Record in manifest: `key_colour`, `cut_route: pixfix-chroma+despill/choke`, tolerance, choke passes. Import to Blazium as cutout (alpha scissor) unless ticket says blended.

## Exact headless / agent commands
```bash
# Default cut (per-asset key, e.g. magenta FF00FF — substitute recorded key)
tools/bin/pixfix (machine-local, wiped) --no-config process in.png out.png \
  --chroma-key FF00FF --chroma-tolerance 0.25 \
  --no-quantize --grid-size 2 --overwrite
# Inspect first if unsure (no writes)
tools/bin/pixfix (machine-local, wiped) --no-config analyze in.png
tools/bin/pixfix (machine-local, wiped) --version
tools/bin/pixfix (machine-local, wiped) process --help   # full flag list for pinned build
```

- `--no-config`: ignore any `.pixfix.toml` in cwd — pipeline must be reproducible from the command alone.
- `--no-quantize --grid-size 2`: preserve high detail; grid snap/quantise defaults would coarsen Eclipsia's detailed style. (`--min-confidence 1.0` was the earlier `--remove-bg` test setting to disable grid snap; chroma route uses grid-size 2 per adopted default.)
- `--remove-bg --bg-color FFFFFF` is **not** default for saturated keys (flood-fill left 7,682 interior px on shrine test); reserve for ticketed white/neutral cases with evidence.
- `--chroma-key` is global (interior regions included) and repeatable for multiple keys — powerful and dangerous if key colour exists inside subject.
- Speed ~1.0–1.3 s/image locally; batch sequentially, one asset per invocation for clear failure isolation; `--json` available for machine-readable results.

## Gotchas
- Tolerance too low = fringe halo; too high = subject colours eaten (especially near-key hues). Tune per asset, record value; validate counts, don't eyeball only.
- Grid-size 2 causes slight pixelation — accepted trade-off of adopted route; if a hero asset shows damage, ticket an exception with side-by-side proof, don't silently change defaults.
- Choke trims thin tips (antennae, leaf points, crystal spikes): preview silhouette before/after.
- Generated "flat" keys are rarely flat (noise/gradient): that's why tolerance 0.25 + despill exists. A gradient key = regenerate, not tolerance 0.6.
- Semi-transparent edge pixels from generation become binary alpha: check edge stair-stepping at in-game size on mobile viewport.
- Interior key-coloured details (magenta gem on magenta key) will be cut out — key choice prevents this; QC interior count catches it.

## QC checklist
- [ ] PASS/FAIL: key colour recorded, absent from subject, flat in source.
- [ ] PASS/FAIL: fringe = 0, interior key px = 0, alpha binary, trimmed (PIL counts in ticket).
- [ ] PASS/FAIL: dark/light/saturated previews clean; silhouette/tips intact vs source.
- [ ] PASS/FAIL: manifest `cut_route` + tolerance + choke passes recorded.
- [ ] NOT RUN (state it): in-engine cutout sorting/alpha-test look until Blazium capture; device until built.

## Verdict
~~**KEEP — default cut route** (pixfix chroma + despill/choke). Alternatives need ticketed evidence beating 0-fringe/0-interior at ~1.4 s.~~ — SUPERSEDED: NOT INSTALLED 2026-12-28 (historical verdict only).

## Sources
- Local: `tools/APPS.md (machine-local record, wiped/not in repo)` (build, cut tests, combined-route adoption 2026-12-27).
- https://github.com/lovelaced/pixfix
