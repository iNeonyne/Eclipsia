# Eclipsia — Asset File Format & Export Standard

**Status:** Production standard  
**Engine:** Blazium 0.9.149 + GDScript  
**Art direction:** Pure 2D isometric pixel art  
**Related authority:** [Art & Asset Bible](04_ART_ASSET_BIBLE.md) and [Pixel Art Production Bible](../PIXEL_ART_PRODUCTION_BIBLE.md)

This document defines the interchange, source, and runtime formats for Eclipsia assets. It supplements the Art & Asset Bible; it does not override its art direction, palette semantics, asset status gates, 256 PPU rule, or quality requirements.

## 1. Format at a glance

| Asset type | Editable/source format | Runtime/export format | Notes |
|---|---|---|---|
| Characters, enemies, props, buildings, vegetation | LibreSprite `.aseprite` source where applicable | PNG | Transparent sprite images; use sheets or separate frames according to the asset spec |
| Terrain and tilesets | LibreSprite source + palette/metadata | PNG atlas or individual PNG tiles | Build production maps with Blazium `TileSet` and `TileMapLayer`; Tiled is greybox/reference only |
| Sprite animations | LibreSprite source + frame/direction metadata | PNG sheet or PNG frames + metadata | Import into Blazium `SpriteFrames`/`AnimatedSprite2D` or `AnimationPlayer` |
| VFX and telegraphs | LibreSprite source | PNG | Transparent images; preserve the palette and alpha rules |
| Pixel-art UI and icons | LibreSprite source | PNG | Use for pixel-exact artwork |
| Scalable UI symbols | SVG source (e.g. Inkscape) | SVG import or exported PNG | SVG is appropriate only where vector scaling is useful; rasterize at controlled sizes when pixel-exact output is required |
| Sound effects | Editable project/source as appropriate | WAV | Short effects; configure engine import deliberately |
| Music and ambience | DAW project/stems | OGG Vorbis | Prefer OGG for music and seamless loops; avoid MP3 for looped content |
| Dialogue source | Ink source where used | Compiled data before engine import | Compile-check with the project's pinned Ink toolchain |
| Engine scenes and reusable objects | Blazium scene | `.tscn` | Keep reusable objects and scene composition in native scenes |
| Engine resources and definitions | Blazium Resource | `.tres` | Use for reusable data such as animation, tile, material, and gameplay definitions |
| Shaders | Text source | `.gdshader` | Verify compatibility with the pinned Blazium version |
| Structured asset metadata | Human-editable source | JSON or documented tabular format | Must be versioned alongside the corresponding asset batch |

**PNG is the default interchange/runtime artwork format.** It is not the format for every asset category: audio, source projects, engine resources, shaders, and structured metadata use their appropriate formats.

## 2. Pixel-art image export rules

All new world-space production art follows the Art & Asset Bible's **256 PPU** standard. The reference 2×1 ground diamond is 512×256 pixels. UI and HUD artwork use their separate screen-space scaling rules.

For new production sprite, tile, prop, character, and world-space VFX PNGs:

- Export PNG with transparency where the asset requires it.
- Use hard pixel edges and binary alpha for sprites; semi-transparent alpha is reserved for intentional VFX/telegraph content within its approved budget.
- Use point/nearest-neighbour filtering in Blazium.
- Disable mipmaps.
- Use lossless texture import (`compress/mode=0`) unless a documented, measured exception is approved.
- Do not use JPEG for game artwork.
- Do not upscale legacy low-resolution art and relabel it as 256 PPU.
- Do not resize or resample artwork during export unless the asset specification explicitly requires it.
- Preserve declared world dimensions, cell dimensions, foot-centre pivot/anchor, frame timing, direction order, and sorting metadata.
- Avoid semi-transparent fringe pixels, matte-colour halos, accidental palette changes, and inconsistent edge treatment.

The engine re-encodes imported PNGs into its own texture resources. Source-PNG compression tools do not automatically reduce in-game texture memory or APK size. Optimize actual dimensions, atlas use, and engine import settings based on profiling. Do not apply lossy palette quantization to production sprites, tiles, or UI.

## 3. Sprite sheets and animation exports

Choose the layout per asset rather than forcing every animation into one giant sheet.

Each animation export must have a matching specification or manifest entry that records:

- Asset ID and character/enemy identity.
- Frame width and height.
- Number of frames.
- Direction count and direction ordering.
- Animation names and frame durations.
- Cell/atlas layout and any padding or extrusion.
- Foot-centre pivot/anchor and any per-frame anchor exceptions.
- Looping behavior.
- Whether frames may be mirrored (and the asymmetry/light-direction audit).
- Source file and exported PNG path.

Use separate sheets when that makes identity, animation, or revision control clearer. Keep unrelated characters, effects, and terrain sets out of one monolithic atlas.

Import the exported images into Blazium's native animation workflow, such as `SpriteFrames`/`AnimatedSprite2D` or `AnimationPlayer`, according to the behavior required. Do not require an unapproved importer plugin.

## 4. Terrain and tile assets

- Export tile artwork as PNG.
- Declare tile pixel dimensions, world dimensions, isometric shape, terrain categories, and edge/transition variants.
- Keep terrain families and transition rules organized and documented.
- Use Blazium-native `TileSet` and `TileMapLayer` for production map construction.
- Configure terrain connections, physics, navigation, occlusion, custom data, and Y-sorting in engine resources where appropriate.
- Tiled may be used for greyboxing/reference only; do not make production depend on an unapproved TMX importer.
- Validate transitions in actual scenes. A technically connected tileset is not sufficient if seams, repetition, or material boundaries look artificial.

## 5. Source files and exported files

Keep editable source artwork separate from engine-ready exports. Do not discard source files after export.

Recommended organization (adapt to the repository's existing canonical layout; do not create duplicate asset trees):

```text
assets/
  source/
    characters/
    enemies/
    environment/
    terrain/
    props/
    ui/
    vfx/
    palettes/
  export/
    characters/
    enemies/
    environment/
    terrain/
    props/
    ui/
    vfx/
  metadata/
    manifests/
    animation/
    palettes/
```

If the repository already has an established asset directory, retain it and apply this separation within that structure instead of moving files wholesale.

Use stable, descriptive filenames and IDs. Avoid ambiguous names such as `final2.png`, `new_final.png`, or `test_latest.png`. Record superseded assets as replaced in the manifest; do not silently reuse or promote them.

## 6. Metadata and asset manifest

Every production batch must include a manifest beside its metadata. Maintain the Art & Asset Bible's provenance and status requirements.

At minimum, record:

- Stable asset ID, category, purpose, and in-game use.
- Source path and exported path.
- Status: planned, in production, candidate, production, final, or replaced.
- Source format and export format.
- Dimensions, frame/cell size, frame count, and direction count where relevant.
- Declared PPU and world dimensions for world-space artwork.
- Pivot/anchor and sorting role.
- Alpha mode, filtering, compression, and mipmap policy.
- Palette and style-reference version.
- Creator/tool and version, provenance, source URL where applicable, and licence.
- Validation status, reviewer, date, and known limitations.

Do not mark an asset final solely because it exports successfully. Follow the Art & Asset Bible's independent consistency, measured QC, in-engine playtest, and applicable device-proof gates.

## 7. Audio formats

- Use WAV as the working interchange format for short sound effects.
- Use OGG Vorbis for music and ambience, especially looped material.
- Avoid MP3 for seamless loops because encoder padding can create loop gaps.
- Record sample rate, channel count, loop points, loudness target, and intended use in the audio manifest.
- Configure Blazium import/compression per asset type and test the result in-game.
- Keep editable DAW sessions and source stems separate from runtime exports.

## 8. Engine-native formats

Prefer native Blazium resources for runtime composition and data:

- `.tscn` for scenes and reusable scene instances.
- `.tres` for reusable Resources and data definitions.
- `.gdshader` for shaders.
- GDScript for behavior and tooling.
- JSON or a documented tabular format for interchange metadata where a native Resource is not appropriate.

Do not hand-edit generated import caches or engine-generated texture cache files. Do not commit generated caches or build outputs unless a project-specific rule explicitly requires them.

## 9. Validation before integration

Before integrating an asset batch, validate:

1. File opens and exports correctly from its source tool.
2. Dimensions, frame grid, direction order, and transparency match the spec.
3. Pixel density, world size, pivot, and isometric alignment are correct.
4. Palette semantics, lighting direction, outline, and identity are consistent.
5. Alpha edges contain no accidental fringe or halo.
6. Animation frames remain consistent and readable.
7. Asset sorting and collision footprint work in the actual scene.
8. The asset reads at gameplay scale with the real camera, HUD, and touch controls.
9. Import settings preserve pixel quality.
10. Memory and performance implications are understood for representative Android scenes.
11. Manifest, provenance, licence, and status are complete.
12. Independent QC is completed before promotion to final.

Visual acceptance must follow the backgrounds, silhouette, scale, colour-vision, sorting, and readability tests in the Art & Asset Bible. Capture and inspect the actual Blazium renderer output; code inspection alone is not visual validation.

## 10. Decision rule

When a format or pipeline choice is uncertain:

1. Prefer the simplest lossless, well-supported format.
2. Preserve editable source files.
3. Use PNG as the default artwork interchange format.
4. Use Blazium-native resources for runtime composition.
5. Prototype and measure before adopting a new importer, packer, plugin, or lossy format.
6. Update this document and the Art & Asset Bible when an approved standard changes.

Do not introduce a new asset format or external pipeline dependency merely because it is available.
