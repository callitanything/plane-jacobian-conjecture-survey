# When a coefficient must survive

[Survey](../../README.md) · [Arithmetic and change of characteristic](../README.md#arithmetic-and-change-of-characteristic) · [Notation](../../guides/README.md) · [Sources](#sources)

For $D=J(P,-)$, with $P$ without critical points, [the Cartier test](reductions.md#what-to-test-at-a-single-prime) in characteristic $p$ examines the coefficients of $P^i$ for $0\le i<p$ at exponents congruent to $(-1,-1)$ modulo $p$. One nonzero coefficient rules out a mate there. Under the hypotheses below, support alone forces a contributing monomial for infinitely many primes, but does not rule out cancellation.

## The limitation of a support argument

**[Q0071](../../cases/Q0071.md), Proposition 337.** Suppose $P$ over a number field has no critical points, has all geometric fibers irreducible and is geometrically a noncoordinate. For infinitely many rational primes $p$, some product of $i<p$ terms of $P$, allowing repetitions, has exponents $(p-1,p-1)$ and nonzero multinomial contribution modulo $p$ at all places over $p$. The full coefficient might still vanish.

Indeed $P$ restricts nonconstantly to each coordinate axis. Otherwise $P-P(0,0)$ is divisible by the equation of that axis and must be its scalar multiple. There must also be a mixed term. In $f(x)+g(y)$ either one summand has degree one, giving a coordinate, or the two derivatives have a common zero. Choose exponents $(a,b)$ of a mixed term with $a\ge b\ge1$ after exchanging variables. Use a pure term $y^c$. Then $c$ copies of the mixed term and $a-b$ of the pure term give both exponents $ac$, with $c+a-b\le ac$. For $p\equiv1\bmod ac$ repeat this block $(p-1)/(ac)$ times. There are infinitely many such primes. Away from the primes of the coefficients the multinomial contribution is nonzero since the number of factors is less than $p$.

## A plane family from the literature

[Artal Bartolo, Cassou-Noguès and Luengo Velasco](../elliptic/models.md#acl) construct polynomials of generic genus $n\ge1$ with all fibers irreducible and no critical points. A test confined to irreducibility and smoothness must allow them. We examine a relative form on the generic curve and ask for a **rational** mate. Compare [Azofeifa's discussion](reductions.md#azo) of the Briançon example and related proposals. We have not compared all the underlying calculations.

Write $s=xy+1$, $u=xs+1$ so that $J(u,s)=u-1$. In the paper's notation $p=u$ and $P_n=B$. Omit the translation in the value of $F_n$. The formula on pp. 478–480 becomes

$$
\begin{aligned}
F_n&=u^{2n}(s^2+y)+s\sum_{i=n+1}^{2n-1}u^i+s\sum_{i=0}^n a_i u^i\\
&=\frac{u^{2n+1}s^2+B(u)s}{u-1},\\
B(u)&=-u^{n+1}+(u-1)\sum_{i=0}^n a_i u^i,
\qquad B(0)\ne0,\quad B(1)=-1.
\end{aligned}
\qquad\text{(985)}
$$

Indeed $x=(u-1)/s$ and $y=s(s-1)/(u-1)$. In the examples without critical points in characteristic zero, $\deg B=n+1$. The critical point calculation on p. 480 uses

$$
Q_n=(-2(n+1)u+2n+1)B+2u(u-1)B'.
$$

If the degree of $B$ were lower, $Q_n$ would have degree $\deg B+1$, and at each root of $B$ its multiplicity would be one lower. Neither $0$ nor $1$ is a root of $Q_n$. An additional root gives a critical point by taking $s=-B/(2u^{2n+1})\ne0$ in (985).

Put $b=n+1$, $z=4F_n$ and $W=2u^{2n+1}s+B$. Then

$$
W^2=B(u)^2+z\thinspace u^{2b-1}(u-1),\qquad \eta=du/W .
\qquad\text{(982)}
$$

Since $J(F_n,u)=-W$, a rational mate would have relative differential $-\eta$.

**Which matrix is being tested?** Over a perfect field of odd characteristic, take a smooth hyperelliptic curve $W^2=M(u)$ with $M$ squarefree of degree $2g+1$ or $2g+2$. Write $c_r=[u^r]M^{(p-1)/2}$. In the basis $u^{j-1}du/W$ with $1\le j\le g$, [Achter and Howe, §3.1](#ahcartier) give the Cartier–Manin matrix

$$
\left(c_{ip-j}^{1/p}\right)_{1\le i,j\le g}.
$$

Coordinates are columns and the action on coefficients is inverse Frobenius. The Hasse–Witt matrix acts on the dual cohomology group by a Frobenius-semilinear map, with the adjointness of their (2.2). After extending constants to a perfect field, (982) tests the **first column** of the Cartier–Manin matrix. We only need to know whether this column vanishes. Computing the rank of an iterate of either operator would ask a different question.

## A bound independent of the coefficients

**[Q0071](../../cases/Q0071.md), Proposition 338.** Take **any** polynomial $B$ of degree $b\ge2$ with $B(0)B(1)\ne0$, and $z$ transcendental over the coefficient field of $B$. Then $\eta$ in (982) is not exact in characteristic zero or characteristic $p>4b^2$. Applied to a fixed polynomial in (985), reduction must also preserve the data of the polynomial. The uniform bound concerns the displayed curve over its given field.

**Characteristic zero.** Extend constants as necessary. The two terms on the right of (982) are relatively prime in $u$ and their ratio defines a separable nonconstant map, also in characteristic $p>2b$. The generic right side is separable of degree $2b$. The differential is regular at the finite branch points, and at infinity its order is $b-2$. A nonzero regular differential on the projective model cannot be exact in characteristic zero.

**Reduction to a coefficient.** Write $N=(p-1)/2$ and $W^2=M$. Exactness implies exactness of $W^p\eta=M^N\thinspace du$ since $W^p$ is a differential constant. Take normalized trace to the rational field. By the [one-variable criterion](periods.md#a-distinction-in-the-quantifiers), each coefficient at $u^{ip-1}$ must vanish, and since $z$ is transcendental this holds separately in each power of $z$.

**Two or more distinct roots of $B$.** The constant term in $z$ requires exactness of $B^{p-1}du$, equivalently of $du/B$. Let $l\ge2$ be the number of distinct roots over the algebraic closure. If all residues were zero, termwise integration of the partial fractions would give a primitive of total pole order $b-l$, vanishing at infinity. This uses $p>b$. Its zero at infinity would have order $b-1$, since the actual order is bounded by $b-l<p$ and differentiation lowers it by one. This is impossible.

**A single distinct root.** Write $B=\gamma(u-\beta)^b$, $a=1/\beta$, $v=1/u-a$, $Y=W/u^b$. For some $\lambda\ne0$,

$$
Y^2=\lambda v^{2b}+z(1-a-v),\qquad
\eta=-(v+a)^{b-2}\thinspace dv/Y,\qquad a(1-a)\ne0.
\qquad\text{(983)}
$$

Multiply by $Y^p$. Apart from a nonzero factor, the coefficient of $z^{N-k}v^{p-1}\thinspace dv$ is

$$
[v^R]\thinspace(a+v)^{b-2}(1-a-v)^M,\quad M=N-k,\quad R=p-1-2bk .
$$

Here $M$ now denotes an integer. The integers $k$ with $0\le R\le M$ form the interval

$$
N/(2b-1)\le k\le (p-1)/(2b).
$$

It lies in $[0,N]$. Divide by $(-1)^R(1-a)^{M-R}\binom MR$ to get

$$
\sum_{j=0}^{b-2}\binom{b-2}j a^{b-2-j}(a-1)^j
\frac{\prod_{s=0}^{j-1}(R-s)}{\prod_{s=1}^j(M-R+s)} .
\qquad\text{(984)}
$$

Clear the common denominator given by the last term. The numerator is a polynomial in $k$ of degree at most $b-2$. At $k=-1/(2b)$ in the residue field we have $R=0$ and $M=-1/2+1/(2b)$. The normalized sum is $a^{b-2}\ne0$ there. In fact $2b(M-R+s)=2bs-b+1$ at this point, nonzero modulo $p$ when $1\le s\le b-2$. On the original interval $1\le M-R+s\le N+b-2<p$ for each denominator factor. Finally the interval has length

$$
\frac{(p-1)(b-1)}{2b(2b-1)}>b-1
$$

for $p>4b^2$. It contains too many distinct residues to be a set of zeros of the numerator. At least one required coefficient survives.

**A small prime.** The conclusion cannot hold in every odd characteristic. Take $p=3$, $B=(u+1)^2$ and $b=2$. Then
$M=(1+z)u^4+(1-z)u^3+u+1$.
At a root of $M'=(1+z)u^3+1$ the value of $M$ is $2z/(1+z)\ne0$, so the curve is generically separable in $u$. The degree of $M$ is four and its coefficient at exponent two vanishes. Thus $M\thinspace du$ is exact, and division by $W^3$ gives exactness of $\eta$.

## What follows from degeneration instead?

In (983) make the base change $z=t^{2b}$ and set $v=tX$, $Y=t^bY_1$. The equation becomes

$$
Y_1^2=\lambda X^{2b}+1-a-tX .
$$

Over a number field [the criterion for pencils](periods.md#pencils-of-double-covers) applies. Homogenize the constant and linear coefficients of $t$ to degree $2b$. They have no common zero since $1-a$ and $\lambda$ are nonzero. Finite parameters have no multiple root at $0$ or $\infty$, and at any other multiple root the second derivative is nonzero. Thus for **each fixed** nonexact rational differential on (983) only finitely many places can give exact reductions. Descent of primitives along the finite extension preserves nonexactness in characteristic zero. The direct coefficient computation gives more uniformity for $\eta$, while the pencil argument allows other differentials.

## Sources

### AHCartier

Jeffrey D. Achter and Everett W. Howe. [Hasse-Witt and Cartier-Manin matrices: A warning and a request](https://arxiv.org/abs/1710.10726v5). Preprint, v5 (2020), §§2.2–2.4 and 3.1, pp. 5–7. [The formula on the hyperelliptic basis](https://arxiv.org/pdf/1710.10726v5#page=7) and the worked example in §3.2 specify the convention for the two operators.
