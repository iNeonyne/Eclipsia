#!/usr/bin/env python3
"""Validate Eclipsia studio workflow integrity (text/code only).

Checks: operating-contract links, MIRROR.md, inventory counts vs stated
counts (146 topics / 16 roles / 28 tool files / 160 finder routes),
finder targets + ROUTER.md regen diff (appendix preserved), superseded
wording (studio
evidence excluded: historical record, not current claims), navy/blue
allowed (PB-D4: stale bans + blue/navy telegraph fill flagged, blue
spine core/hex allowed), header spec + precedence pointer + PB-D
namespace + 137 enumeration/coverage + duplicate routes/notes in owned scope,
ticket schema (mandatory
labels for new/Ready tickets; legacy prep tickets are historical/not
Ready), markdown link integrity, tool install-status banners vs truth,
and finder golden/negative routing.
Failures in docs other fixers/integrator still own are reported, not
hidden: exit 1 with grouped, capped examples.
"""
import contextlib
import importlib.util
import io
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[2]
W = ROOT / "workflows"
EXPECTED = {"topics": 146, "roles": 16, "tools": 28, "routes": 160}  # 2026-12-29: topics 01-148 excl. cut 11/36 (122-128 gap audit, 129-136 adoption, 137 two-Muse studio, 138 image-to-3D mesh, 139 Marmor workflow, 140 parallel 3D modelling, 141 texture making, 142 anime hair mesh, 143 anime face mesh, 144 character rigs & bones, 145 3D animation, 146 Unity/Unity 7, 147 concept art, 148 world planning); roles 16; tools 28 incl. pixelorama; finder routes 160
errors = []      # (check, message)
warnings = []


def err(check, msg):
    errors.append((check, msg))


def read(rel, check="files"):
    p = ROOT / rel
    if not p.is_file():
        err(check, f"missing: {rel}")
        return ""
    return p.read_text(encoding="utf-8", errors="ignore")


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# --- contract + mirror ---------------------------------------------------
contract = read("studio/OPERATING-CONTRACT.md")
for rel in ("AGENTS.md", "workflows/ROUTER.md", "workflows/BOUNDARIES.md"):
    if "OPERATING-CONTRACT.md" not in read(rel):
        err("contract", f"{rel} does not link to operating contract")
for heading in ("Authority and conflict resolution", "Standard cycle",
                "Ticket contract", "QA and evidence",
                "Human approval gates", "completion"):
    if heading.lower() not in contract.lower():
        err("contract", f"contract missing section: {heading}")
mirror = read("MIRROR.md", "mirror")  # missing MIRROR is an error, not a skip
if mirror and "authoritative" not in mirror.lower():
    err("mirror", "MIRROR.md does not name the authoritative checkout")

# --- inventory + stated counts -------------------------------------------
topics = [p for p in W.iterdir() if re.match(r"^\d+-.*\.md$", p.name)]
roles = [p for p in (W / "roles").iterdir() if re.match(r"^\d+-.*\.md$", p.name)]
tools = [p for p in (W / "tools").iterdir()
         if p.is_file() and p.name != "README.md"]
disk = {"topics": len(topics), "roles": len(roles), "tools": len(tools)}
print(f"inventory: {disk['topics']} topics, {disk['roles']} roles, "
      f"{disk['tools']} tool files")
for kind, want in EXPECTED.items():
    if kind in disk and disk[kind] != want:
        err("counts", f"disk {kind}={disk[kind]}, expected {want}")
for rel in ("workflows/README.md", "workflows/BOUNDARIES.md",
            "workflows/roles/README.md", "workflows/tools/README.md",
            "studio/CURRENT.md", "studio/README.md",
            "studio/00-CHARTER.md", "studio/01-ORG-AND-LEADS.md",
            "studio/02-OPERATING-LOOP.md",
            "workflows/22-tools-needed-3d-iso.md"):
    body = read(rel, "counts")
    # Plural only: "cycle-21 topic headers" is not a topic count.
    for kind, pat in (("topics", r"(\d+)\s+(?:topics|Playbook topics)\b"),
                      ("roles", r"(\d+)\s+roles?\b"),
                      ("tools", r"(\d+)\s+tool files")):
        for m in re.finditer(pat, body):
            if int(m.group(1)) != disk[kind]:
                line = body[:m.start()].count("\n") + 1
                err("counts", f"{rel}:{line} states {m.group(1)} {kind}, "
                              f"disk has {disk[kind]} (integrator sync)")

# --- finder: targets, ROUTER regen, golden/negative routing --------------
finder = None
try:
    finder = load_module("find_playbook", W / "find_playbook.py")
except Exception as exc:  # noqa: BLE001
    err("finder", f"finder import failed: {exc}")
if finder:
    missing = sorted({t for r in finder.ROUTES for g in r[2:5] for t in g
                      if not (W / t).is_file()})
    for t in missing:
        err("finder", f"finder target missing: workflows/{t}")
    print(f"finder routes: {len(finder.ROUTES)}; missing targets: {len(missing)}")
    if len(finder.ROUTES) != EXPECTED["routes"]:
        err("counts", f"finder routes={len(finder.ROUTES)}, "
                      f"expected {EXPECTED['routes']}")
    for rel in ("studio/CURRENT.md", "studio/README.md", "studio/STATUS.md",
                "studio/00-CHARTER.md", "studio/01-ORG-AND-LEADS.md",
                "studio/02-OPERATING-LOOP.md", "studio/03-ROADMAP-P0-P1.md",
                "studio/05-TICKET-SYSTEM.md", "studio/06-VERTICAL-SLICE-PREP.md",
                "workflows/README.md", "workflows/BOUNDARIES.md"):
        body = read(rel, "counts")
        for m in re.finditer(r"(\d+)\s+(?:finder\s+)?routes\b", body):
            if int(m.group(1)) != len(finder.ROUTES):
                line = body[:m.start()].count("\n") + 1
                err("counts", f"{rel}:{line} states {m.group(1)} routes, "
                              f"finder has {len(finder.ROUTES)}")
    seen_labels = set()
    for label, _kw, primary, also, route_roles in finder.ROUTES:
        if label in seen_labels:
            err("duplicate", f"finder duplicate route label: {label!r}")
        seen_labels.add(label)
        for group_name, group in (("primary", primary), ("also", also),
                                  ("roles", route_roles)):
            if len(group) != len(set(group)):
                err("duplicate", f"finder route {label!r} duplicate "
                                 f"{group_name}: {group}")
        overlap = set(primary) & set(also)
        if overlap:
            err("duplicate", f"finder route {label!r} primary/also "
                             f"overlap: {sorted(overlap)}")
    router = read("workflows/ROUTER.md", "router")
    if router and finder.render_router(router) != router:
        err("router", "workflows/ROUTER.md differs from ROUTES regen "
                      "(appendix preserved) — integrator: run "
                      "python3 workflows/find_playbook.py --write-router")
    def top_primaries(query, n=4):
        return [r[2] for _, r in finder.ranked_routes(query)[:n]]
    def has(primary_list, prefix):
        return any(p.startswith(prefix) for p in primary_list)
    golden = [
        ("fix save corruption", ["104-", "20-"]),
        ("Elyra sprite", ["121-", "120-", "144-"]),
        ("git lfs", ["tools/git-lfs.md"]),
        ("accessibility", ["16-"]),
        ("weather", ["72-"]), ("corruption", ["73-"]),
        ("sanctuary", ["95-"]), ("bosses", ["18-"]),
        ("unfaker", ["120-"]),
        ("telegraph timing", ["07-"]),
        ("animation walk cycle", ["144-"]),
        ("oxipng compress png", ["tools/oxipng-pngquant.md"]),
        ("gdlint gdformat", ["tools/gdtoolkit.md"]),
        ("tiled map", ["tools/tiled.md"]),
        ("android templates", ["tools/android-toolchain.md"]),
        ("inklecate compile", ["tools/inklecate.md"]),
        ("jsfxr sound", ["tools/jsfxr.md"]),
        ("uv python", ["tools/uv.md"]),
        ("studio ops", ["39-"]),
        ("sprite validator", ["121-"]),
    ]
    for query, prefixes in golden:
        tops = top_primaries(query, len(prefixes))
        for i, prefix in enumerate(prefixes):
            if i >= len(tops) or not has(tops[i], prefix):
                err("golden", f"{query!r} route #{i+1} primaries "
                              f"{tops[i] if i < len(tops) else None}, "
                              f"expected {prefix}*")
    # Elyra sprite: 121 contract + 02 production READ FIRST in top routes
    elyra = top_primaries("Elyra sprite", 3)
    flat = [x for primaries in elyra for x in primaries]
    if not any(x.startswith("121-") for x in flat) or \
            not any(x.startswith("02-") for x in flat):
        err("golden", f"'Elyra sprite' primaries {elyra} lack 121+02")
    for query in ("libresprite", "laigter", "aseprite"):
        if not any("NOT INSTALLED" in n
                   for n in finder._not_installed_notes(query)):
            err("golden", f"{query!r} lacks NOT INSTALLED note")
    for query in ("localization", "marketing", "monetization",
                  "desktop WASD controls", "gamepad", "translate dialogue",
                  "add IAP", "ads", "Steam release", "Windows port",
                  "PC version", "controller support"):
        fence = finder._fence(query)
        if not fence or fence[0] != "excluded" or "Scout" not in fence[1]:
            err("negative", f"{query!r} does not print excluded fence")
    for query in ("navy UI palette", "blue outfit"):
        # Blue/navy allowed (PB-D4, 2026-12-28): must NOT fence.
        if finder._fence(query) is not None:
            err("negative", f"{query!r} fenced but blue/navy is allowed (PB-D4)")
    fence = finder._fence("purple telegraph")
    if not fence or fence[0] != "violation":
        err("negative", "'purple telegraph' does not print colour-violation fence")
    fence = finder._fence("blue telegraph")
    if fence and fence[0] == "violation":
        err("negative", "'blue telegraph' must warn (RED locked), not fence as navy ban")
    if finder._fence("remove navy from UI") is not None or \
            not finder._warnings("remove navy from UI"):
        err("negative", "navy-removal query must warn, not fence")
    if not any("3D Elyra is current" in w for w in finder._warnings("3D Elyra model")):
        err("negative", "3D Elyra query lacks current-direction note")
    if finder._fence("character controller physics") is not None:
        err("negative", "character controller must not be fenced")
    fence = finder._fence("pixel snapper cleanup")
    if not fence or fence[0] != "banned" or "Unfaker" not in fence[1]:
        err("negative", "Pixel Snapper does not print banned fence + "
                        "Unfaker pointer")
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf), \
            contextlib.redirect_stderr(io.StringIO()):
        codes = [finder.main(["find_playbook.py", ""]),
                 finder.main(["find_playbook.py", "--bogus"]),
                 finder.main(["find_playbook.py", "--grep"]),
                 finder.main(["find_playbook.py", "zzzzqqq"])]
        finder.grep("the")
    if codes != [2, 2, 2, 1]:
        err("finder-cli", f"exit codes empty/flag/grep/no-match = {codes}, "
                          "expected [2, 2, 2, 1]")
    if "truncated: showing 40 of" not in buf.getvalue():
        err("finder-cli", "--grep 40-hit truncation not announced")
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        finder.show(finder.ROUTES[0])
    if "~/workspace" in buf.getvalue() or "workflows/" not in buf.getvalue():
        err("finder-cli", "show() does not print repo-relative paths")

# --- tool banners / honesty ----------------------------------------------
# Truth 2026-12-28 (BOUNDARIES Tool Status + per-tool verified headers):
# installed files must banner INSTALLED (never NOT INSTALLED for
# themselves), not-installed files must banner NOT INSTALLED, and the
# one partial file must state both halves. The banner is the Status
# line in the header; body mentions of other tools do not count.
INSTALLED = {"android-toolchain.md", "blazium.md", "blender.md",
             "blender-addons.md", "ffmpeg.md", "git-lfs.md",
             "gitleaks.md", "gltf-transform.md", "gltfpack.md",
             "imagemagick.md", "oxipng-pngquant.md", "pil-fonttools.md",
             "ripgrep-node-python.md", "gdtoolkit.md", "spritepacker.md",
             "ktx-rfxgen-ci-linters.md", "tiled.md", "unfaker.md", "pixelorama.md"}
NOT_INSTALLED = {"astcenc.md", "inklecate.md", "inkscape.md", "jsfxr.md",
                 "krita.md", "libresprite.md", "pixfix.md", "uv.md"}
PARTIAL = {"scrcpy-adb.md"}  # adb installed, scrcpy not
STATUS = re.compile(r"Status \(verified [^)]*\): ([A-Z][A-Z ]*?)(?:\.|\s+\d)")
for p in sorted((W / "tools").glob("*.md")):
    body = p.read_text(encoding="utf-8", errors="ignore")
    if p.name == "README.md":
        if "NOT INSTALLED banner (2026-12-28)" not in body:
            err("tools", "workflows/tools/README.md lacks dated banner")
        continue
    m = STATUS.search("\n".join(body.splitlines()[:8]))
    status = m.group(1).strip() if m else None
    if p.name in INSTALLED:
        if status != "INSTALLED":
            err("tools", f"workflows/tools/{p.name} is installed but "
                         f"header status is {status!r}, not INSTALLED")
    elif p.name in NOT_INSTALLED:
        if status != "NOT INSTALLED":
            err("tools", f"workflows/tools/{p.name} is not installed "
                         f"but header status is {status!r}, lacks "
                         "NOT INSTALLED banner")
    elif p.name in PARTIAL:
        head = "\n".join(body.splitlines()[:8])
        if status != "PARTIAL" or "adb INSTALLED" not in head \
                or "scrcpy NOT installed" not in head:
            err("tools", f"workflows/tools/{p.name} must banner PARTIAL "
                         "with adb INSTALLED + scrcpy NOT installed")
    else:
        err("tools", f"workflows/tools/{p.name} unclassified: add it to "
                     "INSTALLED/NOT_INSTALLED/PARTIAL with verified truth")
    if p.name == "unfaker.md" and not (
            re.search(r"\ballowed\b", body, re.I) and "Track B" in body
            and "BANNED" in body):
        err("tools", "unfaker.md must state allowed Track B + Snapper BANNED")
lfs = read("workflows/tools/git-lfs.md", "tools")
for needle in (".gitattributes", "~0 LFS", "1.73", "No asset migration",
               "tools/git-lfs", "3.8.1"):
    if needle not in lfs:
        err("tools", f"git-lfs.md missing honest-state text: {needle!r}")

# --- superseded wording ---------------------------------------------------
# studio/evidence/** is historical proof record: superseded/dead-path
# wording there is evidence, not a current claim (false positives).
SCAN_FILES = sorted(W.rglob("*.md")) + sorted(
    p for p in (ROOT / "studio").rglob("*.md")
    if "evidence" not in p.relative_to(ROOT / "studio").parts) \
    + [ROOT / "AGENTS.md", ROOT / "MIRROR.md"]
SUPERSEDED = [
    ("stale-hd2d-lock", re.compile(
        r"3D Elyra is dead scope|never model/rig her in 3D"
        r"|pure[- ]2D (world|isometric) (lock|art)", re.I)),
    ("art-qc-final", re.compile(
        r"independent art[- ]?QC.{0,50}(final|gate|verdict|promotion)"
        r"|final.{0,30}independent art[- ]?QC", re.I)),
    ("pixel-snapper-keep", re.compile(
        r"pixel[ -]snapper.{0,70}\b(KEEP|ADOPT|default|primary|cross-check)\b"
        r"|\b(KEEP|ADOPT)\b.{0,70}pixel[ -]snapper", re.I)),
    ("dead-path", re.compile(
        r"~/workspace/(workflows|Eclipsia-Godot|ruinlight|android-toolchain"
        r"|assets_src|builds|tools/APPS)"
        r"|~/workspace/tools/(?!blazium|blender|git-lfs|bin|ENV|jdk-17|android-sdk|imagemagick|gitleaks|unfaker|tiled|ktx-software|oxipng|pngquant|gltfpack|gltf-transform|rfxgen|actionlint|shellcheck|python-tools|downloads|tmp-export|pixelorama|godot-addons)")),
]
ALLOW = re.compile(r"~~|superseded|historical|banned|no independent art|not an independent art|"
                   r"not installed|wiped|machine-local|do not|never|removed|"
                   r"not a current|not approved|without|re-impos|no separate|must not|not required|no qc gate", re.I)
for p in SCAN_FILES:
    if not p.is_file():
        continue
    rel = p.relative_to(ROOT)
    lines = p.read_text(encoding="utf-8", errors="ignore").splitlines()
    for i, line in enumerate(lines, 1):
        # Negations often wrap: check the previous line as context too.
        context = (lines[i - 2] + " " if i > 1 else "") + line
        if ALLOW.search(context):
            continue
        for name, pat in SUPERSEDED:
            if pat.search(line):
                err(f"superseded:{name}", f"{rel}:{i}: {line.strip()[:140]}")

# --- owned scope: header / precedence / PB-D / 121 / navy-blue / dupes ----
# BOUNDARIES, README, ROUTER, roles/, tools/, topics, AGENTS.md.
OWNED = [W / "BOUNDARIES.md", W / "README.md", W / "ROUTER.md",
         ROOT / "AGENTS.md"] + sorted((W / "roles").glob("*.md")) \
    + sorted((W / "tools").glob("*.md")) + sorted(W.glob("[0-9]*.md"))
PTR = "OPERATING-CONTRACT.md` §1 (7-step order) — exact pointer"
VARIANTS = re.compile(
    r"latest (Neonyne|user)[^\n]{0,60}>|canon §3[26][^\n]{0,40}>|"
    r"master process directive|B-pilot[^\n]{0,40}beats|"
    r"canon \+ studio contract win|win on conflict\.|"
    r"Precedence/tool status: BOUNDARIES", re.I)
for p in OWNED:
    rel = p.relative_to(ROOT)
    body = p.read_text(encoding="utf-8", errors="ignore")
    if PTR not in body and "OPERATING-CONTRACT.md` §1 (7-step order)" not in body:
        err("precedence", f"{rel}: lacks exact contract §1 pointer")
    for i, line in enumerate(body.splitlines(), 1):
        if VARIANTS.search(line) and not re.search(
                r"superseded|historical|variant", line, re.I):
            err("precedence", f"{rel}:{i}: precedence variant: "
                              f"{line.strip()[:120]}")
        if re.search(r"PB-D[1-5](?:/PB-D[1-5])?\s+damage|damage stages? are PB-D", line, re.I):
            err("pb-d", f"{rel}:{i}: PB-D used as damage stage (use DMG<n>)")
        if "PB-PB-" in line:
            err("pb-d", f"{rel}:{i}: PB-PB- double prefix")
        # PB-D namespace: bare D<n> playbook-lock refs are defects
        # (Ledger D = studio queue; PB-D = playbook locks). The
        # BOUNDARIES namespace note itself defines D<n> and is exempt.
        if p.name != "BOUNDARIES.md" and "LEDGER" not in line and re.search(
                r"(?<![A-Za-z0-9-])D(1[0-5]|[1-9])\b", line):
            err("pb-d", f"{rel}:{i}: bare D<n> (use PB-D<n>): "
                        f"{line.strip()[:120]}")
boundaries = read("workflows/BOUNDARIES.md")
for n in range(1, 16):
    if f"| PB-D{n} |" not in boundaries:
        err("pb-d", f"BOUNDARIES missing PB-D{n} lock row")
for needle in ("Ledger D = studio queue", "PB-D = playbook locks",
               "Enumeration complete to 148", "build-tools **36.1.0**",
               "android-36", "debug APK export PASS",
               "device install", "Aseprite"):
    if needle not in boundaries:
        err("boundaries", f"BOUNDARIES missing: {needle!r}")
agents = read("AGENTS.md")
if "Blazium + Blender + Git LFS only" in agents:
    err("agents", "AGENTS.md restates stale tool truth; point at BOUNDARIES")
if "Tool Status table in `workflows/BOUNDARIES.md`" not in agents:
    err("agents", "AGENTS.md lacks BOUNDARIES tool-status pointer")
if "sprite_validator.py" not in agents:
    err("agents", "AGENTS.md lacks sprite validator discoverability")
# header spec: roles/tools/READMEs title + <=3 blockquote lines, locks
# line 1, owner+precedence line 2, no second blockquote before section.
for p in sorted((W / "roles").glob("*.md")) + sorted((W / "tools").glob("*.md")) + sorted(W.glob("[0-9]*.md")):
    rel = p.relative_to(ROOT)
    lines = p.read_text(encoding="utf-8", errors="ignore").splitlines()
    if not lines or not lines[0].startswith("# "):
        err("header", f"{rel}: missing title line"); continue
    i = 1
    while i < len(lines) and not lines[i].strip():
        i += 1
    header = []
    while i < len(lines) and lines[i].startswith(">"):
        header.append(lines[i]); i += 1
    if not (1 <= len(header) <= 3):
        err("header", f"{rel}: header blockquote {len(header)} lines, want <=3")
        continue
    if "PB-D1–PB-D15" not in header[0]:
        err("header", f"{rel}: header line 1 lacks PB-D1–PB-D15 locks")
    if len(header) < 2 or "Owner:" not in header[1] or "OPERATING-CONTRACT.md` §1 (7-step order)" not in header[1]:
        err("header", f"{rel}: header line 2 lacks Owner + precedence pointer")
    j = i
    while j < len(lines) and not lines[j].strip():
        j += 1
    if j < len(lines) and lines[j].startswith(">") and len(lines) <= 800:
        err("header", f"{rel}: second blockquote after header (summary "
                      "must be plain text; card only if >800 lines)")
    if any(h.rstrip().endswith(("(incl.", "esp.", "….")) for h in header):
        err("header", f"{rel}: truncated header line")
# 144 enumeration coverage: 121 cast contract still accountable
# (roles 05/08 headers + matrix), scout range extended to 61-144.
for rel in ("workflows/roles/05-character-art.md",
            "workflows/roles/08-rig-animation.md"):
    head = "\n".join(read(rel).splitlines()[:5])
    if "121" not in head:
        err("coverage-140", f"{rel}: header lacks 121 cast-contract coverage")
scout_head = "\n".join(read("workflows/roles/17-playbook-scout.md").splitlines()[:5])
if "144" not in scout_head:
    err("coverage-144", "workflows/roles/17-playbook-scout.md: header lacks 144 enumeration coverage")
roles_readme = read("workflows/roles/README.md")
for row in ("05-character-art", "08-rig-animation"):
    m = re.search(rf"^\| \[\d+\]\({row}[^\n]*$", roles_readme, re.M)
    if not m or "121" not in m.group(0):
        err("coverage-140", f"roles README matrix {row} lacks 121")
if "61–144" not in roles_readme:
    err("coverage-144", "roles README scout range is not 61–144")
# navy/blue: ALLOWED (PB-D4, 2026-12-28; Elyra blue spine core back-only).
# Flag only stale bans/prohibitions stated as current law and blue/navy
# telegraph fill (telegraphs are RED, PB-D5). Blue/navy words and hex
# elsewhere pass. Historical/superseded/removal-audit context passes.
NAVY_BAN = re.compile(
    r"\b(no navy|navy-free|no blue(?!\s+(?:core|spine|pixels? in)|,\s*(?:purple|red))|"
    r"(?:navy/blue|blue/navy|navy|blue) (?:is )?(?:banned|prohibited|a violation|forbidden))\b",
    re.I)
NAVY_TELEGRAPH = re.compile(r"\b(?:blue|navy)(?:/navy|/blue)? telegraph", re.I)
COLOUR_ALLOW = re.compile(
    r"allowed|historical|superseded|~~|never cited|not a violation|"
    r"removal|audit|violation|never|not blue|not navy|red telegraph|"
    r"must not read as telegraph|no chest core", re.I)
for p in OWNED:
    rel = p.relative_to(ROOT)
    lines = p.read_text(encoding="utf-8", errors="ignore").splitlines()
    for i, line in enumerate(lines, 1):
        context = (lines[i - 2] + " " if i > 1 else "") + line
        if NAVY_BAN.search(line) and not COLOUR_ALLOW.search(context):
            err("navy-blue", f"{rel}:{i}: stale navy/blue ban (allowed PB-D4): "
                             f"{line.strip()[:120]}")
        if NAVY_TELEGRAPH.search(line) and not COLOUR_ALLOW.search(context):
            err("navy-blue", f"{rel}:{i}: blue/navy telegraph fill "
                             f"(telegraphs RED, PB-D5): {line.strip()[:120]}")
# duplicate notes: repeated long lines in BOUNDARIES/READMEs
for rel in ("workflows/BOUNDARIES.md", "workflows/README.md",
            "workflows/roles/README.md", "workflows/tools/README.md"):
    seen = {}
    for i, line in enumerate(read(rel).splitlines(), 1):
        s = line.strip()
        if len(s) < 60 or s.startswith(("|", "#", "> Locks")):
            continue
        if s in seen:
            err("duplicate", f"{rel}:{i}: duplicate note (first :{seen[s]}): "
                             f"{s[:100]}")
        seen[s] = i
# NOT-INSTALLED tool files: no runnable bash/sh fences; dead commands
for name in sorted(NOT_INSTALLED):
    body = read(f"workflows/tools/{name}", "tools")
    if re.search(r"```(?:bash|sh)\n", body):
        err("tools", f"workflows/tools/{name}: NOT INSTALLED but has "
                     "runnable bash/sh fence (use text + HISTORICAL)")
for p in sorted((W / "tools").glob("*.md")):
    body = p.read_text(encoding="utf-8", errors="ignore")
    for dead in ("tools/gltf/node_modules", "elyra.blend", "assets_src/ "):
        if dead in body:
            err("dead-command", f"workflows/tools/{p.name}: dead "
                                f"path/command {dead!r}")
android = read("workflows/tools/android-toolchain.md", "tools")
if "gradlew" in android and "NOT PRESENT on disk" not in android:
    err("dead-command", "android-toolchain gradlew commands not fenced "
                        "as template-not-present")
for needle in ("36.1.0", "android-36", "debug APK export PASS",
               "NOT RUN"):
    if needle not in android:
        err("tools", f"android-toolchain.md missing truth: {needle!r}")

# --- ticket schema ---------------------------------------------------------
try:
    nt = load_module("new_ticket", ROOT / "tools/studio/new_ticket.py")
    labels = nt.MANDATORY_LABELS
    sample = nt.render("UI-014", "T", "o", "r", "P1", "Studio Production", "b")
    for label in labels:
        if f"**{label}:**" not in sample:
            err("ticket", f"new_ticket scaffold missing label: {label}")
    if set(nt.LANES) != {"Vibe Spike", "Studio Production"}:
        err("ticket", f"lanes must be Vibe Spike|Studio Production: {nt.LANES}")
except Exception as exc:  # noqa: BLE001
    labels = []
    err("ticket", f"new_ticket import failed: {exc}")
tickets = read("studio/tickets/P0-P1-TICKETS.md", "ticket")
if tickets and labels:
    sections = re.split(r"(?m)^### ", tickets)[1:]
    ready = legacy = 0
    for sec in sections:
        if re.search(r"\*\*Status:\*\*\s*Ready\b|Status:\s*Ready\b",
                     sec, re.IGNORECASE):  # READY/Ready/ready all count
            ready += 1
            for label in labels:
                if f"**{label}:**" not in sec and f"{label}:" not in sec:
                    err("ticket", f"Ready ticket {sec.splitlines()[0][:60]!r} "
                                  f"missing label: {label}")
        else:
            legacy += 1
    print(f"tickets: {ready} Ready (schema-enforced), {legacy} legacy "
          "prep (historical/not Ready)")
    gen = ROOT / "studio/tickets/generated"
    if gen.is_dir():
        for p in sorted(gen.glob("*.md")):
            body = p.read_text(encoding="utf-8", errors="ignore")
            for label in labels:
                if f"**{label}:**" not in body:
                    err("ticket", f"generated ticket {p.name} missing {label}")

# --- markdown link integrity ----------------------------------------------
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
for p in SCAN_FILES:
    if not p.is_file():
        continue
    rel = p.relative_to(ROOT)
    body = re.sub(r"```.*?```", "", p.read_text(encoding="utf-8",
                                                errors="ignore"), flags=re.S)
    for m in LINK.finditer(body):
        target = unquote(m.group(1)).split("#")[0]
        if not target or re.match(r"^(https?|mailto):", target):
            continue
        if not (p.parent / target).exists():
            err("links", f"{rel}: broken link -> {m.group(1)}")

# --- report -----------------------------------------------------------------
for w in warnings:
    print("WARN:", w)
if errors:
    by_check = {}
    for check, msg in errors:
        by_check.setdefault(check, []).append(msg)
    for check in sorted(by_check):
        msgs = by_check[check]
        print(f"FAIL [{check}] x{len(msgs)}")
        for msg in msgs[:15]:
            print("  -", msg)
        if len(msgs) > 15:
            print(f"  … and {len(msgs) - 15} more")
    print(f"FAIL: {len(errors)} error(s) in {len(by_check)} check(s)")
    sys.exit(1)
print("PASS: Eclipsia studio workflow integrity")
