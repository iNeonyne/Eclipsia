#!/usr/bin/env python3
"""Volume pass for Elyra HD-2D: global directional shading on every rig part
(same coordinate field => no seams), warm rim on light-facing edges, violet
ambient occlusion on shadow edges + lower body, blurred silhouette layer,
faceted shard, soft directional ground-shadow texture."""
import os, shutil
import numpy as np
from PIL import Image, ImageFilter

SRC = os.path.expanduser("~/workspace/your_files/elyra-hd2d-8dir/parts")
OUT = os.path.expanduser("~/workspace/your_files/elyra-hd2d-volume/parts")
PROJ = os.path.expanduser("~/workspace/Eclipsia-Godot/assets/characters/elyra_hd2d_volume")
DIRS = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
PARTS = ["cloak", "leg_l", "leg_r", "torso", "head", "full"]
os.makedirs(OUT, exist_ok=True); os.makedirs(PROJ, exist_ok=True)

def shade(img):
    a = np.asarray(img).astype(np.float32)
    h, w = a.shape[:2]
    alpha = a[..., 3] / 255.0
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    # Light from upper-left (matches town sun read): bright NW, violet SE falloff.
    field = 1.16 - 0.42 * (xx / w) - 0.10 * (yy / h)
    # Cylindrical volume: darken toward silhouette edges, keep centre lit.
    # Edge distance proxy via blurred alpha.
    blur = np.asarray(Image.fromarray((alpha * 255).astype(np.uint8))
                      .filter(ImageFilter.GaussianBlur(14))).astype(np.float32) / 255.0
    field *= 0.72 + 0.38 * np.clip(blur * 1.6, 0, 1)
    # Ground AO: legs/hem sink into shadow.
    field *= 1.0 - 0.22 * np.clip((yy / h - 0.72) / 0.28, 0, 1)
    rgb = a[..., :3] * field[..., None]
    # Warm key tint on lit side, violet fill on shadow side.
    lit = np.clip(field - 0.95, 0, 0.35)[..., None]
    shd = np.clip(0.88 - field, 0, 0.4)[..., None]
    rgb += lit * np.array([46, 30, 6], np.float32)
    rgb += shd * np.array([16, 4, 42], np.float32)
    # Rim: alpha edge facing upper-left gets warm highlight; SE edge deepens.
    gx = np.zeros_like(alpha); gy = np.zeros_like(alpha)
    gx[:, 1:] = alpha[:, 1:] - alpha[:, :-1]
    gy[1:, :] = alpha[1:, :] - alpha[:-1, :]
    rim = np.clip(gx + gy, 0, 1) * alpha
    rim = np.asarray(Image.fromarray((rim * 255).astype(np.uint8))
                     .filter(ImageFilter.GaussianBlur(1.2))).astype(np.float32) / 255.0
    rgb += rim[..., None] * np.array([120, 92, 40], np.float32)
    dark = np.clip(-(gx + gy), 0, 1) * alpha
    rgb *= 1.0 - 0.35 * dark[..., None]
    out = np.dstack([np.clip(rgb, 0, 255), a[..., 3]]).astype(np.uint8)
    return Image.fromarray(out, "RGBA")

for d in DIRS:
    for p in PARTS:
        im = Image.open(f"{SRC}/elyra_{d}_{p}.png").convert("RGBA")
        shade(im).save(f"{OUT}/elyra_{d}_{p}.png")
    # Blurred dark-violet silhouette for back layer / cast feel.
    full = Image.open(f"{SRC}/elyra_{d}_full.png").convert("RGBA")
    sil = Image.new("RGBA", full.size, (18, 8, 34, 255))
    sil.putalpha(full.getchannel("A").filter(ImageFilter.GaussianBlur(7)))
    sil.save(f"{OUT}/elyra_{d}_silhouette.png")

# Faceted shard: split faces light/shadow + bright core edge.
sh = Image.open(f"{SRC}/crystal_shard_2d.png").convert("RGBA")
a = np.asarray(sh).astype(np.float32); h, w = a.shape[:2]
yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
face = np.where(xx < w * 0.46, 1.12, 0.62) * (1.05 - 0.35 * yy / h)
rgb = a[..., :3] * face[..., None]
rgb += (np.abs(xx - w * 0.46) < 2)[..., None] * np.array([70, 70, 80], np.float32)
Image.fromarray(np.dstack([np.clip(rgb, 0, 255), a[..., 3]]).astype(np.uint8)).save(f"{OUT}/crystal_shard_2d.png")

# Soft directional ground shadow: radial falloff, denser contact core.
S = 512
yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
r = np.sqrt(((xx - S/2) / (S*0.48))**2 + ((yy - S/2) / (S*0.30))**2)
alpha = np.clip(1 - r, 0, 1) ** 1.7 * 0.52 + np.clip(1 - r * 2.1, 0, 1) ** 2 * 0.38
sh_img = np.zeros((S, S, 4), np.uint8)
sh_img[..., 0], sh_img[..., 1], sh_img[..., 2] = 16, 10, 30
sh_img[..., 3] = (np.clip(alpha, 0, 0.82) * 255).astype(np.uint8)
Image.fromarray(sh_img).save(f"{OUT}/ground_shadow.png")

for f in os.listdir(OUT):
    shutil.copy(f"{OUT}/{f}", f"{PROJ}/{f}")
print("volume parts:", len(os.listdir(OUT)), "->", PROJ)
