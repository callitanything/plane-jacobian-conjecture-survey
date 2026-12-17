"""Build and query the two survey indexes from the English Markdown files."""

import argparse
import html
import json
import os
import posixpath
import re
import sys
import unicodedata
from pathlib import Path
from typing import NamedTuple
from urllib.parse import quote, unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
CASE_INDEX = "cases/README.md"
SOURCE_INDEX = "sources/README.md"
GUIDE = "guides/README.md"
GENERATED = {CASE_INDEX, SOURCE_INDEX}
AIMS = {"proof", "construction", "existence"}
KINDS = {"reduction", "criterion", "bound", "obstruction", "example", "identity", "comparison"}
META = re.compile(r"^<!-- index: ([a-z ]+) \| ([a-z ]+) \| ([a-z ]+) -->$", re.M)
LINK = re.compile(r"\[([^\]\n]+)\]\(([^()\s]+)\)")
SOURCE = re.compile(r"^### ([A-Za-z][A-Za-z0-9]+)\n\n([^\n]+)$", re.M)
HEAD = re.compile(r"^#{1,6} (.+)$", re.M)
CASE = re.compile(r"^# (Q\d{4}) · ([^\n|]+)$", re.M)
SOURCE_HEADING = "\n## Sources\n"
SUBJECTS = "routes/README.md"
DISPLAY = re.compile(r"^\$\$\n(.*?)\n\$\$$", re.M | re.S)
# The label is either beside the formula or on the last row of a gathered display.
EQUATION_NUMBER = re.compile(
    r"(?:\\qquad|\\\\\n)\s*\\text\{\((\d{1,4})(?:[–-](\d{1,4}))?\)\}"
    r"(?:\s*\\end\{gathered\})?\s*\Z"
)


class Chapter(NamedTuple):
    title: str
    path: str


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(path):
    return path.read_text(encoding="utf-8")


def plain(text):
    folded = html.unescape(text).casefold().translate(
        str.maketrans({"ł": "l", "ø": "o", "æ": "ae", "œ": "oe", "đ": "d"}))
    return "".join(c for c in unicodedata.normalize("NFKD", folded)
                   if not unicodedata.combining(c))


def slug(heading):
    # All internal anchors used by this collection have simple, unique names.
    return re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-")


def prose(text):
    return re.sub(r"^```[^\n]*\n.*?^```\s*$", "", text, flags=re.S | re.M)


def local_target(name, url):
    require(not url.scheme and not url.netloc and not unquote(url.path).startswith("/"),
            f"{name} has a nonportable link {url.geturl()}")
    target = ROOT / Path(name).parent / unquote(url.path) if url.path else ROOT / name
    resolved = target.resolve()
    require(resolved.is_relative_to(ROOT), f"{name} links outside the survey via {url.geturl()}")
    return resolved.relative_to(ROOT).as_posix()


def links(name, text):
    # Inline examples in the maintenance guide show links for future chapters.
    content = re.sub(r"`[^`\n]*`", "", prose(text))
    for _, link in LINK.findall(content):
        url = urlsplit(link)
        if url.scheme not in {"https", "http"}:
            yield local_target(name, url), unquote(url.fragment)


def relative_link(page, target):
    """Paths in search records are relative to the root. Each index is one level down."""
    return posixpath.relpath(target, posixpath.dirname(page))


def citation_text(name, detail, destination="README.md"):
    """Rebase local citations for the JSON records or the generated source index."""
    def rebase(match):
        url = urlsplit(match[2])
        if url.scheme in {"https", "http"}:
            return match[0]
        target = quote(relative_link(destination, local_target(name, url)))
        return f"[{match[1]}]({url._replace(path=target).geturl()})"

    return LINK.sub(rebase, detail)


def validate_text(name, text):
    require(not re.search(r"[\x00-\x08\x0b-\x1f\x7f]", text), f"{name} contains a control character")
    display = False
    code = False
    math = []
    lines = text.splitlines()
    for number, line in enumerate(lines, 1):
        here = f"{name} line {number}"
        if line.startswith("```"):
            code = not code
            continue
        if code:
            continue
        require(line.count("`") % 2 == 0, f"{here} has unmatched code delimiters")
        require("<!-- check:" not in line, f"{here} contains an editorial note")
        if line == "$$":
            if display:
                require(number == len(lines) or not lines[number].strip(),
                        f"{here} needs a blank line after the display")
                require(math, f"{here} has an empty display")
                validate_math(here, "\n".join(math), display=True)
                math = []
            else:
                require(number == 1 or not lines[number - 2].strip(),
                        f"{here} needs a blank line before the display")
            display = not display
            continue
        clean = re.sub(r"`[^`]*`", "", line)
        require(all("$" not in label for label, _ in LINK.findall(clean)),
                f"{here} has math in link text")
        require("$$" not in clean, f"{here} needs display delimiters on their own lines")
        if display:
            require("$" not in clean, f"{here} has a nested formula")
            require(clean.strip(), f"{here} has a blank line inside a display")
            math.append(clean)
        else:
            parts = re.split(r"(?<!\\)\$", clean)
            require(len(parts) % 2, f"{here} has unpaired inline math")
            for i in range(1, len(parts), 2):
                formula = parts[i]
                require(formula and formula == formula.strip(), f"{here} has padded inline math")
                require(not parts[i + 1][:1].isalnum() and not parts[i - 1][-1:].isalnum(),
                        f"{here} needs space between inline math and a word")
                require(not re.search(r"[A-Za-z]-$", parts[i - 1]),
                        f"{here} has a word joined to math by a hyphen")
                validate_math(here, formula)
    require(not code and not display, f"{name} has an unclosed block")


def validate_math(here, formula, *, display=False):
    # Check common transcription errors, without pretending to parse TeX.
    # GitHub may parse punctuation as Markdown before passing the text to MathJax.
    require(not re.search(r"\\[,{}!|#]", formula), f"{here} uses a Markdown escape in math")
    require("](" not in formula, f"{here} looks like a Markdown link inside math")
    require(not re.search(r"\\\\[^\n]", formula), f"{here} needs a line break after a TeX row")

    # These forms can survive Markdown conversion but fail in GitHub's browser renderer.
    require(not re.search(r"\\operatorname\b", formula),
            f"{here} uses operatorname, which GitHub rejects")
    require(not re.search(r"\\tag\b", formula),
            f"{here} needs a text label instead of an equation tag")
    require(not re.search(r"\\nolimits[A-Za-z]", formula),
            f"{here} needs a space after nolimits before a letter")
    if display:
        require(not re.search(r"<[A-Za-z]", formula),
                f"{here} needs a space or \\lt before a letter in a display")

    depth = 0
    for c in re.sub(r"\\[{}]", "", formula):
        depth += (c == "{") - (c == "}")
        require(depth >= 0, f"{here} has an extra closing brace")
    require(depth == 0, f"{here} has unbalanced braces")
    stack = []
    for command, env in re.findall(r"\\(begin|end){(\w+\*?)}", formula):
        if command == "begin":
            stack.append(env)
        else:
            require(stack and stack.pop() == env, f"{here} has mismatched {env}")
    require(not stack, f"{here} has an unclosed TeX environment")


def route_data(texts):
    chapters = {}
    sources = {}
    editions = {}
    aliases = {}
    for name, text in texts.items():
        if not name.startswith("routes/") or name == SUBJECTS:
            continue
        route = Path(name).stem
        require(re.fullmatch(r"routes/[a-z]+(?:-[a-z]+)*/[a-z]+\.md", name),
                f"Expected routes/<subject>/<chapter>.md, got {name}")
        require(route not in chapters, f"Duplicate chapter key {route}")
        require(text.startswith("# ") and text.count(SOURCE_HEADING) == 1,
                f"{name} needs one title and one Sources section")
        chapters[route] = Chapter(text.splitlines()[0][2:], name)
        _, references = text.split(SOURCE_HEADING)
        entries = SOURCE.findall(references)
        require(entries and len(entries) == references.count("\n### "),
                f"Malformed source entry in {name}")
        for key, detail in entries:
            identifier = key.lower()
            require(identifier not in sources and identifier not in aliases, f"Duplicate source key {key}")
            redirect = re.fullmatch(r"See \[([A-Za-z0-9]+)\]\(([^()\s]+)\)\.", detail)
            if redirect:
                aliases[identifier] = (key, name, redirect[1], redirect[2])
                continue
            link = LINK.search(detail)
            require(link and link[2].startswith("https://"), f"Need a title link for {key}")
            # Two reports can share a landing page. Require both URL and title to match.
            edition = (unquote(link[2].split("#")[0]), plain(link[1]))
            previous = editions.setdefault(edition, key)
            require(previous == key, f"Duplicate source edition {previous} and {key}")
            sources[identifier] = dict(key=key, location=f"{name}#{identifier}",
                                       title=link[1], url=link[2],
                                       detail=citation_text(name, detail), uses=[], aliases={})
    for identifier, (key, name, label, target) in aliases.items():
        item = sources.get(label.lower())
        url = urlsplit(target)
        location = f"{local_target(name, url)}#{url.fragment}"
        require(item and label == item["key"] and location == item["location"],
                f"Invalid source alias {key} in {name}")
        item["aliases"][key] = f"{name}#{identifier}"
    require(SUBJECTS in texts, f"Missing {SUBJECTS}")
    return chapters, sources


def case_data(texts, chapters, through):
    cases = {}
    for name, text in texts.items():
        if not name.startswith("cases/") or name == "cases/README.md":
            continue
        head = CASE.match(text)
        require(head and name == f"cases/{head[1]}.md", f"Check title and filename in {name}")
        labels = META.findall(text)
        require(len(labels) == 1, f"Check index comment in {name}")
        routes, aims, kinds = (field.split() for field in labels[0])
        for tags, allowed in ((routes, chapters), (aims, AIMS), (kinds, KINDS)):
            require(1 <= len(tags) <= 3 and len(tags) == len(set(tags)) and set(tags) <= set(allowed),
                    f"Check {tags} in {name}")
        navigation = {CASE_INDEX, GUIDE, chapters[routes[0]].path}
        require(any(navigation <= {path for path, _ in links(name, line)}
                    for line in text.splitlines()[:8] if "](" in line),
                f"{name} needs navigation to the catalogue, guide and main chapter")
        cases[head[1]] = dict(id=head[1], title=head[2], path=name, routes=routes,
                              aims=aims, kinds=kinds, sources=[])
    last = through if through is not None else int(max(cases, default="Q0000")[1:])
    require(0 <= last <= 9999, "Expected a four-digit case number")
    expected = {f"Q{i:04}" for i in range(1, last + 1)}
    require(set(cases) == expected, f"Check case coverage {sorted(expected ^ set(cases))}")
    return cases


def collect(texts, through=None):
    chapters, sources = route_data(texts)
    groups = subject_groups(texts[SUBJECTS], chapters)
    cases = case_data(texts, chapters, through)
    locations = {location: item for item in sources.values()
                 for location in [item["location"], *item["aliases"].values()]}
    for name, text in texts.items():
        for target, key in links(name, text):
            item = locations.get(f"{target}#{key}")
            if item:
                if name not in item["uses"]:
                    item["uses"].append(name)
                case = cases.get(Path(name).stem)
                if case and item["key"] not in case["sources"]:
                    case["sources"].append(item["key"])
    for item in sources.values():
        require(item["uses"], f"Uncited source {item['key']}")
    return chapters, sources, cases, groups


def label(case):
    return f"[{case['id']}]({relative_link(CASE_INDEX, case['path'])})"


def subject_groups(menu, chapters):
    """Keep the subject guide and the physical folders in one-to-one correspondence."""
    groups = {}
    folders = {}
    subjects = {}
    seen = set()
    subject = None
    for line in prose(menu).splitlines():
        if line.startswith("## "):
            subject = line[3:]
        match = re.match(r"^\* \[[^\]]+\]\(([^()\s]+\.md)\)", line)
        if not match:
            continue
        path = Path(match[1])
        route, folder = path.stem, path.parent.name
        require(subject, f"List {route} under a subject in {SUBJECTS}")
        require(route in chapters, f"Unknown chapter {route} in {SUBJECTS}")
        require(route not in seen, f"Repeated chapter {route} in {SUBJECTS}")
        require(chapters[route].path == f"routes/{match[1]}",
                f"Wrong chapter path in {SUBJECTS} for {route}")
        require(folders.setdefault(subject, folder) == folder,
                f"Multiple folders for {subject} in {SUBJECTS}")
        require(subjects.setdefault(folder, subject) == subject,
                f"Multiple subjects for folder {folder} in {SUBJECTS}")
        groups.setdefault(subject, []).append(route)
        seen.add(route)
    require(seen == set(chapters), f"Add chapters to {SUBJECTS} {sorted(set(chapters) - seen)}")
    return groups


def coverage(groups, sources, cases):
    """Count each case at most once per subject, including multi-topic cases."""
    out = [
        "## Coverage", "",
        "A source belongs to the subject of its home chapter. Primary counts use the first "
        "topic of each case. All other case counts include any of its topics, once per subject. "
        "The same case can pursue several aims. The last row counts distinct entries.", "",
        "| Subject | Chapters | Sources | Primary cases | All cases | Proof | Construction | Existence |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    def add_row(label, topics):
        selected = [c for c in cases.values() if topics.intersection(c["routes"])]
        entries = sum(Path(s["location"].split("#")[0]).stem in topics for s in sources.values())
        primary = sum(c["routes"][0] in topics for c in selected)
        counts = [len(topics), entries, primary, len(selected)]
        counts.extend(sum(aim in c["aims"] for c in selected)
                      for aim in ("proof", "construction", "existence"))
        out.append(f"| {label} | " + " | ".join(map(str, counts)) + " |")

    for name, routes in groups.items():
        add_row(f"[{name}]({relative_link(CASE_INDEX, SUBJECTS)}#{slug(name)})", set(routes))
    add_row("**All subjects**", {r for routes in groups.values() for r in routes})
    tagged = {r for c in cases.values() for r in c["routes"]}
    cited = {k for c in cases.values() for k in c["sources"]}
    out += ["", f"Cases tag {len(tagged)} chapters and cite {len(cited)} source entries directly. "
            "A chapter can cover work beyond the case collection. A citation may explain a failed test.", ""]
    return out


def catalogue(chapters, cases, groups, sources):
    out = [
        "# Case studies", "",
        "[Survey](../README.md) · [Chapters](../routes/README.md) · "
        "[Evidence and notation](../guides/README.md) · [Source index](../sources/README.md)", "",
        f"Each of the {len(cases)} case studies has a stable identifier. "
        "A case may contain several results with different hypotheses. "
        "The main topic is its first listed chapter. Counts measure coverage.", "",
        "[When two cases overlap](../guides/README.md#when-two-cases-overlap) · "
        "[Coverage](#coverage) · [By topic](#by-topic) · [By purpose](#by-purpose) · [In order](#in-order)", "",
        *coverage(groups, sources, cases),
        "## By topic", "",
    ]
    for key, chapter in sorted(chapters.items()):
        refs = [label(row) for row in cases.values() if key in row["routes"]]
        line = f"* [{chapter.title}]({relative_link(CASE_INDEX, chapter.path)})"
        out.append(line + (" — " + ", ".join(refs) if refs else " — No case study yet."))
    out += ["", "## By purpose", ""]
    for aim, title in (("proof", "Constraining a hypothetical counterexample"),
                       ("construction", "Construction, reconstruction and comparison examples"),
                       ("existence", "Existence without explicit coefficients")):
        refs = [label(row) for row in cases.values() if aim in row["aims"]]
        out += [f"### {title}", "", ", ".join(refs) or "No entries.", ""]
    out += ["## In order", ""]
    for i, row in enumerate(cases.values()):
        if i % 25 == 0:
            if i:
                out.append("")
            out += [f"### From {row['id']}", "", "| Case | Title | Main topic | Result types |",
                    "| --- | --- | --- | --- |"]
        chapter = chapters[row["routes"][0]]
        out.append(f"| {label(row)} | [{row['title']}]({relative_link(CASE_INDEX, row['path'])}) | "
                   f"[{chapter.title}]({relative_link(CASE_INDEX, chapter.path)}) | "
                   f"{', '.join(row['kinds'])} |")
    return "\n".join(out).rstrip() + "\n"


def reference_list(sources):
    out = [
        "# Source index", "",
        "[Survey](../README.md) · [Chapters](../routes/README.md) · [Case studies](../cases/README.md)", "",
        f"The index has {len(sources)} entries. It counts separately cited editions, "
        "preprints and research documents alongside published papers. "
        "Follow a key to the edition, evidence level and passages in its "
        "home chapter. The links under each entry show direct references throughout the survey. "
        "They help trace a correction. A link can mark a comparison or a limitation.", "",
    ]
    first = {}
    for key in sorted(sources):
        first.setdefault(key[0].upper(), key)
    out += ["Jump by source key · " + " · ".join(f"[{letter}](#{key})"
                                                 for letter, key in first.items()), "",
            "Use your browser's Find command for an author, title, DOI or preprint number. "
            "The local search tools also match across accents.", ""]
    labels = {"README.md": "Survey", SUBJECTS: "Chapters", GUIDE: "Reading guide"}
    for key in sorted(sources):
        r = sources[key]
        refs = ", ".join(f"[{labels.get(path, Path(path).stem)}]({relative_link(SOURCE_INDEX, path)})"
                         for path in r["uses"])
        entry = relative_link(SOURCE_INDEX, r["location"])
        detail = citation_text("README.md", r["detail"], SOURCE_INDEX)
        out += [f"### {r['key']}", "", f"[{r['key']}]({entry}) · {detail}",
                "", f"Direct references · {refs}", ""]
        for alias in sorted(r["aliases"]):
            out += [f"### {alias}", "", f"See [{r['key']}](#{key}).", ""]
    return "\n".join(out)


def check_references(texts):
    """Case numbers and three- or four-digit display numbers in the mathematical text."""
    bodies = {name: prose(text.partition(SOURCE_HEADING)[0])
              for name, text in texts.items()
              if name.startswith(("routes/", "cases/", "guides/")) and name not in GENERATED}
    tags = {}
    for name, body in bodies.items():
        tags[name] = set()
        for formula in DISPLAY.findall(body):
            label = EQUATION_NUMBER.search(formula)
            if label:
                first, last = label.groups()
                start, end = int(first), int(last or first)
                require(start <= end, f"{name} has a reversed equation number range")
                tags[name].update(range(start, end + 1))

    equation = re.compile(r"\((\d{3,4})\)")
    for name, body in bodies.items():
        display = False
        for number, line in enumerate(body.splitlines(), 1):
            if line == "$$":
                display = not display
                continue
            if display:
                continue
            here = f"{name} line {number}"
            line = re.sub(r"`[^`]*`|\$[^$]*\$", " ", line)
            text = LINK.sub(" ", line)
            require(not re.search(r"\bL\d{2,4}\b", text), f"{here} has a private review label")
            if line.startswith("#"):
                continue
            require(not re.search(r"\bQ\d{4}\b", text), f"{here} needs a link to the case")
            for ref in equation.findall(text):
                require(int(ref) in tags[name], f"{here} needs a link or a statement for ({ref})")
            for label, target in LINK.findall(line):
                url = urlsplit(target)
                if url.scheme:
                    continue
                case = re.fullmatch(r"Q\d{4}", label)
                if case:
                    require(local_target(name, url) == f"cases/{label}.md",
                            f"{here} points to the wrong case for {label}")
                if re.fullmatch(r"\(\d{3,4}\)(?:[–-]\(\d{3,4}\))?", label):
                    dest = local_target(name, url)
                    for ref in equation.findall(label):
                        require(int(ref) in tags.get(dest, ()),
                                f"{here} links to {dest} without display ({ref})")


def check_links(texts):
    anchors = {name: [slug(h) for h in HEAD.findall(prose(text))] for name, text in texts.items()}
    for name, text in texts.items():
        validate_text(name, text)
        for target, key in links(name, text):
            require(target in texts or (not target.endswith(".md") and (ROOT / target).is_file()),
                    f"{name} links to missing {target}")
            if key:
                require(anchors.get(target, []).count(key) == 1,
                        f"{name} has a missing or ambiguous anchor {target}#{key}")
    check_references(texts)


def records(section, chapters, sources, cases, texts):
    """Search and the offline reader use the same keys and resolved citations."""
    if section == "sources":
        for key in sorted(sources):
            item = sources[key]
            route = Path(item["location"].split("#")[0]).stem
            yield dict(item, id=item["key"], path=item["location"], routes=[route])
    elif section == "cases":
        for row in cases.values():
            yield dict(row, markdown=texts[row["path"]])
    else:
        uses = {}
        for item in sources.values():
            for path in item["uses"]:
                uses.setdefault(path, []).append(item["key"])
        for name, text in texts.items():
            stem = Path(name).stem
            route = name.startswith("routes/") and stem in chapters
            if name.startswith("cases/") or route != (section == "chapters"):
                continue
            yield dict(id=stem if route else name, path=name, title=text.splitlines()[0][2:],
                       routes=[stem] if route else [], markdown=text, sources=uses.get(name, []))


def search(args, rows, sources):
    terms = [plain(word) for word in args.terms]
    matched_id = False
    for row in rows:
        if args.id and args.id.casefold() != row["id"].casefold():
            continue
        matched_id = True
        if any(value and value not in row[field] for field, value in (
                ("routes", args.route), ("aims", args.aim), ("kinds", args.kind))):
            continue
        if args.source and args.source not in row.get("sources", [row["id"]]):
            continue
        if terms:
            haystack = plain(" ".join([row["id"], row["path"], *row.get("aliases", {}),
                                       row.get("markdown") or row["detail"]]))
            if not all(word in haystack for word in terms):
                continue
        if args.json:
            if "sources" in row:
                row["citations"] = [sources[key.lower()]["detail"] for key in row["sources"]]
            print(json.dumps(row, ensure_ascii=False))
        else:
            title = html.unescape(row["title"])
            print(f"{row['id']}  {title}  ({row['path']})")
    require(not args.id or matched_id, f"Unknown ID in {args.section}")


SECTIONS = ("cases", "chapters", "sources", "guides")


def browse(chapters, sources, cases, texts, groups):
    """Generate a local index with no runtime dependencies or service requests."""
    data = {name: list(records(name, chapters, sources, cases, texts)) for name in SECTIONS}
    data["subjects"] = groups
    for source in data["sources"]:
        source["title"] = html.unescape(source["title"])
        source["detail"] = html.unescape(source["detail"])
    # HTML parses the end of a script element even inside a JSON string.
    encoded = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    template = read(ROOT / "tools/search.html")
    marker = "<!-- SURVEY_DATA -->"
    require(template.count(marker) == 1, "Invalid search template")
    page = ROOT / "build/search.html"
    require(not page.parent.is_symlink(), "Refusing to write through a build symlink")
    page.parent.mkdir(exist_ok=True)
    require(not page.is_symlink() and (not page.exists() or
            read(page).startswith("<!doctype html>\n<!-- Generated by tools/catalogue.py -->")),
            "Refusing to replace an unrelated search.html")
    page.write_text(template.replace(marker, encoded), encoding="utf-8")
    print("Open build/search.html in a browser. Search runs locally.")


def survey_files():
    """Exclude dependencies and local settings from the search page."""
    for folder, names, files in os.walk(ROOT):
        names[:] = [d for d in names if not d.startswith(".") and d not in {"node_modules", "build"}]
        for filename in files:
            if filename.startswith(".") or not filename.endswith(".md"):
                continue
            path = Path(folder) / filename
            require(not path.is_symlink(), f"Unexpected Markdown symlink {filename}")
            yield path


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_subparsers(dest="action", required=True)
    for action in ("build", "check"):
        sub = mode.add_parser(action)
        sub.add_argument("--through", type=int, help="expected last case, e.g. 124")
    mode.add_parser("browse", help="create a self-contained local search page")
    find = mode.add_parser("find", help="search cases, chapters, sources or guides")
    find.add_argument("--in", dest="section", choices=SECTIONS, default="cases")
    find.add_argument("terms", nargs="*")
    find.add_argument("--id", help="exact record ID, e.g. Q0085 for one case")
    find.add_argument("--route")
    find.add_argument("--source")
    find.add_argument("--aim", choices=sorted(AIMS))
    find.add_argument("--kind", choices=sorted(KINDS))
    find.add_argument("--json", action="store_true", help="emit one full record per line")
    args = parser.parse_args()
    for name in GENERATED:
        path = ROOT / name
        require(not path.parent.is_symlink() and not path.is_symlink(),
                f"Refusing to use a symlink for {name}")
    texts = {p.relative_to(ROOT).as_posix(): read(p)
             for p in sorted(survey_files()) if p.relative_to(ROOT).as_posix() not in GENERATED}
    chapters, sources, cases, groups = collect(texts, getattr(args, "through", None))
    if args.action == "browse":
        return browse(chapters, sources, cases, texts, groups)
    if args.action == "find":
        require(args.section == "cases" or not (args.aim or args.kind),
                "--aim and --kind are case filters")
        require(args.section != "guides" or not args.route, "Guides have no route")
        require(not args.route or args.route in chapters, "Unknown route")
        if args.source:
            aliases = {alias.lower(): key for key, item in sources.items() for alias in item["aliases"]}
            key = aliases.get(args.source.lower(), args.source.lower())
            require(key in sources, "Unknown source")
            args.source = sources[key]["key"]
        return search(args, records(args.section, chapters, sources, cases, texts), sources)

    derived = {CASE_INDEX: catalogue(chapters, cases, groups, sources),
               SOURCE_INDEX: reference_list(sources)}
    check_links({**texts, **derived})
    for name, text in derived.items():
        path = ROOT / name
        if args.action == "build":
            path.parent.mkdir(exist_ok=True)
            path.write_text(text, encoding="utf-8")
        else:
            require(path.is_file() and read(path) == text, f"Rebuild {name}")
    print(f"Checked {len(chapters)} chapters, {len(sources)} sources and {len(cases)} cases.")


if __name__ == "__main__":
    try:
        run()
    except (ValueError, OSError) as error:
        sys.exit(str(error))
