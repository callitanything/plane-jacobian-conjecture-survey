# Which curves can contain the branch locus?

[Survey](../../README.md) · [Curves and infinity](../README.md#curves-and-infinity) · [Notation](../../guides/README.md) · [Sources](#sources)

[Chau, Theorem 1.1](boundary.md#vitushkin), rules out a nontrivial unbranched covering of the complement of a curve homeomorphic to the line by a plane Keller map restricted over that complement. For any nontrivial intermediate field of a complex plane Keller map, its branch locus is nonempty and every reduced curve containing it has finite stabilizer under plane automorphisms. The finite cover can come from an intermediate field, and an open plane can omit sheets even where the finite map is étale. Thus one cannot simply restrict the original pair to the complement of the branch curve.

Let $F=(P,Q)$ be a complex plane Keller pair and take polynomial coordinates $U,V$ on the target. Use the same letters $P,Q$ for their pullbacks in any such coordinates. Fix

$$
K=\mathbb C(U,V)=\mathbb C(P,Q)
\subsetneq L\subseteq\mathbb C(x,y).
\qquad\text{(1279)}
$$

Let $B_L$ be the branch locus in the target of its [finite normalization](../finite-maps/covers.md#what-survives-in-a-smaller-field) in $L$. It consists of the images of points where that finite map fails to be étale. By [purity](../finite-maps/covers.md#purity) it is empty or a curve.

**Theorem 462 ([Q0087](../../cases/Q0087.md)).** The locus $B_L$ is nonempty. For **every** reduced plane curve $\Gamma$ containing it,

$$
\lbrace g\in\mathop{\mathrm{Aut}}\nolimits(\mathbb A^2):g\Gamma=\Gamma\rbrace
\quad\text{is finite}.
\qquad\text{(1280)}
$$

In particular, $B_L$ cannot be contained in a topologically contractible irreducible curve. No lift of the stabilizer to either source is assumed. Compare the equivariance in [Miyanishi, p. 3](../polynomials/symmetry.md#equivariant).

## Why a monomial stays primitive

**Lemma 463.** If $a>0$, $b\in\mathbb Z$ and $\gcd(a,b)=1$, then

$$
r=U^a V^b=P^a Q^b
\qquad\text{(1281)}
$$

generates a relatively algebraically closed subfield $\mathbb C(r)$ of $\mathbb C(x,y)$. In characteristic zero this gives geometric integrality on the generic fiber also for $L$.

Every irreducible target polynomial has nonconstant, reduced pullback. Indeed $F$ is dominant and quasi-finite, and étale over the generic point of the curve. Nonassociate irreducible polynomials have coprime pullbacks. Thus for $c\in\mathbb C^\ast$ the numerator of $r-c$ is reduced, by smoothness on the torus and absence of axis components on the target.

If the lemma fails, take the normalization of the projective line in a nontrivial finite subextension over $\mathbb C(r)$. It is dominated by the plane, hence by a general line. Riemann–Hurwitz gives genus zero. Thus

$$
r=R(h),\qquad h=A/B,\qquad (A,B)=1,\quad d=\deg R>1 .
\qquad\text{(1282)}
$$

Write $R$ by relatively prime forms of degree $d$. Their values at $A,B$ are still coprime since a common prime would divide both $A$ and $B$.

If some fiber of $h$ contains no curve in the plane, the corresponding linear combination of $A,B$ is a unit. Move its value to infinity to make $h$ polynomial. When $b<0$ this would place both $P^a$ and $Q^{-b}$ in $\mathbb C[h]$ by coprimality, impossible. When $b\ge0$ the function $r$ is polynomial, forcing $R$ polynomial too. In this case every point over a nonzero finite value of $R$ still occurs along a divisor of the plane.

Consequently ramification of $R$ away from $0,\infty$ would always produce a repeated factor of some $r-c$. Riemann–Hurwitz now forces total ramification above both $0$ and $\infty$. All divisor orders of $r$ are multiples of $d$, impossible by the orders on $P$ and, for $b\ne0$, on $Q$. When $b=0$ we have $a=1$.

## A torus fiber and a forbidden root

**Proposition 464.** For any of the above choices of coordinates and exponents, $B_L$ cannot be contained in the union of the axes and the closures of finitely many torus fibers

$$
U^aV^b=c_i,\qquad c_i\in\mathbb C^\ast .
\qquad\text{(1283)}
$$

Indeed choose $c,d$ with $ad-bc=1$, put $s=U^cV^d$ and $k=\mathbb C(r)$. Over the generic $r$ the torus is $\mathbb G_{m,k}$ with coordinate $s$. The alleged containment gives a finite étale cover of it with function field $L$ of degree $n=[L:K] > 1$, geometrically connected by Lemma 463. On smooth completion there can be ramification only over zero and infinity. Over $\bar k$, Riemann–Hurwitz gives genus zero and one point above each end. Both points are therefore $k$-rational. Choose a coordinate $v$ taking the values zero and infinity there. Then

$$
L=k(v),\qquad v^n=C(r)s,\qquad C(r)\in k^\ast .
\qquad\text{(1284)}
$$

If an element of $K^\ast$ has an $n$-th root in $\mathbb C(x,y)$ it already has one in $K$. To see this, read its order at each target prime on any component of its reduced pullback, use unique factorization on the target and take a root of the constant. But $C(r)s$ has order one at $s=0$ in $k(s)$.

The dimension enters when fixing $r$ leaves a curve. In positive characteristic one must also deal with wild ramification at the ends.

## From a group to the torus calculation

Even the empty set is excluded by Proposition 464. A union of parallel lines in some coordinates is excluded by $r=U$. Otherwise [Blanc and Stampfli, Theorem 1](#blancstamp), put the stabilizer of $\Gamma$ in the affine group or a triangular group of bounded degree, as an algebraic subgroup. This result concerns a closed curve. The issue reported by [Rittatore and Pan](#ritpan) concerns Proposition 3.11 of Blanc and Stampfli on arbitrary subsets, which comes later in the paper.

If infinite, such a subgroup contains a nontrivial $\mathbb G_a$ or $\mathbb G_m$. Here are details over $\mathbb C$. Both ambient groups are linear algebraic, using the span of $1,U,\ldots,U^m,V$ for a triangular group with polynomials of degree at most $m$ added to $V$. A positive-dimensional subgroup contains $\exp(zX)$ for a nonzero tangent matrix $X$. In Jordan coordinates write $X=\mathop{\mathrm{diag}}\nolimits(\lambda_i)+N$. Distinct exponentials are linearly independent over $\mathbb C[z]$, by applying powers of $\partial_z-\lambda$ for the different exponents. In each polynomial relation on $\exp(zX)$, collect equal exponentials. If $N\ne0$, setting all exponentials equal to one gives the relation on $\exp(zN)$. If $N=0$, take a nonzero integer weight vector satisfying all integral linear relations among the $\lambda_i$, possible by linear algebra over $\mathbb Q$. Substituting the corresponding powers of $t$ again respects every relation.

Triangularize the linear parts in the affine case using a common eigenvector. An additive group has trivial characters, hence generator $\alpha\partial_U+p(U)\partial_V$. If $\alpha\ne0$, subtract an antiderivative of $p/\alpha$ from $V$ to get translations. Otherwise the action is transitive along each line with $p(U)\ne0$. In both cases invariant curves are unions of parallel lines in suitable coordinates.

For a multiplicative group, take the coefficient of $t^i$ in the transform of $U$, where $t^i$ is the coefficient of $U$ itself. By the group law this gives an eigenfunction of weight $i$ equal to $U$ plus a constant. In the transform of $V$, take the coefficient of $t^j$ corresponding to its diagonal entry. This gives an eigenfunction of weight $j$ equal to $V$ plus a polynomial in $U$. In the resulting coordinates the action is $(t^iU,t^jV)$. Swap coordinates to have $j\ne0$ and choose primitive $(a,b)$ with $a>0$ and $ai+bj=0$. Each orbit on the torus is one fiber of (1281). Connectedness preserves each component of $\Gamma$, so Proposition 464 applies. This proves finiteness.

Finally [Palka, Theorem A](#palkacurve), gives the form $U^a=V^d$ in plane coordinates for a contractible irreducible curve, with $a,d$ positive and coprime. Use $b=-d$ in Proposition 464.

## An irreducible branch curve has an identification

**Corollary 465.** If $B_L$ is irreducible, its normalization map is noninjective. Indeed $B_L$ lies in the [nonproperness set](boundary.md), since a finite étale cover gives finite étale intermediate covers. Hence $B_L$ is one of its components. By [Jelonek and Lasoń, Theorem 3.2](boundary.md#jelason), it admits a nonconstant polynomial parametrization. This gives a map from the affine line to its normalization. The smooth completion has genus zero and the preimage of all missing points is contained in the single point at infinity of the parameter line. Thus the normalization is $\mathbb A^1$. If the finite map were injective it would be a homeomorphism, contradicting Theorem 462.

[The refined six-sheet defect budget, §4](#sixbranch), has this conclusion for the full extension in geometric degree six, using the local complement at the origin after the same contractible-curve classification. The argument here uses neither degree six nor the local multiplicity estimate in that note. It also leaves open the case of finite stabilizer. The restriction on larger curves in (1280) is useful when the branch curve [changes under specialization](specialization.md).

## Sources

### BlancStamp

Jérémy Blanc and Immanuel Stampfli. [Automorphisms of the plane preserving a curve](https://doi.org/10.14231/AG-2015-009). Algebraic Geometry 2 (2015), 193–213. [Theorem 1](https://algebra.dmi.unibas.ch/blanc/articles/autospreserving.pdf#page=2), p. 194, and proof on p. 205, before §3.1.

### RitPan

Alvaro Rittatore and Iván Pan. [On the orbits of plane automorphisms and their stabilizers](https://arxiv.org/abs/2211.03708v1). Version 1 (2022), introduction, p. 1. The warning concerns a classification for arbitrary sets.

### PalkaCurve

Karol Palka. [A new proof of the theorems of Lin-Zaidenberg and Abhyankar-Moh-Suzuki](https://arxiv.org/abs/1405.5391v2). Version 2 (2015), Theorem A, p. 1, including attribution of the singular and smooth cases.

### SixBranch

The alok/jacobian-two repository. [The refined six-sheet defect budget](https://github.com/alok/jacobian-two/blob/0cc74f5882df66d9469f17adf761278bf3b3cfab/docs/refined-six-sheet-budget.md#4-the-irreducible-branch-obstruction). Public research note at commit `0cc74f58`, §4, assumption through (4.1) and the ensuing local argument. Used for comparison of the statements. The local estimates have not been audited here.
