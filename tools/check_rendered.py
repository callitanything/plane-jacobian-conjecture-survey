"""Check GitHub Contents API HTML or browser-rendered MathML against local Markdown."""

import argparse
import html
import re
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


def formulas(text):
    """Use the delimiter and code-block conventions in CONTRIBUTING.md."""
    for match in re.finditer(
        r"^```[^\n]*\n.*?^```\s*$|^\$\$\n.*?\n\$\$$|`[^`\n]*`|\$[^$\n]+\$",
        text, flags=re.M | re.S,
    ):
        if match[0].startswith("$"):
            yield match[0]


class Rendered(HTMLParser):
    """Read only math and internal links. No scripts or external assets are loaded."""

    def __init__(self, browser=False):
        super().__init__()
        self.browser = browser
        self.issues = []
        self.expressions = []
        self.anchors = set()
        self.links = []
        self.current = None
        self.article = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "article":
            self.article = True
        if tag == "math-renderer":
            self.current = []
        if self.browser:
            # The initial HTML still contains TeX. After rendering, inspect the
            # outer math element, not the many data-latex attributes below it.
            if self.current is not None:
                if tag == "math":
                    latex = attrs.get("data-latex")
                    if latex is not None:
                        if attrs.get("display") == "block":
                            self.current.append(f"$$\n{latex}\n$$")
                        else:
                            self.current.append("$" + latex + "$")
                if tag in {"mlabeledtr", "merror"}:
                    self.issues.append(f"formula {len(self.expressions) + 1} contains {tag}")
                if "flash-error" in attrs.get("class", "").split():
                    self.issues.append(f"formula {len(self.expressions) + 1} failed to render")
            return
        if "id" in attrs:
            self.anchors.add(attrs["id"].removeprefix("user-content-"))
        if tag == "a" and "href" in attrs:
            link = urlsplit(attrs["href"])
            if not link.scheme and not link.netloc and "anchor" not in attrs.get("class", "").split():
                self.links.append(link)

    def handle_data(self, data):
        if self.current is not None and not self.browser:
            self.current.append(data)

    def handle_endtag(self, tag):
        if tag == "math-renderer" and self.current is not None:
            if self.browser:
                if len(self.current) != 1:
                    self.issues.append(f"formula {len(self.expressions) + 1} needs one MathML input")
                self.expressions.append("".join(self.current))
            else:
                # Inline inequalities can contain a second level of HTML escaping.
                self.expressions.append(html.unescape("".join(self.current)))
            self.current = None


def differences(source, rendered):
    intended = list(formulas(source))
    actual = rendered.expressions
    if not rendered.article:
        yield "missing GitHub article"
    yield from rendered.issues
    if intended != actual:
        yield f"expected {len(intended)} expressions and found {len(actual)}"
        for kind, counts in (("missing", Counter(intended) - Counter(actual)),
                             ("unexpected", Counter(actual) - Counter(intended))):
            for expression, count in counts.most_common(3):
                yield f"{kind} {count} × {expression[:100]!r}"


def check(root, directory, paths, *, browser=False):
    pages = {}
    totals = Counter()
    for path in paths:
        relative = path.relative_to(root)
        snapshot = (directory / relative).with_suffix(".html")
        if not snapshot.is_file():
            raise FileNotFoundError(f"No saved HTML for {relative}")
        page = Rendered(browser)
        page.feed(snapshot.read_text(encoding="utf-8"))
        page.close()
        pages[path] = page
        totals.update("display" if t.startswith("$$") else "inline" for t in page.expressions)
        for message in differences(path.read_text(encoding="utf-8"), page):
            print(f"{relative} · {message}")
            totals["errors"] += 1

    for path, page in pages.items():
        for link in page.links:
            dest = (path.parent / unquote(link.path)).resolve() if link.path else path
            if not dest.is_relative_to(root) or not dest.is_file():
                print(f"{path.relative_to(root)} · unresolved link {link.geturl()}")
                totals["errors"] += 1
            elif link.fragment and dest in pages:
                totals["anchors"] += 1
                if unquote(link.fragment) not in pages[dest].anchors:
                    print(f"{path.relative_to(root)} · unresolved anchor {link.geturl()}")
                    totals["errors"] += 1
    detail = "browser MathML" if browser else f"{totals['anchors']} anchor links"
    print(f"{len(pages)} pages, {totals['inline']} inline, {totals['display']} display, "
          f"{detail}, {totals['errors']} discrepancies")
    return int(bool(totals["errors"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--browser", action="store_true",
                        help="check rendered MathML in saved article elements (math only)")
    parser.add_argument("html", type=Path, help="mirror of the survey with .html in place of .md")
    parser.add_argument("files", nargs="*", type=Path, help="Markdown files relative to survey root")
    args = parser.parse_args()
    if args.files:
        paths = [(ROOT / p).resolve() for p in args.files]
    else:
        paths = sorted(p for p in ROOT.rglob("*.md") if not p.is_symlink() and not any(
            part.startswith(".") or part in {"node_modules", "build"} for part in p.relative_to(ROOT).parts))
    if not paths or any(p.suffix != ".md" or not p.is_relative_to(ROOT) for p in paths):
        parser.error("Expected Markdown files within the survey")
    return check(ROOT, args.html, paths, browser=args.browser)


if __name__ == "__main__":
    raise SystemExit(main())
