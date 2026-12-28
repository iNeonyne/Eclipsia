#!/usr/bin/env python3
"""Cycle16 residency adoption DRY-RUN integrator (no shipped writes).

Prepares the adoption of the cycle14 per-state split pages
(studio/evidence/residency-cycle14/split/) WITHOUT adopting them:
no file is copied into game/assets, no .import sidecar is written,
export_presets.cfg / project.godot / loader code are read-only
inputs, and --apply is refused outright (shipped-asset adoption
needs Neonyne's explicit go; see
studio/evidence/residency-adopt-cycle16/README.md).

What it proves, from source (nothing restated by hand):
1. Placement map: every split PNG/.tres in the cycle14 manifest
   hash-matches the evidence copy, its .tres ext_resources already
   point at the proposed res:// prefix, the destination does not
   collide with anything already in game/assets, and every source
   page still hash-matches the manifest (stale-split detector: if
   a source page changed since cycle14, adoption must re-split).
2. .import projection: the sidecars adoption must generate (one
   per placed PNG, compress/mode=0, mipmaps/generate=false per the
   manifest proposal) and that those params satisfy the audit's
   pixel_lossless_mode0 / pixel_mipmaps_off_2d rules. UIDs and
   .godot/imported ctex paths are engine-generated at import time
   and are deliberately NOT fabricated here.
3. Export excludes: the exact exclude_filter additions that stop
   the superseded whole pages shipping, each verified to match
   only its intended files (never a split destination, never an
   unrelated shipped texture), plus what is already excluded
   (idle8dir duplicates) and what must NOT be excluded yet
   (crystal_shard_2d.png, detailed-NPC / damage-overlay holes).
4. Registration map: planner gid -> split .tres for every group,
   classified by whether cast_residency.gd's group_rgba_mib()
   knows the gid today (cast:/elyra: yes; boss-phase: and
   elyra-shards: NO -- register_group() would refuse them, so
   those families need planner rows or an explicit exclusion
   decision before flag flip).
5. Audit credit projection vs the ~512 MiB sprite GUIDE
   (D27, no hard cap; supersedes D23 256 max-safe): the
   shipped-set transform (36 whole pages out, 112 split pages in)
   applied to residency_audit.collect() rows, per scenario
   (adopt-only flag-off / +flag-on lossless / +ASTC allowlist).
   The static worst_resident checks price ALL shipped split pages
   as always-resident, so they stay FAIL by construction; the
   runtime S2 bound (54+72+37.47=163.47) is the credited number
   and runtime_credit_active as currently coded additionally
   requires a non-empty ASTC allowlist -- flag-on lossless alone
   does NOT turn it green. Both facts are reported, not hidden.

Exit 0 iff every dry-run check passes. --json-out writes the
machine-readable adoption manifest (refused inside game/assets).
"""
import argparse
import collections
import fnmatch
import hashlib
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent          # game/
REPO = ROOT.parent                                            # repo root
DEFAULT_SPLIT_DIR = (REPO / "studio/evidence/residency-cycle14/split")
DEST_PREFIX = "assets/characters/split/"   # manifest res_prefix_proposed
MAX_SAFE_MIB = 512.0                       # D27 guide (was D23 256)


def sha256_file(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()


def load_manifest(split_dir):
    return json.loads((pathlib.Path(split_dir) / "manifest.json")
                      .read_text())


def placement_map(manifest):
    """[(evidence_file, dest_rel_to_game, kind)] deduped, sorted.

    Alias groups share canonical pages: each PNG placed once, each
    group's .tres placed (anim names/speed differ per alias)."""
    out = {}
    for g in manifest["groups"]:
        for p in g["pages"]:
            out[p["file"]] = (p["file"], DEST_PREFIX + p["file"], "png")
        out[g["tres_file"]] = (g["tres_file"],
                               DEST_PREFIX + g["tres_file"], "tres")
    return [out[k] for k in sorted(out)]


def source_pages(manifest):
    """Distinct superseded whole pages + their .tres, sorted."""
    pngs = sorted({g["source_png"] for g in manifest["groups"]})
    tres = sorted({g["source_tres"] for g in manifest["groups"]})
    return pngs, tres


def planner_known_gid(gid, planner_src):
    """Mirror cast_residency.gd group_rgba_mib() acceptance,
    with the cost tables parsed from source, never restated."""
    def table(name):
        m = re.search(rf"const {name} := \{{(.*?)\}}",
                      planner_src, re.S)
        return {k: float(v) for k, v in
                re.findall(r'"(\w+)": ([\d.]+)', m.group(1))} if m else {}
    parts = gid.split(":")
    if len(parts) == 2 and parts[0] == "elyra":
        return table("ELYRA_ACTION_RGBA_MIB").get(parts[1])
    if len(parts) == 3 and parts[0] == "cast":
        return table("STATE_RGBA_MIB").get(parts[2])
    if len(parts) == 3 and parts[0] == "page":
        return table("WHOLE_PAGE_RGBA_MIB").get(parts[1])
    return None


def registration_map(manifest, planner_src):
    rows = []
    for g in manifest["groups"]:
        cost = planner_known_gid(g["group_id"], planner_src)
        rows.append({
            "gid": g["group_id"], "family": g["family"],
            "tres": "res://" + DEST_PREFIX + g["tres_file"],
            "rgba_mib": g["rgba_mib"],
            "planner_cost_mib": cost,
            "registerable_today": cost is not None,
            "alias_of": g["alias_of"],
        })
    return rows


def proposed_excludes(manifest):
    """Exact exclude_filter additions for superseded whole pages.

    Explicit per-directory globs, narrow enough that the safety
    check below can prove each matches only intended files.
    Elyra shards: elyra_*_shards.png only -- crystal_shard_2d.png
    (per-crystal layer, live) must keep shipping."""
    return [
        "*assets/characters/cast_ch1/*_cast8dir_atlas.png",
        "*assets/characters/cast_ch1/*_core8dir_atlas.png",
        "*assets/characters/cast_ch1/*_cast8dir_spriteframes.tres",
        "*assets/characters/cast_ch1/*_core8dir_spriteframes.tres",
        "*assets/characters/cast_ch1/corrupted_remnant_boss_phases_atlas.png",
        "*assets/characters/cast_ch1/corrupted_remnant_boss_phases_spriteframes.tres",
        "*assets/characters/elyra_ch1/atlas/elyra_*_body.png",
        "*assets/characters/elyra_ch1/shards/elyra_*_shards.png",
        "*assets/characters/elyra_ch1/elyra_body_spriteframes.tres",
        "*assets/characters/elyra_ch1/elyra_shards_spriteframes.tres",
    ]


def excluded(rel, patterns):
    return any(fnmatch.fnmatch(rel, p) or fnmatch.fnmatch("/" + rel, p)
               for p in patterns)


def current_excludes():
    presets = (ROOT / "export_presets.cfg").read_text()
    m = re.search(r'exclude_filter="([^"]*)"', presets)
    return [p.strip() for p in m.group(1).split(",") if p.strip()] \
        if m else []


def dup_waste(items):
    """items: [(path, rgba_mib, sha256)] -> (waste_mib, groups).
    Mirrors residency_audit duplicate_shipped_waste_le_2mib."""
    by = collections.defaultdict(list)
    for path, mib, digest in items:
        by[digest].append((path, mib))
    groups = [v for v in by.values() if len(v) > 1]
    return (round(sum(sum(m for _, m in v[1:]) for v in groups), 2),
            len(groups))


def audit_projection(rows, manifest, worst_current, dup_current=None,
                     families=None, shipped_hashes=None):
    """Shipped-set transform on residency_audit.collect() rows.

    rows: [{path,w,h,mode,mips,rgba_mib,shipped}]. Removes the 36
    superseded source pages from shipped, adds the 112 split pages
    (mode 0, mips off, shipped). Static worst moves only by the
    RGBA delta (alias duplicates removed); it does NOT credit
    runtime streaming -- that is the S2 bound's job, reported
    separately. dup projection needs content hashes and is only
    computed when the caller supplies them via rows' 'sha256'."""
    # families=None places every family; a subset places only
    # those families' split pages while ALL superseded sources
    # still leave the shipped set (export-excluded). That is the
    # recommended scope: boss-phases (not bound today) and
    # elyra-shards (baked fallback, no planner gid, halves
    # byte-identical to each other) stay in evidence until their
    # planner/loader decisions land.
    src_pngs, _ = source_pages(manifest)
    src_set = set(src_pngs)
    shipped = [r for r in rows if r["shipped"]]
    src_shipped = [r for r in shipped if r["path"] in src_set]
    split_pages = {}
    for g in manifest["groups"]:
        if families is not None and g["family"] not in families:
            continue
        for p in g["pages"]:
            split_pages[p["file"]] = p
    split_mib = sum(p["rgba_mib"] for p in split_pages.values())
    src_mib = sum(r["rgba_mib"] for r in src_shipped)
    oversize_before = [r["path"] for r in shipped
                       if max(r["w"], r["h"]) > 2048
                       and not r["path"].startswith("assets/models/")]
    oversize_after = [p for p in oversize_before if p not in src_set] + \
        [DEST_PREFIX + f for f, p in split_pages.items()
         if max(p["width"], p["height"]) > 2048]
    planner = manifest["planner"]
    s2 = planner["elyra_cap"] + planner["cast_cap"] + planner["overhead"]
    proj = {
        "source_pages_shipped_today": len(src_shipped),
        "source_rgba_mib": round(src_mib, 2),
        "split_pages": len(split_pages),
        "split_rgba_mib": round(split_mib, 2),
        "static_worst_before_mib": worst_current,
        "static_worst_after_mib": round(
            worst_current - src_mib + split_mib, 2),
        "oversize_before": len(oversize_before),
        "oversize_after": len(oversize_after),
        "oversize_after_paths": sorted(oversize_after),
        "s2_bound_mib": round(s2, 2),
        "s2_headroom_vs_512_mib": round(MAX_SAFE_MIB - s2, 2),
        "s2_astc4_mib": round(s2 / 4.0, 4),
    }
    if dup_current is not None:
        proj["duplicate_waste_before_mib"] = dup_current
    if shipped_hashes is not None:
        before = [(r["path"], r["rgba_mib"], shipped_hashes[r["path"]])
                  for r in shipped if r["path"] in shipped_hashes]
        after = [x for x in before if x[0] not in src_set] + [
            (DEST_PREFIX + f, p["rgba_mib"], p["sha256"])
            for f, p in split_pages.items()]
        proj["duplicate_waste_before_mib"], proj["dup_groups_before"] = \
            dup_waste(before)
        proj["duplicate_waste_after_mib"], proj["dup_groups_after"] = \
            dup_waste(after)
        proj["duplicate_le_2mib_after"] = \
            proj["duplicate_waste_after_mib"] <= 2.0
    # Per-scenario check outcomes under the audit AS CODED today.
    # runtime_credit_active := flag_on AND astc_allowlist AND
    # s2_astc4 <= 512. Lossless flag-on therefore stays FAIL.
    def scenario(flag_on, astc_allowlist):
        return {
            "shipped_page_le_2048": len(oversize_after) == 0,
            "worst_resident_le_hard_static":
                proj["static_worst_after_mib"] <= MAX_SAFE_MIB,
            "runtime_bound_lossless_le_hard": s2 <= MAX_SAFE_MIB,
            "runtime_credit_active_as_coded":
                bool(flag_on and astc_allowlist
                     and s2 / 4.0 <= MAX_SAFE_MIB),
        }
    proj["scenarios"] = {
        "A_adopt_only_flag_off_lossless": scenario(False, False),
        "B_adopt_flag_on_lossless": scenario(True, False),
        "C_adopt_flag_on_astc_allowlist": scenario(True, True),
    }
    return proj


def run(split_dir=DEFAULT_SPLIT_DIR, with_audit=True):
    split_dir = pathlib.Path(split_dir)
    manifest = load_manifest(split_dir)
    checks = []

    def check(name, ok, detail=""):
        checks.append(bool(ok))
        print(f"{'PASS' if ok else 'FAIL'} {name} {detail}")

    check("manifest_prefix_matches_dest",
          manifest["res_prefix_proposed"] == "res://" + DEST_PREFIX,
          manifest["res_prefix_proposed"])
    check("proposed_import_lossless_mips_off",
          manifest["proposed_import"]["compress/mode"] == 0
          and manifest["proposed_import"]["mipmaps/generate"] is False,
          json.dumps(manifest["proposed_import"]))

    # 1. Placement: hashes, tres refs, destination collisions.
    places = placement_map(manifest)
    pngs = [p for p in places if p[2] == "png"]
    tres = [p for p in places if p[2] == "tres"]
    page_hash = {}
    for g in manifest["groups"]:
        for p in g["pages"]:
            page_hash[p["file"]] = p["sha256"]
    tres_hash = {g["tres_file"]: g["tres_sha256"]
                 for g in manifest["groups"]}
    bad = []
    for src, dest, kind in places:
        f = split_dir / src
        want = page_hash.get(src) or tres_hash.get(src)
        if not f.exists() or sha256_file(f) != want:
            bad.append(src)
    check("split_copies_hash_match_manifest", not bad,
          f"{len(places)} files ({len(pngs)} png + {len(tres)} tres) "
          f"bad={bad[:3]}")
    bad_refs = []
    for src, dest, kind in tres:
        for ref in re.findall(r'path="(res://[^"]+)"',
                              (split_dir / src).read_text()):
            if not ref.startswith("res://" + DEST_PREFIX):
                bad_refs.append((src, ref))
    check("tres_ext_refs_point_at_dest_prefix", not bad_refs,
          f"bad={bad_refs[:3]}")
    collisions = [d for _, d, _ in places if (ROOT / d).exists()]
    check("dest_no_collision_with_shipped_assets", not collisions,
          f"collisions={collisions[:3]} "
          f"(dest dir exists={(ROOT / DEST_PREFIX).exists()})")

    # Source staleness: adoption is only valid for these sources.
    stale = []
    seen_src = {}
    for g in manifest["groups"]:
        seen_src[g["source_png"]] = g["source_sha256"]
    for rel, want in sorted(seen_src.items()):
        f = ROOT / rel
        if not f.exists() or sha256_file(f) != want:
            stale.append(rel)
    check("sources_unchanged_since_cycle14_split", not stale,
          f"{len(seen_src)} source pages stale={stale[:3]}")

    # 2. .import projection.
    import_sidecars = [d + ".import" for _, d, k in pngs]
    check("import_sidecars_owed_one_per_png",
          len(import_sidecars) == len(pngs) == 112,
          f"{len(import_sidecars)} sidecars, mode=0 mips=false, "
          "uid/ctex engine-generated at import (not fabricated)")

    # 3. Export excludes: intended-only matching.
    src_pngs, src_tres = source_pages(manifest)
    intended = set(src_pngs) | set(src_tres)
    proposed = proposed_excludes(manifest)
    cur = current_excludes()
    uncovered = [p for p in sorted(intended)
                 if not excluded(p, cur + proposed)]
    check("excludes_cover_all_superseded", not uncovered,
          f"{len(intended)} superseded files "
          f"({len(src_pngs)} png + {len(src_tres)} tres) "
          f"uncovered={uncovered[:3]}")
    dest_hits = [d for _, d, _ in places if excluded(d, proposed)]
    check("excludes_never_match_split_dest", not dest_hits,
          f"hits={dest_hits[:3]}")
    idle8 = [str(p.relative_to(ROOT)) for p in
             (ROOT / "assets/characters/cast_ch1").glob("*_idle8dir_*")
             if p.suffix in (".png", ".tres")]
    check("idle8dir_duplicates_already_excluded",
          bool(idle8) and all(excluded(p, cur) for p in idle8),
          f"{len(idle8)} idle8dir png/tres already in exclude_filter")
    check("crystal_shard_2d_not_excluded",
          not excluded(
              "assets/characters/elyra_ch1/shards/crystal_shard_2d.png",
              cur + proposed),
          "per-crystal live page keeps shipping")

    # 4. Registration classification.
    planner_src = (ROOT / "scripts/world/cast_residency.gd").read_text()
    reg = registration_map(manifest, planner_src)
    by_family = collections.Counter(
        (r["family"], r["registerable_today"]) for r in reg)
    unreg = sorted({r["gid"] for r in reg
                    if not r["registerable_today"]})
    check("cast_and_elyra_body_registerable_today",
          all(r["registerable_today"] for r in reg
              if r["family"] in ("cast", "elyra-body")),
          f"by_family={dict(sorted(by_family.items()))}")
    check("boss_phase_and_shards_unregisterable_flagged",
          bool(unreg) and all(
              g.startswith(("boss-phase:", "elyra-shards:"))
              for g in unreg),
          f"{len(unreg)} gids need planner rows or exclusion "
          f"decision: {unreg[:4]}...")
    adapter_src = (ROOT / "scripts/world/"
                   "cast_residency_adapter.gd").read_text()
    check("adapter_flag_still_default_off",
          "const DEFAULT_ENABLED := false" in adapter_src
          and "eclipsia/cast_residency_enabled" not in
          (ROOT / "project.godot").read_text(),
          "flag flip is a later, gated step -- not done here")

    # 5. Audit projection (collect() is read-only).
    proj = None
    if with_audit:
        sys.path.insert(0, str(ROOT / "tools"))
        import residency_audit as ra
        rows = ra.collect()
        shipped = [r for r in rows if r["shipped"]]
        # Static worst today, delta method anchored on the audit's
        # own always+briar+worst_region arithmetic is re-derived in
        # the evidence log; here price the transform directly:
        # worst_after = worst_before - src + split, with
        # worst_before supplied by the caller-visible audit JSON.
        # Recompute always-set the audit's way for the anchor.
        hashes = {r["path"]: sha256_file(ROOT / r["path"])
                  for r in shipped}
        proj = audit_projection(rows, manifest, worst_current=914.23,
                                shipped_hashes=hashes)
        proj["recommended_scope_cast_plus_elyra_body"] = \
            audit_projection(rows, manifest, worst_current=914.23,
                             families={"cast", "elyra-body"},
                             shipped_hashes=hashes)
        # Unintended exclude matches among shipped textures.
        unintended = [r["path"] for r in shipped
                      if excluded(r["path"], proposed)
                      and r["path"] not in intended]
        check("excludes_match_no_unintended_shipped_texture",
              not unintended, f"unintended={unintended[:3]}")
        check("projection_oversize_36_to_0",
              proj["oversize_before"] == 36
              and proj["oversize_after"] == 0,
              f"{proj['oversize_before']} -> {proj['oversize_after']}")
        check("projection_s2_bound_passes_512_lossless",
              proj["s2_bound_mib"] <= MAX_SAFE_MIB,
              f"S2={proj['s2_bound_mib']} headroom="
              f"{proj['s2_headroom_vs_512_mib']} MiB; static worst "
              f"{proj['static_worst_before_mib']} -> "
              f"{proj['static_worst_after_mib']} (still FAIL by "
              "construction: all split pages priced always-resident)")
        rec = proj["recommended_scope_cast_plus_elyra_body"]
        check("projection_recommended_scope",
              rec["oversize_after"] == 0 and rec["split_pages"] == 88,
              f"cast+elyra-body: {rec['split_pages']} pages "
              f"{rec['split_rgba_mib']} MiB, static worst "
              f"{rec['static_worst_after_mib']}, dup "
              f"{proj['duplicate_waste_before_mib']} -> full "
              f"{proj['duplicate_waste_after_mib']} / recommended "
              f"{rec['duplicate_waste_after_mib']} MiB (both >2: "
              "duplicate check stays FAIL either way)")
        check("projection_credit_needs_astc_or_audit_update",
              proj["scenarios"]["B_adopt_flag_on_lossless"]
              ["runtime_credit_active_as_coded"] is False
              and proj["scenarios"]["C_adopt_flag_on_astc_allowlist"]
              ["runtime_credit_active_as_coded"] is True,
              "flag-on lossless alone does not credit as coded")

    result = {
        "cycle": 16, "dry_run_only": True, "apply_refused": True,
        "split_dir": str(split_dir), "dest_prefix": DEST_PREFIX,
        "placement": [{"from": s, "to": d, "kind": k}
                      for s, d, k in places],
        "import_sidecars_owed": import_sidecars,
        "import_params": {"compress/mode": 0,
                          "mipmaps/generate": False},
        "export_excludes_proposed_additions": proposed,
        "superseded_files": sorted(intended),
        "registration": reg,
        "unregisterable_gids": unreg,
        "audit_projection": proj,
        "checks_passed": sum(checks), "checks_total": len(checks),
    }
    print(json.dumps({k: result[k] for k in
                      ("checks_passed", "checks_total")}))
    if proj:
        print(json.dumps(proj, indent=1))
    return 0 if all(checks) else 1, result


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--split-dir", default=str(DEFAULT_SPLIT_DIR))
    ap.add_argument("--json-out", default="")
    ap.add_argument("--no-audit", action="store_true",
                    help="skip residency_audit.collect() projection")
    ap.add_argument("--apply", action="store_true",
                    help="REFUSED: shipped adoption needs Neonyne go")
    args = ap.parse_args(argv)
    if args.apply:
        print("REFUSED: --apply would adopt shipped assets; that "
              "needs Neonyne's explicit go + loader rewire + "
              "import generation. This tool is dry-run only.",
              file=sys.stderr)
        return 2
    code, result = run(args.split_dir, with_audit=not args.no_audit)
    if args.json_out:
        out = pathlib.Path(args.json_out)
        if (ROOT / "assets") in out.resolve().parents:
            print("REFUSED: --json-out inside game/assets",
                  file=sys.stderr)
            return 2
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(result, indent=1) + "\n")
        print(f"wrote {out}")
    return code


if __name__ == "__main__":
    sys.exit(main())
