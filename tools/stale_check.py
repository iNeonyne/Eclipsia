#!/usr/bin/env python3
"""Stale-check for Eclipsia single-source-of-truth files (playbook 136).

Stdlib only. Checks, without modifying anything:
  1. Topic count claimed in workflows/README.md vs actual numbered
     workflows/[0-9]*.md files on disk.
  2. Topic-count mentions in workflows/BOUNDARIES.md vs actual files.
  3. mtime age of studio/CURRENT.md, studio/STATUS.md,
     studio/LEDGER.md, workflows/BOUNDARIES.md (age = WARN, missing
     = FAIL), plus age skew between them.
  4. studio/handoffs/ index (README.md / INDEX.md) vs handoff files:
     unindexed file = WARN, indexed-but-missing file / dead local
     link = FAIL. "Indexed" means an exact filename token, backticked
     path, or link resolving to the file inside the index's Index
     section (whole file if it has no Index heading) — a substring of
     a longer name, a mention in prose before that section, or a
     fenced-code example does not count. ATX, setext and HTML
     headings all count as headings; HTML <a href>/<img src> links
     and <code> paths count like their Markdown forms, while HTML
     comments and <pre> examples index/link nothing. Links are
     resolved exactly
     as written relative to studio/handoffs/ (no basename fallback);
     external/anchor links are ignored, local non-.md links and
     reference-style links are checked too.

Prints one PASS/WARN/FAIL line per check plus a summary.
Exit code is nonzero only when at least one check FAILs.

Usage: python3 tools/stale_check.py [--root DIR] [--max-age-hours N]
"""
import argparse
import html
import os
import re
import sys
import time
from pathlib import Path
from urllib.parse import unquote

TOPIC_RE = re.compile(r"(\d+)\s+topics\b")
STATE_FILES = (
    "studio/CURRENT.md",
    "studio/STATUS.md",
    "studio/LEDGER.md",
    "workflows/BOUNDARIES.md",
)
INDEX_NAMES = ("README.md", "INDEX.md", "index.md")


def actual_topic_count(root):
    wf = Path(root) / "workflows"
    if not wf.is_dir():
        return None
    return sum(1 for p in wf.iterdir()
               if p.is_file() and re.match(r"\d+.*\.md$", p.name))


def _read(path):
    try:
        return Path(path).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None


def check_readme_count(root):
    actual = actual_topic_count(root)
    if actual is None:
        return ("FAIL", "readme-topic-count", "workflows/ directory missing")
    text = _read(Path(root) / "workflows" / "README.md")
    if text is None:
        return ("FAIL", "readme-topic-count", "workflows/README.md missing")
    m = TOPIC_RE.search(text)
    if not m:
        return ("WARN", "readme-topic-count",
                f"no 'N topics' count in workflows/README.md; actual={actual}")
    claimed = int(m.group(1))
    if claimed == actual:
        return ("PASS", "readme-topic-count",
                f"README claims {claimed} topics, actual {actual}")
    return ("FAIL", "readme-topic-count",
            f"README claims {claimed} topics, actual {actual} "
            f"numbered workflows/*.md files — sync the index/counts")


def check_boundaries_count(root):
    actual = actual_topic_count(root)
    if actual is None:
        return ("FAIL", "boundaries-topic-count", "workflows/ directory missing")
    text = _read(Path(root) / "workflows" / "BOUNDARIES.md")
    if text is None:
        return ("FAIL", "boundaries-topic-count",
                "workflows/BOUNDARIES.md missing")
    mentions = [int(n) for n in TOPIC_RE.findall(text)]
    if not mentions:
        return ("WARN", "boundaries-topic-count",
                f"no 'N topics' mention in BOUNDARIES.md; actual={actual}")
    if all(n == actual for n in mentions):
        return ("PASS", "boundaries-topic-count",
                f"BOUNDARIES mentions {mentions}, actual {actual}")
    if actual in mentions:
        return ("WARN", "boundaries-topic-count",
                f"BOUNDARIES mentions {mentions}, actual {actual}; "
                f"stale/historical count mention(s) present — date or fix them")
    return ("FAIL", "boundaries-topic-count",
            f"BOUNDARIES mentions {mentions}, actual {actual} — sync counts")


def check_state_age(root, now=None, max_age_hours=48.0):
    now = time.time() if now is None else now
    results, mtimes = [], {}
    for rel in STATE_FILES:
        p = Path(root) / rel
        if not p.is_file():
            results.append(("FAIL", f"age:{rel}", "missing"))
            continue
        mtime = p.stat().st_mtime
        mtimes[rel] = mtime
        age_h = (now - mtime) / 3600.0
        if age_h < -1.0:
            results.append(("WARN", f"age:{rel}",
                            f"mtime {-age_h:.1f}h in the future — clock/checkout skew?"))
        elif age_h > max_age_hours:
            results.append(("WARN", f"age:{rel}",
                            f"last modified {age_h:.1f}h ago "
                            f"(> {max_age_hours:g}h) — stale? sync duty owed"))
        else:
            results.append(("PASS", f"age:{rel}",
                            f"last modified {age_h:.1f}h ago"))
    if len(mtimes) >= 2:
        skew_h = (max(mtimes.values()) - min(mtimes.values())) / 3600.0
        if skew_h > max_age_hours:
            results.append(("WARN", "age:skew",
                            f"state files span {skew_h:.1f}h of mtimes "
                            f"(> {max_age_hours:g}h) — one of them was not "
                            f"synced with the others"))
    return results


_FENCE_RE = re.compile(r"^\s*(```|~~~)")
_INLINE_LINK_RE = re.compile(
    r"\]\(\s*(?:<([^>\n]+)>|([^\s)]+))"
    r"(?:\s+(?:\"[^\"]*\"|'[^']*'|\([^)]*\)))?\s*\)")
_REF_DEF_RE = re.compile(
    r"^\s{0,3}\[(?!\^)[^\]]+\]:\s*(?:<([^>\n]+)>|(\S+))", re.M)
_CODE_SPAN_RE = re.compile(r"``([^`]+)``|`([^`\n]+)`")
_BACKTICK_MD_RE = re.compile(
    r"(?<![\w.\-/])((?:studio/handoffs/|\./)?[^\s`'\"|<>*{}/]+\.md)"
    r"(?![\w.\-])")
_SCHEME_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")
_HTML_LINK_RE = re.compile(
    r"<(?:a|img|link)\b[^>]*?\b(?:href|src)\s*=\s*"
    r"(?:\"([^\"]*)\"|'([^']*)'|([^\s\"'=<>`]+))", re.I)
_HTML_CODE_RE = re.compile(r"<code\b[^>]*>(.*?)</code\s*>", re.I | re.S)
_HTML_COMMENT_RE = re.compile(r"<!--.*?(?:-->|\Z)", re.S)
_HTML_PRE_RE = re.compile(r"<pre\b[^>]*>.*?(?:</pre\s*>|\Z)", re.I | re.S)
_HTML_TAG_RE = re.compile(r"<[^>]+>")
_ATX_RE = re.compile(r"^ {0,3}(#{1,6})(?:[ \t]+(.*?))?[ \t]*$")
_HTML_HEADING_RE = re.compile(
    r"^ {0,3}<h([1-6])\b[^>]*>(.*?)</h\1\s*>[ \t]*$", re.I)
_SETEXT_RE = re.compile(r"^ {0,3}(=+|-+)[ \t]*$")


def _strip_fenced(text):
    """Drop fenced code blocks: examples there index/link nothing."""
    out, fence = [], None
    for line in text.splitlines():
        m = _FENCE_RE.match(line)
        if m:
            fence = None if fence == m.group(1) else (fence or m.group(1))
            continue
        if fence is None:
            out.append(line)
    return "\n".join(out)


def _strip_noncontent(text):
    """Fenced code, HTML comments and <pre> examples index/link nothing."""
    text = _strip_fenced(text)
    text = _HTML_COMMENT_RE.sub(" ", text)
    return _HTML_PRE_RE.sub(" ", text)


def _clean_heading(raw):
    """Heading text with inline markup removed: '**[Index](#)**' -> 'index'."""
    raw = _HTML_TAG_RE.sub("", raw or "")
    raw = re.sub(r"!?\[([^\]]*)\](?:\([^)]*\)|\[[^\]]*\])", r"\1", raw)
    raw = html.unescape(raw).replace("`", "")
    raw = re.sub(r"(\*\*|__|\*|_|~~)", "", raw)
    return re.sub(r"\s+", " ", raw).strip().strip(":.").lower()


def _headings(lines):
    """All headings as (line_index, span_lines, level, cleaned_title).

    ATX (<=3-space indent; 4+ is a code block), setext (===/--- under
    a paragraph line) and single-line HTML <h1>..<h6> forms.
    """
    found, i = [], 0
    while i < len(lines):
        line = lines[i]
        m = _ATX_RE.match(line)
        if m and (m.group(2) is not None or line.strip().strip("#") == ""):
            title = re.sub(r"[ \t]+#+$", "", m.group(2) or "")
            found.append((i, 1, len(m.group(1)), _clean_heading(title)))
            i += 1
            continue
        m = _HTML_HEADING_RE.match(line)
        if m:
            found.append((i, 1, int(m.group(1)), _clean_heading(m.group(2))))
            i += 1
            continue
        if (i + 1 < len(lines) and line.strip()
                and not re.match(r"^( {4}|\t|>|[-*+]\s|\d+[.)]\s|\||"
                                 r"#{1,6}\s|<|[-=_*]{3,}[ \t]*$)", line)):
            m = _SETEXT_RE.match(lines[i + 1])
            if m:
                found.append((i, 2, 1 if m.group(1).startswith("=") else 2,
                              _clean_heading(line)))
                i += 2
                continue
        i += 1
    return found


def _index_section(text):
    """Text under the best 'Index' heading(s), else (whole text, False).

    Returns (section_text, had_heading). A mention in the rules/prose
    above the Index heading is not an index entry. Best heading wins:
    an exact "## Index" beats a document title that merely contains
    the word ("# Handoffs — Index & Rules"), whose section would be
    the whole file, prose included. Duplicate best-scoring sibling
    Index sections are unioned; a best-scoring ancestor of another
    best-scoring Index heading (e.g. "# Index" over "## Index") is
    dropped, so the prose between them stays prose.
    """
    lines = text.splitlines()
    headings = _headings(lines)

    def score(title):
        if not re.search(r"\bindex\b", title):
            return 0
        return (3 if title == "index" else
                2 if re.match(r"index\b|.*\bindex$", title) else 1)

    scored = [(score(h[3]), h) for h in headings]
    best = max((s for s, _ in scored), default=0)
    if not best:
        return text, False
    chosen = [h for s, h in scored if s == best]
    # Section body of each chosen heading: until the next heading of
    # the same or higher level (any heading form).
    sections = []
    for idx, span, level, _title in chosen:
        end = len(lines)
        for j, _s, lvl, _t in headings:
            if j > idx and lvl <= level:
                end = j
                break
        sections.append((idx, end, "\n".join(lines[idx + span:end])))
    kept = [body for idx, end, body in sections
            if not any(idx < other < end
                       for other, _e, _b in sections if other != idx)]
    return "\n".join(kept), True


def _link_targets(text):
    """Raw link targets: Markdown inline/reference + HTML href/src.

    Code spans (Markdown or <code>) are excluded: a link shown as
    code is an example, not a link.
    """
    text = _CODE_SPAN_RE.sub(" ", text)
    text = _HTML_CODE_RE.sub(" ", text)
    targets = [a or b for a, b in _INLINE_LINK_RE.findall(text)]
    targets += [a or b for a, b in _REF_DEF_RE.findall(text)]
    targets += [a or b or c for a, b, c in _HTML_LINK_RE.findall(text)]
    return targets


def _resolve_link(root, d, raw):
    """Local path a link target points at, or None if not local.

    Resolved exactly as written relative to the handoffs dir (no
    basename fallback); fragment/query stripped, %XX decoded.
    External, scheme (mailto: etc.) and anchor-only targets -> None.
    A leading / is tried repo-root-relative.
    """
    target = unquote(html.unescape(raw.strip())).split("#", 1)[0].split("?", 1)[0]
    if not target or target.startswith("//") or _SCHEME_RE.match(target):
        return None
    if target.startswith("/"):
        return Path(os.path.normpath(Path(root) / target.lstrip("/")))
    return Path(os.path.normpath(Path(d) / target))


def _backtick_refs(section):
    """Bare / studio/handoffs/ *.md paths in code spans / <code>."""
    refs = []
    for double, single in _CODE_SPAN_RE.findall(section):
        refs += _BACKTICK_MD_RE.findall(double or single)
    for inner in _HTML_CODE_RE.findall(section):
        refs += _BACKTICK_MD_RE.findall(
            html.unescape(_HTML_TAG_RE.sub("", inner)))
    return refs


def check_handoffs(root):
    d = Path(root) / "studio" / "handoffs"
    if not d.is_dir():
        return [("WARN", "handoffs-index", "studio/handoffs/ missing")]
    entries = sorted(d.iterdir(), key=lambda p: p.name)
    indexes = [n for n in INDEX_NAMES
               if (d / n).is_file() or (d / n).is_symlink()]
    index = indexes[0] if indexes else None
    # Handoffs are flat *.md per the naming contract; dotfiles and
    # non-.md files are not handoffs, TEMPLATE-* is the template.
    handoffs = sorted(
        p.name for p in entries
        if p.name.endswith(".md") and p.name not in INDEX_NAMES
        and not p.name.lower().startswith("template-")
        and (p.is_file() or p.is_symlink()))
    results = []
    broken = [n for n in handoffs if not (d / n).is_file()]
    if broken:
        results.append(("FAIL", "handoffs-index",
                        f"broken symlink / unreadable handoff(s): {broken}"))
    nested = sorted(
        str(p.relative_to(d)) for p in d.rglob("*.md")
        if p.parent != d and p.is_file())
    if nested:
        results.append(("WARN", "handoffs-index",
                        f"nested .md under studio/handoffs/ (flat naming "
                        f"contract, not indexed): {nested}"))
    if len(indexes) > 1:
        results.append(("WARN", "handoffs-index",
                        f"multiple index files {indexes}; {index} is the "
                        f"index of record, the rest are drift"))
    if index is None:
        if handoffs:
            results.append(("WARN", "handoffs-index",
                            f"{len(handoffs)} handoff file(s) {handoffs} "
                            f"but no README.md/INDEX.md index"))
        elif not results:
            results.append(("PASS", "handoffs-index", "no handoff files"))
        return results
    text = _strip_noncontent(_read(d / index) or "")
    if not text.strip() and not handoffs:
        results.append(("WARN", "handoffs-index",
                        f"index {index} is empty"))
    section, had_heading = _index_section(text)
    # Indexed = link resolving to the file, backticked path, or exact
    # filename token — all inside the Index section when there is one.
    # Inline-link syntax is removed before the token search so link
    # text alone cannot index a file its target does not point at.
    indexed = set()
    for raw in _link_targets(section):
        path = _resolve_link(root, d, raw)
        if path is not None and path.parent == Path(os.path.normpath(d)):
            indexed.add(path.name)
    backtick_refs = _backtick_refs(section)
    indexed.update(Path(r).name for r in backtick_refs)
    plain = re.sub(r"!?\[[^\]]*\](?:\([^)]*\)|\[[^\]]*\])",
                   " ", section)
    # Same for HTML: anchor text/attributes alone index nothing;
    # other tags are dropped so <code>a.md</code> still counts.
    plain = re.sub(r"<a\b[^>]*>.*?</a\s*>", " ", plain, flags=re.I | re.S)
    plain = _HTML_TAG_RE.sub(" ", plain)
    for name in handoffs:
        if re.search(r"(?<![\w.\-/])(?:studio/handoffs/|\./)?"
                     + re.escape(name) + r"(?![\w.\-])", plain):
            indexed.add(name)
    unindexed = [n for n in handoffs if n not in indexed]
    if unindexed:
        results.append(("WARN", "handoffs-index",
                        f"not indexed in {index}"
                        + (" Index section" if had_heading else "")
                        + f": {unindexed}"))
    # Dead local links anywhere in any index file = FAIL, even when
    # there are no handoff files left for them to point at.
    missing = set()
    for name in indexes:
        body = _strip_noncontent(_read(d / name) or "")
        for raw in _link_targets(body):
            path = _resolve_link(root, d, raw)
            if path is not None and not path.exists():
                missing.add(raw)
    if missing:
        results.append(("FAIL", "handoffs-index",
                        f"index link(s) to missing file(s): "
                        f"{sorted(missing)}"))
    # A backticked handoff path in the Index table whose file is gone
    # is indexed-but-missing too (the real index uses backticks, not
    # links). Only with an Index heading: without one, backticked
    # names in prose may be naming examples, not entries.
    if had_heading:
        gone = sorted({r for r in backtick_refs
                       if not os.path.lexists(d / Path(r).name)})
        if gone:
            results.append(("FAIL", "handoffs-index",
                            f"{index} Index section lists missing "
                            f"file(s): {gone}"))
    if not results:
        results.append(("PASS", "handoffs-index",
                        f"{len(handoffs)} handoff(s) all indexed in "
                        f"{index}; local index links resolve"))
    return results


def run(root, now=None, max_age_hours=48.0):
    results = [check_readme_count(root), check_boundaries_count(root)]
    results += check_state_age(root, now=now, max_age_hours=max_age_hours)
    results += check_handoffs(root)
    return results


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent.parent),
                    help="repo root (default: parent of tools/)")
    ap.add_argument("--max-age-hours", type=float, default=48.0,
                    help="mtime age above which state files WARN (default 48)")
    args = ap.parse_args(argv)
    results = run(args.root, max_age_hours=args.max_age_hours)
    for status, name, detail in results:
        print(f"{status} {name}: {detail}")
    counts = {s: sum(1 for r in results if r[0] == s)
              for s in ("PASS", "WARN", "FAIL")}
    print(f"SUMMARY: {counts['PASS']} PASS, {counts['WARN']} WARN, "
          f"{counts['FAIL']} FAIL")
    return 1 if counts["FAIL"] else 0


if __name__ == "__main__":
    sys.exit(main())
