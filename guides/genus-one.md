# A reading path through the genus argument

[Survey](../README.md) · [Chapters by subject](../routes/README.md) · [Notation and evidence](README.md)

Fix **one** component $Q$ of a complex plane Keller pair $(P,Q)$. For a field

$$
\mathbb C(P,Q)\subsetneq M\subseteq\mathbb C(x,y)
$$

let $C'$ be the smooth projective model of the general $Q$-fiber in $M$. The argument in [Q0055](../cases/Q0055.md), [Theorem 242](../routes/elliptic/four.md#which-genus-one-exclusion), gives $g(C')\ge2$. It permits the full input field on the right. The strict inclusion on the left is essential. At equality the curve would be rational over $\mathbb C(Q)$.

For comparison, the [trace determinant bound](../routes/finite-maps/trace.md#where-low-degrees-actually-occur) excludes genus one directly for the full input field and the component of higher degree. The proof below also deals with intermediate fields and a prescribed component. It leaves the higher genera open. See the [scope of the arguments in this survey](README.md#how-to-weigh-the-evidence).

## Start with the quantifiers

| Read | Question answered | What to retain |
| --- | --- | --- |
| [Fibers and pencils](../routes/curves/fibers.md) | Is the fixed component general in a pencil? | This is an extra condition in some prior results. |
| [Genus zero](../routes/curves/genus.md) | Can $C'$ be rational? | The boundary of a rational curve has a special one- or two-pole obstruction in the remaining cases. |
| [Holomorphic differentials](../routes/curves/differentials.md#what-changes-in-genus-one) | What does genus one force? | A zero-free differential and the exact degree of its leading coefficient at each pole. |
| [Restriction from the plane](../routes/curves/restriction.md) | Which functions of the curve can be used as polynomial functions of $x,y$? | The filtration, the genus bound and the endpoint in [(317)](../routes/curves/restriction.md#what-is-being-extended). |

Watch the letters. In the chapter on differentials, $P$ is the base and $Q$ varies on the fiber. Interchange the two for a fixed $Q$ here. In the model chapters the base is usually $q=Q$ and the meromorphic function is $z=P$ or $P-F_0(Q)$. Subtracting the latter polynomial does not change the polar divisor on a fiber. It can change the degree on the plane.

## A particular three-pole divisor

Suppose $3\nmid t$ and the orders of the poles of $z$ are $4t,4t,t$ with $\deg q/\deg z=3/(4t)$. Read in the following order.

1. [Model plane, Theorem 134](../routes/elliptic/models.md#why-a-second-plane-appears-in-a-proof). Two functions with small pole orders give a quartic and then a cubic. One Jacobian is polynomial on the model, its reciprocal on the input.
2. [Contact, Lemma 135 and Theorem 136](../routes/elliptic/contact.md#an-abstract-contact-bound). Compare the first input coefficient depending on direction with conjugate roots of the equation of a curve.
3. [Changes of plane](../routes/elliptic/contact.md#iterating-the-change). At a single step read [(340)](../routes/elliptic/contact.md#checking-the-equation-at-the-missing-line). Otherwise record the degrees of the new parameter functions in [(342)](../routes/elliptic/contact.md#iterating-the-change)–[(344)](../routes/elliptic/contact.md#checking-the-equation-at-the-missing-line).
4. [Cubic obstruction, Theorems 142 and 151](../routes/elliptic/weights.md#the-normal-forms). Each case is incompatible with a polynomial solution. [Theorem 150](../routes/elliptic/weights.md#what-follows-from-each-theorem) gives the exclusion for this polar divisor.

Two shortcuts have narrower scopes. The application of [Theorem 142](../routes/elliptic/weights.md#the-normal-forms) to [Adachi's data](../routes/curves/boundary.md#adaelliptic) starts directly from another reduction. The [two-change construction](../routes/elliptic/contact.md#running-two-changes-backwards) tries to go in reverse and is eliminated by [Theorem 151](../routes/elliptic/weights.md#the-normal-forms) even after [passing local tests](../routes/elliptic/weights.md#testing-the-construction).

## Multiple roots in the leading coefficient

For orders $(3f+1)t,(3f+1)t,t$ with $f\ge2$, use [Lemma 156](../routes/elliptic/descent.md#three-poles-and-multiple-roots). An irreducibility argument for a single root no longer applies. Keep the multiplicities of $A(S)$ on the surface $XZ=A(S)$.

* The [two changes](../routes/elliptic/descent.md#two-changes-that-preserve-the-problem) and the [exceptional degree estimate](../routes/elliptic/descent.md#the-exceptional-ratio) give polynomial generators and hence a factorization. For a counterexample of minimum field degree among all plane counterexamples this still allows the full field.
* [Corollary 158](../routes/elliptic/descent.md#the-initial-direction-in-the-model-plane) identifies the leading form on the model without assuming that its critical polynomial is reduced. [The reverse construction](../routes/elliptic/descent.md#a-change-in-reverse) shows why a prescribed determinant matters.
* [Theorem 160](../routes/elliptic/leading.md#two-sources-of-the-gap) bounds the first possible correction to the leading term on every factor of the critical curve. [Theorem 161](../routes/elliptic/leading.md#four-degree-drops-for-an-arbitrary-right-side-of-this-shape) restricts one residue class of $t$. [Corollary 164](../routes/elliptic/leading.md#a-test-that-uses-the-construction) uses extra values known for the construction.
* [Theorem 165 and Corollary 166](../routes/elliptic/endpoints.md#the-uniform-obstruction) exclude this reverse construction. [Proposition 168](../routes/elliptic/endpoints.md#a-construction-that-passes-four-weights) exhibits simultaneous agreement through weight three and through degree two at every affine critical point. The general problem still has cases with $r=0$, a homogeneous cubic, or an earlier correction.
* [Theorem 170](../routes/elliptic/common.md#the-direction-on-the-model-plane) excludes $r=0$ by isolating the first monomial of opposite parity. [Theorems 173–174](../routes/elliptic/common.md#a-comparison-on-two-intervals) rule out common roots of the hypergeometric polynomials required by a homogeneous solution. [Corollary 175](../routes/elliptic/common.md#what-survives-the-homogeneous-test) leaves $f=2,\ N=1$ with a nonhomogeneous cubic. Independently, [a construction with no critical point](../routes/elliptic/common.md#removing-the-critical-point) fails by [Corollary 176](../routes/elliptic/common.md#why-no-mate-exists).
* [Theorem 178](../routes/elliptic/dual.md#why-a-putative-counterexample-forces-this-shape) uses the actual composition of changes to determine more coefficients. [Theorem 180 and Corollary 181](../routes/elliptic/dual.md#the-obstruction-through-weight-ten) exclude [(389)](../routes/elliptic/descent.md#three-poles-and-multiple-roots) in full and rule out a mate for [another construction](../routes/elliptic/dual.md#a-construction-with-the-same-first-conditions). See [the two residues](../routes/elliptic/dual.md#the-incompatible-residues) and [their calculation](../routes/elliptic/dual.md#checking-the-coefficients).

## When the numerator is three

Keep $\deg q/\deg z=3/d<1$ in lowest terms. A pole of order $d$ can have a companion of the same order only in the preceding three-pole case. A [unique pole](../routes/elliptic/single.md) of order $d$ instead supplies a function of degree two and a function of degree three with that pole alone. A limit on the curve separates the smaller poles. A multiplicity estimate on the plane then has to be applied **twice**, the second time allowing a rational coordinate of nonpositive degree. [Corollary 185](../routes/elliptic/single.md#what-remains-after-excluding-two-large-poles) now puts every order at most $d/2$. It still allows all of them to be small.

## A local estimate that leaves the numerator two

For $\deg q/\deg z=e/d<1$ in lowest terms with $e\ge2$, [Theorem 191](../routes/elliptic/discs.md#the-comparison-to-be-proved) compares two measurements of an iterated derivative when the outer part is connected. [Lemma 192](../routes/elliptic/discs.md#a-derivative-in-the-moving-coordinate) has an independent use for proper maps of discs. [Theorem 190](../routes/elliptic/discs.md#the-comparison-to-be-proved) then excludes $e\ge3$. The earlier three-pole argument enters the [count](../routes/elliptic/discs.md#which-orders-remain) only for $e=3$ and $\sigma=1/3$.

When $e=2$ and the outer part is connected, the order of the lifted rotation matters. For order four, [(523)](../routes/elliptic/discs.md#which-orders-remain) gives two poles. For order two, it gives three or four. If the outer part has two components, the disc argument does **not** apply to the annuli joining them.

### Removing order four

[Theorem 196](../routes/elliptic/rotation.md#two-assertions-about-the-same-cubic) leaves only $e=h=2$. The two-pole case with $h=4$ gives the cubic $q=uv^2-Cv-u^2-Bu$. [Interpolation](../routes/elliptic/rotation.md#interpolating-away-the-critical-points) explains why smoothness need not fail. Use [the first even power](../routes/elliptic/rotation.md#when-the-first-parity-test-passes) instead. For a linear equation of the surface, [the descent](../routes/elliptic/rotation.md#the-endpoint-when-the-surface-equation-is-linear) may end with the second of the two determinants in [(536)](../routes/elliptic/rotation.md#the-missing-even-term).

## A connected outer part and rotation of order two

Set $\deg q/\deg z=2/d$ with $d$ odd. With at most one pole of order $d$, [Corollary 193](../routes/elliptic/discs.md#which-orders-remain) already forces $(d,d/3,d/3,d/3)$. Otherwise choose **any two** poles of order $d$. [Theorem 202](../routes/elliptic/quartic.md#a-restriction-on-all-the-poles) constructs a quartic, removes the extra poles and compares two different degree estimates. If $w/k=1/2$ the [second comparison](../routes/elliptic/quartic.md#a-second-comparison-when-the-degree-ratio-is-one-half) is needed. The choice of two large poles forces a third, and the orders become $(d,d,d,t)$ with $d=(2f+1)t$ and $f\ge1$.

[Theorem 209](../routes/elliptic/charts.md#the-remaining-divisor-and-the-separate-descent-statement) excludes the tuple with three large poles. Two changes on related surfaces lower input degrees while preserving the intersection of the rings. [Lemma 216](../routes/elliptic/charts.md#returning-to-the-original-surface) detects the contradiction in a different degree, the one on the original surface. The [reverse construction](../routes/elliptic/charts.md#a-direct-attempt-on-the-second-plane) only tests one pair of changes.

[Theorem 219](../routes/elliptic/sections.md#the-last-connected-case) excludes the remaining four poles $(d,t,t,t)$ with $d=3t$. On the same input plane the three small poles give [a lower bound](../routes/elliptic/sections.md#the-lower-bound-from-three-quotients) on the degree after cancellation, and differentiation at fixed $q$ gives [an incompatible upper bound](../routes/elliptic/sections.md#the-incompatible-upper-bound-from-the-plane). The [construction omitting three sections](../routes/elliptic/sections.md#avoiding-three-sections-without-a-mate) meets the geometric conditions but fails the test for a mate.

## Two outer components

At this point an elliptic intermediate curve would have two outer pieces and two connecting annuli. [Theorem 223](../routes/elliptic/sections.md#a-pole-of-the-modular-invariant) forces its modular invariant to have a pole at infinity. This condition uses a single nonseparating annulus.

[Theorem 226](../routes/elliptic/nodes.md#the-surviving-orders) identifies the pole order with the thickness $m$ at either of two nodes after quadratic base change. The [lattice of the rational elliptic surface](../routes/elliptic/nodes.md#from-the-diagram-to-the-lattice) gives $1\le m\le4$. The [input direction](../routes/elliptic/nodes.md#where-the-input-line-goes) specializes to a node. This leads to two exclusions, [thickness four](../routes/elliptic/nodes.md#excluding-thickness-four) and [thickness one](../routes/elliptic/nodes.md#what-thickness-one-would-force). [The example (638)](../routes/elliptic/nodes.md#a-construction-attaining-order-three) realizes pole order three. Even a rational mate fails.

[Theorem 234](../routes/elliptic/valuation.md#a-pole-count-for-a-fixed-component) forces exactly four poles. Follow the first varying coefficient in [(643)](../routes/elliptic/valuation.md#tracking-the-first-varying-coefficient), [count independent functions](../routes/elliptic/valuation.md#extra-functions-from-the-finite-fibers) using the vertical poles, and [locate the poles of maximal order](../routes/elliptic/valuation.md#locating-the-maximal-poles). If only three poles survive, [a quartic](../routes/elliptic/valuation.md#a-quartic-that-reads-the-thickness) gives factors $R_\pm$ with linear product in $X$. Their vertical orders rule out that case. [A two-pole differential](../routes/elliptic/valuation.md#an-independent-family-with-a-two-pole-differential) provides a different test for a rational mate.

## Four poles on two components

[The final argument](../routes/elliptic/four.md#what-remains-after-the-pole-count) excludes [two maximal poles on one component](../routes/elliptic/four.md#no-component-carries-two-maximal-poles) and [a single maximal pole](../routes/elliptic/four.md#one-maximal-pole-is-insufficient). Now $m=3$ and each component has one maximal pole. The quartic produces [two factors](../routes/elliptic/four.md#factoring-on-the-plane) with $c_0Q=R-S+L_\ast(RS)$ and a nonconstant squarefree greatest common divisor. The [Laurent expansion](../routes/elliptic/four.md#using-the-common-zero-divisor) restricts the smaller pole orders. The last step [cancels the leading terms of the two factors](../routes/elliptic/four.md#contact-and-the-first-cancellation-of-the-factors), forcing an increase of the denominator used in [(644)](../routes/elliptic/valuation.md#tracking-the-first-varying-coefficient). This leaves too little contact for [(645)](../routes/elliptic/valuation.md#tracking-the-first-varying-coefficient).

Two applications need only the earlier pole count. The [family built directly from two factors](../routes/elliptic/four.md#building-the-two-factors-first) admits too few rational poles for a polynomial mate. The [three sections in Adachi's completion](../routes/elliptic/four.md#an-application-with-three-sections) give just three poles. The application to specified Orevkov maps requires the geometric reduction in his Proposition 3.7. See also [the separate calculation for a prescribed Jacobian](../routes/elliptic/weights.md#the-normal-forms).

## Two other uses of genus

[Degree bounds](../routes/curves/degree.md) compare the number of sheets with the genus. The [adjoint system](../routes/curves/conics.md) then has special restrictions if its image is a curve. These results address small genus in a **general pencil**. Check the direction, the field and the number of base points before importing one of them into a fixed-component argument.

The [examples of Artal Bartolo, Cassou-Noguès and Luengo Velasco](../routes/elliptic/models.md#acl) have smooth irreducible fibers. Finding a second polynomial with the required determinant is an additional problem.
