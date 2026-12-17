# From integral periods to polynomial coordinates

[Survey](../../README.md) · [Elliptic curves and cubic equations](../README.md#elliptic-curves-and-cubic-equations) · [Notation](../../guides/README.md) · [Sources](#sources)

Under the stated finite-point and boundary hypotheses, integral periods recover a morphism to the cubic pencil whose affine coordinates are polynomials. A familiar construction integrates a holomorphic differential modulo its periods. For example [Shrestha, §2.1](#shrestha), maps a square-tiled surface to the square torus using relative periods. Here the target lattice varies with the base, and **absolute** periods are enough once a point is specified. A second issue is descent. The map obtained by integration must descend to the function field, and its affine coordinates must have no poles in the plane.

Assume the [three common hypotheses of Theorem 452](elliptic.md#the-hypotheses-at-finite-points-and-at-infinity). Use $C$ for the completed generic curve of $H=c$, $C_c$ for a smooth complex fiber, $E_c$ for the fixed cubic family, and $\eta,\omega$ for their time forms. Assume all periods of $\eta$ solve [(1263)](elliptic.md#where-the-period-equation-comes-from). This follows either from the [linear test](elliptic.md#the-linear-equation-gives-all-periods) or from the [local test](wronskian.md).

## The second integer comes from the other node

**Lemma 455.** Take a regular base point $0<c_\ast<1$ and paths to zero and one detouring around any other exceptions. In the double cover $E_{c_\ast}$ of the $u$ sphere, take the inverse images of the two intervals between consecutive real roots of $e(u,0)=c_\ast$. The right interval gives $\alpha_0$, the vanishing cycle at zero, as its endpoints merge at $u=3/4$. The left interval gives $\alpha_1$ at one as its endpoints merge at $u=1/4$. The detours are around regular values for $E$. The cycles intersect once at their common endpoint, with real and imaginary axes in a local parameter. Their intersection number is $\pm1$, so they form an integral homology basis.

Let $I_0,I_1$ be their period germs. Their values generate a lattice $\Lambda$ at $c_\ast$. Real linear independence follows from the bilinear relation on a cut fundamental polygon and $\sqrt{-1}\int\omega\wedge\bar\omega>0$. The germs are also independent **over $\mathbb C$**. By the [nodal twist formula (1266)](wronskian.md#why-the-intersection-matrix-suffices), a turn around zero fixes $I_0$ and adds one signed $I_0$ to $I_1$. They form a basis of the solution space.

Write $\delta_{ij}$ for the nodal vanishing cycles of $H$ over $i=0,1$. By the Hessian at zero and [(1265)](elliptic.md#only-fourth-order-at-a-node), orient each $\delta_{0j}$ so its period agrees with $I_0$ at zero. Both periods extend holomorphically there, so the recurrence gives equality of germs. Express the period of any integral cycle $\gamma$ on the source as $aI_0+bI_1$. Compare the changes around zero by [(1266)](wronskian.md#why-the-intersection-matrix-suffices) on source and target with the same intersection convention. One gets

$$
b(\alpha_1\cdot\alpha_0)=\sum_j\gamma\cdot\delta_{0j}.
\qquad\text{(1267)}
$$

Thus $b$ is an integer. The cycle $T_1\gamma$ is also integral. Its second coefficient $b\pm a$ must be an integer too. This proves integrality of $a$, without prescribing the Hessian at one.

Choose $s_0$ from the nonempty set $S$ of rational points at infinity. Integrating from $O$ identifies $E_{c_\ast}$ with $\mathbb C/\Lambda$, since this is a local isomorphism from a compact curve and the map on fundamental groups is surjective. Hence integrating $\eta$ from $s_0$ modulo $\Lambda$ gives a map $\phi:C_{c_\ast}\to E_{c_\ast}$ carrying $s_0$ to $O$ with $\phi^\ast\omega=\eta$. It is algebraic by the correspondence for compact complex curves. Two such maps have difference with zero differential and agree at $s_0$, proving uniqueness.

The first identity below follows from (1267) by nondegeneracy of the intersection form. Write $\phi^!$ for the adjoint to $\phi_\ast$.

$$
\phi^!\alpha_0=\sum_j\delta_{0j},\qquad
\phi_\ast\phi^!\alpha_0=N\alpha_0 .
\qquad\text{(1268)}
$$

Indeed the integral coefficients $a,b$ describe $\phi_\ast\gamma$ by equality of periods at $c_\ast$. Each $\delta_{0j}$ maps to $\alpha_0$. Taking the full inverse image of a cycle avoiding branch values represents the adjoint, so $\phi_\ast\phi^!$ multiplies by $\deg\phi$. This gives $\deg\phi=N$.

## Descent and the last possible poles

**Lemma 456.** Define all the data, including the chosen section, over a countable algebraically closed subfield $k_0\subset\mathbb C$. Choose $c_\ast$ as above transcendental over $k_0$. The embedding $k_0(c)\to\mathbb C$ taking $c$ to $c_\ast$ realizes the general model, differential and section as those just used. The map $\phi$ is fixed by every automorphism of $\mathbb C$ over $k_0(c_\ast)$ by uniqueness for these algebraic conditions.

To see descent explicitly, choose a nonconstant rational function on the source over $k_0(c)$ and a basis of the function field over the rational field in that function. By geometric integrality the basis persists after extending constants. Write $\phi^\ast u,\phi^\ast w$ in this basis with reduced rational coefficients and monic denominators. Their scalar coefficients are fixed, hence in $k_0(c_\ast)$. Indeed every missing algebraic element can be moved to a conjugate and every transcendental element can be moved using a transcendence basis. Return to $k_0(c)$ and extend to $K=\mathbb C(c)$. We have obtained a map $C\to E_c$ of degree $N$ over $K$.

The fixed cubic satisfies

$$
E_c(K)=\lbrace O\rbrace.
\qquad\text{(1269)}
$$

Its affine ring over $K$ is the localization of $\mathbb C[u,w]$ inverting all nonzero polynomials in $e$. This is a unique factorization domain. An affine rational point would have principal prime ideal. A generator would have a single simple zero of degree one there and poles only at $O$, giving a function of degree one on a curve of genus one.

Thus every $s\in S$ maps to $O$. Its ramification index is $1+\mathop{\mathrm{ord}}\nolimits_s\eta$ since $\omega$ has no zeros. By [(1257)](elliptic.md#the-hypotheses-at-finite-points-and-at-infinity) these points exhaust the geometric fiber of $O$ with multiplicity, and the inequality is an equality. This is precisely where **rationality** of the counted points matters.

Put $P=\phi^\ast u$, $Q=\phi^\ast w$ in $\mathbb C(x,y)$. They are regular on the affine generic fiber, so any plane pole divisor is a component of some $H-a$. For $D=J(H,-)$ an irreducible factor $l$ of $H-a$ satisfies $l\mid Dl$, by differentiating the factorization in characteristic zero. Thus $D$ cannot increase a pole order there. But

$$
e(P,Q)=H,\qquad DP=32Q
\qquad\text{(1270)}
$$

by the pullback of $\omega$ and $\eta(D)=1$. A pole of either coordinate forces poles of both by the first equation, of orders $m,3m/2$ respectively for some $m>0$. This contradicts the second equation. Hence both are polynomials. Comparing with $J(e(P,Q),P)=32QJ(P,Q)$ gives $J(P,Q)=1$, and the generic fiber extension measures exactly the degree of this pair.

Any other pair in [(1258)](elliptic.md#two-equivalent-tests) likewise gives a morphism of the complete generic curves pulling back $\omega$ to $\eta$ and carrying $s_0$ to $O$ by (1269). Their difference in the elliptic group has zero differential. In characteristic zero it is constant over the algebraic closure and vanishes at $s_0$. This proves uniqueness.

## Why a general target change suffices

**Lemma 459.** Start conversely from a plane pair of geometric degree $N$ with determinant one. Its source is open in the [finite normalization](../finite-maps/covers.md) of the target in the source field. Call that surface $Z$ and the image of the omitted locus $\Gamma$. The curve components admit [polynomial parametrizations](../finite-maps/pullbacks.md#the-first-moving-coefficient). For the boundary valuation at least one source coordinate has a pole. If both lay in the valuation ring, the resulting map from its spectrum through the open plane would agree with the canonical one by separatedness, a contradiction. Use the coordinate having a pole in that parametrization. The two outputs on the boundary are polynomials in the residue parameter. Their image is closed since one is nonconstant. Include any isolated omitted points in the finite exceptional set below.

Apply a general determinant-one linear change of target so that the degree of $u$ on each parametrization equals the maximum of the two degrees. The cubic term of $e$ then dominates, making its restriction have three times that positive degree. In particular $\Gamma\to\mathbb A^1_c$ is finite. Indeed each parametrized coordinate ring is a submodule of the univariate polynomial ring, finite over $\mathbb C[e]$.

Translate the target generally so that both nodes avoid $\Gamma$, and the two nodal fibers meet $\Gamma$ transversely on smooth parts. Avoid images of the finitely many singular or intersection points of the boundary and its image, singularities of $Z$, isolated exceptional points and ramification of the boundary curves onto their images. For transversality use the difference map from the product of the smooth parts of the two curves to the plane. If dominant its critical set has dimension at most one by generic smoothness. Otherwise avoid the closure of its image. The forbidden translations form a constructible set of dimension at most one for each allowed linear part. Hence their closure in the full transformation group is proper. Translation preserves the degree calculation.

Write the changed pair as $(P,Q)$ and set $H=e(P,Q)$. Étaleness gives exactly $N$ nodes of each kind, preserves the Hessian determinants and gives no other affine critical points. The generic curve is geometrically integral. To see this, resolve the pencil and take Stein factorization. The intermediate projective curve is dominated by a general line and is rational. On the affine plane the map to it misses all points above infinity. Missing two would yield a nonconstant unit. Thus a suitable coordinate gives $H=h(g)$ with $h,g$ polynomial. An outer degree greater than one would give a critical curve above a root of $h'$, impossible. This proves geometric connectedness, and generic smoothness gives the assertion.

Normalize the projective cubic family over $\mathbb A^1_c$ in the source field to obtain $Y$ containing $Z$. The family is smooth as a surface, including near the section $O$ where the projection is a submersion. Finiteness of $\Gamma$ over the base keeps it closed in this family and disjoint from $O$. The source boundary is finite over the base. Near $O$ take a bidisc and remove the section. The resulting cover is unramified there, so each connected piece extends in the normalization in the form

$$
(r,c)\longmapsto(r^d,c).
\qquad\text{(1276)}
$$

Indeed the punctured bidisc has infinite cyclic fundamental group and the normal finite extension is unique. Thus the reduced inverse image of $O$ is finite étale over the affine line and splits into disjoint sections, with transverse indices summing to $N$. At finite target points above zero and one the boundary gives smooth sections by the earlier transversality. The total space and projection there are smooth.

On the general curve $\eta$ is the pullback of $\omega$. The sections over $O$ contribute $d$ each in [(1257)](elliptic.md#the-hypotheses-at-finite-points-and-at-infinity) and (1269) precludes other rational points at infinity. The linear equation follows from [(1264)](elliptic.md#the-linear-equation-gives-all-periods), and [(1265)](elliptic.md#only-fourth-order-at-a-node) gives the nodal condition. The boundary maps away from both nodes. Local primitives of the regular relative form $\omega$ there pull back to give [(1261)](elliptic.md#two-equivalent-tests).

Finally, for general $b$, the form $du\wedge dw/(e-b)$ on the projective plane has only a simple pole on the smooth cubic $E_b$. Resolving the base points of the pencil adds no polar component. Blowing up a point on a simple smooth pole cancels its order by the Jacobian zero. Resolve the source map to this model and arrange normal crossings at infinity. Since the strict transform of the polar cubic lies over $b$, its pullback form $\Omega/(H-b)$ is regular near $H=\infty$. This gives [(1262)](elliptic.md#two-equivalent-tests) and completes [Theorem 452](elliptic.md#two-equivalent-tests).

## Sources

### Shrestha

Sunrose T. Shrestha. [Counting Formulae for Square-tiled Surfaces in Genus Two](https://doi.org/10.5802/ambp.392). Annales Mathématiques Blaise Pascal 27 (2020), 83–123, [§2.1, p. 89](https://www.numdam.org/item/10.5802/ambp.392.pdf#page=8). The lattice in that construction is the square lattice.
