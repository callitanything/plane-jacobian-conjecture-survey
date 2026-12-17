# How many coefficients detect exactness at a prime?

[Survey](../../README.md) · [Arithmetic and change of characteristic](../README.md#arithmetic-and-change-of-characteristic) · [Notation](../../guides/README.md) · [Sources](#sources)

For the [relative integral](../polynomials/paths.md#choosing-the-endpoints) below, a computable $M$ gives a finite test. Let $k$ be the residue field at a finite place of the number field and let $p$ be its characteristic. Outside a finite set of places, integrality through degree $(M+2)p-2$ detects exactness in $k(x,y)$ after reduction. If $P$ has no affine critical points, the same test detects polynomial solvability in $k[x,y]$. The same $M$ works for all right sides $H$ for the chosen projection and tangency. The exceptional set can depend on $H$.

There is a wider integrality question. [Lam and Litt, Conjecture 1.1.1](#lamlitt), consider rational Taylor coefficients of a solution of a differential equation at an ordinary point. The finite test in the conjecture allows a cutoff $\omega(p)$ with $\omega(p)/p\to\infty$. Their Theorems 1.3.3–1.3.4 impose geometric hypotheses involving cycle classes in even degree or a family of elliptic curves. [Delaygue and Rivoal, Theorem 1](#delayrivoal), treat the multiplicative equation $y'=\eta y$ for an algebraic Laurent series. Here the special shape of an **additive** integral gives a fixed linear cutoff. We do not apply either result.

## The finite matrix

Take $P,H$ over a number field $K$, with $d=\deg P\ge2$ and finitely many affine critical points. Include the data of [the choice of endpoints](../polynomials/paths.md#choosing-the-endpoints) in $K$, extending the field if necessary. In particular include the leading coefficient of the chosen square root. Retain $D=J(P,-)$, $T=P-t_0$ and $u^2=P(c,y)-t_0$. The germ at $t=t_0+s^2$ is

$$
I_H(s)=2\sum_{a,b\ge0}w_{a,2b}\frac{s^{2a+2b+1}}{2b+1},
\qquad H\thinspace dx\wedge dy=w_H\thinspace dT\wedge du .
$$

Use columns indexed by monomials $L=x^i y^j$ of degree at most $d-2$. Put

$$
M=\min\lbrace m\ge1:\mathop{\mathrm{rank}}\nolimits([s^n]I_L)_{1\le n\le m,\thinspace L}=d(d-1)/2\rbrace.
\qquad\text{(1147)}
$$

The [kernel calculation](../polynomials/paths.md#what-the-integral-forgets) proves finiteness, since the column series are linearly independent. The first full rank occurs at an odd order. Implicit power series inversion and linear algebra compute $M$.

## Reading one prime

**[Q0080](../../cases/Q0080.md), Theorem 410.** Outside finitely many places $v$ of $K$, with residue field $k$ of characteristic $p$, the following are equivalent.

1. All coefficients of $I_H$ through degree $(M+2)p-2$ are $v$-integral.
2. All coefficients through degree $p^2-1$ are $v$-integral.
3. $\bar H\in\bar D k(x,y)$, where a bar denotes reduction.

For $P$ without affine critical points, the last condition is equivalent to polynomial solvability after reduction. For $H=1$ it is equivalent to $\bar D^p=0$ as a derivation on the field.

**Example.** Start with $P=vw$ and use $x=(v+w)/2$, $y=w-v$, so $P=x^2-y^2/4$. On $x=1$ take $t_0=1$, $u=y/(2i)$ and $H=1$. Then $X(T,u)=\sqrt{1+T-u^2}$ near $x=1$ and

$$
I_1(s)=i\int_{-s}^{s}\frac{du}{\sqrt{1+s^2-u^2}}
=2i\arctan s .
$$

Here $M=1$. At every odd prime the coefficient of degree $p$ already has a denominator divisible by $p$. On the algebraic side $D=w\partial_w-v\partial_v$ satisfies $\bar D^p=\bar D\ne0$.

### Which polynomials have to vanish?

Take $H\ne0$, $h=\deg H$ and $p>\max(M+2,d,h+2)$. Exclude ramified places, bad reduction of the data, failure of the local coordinates to be invertible and primes where a chosen full minor of (1147) ceases to be a unit. The implicit series defining $w_H$ have integral coefficients now. In degrees less than $p^2$ multiplication by $p$ clears all possible denominators in the integral. A coefficient is integral exactly when its product by $p$ reduces to zero.

In independent variables $x',y'$ set, for $0\le r<p$,

$$
H_r(x',y')=\sum_{i,j\ge0}
\big([x^{pi+p-1}y^{pj+p-1}]\bar T^{p-1-r}\bar H\big)(x')^i(y')^j .
\qquad\text{(1148)}
$$

For each nonzero $H_r$, we have $p\deg H_r\le(d-2)(p-1)+h$, so $\deg H_r\le d-2$. Vanishing of all $H_r$ is equivalent to condition 3. Here are the field details, which allow critical points.

Write $F=k(x,y)$ and $F_0=F^p$. The kernel of $\bar D$ is $F_0(\bar T)$, since $d\bar T\ne0$ and adjoining one further element with independent differential gives a $p$-basis. Let $\nabla$ extract the coefficient of $x^{p-1}y^{p-1}$ in the basis $x^iy^j$, $0\le i,j<p$, over $F_0$. The pairing $\nabla(ab)$ is nondegenerate and $\nabla(\bar D a)=0$ by the divergence formula. Hence the image of $\bar D$ is the orthogonal complement of its kernel by dimensions. Pairing with the powers of $\bar T$ gives exactly (1148) evaluated at $x^p,y^p$.

For $H=1$ a solution makes $\bar D^p$ kill a pair with independent differentials. Conversely a nilpotent operator with one-dimensional kernel on the $p$-dimensional space over $F_0(\bar T)$ has its kernel in its image. For the polynomial assertion use [Q0071, Lemma 331](reductions.md#what-to-test-at-a-single-prime) after preserving the unit ideal of the partials.

### Where the factor of p enters

Take the coordinates with coefficients raised to the $p$-th power, identifying $x',y',T',u'$ with the corresponding $p$-th powers. Write $w' _ {H_r}$ and $I' _ {H_r}$ using these coordinates, interpreting the integral series only through degrees less than $p$. Cartier on two-forms gives

$$
[(T')^\ell(u')^j]w'_{H_r}=\bar w_{r+p\ell,\thinspace p(j+1)-1}.
\qquad\text{(1149)}
$$

Indeed apply the operation to $\bar T^{p-1-r}\bar H\thinspace dx\wedge dy$ in both coordinate systems. In each variable retain exponents congruent to $p-1$, subtract $p-1$ and divide by $p$. For coordinate independence, in top continuous de Rham cohomology all other monomials integrate in some variable, and these retained ones cannot occur in a derivative. The inverse is the exterior product of $df'\mapsto[f^{p-1}df]$, with $f'$ the coefficient twist and functions acting by $p$-th powers. The product rule follows by expansion. The discrepancy for addition is the differential, up to sign, of the reduction of the integral polynomial $((a+b)^p-a^p-b^p)/p$. This proves naturality by passage to series.

For odd $1\le n<p$ and $N=2r+pn<p^2$ we obtain

$$
\overline{p[s^N] I_H}=[S^n]I'_{H_r}(S).
\qquad\text{(1150)}
$$

Only terms with $2b+1=p(2j+1)$ can survive on the left. Then $a=r+p\ell$ and $n=2\ell+2j+1$, giving the identity by (1149). Conversely each odd $N<p^2$ fixes $r$ by $2r\equiv N\bmod p$. If $n<1$ the reduced product is zero.

Now $2(p-1)+pM=(M+2)p-2$. Condition 1 therefore tests all $r$ through $n=M$. The matrix in the twisted coordinates is the entrywise $p$-th power of the reduction of the full-rank matrix. It detects every $H_r$, so they all vanish. In the other direction vanishing gives condition 2 by (1150), and 2 implies 1. For $H=0$ all three conditions hold directly.

## How many primes?

**[Q0080](../../cases/Q0080.md), Theorem 411.** The following are equivalent.

* $I_H$ is algebraic over $\mathbb C(t)$.
* There is a finite set of places of $K$ outside which all the coefficients are integral at every finite place.
* For a set of rational primes of natural density one, at **every** $v\mid p$ the coefficients through $(M+2)p-2$ are integral.
* $DR=H$ has a solution in $K(x,y)$.

By [Theorem 408 and (1144)](../polynomials/paths.md#algebraicity-and-finite-poles) the first and fourth conditions agree, with descent to $K$ by matrix ranks. In the algebraic case take the primitive to be $G/b(P)$ over $K$ from [(1144)](../polynomials/paths.md#algebraicity-and-finite-poles). Substitution at the endpoints introduces no denominators outside a finite set. After excluding primes dividing the first nonzero coefficient of $b(t_0+s^2)$, division also preserves integrality since the difference is a power series. This gives the second and then the third condition.

For the converse use Theorem 410. Fix any $a\in K$ in the good open set of the pencil. The smooth geometrically integral curve $C_a$ retains these properties away from finitely many places depending on $a$. We need local exactness on its reduction, despite possible poles of a field solution. On the open set where $\bar P_x$ is a unit take $u_0=y$, and use $x$ on the analogous open set for $\bar P_y$. In the corresponding localized plane ring $A$ we have

$$
A=\bigoplus_{0\le j\lt p}A^p[\bar P]u_0^j ,
\qquad \bar D u_0\in A^\ast .
$$

This is the local basis in [Lemma 331](reductions.md#what-to-test-at-a-single-prime), or follows by the étale coordinates $(\bar P,u_0)$. The $u_0^{p-1}$ coefficient of $\bar H/(\bar D u_0)$ vanishes in the fraction field by condition 3 of Theorem 410. Thus one can integrate termwise here before restricting. The reductions of $\omega_H$ are locally exact. [André, Proposition 6.2.1](reductions.md#andrecurv), gives exactness in characteristic zero for this smooth geometrically connected curve and closed form. Apply [(1144)](../polynomials/paths.md#algebraicity-and-finite-poles) for infinitely many such $a$.

For a transcendental integral this gives a set of rational primes of **positive upper density** with a nonintegral coefficient in the indicated range at some $v\mid p$. Existence of a density is a separate matter.

## What would give a counterexample?

**Corollary 412.** Failure of JC(2) is equivalent to existence over a number field of a critical-point-free $P$, geometrically a noncoordinate with all geometric fibers irreducible, for which $I_1$ satisfies the third condition of Theorem 411, allowing the choices and finite extension above.

Indeed these hypotheses yield a rational mate and then a polynomial one by connectedness and [(1143)](../polynomials/paths.md#algebraicity-and-finite-poles). A noncoordinate first component rules out an automorphism. Conversely in a counterexample $F$ first choose [polynomial coordinates](../curves/generic.md#the-field-and-the-two-parameters) $z,q$ on the target as in [Lemma 347](../curves/generic.md#the-field-and-the-two-parameters). Take $P=(z+\lambda q)\circ F$ for general $\lambda$, rescaling $q\circ F$ to give Jacobian one. This makes all fibers irreducible. Keep a collision and specialize this data to a number field. In addition to the [usual coefficient and collision conditions](arithmetic.md#moving-a-collision), failure of geometric irreducibility of some fiber is witnessed by its value and two nonconstant factors of degrees bounded by $d$. This gives a constructible condition over the rationals and so does its complement. A nonempty constructible set of these data has an algebraic point. A coordinate with a polynomial mate in characteristic zero forces an automorphism by triangularity, so the collision preserves the noncoordinate condition. Theorem 411 now applies.

The finite cutoff is effective at a given good prime. The density-one hypothesis over infinitely many primes remains a substantial existence condition.

## Sources

### LamLitt

Yeuk Hay Joshua Lam and Daniel Litt. [Algebraicity and integrality of solutions to differential equations](https://arxiv.org/abs/2501.13175v1). Version 1 (2025), §1, Conjecture 1.1.1, p. 3, Theorems 1.3.3–1.3.4, p. 8.

### DelayRivoal

Éric Delaygue and Tanguy Rivoal. [Abel's problem, Gauss and Cartier congruences over number fields](https://arxiv.org/abs/2501.16281v2). Version 2 (2025), Theorem 1, p. 3.
