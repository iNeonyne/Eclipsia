# oxipng + pngquant — Playbook (Eclipsia)

> ⚠️ **NOT INSTALLED (2026-12-28):** this tool is not on the current machine — the earlier toolchain was wiped. Installed locally only: **Blazium, Blender, Git LFS** (machine-local). This file is a historical reference: do **not** run its commands, do not assume its paths/versions exist, and treat every KEEP/REVIVED/default verdict below as superseded unless struck text says otherwise. Reinstall only via an approved ticket with licence/version/hash recorded.


> ⚠️ **pngquant DELETED 2026-12-27; oxipng kept.** See BOUNDARIES.md rule 7.


> Context: **3D isometric, pixel-texture, mobile-only Android,
> Blazium 0.9.149 (Godot 4.8 line) / GDScript, agents headless.**
> Local record: `tools/APPS.md (machine-local record, wiped/not in repo)` (demote/remove verdicts).
> Texture import contract: playbook `41-asset-pipeline-import-validation.md` §7.3.
>
> **Headline rule for both:** Blazium re-encodes PNG → `.ctex` on
> import; the source PNG is **not in the APK**. Neither tool shrinks
> the APK or VRAM residency. Real levers: dimensions, atlas packing,
> import `compress/mode` (pixel = lossless + nearest; VRAM ETC2/ASTC
> only with quality proof). Both tools are **repo/web only**.

---

## Section 1 — oxipng (lossless)

### Version / path / licence
- **oxipng 10.2.1**, `tools/bin/oxipng (machine-local, wiped)` (1.1 MB). **MIT.**
  Verified locally: `--version` → `oxipng 10.2.1`.
- Multithreaded lossless PNG/APNG optimiser: refilter + recompress +
  bit-depth/colour-type reductions that don't change pixels.

### Eclipsia use
- Shrink PNGs that live **outside** the engine: repo docs images,
  Docs Space/web images, review contact sheets, licence/provenance
  captures — anywhere bytes travel but pixels must not change.
- Pre-commit/repo hygiene on large doc PNGs, with `--dry-run` first
  to prove the saving is worth the diff churn.

### When NOT to use
- **Not an APK/VRAM optimisation.** Running it "before Blazium import
  for APK sizing" is the superseded routing (APPS.md) — zero benefit,
  extra binary diffs, false size claims.
- Not with `--alpha` on production textures/sprites: it rewrites RGB
  of fully transparent pixels ("visually lossless", technically
  lossy) — breaks fringe/despill validation, premultiplied-alpha
  assumptions and any data hidden in transparent RGB.
- Not with `--scale16` (lossy 16→8 bit) or `--strip all` (strips
  colour chunks; converts APNG → PNG) on anything colour-managed
  or animated without a ticket.
- Not in place on masters without a copy/hash: it rewrites files in
  place by default.

### Step workflow
1. Confirm the PNG is repo/web-bound, not engine-bound. Engine-bound
   → stop; fix dimensions/atlas/import mode instead.
2. `--dry-run` to measure; only proceed if saving is material.
3. Optimise to `--out`/`--dir` (or in place on a committed copy),
   `--strip safe` (keeps cICP/iCCP/sRGB/pHYs/APNG chunks).
4. PIL pixel-diff before/after: identical RGBA = PASS. Any diff
   (outside an approved `--alpha` web case) = FAIL.
5. Record before/after bytes in the ticket; don't claim APK impact.

### Exact agent commands
```bash
cd <repo-root>  # historical command; tool NOT INSTALLED
tools/bin/oxipng --version
# Measure first (writes nothing):
tools/bin/oxipng -o 4 --strip safe --dry-run image.png
# Repo/web image, explicit output:
tools/bin/oxipng -o 4 --strip safe image.png --out image.opt.png
# Batch a docs folder to an output dir (structure NOT preserved):
tools/bin/oxipng -o 4 --strip safe --recursive --dir out/ docs-img/
# Levels: -o 0 fast .. -o 6 / max slow, diminishing returns; default 2.
# Pixel-identity proof:
python3 -c "from PIL import Image;import sys; \
a=Image.open(sys.argv[1]).convert('RGBA');b=Image.open(sys.argv[2]).convert('RGBA'); \
print('IDENTICAL' if list(a.getdata())==list(b.getdata()) else 'DIFF')" \
image.png image.opt.png
```

### Gotchas / failure modes
- In-place default + recursive mode = mass binary churn in git.
  Dry-run, scope the folder, expect LFS/diff noise.
- `--strip safe` still removes text/metadata chunks — provenance
  notes embedded in PNGs are lost. Provenance lives in the manifest,
  not PNG chunks; check before stripping masters.
- Higher `-o` is not guaranteed smaller (not brute-force); `-o 4`
  is the sane repo default, `max` only for one-off web heroes.
- APNG: limited optimisation only; `--strip all` destroys animation.
- Already-optimal PNGs save ~0%; a no-op run that rewrites mtimes
  still creates diffs. `--preserve` where timestamps matter.

### QC checklist (PASS / FAIL / NOT RUN)
| Check | PASS | FAIL | NOT RUN |
|---|---|---|---|
| Target is repo/web, not engine/APK | ticket states destination | "APK size" claim | destination unstated |
| No `--alpha`/`--scale16`/`--strip all` (or ticketed) | command recorded | silent lossy flag | command unknown |
| Pixel-identical after (PIL diff) | IDENTICAL | any RGBA diff | not diffed |
| Saving measured (`--dry-run` → actual) | bytes before/after | claimed without measure | not measured |
| Metadata/provenance loss accepted | manifest holds provenance | stripped master, no record | not checked |

### Verdict (oxipng)
~~**DEMOTE — repo/web only.** Keep for docs/web PNGs with pixel-diff~~ — SUPERSEDED: NOT INSTALLED 2026-12-28 (historical verdict only).
proof. Removed from the game pipeline: engine re-encode makes it
dead weight there.

---

## Section 2 — pngquant (lossy palette)

### Version / path / licence
- **pngquant pkg 2.18.0-1build3** (binary prints libimagequant
  `4.0.3`), `tools/bin/pngquant (machine-local, wiped)` wrapper →
  `tools/pngquant/rootfs/` (Ubuntu noble deb extracted user-local,
  no colour-profile support compiled in). **GPL-3.0.**
  Verified locally: `--version`/`--help`.
- Lossy: converts 24/32-bit RGBA → ≤256-colour palette PNG with
  per-colour alpha + Floyd–Steinberg dithering. Often 60–80% smaller
  — by discarding colours permanently.

### Eclipsia use
- **Web/docs thumbnails and screenshots only**, where a human has
  accepted lossy palette reduction and the original is kept.
  Pair order if used: pngquant first (lossy), then oxipng (lossless
  squeeze of the result) — never the reverse.
- Nothing else. There is no Eclipsia game-asset use.

### When NOT to use
- **Never on sprites, tiles, UI, pixel textures, atlases, normal/
  emissive maps — ever** (APPS.md: REMOVE from game pipeline).
  Palette quantise + dithering invents/shifts colours, breaks the
  palette contract, binary-alpha/fringe validation and texel read;
  and Blazium re-encodes anyway, so APK benefit is exactly zero.
- Never in place (`--ext .png --force`) on a master: irreversible.
  Default `-fs8.png` suffix exists to protect originals; keep it.
- Never as a "palette lock" tool: Resurrect 64 is a guide, hard lock
  only on approval, and quantise-to-256 is not palette discipline.
- Colour-profile caveat: local build has no profile support —
  profiled inputs can shift. Web copies only, eyeball the result.

### Step workflow (web/docs only)
1. Confirm destination is web/docs thumbnail/screenshot; original
   kept untouched; lossy accepted in the ticket.
2. Quantise a **copy** with a quality floor (`--quality min-max`:
   below min → nothing saved, exit 99) and `--skip-if-larger`.
3. Eyeball at 100% + PIL colour count; banding/posterising on
   gradients = reject or raise quality / `--nofs` for flat graphics.
4. Optional oxipng pass on the quantized copy.
5. Record quality range, bytes before/after, original path.

### Exact agent commands
```bash
cd <repo-root>  # historical command; tool NOT INSTALLED
tools/bin/pngquant --version
# Web thumbnail copy with quality floor (never overwrite master):
tools/bin/pngquant --quality 80-95 --speed 1 --strip \
  --skip-if-larger --output thumb-q.png thumb.png
echo "exit=$?"   # 99 = below quality floor, nothing saved; 98 = skip-if-larger
# Flat graphics: disable dithering to avoid noise (watch banding):
tools/bin/pngquant --quality 85-98 --nofs --output flat-q.png flat.png
# Then lossless squeeze:
tools/bin/oxipng -o 4 --strip safe thumb-q.png
# Colour count check:
python3 -c "from PIL import Image;import sys;im=Image.open(sys.argv[1]).convert('RGBA');print(len(set(im.getdata())))" thumb-q.png
```

### Gotchas / failure modes
- Exit 99/98 are **quality gates working**, not crashes — scripts
  must handle them, not retry with lower quality silently.
- Dithering hides palette loss on photos, destroys flat pixel areas
  (noise speckle). `--nofs` flips the failure to banding. Either way
  it is wrong for pixel art — that's the point of the ban.
- `--posterize` (ARGB4444-style precision cut) has no Eclipsia use;
  engine import modes own VRAM format decisions.
- Speed 11 disables dithering and degrades quality; `--speed 1`
  for anything a human will judge.
- A quantized PNG imported into Blazium still re-encodes to `.ctex`
  from degraded pixels: smaller source, same APK, worse art.

### QC checklist (PASS / FAIL / NOT RUN)
| Check | PASS | FAIL | NOT RUN |
|---|---|---|---|
| Destination web/docs only, original kept | ticket + paths recorded | sprite/tile/UI/texture quantized | destination unstated |
| Quality floor set, exit code handled | `--quality` + exit checked | no floor / silent retry | not recorded |
| Visual check at 100% | no banding/speckle accepted | visible degradation shipped | not eyeballed |
| No in-place overwrite of master | copy/`-fs8` output | `--ext .png --force` on master | unknown |
| No APK/VRAM claim | bytes = web bytes only | game-size claim | — |

### Verdict (pngquant)
~~**DEMOTE to web/docs only; REMOVE from game pipeline.** Binary kept~~ — SUPERSEDED: NOT INSTALLED 2026-12-28 (historical verdict only).
for thumbnails/screenshots with quality floor + visual check.
Never sprites — no exceptions without Neonyne explicitly reopening
the APPS.md verdict.

## Sources
- https://github.com/oxipng/oxipng
- https://github.com/oxipng/oxipng/blob/master/MANUAL.txt
- https://docs.godotengine.org/en/4.0/tutorials/assets_pipeline/importing_images.html
- Local: `tools/APPS.md (machine-local record, wiped/not in repo)` (versions/paths, demote/remove
  verdicts, engine re-encode rationale), `tools/bin/oxipng --help`,
  `tools/bin/pngquant --help` (flags/exit behaviour verified 2026-12-27),
  `workflows/41-asset-pipeline-import-validation.md` §7.3.
