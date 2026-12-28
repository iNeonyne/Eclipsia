#!/usr/bin/env python3
"""Cycle6/7 duplicate-image export diet (all model GLBs).

Cycle6: 447 registry GLBs embedded a byte-identical region atlas;
rewritten to uri=shared/<family>.png. Cycle7 generalises: EVERY
embedded GLB image under assets/models/ (273 images, 93 unique
dir+name, most byte-identical copies) is rewritten to a canonical
shared/<image_name>.<ext> beside the GLB (hash-suffixed only when
one name carries two different images, e.g. Elyra HQ vs LOD1
ceramic/cloak), its bufferView bytes stripped, and the per-GLB
extracted sidecar PNG/JPG deleted. Zero pixel change: canonical
bytes are hash-verified against every copy they replace.
Usage: dedupe_atlas.py [--apply]  (default dry-run report)
PERF-05: dedupe_atlas.py --briar-atlas packs the 14 briar building
128px textures (+ white / white-lantern cells) into one 640px atlas
(4x4 cells, pitch 160, 16px wrap-replicated gutter so mip bleed
matches the original repeat wrap) plus a matching emission atlas
(black except window/lantern cells, energy baked /3: material
emission = white * tex * 3). UVs of inn/alba/shrine are all in
[0,1] (verified), so the repack in briarford_models.gd is exact.
Cell map must stay in sync with ATLAS_CELLS there.
"""
import hashlib, json, pathlib, struct, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MODELS = ROOT / "assets/models"
EXT = {"image/png": ".png", "image/jpeg": ".jpg"}


def parse_glb(data):
    assert data[:4] == b"glTF"
    jlen = struct.unpack("<I", data[12:16])[0]
    js = json.loads(data[20:20 + jlen])
    off = 20 + jlen
    blen = struct.unpack("<I", data[off:off + 4])[0]
    assert data[off + 4:off + 8] == b"BIN\x00"
    return js, data[off + 8:off + 8 + blen]


def build_glb(js, bin_data):
    jb = json.dumps(js, separators=(",", ":")).encode()
    jb += b" " * ((4 - len(jb) % 4) % 4)
    bb = bin_data + b"\x00" * ((4 - len(bin_data) % 4) % 4)
    total = 12 + 8 + len(jb) + 8 + len(bb)
    return (struct.pack("<III", 0x46546C67, 2, total)
            + struct.pack("<I", len(jb)) + b"JSON" + jb
            + struct.pack("<I", len(bb)) + b"BIN\x00" + bb)


def remap_buffer_views(obj, mapping):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k == "bufferView" and isinstance(v, int):
                obj[k] = mapping[v]
            else:
                remap_buffer_views(v, mapping)
    elif isinstance(obj, list):
        for v in obj:
            remap_buffer_views(v, mapping)


def embedded_images(path):
    js, bin_data = parse_glb(path.read_bytes())
    out = []
    for im in js.get("images", []):
        if "bufferView" in im:
            bv = js["bufferViews"][im["bufferView"]]
            start = bv.get("byteOffset", 0)
            out.append((im, bin_data[start:start + bv["byteLength"]]))
    return js, bin_data, out


def canonical_map(glbs):
    hashes = {}
    for p in glbs:
        _, _, images = embedded_images(p)
        for im, data in images:
            key = (p.parent, im.get("name", "image"),
                   im.get("mimeType", "image/png"))
            hashes.setdefault(key, {})[
                hashlib.sha256(data).hexdigest()] = data
    canon = {}
    for (parent, name, mime), by_hash in hashes.items():
        for h, data in by_hash.items():
            suffix = "" if len(by_hash) == 1 else "_" + h[:8]
            uri = f"shared/{name}{suffix}{EXT.get(mime, '.png')}"
            canon[(parent, name, mime, h)] = (uri, data)
    return canon


def rewrite(path, canon):
    js, bin_data, images = embedded_images(path)
    if not images:
        return None
    drop = set()
    for im, data in images:
        h = hashlib.sha256(data).hexdigest()
        uri, canon_data = canon[(path.parent, im.get("name", "image"),
                                 im.get("mimeType", "image/png"), h)]
        assert hashlib.sha256(canon_data).hexdigest() == h
        drop.add(im["bufferView"])
        del im["bufferView"]
        im.pop("mimeType", None)
        im["uri"] = uri
    views, mapping, new_bin = [], {}, bytearray()
    for i, bv in enumerate(js.get("bufferViews", [])):
        if i in drop:
            continue
        start = bv.get("byteOffset", 0)
        chunk = bin_data[start:start + bv["byteLength"]]
        new_bin += b"\x00" * ((4 - len(new_bin) % 4) % 4)
        mapping[i] = len(views)
        nv = dict(bv)
        nv["byteOffset"] = len(new_bin)
        views.append(nv)
        new_bin += chunk
    js.pop("bufferViews")
    remap_buffer_views(js, mapping)
    js["bufferViews"] = views
    js["buffers"][0]["byteLength"] = len(new_bin)
    return build_glb(js, bytes(new_bin))


def main():
    apply = "--apply" in sys.argv
    glbs = sorted(MODELS.rglob("*.glb"))
    canon = canonical_map(glbs)
    rewritten, saved, sidecars = 0, 0, []
    for p in glbs:
        _, _, images = embedded_images(p)
        new = rewrite(p, canon)
        if new is None:
            continue
        js, _ = parse_glb(new)
        assert all("bufferView" not in im for im in js.get("images", []))
        rewritten += 1
        saved += p.stat().st_size - len(new)
        for im, _ in images:
            ext = EXT.get(im.get("mimeType", "image/png"), ".png")
            s = p.parent / f"{p.stem}_{im.get('name', '')}{ext}"
            if s.exists():
                sidecars.append(s)
        if apply:
            p.write_bytes(new)
    sidecars = sorted(set(sidecars))
    print(f"glbs={len(glbs)} rewritten={rewritten} "
          f"canonical={len(canon)} sidecars={len(sidecars)} "
          f"glb_bytes_saved={saved / 1048576:.2f}MiB apply={apply}")
    if apply:
        for (parent, _n, _m, _h), (uri, data) in canon.items():
            target = parent / uri
            target.parent.mkdir(exist_ok=True)
            if target.exists():
                assert hashlib.sha256(target.read_bytes()).hexdigest() \
                    == hashlib.sha256(data).hexdigest(), target
            else:
                target.write_bytes(data)
        for s in sidecars:
            s.unlink()
            imp = pathlib.Path(str(s) + ".import")
            if imp.exists():
                imp.unlink()
        print(f"sidecars_deleted={len(sidecars)}")


# PERF-05 briar building atlas: cell order row-major, 4x4.
BRIAR_CELLS = ["banner", "brick", "door", "marble",
               "planks", "plaster", "plaster_warm", "sign",
               "slate", "stone", "thatch", "tile",
               "timber", "window", "white", "white_lantern"]
BRIAR_PITCH, BRIAR_GUTTER, BRIAR_TEX = 160, 16, 128


def _srgb_encode(linear):
    return tuple(round(255 * (12.92 * c if c <= 0.0031308
                              else 1.055 * c ** (1 / 2.4) - 0.055))
                 for c in linear)


def briar_atlas():
    from PIL import Image
    size = BRIAR_PITCH * 4
    albedo = Image.new("RGB", (size, size), (255, 255, 255))
    # Emission cells (linear glTF emissiveFactor * energy / 3,
    # sRGB-encoded for the PNG): window [1,.3231,.0273]*1.6/3,
    # lantern [1,.3813,.0482]*3/3. Everything else black.
    emission = Image.new("RGB", (size, size), (0, 0, 0))
    emis_cells = {"window": _srgb_encode(
                      (1 * 1.6 / 3, 0.3231432 * 1.6 / 3,
                       0.0273209 * 1.6 / 3)),
                  "white_lantern": _srgb_encode(
                      (1.0, 0.3813260, 0.0481718))}
    src_dir = MODELS / "buildings" / "shared"
    for i, name in enumerate(BRIAR_CELLS):
        cx, cy = (i % 4) * BRIAR_PITCH, (i // 4) * BRIAR_PITCH
        if name.startswith("white"):
            cell = Image.new("RGB", (BRIAR_PITCH, BRIAR_PITCH),
                             (255, 255, 255))
        else:
            tex = Image.open(
                src_dir / f"tex_briar_{name}_128.png").convert("RGB")
            assert tex.size == (BRIAR_TEX, BRIAR_TEX), name
            # Wrap-replicated gutter: tile 3x3, crop pitch window
            # offset by gutter, so edge/mip sampling sees the same
            # continuation as the original repeat-wrapped texture.
            tiled = Image.new("RGB", (BRIAR_TEX * 3, BRIAR_TEX * 3))
            for ty in range(3):
                for tx in range(3):
                    tiled.paste(tex, (tx * BRIAR_TEX, ty * BRIAR_TEX))
            off = BRIAR_TEX - BRIAR_GUTTER
            cell = tiled.crop((off, off, off + BRIAR_PITCH,
                               off + BRIAR_PITCH))
        albedo.paste(cell, (cx, cy))
        if name in emis_cells:
            emission.paste(Image.new(
                "RGB", (BRIAR_PITCH, BRIAR_PITCH),
                emis_cells[name]), (cx, cy))
    out_dir = MODELS / "registry" / "shared"
    for img, fname in [(albedo, "briar_building_atlas_640.png"),
                       (emission, "briar_building_emission_640.png")]:
        img.save(out_dir / fname)
        print(f"briar_atlas wrote {out_dir / fname} {img.size}")


if __name__ == "__main__":
    if "--briar-atlas" in sys.argv:
        briar_atlas()
    else:
        main()
