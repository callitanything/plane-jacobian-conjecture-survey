# When the least degree depends on Frobenius

[Survey](../../README.md) · [Arithmetic and change of characteristic](../README.md#arithmetic-and-change-of-characteristic) · [Notation](../../guides/README.md) · [Sources](#sources)

Take $P,H$ in two variables over a number field $K$, with $P_x,P_y$ generating the unit ideal and $H\ne0$. Write

$$
D=J(P,-),\qquad m=\deg P,\qquad t=\deg H.
$$

A polynomial solution of $DQ=H$ after reduction at almost every prime need only give a **rational** solution in characteristic zero. Even with $H=1$, the least possible degree after reduction can grow like $2p$ on one set of primes and $4p$ on another. We explain where both numbers come from.

* [André's theorem](#andrecurv) applies to a **fixed** variety and a closed form. [Van der Put and Top](#ptstrata) apply it to autonomous equations on curves. In the plane a different issue arises. How can primitives on many different fibers give a single solution?
* The answer uses a bound on a remainder obtained by interpolation. A second interpolation, on the components of **exceptional** fibers, gives the precise degree after reduction. The two steps are [Q0071](../../cases/Q0071.md), Theorems 332 and 333.
* [Azofeifa's note](#azo) proposes tests for mates, including a prime test at one point under smoothness and irreducibility assumptions, and discusses degree bounds. The overlap of the arguments is unresolved. Here we use polynomials over the full residue field, with no prescribed point or collision.

## What to test at a single prime

Let $k$ be perfect of characteristic $p>0$. Use the same notation for polynomials over $k$, retaining the unit ideal condition. Write

$$
A=k[x,y],\quad S=k[x^p,y^p],\quad B=S[P],\quad
\nabla=\partial_x^{p-1}\partial_y^{p-1}.
$$

[Lang, Theorems 1.6 and 1.8(i)](#langzar) gives Ganong's formula and the polynomial kernel in the more general setting of relatively prime partials. His derivation is $-D$. [Stöhr and Voloch, Theorems 1.1–1.2 and Corollary 1.4](#svcartier) give both the curve formula for Cartier and the identity for iterated derivations. For rational functions the connection with a single nilpotent block also appears in [van der Put and Top, Proposition 1.2](#ptstrata).

**[Q0071](../../cases/Q0071.md), Lemma 331.** Under the unit ideal condition one has

$$
\ker(D:A\longrightarrow A)=B=\bigoplus_{i=0}^{p-1}S P^i,
\qquad\text{(967)}
$$

and

$$
H\in D(k(x,y))\quad\Longleftrightarrow\quad H\in D(A)
\quad\Longleftrightarrow\quad
\nabla(P^i H)=0\quad(0\le i\lt p).
\qquad\text{(968)}
$$

For $H=1$ these conditions are equivalent to $D^p=0$, where the power denotes composition. The last test in (968) checks all coefficients with both exponents congruent to $-1$ modulo $p$.

**Proof.** On the open subset of $\mathop{\mathrm{Spec}}\nolimits S$ where $P_y^p$ is invertible put $u=x$. Use $u=y$ where $P_x^p$ is invertible. The two opens cover the base. On each, the $P^iu^j$ for $0\le i,j<p$ form a basis over the localized $S$. Indeed, on a geometric fiber, translation gives the algebra $k'[X,Y]/(X^p,Y^p)$. Subtract the constant terms of $P,u$. Their linear parts are independent, so they act by an automorphism on the associated graded algebra and their monomials give a basis. This proves the basis assertion by the determinant test. Now $D=(Du)\partial_u$ in these coordinates, with $Du$ a unit. This proves (967) and shows that $D(A)$ is locally a direct summand of rank $p^2-p$.

The pairing $\nabla(fg)$ over $S$ is perfect. It takes the coefficient of $x^{p-1}y^{p-1}$ in the standard $S$-basis of the product, pairing complementary monomials. As

$$
P^i Dg=\partial_y(P_xP^ig)-\partial_x(P_yP^ig),
$$

we have $D(A)\subseteq B^\perp$. Equality follows from equality of ranks and torsion freeness of $A/D(A)$ over $S$. Localization at the fraction field of $S$ gives the same necessary orthogonality for rational solutions, proving (968).

If $DQ=1$, the derivation $D^p$ kills both $P$ and $Q$ and hence vanishes by the Jacobian identity. Conversely, if $D^p=0$ then $D$ acts on $k(x,y)$ over $\mathop{\mathrm{Frac}}\nolimits B$ in dimension $p$ with one-dimensional kernel. There is a single nilpotent block. Thus $1\in\ker D\subseteq\mathop{\mathrm{im}}\nolimits D$, and (968) gives a polynomial solution.

**How the published identity yields the same test for $H=1$.** Set $f=P$ in [Corollary 1.4](#svcartier) and put

$$
c=\sum_{i=0}^{p-1} P^i\nabla(P^{p-1-i}).
$$

The formula is $D^{p-1}h=ch-\sum_i P^i\nabla(P^{p-1-i}h)$ since $(-1)^{p-1}=1$ in $k$. For $h=Dg$ the second term vanishes by the divergence calculation above. Thus $D^p=cD$. By independence in (967), vanishing of $c$ is precisely (968) with $H=1$. This recovers the field test. The direct summand argument explains passage to a polynomial primitive at that prime.

**Where smoothness enters.** In characteristic five let $P=x^2+y^3$. The partials are relatively prime and $D(xy)=2P$. Thus $xy/(2P)$ is a rational primitive of $1$. The coefficient test also passes since no term in $P^i$ for $i<5$ has both exponents congruent to four modulo five. Yet every polynomial in $D(A)$ vanishes at the origin.

## From a density one set to a rational solution

At a good finite place $v$ of $K$ with residue field $k_v$ of characteristic $p$, reduce the coefficients and a Bézout identity for the partials, preserving both degrees. Put

$$
\delta_v=\min\lbrace\deg Q:Q\in k_v[x,y],\ D_v Q=H_v\rbrace,
\qquad \min\varnothing=+\infty .
\qquad\text{(969)}
$$

Solvability at any fixed total degree bound is a rank test, invariant under residue field extension.

**External input.** [André, Proposition 6.2.1](#andrecurv) says that a closed one-form on a smooth geometrically connected variety over a number field is exact if its reductions are locally exact at **all places over a set of rational primes of natural density one**. The local condition can be expressed by vanishing under Cartier. Sections 6.1–6.4 pass to curves, generalized Jacobians and commutative groups. Here all forms to which we apply the theorem are regular on smooth affine curves.

With only finitely many exceptional places allowed, [Bost, Theorem 2.9](#bostleaves) also suffices. Use the flat additive group connection $dw=\omega$ for the closed form $\omega$. A primitive after reduction trivializes this connection there, giving zero $p$-curvature. A trivialization on a finite étale cover in characteristic zero gives a primitive downstairs by normalized trace. Compare [van der Put, Theorems 5.1 and 5.3](#prisch) for an elliptic calculation and an account of the curve result, and [van der Put and Top, Proposition 4.2](#ptstrata) for the analogous use of André's proposition.

**[Q0071](../../cases/Q0071.md), Theorem 332.** The following are equivalent.

1. $DR=H$ has a solution in $K(x,y)$.
2. $\delta_v$ is finite outside a finite set of places.
3. $\delta_v$ is finite at all places over some set of rational primes of natural density one.

For $H=1$, the finite-degree condition at a place can be replaced by $D_v^p=0$. If all geometric fibers of $P$ are irreducible, the three conditions are also equivalent to a polynomial solution over $K$.

**Proof.** Reduce a rational solution and apply (968) to get 2, which implies 3. Suppose 3 holds. For each $a\in K$ consider the smooth curve $P=a$. The vector field $D$ generates its tangent bundle, and the form with value $H$ on $D$ is

$$
\omega_a=-H\thinspace dx/P_y=H\thinspace dy/P_x
$$

on the respective opens. After a finite extension each geometric component is defined over a number field. For this particular $a$ and extension, discard finitely many primes to preserve the component equations, disjointness, smoothness and the displayed formulas. Over **every** remaining place above the density one set the restriction of $Q_v$ gives a primitive. Apply André separately to the components and join the results to obtain a regular function $r_a$ on the geometric affine fiber. There is no need for a common exceptional set as $a$ varies.

**One bound for every fiber.** We can represent $r_a$ by a polynomial of total degree at most

$$
N=t+2(m-1)^2+m.
\qquad\text{(971)}
$$

The same bound works over an algebraically closed field of characteristic $p>m$ if we start with a polynomial representative of degree $n$ with $mn<p$. Allow $a$ to be transcendental after extending the field of constants.

By a determinant-one linear change arrange $\deg_y P=m$. The leading coefficient is constant. The $m$ roots $y_i$ of $P(x,Y)-a$ are distinct over an algebraic closure of the rational function field in $x$. The fiber is reduced and each component is finite over the $x$-line, with separability automatic under our degree condition. Fix a common extension of the place at infinity and write $w$ for pole order normalized by $w(x)=1$, setting $w(0)=-\infty$. Integrality of $y_i/x$ at infinity gives $w(y_i)\le1$. Thus $\Delta_i=P_y(x,y_i)$ satisfies

$$
-(m-1)^2\le w(\Delta_i)\le m-1,
$$

since the product of all $\Delta_i$ is a nonzero polynomial in $x$. Now $r_i=r_a(x,y_i)$ satisfies $dr_i/dx=-H(x,y_i)/\Delta_i$. If $r_i$ has a pole then $w(dr_i/dx)=w(r_i)-1$. Indeed in the individual root field the unnormalized pole order of $x$ is at most $m$, and in positive characteristic that of $r_i$ is at most $mn<p$. The leading terms survive differentiation in a local parameter. Consequently $w(r_i)\le t+1+(m-1)^2$ whether or not there is a pole.

The remainder modulo $P-a$ is a polynomial. By interpolation it is

$$
\sum_{i=1}^m r_i\frac{P(x,Y)-a}{(Y-y_i)\Delta_i}.
$$

In the numerator after division by $Y-y_i$, the coefficient of $Y^j$ has $w\le m-1-j$ by the product formula in the other roots. Thus the remainder has coefficient bounds $N-j$, proving (971).

**Vary the fiber.** In characteristic zero the linear system over $K[z]$

$$
DT-H=(P-z)U,\qquad
\deg_{x,y}T\le N,\quad \deg_{x,y}U\le N+m+t
\qquad\text{(972)}
$$

has a solution at every $z=a\in K$. Use the remainder for $T$ and divide the left side by $P-a$. Consistency after extension suffices. The ranks of both matrices are generic off finite sets, so there is a solution over $K(z)$. Substituting $z=P$ does not kill a denominator. Since $DP=0$, this gives the required rational primitive.

At an irreducible polar divisor $f=0$ of $R$ over $\bar K$, regularity of $DR$ forces $f\mid Df$. Then $P$ is constant on the curve by tangency and characteristic zero, so $f\mid P-a$ for some $a$. If all geometric fibers are irreducible, clear the poles by a polynomial in $P$. The [successive division argument](../polynomials/exactness.md#the-form-that-measures-time) removes the factors one at a time. A polynomial solution descends to $K$ by linear algebra.

## What changes if the primitive has poles?

**[Q0071](../../cases/Q0071.md), Theorem 333.** Suppose there is a rational solution over $K$. If there is a polynomial solution, then $\delta_v$ equals the characteristic-zero minimum outside finitely many places. This follows by reducing a least-degree solution and retaining a minor witnessing inconsistency at the preceding degree.

Otherwise there is a finite Galois extension $L/\mathbb Q$ containing $K$, an integer $d>0$ and pairs of integers $(s_\sigma,r_\sigma)$, $s_\sigma\ge2$ and $0\le r_\sigma<d$, for $\sigma\in\mathop{\mathrm{Gal}}\nolimits(L/\mathbb Q)$. For every sufficiently large rational prime $p$ and every $w\mid p$ of $L$,

$$
\boxed{\delta_{w|K}=p\thinspace s_\sigma-m(d-r_\sigma)},
\qquad \sigma=\mathop{\mathrm{Frob}}\nolimits_w .
\qquad\text{(973)}
$$

Use arithmetic Frobenius, inducing $b\mapsto b^p$ on the residue field. All the integers can be specified in characteristic zero.

### An interpolation problem in characteristic zero

Let $B_0(T)=\prod_a(T-a)^{d_a}$ be the monic generator of

$$
\lbrace b(T)\in\bar K[T]: b(P)H\in D(\bar K[x,y])\rbrace.
$$

The polar divisor argument above shows that the ideal is nonzero. Its generator has positive degree $d$ since a polynomial solution would descend. Fix $F$ such that

$$
DF=B_0(P)H.
\qquad\text{(974)}
$$

For each $a$ let $f_{a,\ell}$ be the irreducible factors of $P-a$ over $\bar K$. They have multiplicity one and disjoint zero sets. Define constants $c_{a,\ell,j}$ by

$$
F\equiv\sum_{0\le j\lt d_a}c_{a,\ell,j}(P-a)^j
\pmod{f_{a,\ell}^{d_a}}.
\qquad\text{(975)}
$$

At the generic point of this component $P-a$ is a parameter, and $D$ induces a nonzero derivation of its function field. Thus $F$ restricts to a constant. Subtract and divide by $P-a$ locally and repeat. Divisibility by a power of a prime element can be tested at that prime, proving (975) in the polynomial ring. For each $a$ the constants $c_{a,\ell,0}$ cannot all agree. Otherwise subtract their common value and divide by $P-a$ globally to reduce $d$.

Take $L$ large enough to contain all these data. For each $\sigma$ seek polynomials $G_0,\dots,G_{d-1}\in L[x,y]$ satisfying, for all $a,\ell$ and $0\le j<d_a$,

$$
\sum_{i=j}^{d-1}\binom{i}{j}\sigma^{-1}(a)^{i-j}G_i
\equiv \sigma^{-1}(c_{a,\ell,j})\pmod{f_{a,\ell}}.
\qquad\text{(976)}
$$

Keep the equations $f_{a,\ell}$ **unchanged**. Minimize the lexicographic maximum of $(\deg G_i,i)$ over nonzero terms. Call the minimum $(s_\sigma,r_\sigma)$.

The Chinese remainder theorem gives solutions. On each component prescribe the coefficients in $T$ of the polynomial with the required Taylor coefficients at $\sigma^{-1}(a)$ and degree less than $d_a$. Moreover $s_\sigma\ge2$. If it were smaller, the left side for $j=0$ and fixed $a$ would be an affine linear polynomial taking at least two distinct constant values on the components. All components would be parallel lines. Then $P-a$ would be a polynomial of degree at least two in a linear form and would have critical points in characteristic zero.

### Why the same problem gives the minimum after reduction

Keep all data, degrees, disjointness identities and congruences outside finitely many primes. The minima in (976) are also preserved. For each $\sigma$ and each pair up to the minimum with nonnegative coordinates and second coordinate less than $d$, impose that upper bound by linear equations. Quotients in the divisibility tests have bounded degree. Preserve the two ranks in each of finitely many systems.

Work over the residue field of $w$, suppressing reduction symbols. For $p>\max(m,d)$, (967) gives

$$
DQ=H\quad\Longleftrightarrow\quad
Z:=F-B_0(P)Q\in\ker D,\qquad
Z=\sum_{i=0}^{p-1}P^iG_i^p
\qquad\text{(977)}
$$

where the last expression is the unique expansion of a kernel element. Its nonzero terms have distinct degrees modulo $p$. In particular

$$
\deg Z=\max_{G_i\ne0}(mi+p\deg G_i).
\qquad\text{(978)}
$$

Minimize $\deg Z$ subject to $Z\equiv F\bmod B_0(P)$. Replace powers $P^i$ for $i\ge d$ by their remainders modulo $B_0(P)$. The expansion still has the stated form by perfection, and its degree cannot increase by (978). Thus we may use $i<d$.

Expand $P^i$ in powers of $P-a$. In the difference with (975) the coefficient multiplying $(P-a)^j$ is

$$
\left(
\sum_{i=j}^{d-1}\binom{i}{j}\sigma^{-1}(a)^{i-j}G_i
-\sigma^{-1}(c_{a,\ell,j})
\right)^p .
$$

Hence (976) implies the required congruence modulo $f_{a,\ell}^{d_a}$ since $p>d_a$. Conversely compare the terms starting at $j=0$. Vanishing of the $p$-th power modulo $f_{a,\ell}$ forces vanishing of its base since $P-a$ stays reduced. The whole term is then already divisible by $f_{a,\ell}^{d_a}$. As the other factors of $P-a$ are units along this component we can proceed to $j+1$. Combining the congruences proves equivalence with the reduced system (976).

For $p>m(d-1)$ the comparison in (978) is exactly the lexicographic comparison used above. The minimum is $ps_\sigma+mr_\sigma$, larger than $\deg F$ for large $p$. Subtract $md$ for division by $B_0(P)$ to obtain (973). Passing back to the residue field of $w|K$ preserves the minimum by the rank test.

### Two ways to enforce polynomiality

**[Q0071](../../cases/Q0071.md), Corollary 334.** Each of the following is equivalent to a polynomial solution over $K$.

* $m\delta_v<p$ for infinitely many finite places.
* For arbitrarily large constants $C$ there is a set of rational primes of natural density one such that $\delta_v\le2p-C$ at all places above that set. The set may depend on $C$.

A polynomial solution gives both conditions. In the first converse apply (971) over an algebraic closure of $k_v(z)$ and use linear algebra to solve (972) over $k_v(z)$. Inconsistency over $K(z)$ would persist at almost every place by the rank test, a contradiction. This gives a rational solution. The second converse gives a rational solution directly by Theorem 332. In both cases, without polynomiality (973) would give $\delta_v\ge2p-md$, contradicting the respective inequalities.

## Two slopes for the same polynomial

**[Q0071](../../cases/Q0071.md), Example 335.** Let $f\in\mathbb Q[z]$ have degree $b\ge1$ with distinct nonzero roots $\alpha_j$. Put

$$
z=xy,\qquad P=xf(z),\qquad H=1,\qquad Dz=P .
$$

The partials $x^2 f'(z)$ and $f(z)+zf'(z)$ have no common zero. The rational kernel is $\mathbb Q(P)$ since $\mathbb Q(x,y)=\mathbb Q(P,z)$ with $D=P\partial_z$. Its polynomial elements lie in $\mathbb Q[P]$ by coprimality after substitution. A polynomial mate $Q$ would give $z-PQ$ in that kernel, impossible since $z$ takes values $0,\alpha_1,\ldots,\alpha_b$ on $P=0$. Thus $B_0=T$ and $F=z$.

Interpolate $I_\sigma$ of degree at most $b$ sending $0$ to itself and $\alpha_j$ to $\sigma^{-1}(\alpha_j)$. Then $G_0=I_\sigma(xy)$ solves (976). In any solution retain only terms $x^iy^i$. This preserves the value at the origin and takes the constant Laurent coefficient on each hyperbola. Thus $G_0$ above has minimum degree in characteristic zero, giving, outside the finite exceptional set in Theorem 333,

$$
\delta_v=2p\deg I_\sigma-(2b+1).
\qquad\text{(980)}
$$

For $f=z^2-2z-1$, fixing both roots gives degree one, while swapping them requires degree two since they are not negatives of each other. For large $p$ the minimum is $2p-5$ if $2$ is a square modulo $p$ and $4p-5$ otherwise.

**Why the finite exceptions matter.** Take $f=(z-1)(z^2-3z+14)$ at $p=11$. The quadratic has discriminant $-47$, a nonsquare modulo $11$, and all three roots are distinct and nonzero there. In characteristic zero a polynomial of degree at most two fixing $0,1$ has the form $z+u z(z-1)$. To exchange the two quadratic roots their sum must equal the sum of their squares, but the difference is $22$ up to sign. Thus the characteristic-zero interpolation has degree three. After reduction $I=2z-z^2$ exchanges the roots and fixes $0,1$. Consequently

$$
Q=(z-I(z)^{11})/P
$$

is polynomial since $z f(z)$ divides its numerator. It satisfies $DQ=1$ and has degree $37$, less than the $59$ one would get by using (980) here. This is an unramified prime with $p>m$.

**Reproducible check.** Run `python3 -I tools/check_primitives.py` from the survey directory. The [script](../../tools/check_primitives.py) reduces the images of all monomials in order of total degree, keeping polynomial preimages. With the constant monomial last in the elimination order, the first pivot at $1$ certifies the minimum. The script also differentiates the resulting witness.

| $f(z)$ | $p$ | Minimum |
| --- | --- | --- |
| $z^2-2z-1$ | $7,13,17,19$ | $9,47,29,71$ respectively |
| $(z-1)(z^2-3z+14)$ | $11$ | $37$ |

## A prescribed genus and denominator

**[Q0071](../../cases/Q0071.md), Example 336.** Return to [Q0028, Theorem 103](../polynomials/exactness.md#a-comparison-with-independently-prescribed-genus-and-pole-order). For any $h\ge1$, $d\ge2$ take

$$
\begin{aligned}
V&=1+xy^2,\quad U=yV,\quad C=1+U^{2h}+U^{d-2}V^2,\\
P&=UC,\quad H=1,\quad F=-C^d/(2d),\quad B_0(T)=T^d.
\end{aligned}
$$

The cited proof gives the submersion, the generic genus $h$ and the minimal denominator $B_0$. Let $m=\deg P=\deg C+4$. At every sufficiently large prime,

$$
\delta_v=(m-1)p-2m.
\qquad\text{(981)}
$$

Indeed, (976) prescribes $G_j$ separately on the three components of $P=0$, with rational constants. The component $C=0$ is irreducible since $-(1+U^{2h})/U^{d-2}$ has simple nonzero zeros and $C=0$ avoids $U=0$ on the affine plane. On $C=0$ these are all zero, so $G_j=C L_j$. On $y=0$ and $V=0$, $C$ has nonzero constant values. If the prescribed values of $L_j$ differ, its minimum degree is three. An affine function of $V$ works, and subtracting the constant on $V=0$ gives a nonzero multiple of $V$.

When $d=2$, the two values of $C$ are $2,1$, with no linear term in $P$ on either component. Thus $L_0$ needs degree three and $L_1$ can vanish. For $d\ge3$ the two values of $C$ are both one. At the respective generic points, modulo $U^d$,

$$
C\equiv C_\epsilon(U)=1+U^{2h}+\epsilon U^{d-2},
\quad
\epsilon=
\begin{cases}
1 & (y=0),\\
0 & (V=0).
\end{cases}
$$

Indeed $V=1+O(U^2)$ in the first case and $V=O(U)$ in the second. Use $P=U C_\epsilon(U)$ as formal parameter. For $0\le j<d$ change variables in the residue computing the coefficient to get

$$
\begin{aligned}
[P^j]C^d
&=\mathop{\mathrm{res}}\nolimits_{U=0}
\frac{C_\epsilon^{d-j}+U C_\epsilon^{d-j-1}C_\epsilon'}{U^{j+1}}\thinspace dU\\
&=\frac{d}{d-j}[U^j]C_\epsilon^{d-j}.
\end{aligned}
$$

The coefficients differ at $j=d-2$ and agree at $j=d-1$. Hence in both cases $s_\sigma=\deg C+3$ and $r_\sigma=d-2$. Substitution gives (981).

## What survives the reduction of JC(2)?

[Kaliman's reduction](../polynomials/exactness.md#kalreduction) allows a search for a counterexample with **all** geometric fibers of the first coordinate irreducible. A collision, the constant Jacobian equation and the absence of a reducible fiber can be transferred to the algebraic numbers by quantifier elimination at fixed degrees. Reducibility of a fiber is witnessed by two nonconstant factors of bounded degree. Thus one can work over some number field. In this setting existence of a mate follows from Theorem 332 with $H=1$ once $D_v^p=0$ holds over a density one set as above. A noncoordinate $P$ with these properties would give a counterexample.

For the irreducible case compare [the support test and a family on which a coefficient provably survives](cartier.md). Replacing density one by infinitely many places leads to [period tests](periods.md).

The varying slopes require reducible fibers and disappear under this reduction. They explain why unrestricted modular solving for a **fixed** polynomial can be misleading. See also the [degree bound for collisions](modular.md) and the different problem of [lifting a pair at a fixed prime](lifting.md).

## Sources

### LangZar

Jeffrey Lang. [The factoriality of Zariski rings](https://www.numdam.org/item/CM_1987__63_3_273_0.pdf#page=4). Compositio Mathematica 63 (1987), 273–290. Remarks 1.5 and 1.7, Theorems 1.6 and 1.8(i), p. 275. The attribution of the formula and the distinction between degrees are Lang's.

### SVCartier

Karl-Otto Stöhr and José Felipe Voloch. [A formula for the Cartier operator on plane algebraic curves](https://doi.org/10.1515/crll.1987.377.49). Journal für die reine und angewandte Mathematik 377 (1987), 49–64. [Göttingen scan](https://gdz.p.sub.uni-goettingen.de/download/pdf/PPN243919689_0377/LOG_0008.pdf#page=3), Theorem 1.1 on p. 50, Theorem 1.2 on p. 51 and Corollary 1.4 on p. 53. The authors discuss an issue with an earlier proof just after the corollary.

### AndreCurv

Yves André. [Sur la conjecture des p-courbures de Grothendieck–Katz et un problème de Dwork](https://doi.org/10.1515/9783110198133.1.55). Geometric Aspects of Dwork Theory I (2004), 55–112. [Publisher's preview](https://api.pageplace.de/preview/DT0400.9783110198133_A19084047/preview-9783110198133_A19084047.pdf#page=94), §5.1 on p. 70 and §§6.1–6.4 on pp. 79–81, especially Proposition 6.2.1 on p. 80.

### BostLeaves

Jean-Benoît Bost. [Algebraic leaves of algebraic foliations over number fields](https://doi.org/10.1007/s10240-001-8191-3). Publications Mathématiques de l'IHÉS 93 (2001), 161–221. See §2.1.2, pp. 167–168 for the Liouville property. See also [Theorem 2.9](https://www.numdam.org/item/PMIHES_2001__93__161_0.pdf#page=18), pp. 177–178, and the treatment of commutative groups on pp. 181–182. The hypothesis on the structure group is solvability of the identity component.

### PRisch

Marius van der Put. [Grothendieck’s conjecture for the Risch equation y′ = ay + b](https://doi.org/10.1016/S0019-3577%2801%2980009-4). Indagationes Mathematicae 12 (2001), 113–124. [Published text](https://pure.rug.nl/ws/portalfiles/portal/120532086/1_s2.0_S0019357701800094_main.pdf#page=8), §5, Theorem 5.1 on p. 119 and the report of Theorem 5.3 on pp. 121–122. The latter attributes a result to the Chudnovskys and comments on its proof. We use André directly.

### PTStrata

Marius van der Put and Jaap Top. [Stratified order one differential equations in positive characteristic](https://doi.org/10.1016/j.jsc.2014.09.037). Journal of Symbolic Computation 68 (2015), 308–315. [Published text](https://pure.rug.nl/ws/files/85553289/Stratified_order_one_differential_equations_in_positive_characteristic.pdf#page=8), Proposition 1.2 and Corollary 1.3, pp. 310–311, and Proposition 4.2, p. 314.

### Azo

David Azofeifa. [The Jacobian Conjecture for N = 2](https://www.davidazofeifa.com/blog/the-jacobian-conjecture-for-n-2). Author's web article dated 28 July 2026, text indexed in December 2026. The discussion of degree bounds before “When do the derivatives stop?” and the section “What one point can tell us” describe proposals. The linked calculations were unavailable for verification. We use the article only to flag possible overlap.
