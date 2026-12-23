# Can a change of coordinates create a counterexample in the limit?

[Survey](../../README.md) · [Curves and infinity](../README.md#curves-and-infinity) · [Notation](../../guides/README.md) · [Sources](#sources)

Fix $R=\mathbb C[[t]]$ and $T=\mathbb C((t))$. Say that a polynomial automorphism of the plane over $T$ **extends** if it and its inverse both have coefficients in $R$. For rational functions of $x,y$ take the valuation in $t$ holding $x,y$ fixed, and use the residue in $\mathbb C(x,y)$ when the valuation is nonnegative. Cancellation of common factors in the limit is allowed.

A fixed dominant rational map cannot acquire a noninvertible Keller pair as its first regular limit through coordinate changes on both sides. The argument extracts a group action from a coordinate change with a pole and controls the limiting branch locus.

[Jelonek, Lemma 2.1](../foundations/parameters.md#jelonekcomp), gives closedness of determinant-one automorphisms in a fixed degree bound. [Furter, Theorem A](#furdeg), studies the finer question of the multidegree, the degrees of the non-affine triangular factors in a reduced decomposition. The stratum of given multidegree is closed **among automorphisms of the same degree**. His §1.2 gives the criterion with Laurent series for closure of the image of a morphism of varieties. In the setting of [Q0087](../../cases/Q0087.md) even the initial map can have poles, and both coordinate changes can move.

## The group forced by a pole

**Lemma 466.** If $g(t)$ does not extend, the family

$$
C(\lambda,t)=g(\lambda t)\circ g(t)^{-1}
\qquad\text{(1285)}
$$

yields a nontrivial algebraic action on the special plane, either by specializing with $\lambda$ free in $\mathbb G_m$, or by taking $\lambda=1+u t^q$ for some positive rational $q$ and specializing to an action of $\mathbb G_a$ with parameter $u$. In particular, normalize the transform of any nonzero $h\in\mathbb C[U,V]$ by taking

$$
H_t=t^m h\circ g(t)^{-1}\in R[U,V],\qquad H_0\ne0 .
$$

The action preserves the zero set of $H_0$.

The degrees of $C$ in the plane variables are uniformly bounded, with coefficients in $\mathbb C[\lambda,\lambda^{-1}] ((t))$. We have

$$
\begin{aligned}
C(\mu\lambda,t)&=C(\mu,\lambda t)\circ C(\lambda,t),\\
H_{\lambda t}\circ C(\lambda,t)&=\lambda^m H_t .
\end{aligned}
\qquad\text{(1286)}
$$

If no negative powers occur, the first identity gives a multiplicative group action. Suppose it were trivial. With $A(t)=g(t)^{-1}$ compare the lowest terms in $A(\lambda t)\circ C(\lambda,t)=A(t)$. The smallest order of all coefficients of $A$ is zero, since its power of $\lambda$ must be one. Applying the same argument to the Jacobians gives order zero for $J(A)$. So $A(0)$ is dominant. A pole of $g$ would persist in $g(t)\circ A(t)$ by dominance, which is impossible. Thus both extend, a contradiction.

Otherwise, for each nonzero coefficient $C_i$ of $t^i$ with $i<0$, let $\ell_i$ be its minimum order at $\lambda=1$ over all component monomials. It is positive since $C(1,t)$ is the identity. Take

$$
q=\max_{i<0,\ C_i\ne0}(-i/\ell_i),\qquad \lambda=1+ut^q .
$$

Allow a finite base change to clear denominators. All poles disappear. The terms at the maximum yield distinct nonzero powers $u^{\ell_i}$ with nonzero coefficients. In (1286) put $\mu=1+v(\lambda t)^q$, choosing the power of $\lambda$ with constant term one. The product is $1+(u+v\lambda^{1+q})t^q$. Reduction now gives the addition law. In both cases the second identity proves preservation of the zero set.

Here a one-parameter group is an **output**. For comparison [Adsul, Sohoni and Subrahmanyam, Theorem 1.1](#adsul), start with a one-parameter subgroup acting in a finite-dimensional representation. Their leading terms from a stabilizer Lie algebra give a subalgebra of the limiting stabilizer of the original dimension. This dimension can be zero.

## Why the branch locus stays inside the limiting curve

**Lemma 467.** Let $F_t$ be a dominant rational plane map over $T$ with dominant specialization $F_0$. Suppose the finite normalization of the target in $T(x,y)$ via $F_t$ is étale off $H_t=0$, with $H_t\in R[U,V]$, $H_0\ne0$. Then the finite normalization via $F_0$ in $\mathbb C(x,y)$ is étale off $H_0=0$. The degrees need not be assumed equal.

Take $X=\mathop{\mathrm{Spec}}\nolimits R[U,V,1/H_t]$ and its regular effective Cartier divisor $D=(t=0)$. Normalize $X$ in the finite étale cover over $X\setminus D$. Ramification in codimension one is tame in residue characteristic zero. By [Abhyankar's lemma](#abhydiv) and the [local form of the normalization](#abhyred), étale locally one has a disjoint union of covers $z^e=f$ with $f$ a local equation of $D$. Thus the reduced preimage of $D$ is finite étale over $D$.

The valuation chosen on $T(x,y)$ restricts to that of $D$ on the base since evaluating any leading coefficient at the dominant $F_0$ preserves nonvanishing. Its center on the normalization lies over the generic point of $D$. The normal local ring there is a discrete valuation ring, hence equals the chosen valuation ring dominating it in the same field. The residue field is therefore exactly $\mathbb C(x,y)$ with the embedding from $F_0$. The component through this generic point is finite étale, normal and has the required function field. This identifies the correct component even if other sheets specialize separately.

## One moving curve suffices

**Theorem 468.** Suppose $F_0$ is a noninvertible Keller pair and the generic normalization in Lemma 467 is étale outside $g(t)\lbrace h=0\rbrace$ for some fixed nonzero polynomial $h$ and polynomial automorphism $g(t)$ over $T$. Then $g$ extends. The reduced curve of $h$ is nonempty with finite stabilizer. The special branch locus is contained in $g(0)\lbrace h=0\rbrace$.

Indeed choose $H_t$ as in Lemma 466. The [birational case](../foundations/scope.md#equivalent-endpoints-over-the-complex-numbers) gives geometric degree greater than one for $F_0$. Lemma 467 and [Theorem 462](stabilizers.md) imply that the zero set of $H_0$ is nonempty with finite stabilizer. The connected action of Lemma 466 is impossible. Extension forces $m=0$ and $H_0=h\circ g(0)^{-1}$.

**Corollary 469.** Let $G$ be a fixed dominant rational map over $\mathbb C$, and

$$
F_t=g(t)\circ G\circ a(t)^{-1}
\qquad\text{(1287)}
$$

for two polynomial automorphisms over $T$. If $F_0$ is a noninvertible Keller pair then **both changes extend**, and $G$ was already a noninvertible polynomial Keller pair.

Choose a principal open on which the normalization for $G$ is étale. The source change only identifies function fields, so Theorem 468 gives extension of $g$. Write $M_t=g(t)^{-1}\circ F_t$. If $a$ failed to extend, construct $C$ from $a$ in (1285). Specialize $M_{\lambda t}\circ C(\lambda,t)=M_t$ by the corresponding rule. Denominators chosen with nonzero reduction keep nonzero reduction after substitution since the specialized $C$ is an automorphism. Now $M_0$ collapses each orbit of a nontrivial connected group, contradicting quasi-finiteness. Extension of $a$ gives the result by undoing the two changes.

A birational source change alone need not be polynomial. Theorem 468 still applies if its hypothesis on the target is met. The conclusion of Corollary 469 on the **source** uses polynomial automorphisms. Neither result treats analytic limits of sequences of unbounded degrees.

## A related bound by dynamics

One ingredient in the finer closure problem is a one-variable contact bound. [Liqsweep, Theorem 1.2](#liq), gives the following argument. Let $F=f_s\circ\cdots\circ f_1$ for nonconstant complex polynomials, $F(0)=0$, $F'(0)=1$, $F\ne z$. Then

$$
\mathop{\mathrm{ord}}\nolimits_0(F-z)\le 1+\lvert \mathop{\mathrm{CV}}\nolimits(F)\rvert
\le 1+\sum_i(\deg f_i-1),
$$

where $\mathop{\mathrm{CV}}\nolimits$ counts distinct finite critical values. The chain rule proves the second inequality. Write $F=z+cz^{k+1}+\cdots$ with $c\ne0$. Multiplying by $1+\delta^k$ for small real $\delta>0$ preserves the count and gives $k$ distinct attracting fixed points near $\delta u$ for the roots $u$ of $1+cu^k=0$. Indeed the rescaled fixed point equation has simple roots there at $\delta=0$, and the multipliers are $1-k\delta^k+O(\delta^{k+1})$.

Each basin is bounded since the polynomial has degree at least two. If one contained no critical point, the iterated preimages of a sufficiently small disc around the fixed point would be unramified covers of it, by properness and backward invariance of the basin. Inverse branches fixing the point would have unbounded derivatives there, contrary to Cauchy's estimate. The disjoint basins each contain a critical value. This verifies the bound. The preprint applies it to length-two multidegrees in Corollary 7.2. That application uses a further closure theorem. For a plane Keller map the absence of critical points leaves the **properness** step exposed. For iteration of the plane map itself, see [valuations at infinity and degree growth](growth.md).

## Sources

### FurDeg

Jean-Philippe Furter. [Plane polynomial automorphisms of fixed multidegree](https://doi.org/10.1007/s00208-008-0296-2). Mathematische Annalen 343 (2009), 901–920. [Author manuscript](https://www.math.u-bordeaux.fr/~jpfurter/planePolynomialAutomorphismsOfFixedMultidegree.pdf#page=3), definition on p. 2, Theorems A and C on p. 3, §1.2, valuative criterion on p. 5.

### Adsul

Bharat Adsul, Milind Sohoni and K. V. Subrahmanyam. [Orbit closures, stabilizer limits and intermediate G-varieties](https://arxiv.org/abs/2309.15816v1). Version 1, posted 27 September 2023, setup on pp. 1–2 and Theorem 1.1 on p. 2. This comparison uses the first version. The [revision history](https://arxiv.org/abs/2309.15816v2) also lists v2 of 17 October 2023.

### AbhyDiv

The Stacks Project Authors. [Abhyankar's lemma for regular divisor](https://stacks.math.columbia.edu/tag/0EYG). Lemma 58.31.5, tag 0EYG, accessed 16 December 2026.

### AbhyRed

The Stacks Project Authors. [Tame ramification](https://stacks.math.columbia.edu/tag/0EYH). Lemma 58.31.6, tag 0EYH, accessed 16 December 2026, especially the local description after (3).

### Liq

Liqsweep. [Polynomial composition rigidity via critical values](https://hexagonmath.org/2611.01318v1). Hexagon preprint v1, posted 29 November 2026. The [manuscript](https://hexagonmath.org/pdf/2611.01318v1) is signed LIQSWEEP and dated September 2026. Theorem 1.2, Lemmas 2.1 and 3.1 and §4, pp. 1–4. The application in §7, Corollary 7.2, p. 6, is reported without verifying the full closure argument. The [disclosure](../../guides/README.md#preprint-disclosures) lists primarily AI-generated text and human understanding of some parts.
