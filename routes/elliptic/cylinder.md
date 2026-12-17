# One point missing from the boundary count

[Survey](../../README.md) · [Elliptic curves and cubic equations](../README.md#elliptic-curves-and-cubic-equations) · [Notation](../../guides/README.md) · [Sources](#sources)

In the [elliptic reconstruction](elliptic.md), the boundary inequality serves a specific purpose. Even if the periods give exactly the required morphism of curves, the inverse image of the origin might meet the affine plane. [Q0087](../../cases/Q0087.md) builds examples with **one** such point on the generic curve.

Use the cubic [(1255)](elliptic.md) over the finite $c$-line, with its section $O$ included. Write $\mathcal E$ for the resulting smooth surface,

$$
z=u-1/2,\qquad e=16(z^3-w^2)-3z+1/2=c .
\qquad\text{(1288)}
$$

The form $du\wedge dw=dc\wedge\omega$ extends without zeros along $O$, where $z,w$ have pole orders two and three and $\omega=du/(32w)$ is a regular nonvanishing relative form. The [SuperMind manuscript](#smpencil), Proposition 4.1 and (4.8), uses the same pencil and pulls back its relative differential. Indeed $X=4u/3$, $Y=8w/(3\sqrt3)$ give $Y^2-X(X-1)^2=-4e/27$. Theorem 1.2 there imposes a hypothesis on the whole nonproperness set. The constructions below require no assumption about the existence of a Keller counterexample.

## Adding a line to the cylinder

**Lemma 470.** Suppose a finite map $\pi:Z\to\mathcal E$ of degree $N$ from a normal integral surface satisfies the following conditions.

1. An open cylinder $W=\mathop{\mathrm{Spec}}\nolimits\mathbb C[x,x^{-1},v]$ in $Z$ maps étale to the affine chart, with $\pi^\ast(du\wedge dw)=\gamma x^\ell dx\wedge dv$, $\gamma\ne0$, $\ell\in\mathbb Z$.
2. The reduced complement of $W$ is finite over the base and avoids **every** preimage of either node. Near zero and one the surface and projection are smooth along this boundary and the boundary is a union of disjoint holomorphic sections.
3. The reduced inverse image of $O$ consists of disjoint sections. On one of them, $D$, the map is generically étale and $x$ has a simple zero.

There is a Laurent polynomial $\theta$ with all exponents below $-\ell$ such that the coordinates defined by

$$
v=\theta(x)+\gamma^{-1}x^{-\ell}y
\qquad\text{(1289)}
$$

give an open plane $W\cup D\subset Z$, with $D$ the whole line $x=0$. This plane maps étale to $\mathcal E$. The rational functions $P=\pi^\ast u$, $Q=\pi^\ast w$ have poles only on that line, of orders two and three respectively, and

$$
\begin{aligned}
J(P,Q)&=1,\qquad H=e(P,Q)\in\mathbb C[x,y],\\
H(0,y)&=ay+b,\qquad a\ne0 .
\end{aligned}
\qquad\text{(1290)}
$$

The polynomial $H$ meets both tests and all common requirements of [Theorem 452](elliptic.md#the-hypotheses-at-finite-points-and-at-infinity) with $N$ nodes over **each** of zero and one, except that the rational points at infinity in [(1256)](elliptic.md#the-hypotheses-at-finite-points-and-at-infinity) satisfy

$$
\sum_{s\in S}(1+\mathop{\mathrm{ord}}\nolimits_s\eta)=N-1 .
\qquad\text{(1291)}
$$

## Extending across every point of the line

Near a general point of $D$ use $(x,c)$ as local coordinates. The nonvanishing volume form gives $\mathop{\mathrm{ord}}\nolimits_x\partial_c v=-\ell$. The lower Laurent coefficients of $v$ are constant. Subtract their sum $\theta(x)$ as in (1289). The resulting $y$ is regular with nonzero derivative along $D$. In the coordinates $x,y$ the Laurent polynomial $H$ cannot have a pole at $x=0$ for general $y$, so it is a polynomial. The restriction of $y$ to $D$ is rational in $c$ and $H(0,y|_D)=c$. Multiplicativity of degrees forces the stated linear form.

Likewise $A=x^2(P-1/2)$ and $B=x^3Q$ are polynomials. Then

$$
A^3-B^2=\tfrac3{16}x^4 A+\tfrac{H-1/2}{16}x^6 .
\qquad\text{(1292)}
$$

The coefficient of $x^{-3}$ in $J(H,P)=32Q$ gives $2aA(0,y)=32B(0,y)$. Both restrictions are generically nonzero, so (1292) makes them nonzero constants. Thus $[x^3P:x^3Q:x^3]$ together with $H$ defines a morphism to $\mathcal E$ on the entire plane.

It lifts to the finite normalization $Z$ by integral closedness. By (1289) the volume pulls back to $dx\wedge dy$, so the map to $\mathcal E$ is étale. Its lift is quasi-finite and birational and hence an open immersion by Zariski's main theorem. The residue $y|_D$ is transcendental over $\mathbb C$, so the least exponent of $x$ in a nonzero Laurent polynomial in $x$ with coefficients in $\mathbb C[y]$ gives its valuation at $D$. This identifies the valuation with that of the added line. Their centers on $Z$ agree by separatedness. The linear formula covers the whole section. This proves the extension.

## Checking both tests without using the missing point

The given $Z$ is proper over the base. The remaining boundary is finite there. All preimages of the nodes lie in the cylinder. Étaleness and preservation of volume give the node counts, Hessians and [(1260)](elliptic.md#two-equivalent-tests). Finitely many critical points give a geometrically integral generic curve by the argument of [Lemma 459](recovery.md#why-a-general-target-change-suffices).

On its smooth completion, $\eta=\pi^\ast\omega$ is regular. By [(1269)](recovery.md#descent-and-the-last-possible-poles) all rational points map to $O$. Conversely every point over $O$ is rational by hypothesis 3. Its ramification index is one plus the order of $\eta$ there. The indices sum to $N$, with exactly one point in the plane, the point on $D$ of index one. This gives (1291). The same affine rational point precludes **any** polynomial expression $H=e(P_1,Q_1)$, since the generic cubic has no affine rational point.

For the linear equation [(1259)](elliptic.md#two-equivalent-tests), lift the vector field of [(1264)](elliptic.md#the-linear-equation-gives-all-periods) on the cylinder. The solution there is $Q/144$. Take a polynomial field $X$ on the plane with $X(H)=H(1-H)$. The difference of the fields is $hJ(H,-)$ with $h$ regular on the cylinder because the partial derivatives have at most finitely many common zeros. The change formula in [Lemma 453](elliptic.md#the-linear-equation-gives-all-periods) supplies a solution regular off $x=0$. A pole there would increase in order by one under $J(H,-)$ since $J(H,x)|_{x=0}=-a$. The other side of [(1259)](elliptic.md#two-equivalent-tests) is polynomial, so the solution is polynomial.

For [(1261)](elliptic.md#two-equivalent-tests), at the image of any boundary point take a local primitive of $\omega$ along the smooth projection and pull it back. For [(1262)](elliptic.md#two-equivalent-tests), resolve the map to the resolved cubic pencil. For general $b'$ the form $du\wedge dw/(e-b')$ has poles only over $b'$ as in [Lemma 459](recovery.md#why-a-general-target-change-suffices). Its pullback is regular near the fiber at infinity. These arguments allow poles of $P,Q$ on the new line.

The [two families](deficit.md) below have cyclic and, for suitable parameters, alternating monodromy. A [separate descent condition](downstairs.md) explains what else a construction of this type would need.

## Sources

### SMPencil

SuperMind. [Common pencils and Suzuki saturation for affine-disjoint nonproper components of plane Keller maps](https://supermindai.github.io/Jacobian-Conjecture/publication/03-disjoint-components-and-suzuki-pencils.pdf). Public manuscript of 3 August 2026, Theorems 1.1–1.2, pp. 2–3, Proposition 4.1, p. 9, and (4.8), p. 11. The first page describes the work as autonomous. For the [two nodal curves](chebyshev.md), see Propositions 3.5–3.6 on pp. 7–8, Proposition 4.2, p. 9, Lemma 6.5, p. 16, and Theorem 6.8, p. 18. These comparisons use the statements, cubic and differential identity.
