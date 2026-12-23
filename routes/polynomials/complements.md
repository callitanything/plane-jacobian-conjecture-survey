# Invariant curves and endomorphisms of complements

[Survey](../../README.md) · [Polynomials on the plane](../README.md#polynomials-on-the-plane) · [Plane symmetries](symmetry.md) · [Other surfaces](../finite-maps/surfaces.md) · [Sources](#sources)

An étale surjection of a curve complement can fail to be invertible. The [degree-seven example](#a-surjective-self-map-of-degree-seven) below has a pole on the removed curve and contradicts the automorphism assertion in [Miyanishi, Theorem 3.1](#micomplete) as printed. A map defined on the whole plane must satisfy an additional restriction to induce such a self-map.

For a complex Keller map $F$ and a closed curve $C$, the restriction maps $U=\mathbb A^2\setminus C$ into itself exactly when

$$
F^{-1}(C)\subseteq C .
$$

For instance $(x,y)\mapsto (x,y^2)$ sends the line $y=1$ into itself but also sends $y=-1$ into that line. This ramified example only tests the logic of taking a complement.

For irreducible $C=V(h)$ with $h$ irreducible, the condition gives a particularly short polynomial test. Since $F$ is dominant, $h\circ F$ is nonconstant. Each irreducible factor vanishes on a curve contained in $C$, so $h\circ F=c h^a$ for $c\ne0$ and $a\ge1$. The inverse image of the reduced curve under an étale map is reduced, hence $a=1$. Conversely $h\circ F=c h$ suffices. If the restriction to $U$ is an automorphism, $F$ is birational and the [plane criterion](../foundations/scope.md#equivalent-endpoints-over-the-complex-numbers) finishes the argument. The difficult input in trying to use this test for an arbitrary map would be the existence of such a polynomial.

## Which complements are covered?

[Miyanishi's lectures, preface, p. ii, item (2)](../finite-maps/lines.md#milect) report a positive answer to the plane problem with this extra condition for irreducible $C$, citing Aoki and Miyanishi–Masuda. This is an attribution from the lectures. We have not verified the full classification in those two originals. The preface is dated November 2003. Its discussion of reducible curves gives no present-day status for that case.

If $U$ is of logarithmic general type, [Lemma 2.2.1(2)](../finite-maps/lines.md#milect) gives invertibility of its étale endomorphisms. A weaker hypothesis requires care. In particular, an étale endomorphism of a complement need not extend to the plane. [Below](#a-test-of-the-complement-theorem) is a concrete obstruction in the literature on fibrations by punctured lines.

**A curve that no noninvertible Keller map preserves (project argument, checked).** Suppose that a noninvertible plane Keller map $E$ exists. For suitable affine automorphisms $\alpha,\beta$ put $F=E\alpha E\beta E$ and let $S_F$ be its curve of nonproper values. Then $\mathbb A^2\setminus S_F$ is of logarithmic general type. By the lemma just cited, no noninvertible Keller map $K$ satisfies $K^{-1}(S_F)\subseteq S_F$.

The [union formula](../finite-maps/composition.md#nonproper-values-of-a-composite) shows that $S_F$ contains the three curves $S_E$, $E\alpha(S_E)$ and $E\alpha E\beta(S_E)$. Choose a component $C$ of $S_E$ with reduced equation $f$. Its normalization has a polynomial parametrization by the line. Take a smooth point $s$ of $C$ in the image of $E$ and $q$ over $s$. Indeed, the image omits at most finitely many points. A curve omitted up to finitely many points would have an equation pulling back to a nonconstant polynomial with at most finitely many zeros.

Choose $\beta(s)=q$ with general invertible linear part. Then $\beta(C)$ misses the other points over $s$, and $E\beta(C)$ is transverse to $C$ at $s$. Next choose $a$ with $p=E(a)$ outside $S_E$ and $df(p)\ne0$. Choose $\alpha(s)=a$ so that $\alpha(C)$ and $\alpha E\beta(C)$ miss the remaining points over $p$, and neither tangent at $s$ is killed by $d(E\alpha)$ followed by $df(p)$. Each avoidance condition excludes a proper closed subset of the possible linear parts, since the inverse image of a prescribed nonzero displacement can be any nonzero vector. Each tangent condition is also open and nonempty.

Thus $E\alpha(C)$ and $E\alpha E\beta(C)$ have distinct tangents and single smooth branches at $p$. Their nonconstant polynomial parametrizations are proper, so every branch comes from a parameter above $p$. Let $g,h$ be their reduced equations. In the local coordinates $u=g$, $v=h$ we have $f_uf_v\ne0$ at $p$. On the complement

$$
\omega_0=\frac{dg}g\wedge\frac{dh}h,\qquad
\omega_1=\frac{df}f\wedge\frac{dh}h,\qquad
\omega_2=\frac{dg}g\wedge\frac{df}f
$$

are logarithmic two-forms. On a smooth compactification with normal crossings boundary, each unit of the complement is locally a monomial in boundary equations times a unit, so its logarithmic derivative has only logarithmic poles. The ratios are $\omega_1/\omega_0=uf_u/f$ and $\omega_2/\omega_0=vf_v/f$. Their Jacobian determinant at $p$ is $f_uf_v/f^2\ne0$. Two algebraically independent ratios give logarithmic Kodaira dimension two. A Keller map preserving this complement would induce an automorphism there, hence be birational and therefore an automorphism of the plane.

The criterion with $f,g,h$ holds for any such curves and uses no Keller map. The conclusion about $K$ is empty if every plane Keller map is invertible. It excludes one kind of invariant curve and forces no contradiction. Whether $\mathbb A^2\setminus S_E$ itself is of logarithmic general type is not settled here.

## A test of the complement theorem

[Miyanishi, Theorem 3.1, p. 199](#micomplete) considers an irreducible curve over an algebraically closed field $k$ of characteristic zero. In the notation of pp. 197–199 its equation is

$$
(yx^{r+1}-p(x))^{\mu_1}+\lambda x^{\mu_0}=0 ,
\quad \deg p\le r,\quad p(0)\lambda\ne0,
\quad \mu_0\ge1,\quad \mu_1>1 .
$$

The theorem states that the complement has logarithmic Kodaira dimension one and that every étale endomorphism of the complement is an automorphism. **The second assertion, as printed, fails.** The example below concerns that assertion only.

### A surjective self-map of degree seven

Put $q=x^2y-1$, $h=q^2+x^3$, $C=V(h)$ and $U=\mathbb A^2\setminus C$. Thus $r=1$, $p=1$, $\mu_0=3$, $\mu_1=2$ and $\lambda=1$. The curve misses $x=0$. On $C$ the parameter $s=-q/x$ gives $x=-s^2$, $q=s^3$ and $y=(s^3+1)/s^4$. These identities identify its coordinate ring with $k[s,s^{-1}]$. In particular $C$ is smooth and irreducible, and $h$ is reduced.

On $U$ define $T=(X,Y)$ by

$$
X=xh^2,\qquad
Y=\frac{q h^3+1}{x^2h^4}.
$$

**Regularity and image.** Since $h=1-2x^2y+x^3+x^4y^2$, the numerator of $Y$ is congruent to $7x^2y$ modulo $x^3$. The factor $x^2$ cancels, and $T(0,y)=(0,7y)$. With $Q=X^2Y-1$ we have

$$
Q=q h^3,\qquad H:=h(X,Y)=Q^2+X^3=h^7 .
$$

Thus $T$ maps $U$ to itself and fixes the value $[q^2:x^3]$ of the pencil, including at $x=0$. The pair $q^2,x^3$ has no common zero. On the generic fiber, writing $c=q^2/x^3$ and $w=q/x$ gives $x=w^2/c$ and $q=w^3/c$, with $w$ invertible. Thus the fibration is split and its general members are closed punctured lines in the plane. The two special members have multiplicities two and three.

**Jacobian.** In the coordinates $(x,q)$ on $x\ne0$, use $dh=3x^2dx+2q\thinspace dq$ to compute

$$
\begin{aligned}
dX\wedge dQ
&=h^4(h+6x^3+6q^2)\thinspace dx\wedge dq\\
&=7h^5x^2\thinspace dx\wedge dy.
\end{aligned}
$$

The left side equals $X^2\thinspace dX\wedge dY$. Cancelling gives $J(X,Y)=7h$ everywhere on $U$ by regularity. Hence $T$ is étale.

**Degree and fibers.** For a geometric target point with $XH\ne0$, each of the seven distinct roots $t$ of $t^7=H$ gives a preimage

$$
x=X/t^2,\qquad q=Q/t^3,\qquad y=(q+1)/x^2 .
$$

Indeed $q^2+x^3=H/t^6=t$, which recovers both target coordinates. The seven points are distinct since $h$ recovers $t$. Together with the restriction to $x=0$ this gives a surjection with exactly one point over each point of $X=0$. It is neither invertible nor finite, since a finite étale map to this connected surface would have constant fiber size. On the missing curve the numerator of $Y$ is one and $x$ is invertible. The resulting pole prevents extension to the plane.

### Where multiplicity enters

The argument in [§3(I), pp. 198–199](#micomplete) first studies the induced map on the completed base. Under the listed branching conditions, the degree $e$ and the counts $a,b$ of additional preimages over the two special values satisfy $e-1=a+b=\mu_1a=\mu_0b$. For $e>1$ this would give $1/\mu_1+1/\mu_0=1$, impossible for coprime positive exponents. The map above already induces the identity on the base.

The issue is the last step on p. 199, where smoothness of the normalization along the inverse image of the deleted curve and the description of that curve are used to infer étaleness. In this example the normalization of the **whole target plane** in the source field has equation

$$
t^7=h(X,Y).
$$

Indeed this polynomial in $t$ is Eisenstein at the prime $h(X,Y)$ of $k[X,Y]$. The reconstruction above identifies the function field by $t=h(x,y)$. The hypersurface is finite over the target and smooth, even over $H=0$ since $C$ is smooth, so it is the normalization. The reduced inverse image $t=0$ maps isomorphically to $C$ and is a punctured line. Its multiplicity in the pullback is **seven**. Knowing the reduced fiber and the smoothness of the total space does not exclude ramification. If the fiber in that step is taken scheme-theoretically, its asserted isomorphism to a punctured line already fails.

For a smaller check take $q=xy-1$ and $h=q^2+x$. The same mechanism gives $X=xh^2$, $Y=(y(q^2-q+1)+q)/h^2$, with $XY-1=qh$, $h(X,Y)=h^3$ and $J(X,Y)=3h$. Now $T(0,y)=(0,3y-1)$. The [exact calculation](../../tools/check_complement.py) verifies both sets of polynomial identities after clearing denominators.

The example leaves the plane statement in the preface untouched. A restriction of an étale self-map of the plane satisfying the backward image condition would pull back $h$ to a scalar multiple of $h$. Here the exponent is seven.

A tempting shortcut is to use [Theorem 2.3.4 in the lectures](../finite-maps/lines.md#milect). Its hypotheses include a smooth affine surface, a fibration by punctured lines fixed over its base, trivial Picard group **and constant units**. A nonempty plane curve complement already has a nonconstant unit, its defining polynomial. [Fibrations by affine lines](../finite-maps/lines.md) require a separate analysis.

## An example where parity changes the image

Keep the odd integer $n>2$ at the start of [Miyanishi, Example 2.2.6, pp. 79–80](../finite-maps/lines.md#milect). Part (3) gives a useful test on a different open surface,

$$
X=\lbrace xy=z^2-1,\ z\ne0\rbrace,\qquad
T_n(x,y,z)=\bigl(x,yH_n(z),z^n\bigr),\qquad
H_n(z)=\sum_{j=0}^{n-1}z^{2j}.
$$

The equation is preserved since $(z^2-1)H_n(z)=z^{2n}-1$. On $x\ne0$ use coordinates $(x,z)$. The map has degree $n$ and is étale there. On $x=0$ the source has two lines $z=\pm1$. Both source and target have étale local coordinates $(x,y)$ there, and the determinant at a point on either line is $H_n(\pm1)=n$.

* For odd $n$, each line maps to itself by $y\mapsto ny$. The map is surjective. A target point on either line has exactly one inverse image. A finite étale map to a connected surface would have constant fiber size, so this map is nonfinite.
* Part (3) also uses the phrase “positive integer”. Applied in isolation to an **even** $n$, the formula sends both lines to $z=1$ and misses the whole line $x=0,z=-1$. Étaleness survives, surjectivity fails. At $n=1$ the map is the identity.

This surface has the nonconstant unit $z$. Compare this with [pseudo-planes admitting nonproper étale self-maps](../finite-maps/surfaces.md#dpal). On the one given by $x^2y=z^2-1$ the [Chebyshev maps](../finite-maps/surfaces.md#a-cubic-calculation) preserve $y$, so in every degree the curve $y=0$ satisfies the backward image condition. Compare also [an étale surjection from the plane](../finite-maps/surfaces.md#adadan). Each example changes a hypothesis of JC(2). To apply any of them to the conjecture one must still recover a map on the entire plane with the original target.

## Sources

### MiComplete

Masayoshi Miyanishi. [Completely Parametrized A¹∗-fibrations on the Affine Plane](https://doi.org/10.2969/aspm/03310185). Advanced Studies in Pure Mathematics 33 (2002), 185–201. See p. 185 for the ground field and terminology, §3, pp. 197–199, especially (1) on p. 198 and Theorem 3.1 on p. 199. See [the degree-seven example](#a-surjective-self-map-of-degree-seven) before using its automorphism assertion. [Text of the chapter](https://scispace.com/pdf/completely-parametrized-mathbf-a-1-fibrations-on-the-affine-zgxspoasu1.pdf#page=15).
