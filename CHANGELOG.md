# Changes and corrections

[Survey](README.md) · [Chapters by subject](routes/README.md) · [Source index](sources/README.md)

## Second edition · 23 December 2026

### Corrections

**Vanishing cycles.** The [first edition](https://github.com/callitanything/plane-jacobian-conjecture-survey/blob/713df7994c241698c1743f57fbad2763a163b29b/routes/analysis/analytic.md#a-vanishing-cycle-with-a-specified-center) treated Dong's Theorem 1.2 as valid.
[Dong and Yang's counterexample](routes/analysis/analytic.md#a-vanishing-cycle-with-a-specified-center) satisfies all the hypotheses of the theorem, yet the oval around the center remains nonzero in homology after compactification.
The revised section explains why the example leaves open whether a complex plane Keller map with a one-point fiber must be invertible.

**Retractions and withdrawals.** The [discussion of three claims](routes/foundations/scope.md#later-claims-that-were-withdrawn) records one journal retraction and two preprint withdrawals. It also gives an independent construction of a five-variable example by adding two identity coordinates to a three-variable map.

### Seven new chapters

| Chapter | Question |
| --- | --- |
| [Valuations at infinity and degree growth](routes/curves/growth.md) | How would the two dynamical degrees of a noninvertible plane Keller map compare? |
| [Neighborhoods of the line at infinity and flatness](routes/curves/neighborhoods.md) | Why do the numerical tests at infinity miss the failure of flatness in Orevkov's example? |
| [Degrees of images of lines](routes/curves/images.md) | What extra components can appear when we pull back the image of a line? |
| [Composing Keller maps](routes/finite-maps/composition.md) | How do nonproper values distinguish the order of the factors? |
| [Pairs over a coefficient curve](routes/polynomials/base.md) | When can a change of variables remove poles in the coefficients? |
| [Choosing inverse images definably](routes/arithmetic/choice.md) | When can one formula select a point in each fiber over a valued field? |
| [Generalized Weyl algebras and the quadric cone](routes/operators/weyl.md) | How does reduction modulo primes lead to a lifting problem for maps of the cone? |

### Revised chapters

* [The three-variable collision](routes/foundations/scope.md#a-genuine-polynomial-collision-in-three-variables) now compares two planes. On one the map is injective. On the other, keeping the first two outputs preserves the collision but loses the Keller condition.
* The chapter on [parameter spaces](routes/foundations/parameters.md) compares upper and lower dimension bounds for the locus of noninvertible maps and explains how normalization affects the count.
* The [table of étale maps](routes/finite-maps/surfaces.md) separates the two directions of a map between the plane and a Danielewski surface. A new section gives [an obstruction to mapping back to the plane](routes/finite-maps/surfaces.md#no-map-to-the-plane-for-exponent-one).
* The chapter on [fibrations by affine lines](routes/finite-maps/lines.md#the-boundary-number-of-a-fiber) uses the contribution of each fiber at the boundary to bound the number of singular fibers.

### References and case studies

The survey grew from 113 to 120 chapters and from 584 to 644 [source entries](sources/README.md), including separate editions and corrections.
All [124 case studies](cases/README.md) keep their identifiers. The [reading guide](guides/README.md#how-to-weigh-the-evidence) explains what a separate AI session checked and how to interpret the evidence labels.

## First edition · 17 December 2026

The [original tag](https://github.com/callitanything/plane-jacobian-conjecture-survey/tree/v2026-12-17) marks the initial text. Two updates followed that day.

* A [typesetting fix](https://github.com/callitanything/plane-jacobian-conjecture-survey/commit/0a110d605a0f71775c46360ada02408c4628de00) corrected the display of equation numbers, operator names and inequalities on GitHub.
* A [change to the citation metadata](https://github.com/callitanything/plane-jacobian-conjecture-survey/commit/713df7994c241698c1743f57fbad2763a163b29b) enabled GitHub to display APA and BibTeX citations.
