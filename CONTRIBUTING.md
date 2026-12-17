# How to update and verify this survey

[Survey](README.md) · [Reading guide](guides/README.md) · [Cases](cases/README.md) · [Sources](sources/README.md)

Corrections are welcome in GitHub Issues. Include the chapter or case, the precise statement at issue and a source or calculation that tests it.
Run the commands below from the repository root.

| To update | Edit | Where readers start |
| --- | --- | --- |
| Notation or a reading path | `guides/` | [Reading guide](guides/README.md) |
| A chapter or a citation | `routes/<subject>/<chapter>.md` and the subject list | [Chapters by subject](routes/README.md) |
| A case study | `cases/Qxxxx.md` | [Case index](cases/README.md) |
| The bibliography | The source entry in its home chapter | [Source index](sources/README.md) |

The case and source indexes are generated. Edit the corresponding chapters or cases and rebuild both indexes. The reading guide and subject list are maintained by hand.

## What to update

**Correct a claim when the evidence changes.** Follow the source key in the source index to its home chapter. Follow the reverse references to affected comparisons and cases. Check for other uses of the statement under an equivalent name. Preserve the previous hypothesis or version when it explains a failure. Distinguish an author's corrigendum, a published objection, a corrected project argument and an open check.

**Add a paper.** Record the exact edition, authors, title, permanent link and year. Read the decisive proof step as well as the theorem. State its input, output, critical device, use of the plane and limits of transfer. Include a page, section or theorem locator. Explain what this changes for a reader trying to prove the conjecture or construct a counterexample. Give historical and survey sources their own status. A discussion of a paper does not verify that paper.

Place the chapter in the folder of its main subject under `routes/`. Give it a unique filename using lowercase letters. Its stem is the stable key used by cases and by `--route`. Add its title and a one-sentence description to the [subject guide](routes/README.md). Link it from other subjects and reading paths where relevant. Under the appropriate level-two subject heading, list each chapter exactly once as a bullet such as `* [Title](curves/chapter.md) Description.` Each subject has one folder, and each folder belongs to a single subject. This list also supplies the subjects for the [coverage table](cases/README.md#coverage). Cross-links in the prose need no separate tags.

A chapter has one final `## Sources` section. Each source has a unique heading such as `### BCW`, a blank line and one paragraph. Its first external link is the title. Source keys start with a letter, use only ASCII letters and digits, and are unique even after case folding. Encode parentheses in URLs as `%28` and `%29`. Cite the entry close to the relevant claim with a relative Markdown link to the lowercase anchor. To use an existing source in a new chapter, link to the original entry.

**Merge duplicate entries.** Keep the passages for both arguments in the older entry. In the chapter with the second key, keep the heading and replace its paragraph with a direct reference. For example, the following entry in `routes/elliptic/weights.md` preserves both anchors, including in the generated index.

```md
### DZQ

See [DZTrees](../foundations/existence.md#dztrees).
```

Both names work in `find --source`. JSON returns the shared key once. The checker detects repeated title and URL pairs even when page fragments differ. Compare translations, versions, differing landing pages and published titles by hand.

**Add a case.** Assign the next four-digit case identifier. Give multiple arguments separate subheadings when their assumptions differ. Include the reason to try the test, a statement precise enough to apply, the key calculation or construction, the evidence, a remaining implication and the closest earlier work. Separate formal solutions, conditional examples, actual maps and finite checks. State what was checked and give the necessary definitions in the case itself. Use relative links to other cases and to relevant source entries even when an earlier chapter is a close match.

Place links to the catalogue, reading guide and main chapter after the index comment. Use direct links for case identifiers and for equation numbers defined elsewhere. Give a statement or a derivation when a label has no counterpart here. When a later argument subsumes only part of an earlier one, identify the common hypotheses in both cases.

Here is a short example based on the [first case](cases/Q0001.md).

```md
# Q0001 · Weighted primitives and a finite coefficient test

<!-- index: newton exactness symmetry | proof construction | reduction criterion obstruction -->

[Cases](README.md) · [Guide](../guides/README.md) · [Newton](../routes/polynomials/newton.md)
```

The three groups each take one to three different terms.

* The first group contains chapter filenames without `.md`, main topic first.
* The second group describes the purpose of the arguments. Use `proof` for constraints on a hypothetical counterexample, `construction` for building or reconstructing maps, candidate coefficients and comparison examples, and `existence` for an argument for existence without producing explicit coefficients. Count an existence test for a required intermediate object, even if the test does not produce that object. A failed construction can still be informative. Keep a case with a proof and a construction tagged for both.
* The third group lists results. Choose from `reduction`, `criterion`, `bound`, `identity`, `obstruction`, `example` and `comparison`. A criterion can have a difficult unproved input. The prose specifies its direction and scope.

**Reassess the whole collection periodically.** Roughly a hundred new questions is a useful occasion. Keep old numbers and source keys stable. Check for later corrections, duplicate arguments under different names, branches of the literature still missing and comparison examples that now separate two formerly similar proposals. Update the edition date, citation metadata and coverage statement. A short correction can be made between such reviews.

## Search and rebuild

With Python 3.10 or later, run `python3 -I tools/verify.py --through 124` for the index check, tests and seven arithmetic checks. All use the standard library. When adding a case, update the last number here and in the commands below.

For the local browser index, run `python3 -I tools/catalogue.py browse` once and open `build/search.html` in the survey directory. Regenerate it after edits. It embeds the survey text, runs without a server and contacts no external service during search. The original-source links open external sites. Keep the generated file out of version control.

The browser groups results by subject, using a source's home chapter and every topic of a case. A case filter selects cases. A source record links to each direct citation. The text panel shows Markdown for copying. Use GitHub or a VS Code Markdown preview for typeset formulas.

For command-line search, `find` defaults to cases. Use `--id Q0085` for exactly one case. A bare `Q0085` also finds other cases that mention it. All search terms must occur in the same entry. Matching ignores case and accents. Quote a phrase to require it as a substring. Use `--source` for direct citations of a key, including a merged key. Use `--aim` and `--kind` with cases only. A JSON search writes one object per line. Each case, chapter or guide includes its Markdown and the full entries for its cited sources. A source includes its edition, location and the paths that cite it.

```sh
python3 -I tools/catalogue.py find --route newton --aim proof
python3 -I tools/catalogue.py find --kind obstruction "degree" "root"
python3 -I tools/catalogue.py find --in sources Lojasiewicz
python3 -I tools/catalogue.py find --in chapters --source DZQ
python3 -I tools/catalogue.py find --in guides "genus one"
python3 -I tools/catalogue.py find --id Q0085 --json
python3 -I tools/catalogue.py find --json
python3 -I tools/catalogue.py build --through 124
python3 -I tools/catalogue.py check --through 124
python3 -I tools/test_catalogue.py
python3 -I tools/check_collision.py
python3 -I tools/check_complement.py
python3 -I tools/check_cubic.py
python3 -I tools/check_weyl.py
python3 -I tools/check_digits.py
python3 -I tools/check_fibers.py
python3 -I tools/check_primitives.py
```

These seven arithmetic checks use only the Python standard library.

| Script | What it checks |
| --- | --- |
| [check_collision.py](tools/check_collision.py) | [A polynomial map, a collision and a lifted path](routes/analysis/continuation.md), [a five-variable Hessian](routes/inversion/hessian.md) and [an obstruction to lifting modulo four](routes/arithmetic/lifting.md) |
| [check_complement.py](tools/check_complement.py) | [Polynomial identities for two noninvertible étale maps on curve complements](routes/polynomials/complements.md#a-surjective-self-map-of-degree-seven) |
| [check_cubic.py](tools/check_cubic.py) | [A cubic perturbation of the identity](routes/inversion/matrices.md) |
| [check_weyl.py](tools/check_weyl.py) | [Two maps in four generators](routes/operators/operators.md) |
| [check_digits.py](tools/check_digits.py) | [360 finite-field trace comparisons](routes/arithmetic/digits.md) |
| [check_fibers.py](tools/check_fibers.py) | [The two changes of plane in Cassou-Noguès's example](routes/elliptic/models.md#a-construction-from-the-literature) |
| [check_primitives.py](tools/check_primitives.py) | [Five minimum degrees for primitives](routes/arithmetic/reductions.md#two-slopes-for-the-same-polynomial) |

The build command only regenerates `cases/README.md` and `sources/README.md`. The check command detects missing numbers, stale indexes, unknown tags, duplicate keys, missing navigation, broken links, unlinked case numbers, unlinked three- or four-digit equation references outside their own file, some mathematical typesetting errors and editorial reminders. Use `find --source KEY` for direct citations in cases and the source index for citations throughout the survey. A citation can indicate a weaker result or a limitation. The scripts cannot verify an implication, its originality, the contents of an external link or the completeness of the search.

## Optional symbolic calculations

In a Python virtual environment, install the [tested versions](tools/requirements.txt) with `python -m pip install -r tools/requirements.txt`. Run without `-O` so that checks using assertions are active.

Run `python -I tools/check_weights.py` for the [cubic weight tables](tools/check_weights.py). The check recomputes coefficient digests, valuations and signed sets and compares three tables with the [chapter](routes/elliptic/weights.md#reproducing-the-finite-calculations). It treats the two lower bounds as inequalities.

The [quintics and endpoint series](routes/elliptic/endpoints.md#reproducing-the-calculation) use the same installation. Run `python -I tools/check_endpoint.py` to derive the three polynomials and test their specializations, the valuation table, and the two endpoint reductions.

For the [quintic correction](routes/polynomials/deformation.md) and [cubic alternative](routes/polynomials/correction.md) run `python -I tools/check_cusp.py` with SymPy 1.14.0. It checks the square root expansion through order three and the polynomial and rational identities (1195) and (1202), as well as (1227) and (1230)–(1231) in the surface calculation. Analytic convergence and the infinite sequence of lifts are proved separately.

The [two computations of the final obstruction](routes/elliptic/dual.md#checking-the-coefficients) also need SymPy, tested with 1.14.0. Run `python -I tools/check_dual.py`. The printed F and G denote the polynomials at weights six and ten. In the reductions z and u stand for $\zeta$ and $U_0$.

The [matrix at weight twelve](routes/curves/elimination.md#a-rank-certificate-valid-at-every-integer-parameter) uses the same two dependencies. Run `python -I tools/check_ruling.py`. The minor has degree 938, its final factor has degree 389, and the last line should report gcd one modulo 229.

## External data for the tree comparisons

The optional [tree computations](routes/inversion/shuffling.md) also check three external lists of coefficients. Save the files in a separate directory. Only data from the pinned revision are used. The checker verifies each SHA-256 digest before parsing.

```sh
data=$(mktemp -d)
repo=royvanrijn/jacobian-research
revision=d295b4cf642be87b7e9aef2d1c5595bb904ff95e
raw=https://raw.githubusercontent.com/$repo/$revision
base=$raw/research/jacobian/subtree-shuffling
for name in cubic_index_seventeen_shuffle_failure_inputs \
            cubic_cube_zero_sharp48 \
            cubic_index_four_syzygy58
do
  curl -fL "$base/$name.json" -o "$data/$name.json" || exit 1
done
python3 -I tools/check_trees.py "$data"
```

The [sharp upper bound at index three](routes/inversion/shuffling.md#verifying-the-sharp-upper-bound) uses a separate certificate. With the same variables as above, allow a few minutes for exact elimination.

```sh
file=cubic_cube_zero_shuffle_certificates.json.gz
curl -fL "$base/$file" -o "$data/$file" || exit 1
python3 -I tools/check_shuffle.py "$data/$file"
```

The six columns report internal grade, number of columns before root relations, number of root substitutions tested, rank, quotient dimension and number of surviving coordinates of the weighted total. Through grade eighteen the checker enumerates the substitutions and computes the total in rational arithmetic. In later grades it checks a full set of independent relations modulo the proof prime, so the last two entries are zero by the rank test. A successful run ends at grade 28.

## Mathematical typesetting

Use the common subset of [GitHub's mathematical notation](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/writing-mathematical-expressions) and the [VS Code Markdown math extension](https://github.com/microsoft/vscode/tree/main/extensions/markdown-math). GitHub uses MathJax. VS Code uses KaTeX when `markdown.math.enabled` is enabled.

* Use `$x^2$` in prose. Leave space or punctuation between the delimiters and surrounding words. Keep punctuation outside the delimiters where possible.
* Put `$$` on separate lines, with blank lines outside the display. Use `aligned` for a long calculation.
* Write a display number at the end as `\qquad\text{(266)}` or `\qquad\text{(1092–1093)}`. For a wide display, put the number on its own final row in `gathered`, as in [case Q0025](cases/Q0025.md). The reference checker reads both forms. GitHub can [collapse a row with `\tag`](https://github.com/orgs/community/discussions/212507) into a narrow column.
* For a named operator use `\mathop{\mathrm{ord}}\nolimits_v`. Add a space before a following letter, as in `\mathop{\mathrm{rank}}\nolimits A`. GitHub [rejects `\operatorname`](https://github.com/github/markup/issues/1688).
* In a display write `0\le i\lt p` or `0\le i < p`. When `<` touches a following letter, part of an inequality can disappear without an error message. Compare the upper bound in [case Q0071](cases/Q0071.md).
* Avoid custom macros. In a table use `\mid` or `\lvert` and `\rvert` for mathematical bars. Long formulas read best outside tables.

A correct TeX expression can be changed before the math renderer sees it. In GitHub's rendered HTML we found missing set braces, escaped commas turned into punctuation, matrix rows run together and coefficients parsed as links. Use `\lbrace` and `\rbrace`, `\thinspace`, `\negthinspace`, `\Vert`, `\ast` and cardinalities such as `\lvert S\rvert`. Start a new source line after each `\\` in a display. Separate the brackets and parentheses in `$[t^n] (P+Q)$`. If Markdown treats subscripts as emphasis, put spaces around the subscript operator, as in `$b=Q| _ C$`. These spaces do not affect the typeset formula. In links, keep mathematical notation outside the label or use a plain symbol such as ℂ² in a title. Prefer `a map of degree $d$` to joining a word to the opening delimiter with a hyphen.

The optional check below uses a temporary directory for Node packages. It tests whether a plain Markdown pass preserves inline expressions. It compares the intended formulas with the tokens of the VS Code plugin and a GitHub Flavored Markdown parser extended with `remark-math`. It renders with both KaTeX and MathJax, reports discrepancies and flags wide expressions for inspection. This approximates GitHub's rendering. Review long equations, tables and links visually after editing. Run only on trusted local Markdown.

```sh
preview=$(mktemp -d)
cp tools/preview.mjs tools/package.json tools/package-lock.json "$preview/"
npm ci --prefix "$preview" --no-audit --no-fund --ignore-scripts
node "$preview/preview.mjs" .
```

### Check the HTML of an existing revision

The [offline checker](tools/check_rendered.py) compares the ordered TeX strings in saved GitHub HTML with this checkout, including display rows. It also checks local links and verifies fragment identifiers when the destination HTML is present. It expects the Contents API HTML representation of exactly the same revision. The example assumes this directory is the root of a repository **already on GitHub**, a clean checkout and an authenticated GitHub CLI. It only reads already committed files from that remote.

```bash
snapshot=$(mktemp -d)
revision=$(git rev-parse HEAD)
repo=$(gh repo view --json nameWithOwner --jq .nameWithOwner)
files=(README.md cases/Q0123.md routes/finite-maps/trace.md)
for file in "${files[@]}"; do
  mkdir -p "$snapshot/$(dirname "$file")"
  gh api --method GET -H 'Accept: application/vnd.github.html+json' \
    "repos/$repo/contents/$file?ref=$revision" > "$snapshot/${file%.md}.html"
done
python3 -I tools/check_rendered.py "$snapshot" "${files[@]}"
```

For a complete saved mirror, omit the file arguments. The Contents API returns the input to the browser renderer. A formula can pass this check and still render incorrectly.

To check the result, wait for the formulas to appear in a GitHub preview of the same revision. In the browser's Elements panel, copy the Markdown `article` element as outer HTML. Save it in a separate directory using the same relative name, for example `browser/cases/Q0031.html`. Run the following command from the survey root.

```sh
python3 -I tools/check_rendered.py --browser browser cases/Q0031.md
```

This mode compares the TeX in the rendered MathML with the original expressions in order. It flags missing inputs, error elements and `mlabeledtr` rows. The [first display in Q0031](cases/Q0031.md) should show both pole lists and the number (266) on one line at desktop width. Inspect the actual layout as well. Browser fonts and the width of the reading pane affect the result. Changes to GitHub’s HTML can require updating either check.

## Reuse

Contributions of original text and tables are covered by [CC BY 4.0](LICENSE) and original code in `tools/` by the [MIT License](tools/LICENSE). Link to third-party materials and respect their own terms.
