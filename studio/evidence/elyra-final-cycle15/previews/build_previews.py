#!/usr/bin/env python3
"""Elyra cycle15 lane6: dark-town previews from locked refs, crystals ditched.

Locked refs (outside repo, read-only):
  ~/workspace/elyra-res/front-fixed-512x768-128c.png
  ~/workspace/elyra-res/back-fixed-512x768-128c.png
  ~/workspace/elyra-res/side-nocore-512x768-128c.png
Town background: existing capture
  studio/evidence/ef9-recapture-cycle10/town_plaza_wide.png (1280x720),
  graded dark here (multiply + blue tint + vignette). This is a graded
  preview backdrop, NOT an in-game night capture.

Crystal removal: refs are on pure black with the white crystal shards as
detached components. Foreground = pixels not flood-connected to the border
through near-black; keep only the largest component (body+halo). Every
detached shard component is dropped. No pixels of the body are repainted.
"""
import hashlib, json, pathlib
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

HOME = pathlib.Path.home()
OUT = pathlib.Path(__file__).resolve().parent
REFS = {
    "front": HOME / "workspace/elyra-res/front-fixed-512x768-128c.png",
    "back": HOME / "workspace/elyra-res/back-fixed-512x768-128c.png",
    "side": HOME / "workspace/elyra-res/side-nocore-512x768-128c.png",
}
TOWN = HOME / "workspace/Eclipsia/studio/evidence/ef9-recapture-cycle10/town_plaza_wide.png"
NEAR_BLACK = 36  # sum(R,G,B) threshold for background flood


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def cutout(path):
    im = Image.open(path).convert("RGB")
    a = np.array(im).astype(int)
    near = a.sum(axis=2) <= NEAR_BLACK
    lab, n = ndimage.label(near, structure=np.ones((3, 3)))
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    bg = np.isin(lab, list(border))
    fg = ~bg
    lab2, n2 = ndimage.label(fg, structure=np.ones((3, 3)))
    sizes = ndimage.sum(fg, lab2, range(1, n2 + 1))
    keep = int(np.argmax(sizes)) + 1
    mask = lab2 == keep
    dropped = sorted((int(s) for i, s in enumerate(sizes) if i + 1 != keep), reverse=True)
    rgba = np.dstack([np.array(im), (mask * 255).astype(np.uint8)])
    out = Image.fromarray(rgba, "RGBA")
    ys, xs = np.where(mask)
    bbox = (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1)
    return out, bbox, dropped


def dark_town():
    im = Image.open(TOWN).convert("RGB")
    a = np.array(im).astype(np.float32)
    a *= np.array([0.30, 0.34, 0.48], dtype=np.float32)  # dark + blue night tint
    h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    d = np.sqrt(((xx - w / 2) / (w * 0.62)) ** 2 + ((yy - h / 2) / (h * 0.72)) ** 2)
    a *= np.clip(1.12 - 0.55 * d, 0.45, 1.12)[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGB")


def main():
    metrics = {"refs": {}, "town_source": str(TOWN), "town_sha256": sha(TOWN),
               "near_black_threshold_sum": NEAR_BLACK, "crystals": "ditched (0 kept)"}
    cuts = {}
    for name, path in REFS.items():
        cut, bbox, dropped = cutout(path)
        cut.save(OUT / f"elyra_{name}_nocrystal_alpha_512x768.png")
        cuts[name] = cut.crop(bbox)
        metrics["refs"][name] = {
            "source": str(path), "sha256": sha(path), "size": list(Image.open(path).size),
            "body_bbox": list(bbox), "dropped_detached_components": len(dropped),
            "dropped_component_sizes_px": dropped,
            "note": "dropped = white crystal shards (+ any tiny detached specks); largest component = body+halo kept verbatim",
        }

    canvas = dark_town().convert("RGBA")  # 1280x720 = 1x
    target_h, feet_y = 560, 688
    centres = {"front": 300, "back": 640, "side": 980}
    shadow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    placed = {}
    for name in ("front", "back", "side"):
        c = cuts[name]
        w = round(c.width * target_h / c.height)
        fig = c.resize((w, target_h), Image.NEAREST)
        x = centres[name] - w // 2
        y = feet_y - target_h
        sd.ellipse([centres[name] - w * 0.34, feet_y - 14, centres[name] + w * 0.34, feet_y + 12],
                   fill=(0, 0, 0, 150))
        placed[name] = (fig, x, y)
        metrics["refs"][name]["placed_1x"] = {"x": x, "y": y, "w": w, "h": target_h, "feet_y": feet_y}
    canvas.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(6)))
    for name in ("front", "back", "side"):
        fig, x, y = placed[name]
        canvas.alpha_composite(fig, (x, y))

    p1 = OUT / "preview_elyra_locked_darktown_1x.png"
    p2 = OUT / "preview_elyra_locked_darktown_2x.png"
    canvas.convert("RGB").save(p1)
    canvas.resize((canvas.width * 2, canvas.height * 2), Image.NEAREST).convert("RGB").save(p2)
    metrics["previews"] = {
        p1.name: {"size": list(canvas.size), "sha256": sha(p1), "order_left_to_right": ["front", "back", "side"]},
        p2.name: {"size": [canvas.width * 2, canvas.height * 2], "sha256": sha(p2),
                  "derivation": "exact 2x NEAREST upscale of the 1x preview"},
        "town_grade": "existing daylight capture multiplied RGB x(0.30,0.34,0.48) + vignette; not an in-game night capture",
        "look_verdict_user": "NOT RUN",
    }
    (OUT / "metrics.json").write_text(json.dumps(metrics, indent=2) + "\n")
    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
