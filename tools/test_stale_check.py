#!/usr/bin/env python3
"""Tests for tools/stale_check.py — tmp fixtures only, stdlib unittest.

Run: python3 tools/test_stale_check.py
"""
import contextlib
import importlib.util
import io
import os
import tempfile
import time
import unittest
from pathlib import Path

_spec = importlib.util.spec_from_file_location(
    "stale_check", Path(__file__).with_name("stale_check.py"))
sc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sc)

NOW = 1_800_000_000.0  # fixed 'now' so ages are deterministic


def make_repo(root, topics=2, readme_count=2, boundaries_counts=(2,),
              state_age_h=1.0, handoffs=(), index_text=None):
    root = Path(root)
    (root / "workflows").mkdir(parents=True)
    (root / "studio" / "handoffs").mkdir(parents=True)
    for i in range(1, topics + 1):
        (root / "workflows" / f"{i:02d}-topic-{i}.md").write_text("# t\n")
    (root / "workflows" / "README.md").write_text(
        f"Counts: **{readme_count} topics**\n" if readme_count is not None
        else "no count here\n")
    mentions = ", ".join(f"{n} topics" for n in boundaries_counts)
    (root / "workflows" / "BOUNDARIES.md").write_text(
        f"Counts: {mentions}\n" if boundaries_counts else "no count\n")
    for rel in ("studio/CURRENT.md", "studio/STATUS.md", "studio/LEDGER.md",
                "workflows/BOUNDARIES.md"):
        p = root / rel
        if not p.exists():
            p.write_text("# state\n")
        t = NOW - state_age_h * 3600
        os.utime(p, (t, t))
    for name in handoffs:
        (root / "studio" / "handoffs" / name).write_text("# handoff\n")
    if index_text is not None:
        (root / "studio" / "handoffs" / "README.md").write_text(index_text)
    return root


class StaleCheckTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def statuses(self, results):
        return {name: status for status, name, _ in results}

    def test_healthy_repo_all_pass_exit_0(self):
        make_repo(self.root, handoffs=("a.md",),
                  index_text="- [a](a.md)\n")
        results = sc.run(self.root, now=NOW)
        self.assertTrue(all(s == "PASS" for s, _, _ in results), results)
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(sc.main(["--root", str(self.root),
                                      "--max-age-hours", "100000"]), 0)

    def test_readme_count_mismatch_fails(self):
        make_repo(self.root, topics=3, readme_count=2,
                  boundaries_counts=(3,))
        status, _, detail = sc.check_readme_count(self.root)
        self.assertEqual(status, "FAIL")
        self.assertIn("claims 2", detail)
        self.assertIn("actual 3", detail)

    def test_readme_missing_count_warns_not_fails(self):
        make_repo(self.root, readme_count=None)
        self.assertEqual(sc.check_readme_count(self.root)[0], "WARN")

    def test_boundaries_all_stale_fails_mixed_warns(self):
        make_repo(self.root, boundaries_counts=(99,))
        self.assertEqual(sc.check_boundaries_count(self.root)[0], "FAIL")
        make_repo(self.root / "mixed", boundaries_counts=(2, 99))
        self.assertEqual(
            sc.check_boundaries_count(self.root / "mixed")[0], "WARN")

    def test_old_state_files_warn_missing_fails(self):
        make_repo(self.root, state_age_h=100.0)
        got = self.statuses(sc.check_state_age(self.root, now=NOW))
        self.assertEqual(got["age:studio/CURRENT.md"], "WARN")
        (self.root / "studio" / "LEDGER.md").unlink()
        got = self.statuses(sc.check_state_age(self.root, now=NOW))
        self.assertEqual(got["age:studio/LEDGER.md"], "FAIL")

    def test_state_skew_warns(self):
        make_repo(self.root, state_age_h=1.0)
        old = NOW - 100 * 3600
        os.utime(self.root / "studio" / "STATUS.md", (old, old))
        got = self.statuses(sc.check_state_age(self.root, now=NOW))
        self.assertEqual(got["age:skew"], "WARN")

    def test_handoffs_unindexed_warns_missing_link_fails(self):
        make_repo(self.root, handoffs=("a.md", "b.md"),
                  index_text="- [a](a.md)\n- [gone](gone.md)\n")
        results = sc.check_handoffs(self.root)
        self.assertEqual(sorted(s for s, _, _ in results), ["FAIL", "WARN"])

    def test_handoffs_no_index_warns_empty_passes(self):
        make_repo(self.root, handoffs=("a.md",))
        self.assertEqual(sc.check_handoffs(self.root)[0][0], "WARN")
        make_repo(self.root / "empty")
        self.assertEqual(sc.check_handoffs(self.root / "empty")[0][0], "PASS")

    # --- handoff indexed/link tightening ---

    def handoff_statuses(self, root=None):
        return sorted(s for s, _, _ in sc.check_handoffs(root or self.root))

    def test_substring_mention_does_not_index(self):
        # xa.md / a.md.bak / A.md contain or resemble a.md; none is it.
        make_repo(self.root, handoffs=("a.md",),
                  index_text="see xa.md, a.md.bak and A.md\n")
        results = sc.check_handoffs(self.root)
        self.assertEqual(self.handoff_statuses(), ["WARN"])
        self.assertIn("a.md", results[0][2])

    def test_index_section_only_counts_entries(self):
        # Prose above ## Index (even under an Index-titled H1) is not
        # an entry; the backticked table row inside it is.
        make_repo(self.root, handoffs=("a.md", "b.md"), index_text=(
            "# Handoffs — Index & Rules\n\na.md is mentioned in prose.\n"
            "\n## Index\n\n| Path |\n|---|\n| `b.md` |\n"))
        results = sc.check_handoffs(self.root)
        self.assertEqual(self.handoff_statuses(), ["WARN"])
        self.assertIn("'a.md'", results[0][2])
        self.assertNotIn("b.md", results[0][2])

    def test_backticked_missing_in_index_section_fails(self):
        # Real index lists paths in backticks, not links: a deleted
        # handoff still listed there is indexed-but-missing = FAIL,
        # even when no handoff files remain at all.
        make_repo(self.root, handoffs=("a.md",), index_text=(
            "## Index\n\n| `a.md` |\n| `gone.md` |\n"
            "| `studio/handoffs/also-gone.md` |\n"))
        results = sc.check_handoffs(self.root)
        self.assertEqual(self.handoff_statuses(), ["FAIL"])
        self.assertIn("gone.md", results[0][2])
        make_repo(self.root / "empty", index_text=(
            "## Index\n\n| `gone.md` |\n"))
        self.assertEqual(self.handoff_statuses(self.root / "empty"),
                         ["FAIL"])

    def test_dead_link_fails_even_with_no_handoffs(self):
        make_repo(self.root, index_text="- [gone](gone.md)\n")
        self.assertEqual(self.handoff_statuses(), ["FAIL"])

    def test_link_forms_resolve_and_external_ignored(self):
        make_repo(self.root, handoffs=("a.md", "b c.md", "d.md"),
                  index_text=(
                      "- [a](./a.md#section)\n"
                      "- [b](<b%20c.md> \"title\")\n"
                      "- [d][dref] [ext](https://example.com/gone.md) "
                      "[mail](mailto:x@example.com) [top](#index)\n"
                      "\n[dref]: d.md\n"))
        self.assertEqual(self.handoff_statuses(), ["PASS"])

    def test_wrong_path_link_no_basename_fallback(self):
        # sub/a.md is dead even though a.md exists at the top, and
        # the link text alone does not index a.md.
        make_repo(self.root, handoffs=("a.md",),
                  index_text="- [a.md](sub/a.md)\n")
        self.assertEqual(self.handoff_statuses(), ["FAIL", "WARN"])

    def test_link_outside_handoffs_checked_not_indexing(self):
        make_repo(self.root, handoffs=("a.md",), index_text=(
            "- [current](../CURRENT.md) [gone](../gone.md)\n"
            "- [a](a.md)\n"))
        results = sc.check_handoffs(self.root)
        self.assertEqual(self.handoff_statuses(), ["FAIL"])
        self.assertIn("../gone.md", results[0][2])

    def test_non_md_link_checked_dir_link_ok(self):
        make_repo(self.root, handoffs=("a.md",), index_text=(
            "- [a](a.md) [evidence](evidence/) [img](missing.png)\n"))
        (self.root / "studio" / "handoffs" / "evidence").mkdir()
        self.assertEqual(self.handoff_statuses(), ["FAIL"])
        (self.root / "studio" / "handoffs" / "missing.png").write_bytes(b"x")
        self.assertEqual(self.handoff_statuses(), ["PASS"])

    def test_fenced_examples_index_and_link_nothing(self):
        make_repo(self.root, handoffs=("a.md",), index_text=(
            "## Index\n\n```\n| `a.md` | [x](gone.md)\n```\n"))
        self.assertEqual(self.handoff_statuses(), ["WARN"])

    def test_multiple_indexes_warn_secondary_not_a_handoff(self):
        make_repo(self.root, handoffs=("a.md",),
                  index_text="## Index\n\n(no entries yet)\n")
        (self.root / "studio" / "handoffs" / "INDEX.md").write_text(
            "- [a](a.md)\n")
        results = sc.check_handoffs(self.root)
        # WARN x2: multiple indexes + a.md unindexed in README (the
        # index of record); INDEX.md itself is not an unindexed file.
        self.assertEqual(self.handoff_statuses(), ["WARN", "WARN"])
        self.assertTrue(any("multiple index" in d for _, _, d in results))

    def test_non_handoff_files_ignored_nested_warns(self):
        make_repo(self.root, handoffs=("a.md", "TEMPLATE-x.md"),
                  index_text="- [a](a.md)\n")
        d = self.root / "studio" / "handoffs"
        (d / ".gitkeep").write_text("")
        (d / "notes.txt").write_text("not a handoff\n")
        self.assertEqual(self.handoff_statuses(), ["PASS"])
        (d / "archive").mkdir()
        (d / "archive" / "old.md").write_text("# old\n")
        results = sc.check_handoffs(self.root)
        self.assertEqual(self.handoff_statuses(), ["WARN"])
        self.assertIn("archive/old.md", results[0][2])

    def test_broken_symlink_handoff_fails(self):
        make_repo(self.root, index_text="## Index\n\n| `a.md` |\n")
        try:
            os.symlink("gone.md",
                       self.root / "studio" / "handoffs" / "a.md")
        except (OSError, NotImplementedError):
            self.skipTest("symlinks unavailable")
        self.assertEqual(self.handoff_statuses(), ["FAIL"])

    def test_empty_index_warns(self):
        make_repo(self.root, index_text="\n")
        self.assertEqual(self.handoff_statuses(), ["WARN"])

    def test_index_section_ends_at_next_heading(self):
        # Entries after the Index section, and backticked paths into
        # other directories inside it, neither index nor fail.
        make_repo(self.root, handoffs=("a.md",), index_text=(
            "## Index\n\nState: `studio/CURRENT.md`, "
            "`workflows/BOUNDARIES.md`.\n"
            "\n## Archive\n\n| `a.md` |\n"))
        self.assertEqual(self.handoff_statuses(), ["WARN"])

    def test_root_relative_link_indexes(self):
        make_repo(self.root, handoffs=("a.md",),
                  index_text="- [a](/studio/handoffs/a.md)\n")
        self.assertEqual(self.handoff_statuses(), ["PASS"])

    # --- heading / HTML edges ---

    def test_setext_and_html_index_headings(self):
        # Setext H2 and HTML H2 are Index headings too: prose above
        # them does not index, entries below them do, and the section
        # ends at the next heading of any form.
        make_repo(self.root, handoffs=("a.md", "b.md"), index_text=(
            "a.md in prose.\n\nIndex\n-----\n\n| `b.md` |\n"))
        results = sc.check_handoffs(self.root)
        self.assertEqual(self.handoff_statuses(), ["WARN"])
        self.assertIn("'a.md'", results[0][2])
        make_repo(self.root / "html", handoffs=("a.md", "b.md"),
                  index_text=(
                      "<h1>Handoffs</h1>\na.md in prose.\n"
                      '<h2 id="idx">Index</h2>\n| `b.md` |\n'
                      "<h2>Archive</h2>\n| `a.md` |\n"))
        results = sc.check_handoffs(self.root / "html")
        self.assertEqual(self.handoff_statuses(self.root / "html"),
                         ["WARN"])
        self.assertIn("'a.md'", results[0][2])

    def test_markup_and_indented_atx_index_heading(self):
        make_repo(self.root, handoffs=("a.md", "b.md"), index_text=(
            "a.md in prose.\n\n  ## **[Index](#index)**\n\n"
            "| `b.md` |\n"))
        results = sc.check_handoffs(self.root)
        self.assertEqual(self.handoff_statuses(), ["WARN"])
        self.assertIn("'a.md'", results[0][2])
        # 4-space indent is a code block, not a heading: no Index
        # section, so the whole file counts (and nothing FAILs).
        make_repo(self.root / "code", handoffs=("a.md",), index_text=(
            "    ## Index\n\n| `a.md` |\n"))
        self.assertEqual(self.handoff_statuses(self.root / "code"),
                         ["PASS"])

    def test_duplicate_index_sections_unioned_ancestor_dropped(self):
        make_repo(self.root, handoffs=("a.md", "b.md", "c.md"),
                  index_text=(
                      "# Index\n\nc.md in prose under the title.\n"
                      "\n## Index\n\n| `a.md` |\n"
                      "\n## Notes\n\n(none)\n"
                      "\n## Index\n\n| `b.md` |\n"))
        results = sc.check_handoffs(self.root)
        self.assertEqual(self.handoff_statuses(), ["WARN"])
        self.assertIn("'c.md'", results[0][2])

    def test_html_links_index_and_dead_html_link_fails(self):
        make_repo(self.root, handoffs=("a.md", "b.md", "c&d.md"),
                  index_text=(
                      "## Index\n\n"
                      '<a href="a.md">a</a> '
                      "<A HREF='b.md'>b</A> "
                      '<a href=c&amp;d.md>c</a> '
                      '<img src="missing.png">\n'))
        results = sc.check_handoffs(self.root)
        self.assertEqual(self.handoff_statuses(), ["FAIL"])
        self.assertIn("missing.png", results[0][2])

    def test_html_anchor_text_alone_does_not_index(self):
        make_repo(self.root, handoffs=("a.md",), index_text=(
            '## Index\n\n<a href="sub/a.md">a.md</a>\n'))
        self.assertEqual(self.handoff_statuses(), ["FAIL", "WARN"])

    def test_html_comment_and_pre_examples_index_nothing(self):
        make_repo(self.root, handoffs=("a.md",), index_text=(
            "## Index\n\n<!-- | `a.md` | [x](gone.md) -->\n"
            "<pre>| `a.md` | <a href=\"gone.md\">x</a></pre>\n"))
        self.assertEqual(self.handoff_statuses(), ["WARN"])

    def test_html_code_path_indexes_and_missing_fails(self):
        make_repo(self.root, handoffs=("a.md",), index_text=(
            "## Index\n\n| <code>a.md</code> |\n"))
        self.assertEqual(self.handoff_statuses(), ["PASS"])
        make_repo(self.root / "gone", index_text=(
            "## Index\n\n| <code>gone.md</code> |\n"))
        self.assertEqual(self.handoff_statuses(self.root / "gone"),
                         ["FAIL"])

    # --- fence length / indented code / reference definitions ---

    def test_fence_length_and_closing_rules(self):
        # A 4-backtick fence contains 3-backtick lines; a shorter
        # closing fence, or one carrying an info string, does not
        # close. Examples inside index/link nothing.
        make_repo(self.root, handoffs=("a.md",), index_text=(
            "## Index\n\n````\n```\n| `a.md` | [x](gone.md)\n```\n````\n"))
        self.assertEqual(self.handoff_statuses(), ["WARN"])
        make_repo(self.root / "short", handoffs=("a.md",), index_text=(
            "## Index\n\n`````\n| `a.md` |\n```\n[x](gone.md)\n`````\n"))
        self.assertEqual(self.handoff_statuses(self.root / "short"),
                         ["WARN"])
        make_repo(self.root / "info", handoffs=("a.md",), index_text=(
            "## Index\n\n```\n| `a.md` |\n``` python\n[x](gone.md)\n```\n"))
        self.assertEqual(self.handoff_statuses(self.root / "info"),
                         ["WARN"])
        # A longer closing fence does close; entries after it count.
        make_repo(self.root / "long", handoffs=("a.md",), index_text=(
            "## Index\n\n```\n[x](gone.md)\n`````\n\n| `a.md` |\n"))
        self.assertEqual(self.handoff_statuses(self.root / "long"),
                         ["PASS"])
        # Tilde fence containing backticks; backtick info string
        # containing backticks is a code span, not a fence.
        make_repo(self.root / "tilde", handoffs=("a.md",), index_text=(
            "## Index\n\n~~~\n```\n| `a.md` |\n~~~\n"))
        self.assertEqual(self.handoff_statuses(self.root / "tilde"),
                         ["WARN"])
        make_repo(self.root / "span", handoffs=("a.md",), index_text=(
            "## Index\n\n``` [x](gone.md) ```\n"))
        self.assertEqual(self.handoff_statuses(self.root / "span"),
                         ["WARN"])

    def test_indented_code_indexes_and_links_nothing(self):
        # 4-space and tab indented blocks are code examples.
        make_repo(self.root, handoffs=("a.md",), index_text=(
            "## Index\n\n    | `a.md` | [x](gone.md)\n"))
        self.assertEqual(self.handoff_statuses(), ["WARN"])
        make_repo(self.root / "tab", handoffs=("a.md",), index_text=(
            "## Index\n\n\t| `a.md` | [x](gone.md)\n"))
        self.assertEqual(self.handoff_statuses(self.root / "tab"),
                         ["WARN"])
        # An indented fence line is indented code, not a fence: the
        # unindented entry after it still counts.
        make_repo(self.root / "fence", handoffs=("a.md",), index_text=(
            "## Index\n\n    ```\n    [x](gone.md)\n    ```\n"
            "\n| `a.md` |\n"))
        self.assertEqual(self.handoff_statuses(self.root / "fence"),
                         ["PASS"])

    def test_indented_paragraph_continuation_is_prose(self):
        # Indented code cannot interrupt a paragraph, including a
        # list item's paragraph (below list-indent + 4); deeper
        # indentation inside the item is code again.
        make_repo(self.root, handoffs=("a.md",), index_text=(
            "## Index\n\nentry:\n    a.md\n"))
        self.assertEqual(self.handoff_statuses(), ["PASS"])
        make_repo(self.root / "list", handoffs=("a.md",), index_text=(
            "## Index\n\n- entry\n\n    a.md\n"))
        self.assertEqual(self.handoff_statuses(self.root / "list"),
                         ["PASS"])
        make_repo(self.root / "listcode", handoffs=("a.md",), index_text=(
            "## Index\n\n- entry\n\n        a.md [x](gone.md)\n"))
        self.assertEqual(self.handoff_statuses(self.root / "listcode"),
                         ["WARN"])

    def test_unused_reference_definition_renders_nothing(self):
        # A definition alone neither indexes its target nor fails
        # as a dead link; only a usage links.
        make_repo(self.root, handoffs=("a.md",), index_text=(
            "## Index\n\n[a]: a.md\n"))
        self.assertEqual(self.handoff_statuses(), ["WARN"])
        make_repo(self.root / "dead", handoffs=("a.md",), index_text=(
            "## Index\n\n| `a.md` |\n\n[x]: gone.md\n"))
        self.assertEqual(self.handoff_statuses(self.root / "dead"),
                         ["PASS"])
        make_repo(self.root / "used", handoffs=("a.md",), index_text=(
            "## Index\n\n[a][r]\n\n[r]: gone.md\n"))
        self.assertEqual(self.handoff_statuses(self.root / "used"),
                         ["FAIL", "WARN"])

    def test_reference_definition_is_document_global(self):
        # Definition outside the Index section, usage inside: the
        # rendered index entry links a.md, so it indexes. The
        # reverse (definition inside, usage outside) does not.
        make_repo(self.root, handoffs=("a.md",), index_text=(
            "## Index\n\n[a][r]\n\n## Archive\n\n[r]: a.md\n"))
        self.assertEqual(self.handoff_statuses(), ["PASS"])
        make_repo(self.root / "rev", handoffs=("a.md",), index_text=(
            "## Index\n\n(no entries)\n\n[r]: a.md\n"
            "\n## Archive\n\n[a][r]\n"))
        self.assertEqual(self.handoff_statuses(self.root / "rev"),
                         ["WARN"])

    def test_reference_definition_forms(self):
        # Destination/title on following lines, angle destination,
        # label case/whitespace normalisation, collapsed and
        # shortcut usages.
        make_repo(self.root, handoffs=("a.md", "b.md", "c.md", "d.md"),
                  index_text=(
                      "## Index\n\n[a][r1] [My  Ref][] [r3] [d][r4]\n"
                      "\n[r1]:\n  a.md\n[my ref]: <b.md> 'title'\n"
                      "[r3]: c.md\n  \"title on next line\"\n"
                      "[r4]: d.md (title)\n"))
        self.assertEqual(self.handoff_statuses(), ["PASS"])

    def test_reference_definition_first_wins_and_junk_invalid(self):
        make_repo(self.root, handoffs=("a.md",), index_text=(
            "## Index\n\n[a][r]\n\n[r]: a.md\n[r]: gone.md\n"))
        self.assertEqual(self.handoff_statuses(), ["PASS"])
        make_repo(self.root / "firstdead", handoffs=("a.md",),
                  index_text=(
                      "## Index\n\n[a][r]\n\n[r]: gone.md\n[r]: a.md\n"))
        self.assertEqual(self.handoff_statuses(self.root / "firstdead"),
                         ["FAIL", "WARN"])
        # Trailing junk: not a definition, so no dead-link FAIL and
        # the usage it would have served stays unresolved.
        make_repo(self.root / "junk", handoffs=("a.md",), index_text=(
            "## Index\n\n| `a.md` |\n\n[x]: gone.md junk\n"))
        self.assertEqual(self.handoff_statuses(self.root / "junk"),
                         ["PASS"])
        make_repo(self.root / "junkuse", handoffs=("a.md",),
                  index_text="## Index\n\n[a][r]\n\n[r]: sub/a.md junk\n")
        self.assertEqual(self.handoff_statuses(self.root / "junkuse"),
                         ["WARN"])
        # Indented definition is code; undefined label is literal.
        make_repo(self.root / "code", handoffs=("a.md",), index_text=(
            "## Index\n\n[a][r]\n\n    [r]: a.md\n"))
        self.assertEqual(self.handoff_statuses(self.root / "code"),
                         ["WARN"])
        make_repo(self.root / "undef", handoffs=("a.md",), index_text=(
            "## Index\n\n[a][nope]\n"))
        self.assertEqual(self.handoff_statuses(self.root / "undef"),
                         ["WARN"])

    def test_footnote_definition_is_not_a_link_definition(self):
        # Footnote bodies render at the document end: they do not
        # index, but a dead link inside one still FAILs.
        make_repo(self.root, handoffs=("a.md",), index_text=(
            "## Index\n\nnote[^r]\n\n[^r]: a.md\n"))
        self.assertEqual(self.handoff_statuses(), ["WARN"])
        make_repo(self.root / "dead", handoffs=("a.md",), index_text=(
            "## Index\n\n| `a.md` | note[^r]\n\n[^r]: [x](gone.md)\n"))
        self.assertEqual(self.handoff_statuses(self.root / "dead"),
                         ["FAIL"])

    def test_main_nonzero_only_on_fail(self):
        # WARN-only repo (old state files, counts correct): exit 0.
        make_repo(self.root, state_age_h=10000.0)
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(sc.main(["--root", str(self.root)]), 0)
        # FAIL repo (readme count wrong): exit nonzero.
        make_repo(self.root / "bad", readme_count=42)
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(sc.main(["--root", str(self.root / "bad")]), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
