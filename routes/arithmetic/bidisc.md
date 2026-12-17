# A collision on a closed non-Archimedean bidisc

[Survey](../../README.md) · [Arithmetic and change of characteristic](../README.md#arithmetic-and-change-of-characteristic) · [Notation](../../guides/README.md) · [Sources](#sources)

The words *constant Jacobian* require a choice of coefficient ring. Three conditions are relevant on a closed bidisc.

| Assumption | Consequence or test |
| --- | --- |
| The pair fixes zero, lies in a Tate algebra for an ideal-adic topology and has determinant a **unit in that algebra**. | [Hamada, Kato and Komiya, TJC and Theorem 0.1](arithmetic.md#tate), relate invertibility for all such pairs to JC over the quotient ring, with Hausdorffness for the converse. |
| A **polynomial** pair over $\mathbb C_p$ has determinant in $\mathbb C_p^\times$. | Their Theorem 0.4 asks for a Tate algebra inverse in an equivalence involving all dimensions and almost all primes. There is also a [plane test at one prime](arithmetic.md). |
| The components are **algebraic over the rational function field**, analytic on the closed bidisc, and the determinant is a nonzero constant in the field. | Theorem 435 below gives a collision even in residue characteristic zero. On the integral model the determinant is a nonunit. |

This distinction persists after fixing the origin. Multiplying one output by the reciprocal determinant makes it one over the field, at the possible cost of leaving the closed bidisc.

## Which examples are defined on the whole bidisc?

[Vitushkin, §6, Example 1](#vitrational), gives

$$
(x^2y^6+2xy^2,\ xy^3+1/y).
$$

Direct differentiation gives $J=-2$. [Campbell, p. 11](../foundations/scope.md#campbellreal), notes that $(-3,-1)$ and $(1,1)$ both map to $(3,2)$. In residue characteristic zero the $y$ coordinates have distance $|2|=1$. Every closed disc containing them also contains zero, where the second component has a pole. This excludes using these formulas unchanged on such a bidisc.

In mixed characteristic with a primitive $p$-th root $\zeta$ and residue characteristic $p$, put $c=\zeta-1$. Then $0<|c|<1$ and the pair

$$
\big((1+cx)^p-1,\ y(1+cx)^{1-p}\big)
$$

is analytic on the closed bidisc, has determinant $pc$ and identifies $(0,0)$ with $(1,0)$. In residue characteristic zero no nonidentity root of unity can be this close to one, by the first term of the binomial expansion.

## An algebraic pair in every residue characteristic

**Theorem 435 ([Q0084](../../cases/Q0084.md)).** Let $L$ be complete of characteristic zero with a nontrivial non-Archimedean absolute value. For every sufficiently small $t\in L^\times$, the [polynomials](../polynomials/deformation.md#making-the-third-coefficient-different-on-two-components) $p,q,D$ of [(1193)–(1195)](../polynomials/deformation.md#making-the-third-coefficient-different-on-two-components) and [correction (1197)](../polynomials/deformation.md#a-correction-of-degree-five) define

$$
H(x,z)=\int_0^zD(x,v)\thinspace dv,\qquad
H(x,Y)=y,\qquad (P,Q)=(p(x,Y),q(x,Y)).
$$

Both components belong to $L\langle x,y\rangle$ with Gauss norm at most one, both have degree five over $L(x,y)$, and $J(P,Q)=-t^3/8$. Two distinct $L$-points of the closed unit bidisc have equal image. Subtracting the value at the origin gives a map whose formal inverse does not lie in $L\langle x,y\rangle^2$.

**Convergence.** The Gauss norm of a series is the supremum of the absolute values of its coefficients, which tend to zero with total degree in the Tate algebra. At $t=0$ all coefficients of the polynomials are integers and $H(x,z)=z$. Choose $|t|$ so small that $p,q$ have norm at most one, $H(x,z)-z$ has norm strictly less than one and $|t^3/8|<1$. The map

$$
Z\longmapsto y-(H(x,Z)-Z)
$$

contracts the closed unit ball in this complete algebra. Indeed $Z_1^j-Z_2^j$ is bounded there in norm by $\Vert Z_1-Z_2\Vert$. The fixed point $Y$ solves the equation and $D(x,Y)Y_y=1$. This proves the determinant identity and the norm bounds. The irreducibility argument in [Theorem 433](../polynomials/deformation.md#a-correction-of-degree-five) works over $L(x)$ at every such nonzero $t$.

**The two points converge.** First work before the correction, with variables $(x,z)$ for $p,q$. Near $(1,0)$ and $(-1,-2)$ solve $s^2=p$ analytically starting at $s=1$ when $t=0$, allowing $t$ to vary. The derivative in $s$ is nonzero, even over a field with $|2|<1$. The neighborhood may depend on the field. By [(1194)](../polynomials/deformation.md#making-the-third-coefficient-different-on-two-components) the quotient

$$
Z=t^{-3}(q-s^3+3ts/4)
$$

extends analytically there. At $t=0$ the pair $(p,Z)$ takes the value $(1,-1/32)$ at both centers and has determinant $-1/8$. Solve for these same values analytically in two disjoint neighborhoods inside the bidisc. Both uses of the implicit function theorem amount to inverting the linear part and shrinking the ball until the remaining terms are a contraction. In particular the solutions are defined over $L$ itself. On each branch $s=1$, hence $q=1-3t/4-t^3/32$. The bijection $(x,z)\mapsto(x,H(x,z))$ of the bidisc sends the two solutions to a collision for the corrected pair.

**The inverse.** Subtracting the value at zero preserves the norm bounds and the collision. A formal inverse with both components in the Tate algebra could be evaluated on this pair by Gauss-norm convergence. The composition agrees with the formal one since the inner series have zero constant terms. It would give a left inverse everywhere on the closed bidisc, which contradicts the collision.

In fact each individual component fails to belong to the Tate algebra for small enough $t$. At $t=0$ the corrected inputs still have coordinate differences of absolute value $|2|>0$ in both coordinates. By continuity both differences remain nonzero for sufficiently small $t$. Even one convergent component of the formal inverse would recover the corresponding input coordinate at both points.

The examples include $\mathbb C((t))$ with its $t$-adic norm and every $\mathbb Q_p$ with the parameter chosen separately for that prime. All finite truncations in the parameter are polynomials. [Theorem 436](../finite-maps/intersection.md) explains why rational expressions in these outputs cannot recover polynomiality.

## Counting problems near a torus

One can also use non-Archimedean analysis to count solutions near infinity. A count on every **nonempty** branch does not determine the number of such branches. This is the point of [Brzostowski and Krasiński, Propositions 2 and 3](#bkcount), analyzing an attempted plane proof. Under their conditions on pp. 4–5 the system (7) with one specified root has $|n_1-n_2|/k$ solutions on $|X|=|Y|=r>1$ provided one solution exists. Another choice yields none. Indeed Condition 3 gives a dominant monomial of degree $n_1'+n_2'>2-n$. Its absolute value there is $r^{n_1'+n_2'}$, larger than the required $r^{2-n}$. The exponent comparison is what matters in the displayed computation on p. 8. The [editors' correction](#cremonacorrection) records the failure of the proof via Proposition 2.3 of the original article.

A different distinction arises in [Achinger, Proposition 6.10](#achinger). For a finite-type affinoid rigid space over a complete discretely valued field of positive residue characteristic, an étale map to the polydisc implies the existence of a finite étale map to that polydisc. The conclusion allows changing the map. It gives no finiteness assertion about the map producing a particular collision.

## Sources

### VitRational

A. G. Vitushkin. [Evaluation of the Jacobian of a rational transformation of ℂ² and some applications](https://www.mathnet.ru/eng/mzm1169). Matematicheskie Zametki 66 (1999), 308–312, Russian text, §6, Examples 1, 3 and 4, pp. 311–312. [DOI](https://doi.org/10.4213/mzm1169).

### BKCount

Szymon Brzostowski and Tadeusz Krasiński. [A note on the paper “The Cremona problem in dimension 2” by Wolfgang Bartenwerfer](https://arxiv.org/abs/2306.03996v1). Version 1 (2023), Conditions 1–3, pp. 4–5, systems (6) and (7), Propositions 2 and 3, pp. 5–8. In the proof of Proposition 3 read the degree comparison as an inequality of powers of $r$ for absolute values.

### CremonaCorrection

Ralph Chill and Gabriele Nebe. [Correction to: The Cremona problem in dimension 2](https://doi.org/10.1007/s00013-023-01863-0). Archiv der Mathematik 120 (2023), 665–666, editorial correction concerning the proof of Proposition 2.3 and the main result.

### Achinger

Piotr Achinger. [Wild ramification and K(π,1) spaces](https://link.springer.com/article/10.1007/s00222-017-0733-5). Inventiones Mathematicae 210 (2017), 453–499, §6.6, Proposition 6.10.
