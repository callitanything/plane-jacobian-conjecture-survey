"""Exercise index generation and failure cases in a temporary survey."""

from pathlib import Path
import json
import subprocess
import sys
import tempfile
import unittest


class IndexTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        for subdir in ("tools", "routes/geometry", "cases", "guides"):
            (self.root / subdir).mkdir(parents=True)
        program = Path(__file__).with_name("catalogue.py")
        self.tool = self.root / "tools/catalogue.py"
        self.tool.write_bytes(program.read_bytes())
        (self.root / "tools/search.html").write_bytes(program.with_name("search.html").read_bytes())
        (self.root / "README.md").write_text("# Start\n", encoding="utf-8")
        (self.root / "guides/README.md").write_text("# Start\n\n## When two cases overlap\n", encoding="utf-8")
        self.menu = self.root / "routes" / "README.md"
        self.menu.write_text("# Methods\n\n## Curves\n\n* [Fibers](geometry/curves.md)\n", encoding="utf-8")
        self.chapter = self.root / "routes/geometry/curves.md"
        self.chapter.write_text(
            "# Fibers\n\n[Study](#sample)\n\n## Sources\n\n### Sample\n\n"
            "A. Author. [Paper](https://example.org/article). Theorem 1.\n", encoding="utf-8")
        self.case = self.root / "cases" / "Q0001.md"
        self.case.write_text(
            "# Q0001 · Étale curves\n\n<!-- index: curves | proof construction | bound -->\n\n"
            "[Cases](README.md) · [Guide](../guides/README.md) · [Fibers](../routes/geometry/curves.md)\n\n"
            "A [result](../routes/geometry/curves.md#sample) on $x^{2}$.\n\n**Scope.** Test.\n",
            encoding="utf-8")
        self.cli("build", "--through", "1")

    def cli(self, *args, error=None):
        result = subprocess.run([sys.executable, "-I", str(self.tool), *args],
                                capture_output=True, text=True, cwd=self.root)
        if error is None:
            self.assertEqual(result.returncode, 0, result.stderr)
        else:
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(error, result.stderr)
        return result.stdout

    def change(self, before, after):
        original = self.case.read_text(encoding="utf-8")
        self.assertIn(before, original)
        self.case.write_text(original.replace(before, after), encoding="utf-8")

    def test_combined_query_reports_the_edition_and_record(self):
        self.cli("check", "--through", "1")
        hit = self.cli("find", "etale", "--source", "sample", "--aim", "proof",
                       "--route", "curves", "--kind", "bound", "--json")
        self.assertEqual(json.loads(hit)["id"], "Q0001")
        self.assertIn("Theorem 1", json.loads(hit)["citations"][0])
        self.assertIn("**Scope.**", json.loads(hit)["markdown"])
        self.assertEqual(self.cli("find", "--aim", "existence"), "")
        self.cli("find", "--source", "Typo", error="Unknown source")
        self.assertIn("[Q0001](../cases/Q0001.md)", (self.root / "sources/README.md").read_text())

    def test_exact_id_excludes_cross_references(self):
        text = self.case.read_text(encoding="utf-8").replace(
            "Q0001", "Q0002").replace("**Scope.**", "See [Q0001](Q0001.md). **Scope.**")
        self.case.with_name("Q0002.md").write_text(text, encoding="utf-8")
        self.assertEqual(len(self.cli("find", "Q0001").splitlines()), 2)
        record = json.loads(self.cli("find", "--id", "q0001", "--json"))
        self.assertEqual(record["id"], "Q0001")
        self.assertEqual(self.cli("find", "--id", "Q0001", "--aim", "existence"), "")
        self.cli("find", "--id", "Q0003", error="Unknown ID")

    def test_navigation_and_case_references(self):
        index = (self.root / "cases/README.md").read_text(encoding="utf-8")
        self.assertIn("| Case | Title | Main topic |", index)
        self.assertIn("| [Fibers](../routes/geometry/curves.md) |", index)
        original = self.case.read_bytes()
        for old, new, error in (("[Guide](../guides/README.md)", "", "needs navigation"),
                                ("**Scope.**", "Q0001", "link to the case"),
                                ("**Scope.**", "[Q0002](Q0001.md)", "wrong case"),
                                ("**Scope.**", "## Review (L101)", "private review label")):
            with self.subTest(new=new):
                self.case.write_bytes(original)
                self.change(old, new)
                self.cli("check", error=error)

    def test_local_and_linked_equation_numbers(self):
        original = self.chapter.read_text(encoding="utf-8")
        self.chapter.write_text(original.replace(
            "## Sources", "See (123).\n\n$$\nx=2 \\qquad\\text{(122–123)}\n$$\n\n## Sources"),
            encoding="utf-8")
        self.change("Test.", "See (123).")
        self.cli("check", error="link or a statement")
        self.change("See (123).", "See [(122)–(123)](../routes/geometry/curves.md). "
                    "Ignore `Q9000 (999)` and $f(999)$ and (12).")
        self.cli("check")
        self.change("(123)", "(124)")
        self.cli("check", error="without display (124)")

    def test_equation_numbers_belong_to_displays(self):
        self.change("Test.", r"See (266).")
        text = self.case.read_text(encoding="utf-8")
        for example in (r"Example `\qquad\text{(266)}`.", r"Inline $f\qquad\text{(266)}$."):
            self.case.write_text(text + "\n" + example + "\n", encoding="utf-8")
            self.cli("check", error="link or a statement")
        display = r"""
$$
\begin{gathered}
0\le i\lt p,\quad \mathop{\mathrm{ord}}\nolimits_v f=1. \\
\text{(266)}
\end{gathered}
$$
"""
        self.case.write_text(text + display, encoding="utf-8")
        self.cli("check")
        self.change(r"\text{(266)}", r"\text{(267–266)}")
        self.cli("check", error="reversed equation number range")

    def test_github_rendering_hazards(self):
        original = self.case.read_text(encoding="utf-8")
        for expr, error in ((r"\operatorname{ord}_v f", "operatorname"),
                            (r"\mathop{\mathrm{ord}}\nolimits f\tag{1}", "equation tag"),
                            (r"\mathop{\mathrm{ord}}\nolimits f\tag*{1}", "equation tag"),
                            (r"\mathop{\mathrm{ord}}\nolimits f\operatorname*{lim}", "operatorname"),
                            (r"\mathop{\mathrm{ord}}\nolimitsf", "space after nolimits"),
                            (r"0\le i<p", "before a letter")):
            with self.subTest(expr=expr):
                self.case.write_text(original + f"\n$$\n{expr}\n$$\n", encoding="utf-8")
                self.cli("check", error=error)
        self.case.write_text(original + "\nInline $i<p$ and `\\tag{1}`.\n\n$$\ni < p\n$$\n",
                             encoding="utf-8")
        self.cli("check")

    def test_search_matches_authors_and_reverses_citations(self):
        text = self.chapter.read_text(encoding="utf-8").replace("A. Author", "S. Łojasiewicz")
        self.chapter.write_text(text + "\n### Old\n\nSee [Sample](#sample).\n", encoding="utf-8")
        self.change("#sample", "#old")
        linked = json.loads(self.cli("find", "--in", "sources", "lojasiewicz", "--json"))
        self.assertEqual(linked["id"], "Sample")
        self.assertEqual(linked["uses"], ["cases/Q0001.md", "routes/geometry/curves.md"])
        self.assertIn("Old", linked["aliases"])
        self.assertIn("Sample", self.cli("find", "--in", "sources", "--source", "Old"))
        result = self.cli("find", "--in", "chapters", "--source", "old", "--json")
        self.assertEqual(json.loads(result)["path"], "routes/geometry/curves.md")
        self.assertIn("guides/README.md", self.cli("find", "--in", "guides", "Start"))
        self.cli("find", "--in", "sources", "--aim", "proof", error="case filters")

    def test_reader_embeds_only_survey_text_and_keeps_script_boundaries(self):
        self.change("**Scope.**", "</script><script>test()</script> **Scope.**")
        for folder in (".git", ".venv", "node_modules", "build"):
            (self.root / folder).mkdir()
            (self.root / folder / "other.md").write_text("Unrelated notes", encoding="utf-8")
        self.cli("browse")
        page = self.root / "build/search.html"
        text = page.read_text(encoding="utf-8")
        self.assertNotIn("Unrelated notes", text)
        payload = text.split('type="application/json">')[1].split("</script>")[0]
        self.assertNotIn("<", payload)
        data = json.loads(payload)
        self.assertEqual({g["path"] for g in data["guides"]},
                         {"README.md", "guides/README.md", "routes/README.md"})
        self.assertIn("</script>", data["cases"][0]["markdown"])
        self.assertEqual(data["chapters"][0]["sources"], ["Sample"])
        self.assertEqual(data["sources"][0]["routes"], ["curves"])
        self.cli("browse")
        self.assertEqual(page.read_text(encoding="utf-8"), text)

    def test_reader_protects_unrelated_files_and_symlinks(self):
        page = self.root / "build/search.html"
        page.parent.mkdir()
        page.write_text("Retain this file.", encoding="utf-8")
        self.cli("browse", error="Refusing to replace")
        self.assertEqual(page.read_text(encoding="utf-8"), "Retain this file.")
        page.unlink()
        try:
            page.symlink_to(self.chapter)
        except OSError:
            self.skipTest("Symlinks unavailable")
        self.cli("browse", error="Refusing to replace")
        (self.root / "alias.md").symlink_to(self.chapter)
        self.cli("find", error="Markdown symlink")

    def test_generated_directories_cannot_redirect_writes(self):
        for folder, command in (("build", "browse"), ("sources", "build")):
            target = self.root / folder
            if target.exists():
                target.rename(self.root / "saved")
            try:
                target.symlink_to(self.root / "guides", target_is_directory=True)
            except OSError:
                self.skipTest("Directory symlinks unavailable")
            self.cli(command, error="symlink")
            self.assertFalse((self.root / "guides/search.html").exists())
            self.assertTrue((self.root / "guides/README.md").read_text().startswith("# Start"))
            target.unlink()

    def test_chapter_keys_do_not_depend_on_the_subject_folder(self):
        moved = self.root / "routes/finite-maps/curves.md"
        moved.parent.mkdir()
        moved.write_bytes(self.chapter.read_bytes())
        self.cli("check", error="Duplicate chapter key curves")
        self.chapter.unlink()
        self.cli("check", error="Wrong chapter path")
        self.menu.write_text(self.menu.read_text().replace("geometry/", "finite-maps/"))
        self.change("geometry/", "finite-maps/")
        self.cli("build")
        self.cli("check")
        for section, key in (("chapters", "curves"), ("cases", "Q0001"), ("sources", "Sample")):
            hit = self.cli("find", "--in", section, "--route", "curves", "--json")
            self.assertEqual(json.loads(hit)["id"], key)
        index = (self.root / "sources/README.md").read_text()
        self.assertIn("[Sample](../routes/finite-maps/curves.md#sample)", index)

    def test_index_distinguishes_guides_from_other_readmes(self):
        for name, prefix in (("guides/README.md", "../"), ("README.md", "")):
            with (self.root / name).open("a", encoding="utf-8") as page:
                page.write(f"\n[Study]({prefix}routes/geometry/curves.md#sample)\n")
        self.cli("build")
        index = (self.root / "sources/README.md").read_text()
        self.assertIn("[Reading guide](../guides/README.md)", index)
        self.assertIn("[Survey](../README.md)", index)

    def test_chapter_must_be_reachable_from_the_subject_guide(self):
        self.menu.write_text("# Methods\n\n[Claim](geometry/curves.md#sample)\n", encoding="utf-8")
        self.cli("check", error="Add chapters to routes/README.md")
        self.menu.unlink()
        self.cli("build", error="Missing routes/README.md")

    def test_example_links_in_inline_code_do_not_count(self):
        self.change("**Scope.**", "Example `[Future](not-yet.md)`.\n\n**Scope.**")
        self.cli("check")
        self.change("`[Future](not-yet.md)`", "[Broken](not-yet.md)")
        self.cli("check", error="links to missing")

    def test_subject_totals_count_overlapping_cases_once(self):
        self.menu.write_text(
            "# Methods\n\n## Curves\n\n* [Fibers](geometry/curves.md)\n* [Degree](geometry/degree.md)\n"
            "\n## Other\n\n* [Maps](other/maps.md)\n", encoding="utf-8")
        (self.root / "routes/other").mkdir()
        for folder, key in (("geometry", "degree"), ("other", "maps")):
            (self.root / "routes" / folder / (key + ".md")).write_text(
                f"# {key}\n\n[See](#{key}ref)\n\n## Sources\n\n### {key}Ref\n\n"
                f"A. Author. [Paper](https://example.org/{key}).\n", encoding="utf-8")
        self.change("curves |", "curves degree maps |")
        self.cli("build")
        index = (self.root / "cases/README.md").read_text(encoding="utf-8")
        self.assertIn("#curves) | 2 | 2 | 1 | 1 | 1 | 1 | 0 |", index)
        self.assertIn("#other) | 1 | 1 | 0 | 1 | 1 | 1 | 0 |", index)
        self.assertIn("**All subjects** | 3 | 3 | 1 | 1 | 1 | 1 | 0 |", index)
        self.assertIn("tag 3 chapters and cite 1 source", index)
        original = self.menu.read_text(encoding="utf-8")
        for heading, error in (("", "Multiple folders for Curves"),
                               ("## Degree\n", "Multiple subjects for folder geometry")):
            if heading:
                edited = original.replace("* [Degree]", heading + "* [Degree]")
            else:
                edited = original.replace("## Other", "")
            self.menu.write_text(edited, encoding="utf-8")
            self.cli("build", error=error)
        self.menu.write_text(original, encoding="utf-8")
        with self.menu.open("a", encoding="utf-8") as menu:
            menu.write("* [Duplicate](geometry/curves.md)\n")
        self.cli("build", error="Repeated chapter curves")

    def test_stale_and_missing_entries(self):
        self.cli("check", "--through", "2", error="Q0002")
        self.change("Étale curves", "Affine curves")
        self.cli("check", error="Rebuild cases/README.md")
        self.cli("build")
        self.cli("check")
        self.change("curves |", "curve |")
        self.cli("check", error="Check [")
        self.case.rename(self.case.with_name("Q0003.md"))
        self.cli("check", error="Check title")

    def test_index_rebases_local_links_in_citations(self):
        original = self.chapter.read_text(encoding="utf-8")
        self.chapter.write_text(original.rstrip() + " [Guide](../../guides/README.md#start) "
                                "[Argument](#fibers).\n", encoding="utf-8")
        self.cli("build")
        self.cli("check")
        index = (self.root / "sources/README.md").read_text(encoding="utf-8")
        citation = json.loads(self.cli("find", "--json"))["citations"][0]
        for text, prefix in ((index, "../"), (citation, "")):
            self.assertIn(f"[Guide]({prefix}guides/README.md#start)", text)
            self.assertIn(f"[Argument]({prefix}routes/geometry/curves.md#fibers)", text)
            self.assertIn("[Paper](https://example.org/article)", text)

    def test_broken_links_cannot_overwrite_the_indexes(self):
        index = self.root / "cases/README.md"
        expected = index.read_bytes()
        self.change("#sample", "#absent")
        self.cli("build", error="anchor")
        self.change("../routes/geometry/curves.md#absent", "../../outside.md")
        self.cli("build", error="links outside")
        self.assertEqual(index.read_bytes(), expected)

    def test_merged_keys_preserve_old_links_and_return_one_edition(self):
        text = self.chapter.read_text(encoding="utf-8")
        self.chapter.write_text(text + "\n### Old\n\nSee [Sample](#sample).\n", encoding="utf-8")
        self.change("#sample", "#old")
        self.cli("build")
        self.cli("check")
        index = (self.root / "sources/README.md").read_text(encoding="utf-8")
        self.assertIn("### Old\n\nSee [Sample](#sample).", index)
        old = self.cli("find", "--json", "--source", "Old")
        self.assertEqual(old, self.cli("find", "--json", "--source", "sAmPle"))
        self.assertEqual(json.loads(old)["sources"], ["Sample"])
        self.change("#old)", "#old) [Again](../routes/geometry/curves.md#sample)")
        self.assertEqual(len(json.loads(self.cli("find", "--json"))["citations"]), 1)
        self.chapter.write_text(text + "\n### Old\n\nSee [Old](#old).\n", encoding="utf-8")
        self.cli("build", error="Invalid source alias Old")

    def test_identical_editions_but_distinct_reports_on_one_landing_page(self):
        original = self.chapter.read_text(encoding="utf-8").replace("[Study]", "[Other](#other) [Study]")
        other = "\n### Other\n\n[Paper](https://example.org/article#page=3). Theorem 2.\n"
        self.chapter.write_text(original + other, encoding="utf-8")
        self.cli("build", error="Duplicate source edition")
        self.chapter.write_text(original + other.replace("Paper", "New report"), encoding="utf-8")
        self.cli("build")
        self.cli("check")

    def test_saved_html_preserves_expression_content_and_fragments(self):
        checker = Path(__file__).with_name("check_rendered.py")
        copy = self.root / "tools" / checker.name
        copy.write_bytes(checker.read_bytes())
        snapshot = self.root / "html"
        snapshot.mkdir()
        source = self.root / "test.md"
        source.write_text("# Test\n\n[Link](#test) $x<y$ and `$code$`.\n\n$$\nx^2\n$$\n",
                          encoding="utf-8")
        rendered = ('<article><a id="user-content-test"></a><a href="#test">Link</a>'
                    '<math-renderer>$x&amp;lt;y$</math-renderer> and <code>$code$</code>'
                    '<math-renderer>$$\nx^2\n$$</math-renderer></article>')
        for old, new, expected in (("x", "x", "0 discrepancies"),
                                   ("x^2", "x^3", "unexpected"),
                                   ('href="#test"', 'href="#lost"', "unresolved anchor"),
                                   ("<math-renderer>$x&amp;lt;y$</math-renderer>", "", "found 1")):
            (snapshot / "test.html").write_text(rendered.replace(old, new), encoding="utf-8")
            result = subprocess.run([sys.executable, "-I", str(copy), str(snapshot), "test.md"],
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, 0 if old == new else 1, result.stderr)
            self.assertIn(expected, result.stdout)

    def test_saved_browser_mathml_catches_lost_conditions_and_broken_rows(self):
        checker = Path(__file__).with_name("check_rendered.py")
        copy = self.root / "tools" / checker.name
        copy.write_bytes(checker.read_bytes())
        snapshot = self.root / "browser"
        snapshot.mkdir()
        (self.root / "test.md").write_text(
            "# Test\n\n$x<y$\n\n$$\n0\\le i<p\n$$\n", encoding="utf-8")
        html = ('<article><math-renderer><math data-latex="x&lt;y"><mi data-latex="x">x</mi>'
                '</math></math-renderer><math-renderer><math display="block" '
                'data-latex="0\\le i&lt;p"><mi>i</mi></math></math-renderer></article>')
        for old, new, expected in (("x", "x", "0 discrepancies"),
                                   ("i&lt;p", "i", "unexpected"),
                                   ("<mi>i</mi>", "<mlabeledtr></mlabeledtr>", "mlabeledtr"),
                                   ("<mi>i</mi>", "<merror></merror>", "merror"),
                                   ("<mi>i</mi>", '<div class="flash flash-error"></div>',
                                    "failed to render"),
                                   ('data-latex="x&lt;y"', "", "needs one MathML input")):
            with self.subTest(expected=expected):
                (snapshot / "test.html").write_text(html.replace(old, new), encoding="utf-8")
                result = subprocess.run([sys.executable, "-I", str(copy), "--browser",
                                         str(snapshot), "test.md"], text=True, capture_output=True)
                self.assertEqual(result.returncode, 0 if old == new else 1, result.stderr)
                self.assertIn(expected, result.stdout)

    def test_incomplete_formulas_and_notes(self):
        for bad, error in ((r"$x\,dy$", "Markdown escape"),
                           (r"$[x](P+Q)$", "Markdown link"),
                           ("degree-$n$", "hyphen"),
                           ("[a map $P$](Q0001.md)", "math in link text"),
                           ("\n\n$$\n" + r"\begin{cases} a\\b \end{cases}" + "\n$$\n\n", "TeX row"),
                           ("$x", "unpaired"), ("$x^{2$", "unbalanced"),
                           ("`x", "code delimiters"), ("$$x$$", "display delimiters"),
                           (r"$\begin{aligned}x\end{cases}$", "mismatched"),
                           ("$d$th", "between inline math"),
                           ("$d $", "padded"),
                           ("\n$$\nd\n$$", "before the display"),
                           (r"$\begin{aligned}x\tag{1}\end{aligned}$", "equation tag"),
                           ("\x07", "control character"), ("<!-- check: verify -->", "editorial note")):
            with self.subTest(bad=bad):
                original = self.case.read_bytes()
                try:
                    self.change("$x^{2}$", bad)
                    self.cli("check", error=error)
                finally:
                    self.case.write_bytes(original)


if __name__ == "__main__":
    unittest.main()
