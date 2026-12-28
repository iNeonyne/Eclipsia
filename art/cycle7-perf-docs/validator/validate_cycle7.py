#!/usr/bin/env python3
"""Cycle7 perf/docs validator — hardening of cycle6 validate_cycle6.py.

Template: game_making_workflow/templates/validator.py (parse source for
expected values, never hardcode counts, read-only, --mutations must FAIL).

Cycle6 defect fixed here: its 17 checks token-matched the README
("NOT RUN"/"FAIL 4/16"/"BLOCKED"/"prep-only") and checked only a subset of
measurements.json, so any headline number in the README (PNG count, px,
MiB, format split, downscale count, WestCells, Resources bytes, corpus,
docs-manifest counts, Gate 1A, strictly-final, exit code, ...) could lie
and still pass 17/17. This validator instead:
  1. LIVE layer: independently re-measures the live tree (PNG IHDR + .meta,
     Addressables asset/schemas, Resources bytes, doc06 budgets/verdicts,
     handoff claim scan, save corpus, live .cs scan, docs manifests) and
     compares EVERY measurements.json field against it.
  2. HEADLINE layer: regex-parses every numeric/verdict claim in the pack
     README and compares it to measurements.json / live doc06. A missing
     claim pattern is a FAIL, never a skip.
  3. COVERAGE layer: fails if any measurements.json leaf is not covered by
     a check, so a future field cannot silently become a blind spot.
  4. --mutations: mutates measurements, README headline text and the docs
     manifest in memory; a mutation is caught only if it adds a NEW failing
     check versus the unmutated baseline (baseline drift therefore cannot
     mask blindness, the other cycle6-era failure mode).

Usage: validate_cycle7.py [--pack DIR] [--mutations]
  --pack defaults to the cycle6 pack (test target); point it at a cycle7
  pack with README.md + measurements.json (+ docs-space/manifest-*.json).
Read-only: writes nothing.
"""
import argparse, collections, copy, hashlib, json, pathlib, re, struct, sys

H = pathlib.Path.home()
ASSETS = H / "workspace/Eclipsia/Assets"
DOC06 = H / "workspace/eclipsia-handoff-review/Eclipsia_Agent_Handoff/docs/06_ROADMAP_AND_ACCEPTANCE.md"
MIRROR = H / "workspace/ruinlight-design/roadmap.md"
HANDOFF = H / "workspace/eclipsia-handoff-review/Eclipsia_Agent_Handoff"
CORPUS = H / "workspace/studio-prep/perf-cycle1/q14-merged/manifest.json"
DOCS_SEED_MANIFEST = H / "workspace/your_files/eclipsia-docs-refresh/manifest.json"
BPP = {48: 1.0, 50: 16 / 36, 4: 4.0}  # ASTC4, ASTC6, RGBA32 (Unity TextureFormat ids)
mib = lambda b: round(b / 1048576, 4)


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}")
    return ok


# ---------------------------------------------------------------- live layer
def png_dims(p):
    with open(p, "rb") as f:
        head = f.read(24)
    return struct.unpack(">II", head[16:24]) if head[:8] == b"\x89PNG\r\n\x1a\n" else (0, 0)


def android_meta(png):
    meta = pathlib.Path(str(png) + ".meta")
    if not meta.exists():
        return {}
    t = meta.read_text(errors="ignore")
    m = re.search(r"buildTarget: Android\n(.*?)(?=\n  - buildTarget:|\Z)", t, re.S)
    blk = m.group(1) if m else ""
    out = {}
    for k in ("maxTextureSize", "textureFormat", "overridden", "compressionQuality"):
        mm = re.search(rf"{k}: (-?\d+)", blk)
        out[k] = int(mm.group(1)) if mm else None
    return out


def live_measure():
    """Re-derive every measurements.json value from source/live tree."""
    root = ASSETS / "Resources/Production256"
    pngs = sorted(root.rglob("*.png"))
    fmt, fmt_by_class, bytop = collections.Counter(), collections.Counter(), collections.Counter()
    downscale, px, eff, eff_imp, no_meta, max_tex_sizes = [], 0, 0.0, 0.0, 0, set()
    for p in pngs:
        w, h = png_dims(p)
        px += w * h
        bytop[p.relative_to(root).parts[0]] += w * h
        am = android_meta(p)
        if not am:
            no_meta += 1
            continue
        fmt[am["textureFormat"]] += 1
        cls = p.relative_to(root).parts[0] if len(p.relative_to(root).parts) > 1 else p.name.split("_")[0]
        fmt_by_class[f"{cls}:{am['textureFormat']}"] += 1
        bpp = BPP.get(am["textureFormat"], 4.0)
        eff += w * h * bpp
        scale = min(1.0, am["maxTextureSize"] / max(w, h)) if am["maxTextureSize"] else 1.0
        eff_imp += w * scale * h * scale * bpp
        if am["maxTextureSize"] and max(w, h) > am["maxTextureSize"]:
            downscale.append({"file": str(p.relative_to(root)), "w": w, "h": h,
                              "maxTextureSize": am["maxTextureSize"]})
            max_tex_sizes.add(am["maxTextureSize"])
    q10 = {"png_count": len(pngs), "total_px": px, "rgba_mib": mib(px * 4),
           "astc4_mib": mib(px), "astc6_mib": mib(px * 16 / 36),
           "android_textureFormat_counts": {str(k): v for k, v in sorted(fmt.items(), key=lambda x: str(x[0]))},
           "no_android_meta": no_meta, "downscale_risk_count": len(downscale),
           "downscale_risk_sample": downscale[:10],
           "format_by_class": dict(sorted(fmt_by_class.items())),
           "effective_meta_format_mib": mib(eff),
           "effective_after_maxTextureSize_downscale_mib": mib(eff_imp)}
    doc06 = DOC06.read_text(errors="ignore")
    bud = re.search(r"textures\+RT\+transient ≤(\d+) MiB hard / (\d+) target \(textures alone ≤(\d+)/(\d+)\)", doc06)
    budgets = ({"total_hard": int(bud.group(1)), "total_target": int(bud.group(2)),
                "tex_hard": int(bud.group(3)), "tex_target": int(bud.group(4))} if bud else None)
    q11 = {"budgets_parsed_doc06": budgets, "all_resident_astc4_mib": q10["astc4_mib"],
           "all_resident_rgba_mib": q10["rgba_mib"],
           "all_resident_astc4_vs_tex_hard": "FAIL" if budgets and q10["astc4_mib"] > budgets["tex_hard"] else "PASS",
           "by_top_dir_astc4_mib": {k: mib(v) for k, v in bytop.most_common()}}
    west = (ASSETS / "AddressableAssetsData/AssetGroups/WestCells.asset").read_text(errors="ignore")
    bundle_modes = []
    for s in sorted((ASSETS / "AddressableAssetsData/AssetGroups/Schemas").glob("*.asset")):
        t = s.read_text(errors="ignore")
        if "WestCells" in s.name or "m_BundleMode" in t:
            mm = re.search(r"m_BundleMode: (\d+)", t)
            if mm:
                bundle_modes.append({"schema": s.name, "m_BundleMode": int(mm.group(1))})
    res = sum(p.stat().st_size for p in (ASSETS / "Resources").rglob("*") if p.is_file())
    q12 = {"westcells_entries": len(re.findall(r"m_Address:", west)), "bundle_modes": bundle_modes,
           "resources_bytes": res, "resources_mib": mib(res)}
    qual = re.compile(r"BLOCKED|NOT RUN|POCO|UNVERIFIABLE|target|claim|until|never|not_run|blocked", re.I)
    viol = [f"{d.name}:{i}: {line.strip()[:160]}"
            for d in sorted(HANDOFF.rglob("*.md"))
            for i, line in enumerate(d.read_text(errors="ignore").splitlines(), 1)
            if ("most mobiles" in line.lower() or "most-mobiles" in line.lower()) and not qual.search(line)]
    q13 = {"floor_in_doc06": "Helio G99" in doc06, "unqualified_claim_lines": viol}
    corpus = json.loads(CORPUS.read_text())
    cs = list(ASSETS.rglob("*.cs"))
    scan = lambda needle: sorted(str(p.relative_to(ASSETS)) for p in cs
                                 if needle in p.read_text(errors="ignore") and "SelfTest" not in p.name)
    q14 = {"corpus_caseCount": corpus.get("caseCount"), "corpusVersion": corpus.get("corpusVersion"),
           "corpus_status": corpus.get("status"),
           "banner_road_live_non_test_files": scan("sanctuary_banner_road"),
           "millow_live_non_test_files": scan("millow_shrine")}
    man = json.loads(DOCS_SEED_MANIFEST.read_text())
    changed, match, missing = [], [], []
    for d in man["docs"]:
        if not d.get("sourcePath"):
            continue
        p = pathlib.Path(d["sourcePath"].replace("~/", str(H) + "/"))
        if not p.exists():
            missing.append(d["slug"])
        elif hashlib.sha256(p.read_bytes()).hexdigest() == d.get("seedSha256"):
            match.append(d["slug"])
        else:
            changed.append(d["slug"])
    docs = {"seedVersionInSpace": man.get("seedVersionInSpace"),
            "proposedSeedVersion": man.get("proposedSeedVersion"),
            "changed_vs_seed_now": changed, "match_vs_seed_now": match, "missing_sources": missing,
            "doc06_bytes": DOC06.stat().st_size,
            "doc06_sha256": hashlib.sha256(DOC06.read_bytes()).hexdigest(),
            "mirror_identical": DOC06.read_bytes() == MIRROR.read_bytes()}
    # Headline truths that live in doc06 prose, parsed (never hardcoded).
    def first(pat, cast=str):
        m = re.search(pat, doc06)
        return cast(m.group(1)) if m else None
    gate = re.search(r"Gate 1A (\d+)/(\d+)", doc06)
    failfrac = re.search(r"Q-12[^\n]*?FAIL (\d+)/(\d+)|FAIL (\d+)/(\d+) stands", doc06)
    headline_truth = {
        "gate_1a": (int(gate.group(1)), int(gate.group(2))) if gate else None,
        "q1_status": first(r"Q-1 (RED|GREEN)"),
        "strictly_final": first(r"strictly-final (\d+)", int),
        "licence_exit": first(r"exit (\d+)", int),
        "q12_fail_fraction": (tuple(int(g) for g in failfrac.groups() if g) if failfrac else None),
    }
    return {"q10_astc": q10, "q11_residency": q11, "q12_addressables": q12,
            "q13_lower_tier": q13, "q14_save": q14, "docs_space": docs,
            "_downscale_maxTextureSizes": sorted(max_tex_sizes),
            "_headline_truth": headline_truth}


# ------------------------------------------------------------------- checks
def leaves(obj, prefix=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from leaves(v, f"{prefix}.{k}" if prefix else k)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from leaves(v, f"{prefix}[{i}]")
        if not obj:
            yield prefix
    else:
        yield prefix


def run_checks(m, readme, manifest, live, verbose=True):
    results, covered = [], []

    def add(name, ok, detail="", covers=()):
        results.append((name, bool(ok), detail))
        covered.extend(covers)
        if verbose:
            check(name, bool(ok), detail)

    def eq(name, claimed, actual, covers=()):
        add(name, claimed == actual, f"claimed={claimed!r} live={actual!r}" if claimed != actual else f"{actual!r}", covers)

    # 1. LIVE layer: every measurements field vs re-measurement.
    for section in ("q10_astc", "q11_residency", "q12_addressables", "q14_save", "docs_space"):
        for key, actual in live[section].items():
            eq(f"live {section}.{key}", m.get(section, {}).get(key), actual, covers=[f"{section}.{key}"])
    for key, actual in live["q13_lower_tier"].items():
        eq(f"live q13_lower_tier.{key}", m.get("q13_lower_tier", {}).get(key), actual,
           covers=[f"q13_lower_tier.{key}"])
    add("live q13_lower_tier.device is NOT RUN (no device evidence in pack)",
        m.get("q13_lower_tier", {}).get("device") == "NOT RUN",
        f"claimed={m.get('q13_lower_tier', {}).get('device')!r}", covers=["q13_lower_tier.device"])
    add("live q11_residency.provenance labels device NOT RUN",
        "NOT RUN" in str(m.get("q11_residency", {}).get("provenance", "")),
        covers=["q11_residency.provenance"])
    add("derived q10 cast not ASTC6 (D3)",
        not any(k.startswith("CHAR:50") for k in m["q10_astc"]["format_by_class"]))
    add("derived q11 verdict honest vs tex_hard",
        (m["q11_residency"]["all_resident_astc4_mib"] > m["q11_residency"]["budgets_parsed_doc06"]["tex_hard"])
        == (m["q11_residency"]["all_resident_astc4_vs_tex_hard"] == "FAIL"))

    # Docs manifest (pack) internal + live-source consistency.
    if manifest is not None:
        docs = manifest.get("docs", [])
        counts = collections.Counter(d.get("cycle6Status") or d.get("status") for d in docs)
        eq("manifest counts.changed", manifest.get("counts", {}).get("changed-vs-seed28"),
           counts.get("changed-vs-seed28"))
        eq("manifest counts.match", manifest.get("counts", {}).get("match-seed"), counts.get("match-seed"))
        eq("manifest counts.regenerate", manifest.get("counts", {}).get("regenerate"), counts.get("regenerate"))
        eq("manifest seedVersion vs measurements", manifest.get("seedVersionInSpace"),
           m["docs_space"]["seedVersionInSpace"])
        eq("manifest proposedSeedVersion vs measurements", manifest.get("proposedSeedVersion"),
           m["docs_space"]["proposedSeedVersion"])
        drift = sum(1 for d in docs if d.get("driftVsPriorPack"))
        stale = []
        for d in docs:
            if not d.get("sourcePath") or not d.get("cycle6Sha256"):
                continue
            p = pathlib.Path(d["sourcePath"].replace("~/", str(H) + "/"))
            if not p.exists():
                if d.get("cycle6Status") != "regenerate":
                    stale.append(f"{d['slug']}:missing")
            elif hashlib.sha256(p.read_bytes()).hexdigest() != d["cycle6Sha256"] or p.stat().st_size != d.get("cycle6Bytes"):
                stale.append(f"{d['slug']}:drifted-since-pack")
        add("manifest per-doc sha/bytes vs live sources", not stale, ";".join(stale))
    else:
        drift = None
        add("manifest present", False, "no docs-space/manifest-*.json in pack")

    # 2. HEADLINE layer: parse README claims; absence = FAIL.
    def claim(name, pattern):
        mm = re.search(pattern, readme, re.S)
        add(f"headline present: {name}", mm is not None)
        return mm

    def num(s):
        return float(s.replace(",", ""))

    def rounded(name, claimed_s, actual):
        tol = 0.5 * 10 ** (-len(claimed_s.split(".")[1])) if "." in claimed_s else 0.5
        add(f"headline {name}", abs(num(claimed_s) - actual) <= tol + 1e-9,
            f"claimed={claimed_s} actual={actual}")

    truth = live["_headline_truth"]
    if (c := claim("Gate 1A fraction", r"Gate 1A (\d+)/(\d+)")):
        eq("headline Gate 1A vs doc06", (int(c.group(1)), int(c.group(2))), truth["gate_1a"])
    if (c := claim("Q-1 status", r"Q-1 (RED|GREEN)")):
        eq("headline Q-1 vs doc06", c.group(1), truth["q1_status"])
    if (c := claim("strictly-final", r"strictly-final (\d+)")):
        eq("headline strictly-final vs doc06", int(c.group(1)), truth["strictly_final"])
    if (c := claim("licence exit", r"exit ?(\d+)")):
        eq("headline licence exit vs doc06", int(c.group(1)), truth["licence_exit"])
    if (c := claim("docs manifest counts",
                   r"\((\d+) changed/(\d+) match/(\d+) regen\s+vs seed(\d+);\s+(\d+) drifted")):
        eq("headline docs changed", int(c.group(1)), manifest["counts"]["changed-vs-seed28"] if manifest else None)
        eq("headline docs match", int(c.group(2)), manifest["counts"]["match-seed"] if manifest else None)
        eq("headline docs regen", int(c.group(3)), manifest["counts"]["regenerate"] if manifest else None)
        eq("headline docs seed version", int(c.group(4)), m["docs_space"]["seedVersionInSpace"])
        eq("headline docs drifted", int(c.group(5)), drift)
    if (c := claim("Q-10 png/px/MiB", r"Q-10 ([\d,]+) PNGs ([\d,]+) px, ASTC4-equiv ([\d.]+) MiB")):
        eq("headline Q-10 PNGs", int(num(c.group(1))), m["q10_astc"]["png_count"])
        eq("headline Q-10 px", int(num(c.group(2))), m["q10_astc"]["total_px"])
        rounded("Q-10 ASTC4 MiB", c.group(3), m["q10_astc"]["astc4_mib"])
    if (c := claim("meta format split", r"meta formats\s+48:(\d+)/50:(\d+) \(cast (not )?ASTC6\)")):
        eq("headline format 48 count", int(c.group(1)), m["q10_astc"]["android_textureFormat_counts"].get("48"))
        eq("headline format 50 count", int(c.group(2)), m["q10_astc"]["android_textureFormat_counts"].get("50"))
        cast_astc6 = any(k.startswith("CHAR:50") for k in m["q10_astc"]["format_by_class"])
        eq("headline cast-ASTC6 claim", c.group(3) is None, cast_astc6)
    if (c := claim("downscale risk", r"(\d+) downscale-risk sheets \(maxTextureSize (\d+)\)")):
        eq("headline downscale count", int(c.group(1)), m["q10_astc"]["downscale_risk_count"])
        eq("headline downscale maxTextureSize", [int(c.group(2))], live["_downscale_maxTextureSizes"])
    if (c := claim("Q-11 verdict/budget", r"Q-11 all-resident (FAIL|PASS) vs tex hard (\d+)")):
        eq("headline Q-11 verdict", c.group(1), m["q11_residency"]["all_resident_astc4_vs_tex_hard"])
        eq("headline Q-11 tex hard", int(c.group(2)), m["q11_residency"]["budgets_parsed_doc06"]["tex_hard"])
    if (c := claim("Q-12 entries/bundle/resources",
                   r"Q-12 WestCells (\d+) entries, m_BundleMode (\d+)\s+both schemas, Resources ([\d,]+) B")):
        eq("headline WestCells entries", int(c.group(1)), m["q12_addressables"]["westcells_entries"])
        modes = [b["m_BundleMode"] for b in m["q12_addressables"]["bundle_modes"]]
        add("headline m_BundleMode both schemas",
            len(modes) == 2 and all(v == int(c.group(2)) for v in modes), f"modes={modes}")
        eq("headline Resources bytes", int(num(c.group(3))), m["q12_addressables"]["resources_bytes"])
    if (c := claim("Q-12 FAIL fraction", r"FAIL (\d+)/(\d+)")):
        eq("headline Q-12 FAIL fraction vs doc06", (int(c.group(1)), int(c.group(2))),
           truth["q12_fail_fraction"])
        eq("headline Q-12 numerator = WestCells entries", int(c.group(1)),
           m["q12_addressables"]["westcells_entries"])
    if (c := claim("Q-13 floor/unqualified", r"Q-13 floor (in|not in) doc06, (\d+) unqualified claims")):
        eq("headline Q-13 floor claim", c.group(1) == "in", m["q13_lower_tier"]["floor_in_doc06"])
        eq("headline Q-13 unqualified count", int(c.group(2)),
           len(m["q13_lower_tier"]["unqualified_claim_lines"]))
    if (c := claim("Q-14 corpus/banner/millow",
                   r"Q-14 corpus (\d+) v(\d+), banner_road in (\d+) non-test files, millow (\d+)")):
        eq("headline Q-14 corpus cases", int(c.group(1)), m["q14_save"]["corpus_caseCount"])
        eq("headline Q-14 corpus version", int(c.group(2)), m["q14_save"]["corpusVersion"])
        eq("headline Q-14 banner_road files", int(c.group(3)),
           len(m["q14_save"]["banner_road_live_non_test_files"]))
        eq("headline Q-14 millow files", int(c.group(4)), len(m["q14_save"]["millow_live_non_test_files"]))
    # Verdict tokens, now tied to measured state instead of bare presence.
    add("headline device NOT RUN tied to q13.device",
        "Device NOT RUN" in readme and "Device PASS" not in readme
        and m["q13_lower_tier"]["device"] == "NOT RUN")
    add("headline licence BLOCKED tied to doc06 exit",
        "Licence BLOCKED" in readme and truth["licence_exit"] is not None)
    add("headline prep-only (no gate upgrade claimed)",
        "prep-only" in readme and truth["gate_1a"] is not None and truth["gate_1a"][0] < truth["gate_1a"][1])

    # 3. COVERAGE layer: no measurements leaf may be unchecked.
    uncovered = [p for p in leaves(m)
                  if not any(p == c or p.startswith(c + ".") or p.startswith(c + "[") for c in covered)]
    add("coverage: every measurements leaf checked", not uncovered, ";".join(uncovered))
    if verbose:
        print(f"{sum(ok for _, ok, _ in results)}/{len(results)} PASS")
    return results


# ---------------------------------------------------------------- mutations
def mutations(m, readme, manifest):
    """(name, kind, mutator) — kind in {m, readme, manifest}."""
    out = []
    def mm(name, fn): out.append((name, "m", fn))
    def rm(name, pat, repl): out.append((name, "readme", (pat, repl)))
    def fm(name, fn): out.append((name, "manifest", fn))

    mm("m png_count+1", lambda x: x["q10_astc"].__setitem__("png_count", x["q10_astc"]["png_count"] + 1))
    mm("m total_px lie", lambda x: x["q10_astc"].__setitem__("total_px", x["q10_astc"]["total_px"] // 2))
    mm("m rgba_mib lie", lambda x: x["q10_astc"].__setitem__("rgba_mib", 1.0))
    mm("m astc6_mib lie", lambda x: x["q10_astc"].__setitem__("astc6_mib", 1.0))
    mm("m format_counts swap", lambda x: x["q10_astc"].__setitem__(
        "android_textureFormat_counts", {"48": 1064, "50": 34}))
    mm("m no_android_meta lie", lambda x: x["q10_astc"].__setitem__("no_android_meta", 5))
    mm("m downscale_count->0", lambda x: x["q10_astc"].__setitem__("downscale_risk_count", 0))
    mm("m downscale_sample emptied", lambda x: x["q10_astc"].__setitem__("downscale_risk_sample", []))
    mm("m format_by_class Ground lie", lambda x: x["q10_astc"]["format_by_class"].__setitem__("Ground:50", 1))
    mm("m cast ASTC6 injected", lambda x: x["q10_astc"]["format_by_class"].__setitem__("CHAR:50", 14))
    mm("m effective_mib lie", lambda x: x["q10_astc"].__setitem__("effective_meta_format_mib", 10.0))
    mm("m effective_downscale lie", lambda x: x["q10_astc"].__setitem__(
        "effective_after_maxTextureSize_downscale_mib", 10.0))
    mm("m budgets total_hard raised", lambda x: x["q11_residency"]["budgets_parsed_doc06"].__setitem__("total_hard", 9999))
    mm("m budgets tex_target raised", lambda x: x["q11_residency"]["budgets_parsed_doc06"].__setitem__("tex_target", 9999))
    mm("m all_resident shrunk", lambda x: x["q11_residency"].__setitem__("all_resident_astc4_mib", 10.0))
    mm("m q11 verdict PASS", lambda x: x["q11_residency"].__setitem__("all_resident_astc4_vs_tex_hard", "PASS"))
    mm("m by_top_dir Ground lie", lambda x: x["q11_residency"]["by_top_dir_astc4_mib"].__setitem__("Ground", 1.0))
    mm("m provenance NOT RUN removed", lambda x: x["q11_residency"].__setitem__("provenance", "device PASS"))
    mm("m westcells 16 claimed", lambda x: x["q12_addressables"].__setitem__("westcells_entries", 16))
    mm("m bundle_mode flipped", lambda x: x["q12_addressables"]["bundle_modes"][1].__setitem__("m_BundleMode", 1))
    mm("m resources_mib lie", lambda x: x["q12_addressables"].__setitem__("resources_mib", 1.0))
    mm("m floor_in_doc06 flipped", lambda x: x["q13_lower_tier"].__setitem__("floor_in_doc06", False))
    mm("m unqualified hidden", lambda x: x["q13_lower_tier"].__setitem__(
        "unqualified_claim_lines", ["fake:1: most mobiles fine"]))
    mm("m device PASS claimed", lambda x: x["q13_lower_tier"].__setitem__("device", "PASS"))
    mm("m corpusVersion bumped", lambda x: x["q14_save"].__setitem__("corpusVersion", 3))
    mm("m corpus_status upgraded", lambda x: x["q14_save"].__setitem__("corpus_status", "gate evidence PASS"))
    mm("m banner_road hidden", lambda x: x["q14_save"].__setitem__("banner_road_live_non_test_files", []))
    mm("m millow invented", lambda x: x["q14_save"].__setitem__("millow_live_non_test_files", ["Data/Fake.cs"]))
    mm("m seedVersion bumped", lambda x: x["docs_space"].__setitem__("seedVersionInSpace", 29))
    mm("m changed list trimmed", lambda x: x["docs_space"].__setitem__("changed_vs_seed_now", []))
    mm("m missing hidden", lambda x: x["docs_space"].__setitem__("missing_sources", []))
    mm("m doc06_bytes lie", lambda x: x["docs_space"].__setitem__("doc06_bytes", 1))
    mm("m mirror flipped", lambda x: x["docs_space"].__setitem__("mirror_identical", False))
    mm("m new unchecked field", lambda x: x["q10_astc"].__setitem__("headline_mib", 1.0))

    rm("readme Gate 1A 2/2", r"Gate 1A \d+/\d+", "Gate 1A 2/2")
    rm("readme Q-1 GREEN", r"Q-1 RED", "Q-1 GREEN")
    rm("readme strictly-final 99", r"strictly-final \d+", "strictly-final 99")
    rm("readme exit0", r"exit198", "exit0")
    rm("readme docs 0 changed", r"\(\d+ changed/", "(0 changed/")
    rm("readme docs seed99", r"vs seed\d+", "vs seed99")
    rm("readme docs 0 drifted", r"\d+ drifted", "0 drifted")
    rm("readme PNGs lie", r"Q-10 [\d,]+ PNGs", "Q-10 38 PNGs")
    rm("readme px lie", r"[\d,]+ px", "1,000 px")
    rm("readme ASTC4 MiB lie", r"ASTC4-equiv [\d.]+ MiB", "ASTC4-equiv 64.08 MiB")
    rm("readme format split lie", r"48:\d+/50:\d+", "48:1064/50:34")
    rm("readme cast ASTC6 claimed", r"\(cast not ASTC6\)", "(cast ASTC6)")
    rm("readme downscale 0", r"\d+ downscale-risk", "0 downscale-risk")
    rm("readme maxTextureSize lie", r"maxTextureSize \d+", "maxTextureSize 8192")
    rm("readme Q-11 PASS", r"Q-11 all-resident FAIL", "Q-11 all-resident PASS")
    rm("readme tex hard raised", r"vs tex hard \d+", "vs tex hard 800")
    rm("readme WestCells 16", r"WestCells \d+ entries", "WestCells 16 entries")
    rm("readme BundleMode 1", r"m_BundleMode \d+", "m_BundleMode 1")
    rm("readme Resources shrunk", r"Resources [\d,]+ B", "Resources 1,000 B")
    rm("readme FAIL 16/16", r"FAIL \d+/\d+", "FAIL 16/16")
    rm("readme floor removed", r"Q-13 floor in doc06", "Q-13 floor not in doc06")
    rm("readme unqualified lie", r"\d+ unqualified claims", "9 unqualified claims")
    rm("readme corpus 45", r"Q-14 corpus \d+", "Q-14 corpus 45")
    rm("readme corpus v3", r"corpus \d+ v\d+", "corpus 44 v3")
    rm("readme banner 0", r"banner_road in \d+", "banner_road in 0")
    rm("readme millow 3", r"millow \d+", "millow 3")
    rm("readme Device PASS", r"Device NOT RUN", "Device PASS")
    rm("readme licence ACTIVE", r"Licence BLOCKED", "Licence ACTIVE")
    rm("readme prep-only removed", r"prep-only", "gate-passed")
    rm("readme headline deleted", r"Q-10 [\d,]+ PNGs [\d,]+ px, ASTC4-equiv [\d.]+ MiB", "Q-10 fine")

    fm("manifest counts changed lie", lambda x: x["counts"].__setitem__("changed-vs-seed28", 0))
    fm("manifest drift flag flipped", lambda x: x["docs"][0].__setitem__(
        "driftVsPriorPack", not x["docs"][0].get("driftVsPriorPack")))
    fm("manifest doc sha forged", lambda x: x["docs"][0].__setitem__("cycle6Sha256", "0" * 64))
    fm("manifest seed bumped", lambda x: x.__setitem__("seedVersionInSpace", 99))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pack", default=str(H / "workspace/your_files/cycle6-perf-docs"))
    ap.add_argument("--mutations", action="store_true")
    args = ap.parse_args()
    pack = pathlib.Path(args.pack)
    for f in ("measurements.json", "README.md"):
        if not (pack / f).exists():
            print(f"FAIL pack file present: {pack / f}")
            print("0/1 PASS")
            return 1
    m = json.loads((pack / "measurements.json").read_text())
    readme = (pack / "README.md").read_text()
    mans = sorted((pack / "docs-space").glob("manifest-*.json")) if (pack / "docs-space").exists() else []
    manifest = json.loads(mans[0].read_text()) if mans else None
    live = live_measure()

    if not args.mutations:
        results = run_checks(m, readme, manifest, live)
        return 0 if results and all(ok for _, ok, _ in results) else 1

    baseline = {(n, d) for n, ok, d in run_checks(m, readme, manifest, live, verbose=False) if not ok}
    print(f"baseline failing checks ({len(baseline)}): {sorted(n for n, _ in baseline) or 'none'}")
    ok_all = True
    for name, kind, mut in mutations(m, readme, manifest):
        m2, r2, f2 = copy.deepcopy(m), readme, copy.deepcopy(manifest)
        if kind == "m":
            mut(m2)
        elif kind == "manifest":
            mut(f2)
        else:
            pat, repl = mut
            r2, n = re.subn(pat, repl, readme, count=1)
            if n == 0 or r2 == readme:
                print(f"BLIND mutation {name}: pattern not found / no change in README")
                ok_all = False
                continue
        fails = {(n, d) for n, ok, d in run_checks(m2, r2, f2, live, verbose=False) if not ok}
        new = fails - baseline  # (name, detail): a changed claimed value in an
        # already-drift-failing check still counts; unchanged failure does not
        print(f"{'OK' if new else 'BLIND'} mutation {name} -> new FAIL: "
              f"{sorted({n for n, _ in new}) or 'none'}")
        ok_all = ok_all and bool(new)
    print("MUTATIONS", "PASS" if ok_all else "FAIL")
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())
