# The plane Jacobian conjecture

**A survey of Keller maps, polynomial automorphisms and obstructions at infinity**

[Chapters by subject](routes/README.md) · [Source index](sources/README.md) · [Case studies](cases/README.md) · [Notation and evidence](guides/README.md)

Let $P,Q\in k[x,y]$ over a field of characteristic zero. The Jacobian conjecture in two variables, **JC(2)**, asks whether
every polynomial map $F=(P,Q)$ with

$$
J(P,Q)=P_x Q_y-P_y Q_x\in k^\times
$$

has a polynomial inverse. Such an $F$ is called a **Keller map**. This survey treats the plane problem as open.

Over $\mathbb C$ the determinant condition gives a local inverse at every point.
On the open set $x\ne0$, the map $(x,y)\mapsto(x^2/2,y/x)$ has determinant one, yet $(1,0)$ and $(-1,0)$ have the same image.
Any proof must use the requirement that both coordinates be polynomial on the **whole plane**.
The [examples that test the hypotheses](routes/foundations/scope.md#examples-that-test-the-hypotheses) show what changes with the field, the dimension and the domain.

This AI-assisted survey pairs a guide to the literature with worked examples.
Many chapters also contain arguments developed in the course of this research. Treat those arguments as preliminary.
The [reading guide](guides/README.md#scope-and-provenance) explains the use of AI and distinguishes published results, preprints, calculations and case studies.

## Where to start

| Question | Reading path |
| --- | --- |
| Which statements would settle JC(2)? | [Equivalent criteria](routes/foundations/scope.md#equivalent-endpoints-over-the-complex-numbers) · [Collisions](routes/finite-maps/collisions.md) · [Existence at a fixed degree](routes/foundations/existence.md#a-point-of-the-collision-scheme) |
| Where could a branch of the inverse disappear? | [Nonproper values](routes/curves/boundary.md) · [Finite normalization](routes/finite-maps/covers.md) · [Trace determinants](routes/finite-maps/trace.md) |
| What can a single component tell us? | [Fibers](routes/curves/fibers.md) · [Rational and polynomial mates](routes/polynomials/exactness.md) · [The genus-one argument](guides/genus-one.md) |
| Which constructions come close? | [Maps onto other surfaces](routes/finite-maps/surfaces.md) · [A degree-seven map on a complement](routes/polynomials/complements.md#a-surjective-self-map-of-degree-seven) · [Two extensions of one curve](routes/foundations/existence.md#two-extensions-of-one-curve) |

The [113 chapters in nine subjects](routes/README.md) cite [584 source entries](sources/README.md), including separate editions and corrections.
The [124 case studies](cases/README.md) follow particular arguments through their hypotheses, calculations and remaining gaps.
The [case study on genus](cases/Q0055.md) starts with a complex Keller pair $(P,Q)$ and fixes the component $Q$.
It argues that for every field $\mathbb C(P,Q)\subsetneq M\subseteq\mathbb C(x,y)$, the smooth projective curve of $M$ over $\mathbb C(Q)$ has genus at least two. The [proof outline](guides/genus-one.md) explains why the strict inclusion matters.

Other comparisons recover conclusions of earlier work. A [line theorem covers four support restrictions](routes/polynomials/sparse.md#an-earlier-line-theorem-covers-four-exclusions).
A [factorization of maps between surfaces](routes/finite-maps/quotient.md#what-follows-already-from-factorization) gives an existence result but leaves descent of a specified map open.

## Search and cite

Use Find in the [source index](sources/README.md) for an author, title, DOI or preprint number. Each entry links back to the passages that use it.
For offline search, run this command from the repository root with Python 3.10 or later, then open `build/search.html` in a browser.

```sh
python3 -I tools/catalogue.py browse
```

The [search commands and verification instructions](CONTRIBUTING.md#search-and-rebuild) include JSON export, exact calculations and typesetting checks.

Cite the original edition for a theorem from the literature. For a comparison or calculation here, cite *The plane Jacobian conjecture*,
the chapter and section or case identifier, and a link pinned to the commit you read. This edition is dated 17 December 2026.

Please report corrections in **GitHub Issues**, with the passage, the disputed hypothesis or implication and a source or example that checks it.

## Attribution and reuse

[callitanything](https://github.com/callitanything) maintains this survey. See the [citation metadata](CITATION.cff).
The original text and tables are available under [CC BY 4.0](LICENSE) and the original code in `tools/` under the [MIT License](tools/LICENSE).
The licenses of third-party materials and data remain with their respective sources.
