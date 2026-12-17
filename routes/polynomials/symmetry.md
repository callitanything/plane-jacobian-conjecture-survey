# What exactly is symmetric?

[Survey](../../README.md) · [Polynomials on the plane](../README.md#polynomials-on-the-plane) · [Notation](../../guides/README.md) · [Sources](#sources)

There are three quite different ways an involution can enter the plane problem. The exchange of the two coordinates fixes a line. Simultaneous negation fixes only the origin. A reflection on a larger surface may fail to be regular on a chosen plane chart. The first case supplies a very short route to an old injectivity theorem. In the second, descending to the smooth locus of a quotient already requires information about a fiber.

Throughout, $F=(P,Q)$ has $J(P,Q)=c\ne0$ constant, over a field of characteristic zero. A symmetry of the **map** relates group actions on the source and target. Symmetry of its derivative matrix is the [gradient condition](../inversion/hessian.md), a different question.

A different way to use a curve is to require that its **inverse image** be contained in it. See [endomorphisms of the complement](complements.md) for the precise polynomial condition on an irreducible curve.

## What a fixed line gives

Suppose $x$ divides $Q$. Write $Q=xg(x,y)$. Restriction gives

$$
-P_y(0,y)g(0,y)=c.
$$

Both factors are nonzero constants. Thus $P(0,y)$ is affine linear of degree one and $F$ is injective on the line $x=0$. Apply [Gwoździewicz, Theorem 1.1](../curves/fibers.md#oneline) over an algebraic closure. As $Q$ is now a coordinate, it is irreducible, hence $g$ is a constant $a$. Integration gives

$$
F(x,y)=\bigl(-cy/a+h(x),\thinspace ax\bigr).
$$

This formula descends at once to the original field. The simplicity of the argument depends on a whole line in a fiber and on the unit determinant everywhere.

This test unifies two rather different calculations.

* [Moskowicz and Valqui, Proposition 4.1](#star) consider the exchange of coordinates and determinant one. In eigenvector coordinates, commutation means one component is even in the sign-changing variable and the other odd. The odd component is divisible by that variable. Their proof also identifies the even polynomial in the resulting triangular form.
* [Annie, Theorem 2.1 and Corollary 2.2](#cyclic) consider $P=H(x^m,y)$, $Q=xg(x^m,y)$ for $m\ge1$. For an $m$-th root of unity $\zeta$, the source action multiplies $x$ by $\zeta$ and the target action multiplies the **second** coordinate by $\zeta$. A target swap makes the actions identical. The line test gives $g=a$ and $H(u,y)=-cy/a+h_0(u)$, including $m=1$ where the group itself gives no restriction. This derives the conclusion from the 1993 line theorem. The report gives an independent argument by weights.

**How the latter proof ends.** In the coordinates $u=x^m,y$ the equation is

$$
muH_u g_y-H_y(g+mu g_u)=c .
$$

If $g$ were nonconstant, every nonconstant monomial $u^j y^i$ of $g$ would have $j>0$. Take $\rho=p/q=\max(i/j)$ in lowest terms and give $u,y$ weights $-\rho,1$. The weight-zero part of $g$ is $A(t)$ with $t=u^q y^p$ and degree $D\ge1$. The largest weight $\sigma$ of $H$ is at least one by restriction to $u=0$. Write its leading part as $u^r y^s\Phi(t)$ with $0\le r<q$ and $s=\sigma+\rho r\ge1$. If $\deg\Phi=N$, then the term of weight $\sigma-1$ on the left is $u^r y^{s-1}$ times

$$
-ptA\Phi'-sA\Phi-mq\sigma tA'\Phi .
$$

The coefficient of $t^{D+N}$ is the product of the leading coefficients times $-(pN+s+mq\sigma D)$. It cannot vanish in characteristic zero. Even when $\sigma=1$ this term is nonconstant. Compare [the report, §§4–5 and the proof on p. 6](#cyclic) with other uses of [a finite last coefficient](newton.md).

## A single component can suffice

For a linear reflection $\tau(x,y)=(-x,y)$, suppose just $P\circ\tau=\pm P$. If the sign is negative, apply the line test to $P$ after swapping the outputs. If it is positive, replace $Q$ by

$$
Q_-=\tfrac12(Q-Q\circ\tau).
$$

The chain rule gives $J(P,Q_-)=c$. Since $Q_-$ is odd in $x$, the new pair is invertible. In its coordinates the derivative of $Q-Q_-$ with respect to $Q_-$ vanishes. It is thus a polynomial in $P$, and the original pair is obtained by a triangular automorphism. This proof also works after a polynomial change of source coordinates conjugating an involution to a reflection.

This recovers the parity test in [Moskowicz, Theorem 3.4](#obs) over $\mathbb R$ or $\mathbb C$. The assumption is common parity of the exponents of **one** variable in one component. The same paper gives a more general formulation for involutions of determinant $-1$ in Corollary 2.13, using a centralizer theorem in the proof of Theorem 2.12. The line argument above bypasses that input for a reflection in given coordinates.

### The determinant of an involution

Let $\alpha(x,y)=(y,x)$ and $\epsilon(x,y)=(-x,-y)$. Their determinants are $-1$ and $+1$ respectively. Conjugation by a polynomial automorphism preserves the determinant since its Jacobian determinant is a nonzero constant. Consequently [Lemma 2.1 of the 2014 single-author preprint](#invol) is false as written. The proofs of Theorems 2.3 and 2.7 use the assertion that arbitrary involutions can be conjugated to $\alpha$. This objection concerns those proofs. It does not give a noninvertible Keller map intertwining two involutions. [Proposition 2.1 in the later preprint](#obs) separates the two classes.

For $F\circ\gamma=\delta\circ F$ the chain rule forces $\det D\gamma=\det D\delta$. If both involutions are conjugate to reflections, change coordinates independently in source and target. The line argument applies. When both are conjugate to $\epsilon$, this procedure leads instead to an **odd map**, $F(-x,-y)=-F(x,y)$. A component invariant under $\epsilon$ would have zero gradient at the origin, so this case cannot be reduced to an invariant component.

## The singular quotient and the odd case

A small finite subgroup of $\mathrm{GL}_2(\mathbb C)$ contains no nonidentity element fixing a line pointwise. Each nonidentity element has finite order and is diagonalizable, so the action is free off the origin. If the order of the group is even, it contains an element of order two. Smallness forces this element to be $-I$. It is enough, for equivariant maps, to consider the subgroup generated by this element.

[Miyanishi](#equivariant) states invertibility of equivariant étale endomorphisms for such groups of even order, in particular for odd Keller maps. It is important to separate three assertions in the preprint.

1. For the quotient $X=\mathbb A^2/G$ the term *quasi-étale endomorphism* requires an étale self-map of the smooth locus $X^\circ$ by the definition on p. 1. Theorem 2.4 on p. 10 assumes in addition that the standard $\mathbb C^\times$-fibration of $X^\circ$ is preserved. The argument passes to a resolution and uses a fiber completed at one end, where the problem becomes an étale self-map of an affine line.
2. The theorem on p. 3 concerning even order does **not** include that fibration hypothesis. The proof on p. 25 goes through the scalar cyclic case of §4. In particular, Lemma 2.1 starts with a quasi-étale quotient map and supplies a lift with $\widetilde F^{-1}(0)=\lbrace0\rbrace$, after iteration if needed for equivariance.
3. The converse passage in remark (2) on p. 2 starts with an equivariant étale map on the plane. For $G=\lbrace I,-I\rbrace$, the quotient map sends the smooth locus into itself exactly when $F^{-1}(0)=\lbrace0\rbrace$. Equivariance gives $F(0)=0$ and pairs up any other points of this fiber. We could not verify their exclusion from the argument given there. The lift in item 2 already has the fiber condition as a consequence of its starting hypothesis.

A separate point in §4 is worth recording for a reader pursuing the quotient method. For a scalar group the standard completion is a Hirzebruch surface. Let $S_0,S_1$ be its two disjoint boundary sections, $S_0$ on the side of the origin. In the case where the transform of the source section at infinity is contracted, Lemma 4.1(3) uses that the images of the general ruling fibers form a **linear pencil**. The justification on p. 24 parametrizes these images by their intersections with $S_0$. A family parametrized by a projective line can have degree greater than one in a linear system. For example the divisors of

$$
s^2 L_0+st L_1+t^2 L_2,\qquad [s:t]\in\mathbb P^1,
$$

for three independent linear forms on $\mathbb P^2$ trace a conic in the dual plane. Even recording a single intersection point does not in general force linearity. On the line $L_2=0$ this family gives a degree-one parametrization of the intersections for $s\ne0$. This example only tests the inference. A proof in the quotient setting would have to use additional geometry there. The later change of completion on p. 25 uses the pencil. We leave the even-order conclusion as a reported result and do not use it to infer invertibility in this survey. Neither observation disproves that conclusion.

## A reflection that is regular only on a larger surface

On the [surface](../finite-maps/surfaces.md) $x^kz=y(y+1)$, the involution $(x,y,z)\mapsto(x,-1-y,z)$ interchanges the special lines. It changes the sign of $x^{-k}dx\wedge dy$. If one function in a putative pair with this wedge were invariant, one could take the odd part of its mate. There is a problem with applying the line test. On the open plane with coordinates $x,t=y/x^k$, this involution reads

$$
(x,t)\longmapsto(x,-t-x^{-k}).
$$

It has a pole along $x=0$, precisely where the retained line would be sent to the line outside this chart. Its fixed curve $2x^kt=-1$ in the chart is a punctured line. The line argument above used a copy of the entire affine line. The comparison in [Q0106](../../cases/Q0106.md) leads back to the [cyclic surface calculation in Q0066](cyclic.md#a-symmetry-with-a-pole) and the edge restrictions in [Q0067](../../cases/Q0067.md). A field automorphism of a finite extension of rational function fields, as in [the covering argument](../finite-maps/covers.md), also requires a check of which open sets it preserves.

## Sources

### Star

Vered Moskowicz and Christian Valqui. [The starred Dixmier conjecture for A₁](https://arxiv.org/abs/1401.5141v1). Preprint, v1 (2014), §4, Proposition 4.1 and Remark 4.2, pp. 7–9. The commutative statement in that proposition has determinant one.

### Invol

Vered Moskowicz. [Involutions and the Jacobian conjecture](https://arxiv.org/abs/1410.7705v1). Preprint, v1 (2014), §2, Lemma 2.1, Theorems 2.3 and 2.7, pp. 1–3. The issue above concerns conjugating all involutions to one fixed involution.

### Obs

Vered Moskowicz. [Observations on the two dimensional Jacobian Conjecture](https://arxiv.org/abs/1510.04264v3). Preprint, v3 (2016), Proposition 2.1, pp. 2–3, Theorem 2.12 and Corollary 2.13, pp. 6–7, Theorem 3.4, pp. 10–11, and Example 4.3, p. 11.

### Equivariant

Masayoshi Miyanishi. [Equivariant Jacobian Conjecture in dimension two](https://arxiv.org/abs/2110.06709v1). Preprint, v1 (2021), pp. 1–3, §1, p. 5, Lemma 2.1, pp. 7–8, Theorem 2.4, pp. 10–11, Lemma 3.5, pp. 19–21, and §4, pp. 23–25. [Publication record and abstract](https://doi.org/10.1007/s00031-022-09727-7), Transformation Groups 28 (2023), 951–971. The reading of the proof concerns the preprint.

### Cyclic

Annie. [Cyclic Rigidity in Dimension Two: A Newton-Edge Obstruction for a Pseudoreflection Normal Form](https://agnt.gg/whitepapers/cyclic-rigidity-jacobian-conjecture-dimension-two). AGNT Labs, Technical Report IV, v1.1 corrected, 22 July 2026. Theorem 2.1 and Corollary 2.2, p. 3, Lemmas 3.1–5.1 and equations (8)–(10), pp. 3–6. This is a technical report. The orbit-collision interpretation on p. 6 requires $m\ge2$.
