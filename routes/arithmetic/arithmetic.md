# Integral points, radii and the lost part of a fiber

[Survey](../../README.md) · [Arithmetic and change of characteristic](../README.md#arithmetic-and-change-of-characteristic) · [Notation](../../guides/README.md) · [Sources](#sources)

How much of a complex collision would be visible to arithmetic? A collision can be defined over a number field. It can disappear on all integral points of a local ring, even on all infinitesimal neighborhoods of the special fiber. Conversely, finding just **two** integral points on a curve, with the right universal quantifier, would prove the plane conjecture over a number field.

## Moving a collision

Suppose a Keller map fails to be invertible in characteristic zero. Work over the complex numbers and use the [injectivity criterion](../foundations/scope.md#equivalent-endpoints-over-the-complex-numbers). By affine changes put the two points at $0$ and $e_1$, their image at $0$, and the derivative at the origin equal to the identity. At a fixed degree bound, these conditions and $\det DF=1$ are finitely many polynomial equations over $\mathbb Q$. The Nullstellensatz gives a solution over $\overline{\mathbb Q}$. Its coefficients lie in some number field $K$.

This argument from [Connell and van den Dries, §4](#connellvd) keeps the number of variables. Writing coordinates in a basis of $K$ over $\mathbb Q$ multiplies that number by $[K:\mathbb Q]$. Hence an argument restricted to rational coefficients in two variables needs a further step. Even fixing an auxiliary property of the original collision requires checking that it survives this passage.

## How two points become infinitely many

Fix a number field $K$, with integers $\mathcal O_K$. [Chau, Theorem 1](#chauintegral) proves the equivalence of the following statements.

* Every Keller pair over $K$ has a polynomial inverse over $K$.
* For **every** $P,Q\in\mathcal O_K[x,y]$ with $J(P,Q)=1$, the curve $P=0$ has at least two $\mathcal O_K$-points.

If the inverse exists, it is integral. Translate the constant term of the map away and solve for the inverse by degree using the inverse of the linear part, whose determinant is one. The line $u=0$ supplies infinitely many points.

For the other direction, normalizing over $K$ and replacing $F(X)$ by $r^{-1}F(rX)$ for a suitable nonzero integer $r$ clears denominators in degrees at least two. Now take any integral value $c$. Apply the second statement to $(P-c,Q)$ to find a point $a$ above $c$ for $P$. If the integral points on $P=c$ formed a finite set, apply the statement again to

$$
F_r(X)=\frac{F(a+rX)-F(a)}{r}.
$$

For $r$ sufficiently large, no nonzero difference of two points of this finite set is in $r\mathcal O_K^2$. One can see this by taking the norm of one nonzero coordinate of each difference. Thus the first coordinate of $F_r$ vanishes at just one integral point, a contradiction. This proves infinitude on every integral fiber of $P$. **Two points for one fixed pair would not run this argument.**

### Why the topology of the fiber matters

[Chau, Theorem 2](#chauintegral) needs infinitude on just one fiber outside the exceptional set of the fibration. Such a fiber is smooth and connected. By Siegel's theorem in its number field form, as stated in [Zannier, §1.2](#zannier), the smooth completion has genus zero and at most two points are missing. Local triviality gives the same topological type on infinitely many fibers.

The last quantifier is in [Drużkowski's theorem, part 2](#druzgeometry). Suppose infinitely many fibers have at most two branches at infinity. Choose such a fiber of $P$ which is irreducible, over which the target line avoids the finite complement of the image, and on which $Q$ has the general degree $N$. Complete the fiber to a smooth curve and extend $Q$ to a map to the projective line. All ramification lies at the missing points because $J(P,Q)=1$. If $N>1$, Riemann–Hurwitz requires total ramification at least $2N-2$.

* Two poles contribute $N-2$ altogether. A single puncture, necessarily a pole, contributes $N-1$.
* With one pole and one puncture over a finite value, that value is attained also on the affine curve. The second contribution is at most $N-2$, giving at most $2N-3$ in all.

Neither supplies enough ramification. Thus $N=1$, which [suffices](../foundations/scope.md#equivalent-endpoints-over-the-complex-numbers). The use of a general fiber prevents an inference about the degree of $F$ from the degree on a special component.

### A line through the origin

In any fixed dimension $n>1$, [Chau, Theorem A](#chaudiagonal) formulates the condition for all integral determinant-one maps fixing the origin. The curve

$$
F_1(X)=\cdots=F_n(X)
$$

must have a **nonzero** integral point. The Main Lemma in that paper treats inverse images of general lines. For a noninvertible map they are irreducible and have more than two punctures, so Siegel gives finiteness. One arranges a line through an integral image outside the exceptional locus, takes this image to zero, sends the direction to the diagonal and uses the dilation above. Theorem B, about a special mixed-degree form, allows a change of dimension.

One detail about the integral change of direction is worth making explicit. The induction on p. 6 uses a greatest common divisor. An ideal generated by two integers of $K$ need not be principal. For the needed choice of a general direction one can work on the chart $v_1=1$ in the projective space of directions. The good lines form a set containing a nonempty open subset there. Pick $(1,v_2,\ldots,v_n)$ in it with integral entries by Zariski density. The elementary changes $Y_i\mapsto Y_i+(1-v_i)Y_1$ for $i>1$ send this vector to the diagonal and have determinant one. This argument concerns the choice of a line, without asserting a greatest common divisor for arbitrary coordinates.

## What discreteness gives along a line

Take $F\in\mathbb Z[x,y]^2$ with $J(P,Q)=1$ and $a\in\mathbb Z[i]^2$. In [Chau, Proposition 1](#chaugaussian), if $F$ is noninvertible, **each** coordinate line through $F(a)$ meets $S_F$ at distance at most one from $F(a)$.

Indeed, if a disc of radius greater than one along this line misses $S_F$, lift it through $a$ by the finite covering off $S_F$. The two series of the lift have Gaussian integer coefficients because the linear part has determinant one. Their coefficients tend to zero and thus vanish eventually. A polynomial section of the line results. The [one-line criterion](../curves/fibers.md#oneline) makes $F$ invertible. Chau's Lemma 2 obtains a bound, uniform in $c\in\mathbb Z[i]$, on the number of Gaussian integer points with $P=c$ for a hypothetical noninvertible pair. Here the line estimate confines the second coordinates of the images to a bounded number of unit discs, since [a line cannot be a component of the nonproperness set](../curves/boundary.md#chau07).

[Peretz, Theorems 3.11–3.12](#peretzlattice) gives a complementary restriction. The images of a sequence of distinct points of $(m^{-1}\mathbb Z)^n$ under an integral étale map tend to infinity in norm for fixed $m>0$. In a bounded region the denominators divide $m^{\deg F}$, so only finitely many images are available. Each has finite fiber. This says nothing about denominators tending to infinity along an asymptotic path.

### A bound using branch values

The following comparison in [Q0077](../../cases/Q0077.md) uses an integral point on **any** fiber. Take $P,Q\in\mathcal O_K[x,y]$, with $J(P,Q)=1$. Suppose $F$ is noninvertible. On the smooth completion $Y$ of the component of $P=P(a)$ through $a\in\mathcal O_K^2$, let

$$
T=Q-Q(a),\qquad n=[K(Y):K(T)].
$$

The component is smooth with a rational point and geometrically integral. Assume $n>1$. Let $A$ be the set of **nonzero finite** branch values of $T$, and $b=\lvert A\rvert$. This set is nonempty. A connected degree $n$ cover branched only over zero and infinity would be totally ramified there by Riemann–Hurwitz, whereas $a$ is unramified. All the branch points lie outside the affine curve. Therefore $F(a)+(0,\alpha)\in S_F$ for $\alpha\in A$.

Use absolute values extending the usual ones on $\mathbb Q$. Write $w_v=[K_v:\mathbb Q_{v_0}]/[K:\mathbb Q]$ for $v$ over $v_0$. [Theorem 389 with all finite-place factors](radius.md#the-finite-places-in-the-product-bound) also applies to nonintegral data. Its integral case gives

$$
\delta_v=\min_{\alpha\in A}|\alpha|_v,\qquad
\prod_{v\mid\infty}\delta_v^{w_v}\ \le\ 4^{-1/b}.
$$

The bound is on a weighted geometric mean. The set $A$ is Galois invariant. For a single archimedean place this strengthens the unit bound whenever the component has degree greater than one.

**Mechanism.** Choose a primitive element $f$ for $K(Y)/K(T)$, multiply by a nonzero polynomial in $T$ to clear its poles over finite values, and expand on the branch at $a$. The resulting function is regular on the affine component, so it is a polynomial in $x,y$ with coefficients in $K$. Multiply by a fixed integer to clear these coefficients. Inverting $F$ at $a$ by degrees now gives $f=\sum a_jT^j$ with $a_j\in\mathcal O_K$. Form the Hankel determinants

$$
H_l=\det(a_{i+j})_{0\le i,j\lt l}.
$$

Infinitely many are nonzero. Otherwise let $m$ be the last nonzero index, allowing $H_0=1$. With $L(X^j)=a_j$, choose the monic polynomial $B$ of degree $m$ with $L(X^iB)=0$ for $i<m$. If $r\ge m$ is the first index with $L(X^rB)\ne0$, compute $H_{r+1}$ in the basis of monomials of degree below $m$ followed by $B,XB,\ldots,X^{r-m}B$. The blocks are orthogonal and the second block is zero before its nonzero antidiagonal. This contradicts the choice of $m$. The resulting recurrence would make $f$ rational.

At each archimedean place slit a large disc radially outwards from radius $\delta_v$ in each direction of $A$. The chosen branch continues there. Even if zero is a branch value on other sheets, the loop around zero fixes this sheet. Write $\phi$ for the conformal map to the unit disc fixing zero with positive derivative $c$ there. [Dubinin's corollary](#dubinin) bounds $c$ from above by the value for equally spaced slits, adding directions first if some coincide. As the outer radius tends to infinity this last derivative tends to $4^{-1/b}/\delta_v$. Indeed the inverse map for the limiting symmetric domain is, up to rotations,

$$
\xi\longmapsto \delta_v\thinspace4^{1/b}\xi(1+\xi^b)^{-2/b}.
$$

In the Cauchy integral for $a_{i+j}$ change the monomial basis in both indices. Use the principal part of $(c/\phi(T))^j$ for $j>0$ and $1$ for $j=0$. These are monic polynomials in $1/T$. On $|\phi|=r'$ their sizes are bounded by $C(r,r')(c/r)^j$ by integrating on $|\phi|=r<r'<1$. The determinant thus has size at most $l!\thinspace C_1^l(c/r)^{l(l-1)}$. Let $l$ grow, then $r$ tend to one with $r'>r$, then let the disc grow. This bounds $\limsup_l |H_l|_v^{1/l^2}$ by $4^{-1/b}/\delta_v$. Nonzero integral determinants have absolute norm at least one. Multiplying gives the stated estimate.

Compare [Dimitrov, Theorems 3, 4 and 7](#dimitrov), where the slit estimate enters a rationality test. A small branch value is a necessary consequence here. The argument supplies no reason why the branch values of a hypothetical map could not satisfy it.

## Three local questions

[Van den Essen and Lipton, Theorem 6](#lipton), use the condition that reducing a determinant-one polynomial map over $\mathbb Z_p$ gives a **nonzero function** on $\mathbb F_p^n$. The test is for all maps and dimensions and almost all primes. An arbitrary tuple of polynomials over the residue field need not lift with the required Jacobian. Also, a nonzero polynomial over $\mathbb F_p$ can induce the zero function.

[Hamada, Kato and Komiya, Theorem 0.4](#tate), use a two-sided inverse with coefficients in the Tate algebra over $\mathbb C_p$, for every dimension and all but finitely many primes in each dimension. Both papers address a conjecture in all dimensions. Its failure in [dimension three](../foundations/scope.md#a-genuine-polynomial-collision-in-three-variables) leaves a separate question about the plane.

### Convergence on a closed bidisc

For the fixed-dimension test in [Q0041](../../cases/Q0041.md), fix **one** prime $p$. For every polynomial pair over $\mathbb C_p$ fixing zero with coefficients of absolute value at most one and determinant a **nonzero constant**, require the coefficients of the formal inverse to tend to zero with total degree. This is equivalent to JC(2).

A polynomial inverse meets the requirement. Conversely, embed a number field collision normalized at $0,e_1$ into $\mathbb C_p$ and multiply both outputs by a small nonzero scalar. The input polynomials to be substituted into the inverse now have Gauss norm at most one. Hence the substitution converges in the Tate algebra, and agrees with formal substitution since the constant terms vanish. The identity on the closed bidisc contradicts the collision. The scalar can make the determinant a nonunit. Requiring a unit determinant would change the test. The [closed bidisc example](bidisc.md) isolates the roles of integrality and polynomiality.

For an odd prime the map $H$ in the [three-variable example](../foundations/scope.md#a-genuine-polynomial-collision-in-three-variables) has an integral formal inverse at zero. It converges on the open unit polydisc. The displayed collision sits in the closed polydisc. Integrality of the coefficients has not given decay.

### Finiteness of the zero fiber

Let $R$ be a complete discrete valuation ring of characteristic zero with uniformizer $\pi$ and fraction field $L$. [Mendson, Theorem 10](#mendson), asserts finiteness as an $R$-module of

$$
A=R[X_1,\ldots,X_n]/(F_1,\ldots,F_n)
$$

for every determinant-one tuple. The proof uses the Jacobson property for $R$, although the intersection of the maximal ideals over $(0)$ is $(\pi)$. More decisively, the assertion itself fails for $n=3$.

Take [the explicit map](../foundations/scope.md#afp) $H$, $a=(0,0,-1/4)$, $b=(1,-3/2,13/2)$ and $s=32\pi$. Set

$$
\begin{aligned}
F(X)&=D H(a)^{-1}\frac{H(a+sX)-H(a)}{s},\\
D H(a)^{-1}&=
\begin{pmatrix}
0&0&1/2\\
0&1&3/8\\
1&0&0
\end{pmatrix}.
\end{aligned}
$$

Translation gives coefficients in $\frac14\mathbb Z$ since $H$ is linear in $z$. The matrix gives denominators dividing $32$. Terms of degree $j\ge2$ acquire a factor $s^{j-1}$. Thus $F(0)=0$, $DF(0)=I_3$, $\det DF=1$ and $F\equiv X\bmod\pi$, even at residue characteristic two. But $(b-a)/s$ is a zero whose first coordinate $1/s$ is outside $R$. Evaluation there contradicts integrality of a finite $R$-algebra over the integrally closed ring $R$. The [calculation](../../tools/check_collision.py) works with an indeterminate in place of $\pi$. This invalidates the finiteness input to the proof of Theorem 11 in that edition. The truth of the equivalence in Theorem 11 is a separate question.

### What completion forgets

For any $F$ fixing zero and congruent to $X$ modulo $\pi$, let $I$ be the ideal of the images of the variables in $A$. Then $I=\pi I$ since $X_i-F_i\in\pi(X_1,\ldots,X_n)$. Evaluation at zero gives

$$
A=R\oplus I\quad\text{as modules},\qquad
\bigcap_{j\ge1}\pi^j A=I,\qquad
A/\pi^j A\simeq R/\pi^j R.
$$

Thus $A$ is separated for the $\pi$-adic topology exactly when $I=0$. This is also equivalent to finiteness by Nakayama's lemma. In the example every finite quotient agrees with the one for the identity map, yet $I\ne0$. Compare the dilation in [Connell and van den Dries, §4.3](#connellvd).

**Plane test.** Fix $p$ and allow $R$ to be the integers of **every finite extension** of $\mathbb Q_p$. Require this separatedness for every determinant-one pair over $R$ fixing zero, tangent to the identity and congruent to the identity modulo $\pi$. This too is equivalent to JC(2). A polynomial inverse over $L$ is integral by the degree recursion, giving $A=R$. Conversely a normalized number field collision embeds in some such $L$. Dilate by $s=\pi^m$ with $m$ large enough to put every nonlinear coefficient in $\pi R$. The zero $e_1/s$ forces $I\ne0$. The remaining problem is to decide whether the plane can support this extra part of the fiber.

## Sources

### ConnellVD

E. Connell and L. van den Dries. [Injective polynomial maps and the Jacobian conjecture](https://doi.org/10.1016/0022-4049%2883%2990094-4). Journal of Pure and Applied Algebra 28 (1983), 235–239, §§4.1–4.3 on pp. 238–239.

### ChauIntegral

Nguyen Van Chau. [Integral points on plane curves and Plane Jacobian Conjecture over number fields](https://arxiv.org/abs/1709.03664v2). Preprint, v2 (2017), Theorems 1 and 2, Remark 3 and §§2–3, pp. 1–3.

### Zannier

Umberto Zannier. [Integral points on curves (f(X) − f(Y))/(X − Y)](https://doi.org/10.1007/s00209-022-03030-7). Mathematische Zeitschrift 301 (2022), 3609–3616, §1.2 for the form of Siegel's theorem used here.

### DruzGeometry

Ludwik M. Drużkowski. [A geometric approach to the Jacobian Conjecture in ℂ²](https://doi.org/10.4064/ap-55-1-95-101). Annales Polonici Mathematici 55 (1991), 95–101, §2, theorem, part 2 and its proof on pp. 98–99.

### ChauDiagonal

Nguyen Van Chau. [Jacobian conjecture as a problem on integral points on affine curves](https://arxiv.org/abs/1712.02113v3). Preprint, v3 (2020), Theorems A and B on p. 1, Main Lemma in §2, Theorem A′ and Claim 1 in §3, pp. 2–6. For [the comparison of pole counts](../elliptic/valuation.md#three-counts-in-the-literature) see Main Lemma (b) and Assertion 3 on pp. 2 and 5–6.

### ChauGaussian

Nguyen Van Chau. [Integer points on a curve and the plane Jacobian problem](https://arxiv.org/abs/math/0507405v1). Preprint, v1 (2005), Theorem 1, Lemma 1 and its plane application, Proposition 1 and Lemma 2, pp. 1–6.

### PeretzLattice

Ronen Peretz. [Some arithmetical aspects of the two dimensional Jacobian Conjecture](https://arxiv.org/abs/2610.02961v2). Preprint, v2 (2026), Theorems 3.11–3.12 and Remarks 3.13–3.14, pp. 12–13.

### Dubinin

V. N. Dubinin. [On the change in harmonic measure under symmetrization](https://www.mathnet.ru/eng/sm2051). Mathematics of the USSR-Sbornik 52 (1985), 267–273, corollary to Theorem 1 on p. 270 in the English translation. [English translation DOI](https://doi.org/10.1070/sm1985v052n01abeh002888).

### Dimitrov

Vesselin Dimitrov. [A proof of the Schinzel-Zassenhaus conjecture on polynomials](https://arxiv.org/abs/1912.12545v1). Preprint, v1 (2019), Theorems 3 and 4, pp. 12–14, Theorem 7 and proof on pp. 19–21. The determinant argument above specifies the number field weights separately.

### Lipton

Arno van den Essen and Richard J. Lipton. [A p-adic approach to the Jacobian Conjecture](https://doi.org/10.1016/j.jpaa.2014.09.018). Journal of Pure and Applied Algebra 219 (2015), 2624–2628. Publisher's abstract and Theorem 6 of the [author manuscript](https://www.academia.edu/181961239/A_p_adic_approach_to_the_Jacobian_Conjecture).

### Tate

Lucas Hamada, Kazuki Kato and Ryo Komiya. [A Tate algebra version of the Jacobian Conjecture](https://arxiv.org/abs/2502.10769v1). Preprint, v1 (2025), TJC and Theorem 0.1 on p. 2, Theorem 0.4 on p. 3 and §3, including Lemma 3.1 on pp. 6–7.

### Mendson

Wodson Mendson. [Some arithmetic aspects of polynomial maps](https://arxiv.org/abs/1802.04247v2). Preprint, v2 (October 2024), Definition 6 and Theorems 10–11 on pp. 15 and 17–18. The objection above concerns this version.
