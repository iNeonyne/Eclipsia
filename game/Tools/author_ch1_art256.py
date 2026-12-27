#!/usr/bin/env python3
"""Re-author Ch1 city/world/interior candidates at 256 PPU (pure 2D).

Inputs are newly generated 2x2 sheets (conceptual re-author of legacy HD
subjects, NOT an upscale of legacy sprites). This script keys the magenta
ground, hardens alpha, palette-quantizes to deliberate clusters, and places
each asset on its declared 256-PPU canvas with a foot pivot (tiles: exact
512x256 2:1 diamond, centre pivot). Outputs candidate sprites + .meta
(PPU 256, point filter, no compression, no mipmaps) + manifest.
Status stays CANDIDATE until independent QC/playtest (maker != checker).
"""
import hashlib, json, os, shutil, uuid
from PIL import Image, ImageDraw

ROOT = os.path.expanduser("~/workspace/Eclipsia")
SRC = "/tmp/eclipsia256"
SHEETS = {
    "city": "media-generation-create-a-new-2x2-sprite-sheet-0-4c96dc2a-d9d6-4ac3-8747-e2b5cc808022.webp",
    "world": "media-generation-create-a-new-2x2-sprite-sheet-0-a276105a-446d-4941-a0ea-5230c9d6f0a7.webp",
    "interior": "media-generation-create-a-new-2x2-sprite-sheet-0-e03bb49a-903a-431d-b465-cb6303aacfd2.webp",
    "tiles": "media-generation-create-a-new-2x2-sheet-of-orig-0-33a1e5bd-04ce-48f1-bf3c-e73e6cf6620c.webp",
}
# name, sheet, quadrant (col,row), canvas px @256PPU, category, legacy subject
ASSETS = [
    ("ENV_BriarfordHouse_256", "city", (0, 0), (896, 896), "city", "briarford_house_hd"),
    ("ENV_AlbaHouse_256", "city", (1, 0), (832, 768), "city", "alba_house_hd"),
    ("ENV_MarketStall_256", "city", (0, 1), (896, 768), "city", "briarford_market_stall_hd"),
    ("ENV_VillageWell_256", "city", (1, 1), (768, 896), "city", "briarford_well_hd"),
    ("ENV_AncientTree_256", "world", (0, 0), (832, 960), "world", "ancient_tree_hd"),
    ("ENV_MarbleWallBroken_256", "world", (1, 0), (832, 640), "world", "marble_wall_hd"),
    ("ENV_NavyBanner_256", "world", (0, 1), (512, 1024), "world", "navy_banner_hd"),
    ("ENV_VillageShrine_256", "world", (1, 1), (768, 640), "world", "village_shrine_hd"),
    ("ENV_AlbaHearth_256", "interior", (0, 0), (832, 768), "interior", "alba_hearth_hd"),
    ("ENV_AlbaTable_256", "interior", (1, 0), (832, 640), "interior", "alba_table_hd"),
    ("ENV_AlbaBed_256", "interior", (0, 1), (832, 640), "interior", "alba_bed_hd"),
    ("ENV_AlbaShelves_256", "interior", (1, 1), (640, 896), "interior", "alba_shelves_hd"),
    ("TIL_Grass_256", "tiles", (0, 0), (512, 256), "tile", "tile_hd_grass_a"),
    ("TIL_DirtRoad_256", "tiles", (1, 0), (512, 256), "tile", "tile_hd_dirt_a"),
    ("TIL_MarblePlaza_256", "tiles", (0, 1), (512, 256), "tile", "tile_hd_marble_plaza_a"),
    ("TIL_Floorboards_256", "tiles", (1, 1), (512, 256), "tile", "tile_hd_floorboards"),
]
PRES = os.path.join(ROOT, "Assets/Presentation/Production256")
RES = os.path.join(ROOT, "Assets/Resources/Production256")


def is_magenta(r, g, b):
    return r > 110 and g < 95 and b > 80 and (r - g) > 65 and (b - g) > 35


def key_and_trim(im):
    im = im.convert("RGB")
    px = im.load()
    alpha = Image.new("L", im.size, 0)
    ap = alpha.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b = px[x, y]
            if not is_magenta(r, g, b):
                ap[x, y] = 255
    # keep only the largest connected component: neighbouring-quadrant
    # fragments that cross the sheet midline must not leak into a sprite
    try:
        import numpy as np
        from scipy import ndimage
        mask = np.array(alpha) > 0
        labels, n = ndimage.label(mask)
        if n > 1:
            sizes = ndimage.sum(mask, labels, range(1, n + 1))
            keep = labels == (int(sizes.argmax()) + 1)
            # retain small detached details near the main body (lanterns,
            # flowers) but drop far fragments from adjacent quadrants
            ys, xs = np.where(keep)
            cy, cx = ys.mean(), xs.mean()
            for i, s in enumerate(sizes, start=1):
                if i == int(sizes.argmax()) + 1 or s < 40:
                    continue
                yy, xx = np.where(labels == i)
                if abs(yy.mean() - cy) < im.height * 0.42 and \
                        abs(xx.mean() - cx) < im.width * 0.42 and s < sizes.max() * 0.02:
                    keep |= labels == i
            alpha = Image.fromarray((keep * 255).astype("uint8"))
    except ImportError:
        pass
    out = im.convert("RGBA")
    out.putalpha(alpha)
    bbox = alpha.getbbox()
    return out.crop(bbox)


def quantize(im, colors=160):
    a = im.getchannel("A")
    rgb = Image.new("RGB", im.size, (0, 0, 0))
    rgb.paste(im, mask=a)
    q = rgb.quantize(colors=colors, method=Image.MEDIANCUT).convert("RGB")
    out = q.convert("RGBA")
    out.putalpha(a)
    return out


def meta_text(name, w, h, pivot_y):
    guid = uuid.uuid5(uuid.NAMESPACE_URL, "eclipsia256/" + name).hex
    sprite_id = hashlib.md5(("sprite/" + name).encode()).hexdigest()
    return f"""fileFormatVersion: 2
guid: {guid}
TextureImporter:
  internalIDToNameTable: []
  externalObjects: {{}}
  serializedVersion: 13
  mipmaps:
    mipMapMode: 0
    enableMipMap: 0
    sRGBTexture: 1
    linearTexture: 0
    fadeOut: 0
    borderMipMap: 0
    mipMapsPreserveCoverage: 0
    alphaTestReferenceValue: 0.5
    mipMapFadeDistanceStart: 1
    mipMapFadeDistanceEnd: 3
  bumpmap:
    convertToNormalMap: 0
    externalNormalMap: 0
    heightScale: 0.25
    normalMapFilter: 0
    flipGreenChannel: 0
  isReadable: 0
  streamingMipmaps: 0
  streamingMipmapsPriority: 0
  vTOnly: 0
  ignoreMipmapLimit: 0
  grayScaleToAlpha: 0
  generateCubemap: 6
  cubemapConvolution: 0
  seamlessCubemap: 0
  textureFormat: 1
  maxTextureSize: 2048
  textureSettings:
    serializedVersion: 2
    filterMode: 0
    aniso: 1
    mipBias: 0
    wrapU: 1
    wrapV: 1
    wrapW: 1
  nPOTScale: 0
  lightmap: 0
  compressionQuality: 50
  spriteMode: 1
  spriteExtrude: 1
  spriteMeshType: 1
  alignment: 9
  spritePivot: {{x: 0.5, y: {pivot_y}}}
  spritePixelsToUnits: 256
  spriteBorder: {{x: 0, y: 0, z: 0, w: 0}}
  spriteGenerateFallbackPhysicsShape: 1
  alphaUsage: 1
  alphaIsTransparency: 1
  spriteTessellationDetail: -1
  textureType: 8
  textureShape: 1
  singleChannelComponent: 0
  flipbookRows: 1
  flipbookColumns: 1
  maxTextureSizeSet: 0
  compressionQualitySet: 0
  textureFormatSet: 0
  ignorePngGamma: 0
  applyGammaDecoding: 0
  swizzle: 50462976
  cookieLightType: 0
  platformSettings:
  - serializedVersion: 4
    buildTarget: DefaultTexturePlatform
    maxTextureSize: 2048
    resizeAlgorithm: 0
    textureFormat: -1
    textureCompression: 0
    compressionQuality: 50
    crunchedCompression: 0
    allowsAlphaSplitting: 0
    overridden: 0
    ignorePlatformSupport: 0
    androidETC2FallbackOverride: 0
    forceMaximumCompressionQuality_BC6H_BC7: 0
  - serializedVersion: 4
    buildTarget: Android
    maxTextureSize: 2048
    resizeAlgorithm: 0
    textureFormat: -1
    textureCompression: 0
    compressionQuality: 50
    crunchedCompression: 0
    allowsAlphaSplitting: 0
    overridden: 0
    ignorePlatformSupport: 0
    androidETC2FallbackOverride: 0
    forceMaximumCompressionQuality_BC6H_BC7: 0
  spriteSheet:
    serializedVersion: 2
    sprites: []
    outline: []
    customData: 
    physicsShape: []
    bones: []
    spriteID: {sprite_id}
    internalID: 0
    vertices: []
    indices: 
    edges: []
    weights: []
    secondaryTextures: []
    spriteCustomMetadata:
      entries: []
    nameFileIdTable: {{}}
  mipmapLimitGroupName: 
  pSDRemoveMatte: 0
  userData: 
  assetBundleName: 
  assetBundleVariant: 
"""


def folder_meta(path, key):
    guid = uuid.uuid5(uuid.NAMESPACE_URL, "eclipsia256/folder/" + key).hex
    with open(path + ".meta", "w") as f:
        f.write(f"fileFormatVersion: 2\nguid: {guid}\nfolderAsset: yes\n"
                "DefaultImporter:\n  externalObjects: {}\n  userData: \n"
                "  assetBundleName: \n  assetBundleVariant: \n")


def main():
    for d in (PRES, RES, os.path.join(ROOT, "ArtSource256")):
        os.makedirs(d, exist_ok=True)
    folder_meta(PRES, "Presentation/Production256")
    folder_meta(RES, "Resources/Production256")
    sheets = {}
    for k, fn in SHEETS.items():
        sheets[k] = Image.open(os.path.join(SRC, fn)).convert("RGB")
        shutil.copy(os.path.join(SRC, fn),
                    os.path.join(ROOT, "ArtSource256", f"ch1_256_sheet_{k}.webp"))
    manifest = {"status": "candidate", "ppu": 256, "pure2d": True,
                "note": "Newly authored sheets; legacy HD used as subject/style "
                        "reference only, never upscaled. Final requires "
                        "independent QC+playtest.",
                "assets": []}
    for name, sheet, (col, row), (cw, ch), cat, legacy in ASSETS:
        im = sheets[sheet]
        qw, qh = im.width // 2, im.height // 2
        quad = im.crop((col * qw, row * qh, (col + 1) * qw, (row + 1) * qh))
        obj = key_and_trim(quad)
        if cat == "tile":
            # map authored texture onto exact 2:1 lattice diamond
            tex = obj.resize((cw, ch), Image.LANCZOS)
            mask = Image.new("L", (cw, ch), 0)
            ImageDraw.Draw(mask).polygon(
                [(cw // 2, 0), (cw - 1, ch // 2), (cw // 2, ch - 1), (0, ch // 2)],
                fill=255)
            canvas = tex.convert("RGBA")
            canvas.putalpha(mask)
            canvas = quantize(canvas, 128)
            canvas.putalpha(mask)
            pivot_y = 0.5
        else:
            pad = 16
            scale = min((cw - 2 * pad) / obj.width, (ch - 2 * pad) / obj.height)
            nw, nh = max(1, round(obj.width * scale)), max(1, round(obj.height * scale))
            resized = obj.resize((nw, nh), Image.LANCZOS)
            # re-harden alpha after resize
            a = resized.getchannel("A").point(lambda v: 255 if v >= 128 else 0)
            resized.putalpha(a)
            resized = quantize(resized)
            resized.putalpha(a)
            canvas = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
            canvas.paste(resized, ((cw - nw) // 2, ch - pad - nh), resized)
            pivot_y = 0.02
        for dest in (PRES, RES):
            p = os.path.join(dest, name + ".png")
            canvas.save(p)
            with open(p + ".meta", "w") as f:
                f.write(meta_text(name + ("/res" if dest == RES else ""), cw, ch, pivot_y))
        manifest["assets"].append({
            "name": name, "category": cat, "canvas_px": [cw, ch],
            "world_units": [cw / 256, ch / 256], "pivot": [0.5, pivot_y],
            "legacy_subject": legacy, "status": "candidate",
            "resources_key": "Production256/" + name})
        print(name, canvas.size, "from", obj.size)
    with open(os.path.join(PRES, "manifest_256.json"), "w") as f:
        json.dump(manifest, f, indent=2)
    with open(os.path.join(RES, "manifest_256.json"), "w") as f:
        json.dump(manifest, f, indent=2)
    for d in (PRES, RES):
        p = os.path.join(d, "manifest_256.json.meta")
        guid = uuid.uuid5(uuid.NAMESPACE_URL, "eclipsia256/manifest/" + d).hex
        with open(p, "w") as f:
            f.write(f"fileFormatVersion: 2\nguid: {guid}\nTextScriptImporter:\n"
                    "  externalObjects: {}\n  userData: \n  assetBundleName: \n"
                    "  assetBundleVariant: \n")
    print("assets", len(manifest["assets"]))


if __name__ == "__main__":
    main()
