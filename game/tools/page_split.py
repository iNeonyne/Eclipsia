#!/usr/bin/env python3
"""Cycle14 per-state page split pipeline (code-only, dry-run safe).

Residency context (D27, cycle16): NO hard RAM cap; static
worst resident 914.23 MiB is over the ~512 MiB sprite guide
(WARN/optimization debt, not a FAIL gate solely on budget;
was D23 256 max-safe); S2 planner bound
54 + 72 + 37.47 = 163.47 MiB is within guide arithmetic only,
because the per-state split pages it
prices do not exist yet and the adapter flag is default-off
(studio/evidence/residency-cycle12/, budget-cycle13/). This
tool builds those pages on COPIES: it never writes shipped
assets unless --allow-asset-write is passed explicitly (asset
adoption still needs Neonyne's go + .import generation +
loader/flag integration; none of that happens here).

Split rule (dir-half, pages <= 2048, zero padding):
- Cast wired sets (cast8dir/core8dir .tres) and Elyra body /
  baked-shard pages: one group per (set, state/action). The 8
  dirs split into halves in DIRS8 order (s,se,e,ne,n,nw,w,sw):
  half0 = s,se,e,ne and half1 = n,nw,w,sw.
  Each half page is frames_per_dir cols x 4 dir rows of
  256x384 cells, so width = frames*256 (<=1792 for the widest
  state, attack 7f) and height = 1536: both <= 2048, and the
  two halves sum to exactly the planner group cost
  (cast_residency.gd STATE_RGBA_MIB / ELYRA_ACTION_RGBA_MIB),
  with no padded cells inflating residency.
- Boss phase page (no dirs; anims <state>_p2/_p3): one group
  per phase, cells stream-packed into an exact-tiling page
  <=2048 (24 cells -> 1536x1536), again zero padding.
- Byte-identical source pages with identical cell mapping are
  emitted once; later groups alias the canonical pages but
  keep their own .tres, so anim names/speed/loop still differ
  where the source differs (Elyra body attack_sword 11fps /
  attack_scythe 9fps -> attack_dual pages, shards talk ->
  idle pages). Re-emitting the pages would recreate the
  duplicate waste the audit already FAILs.
- Each canonical group gets one SpriteFrames .tres
  referencing its half pages, so the existing adapter
  contract (one planner gid -> one registered path) can point
  cast:<set>:<state> at the state .tres and loading it pulls
  exactly that state's two halves. Elyra's code-built loader
  still expects one texture per action; its split .tres /
  halves are pipeline output for the integrator, not wired.

Modes:
  plan            scan + report, write nothing (default)
  split --out D   write half pages + .tres + manifest.json
                  under D, then verify; refuses D inside
                  game/assets without --allow-asset-write
  verify --out D  re-verify an existing split against the
                  sources + manifest (hash/pixel/anim/coverage)
Exit 0 iff the mode's checks pass. Verification is exact:
every source cell appears exactly once across the output,
decoded RGBA pixels are identical cell-for-cell, animation
name/order/durations/speed/loop are preserved, every output
page is <=2048 in both dims, and group RGBA MiB equals the
planner cost parsed from cast_residency.gd where one exists.
No .import sidecars are generated: import params are recorded
in the manifest as a proposal for the adoption step.
"""
import argparse
import hashlib
import json
import pathlib
import re
import sys

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
CELL_W, CELL_H = 256, 384
MAX_PAGE = 2048
DIRS8 = ["s", "se", "e", "ne", "n", "nw", "w", "sw"]
HALVES = [DIRS8[:4], DIRS8[4:]]
CELL_MIB = CELL_W * CELL_H * 4 / 1048576  # 0.375
DEFAULT_RES_PREFIX = "res://assets/characters/split/"


class SplitError(ValueError):
    pass


def sha256_file(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()


def rgba_mib(w, h):
    return w * h * 4 / 1048576


def alpha_audit(path):
    """Alpha-integrity audit of one atlas/page PNG.

    Palette (FASTOCTREE) quantization of RGBA rewrites opaque
    alpha 255 -> 254 and seeds stray low alpha, so shipped
    core8dir/cast8dir atlases measure semi-transparent share
    ~1.0 in every cell even where source frames are hard-alpha
    (studio/evidence/cast-cycle20/ REPORT.md S2). The signature
    is alpha-254 pixels outnumbering alpha-255: a genuinely
    semi-transparent page (death fade, baked shadow) keeps its
    opaque body at 255. Split pages paste source pixels exact,
    so splitting a quantized source silently inherits the
    defect into the shipping pages; split() refuses such
    sources unless explicitly overridden.
    """
    with Image.open(path) as img:
        mode = img.mode
        hist = img.convert("RGBA").getchannel("A").histogram()
    return {
        "mode": mode,
        "alpha0": hist[0],
        "semi": sum(hist[1:255]),
        "alpha254": hist[254],
        "alpha255": hist[255],
        "quantized_alpha": hist[254] > hist[255] and hist[254] > 0,
    }


# --- planner constants (parsed, never restated) -----------------

def planner_constants(gd_path=None):
    """STATE/ELYRA costs + caps from cast_residency.gd."""
    gd = pathlib.Path(gd_path or ROOT / "scripts/world/"
                      "cast_residency.gd").read_text()

    def const(name, _seen=()):
        # Numeric literal, or compat alias chain (D27:
        # MAX_SAFE_MIB := GUIDE_MIB := 512.0).
        if name in _seen:
            raise SplitError(
                f"planner const {name} alias cycle")
        m = re.search(
            rf"const {name} := ([\d.]+|[A-Z_][A-Z0-9_]*)\b", gd)
        if not m:
            raise SplitError(f"planner const {name} not found")
        value = m.group(1)
        if value[0].isdigit():
            return float(value)
        return const(value, _seen + (name,))

    def table(name):
        m = re.search(rf"const {name} := \{{(.*?)\}}", gd, re.S)
        if not m:
            raise SplitError(f"planner table {name} not found")
        return {k: float(v) for k, v in
                re.findall(r'"(\w+)": ([\d.]+)', m.group(1))}

    return {
        "state_mib": table("STATE_RGBA_MIB"),
        "elyra_mib": table("ELYRA_ACTION_RGBA_MIB"),
        "elyra_cap": const("ELYRA_CAP_RGBA_MIB"),
        "cast_cap": const("CAST_CACHE_CAP_RGBA_MIB"),
        "overhead": const("OVERHEAD_RESERVE_RGBA_MIB"),
        "max_safe": const("MAX_SAFE_MIB"),
    }


# --- .tres parsing -----------------------------------------------

_EXT_RE = re.compile(
    r'\[ext_resource type="Texture2D" path="([^"]+)" id="([^"]+)"\]')
_SUB_RE = re.compile(
    r'\[sub_resource type="AtlasTexture" id="([^"]+)"\]\n'
    r'atlas = ExtResource\("([^"]+)"\)\n'
    r'region = Rect2\((\d+), (\d+), (\d+), (\d+)\)')
_TOKEN_RE = re.compile(
    r'\{"duration": ([\d.]+), "texture": SubResource\("([^"]+)"\)\}'
    r'|"loop": (true|false), "name": &"([^"]+)", "speed": ([\d.]+)')


def parse_tres(path):
    """-> {ext: {id: path}, anims: [{name, loop, speed,
    frames: [{duration, ext_id, region:[x,y,w,h]}]}]}"""
    text = pathlib.Path(path).read_text()
    ext = {m.group(2): m.group(1) for m in _EXT_RE.finditer(text)}
    subs = {}
    for m in _SUB_RE.finditer(text):
        if m.group(2) not in ext:
            raise SplitError(f"{path}: AtlasTexture {m.group(1)} "
                             f"refs unknown ext {m.group(2)}")
        subs[m.group(1)] = (m.group(2),
                            [int(v) for v in m.groups()[2:]])
    anims, pending = [], []
    for m in _TOKEN_RE.finditer(text):
        if m.group(2) is not None:
            if m.group(2) not in subs:
                raise SplitError(f"{path}: frame refs unknown "
                                 f"sub {m.group(2)}")
            ext_id, region = subs[m.group(2)]
            pending.append({"duration": float(m.group(1)),
                            "ext_id": ext_id, "region": region})
        else:
            if not pending:
                raise SplitError(f"{path}: anim {m.group(4)} "
                                 "has no frames")
            anims.append({"name": m.group(4),
                          "loop": m.group(3) == "true",
                          "speed": float(m.group(5)),
                          "frames": pending})
            pending = []
    if pending or not anims:
        raise SplitError(f"{path}: trailing frames / no anims")
    used = [f for a in anims for f in a["frames"]]
    if len(used) != len(subs):
        raise SplitError(f"{path}: {len(subs)} AtlasTextures but "
                         f"{len(used)} frame refs (orphan/dup)")
    return {"ext": ext, "anims": anims}


def resolve_ext(ext_path, tres_path, game_root):
    if ext_path.startswith("res://"):
        return pathlib.Path(game_root) / ext_path[len("res://"):]
    return pathlib.Path(tres_path).parent / ext_path


def _check_cell(region, page_size, where):
    x, y, w, h = region
    if (w, h) != (CELL_W, CELL_H):
        raise SplitError(f"{where}: region {region} is not a "
                         f"{CELL_W}x{CELL_H} cell")
    if x % CELL_W or y % CELL_H or x < 0 or y < 0 \
            or x + w > page_size[0] or y + h > page_size[1]:
        raise SplitError(f"{where}: region {region} unaligned/"
                         f"outside page {page_size}")


# --- group planning ------------------------------------------------

def _dirhalf_group(family, set_id, state, group_id, tres_rel,
                   src_png, src_rel, anims_by_dir, planner_mib):
    dirs = [d for d in DIRS8 if d in anims_by_dir]
    if dirs != DIRS8:
        raise SplitError(f"{group_id}: dirs {sorted(anims_by_dir)} "
                         f"!= 8-dir set {DIRS8}")
    frames = {len(anims_by_dir[d]["frames"]) for d in DIRS8}
    if len(frames) != 1:
        raise SplitError(f"{group_id}: frames/dir not uniform "
                         f"{sorted(frames)}")
    n_frames = frames.pop()
    page_w, page_h = n_frames * CELL_W, 4 * CELL_H
    if page_w > MAX_PAGE or page_h > MAX_PAGE:
        raise SplitError(f"{group_id}: dir-half page "
                         f"{page_w}x{page_h} exceeds {MAX_PAGE} "
                         f"({n_frames} frames/dir); needs a "
                         "finer split than dir-half")
    with Image.open(src_png) as img:
        page_size = img.size
    pages, out_anims, seen_src = [], [], set()
    for half, half_dirs in enumerate(HALVES):
        cells = []
        for row, d in enumerate(half_dirs):
            anim = anims_by_dir[d]
            out_frames = []
            for col, fr in enumerate(anim["frames"]):
                _check_cell(fr["region"], page_size, group_id)
                src = tuple(fr["region"][:2])
                if src in seen_src:
                    raise SplitError(f"{group_id}: source cell "
                                     f"{src} used twice")
                seen_src.add(src)
                dst = [col * CELL_W, row * CELL_H]
                cells.append({"anim": anim["name"], "frame": col,
                              "src": list(src), "dst": dst})
                out_frames.append({"duration": fr["duration"],
                                   "page": half, "dst": dst})
            out_anims.append({"name": anim["name"],
                              "loop": anim["loop"],
                              "speed": anim["speed"],
                              "frames": out_frames})
        pages.append({"half": half, "dirs": half_dirs,
                      "width": page_w, "height": page_h,
                      "rgba_mib": rgba_mib(page_w, page_h),
                      "cells": cells})
    total = sum(p["rgba_mib"] for p in pages)
    if planner_mib is not None and abs(total - planner_mib) > 1e-9:
        raise SplitError(f"{group_id}: split {total} MiB != "
                         f"planner cost {planner_mib} MiB")
    return {"group_id": group_id, "family": family,
            "set_id": set_id, "state": state,
            "source_tres": tres_rel, "source_png": src_rel,
            "source_sha256": sha256_file(src_png),
            "source_size": list(page_size),
            "frames_per_dir": n_frames, "pages": pages,
            "anims": out_anims, "rgba_mib": total,
            "planner_mib": planner_mib, "alias_of": None}


def _phase_group(set_id, phase, tres_rel, src_png, src_rel, anims):
    with Image.open(src_png) as img:
        page_size = img.size
    flat = [(a, i, fr) for a in anims
            for i, fr in enumerate(a["frames"])]
    n = len(flat)
    # Exact tiling only: a padded page would cost more than the
    # cells it carries and silently break the planner bound.
    best = None
    for cols in range(1, MAX_PAGE // CELL_W + 1):
        if n % cols:
            continue
        rows = n // cols
        w, h = cols * CELL_W, rows * CELL_H
        if w <= MAX_PAGE and h <= MAX_PAGE:
            key = (max(w, h), -cols)
            if best is None or key < best[0]:
                best = (key, cols, rows, w, h)
    if best is None:
        raise SplitError(f"boss-phase {phase}: {n} cells cannot "
                         f"tile a <={MAX_PAGE} page exactly")
    _, cols, _rows, page_w, page_h = best
    cells, out_anims, seen_src = [], [], set()
    for idx, (anim, frame_idx, fr) in enumerate(flat):
        _check_cell(fr["region"], page_size, f"boss-phase {phase}")
        src = tuple(fr["region"][:2])
        if src in seen_src:
            raise SplitError(f"boss-phase {phase}: source cell "
                             f"{src} used twice")
        seen_src.add(src)
        dst = [(idx % cols) * CELL_W, (idx // cols) * CELL_H]
        cells.append({"anim": anim["name"], "frame": frame_idx,
                      "src": list(src), "dst": dst})
        if frame_idx == 0:
            out_anims.append({"name": anim["name"],
                              "loop": anim["loop"],
                              "speed": anim["speed"], "frames": []})
        out_anims[-1]["frames"].append(
            {"duration": fr["duration"], "page": 0, "dst": dst})
    return {"group_id": f"boss-phase:{set_id}:{phase}",
            "family": "boss-phases", "set_id": set_id,
            "state": phase, "source_tres": tres_rel,
            "source_png": src_rel,
            "source_sha256": sha256_file(src_png),
            "source_size": list(page_size),
            "frames_per_dir": None,
            "pages": [{"half": 0, "dirs": [], "width": page_w,
                       "height": page_h,
                       "rgba_mib": rgba_mib(page_w, page_h),
                       "cells": cells}],
            "anims": out_anims,
            "rgba_mib": rgba_mib(page_w, page_h),
            "planner_mib": None, "alias_of": None}


def _rel(path, game_root):
    try:
        return str(pathlib.Path(path).relative_to(game_root))
    except ValueError:
        return str(path)


def plan_tres(tres_path, family, set_id, game_root, planner):
    """Plan all groups in one SpriteFrames .tres.

    family: cast | elyra-body | elyra-shards | boss-phases.
    Cast/elyra anims are <state>_<dir>; boss anims <state>_pN.
    """
    tres_path = pathlib.Path(tres_path)
    parsed = parse_tres(tres_path)
    tres_rel = _rel(tres_path, game_root)
    groups = []
    if family == "boss-phases":
        by_phase = {}
        for anim in parsed["anims"]:
            state, _, phase = anim["name"].rpartition("_")
            if not re.fullmatch(r"p\d+", phase) or not state:
                raise SplitError(f"{tres_path}: anim "
                                 f"{anim['name']} is not "
                                 "<state>_pN")
            by_phase.setdefault(phase, []).append(anim)
        for phase in sorted(by_phase):
            anims = by_phase[phase]
            ext_ids = {f["ext_id"] for a in anims
                       for f in a["frames"]}
            if len(ext_ids) != 1:
                raise SplitError(f"{tres_path} {phase}: frames "
                                 "span multiple pages")
            src = resolve_ext(parsed["ext"][ext_ids.pop()],
                              tres_path, game_root)
            groups.append(_phase_group(
                set_id, phase, tres_rel, src, _rel(src, game_root),
                anims))
        return groups

    by_state = {}
    for anim in parsed["anims"]:
        state, _, d = anim["name"].rpartition("_")
        if d not in DIRS8 or not state:
            raise SplitError(f"{tres_path}: anim {anim['name']} "
                             "is not <state>_<dir8>")
        by_state.setdefault(state, {})[d] = anim
    for state in by_state:  # tres order = state order
        anims_by_dir = by_state[state]
        ext_ids = {f["ext_id"] for a in anims_by_dir.values()
                   for f in a["frames"]}
        if len(ext_ids) != 1:
            raise SplitError(f"{tres_path} {state}: frames span "
                             "multiple pages")
        src = resolve_ext(parsed["ext"][ext_ids.pop()],
                          tres_path, game_root)
        if family == "cast":
            if state not in planner["state_mib"]:
                raise SplitError(f"cast state {state!r} has no "
                                 "planner cost in "
                                 "cast_residency.gd STATE_RGBA_MIB")
            group_id = f"cast:{set_id}:{state}"
            planner_mib = planner["state_mib"][state]
        elif family == "elyra-body":
            key = "attack" if state.startswith("attack_") else state
            if key not in planner["elyra_mib"]:
                raise SplitError(f"elyra action {state!r} has no "
                                 "planner cost")
            group_id = f"elyra:{key}"
            planner_mib = planner["elyra_mib"][key]
        elif family == "elyra-shards":
            group_id = f"elyra-shards:{state}"
            planner_mib = None  # baked fallback: unaccounted
        else:
            raise SplitError(f"unknown family {family!r}")
        groups.append(_dirhalf_group(
            family, set_id, state, group_id, tres_rel, src,
            _rel(src, game_root), anims_by_dir, planner_mib))
    return groups


def _page_signature(group):
    """Cell mapping only: alias eligibility is page identity.
    Anim name/speed/loop/duration live in the group's own
    .tres and may legitimately differ on identical pages."""
    return json.dumps(
        [(p["width"], p["height"],
          [(c["anim"].rpartition("_")[2], c["frame"],
            c["src"], c["dst"]) for c in p["cells"]])
         for p in group["pages"]], sort_keys=True)


def _output_base(group):
    if group["family"] == "cast":
        return f"{group['set_id']}_{group['state']}_dirhalf"
    if group["family"] in ("elyra-body", "elyra-shards"):
        layer = "body" if group["family"] == "elyra-body" \
            else "shards"
        return f"elyra_{group['state']}_{layer}_dirhalf"
    return f"{group['set_id']}_phase{group['state'][1:]}_split"


def plan_all(game_root=ROOT, families=None):
    """Discover the shipped oversize families and plan them."""
    game_root = pathlib.Path(game_root)
    planner = planner_constants(
        game_root / "scripts/world/cast_residency.gd")
    cast_dir = game_root / "assets/characters/cast_ch1"
    elyra_dir = game_root / "assets/characters/elyra_ch1"
    jobs = []
    for tres in sorted(cast_dir.glob("*_cast8dir_spriteframes.tres")) \
            + sorted(cast_dir.glob("*_core8dir_spriteframes.tres")):
        set_id = tres.name.rsplit("_", 2)[0]
        jobs.append((tres, "cast", set_id))
    boss = cast_dir / "corrupted_remnant_boss_phases_spriteframes.tres"
    jobs.append((boss, "boss-phases", "corrupted_remnant_boss"))
    jobs.append((elyra_dir / "elyra_body_spriteframes.tres",
                 "elyra-body", "elyra"))
    jobs.append((elyra_dir / "elyra_shards_spriteframes.tres",
                 "elyra-shards", "elyra"))
    groups = []
    for tres, family, set_id in jobs:
        if families and family not in families:
            continue
        groups.extend(plan_tres(tres, family, set_id,
                                game_root, planner))
    # Alias dedupe: identical source bytes + identical cell
    # mapping within a family emit pages once; the alias group
    # keeps its own .tres pointing at the canonical pages.
    canonical = {}
    for group in groups:
        base = _output_base(group)
        group["tres_file"] = f"{base}_spriteframes.tres"
        # Boss phases share one source page but cover disjoint
        # cells; they are never aliases of each other.
        key = (group["family"], group["source_sha256"],
               _page_signature(group)) \
            if group["family"] != "boss-phases" \
            else ("boss-phases", group["state"])
        if key in canonical:
            canon = canonical[key]
            group["alias_of"] = canon["group_id"] + ":" \
                + canon["state"]
            group["pages"] = [dict(p, shared=True)
                              for p in canon["pages"]]
        else:
            for page in group["pages"]:
                suffix = f"{page['half']}" \
                    if len(group["pages"]) > 1 else ""
                page["file"] = f"{base}{suffix}.png"
                page["shared"] = False
            canonical[key] = group
    return {"planner": planner, "groups": groups}


def totals(plan):
    groups = plan["groups"]
    canon = [g for g in groups if not g["alias_of"]]
    alias = [g for g in groups if g["alias_of"]]
    src_pages = {g["source_png"] for g in groups}
    canon_src = {}
    for g in canon:
        canon_src.setdefault(g["source_png"], g["source_size"])
    out_pages = [p for g in canon for p in g["pages"]]
    return {
        "groups": len(groups), "canonical_groups": len(canon),
        "alias_groups": len(alias),
        "tres_files": len(groups),
        "source_pages": len(src_pages),
        "distinct_source_pages": len(canon_src),
        "output_pages": len(out_pages),
        "output_oversize_pages": sum(
            1 for p in out_pages
            if max(p["width"], p["height"]) > MAX_PAGE),
        "cells": sum(len(p["cells"]) for p in out_pages),
        "output_rgba_mib": round(
            sum(p["rgba_mib"] for p in out_pages), 4),
        "distinct_source_rgba_mib": round(sum(
            rgba_mib(*size) for size in canon_src.values()), 4),
    }


# --- writing -------------------------------------------------------

def render_tres(group, res_prefix):
    pages = group["pages"]
    n_sub = sum(len(a["frames"]) for a in group["anims"])
    lines = [f'[gd_resource type="SpriteFrames" '
             f'load_steps={n_sub + len(pages) + 1} format=3]', ""]
    for i, page in enumerate(pages):
        lines.append(f'[ext_resource type="Texture2D" '
                     f'path="{res_prefix}{page["file"]}" '
                     f'id="{i + 1}_half{i}"]')
    lines.append("")
    sub_ids, n = {}, 0
    for anim in group["anims"]:
        for frame in anim["frames"]:
            n += 1
            sub_ids[(anim["name"], len(
                [k for k in sub_ids if k[0] == anim["name"]]))] = n
            x, y = frame["dst"]
            lines += [
                f'[sub_resource type="AtlasTexture" '
                f'id="AtlasTexture_{n}"]',
                f'atlas = ExtResource("{frame["page"] + 1}'
                f'_half{frame["page"]}")',
                f'region = Rect2({x}, {y}, {CELL_W}, {CELL_H})',
                ""]
    anim_strs = []
    for anim in group["anims"]:
        frames = ", ".join(
            f'{{"duration": {f["duration"]:.3f}, "texture": '
            f'SubResource("AtlasTexture_'
            f'{sub_ids[(anim["name"], i)]}")}}'
            for i, f in enumerate(anim["frames"]))
        anim_strs.append(
            f'{{"frames": [{frames}], '
            f'"loop": {str(anim["loop"]).lower()}, '
            f'"name": &"{anim["name"]}", '
            f'"speed": {anim["speed"]:.1f}}}')
    lines += ["[resource]",
              "animations = [" + ", ".join(anim_strs) + "]", ""]
    return "\n".join(lines)


def split(plan, out_dir, game_root=ROOT,
          res_prefix=DEFAULT_RES_PREFIX, allow_asset_write=False,
          allow_quantized_alpha=False):
    out_dir = pathlib.Path(out_dir).resolve()
    assets = (pathlib.Path(game_root) / "assets").resolve()
    if not allow_asset_write and (
            out_dir == assets or assets in out_dir.parents):
        raise SplitError(
            f"refusing to write split pages into shipped assets "
            f"({out_dir}); dry-run elsewhere, adoption needs "
            "--allow-asset-write + owner go")
    if not allow_quantized_alpha:
        bad = []
        seen = set()
        for group in plan["groups"]:
            if group["alias_of"]:
                continue
            src = pathlib.Path(game_root) / group["source_png"]
            if not src.exists():
                src = pathlib.Path(group["source_png"])
            if str(src) in seen or not src.exists():
                continue
            seen.add(str(src))
            audit = alpha_audit(src)
            if audit["quantized_alpha"]:
                bad.append(f"{group['source_png']} "
                           f"(mode={audit['mode']} "
                           f"alpha254={audit['alpha254']} "
                           f"alpha255={audit['alpha255']})")
        if bad:
            raise SplitError(
                "refusing to split palette-quantized-alpha "
                "source(s); split pages would inherit alpha "
                "254/stray semi alpha (cast-cycle20 S2). "
                "Rebuild the atlas alpha-exact (RGBA paste, "
                "never palette-quantize RGBA) or pass "
                "--allow-quantized-alpha to override: "
                + "; ".join(bad))
    out_dir.mkdir(parents=True, exist_ok=True)
    written = {}
    for group in plan["groups"]:
        if group["alias_of"]:
            continue  # pages shared; .tres written below
        src = pathlib.Path(game_root) / group["source_png"]
        if not src.exists():  # synthetic/relative source path
            src = pathlib.Path(group["source_png"])
        with Image.open(src) as img:
            rgba = img.convert("RGBA")
        for page in group["pages"]:
            canvas = Image.new("RGBA",
                               (page["width"], page["height"]),
                               (0, 0, 0, 0))
            for cell in page["cells"]:
                sx, sy = cell["src"]
                canvas.paste(
                    rgba.crop((sx, sy, sx + CELL_W, sy + CELL_H)),
                    tuple(cell["dst"]))
            target = out_dir / page["file"]
            # Fixed compression (not optimize=True, which tries
            # every filter per page): deterministic bytes, and
            # the pipeline stays fast on 100+ large pages.
            canvas.save(target, compress_level=6)
            page["sha256"] = sha256_file(target)
            page["bytes"] = target.stat().st_size
            written[page["file"]] = page
    for group in plan["groups"]:
        for page in group["pages"]:
            if page["file"] in written:
                page["sha256"] = written[page["file"]]["sha256"]
                page["bytes"] = written[page["file"]]["bytes"]
        tres_text = render_tres(group, res_prefix)
        (out_dir / group["tres_file"]).write_text(tres_text)
        group["tres_sha256"] = hashlib.sha256(
            tres_text.encode()).hexdigest()
    manifest = {
        "tool": "game/tools/page_split.py", "cycle": 14,
        "cell": [CELL_W, CELL_H], "max_page": MAX_PAGE,
        "dirs8": DIRS8, "halves": HALVES,
        "res_prefix_proposed": res_prefix,
        "proposed_import": {"compress/mode": 0,
                            "mipmaps/generate": False,
                            "note": "lossless, mips off; .import "
                                    "sidecars are an adoption "
                                    "step, not generated here"},
        "planner": plan["planner"],
        "totals": totals(plan),
        "groups": plan["groups"],
        "adoption_owed": [
            "Neonyne go to place pages/.tres under assets + "
            "generate .import sidecars",
            "export-exclude / remove superseded whole pages "
            "(else residency + duplicate waste unchanged)",
            "register cast:<set>:<state> -> state .tres in "
            "adapter; Elyra loader two-half/.tres route",
            "flip adapter flag + main_3d call sites, frozen-"
            "tree audit rerun, device proof, independent QC",
        ],
    }
    (out_dir / "manifest.json").write_text(
        json.dumps(manifest, indent=1, sort_keys=True) + "\n")
    return manifest


# --- verification ----------------------------------------------------

def _verify_tres(group, out_dir, gid, fail):
    """Generated .tres must reproduce the anim spec exactly,
    and its ext pages must be the group's (shared) pages."""
    tres_path = out_dir / group["tres_file"]
    if not tres_path.exists():
        fail(f"{gid}: missing tres {group['tres_file']}")
        return
    if hashlib.sha256(tres_path.read_bytes()).hexdigest() \
            != group.get("tres_sha256"):
        fail(f"{gid}: tres hash mismatch")
    try:
        parsed = parse_tres(tres_path)
    except SplitError as exc:
        fail(f"{gid}: generated tres unparseable: {exc}")
        return
    ext_files = [pathlib.PurePosixPath(p).name
                 for p in parsed["ext"].values()]
    if ext_files != [p["file"] for p in group["pages"]]:
        fail(f"{gid}: tres ext pages {ext_files} != group pages")
    if [a["name"] for a in parsed["anims"]] != \
            [a["name"] for a in group["anims"]]:
        fail(f"{gid}: tres anim names/order differ")
        return
    for want_anim, got_anim in zip(group["anims"],
                                   parsed["anims"]):
        if (want_anim["loop"], want_anim["speed"]) != \
                (got_anim["loop"], got_anim["speed"]):
            fail(f"{gid}: {want_anim['name']} loop/speed differ")
        for want_f, got_f in zip(want_anim["frames"],
                                 got_anim["frames"]):
            if want_f["duration"] != got_f["duration"] or \
                    got_f["region"][:2] != want_f["dst"] or \
                    got_f["region"][2:] != [CELL_W, CELL_H]:
                fail(f"{gid}: {want_anim['name']} frame "
                     "duration/region differ")
                break


def _verify_mib(group, gid, fail):
    total = sum(p["rgba_mib"] for p in group["pages"])
    if abs(total - group["rgba_mib"]) > 1e-9:
        fail(f"{gid}: page MiB sum != group MiB")
    if group["planner_mib"] is not None and \
            abs(total - group["planner_mib"]) > 1e-9:
        fail(f"{gid}: split MiB {total} != planner "
             f"{group['planner_mib']}")


def verify(out_dir, game_root=ROOT):
    """Re-check a split dir against sources. Returns failures."""
    out_dir = pathlib.Path(out_dir)
    manifest = json.loads((out_dir / "manifest.json").read_text())
    failures = []

    def fail(msg):
        failures.append(msg)

    covered = {}  # source_png -> {(x,y): group_id}
    for group in manifest["groups"]:
        gid = group["group_id"] + ":" + group["state"]
        if group["alias_of"]:
            # Shared pages are verified under the canonical
            # group; the alias .tres (own names/speed) is not.
            _verify_tres(group, out_dir, gid, fail)
            _verify_mib(group, gid, fail)
            continue
        src = pathlib.Path(game_root) / group["source_png"]
        if not src.exists():
            src = pathlib.Path(group["source_png"])
        if sha256_file(src) != group["source_sha256"]:
            fail(f"{gid}: source {group['source_png']} changed "
                 "since split")
            continue
        with Image.open(src) as img:
            src_rgba = img.convert("RGBA")
        page_imgs = []
        for page in group["pages"]:
            target = out_dir / page["file"]
            if not target.exists():
                fail(f"{gid}: missing page {page['file']}")
                page_imgs.append(None)
                continue
            if sha256_file(target) != page.get("sha256"):
                fail(f"{gid}: page {page['file']} hash mismatch")
            with Image.open(target) as img:
                if img.size != (page["width"], page["height"]):
                    fail(f"{gid}: {page['file']} size {img.size} "
                         f"!= manifest {page['width']}x"
                         f"{page['height']}")
                if max(img.size) > MAX_PAGE:
                    fail(f"{gid}: {page['file']} {img.size} "
                         f"exceeds {MAX_PAGE}")
                if img.size[0] * img.size[1] != \
                        len(page["cells"]) * CELL_W * CELL_H:
                    fail(f"{gid}: {page['file']} has padded/"
                         "missing cells")
                page_imgs.append(img.convert("RGBA"))
            for cell in page["cells"]:
                sx, sy = cell["src"]
                dx, dy = cell["dst"]
                key = (sx, sy)
                prev = covered.setdefault(
                    group["source_png"], {}).get(key)
                if prev is not None:
                    fail(f"{gid}: source cell {key} of "
                         f"{group['source_png']} also covered "
                         f"by {prev}")
                covered[group["source_png"]][key] = gid
                if page_imgs[-1] is None:
                    continue
                want = src_rgba.crop(
                    (sx, sy, sx + CELL_W, sy + CELL_H)).tobytes()
                got = page_imgs[-1].crop(
                    (dx, dy, dx + CELL_W, dy + CELL_H)).tobytes()
                if want != got:
                    fail(f"{gid}: cell {cell['anim']}#"
                         f"{cell['frame']} pixels differ")
        _verify_tres(group, out_dir, gid, fail)
        _verify_mib(group, gid, fail)
    # Coverage: every cell of every canonical source page once.
    # (Cast sources are fully tiled by their state groups; an
    # Elyra page by its action group; boss page by both phases.)
    seen_sources = {}
    for group in manifest["groups"]:
        if not group["alias_of"]:
            seen_sources[group["source_png"]] = group["source_size"]
    for src_rel, size in seen_sources.items():
        expect = {(x, y) for x in range(0, size[0], CELL_W)
                  for y in range(0, size[1], CELL_H)}
        got = set(covered.get(src_rel, {}))
        if got != expect:
            fail(f"coverage {src_rel}: {len(got)}/{len(expect)} "
                 f"cells covered, missing="
                 f"{sorted(expect - got)[:3]} extra="
                 f"{sorted(got - expect)[:3]}")
    return failures


# --- CLI -------------------------------------------------------------

def _report(plan):
    t = totals(plan)
    p = plan["planner"]
    s2 = p["elyra_cap"] + p["cast_cap"] + p["overhead"]
    by_family = {}
    for g in plan["groups"]:
        fam = by_family.setdefault(g["family"], [0, 0, 0, 0.0])
        fam[0] += 1
        if not g["alias_of"]:
            fam[1] += 1
            fam[2] += len(g["pages"])
            fam[3] += g["rgba_mib"]
    for family in sorted(by_family):
        n, canon, pages, mib = by_family[family]
        print(f"{family:12s} groups={n} canonical={canon} "
              f"pages={pages} rgba={mib:.2f}MiB")
    print(f"total groups={t['groups']} canonical="
          f"{t['canonical_groups']} alias={t['alias_groups']} "
          f"source_pages={t['source_pages']} distinct_source="
          f"{t['distinct_source_pages']} output_pages="
          f"{t['output_pages']} oversize_after="
          f"{t['output_oversize_pages']} cells={t['cells']}")
    print(f"rgba conserved: distinct_source="
          f"{t['distinct_source_rgba_mib']:.2f}MiB output="
          f"{t['output_rgba_mib']:.2f}MiB (exact, zero padding)")
    print(f"S2 planner bound {p['elyra_cap']:.2f}+"
          f"{p['cast_cap']:.2f}+{p['overhead']:.2f}={s2:.2f}MiB "
          f"{'PASS' if s2 <= p['max_safe'] else 'FAIL'} vs D27 "
          f"~{p['max_safe']:.0f}MiB guide (arithmetic only, "
          "guide not a hard gate; static residency WARN + "
          "frozen/device proof still owed)")
    return t


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("mode", nargs="?", default="plan",
                    choices=["plan", "split", "verify"])
    ap.add_argument("--out", help="output dir (split/verify)")
    ap.add_argument("--game-root", default=str(ROOT))
    ap.add_argument("--family", action="append",
                    choices=["cast", "elyra-body", "elyra-shards",
                             "boss-phases"])
    ap.add_argument("--res-prefix", default=DEFAULT_RES_PREFIX)
    ap.add_argument("--allow-asset-write", action="store_true",
                    help="permit --out inside game/assets "
                         "(adoption only; needs owner go)")
    ap.add_argument("--allow-quantized-alpha",
                    action="store_true",
                    help="permit splitting palette-quantized-"
                         "alpha sources (alpha 254 signature); "
                         "default refuses, see alpha_audit")
    args = ap.parse_args(argv)
    try:
        if args.mode == "verify":
            if not args.out:
                ap.error("verify needs --out")
            failures = verify(args.out, args.game_root)
            for f in failures:
                print(f"FAIL {f}")
            print(f"verify {'PASS' if not failures else 'FAIL'} "
                  f"({len(failures)} failures) out={args.out}")
            return 0 if not failures else 1
        plan = plan_all(args.game_root, args.family)
        _report(plan)
        if args.mode == "split":
            if not args.out:
                ap.error("split needs --out")
            manifest = split(plan, args.out, args.game_root,
                             args.res_prefix,
                             args.allow_asset_write,
                             args.allow_quantized_alpha)
            print(f"wrote {manifest['totals']['output_pages']} "
                  f"pages + {manifest['totals']['tres_files']}"
                  f" tres + manifest.json to {args.out}")
            failures = verify(args.out, args.game_root)
            for f in failures:
                print(f"FAIL {f}")
            print(f"verify {'PASS' if not failures else 'FAIL'} "
                  f"({len(failures)} failures)")
            return 0 if not failures else 1
        print("plan only: nothing written")
        return 0
    except SplitError as exc:
        print(f"FAIL {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
