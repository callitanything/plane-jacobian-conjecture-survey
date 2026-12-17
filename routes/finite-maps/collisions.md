# When can two inputs have the same image?

[Survey](../../README.md) · [Collisions and finite maps](../README.md#collisions-and-finite-maps) · [Notation](../../guides/README.md) · [Sources](#sources)

For a complex Keller map the [injectivity criterion](../foundations/scope.md#equivalent-endpoints-over-the-complex-numbers) makes a pair of distinct inputs with the same image a complete witness against invertibility. A linearized test at either point cannot see the other point. A divided-difference determinant detects collisions on a finite fiber, while a local matrix test alone cannot establish global injectivity.

Write $F:\mathbb C^n\to\mathbb C^n$, $J(F)=\det DF=1$ unless specified otherwise. A **collision** is an ordered pair $(z,w)$ with $F(z)=F(w)$ and $z\ne w$.

## Averaging the derivative

The fundamental theorem of calculus gives

$$
\begin{aligned}
F(z+h)-F(z)&=M(z,h)h,\\
M(z,h)&=\int_0^1 DF(z+th)\thinspace dt .
\end{aligned}
$$

It is sufficient that every such average be invertible. See [Ponnusamy and Starkov, Theorem 4](#psinj) for a real convex domain. The complex formula follows by differentiating with respect to the real parameter $t$. It is enough to test what the matrix does to the particular vector $h\ne0$.

**A finite set of points on the line.** Suppose $\deg F\le d$, $d\ge2$. Put $r=d-1$. Choose complex numbers $t_1,\dots,t_r$, allowing repetition, so that

$$
\sum_{i=1}^r t_i^j=\frac{r}{j+1}\qquad(1\le j\le r).
$$

Newton's identities recursively determine the elementary symmetric functions from these power sums. Take the roots of the resulting monic polynomial. The equality also holds for $j=0$. Applying it to each entry of the derivative yields

$$
r M(z,h)=\sum_{i=1}^r DF(z+t_i h).
$$

For quadratics this is the midpoint identity. [Guo, de Bondt, Du and Sun, Proposition 2.2 and Corollary 2.3](#guosum) allow prescribed weights with no nonempty subsum zero. If every weighted sum at $d-1$ points has full column rank, the map is injective, even for a rectangular derivative. For a single line one can use the weaker test on the direction vector alone. Their Theorem 2.6 relates nonvanishing for **all** choices of points on that line to linear rectifiability, meaning that a linear combination of the output coordinates restricts to an affine function of degree one there. The special choice of sampling points above gives only the integral identity.

On the plane there is an important shortcut. As soon as one whole line has injective restriction, [Gwoździewicz's theorem](../curves/fibers.md#oneline) applies. Thus a hypothetical counterexample forces a collision on **every** source line. Injectivity is required only for the restriction, even if other points off that line might have the same image.

### Two uses of the line theorem

[Yan and de Bondt, Proposition 1.1](#ydb) take $F=F_0+F_1+F_d$ with just one nonlinear homogeneous degree $d$. Over $\mathbb C$, a collision at $sa,ta$ for $a\ne0$ and $s\ne t$ would give

$$
F_1(a)+\frac{s^d-t^d}{s-t}F_d(a)=0.
$$

Choose $b$ with $d b^{d-1}=(s^d-t^d)/(s-t)$. Then $DF(ba)a=0$ by homogeneity. Thus each line through the origin has injective restriction in any dimension. On the plane that already suffices for an inverse. With several nonlinear degrees, matching the coefficients separately would ask for a common $b$ satisfying several equations. A match of the vector sums could require less.

[Yang and Du](#ydline) use smoothness of the image of one line. Here is the link to injectivity over $\mathbb C$. The polynomial parametrization of an input line is nonconstant, hence finite onto its image since a nonconstant component already makes the parameter integral. The smooth projective model of that image has genus zero by the map from $\mathbb P^1$, and has exactly one point over infinity since the polynomial parametrization has only one pole location. Its affine normalization is therefore an affine line. The lifted parametrization has nowhere zero derivative because its composition with the normalization map is an immersion. It has degree one in characteristic zero. Consequently the restriction to any line is a normalization map. A smooth image implies injectivity.

## Divided differences at the two endpoints

For two vectors $z,w$, let $a_j=(w_1,\ldots,w_j,z_{j+1},\ldots,z_n)$ for $0\le j\le n$. Form the polynomial matrix $D(z,w)$ with entries

$$
D_{ij}(z,w)=\frac{F_i(a_{j-1})-F_i(a_j)}{z_j-w_j}.
$$

Write $B=\det D$. Then

$$
F(z)-F(w)=D(z,w)(z-w),\qquad B(z,z)=1.
$$

This is [McKean's Bézoutian](#mckean). Three tests on $B$ carry different information.

| Ring | What the test means |
| --- | --- |
| $\mathbb C[z,w]$ | $B=1$ is sufficient for invertibility. |
| $\mathbb C[z,w]/(F(z)-b,F(w)-b)$ | For a fixed $b$, constancy of the class says that the fiber has at most one point. The zero ring is allowed. |
| $R=\mathbb C[z,w]/(F(z)-F(w))$ | $B$ is the idempotent equal to one on the diagonal and zero on the collisions. Thus $B=1$ in $R$ is equivalent to invertibility. |

The middle assertion is [Theorem 1.3 and Lemma 4.5](#mckean) in the Keller setting. The forward implication has a more general finite-fiber version. Here the fixed fiber is finite and reduced by étaleness. An off-diagonal pair forces $B=0$ and every point of the diagonal gives $B=1$. This proves the assertion directly. Corollary 1.5 tests every $b$. In particular, knowing the reduced class at $b=0$ leaves other fibers to control.

For the last assertion, let $I=(z-w)$ in $R$. The adjugate identity gives $BI=0$, while $1-B\in I$. Hence $B^2=B$ and $I=(1-B)R$. The algebraic argument requires no reducedness. It works for any polynomial matrix giving the displayed factorization and having determinant one on the diagonal.

### One automorphism separates the tests

Use the two shears in [Guo et al., Remark 2.7](#guosum),

$$
F(x,y)=\bigl(x+(y+x^2)^2,\ y+x^2\bigr).
$$

From output $(P,Q)$ recover $x=P-Q^2$ and $y=Q-x^2$. Yet the different tests give the following results.

* On $(t,0)$ the restriction is $(t+t^4,t^2)$. No linear combination has degree one. It is injective.
* On the segment from $(0,0)$ to $(a,0)$ the averaged derivative has first row $(1+a^3,2a^2/3)$ and second row $(a,1)$. Its determinant is $1+a^3/3$. This can vanish.
* For the specified order of the two divided differences, direct expansion gives

$$
B=1+(z_1+w_1)(z_2-w_2+z_1^2-w_1^2).
$$

This polynomial is nonconstant, although its class in $R$ is one. [McKean, Example 4.11](#mckean) exhibits the same distinction for a three-variable map of cubic linear type. Thus a proof that demands constancy before reduction already fails on automorphisms in the plane.

### Why checking an arbitrary number of derivatives at the identity can miss the collision

Normalize $F(0)=0$, $DF(0)=I$ and write $F_t(x)=t^{-1}F(tx)$, with the polynomial extension $F_0(x)=x$. In

$$
R_t=\mathbb C[t,z,w]/(F_t(z)-F_t(w))
$$

put $e=1-B_t$ using the corresponding determinant. The calculation in [Q0120](../../cases/Q0120.md) gives

$$
eR_t=\bigcap_{j\ge1} t^jR_t.
$$

Indeed $e\in tR_t$ by specialization and $e=e^j$ for all positive $j$. Conversely the intersection maps to zero in the diagonal quotient $\mathbb C[t,z]$, whose kernel is $eR_t$. In fact $t$ is a unit on the factor with identity $e$, since $e=ta$ implies $e=t(ea)$. The common kernel of all finite truncations at $t=0$ is precisely the factor on which a collision could live. This differs from imposing a degree bound on an [actual inverse](../inversion/inversion.md).

## Choosing a distinguished collision

A different approach picks a collision where an additional differential equation holds. For a local biholomorphism of $\mathbb C^n$, [Xavier, Theorem 3.1](#xmin) shows that injectivity is equivalent to the origin being the only solution of

$$
F(z)=F(w),\qquad z+\bigl(DF(w)^{-1}DF(z)\bigr)^\ast w=0.
$$

Here $\ast$ means conjugate transpose. If there is any collision, the set of all collisions is closed in the Euclidean topology since local injectivity prevents a limit on the diagonal. Minimize $\lVert z\rVert^2+\lVert w\rVert^2$ on this nonempty closed set. Near the minimum $w$ is a holomorphic function of $z$ with derivative $DF(w)^{-1}DF(z)$. Stationarity in all real directions gives the second equation. On the diagonal this equation forces $2z=0$.

Theorem 3.2 applies this to polynomial maps of determinant one. The conjugations are essential for the minimization. These are real equations in twice as many scalar coordinates per point. A real local diffeomorphism has the corresponding transpose equation. In converting (1.1) on p. 1620 into polynomial equations with an auxiliary variable $v$, take $DF(z)^T v=z$ and $DF(w)^T v=-w$. In (1.2) as printed the first derivative matrix occurs twice, which would instead force $z=-w$. The argument above uses (3.1).

## The displacement of the two points on the plane

The equations used so far make sense in all dimensions. The following argument in [Q0116](../../cases/Q0116.md), Lemma 738 and Theorems 739 and 741, uses the dimension twice. A pair of points with the same image preserves an area form. The zero set of a nonzero binary form in the space of directions is finite.

**Project result.** Suppose that the complex plane Keller map $F=(P,Q)$ has a collision. On each irreducible component $X$ of the collision variety, the map $h(z,w)=w-z$ is dominant. Only finitely many values have a positive-dimensional fiber. Its finite limits as $z$ escapes to infinity form a nonempty union of finitely many affine lines. At least one passes through zero, and every direction of such a line is a zero of the top homogeneous part $P_m$ of $P$.

The component $X$ is closed by the determinant test. It is a smooth surface and both projections to the input plane are étale, by base change from $F$. In particular they are dominant. With $z=(x,y)$ and $h=(u,v)$, equality of the two pullbacks of the area form gives

$$
dx\wedge dv+du\wedge dy+du\wedge dv=0. \qquad\text{(1982)}
$$

**Escape with bounded difference.** Suppose $z$ escapes in direction $[1:\theta_0]$ and $h$ stays bounded. Linear coordinates can always arrange this chart. Write $z=(r,r\theta)$. If $P_m(1,\theta_0)\ne0$, the function $p(\rho,\theta)=\rho^mP(1/\rho,\theta/\rho)$ is a holomorphic unit near $(0,\theta_0)$. Choose one root branch there and put

$$
\tau=r^{-1}p(r^{-1},\theta)^{-1/m},\qquad P=\tau^{-m}.
$$

The two points have $\tau$-coordinates whose ratio tends to one. That ratio is an $m$-th root of unity, hence is eventually one. Writing $r=\tau^{-1}U(\tau,\theta)$ with $U$ a unit, the equation $dP\wedge dQ=c r\thinspace dr\wedge d\theta$ for the new constant determinant $c$ gives

$$
\partial_\theta Q=-\frac{c}{m}\tau^{m+1}r\thinspace\partial_\tau r
=\tau^{m-2}V(\tau,\theta)
$$

with $V$ another holomorphic unit. Integrating $V$ in $\theta$ from $\theta_0$ gives a regular local coordinate together with $\tau$. It has the same value at both points since $\tau,Q$ agree. This contradicts their distinctness, so $P_m(1,\theta_0)=0$.

**Why the image cannot be a curve.** Constant nonzero displacement would make $F$ periodic under translation on a dense open set, hence on the whole plane, contrary to finite fibers. If the image closure were a curve, take a general smooth image point $d$ with tangent direction $a=(a_1,a_2)$. At a general point of a fiber curve, evaluate (1982) on a tangent to the fiber and on a lift of $a$, available by generic smoothness. It says that $a_2 x-a_1 y$ has zero differential along the fiber. It is constant on that irreducible curve in characteristic zero.

The first projection is quasi-finite, so this gives a dense set on a line of direction $a$ where $F(z+d)=F(z)$. The equality extends to the whole line. Escape along it forces $P_m(a)=0$. Thus the general tangent direction of the irreducible image curve lies in a finite set and is fixed. A linear form $\ell$ annihilating $a$ is constant on this curve, say $\ell(d)=b$. If $b=0$, translation by $d$ preserves the line and gives infinitely many points in a fiber. If $b\ne0$, iterate the correspondence $X$ a prescribed finite number of times. Both projections are dominant and open, so the starting points admitting each such chain contain a dense open set. All points in the chain have the same image and their $\ell$-values increase by $b$ at each step. Choose more steps than the generic degree and a starting point above a general target. This is impossible.

It follows that $h$ is dominant and generically finite. Over a nonempty open it is finite. Any curve in a fiber must therefore be a component of the complement of the inverse image of that open in $X$. There are only finitely many.

**Why the finite limits lie on lines.** Normalize the closure of the graph $(z,h)$ in $\mathbb P^2_z\times\mathbb A^2_h$. Projection to the second factor is proper and onto. The boundary is the support of the pullback of the line at infinity, and its image is exactly the set of finite limits in question. Indeed the original graph is Euclidean dense in its complex algebraic closure, so every boundary point gives a limit. Conversely, for an escaping sequence with a finite limiting displacement one can pass to a convergent subsequence of the first coordinates in the compact projective plane. The resulting point lifts to the normalization. The restriction of the projection to the boundary has finite fibers since the possible directions of $z$ are finite and normalization is finite. Thus every boundary curve maps to a curve. The fiber over zero is nonempty and belongs entirely to the boundary.

At a general point of one boundary curve $E$, take the direction of $z$ to be $[1:0]$, let $t=0$ define $E$, and let $x$ have pole order $r>0$. The pole order of $y$ is smaller. Multiply (1982) by $t^{r+1}$ and reduce its coefficient in regular local coordinates modulo $t$. Only the leading pole of $dx$ survives, giving

$$
-r(t^r x)|_E\thinspace dt\wedge dv=0
\quad\text{in the ambient cotangent space along }E.
$$

Thus $v$ is constant on $E$. Its closed curve image in the displacement plane is the whole line with that value of $v$. These are lines of nonproperness for $h$ on $X$. They must be distinguished from the [nonproper values](../curves/boundary.md) of $F$ on the plane.

## The remaining issue with parallel lines

For a general direction, a polynomial choice of two distinct points on **each** parallel source line, giving a collision, is impossible. The difference in the line parameters would be a polynomial in the intercept without a zero, hence constant. The resulting pairs have irreducible closure of dimension one since they come from an affine line and recover its intercept. This gives a curve in a fiber of $h$ on one component. There are only finitely many components, so one can exclude the finitely many exceptional displacement directions of all of them. It leaves open a multivalued choice of points.

[Q0119](../../cases/Q0119.md), Theorem 818, treats the related projection to **two** intercepts. Write $L=\deg G(F)$ for the equation $G=0$ of the image of a general source line. For a general slope $a$ the projection

$$
((x,y),(x',y'))\longmapsto (s,t)=(y-ax,y'-ax')
$$

on the full collision variety has finite fibers for all $(s,t)$. For odd $L$ it is finite flat of rank $L-1$. For even $L$ a closure in the two projective line parameters is finite flat of rank $L-2$. In the latter case the affine count can drop along $s+t=c_a$ because of a boundary point. Counts are by length. Restricting to $s=t$ would have to produce at least one pair for **every** $s$ in a counterexample. Neither the dominance statement nor a generic intersection count forces an empty fiber.

## Iteration and centers

[Poonen's interpolation theorem](#pooneniter) concerns a self-map over a complete nonarchimedean field with $\lvert p\rvert=1/p$. Coefficientwise closeness to the identity modulo $p^c$, $c>1/(p-1)$, lets repeated applications of $h\mapsto h\circ f-h$ compensate for factorial denominators. It gives an analytic interpolation of the iterates.

[Q0117](../../cases/Q0117.md) uses a different consequence of closeness. Its substitution acts on a field of Puiseux series with residue characteristic zero. The argument first has to place two purportedly equal centers in the same valued field and make the substitution iterable. A nonzero leading displacement would then grow by the integer multiplier under iteration, while the field extension over the fixed outputs is finite. There is no need for analytic interpolation. The cylinder construction in that case uses a **two-dimensional germ**, which cannot be replaced by agreement at a collection of points on a single curve.

## Sources

### PSInj

Saminathan Ponnusamy and Victor V. Starkov. [The Jacobian conjecture and injectivity conditions](https://arxiv.org/abs/1705.10921v1). Preprint, v1 (2017), §2, Theorem 4 and proof on p. 3, over a real convex domain.

### GuoSum

Hongbo Guo, Michiel de Bondt, Xiankun Du and Xiaosong Sun. [Polynomial maps with invertible sums of Jacobian matrices and of directional derivatives](https://arxiv.org/abs/1106.0792v1). Preprint, v1 (2011), Lemma 2.1 and Proposition 2.2, pp. 2–5, Corollary 2.3, Theorem 2.6 and Remark 2.7, pp. 5–7. See also Remark 2.10 and the subsequent lemma on p. 8 for equal weights.

### YDB

Dan Yan and Michiel de Bondt. [Some remarks on the Jacobian conjecture and polynomial endomorphisms](https://arxiv.org/abs/1203.3609v1). Preprint, v1 (2012), Proposition 1.1, pp. 2–3. The source allows arbitrary fields with $d$ invertible.

### YDLine

Hang Yang and Xiankun Du. [Polynomial maps in two variables with smoothness on one line](https://doi.org/10.1080/00927872.2017.1347667). Communications in Algebra 46 (2018), 1534–1538. Only the publisher's abstract for the stated smoothness criterion was available. The normalization argument above is given separately.

### McKean

Stephen McKean. [Bézoutians and injectivity of polynomial maps](https://arxiv.org/abs/2005.09797v3). Preprint, v3 (2022), Definitions 1.1–1.2, Theorem 1.3, Corollaries 1.5–1.6, pp. 1–2, Propositions 2.2–2.3, p. 3, Lemma 4.5, p. 6 and Example 4.11, pp. 7–8.

### XMin

Frederico Xavier. [An algebraic characterization of entire polynomial diffeomorphisms](https://doi.org/10.1007/s40863-024-00414-x). São Paulo Journal of Mathematical Sciences 18 (2024), 1619–1627. Theorem 1.1, Corollary 1.2 and Remark 1.3 on p. 1620, Theorems 3.1–3.2 and Remark 3.3 on pp. 1624–1625.

### PoonenIter

Bjorn Poonen. [p-adic interpolation of iterates](https://arxiv.org/abs/1307.5887v1). Version 1 (2013), Theorem 1 and its proof, pp. 1–2.
