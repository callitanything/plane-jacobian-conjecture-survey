# Reading guide and notation

[Survey](../README.md) · [Chapters by subject](../routes/README.md) · [Case studies](../cases/README.md) · [Source index](../sources/README.md)

The [genus-one reading path](genus-one.md) follows one argument across several chapters. Start there for a worked example of how to read the reductions below.

## Which assertion is at stake?

Throughout, **JC(2)** asks for a two-sided polynomial inverse of each plane Keller map over every field of characteristic zero. **JC(n)** uses $n$ source and $n$ target variables. A subscript or an explicit field restricts the claim to that field. The phrase *over the complex numbers* applies to a whole argument when it uses topology, analytic continuation or the ordinary complex absolute value. A result in positive characteristic comes with its own field and degree conditions.

| Symbol or phrase | Meaning |
| --- | --- |
| $F=(P,Q)$ | The map from the source plane with coordinates $x,y$ to the target plane with coordinates $u,v$. Pullback sends $u,v$ to $P,Q$. |
| $J(P,Q)$ | $P_xQ_y-P_yQ_x$. We write $DF$ for the matrix of first derivatives. |
| Keller map | A polynomial map with nonzero constant Jacobian determinant. Rescaling a target coordinate makes this constant one. |
| $d$ or $\deg F$ | Usually the larger of the two total degrees. In a parameter space, $d$ is an upper bound unless exact degree is specified. |
| $N$ or *geometric degree* | In characteristic zero, the function field degree $[k(x,y):k(P,Q)]$, equivalently the number of points of a general geometric fiber. |
| *General* | On some dense Zariski open subset of the indicated irreducible base. A particular exceptional fiber may behave differently. |
| $S_F$ | The nonproperness set in the target. Over $\mathbb C$ one can approach such a value by the images of a sequence escaping every compact subset. |
| A mate of $P$ | A polynomial $Q$ with $J(P,Q)=1$ after rescaling. A rational mate is explicitly identified as such. |
| A collision | Distinct points of the source with the same image. It rules out a two-sided inverse. |
| An example at infinity | Data near a boundary. The existence of a morphism on the entire affine plane is an additional question. |

Other symbols are local. For example, $P$ in a moment identity may denote an arbitrary test polynomial. Some authors use $JF$ for a matrix. In discussing their nilpotence arguments we write $DF$ to keep the determinant separate.

## Reading a reduction

1. **Fix the quantifiers.** Does the theorem concern a given map, all maps of bounded degree, all maps over one number field, or all dimensions together?
2. **Trace the transfer.** Record the map, family or function on which the decisive theorem actually acts. Check both dimension and field after each change.
3. **Keep the decisive input visible.** A necessary condition becomes a proof of impossibility only with a result excluding that condition under the original hypotheses. A local model becomes a construction only with an extension or realization theorem.
4. **Test the converse.** A failed sufficient condition can leave the intended statement open. When comparing two theorems, match hypotheses, conclusion and direction separately.

## Scope and provenance

Each [chapter](../routes/README.md) asks what a method proves about the plane problem and where its hypotheses enter.
The chapters include both accounts of earlier work and arguments developed for this collection.
A label such as **Project result** marks an argument developed here. Earlier work may give the same conclusion.
The [case studies](../cases/README.md) isolate particular calculations, counterexamples to intermediate claims and conditional constructions.
Their distribution measures coverage in this edition. A topic with few cases may have an extensive literature.

Language models drafted the text, developed mathematical arguments, compared sources and checked drafts.
The research lead chose the problem, set the priorities and made editorial decisions. No line-by-line human verification is claimed.
An AI check can miss the same assumption as the original draft. No external peer review, formal verification or claim of priority follows from inclusion here.

## How to weigh the evidence

* **Literature.** Follow the citation to the edition and passage used. The [source index](../sources/README.md) also lists the pages that rely on it.
  A published theorem, a claim in a preprint and a historical attribution have different status. Where a proof has not been checked, consult the original before using it.
* **Case studies.** An identifier such as [Q0028](../cases/Q0028.md) names a case in this collection. A theorem or equation number attached to a case is a reference label for the argument, independent of publication status. The numbering has gaps. The links lead to the statements, computations and comparisons available here.
* **Computations.** The [verification instructions](../CONTRIBUTING.md#search-and-rebuild) specify inputs and ranges. An exact check of a polynomial identity does not establish a geometric hypothesis such as surjectivity. The [degree-seven example](../routes/polynomials/complements.md#a-surjective-self-map-of-degree-seven) supplies the separate argument on the fibers.
* **Comparisons.** Check which implications go both ways. A [common differential equation](../routes/elliptic/elliptic.md#where-the-period-equation-comes-from) still leaves the problem of recovering two global polynomials. A [numerical partition](../routes/polynomials/rows.md#what-the-literature-already-gives) can arise in a different realization problem.

For an argument in this collection, cite the section that states the assumptions and the conclusion together. A proof sketch identifies the main steps. Check any omitted argument before relying on the conclusion.

## When two cases overlap

The same case can contain a preliminary calculation for one theorem and an example useful in a different setting.

* **Genus one.** The cases from [Q0048](../cases/Q0048.md) through [Q0054](../cases/Q0054.md) analyze special pole configurations. For the conclusion about intermediate fields, start with [Q0055](../cases/Q0055.md) and follow the [proof outline](genus-one.md). The earlier constructions with rational mates have separate hypotheses.
* **A ruled surface.** The [elimination in Q0069](../cases/Q0069.md) combines exclusions from [Q0060](../cases/Q0060.md), [Q0061](../cases/Q0061.md) and [Q0062](../cases/Q0062.md) with a divisibility test from [Q0063](../cases/Q0063.md). It uses the full input field, two specified pole orders and smoothness after base change. The invariant ring and the general divisibility statement are separate results.
* **Rational and polynomial mates.** [Q0027](../cases/Q0027.md) gives a finite test using a degree bound. [Q0028](../cases/Q0028.md) explains which poles can prevent a rational primitive from giving a polynomial mate.
* **Digit operators.** [Q0118](../cases/Q0118.md) relates traces to invertibility. [Q0121](../cases/Q0121.md) asks what happens to multiplication under a map commuting with the digit operators.

## Preprint disclosures

A Hexagon entry reports the text origin and the extent of human understanding declared on the linked version. These are the contributor's own descriptions. They say nothing about independent verification. The [OpenAI collection](../routes/inversion/tensors.md#oaset) describes its manuscripts as model-generated research at different stages of verification. Here we compare selected arguments with the plane problem. Inclusion of a preprint does not endorse its claims or provide independent support for a related argument in the survey.
