#!/usr/bin/env python3
"""Validate Eclipsia studio workflow integrity (text/code only).

Checks: operating-contract links, MIRROR.md, inventory counts vs stated
counts (119 topics / 16 roles / 27 tool files), finder targets +
ROUTER.md regen diff (appendix preserved), superseded wording, navy-as-
colour in workflows/ (prohibitions allowed), ticket schema (mandatory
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
EXPECTED = {"topics": 119, "roles": 16, "tools": 27}  # end state 2026-12-28: topics 11+36 cut, 121 added; roles 07->06/15->14 stubs deleted; 10 tool files deleted, 5 added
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
    if disk[kind] != want:
        err("counts", f"disk {kind}={disk[kind]}, expected {want}")
for rel in ("workflows/README.md", "studio/CURRENT.md", "studio/README.md",
            "studio/00-CHARTER.md", "studio/01-ORG-AND-LEADS.md",
            "studio/02-OPERATING-LOOP.md",
            "workflows/22-tools-needed-3d-iso.md"):
    body = read(rel, "counts")
    for kind, pat in (("topics", r"(\d+)\s+(?:topic|Playbook topics)"),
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
        ("Elyra sprite", ["121-", "120-", "121-"]),
        ("git lfs", ["tools/git-lfs.md"]),
        ("accessibility", ["16-"]),
        ("weather", ["72-"]), ("corruption", ["73-"]),
        ("sanctuary", ["95-"]), ("bosses", ["18-"]),
        ("unfaker", ["120-"]),
    ]
    for query, prefixes in golden:
        tops = top_primaries(query, len(prefixes))
        for i, prefix in enumerate(prefixes):
            if i >= len(tops) or not has(tops[i], prefix):
                err("golden", f"{query!r} route #{i+1} primaries "
                              f"{tops[i] if i < len(tops) else None}, "
                              f"expected {prefix}*")
    for query in ("libresprite", "laigter"):
        if not any("NOT INSTALLED" in n
                   for n in finder._not_installed_notes(query)):
            err("golden", f"{query!r} lacks NOT INSTALLED note")
    for query in ("localization", "marketing", "monetization",
                  "desktop WASD controls", "gamepad"):
        fence = finder._fence(query)
        if not fence or fence[0] != "excluded" or "Scout" not in fence[1]:
            err("negative", f"{query!r} does not print excluded fence")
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
             "ktx-rfxgen-ci-linters.md", "tiled.md", "unfaker.md"}
NOT_INSTALLED = {"astcenc.md", "inklecate.md", "inkscape.md", "jsfxr.md",
                 "krita.md", "libresprite.md", "pixfix.md", "uv.md"}
PARTIAL = {"scrcpy-adb.md"}  # adb installed, scrcpy not
STATUS = re.compile(r"Status \(verified [^)]*\): ([A-Z][A-Z ]*)\.")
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
SCAN_FILES = sorted(W.rglob("*.md")) + sorted((ROOT / "studio").rglob("*.md")) \
    + [ROOT / "AGENTS.md", ROOT / "MIRROR.md"]
SUPERSEDED = [
    ("3d-elyra-lock", re.compile(
        r"locked 3D|3D Elyra (lock|model|character)|Elyra.{0,25}3D model lock"
        r"|pure[- ]2D (world|isometric) (lock|art)|not 2D sprites", re.I)),
    ("art-qc-final", re.compile(
        r"independent art[- ]?QC.{0,50}(final|gate|verdict|promotion)"
        r"|final.{0,30}independent art[- ]?QC", re.I)),
    ("pixel-snapper-keep", re.compile(
        r"pixel[ -]snapper.{0,70}\b(KEEP|ADOPT|default|primary|cross-check)\b"
        r"|\b(KEEP|ADOPT)\b.{0,70}pixel[ -]snapper", re.I)),
    ("dead-path", re.compile(
        r"~/workspace/(workflows|Eclipsia-Godot|ruinlight|android-toolchain"
        r"|assets_src|builds|tools/APPS)"
        r"|~/workspace/tools/(?!blazium|blender|git-lfs|bin|ENV|jdk-17|android-sdk|imagemagick|gitleaks|unfaker|tiled|ktx-software|oxipng|pngquant|gltfpack|gltf-transform|rfxgen|actionlint|shellcheck|python-tools|downloads)")),
]
ALLOW = re.compile(r"~~|superseded|historical|banned|no independent art|"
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

# --- navy-as-colour (workflows/ only; D4: navy is a violation) ------------
NAVY_ALLOW = re.compile(
    r"no navy|never navy|navy is a violation|navy.{0,30}violation|"
    r"violation.{0,30}navy|navy rejected|navy pixels fail|navy/blue|"
    r"navy violation|navy-free|without navy|reject|banned|removed|"
    r"superseded|historical|~~|fail", re.I)
for p in sorted(W.rglob("*.md")):
    rel = p.relative_to(ROOT)
    lines = p.read_text(encoding="utf-8", errors="ignore").splitlines()
    for i, line in enumerate(lines, 1):
        if not re.search(r"\bnavy\b", line, re.I):
            continue
        context = (lines[i - 2] + " " if i > 1 else "") + line
        if NAVY_ALLOW.search(context):
            continue
        err("navy", f"{rel}:{i}: navy as colour (D4 violation): "
                    f"{line.strip()[:140]}")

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
