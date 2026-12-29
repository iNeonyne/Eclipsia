#!/usr/bin/env python3
"""Fix separation cuts in Elyra master sprite sheet (candidate test art).

Works at the 256x384 pixel grid, upscales x2 NEAREST to 512x768 cells.
- removes opaque near-white background wedges trapped inside silhouettes
- removes neighbour slivers / stray dots
- removes pale neighbour finger spike by LEFT glove
- inpaints purple neighbour strands crossing RIGHT thigh/boot
- extends cut scarf/dress tails (BACK right, LEFT right, RIGHT left)
  into flowing tattered points cloned from each tail's own texture
Design unchanged otherwise: exact approved concept, no spine cores.
"""
import math, os
from PIL import Image, ImageDraw, ImageFont

DIR = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(DIR, "elyra_sprite_master_512x768_transparent.png")
OUT_T = os.path.join(DIR, "elyra_sprite_master_512x768_fixed_transparent.png")
OUT_N = os.path.join(DIR, "elyra_sprite_master_512x768_fixed_numbered.png")
W, H = 256, 384  # pixel grid per cell

def bg_like(px):
    return px[3] > 0 and min(px[:3]) > 232 and max(px[:3]) - min(px[:3]) < 20

def components(cell, pred):
    seen, comps = set(), []
    for y in range(H):
        for x in range(W):
            if pred(cell.getpixel((x, y))) and (x, y) not in seen:
                q, pts = [(x, y)], []
                seen.add((x, y))
                while q:
                    cx, cy = q.pop(); pts.append((cx, cy))
                    for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
                        nx, ny = cx+dx, cy+dy
                        if 0 <= nx < W and 0 <= ny < H and (nx, ny) not in seen \
                           and pred(cell.getpixel((nx, ny))):
                            seen.add((nx, ny)); q.append((nx, ny))
                xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
                comps.append((pts, (min(xs), min(ys), max(xs), max(ys))))
    return comps

def clear(cell, pts):
    for x, y in pts:
        cell.putpixel((x, y), (0, 0, 0, 0))

def fringe_cleanup(cell):
    for _ in range(2):
        kill = []
        for y in range(105, H):
            for x in range(W):
                px = cell.getpixel((x, y))
                if px[3] and min(px[:3]) > 228 and max(px[:3]) - min(px[:3]) < 22:
                    if any(not (0 <= x+dx < W and 0 <= y+dy < H)
                           or cell.getpixel((x+dx, y+dy))[3] == 0
                           for dx, dy in ((1,0),(-1,0),(0,1),(0,-1))):
                        kill.append((x, y))
        clear(cell, kill)

def tail_extend(cell, side, y0, y1, peak, peak_y, notches):
    """Extend cut tail edge into flowing tattered points, cloned texture."""
    # connect strand tips separated by narrow transparent gaps
    for y in range(y0, y1):
        xs = [x for x in range(W) if cell.getpixel((x, y))[3] > 0]
        for a, b in zip(xs, xs[1:]):
            if 1 < b - a <= 6 and (a > max(xs) - 32 if side == "right"
                                   else b < min(xs) + 32):
                ca, cb = cell.getpixel((a, y)), cell.getpixel((b, y))
                mid = tuple((ca[i] + cb[i]) // 2 for i in range(3)) + (255,)
                for x in range(a + 1, b):
                    cell.putpixel((x, y), mid)
    raw_edges = {}
    for y in range(y0, y1):
        row = [x for x in range(W) if cell.getpixel((x, y))[3] > 0]
        if row:
            raw_edges[y] = max(row) if side == "right" else min(row)
    # trim strand-tip segments protruding past the smoothed edge (dash bars)
    for y in range(y0, y1):
        if y not in raw_edges:
            continue
        win = sorted(raw_edges[yy] for yy in range(y - 4, y + 5) if yy in raw_edges)
        sedge = win[len(win) // 2]
        if side == "right":
            clear(cell, [(x, y) for x in range(sedge + 4, W)
                         if cell.getpixel((x, y))[3]])
        else:
            clear(cell, [(x, y) for x in range(0, sedge - 3)
                         if cell.getpixel((x, y))[3]])
    raw_edges = {}
    for y in range(y0, y1):
        row = [x for x in range(W) if cell.getpixel((x, y))[3] > 0]
        if row:
            raw_edges[y] = max(row) if side == "right" else min(row)
    for y in range(y0, y1):
        if y not in raw_edges:
            continue
        # median-smoothed edge: isolated strand tips must not spawn dashes
        win = sorted(raw_edges[yy] for yy in range(y - 4, y + 5) if yy in raw_edges)
        edge = win[len(win) // 2]
        epx = cell.getpixel((raw_edges[y], y))
        # tail ranges are all cloth; light fringe edge pixels must not
        # skip rows (that created horizontal dash bars)
        t = (y - y0) / max(1, (y1 - y0))
        # smooth flowing bump, tapering to points at both ends
        bump = peak * math.sin(math.pi * t) ** 1.15
        # gentle tattered undulation, long period (no sawtooth)
        tooth = 2.2 * (0.5 + 0.5 * math.sin(y * 0.16 + 0.8)) \
              + 1.4 * (0.5 + 0.5 * math.sin(y * 0.047))
        ext = bump - tooth
        for ny, depth, width in notches:  # soft V notches between strands
            ext -= depth * max(0.0, 1.0 - abs(y - ny) / width) ** 1.5
        ext = int(round(ext))
        if bump > 5:
            ext = max(ext, 2)
        if ext <= 0:
            continue
        actual = raw_edges[y]
        # fill any gap between actual silhouette and smoothed edge, then extend
        if side == "right":
            xs = range(min(actual, edge) + 1, edge + ext + 1)
        else:
            xs = range(edge - ext, max(actual, edge))
        for x in xs:
            if not (0 <= x < W):
                continue
            d = abs(x - edge) + 1
            sx = edge - 1 - int(d * 0.7) % 4 if side == "right" \
                else edge + 1 + int(d * 0.7) % 4
            # diagonal-sheared 3x3 average clone: no horizontal streaks
            sy = y - d // 2
            vals = []
            for oy in range(-4, 5):
                for ox in (-1, 0, 1):
                    px = cell.getpixel((max(0, min(W-1, sx+ox)),
                                        max(0, min(H-1, sy+oy))))
                    if px[3] and min(px[:3]) < 205:
                        vals.append(px[:3])
            if vals:
                r = sum(v[0] for v in vals) // len(vals)
                g = sum(v[1] for v in vals) // len(vals)
                b = sum(v[2] for v in vals) // len(vals)
            else:
                r, g, b = epx[:3]
            shade = 1.0 - 0.010 * d
            cell.putpixel((x, y), (int(r*shade), int(g*shade), int(b*shade), 255))

def fix_cell(idx, cell):
    # 1. opaque background wedges (large bg-like components; hair glints are tiny)
    for pts, bbox in components(cell, bg_like):
        if len(pts) >= 50 or (len(pts) >= 8 and bbox[1] > 140):
            clear(cell, pts)
    # 2. stray dots / neighbour sliver (keep halo segments, y<55)
    for pts, bbox in components(cell, lambda px: px[3] > 0):
        if len(pts) < 15 and bbox[1] >= 55:
            clear(cell, pts)
    if idx == 1:  # BACK: black neighbour sliver right of dress tail
        for pts, bbox in components(cell, lambda px: px[3] > 0):
            if bbox[0] > 165 and bbox[1] > 200 and len(pts) < 600:
                clear(cell, pts)
    if idx == 2:  # LEFT: pale neighbour finger spike left of glove
        kill = [(x, y) for y in range(128, 164) for x in range(78, 96)
                if (px := cell.getpixel((x, y)))[3] and px[0] > 165 and px[0] > px[2] + 18]
        clear(cell, kill)
    if idx == 3:  # RIGHT: purple neighbour strands crossing thigh/boot
        def purple(px):
            return px[3] and px[2] > px[0] + 18 and px[2] > px[1] + 28 and px[0] < 135
        for y in range(170, 352):
            for x in range(102, 128):
                if purple(cell.getpixel((x, y))):
                    repl = None
                    # vertical clone along thigh/boot first: horizontal
                    # nearest-neighbour created stripe banding
                    for dy in (8, -8, 14, -14, 22, -22, 32, -32):
                        if 0 <= y + dy < H:
                            px = cell.getpixel((x, y + dy))
                            if px[3] and not purple(px) and min(px[:3]) < 215:
                                repl = px; break
                    for sx in range(x + 1, min(W, x + 30)) if repl is None else []:
                        px = cell.getpixel((sx, y))
                        if px[3] and not purple(px):
                            repl = px; break
                    if repl is None:
                        for sx in range(x - 1, max(-1, x - 30), -1):
                            px = cell.getpixel((sx, y))
                            if px[3] and not purple(px):
                                repl = px; break
                    if repl:
                        cell.putpixel((x, y), repl)
    fringe_cleanup(cell)
    # 3. rebuild cut tails as flowing tattered points
    if idx == 1:   # BACK dress tail, right edge
        tail_extend(cell, "right", 228, 342, 10, 285,
                    [(262, 3, 10), (298, 3, 11), (326, 2, 8)])
    if idx == 2:   # LEFT scarf+dress tail, right edge (was straight vertical)
        tail_extend(cell, "right", 140, 352, 17, 245,
                    [(192, 4, 11), (238, 5, 12), (284, 4, 11), (320, 3, 9)])
    if idx == 3:   # RIGHT scarf tail, left edge (was straight vertical)
        tail_extend(cell, "left", 105, 352, 15, 235,
                    [(168, 3, 11), (214, 5, 12), (262, 4, 11), (308, 3, 9)])
    return cell

def main():
    src = Image.open(SRC).convert("RGBA")
    cells = []
    for i in range(4):
        x0 = 64 + i * 576
        cell = src.crop((x0, 64, x0 + 512, 64 + 768)).resize((W, H), Image.NEAREST)
        cells.append(fix_cell(i, cell).resize((512, 768), Image.NEAREST))
    sheet = Image.new("RGBA", (2368, 896), (0, 0, 0, 0))
    for i, c in enumerate(cells):
        sheet.alpha_composite(c, (64 + i * 576, 64))
    sheet.save(OUT_T)
    # numbered presentation sheet, same layout as before
    num = Image.new("RGB", (2368, 936), (247, 244, 238))
    d = ImageDraw.Draw(num)
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34)
    except OSError:
        font = ImageFont.load_default()
    labels = ["1  FRONT", "2  BACK", "3  LEFT", "4  RIGHT"]
    for i, c in enumerate(cells):
        x0 = 64 + i * 576
        num.paste(c, (x0, 64), c)
        d.rectangle([x0, 64, x0 + 511, 64 + 767], outline=(190, 182, 170), width=2)
        tw = d.textlength(labels[i], font=font)
        d.text((x0 + (512 - tw) / 2, 848), labels[i], fill=(35, 32, 30), font=font)
    num.save(OUT_N)
    # verify
    for i in range(4):
        x0 = 64 + i * 576
        cell = sheet.crop((x0, 64, x0 + 512, 832))
        gap = sheet.crop((x0 + 512, 0, x0 + 576, 896)) if i < 3 else None
        print(i + 1, "bbox", cell.getbbox(),
              "gap_alpha_max", gap.getchannel("A").getextrema()[1] if gap else "-")
    print("saved", OUT_T, OUT_N)

if __name__ == "__main__":
    main()
