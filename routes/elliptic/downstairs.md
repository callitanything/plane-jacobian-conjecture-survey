# Recovering polynomials on a second plane

[Survey](../../README.md) · [Elliptic curves and cubic equations](../README.md#elliptic-curves-and-cubic-equations) · [Notation](../../guides/README.md) · [Sources](#sources)

A polynomial $H$ meeting the elliptic tests with [one unit missing](cylinder.md) can give a rational pair with poles. The construction in [Q0087](../../cases/Q0087.md) asks whether the pair is polynomial in **different variables**. Only $H$ has to be tested for descent in the criterion below.

Compare [Peretz, Theorem 8(ii)](#perpull), where one starts with a noninvertible polynomial Keller map and precomposes it with rational maps so that both outputs become polynomial. The [first moving coefficient](../finite-maps/pullbacks.md#the-first-moving-coefficient) there is relevant over the finite target. Here we truncate at the section $O$ of a family of completed cubics. [Adachi, Theorem 1.2](../curves/boundary.md#adapencil), also constructs a pencil on the source, under specific hypotheses on an Orevkov map.

## Removing ramification along the section

**Proposition 474.** For any complex plane Keller pair of determinant one and geometric degree $n$, a polynomial change of target of determinant one can achieve all conclusions of [Lemma 459](recovery.md#why-a-general-target-change-suffices) and also ensure that the normalization of $\mathcal E$ is étale above the entire section $O$. There are $n$ disjoint sections above it, of weight one each in [(1257)](elliptic.md#the-hypotheses-at-finite-points-and-at-infinity).

Choose determinant-one linear target coordinates $U,V$ making $U$ finite on the nonproperness set $\Gamma$. One can make its curve equation monic in $V$. Choose $C>0$ and $D\ge1$ so that

$$
\mathcal V=\lbrace|V|>C(1+|U|)^D\rbrace
\qquad\text{(1299)}
$$

misses $\Gamma$. By contracting $U$ to zero its fundamental group is infinite cyclic. Let $b$ be the order of the permutation of the $n$ sheets around a positive $V$ loop. Choose an integer $k>D$, $k\ge2$, divisible by $b$, and take

$$
u=U+\alpha,\qquad w=V-U^k+\delta .
\qquad\text{(1300)}
$$

Along each end of $\Gamma$, the pole of $U^k$ dominates that of $V$, and $w^2$ then dominates $u^3$. Thus $e$ is finite on $\Gamma$. General translations give transversality and avoidance of the nodes by the proof of [Lemma 459](recovery.md#why-a-general-target-change-suffices). The set $\Gamma$ remains closed in $\mathcal E$ away from $O$. Along $O$, $U$ has pole order two and $V=w+U^k-\delta$ has pole order $2k$. A small positive meridian lies in $\mathcal V$ and represents $-2k$ times the generator, so its permutation is trivial. In [(1276)](recovery.md#why-a-general-target-change-suffices) all indices are one. The sections split over the affine $c$-line. The same proof includes $\Gamma=\varnothing$, with $b=1$.

## Testing one Laurent substitution

Take a positive integer $m$ and a Laurent polynomial $\theta$. Put

$$
X=x^{-m},\qquad Y=\theta(x)-x^{m+1}y/m,\qquad
dX\wedge dY=dx\wedge dy .
\qquad\text{(1301)}
$$

It is a cyclic cover of degree $m$ between the two cylinders. To test whether $H\in\mathbb C[x,y]$ descends to a polynomial $G(X,Y)$ substitute $y=mx^{-m-1}(\theta(x)-Y)$. All powers of $x$ must lie in $0,-m,-2m,\ldots$.

**Theorem 475.** For each positive integer $n$ the following are equivalent.

1. There exists a determinant-one polynomial pair of geometric degree $n$ on the complex plane.
2. There exist $m,\theta$ as above and a polynomial $H$ satisfying the following tests with $N=mn$.
   * Use the [common requirements of Theorem 452](elliptic.md#the-hypotheses-at-finite-points-and-at-infinity) and its linear test, replacing only [(1257)](elliptic.md#the-hypotheses-at-finite-points-and-at-infinity) by the equality [(1291)](cylinder.md#adding-a-line-to-the-cylinder) with right side $N-1$.
   * $H(0,y)$ has degree one.
   * $H$ descends to a polynomial $G$ by (1301) and $\deg_Y G(0,Y)\ge2$.

The local test can replace the linear test. One may restrict the exponents of $\theta$ to $[-m,m]$ and still impose any lower bound on $m$ in the construction from a pair. In the converse direction $G$ recovers a unique polynomial pair $(P_1,Q_1)$ of determinant one with $G=e(P_1,Q_1)$, of geometric degree $n$.

## Why the last degree condition helps

**Lemma 476.** Let $P_1,Q_1\in\mathbb C(X,Y)$ have determinant one and poles only on $X=0$. Suppose $G=e(P_1,Q_1)$ is polynomial. If $G(0,Y)$ has a critical value outside $\lbrace0,1\rbrace$, both functions are polynomial.

Over $G\notin\lbrace0,1\rbrace$ the map to $\mathcal E$ extends. Indeed resolve its indeterminacy by point blowups. Each exceptional projective line maps into a smooth genus-one curve and is contracted, and the exceptional fiber over a point is connected. Thus the graph closure projects properly and quasi-finitely, hence finitely and birationally to this normal open surface. The map is étale by preservation of the volume form. A pole would send the whole part of $X=0$ in this open to $O$, first generically and then by closedness. Its tangent would map isomorphically to that of $O$, so the restriction of $G$ would be unramified there.

## From descent of one polynomial to descent of the pair

Let $K=\mathbb C(c)$ and $C$ be the smooth completion of $H=c$. The line $x=0$ gives a rational point $p$ of the affine fiber. Either [Lemma 453](elliptic.md#the-linear-equation-gives-all-periods) or [Theorem 458](wronskian.md) gives the period equation. Neither derivation needs [(1257)](elliptic.md#the-hypotheses-at-finite-points-and-at-infinity). The [integer lattice and degree calculation](recovery.md#the-second-integer-comes-from-the-other-node) likewise uses no boundary sum. Integrate from $p$ to get $\phi:C\to E_c$ of degree $N$ with $\phi^\ast\omega=\eta$, defined over $K$ by the descent argument of [Lemma 456](recovery.md#descent-and-the-last-possible-poles). Since $E_c(K)=\lbrace O\rbrace$, necessarily $\phi(p)=O$. The base point and differential give uniqueness.

The differential is nonzero at $p$, contributing one to the fiber over $O$. The rational points at infinity already contribute $N-1$. This accounts for the entire geometric fiber. With $P=\phi^\ast u$ and $Q=\phi^\ast w$,

$$
e(P,Q)=H,\qquad J(H,P)=32Q,\qquad J(P,Q)=1 .
\qquad\text{(1302)}
$$

[Vertical poles are impossible](recovery.md#descent-and-the-last-possible-poles). The only possible affine horizontal pole is $x=0$.

The group of (1301) fixes $Y$ and multiplies $x$ by roots of unity. Since it preserves $H$ and volume, it acts on $C$ preserving $\eta$. Each composite of $\phi$ with the action must send $p$ to $O$ by rationality, whether or not $p$ is fixed. Uniqueness now gives invariance. On the cylinder, both functions belong to

$$
\mathbb C[x,x^{-1},Y]^{\mu_m}=\mathbb C[X,X^{-1},Y] .
\qquad\text{(1303)}
$$

Call them $P_1,Q_1$ in the new coordinates. Then $J_{X,Y}(P_1,Q_1)=1$ and $G=e(P_1,Q_1)$.

The degree condition ensures a finite critical value of $G(0,Y)$. In fact **neither zero nor one** is such a value. The generic point on $X=0$ gives a smooth closed point of the generic curve $G=c$ with residue field $\mathbb C(Y)$ over $K$, where $c\mapsto G(0,Y)$. The derivative in $Y$ is generically nonzero, and $X$ is a uniformizer. At any prolongation to $C$ the function $x$ has a pole by (1301). The closure of the resulting point lies in the boundary finite over $c$. Its residue field is unramified above zero and one because the boundary consists of disjoint local sections there. The subextension $\mathbb C(Y)/K$ is also unramified at both values. Apply Lemma 476 and multiply field degrees to obtain $n=N/m$. Any other polynomial pair pulls back to the same morphism by uniqueness.

## From an arbitrary pair to a cylinder

Apply Proposition 474 and denote the changed pair by $(P_1,Q_1)$, the normalization by $Z$ and $e(P_1,Q_1)$ by $G$. Choose general determinant-one affine input coordinates $X,Y$ so that $X$ has a pole on every boundary component, of the maximum order of the original two coordinates. At least one has a pole by separatedness. Avoid finitely many cancellations. Also arrange that $G(0,Y)$ has degree $\deg G$ and is unramified over zero and one. A general line keeps the leading degree, avoids the nodes and meets both reduced fibers transversely. We have $\deg G\ge3$ since there are isolated critical points at two different levels. This line is finite over $c$, so it stays closed in $Z$ and disjoint from the old boundary.

Choose one section over $O$ and let $m$ be the pole order of $X$ there. The original $V$ before (1300) was a polynomial of some fixed degree $D_0$ in the original input coordinates and has pole order $2k$ on this section. Thus $mD_0\ge2k$, which allows any lower bound on $m$ by choosing $k$ large.

Normalize $Z$ after adjoining $x^m=1/X$. The valuation at $X=0$ gives degree $m$. Above the input with $X\ne0$ lies the cylinder with $v=Y$ and

$$
dP_1\wedge dQ_1=dX\wedge dY=-m x^{-m-1}dx\wedge dv .
\qquad\text{(1304)}
$$

Its boundary is finite over $c$. Above zero and one, and along the sections over $O$, the divisor of $X$ locally consists of one smooth curve with multiplicity wherever it meets this boundary downstairs. Indeed the new line is disjoint from the old boundary, and the other curves are disjoint there by [(1276)](recovery.md#why-a-general-target-change-suffices) and transversality. Taking roots of units reduces normalization locally to $x^m=t^j$ at a pole of order $j$ or $x^{-m}=t$ at the new line. In the first case there are $\gcd(m,j)$ sheets of transverse index $m/\gcd(m,j)$, in the second one sheet. The reduced inverse boundaries still give local sections. Over $O$ they split globally. At the chosen section $j=m$, so the cover is unramified and $x$ vanishes simply. All preimages of the nodes lie in the cylinder.

[Lemma 470](cylinder.md) applies and [(1289)](cylinder.md#adding-a-line-to-the-cylinder) becomes (1301). It gives exactly the required $H=G(X,Y)$. Since the pole order of $Y$ at the chosen section is at most $m$, the truncation has exponents at least $-m$, and all are below $m+1$ by (1304).

**What remains.** The direct cyclic example of [Proposition 471](deficit.md) with its original coordinates gives only $N=m$. The primitive alternating example has no nontrivial cyclic intermediate step. A counterexample would require $N>m$ and genuine polynomial descent.

## Sources

### PerPull

Ronen Peretz. [Some Arithmetical Aspects of the Two-Dimensional Jacobian Conjecture](https://doi.org/10.3390/geometry3040025). Geometry 3 (2026), article 25, published 13 December 2026. [Theorem 8](https://www.mdpi.com/3042-402X/3/4/25), especially (ii) and the displayed rational maps in the proof. For the arithmetic part see the [preprint version](../arithmetic/arithmetic.md#peretzlattice).
