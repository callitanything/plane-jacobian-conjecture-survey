# Lifting a plane pair through powers of a prime

[Survey](../../README.md) · [Arithmetic and change of characteristic](../README.md#arithmetic-and-change-of-characteristic) · [Notation](../../guides/README.md) · [Sources](#sources)

Start with a polynomial pair over a finite field, of determinant one and with two distinct rational points having the same image. Lifting it to a polynomial pair of determinant one over the Witt ring would disprove JC(2). An integral lift of the common image lifts each point separately by the invertible derivative. The resulting collision persists in characteristic zero. The three properties below can hold together while polynomiality remains unresolved. A separate criterion obtains polynomial lifts when the residue field is finite and suitable total-degree bounds accompany sufficiently slow growth of the approximating degrees.

* There are compatible polynomial lifts modulo $p^n$ for all $n$.
* Their limit is given by algebraic functions converging even beyond the closed unit bidisc.
* Two distinct points of the bidisc have the same image.

The [odd-prime family](modular.md#when-the-example-varies-with-the-prime) supplies all three. This chapter compares the first obstruction, the all-precision test, two ways to construct algebraic functions and the degree estimate needed to go further.

## The first obstruction

Over $\mathbb F_p$, normalize the determinant to one and take integral representatives $P,Q$. Write $J(P,Q)=1+pK$. Correct by $p(u,v)$. Modulo $p^2$ the new error after division by $p$ is

$$
K+J(u,Q)+J(P,v)\pmod p.
$$

The last two terms are the coefficient of $dx\wedge dy$ in $d(u\thinspace dQ-v\thinspace dP)$. Since $dP,dQ$ are a basis modulo $p$, the corrections give every exact two-form. In characteristic $p$, monomial integration misses precisely the coefficients of

$$
x^{pi-1}y^{pj-1}\thinspace dx\wedge dy,\qquad i,j\ge1.
$$

Their vanishing in $K\bmod p$ is necessary and sufficient. [Acosta Padilla, Theorems 3.1 and 3.3](#acosta), proves the criterion and a necessary condition even for characteristic-zero lifts over domains with a prime above $p$. The condition concerns the **given residue pair**. Compare the Weyl algebra problem in [Lauritzen and Thomsen, Theorem 2.7](../operators/operators.md#ltweyl), where lifting a homomorphism requires preserving commutation relations.

For [Mondello's pair](modular.md#mondello) the coefficient of $xy$ in $J(P,Q)-1$ is $2$ for the displayed integral representatives. The [full surviving part](../../tools/check_collision.py) of $K$ is $xy+x^7y+x^9y^3$. See [Acosta Padilla, Theorem 5.4](#acosta), and [van Rijn, §§2–4](#vanrijnfour). No plane lift modulo four exists.

**Why dimension matters here.** In three variables a compatible solution modulo every $2^n$ is immediate after adjoining the identity coordinate, as in [van Rijn, §7](#vanrijnfour). Use

$$
\left(P,Q,z\sum_{j=0}^{n-1}(-2K)^j\right).
$$

The determinant is $(1+2K)$ times the geometric sum. This extra coordinate absorbs the error and changes the problem. The resulting series for the multiplier need not be a polynomial.

## All precisions with fixed initial data

The next results are the statements compared in [Q0078](../../cases/Q0078.md). Let $R$ be a complete discrete valuation ring of characteristic zero with **uniformizer $p$**, valuation $v(p)=1$, and residue field $k$. Fix representatives $P,Q\in R[x,y]$ with $J(P,Q)\equiv1\bmod p^e$ and $e\ge1$. We must keep the pair unchanged modulo $p^e$. Write $R\langle x,y\rangle$ for the series reducing to polynomials at every finite precision.

**Coefficient test (Theorem 390).** For $e\le n\le\infty$ a lift to determinant one modulo $p^n$ exists exactly when, for all $i,j\ge1$,

$$
v\big([x^{i-1}y^{j-1}] (J(P,Q)-1)\big)
\ \ge\ \min\lbrace n,e+\min(v(i),v(j))\rbrace.
$$

At finite precision we seek polynomials. At infinity we seek a pair of restricted series with determinant exactly one. Only $i+j\le D=\deg P+\deg Q$ need to be examined. In particular it suffices to test up to $n=e+\lfloor\log_p(D/2)\rfloor$ to decide the restricted series problem.

**Proof.** Put $\alpha=P\thinspace dQ-x\thinspace dy$. A polynomial form $\beta$ congruent to $\alpha$ modulo $p^e$ and closed modulo $p^n$ can be sought weight by weight. At weight $(i,j)$ the form and the coefficient of its differential are

$$
a x^{i-1}y^j\thinspace dx+b x^iy^{j-1}\thinspace dy,\qquad ib-ja.
$$

Changing the two coefficients by multiples of $p^e$ changes $ib-ja$ by exactly the ideal $p^{e+\min(v(i),v(j))}R$. The axes contribute no obstruction. This proves the test for $\beta$. A lifted pair gives such a form by keeping just the weights of $\alpha$, even at infinite precision.

Conversely suppose that $\gamma=P\thinspace dQ-x\thinspace dy-\beta$ is zero modulo $p^l$, initially $l=e$. Then $J(P,Q)\equiv1\bmod p^l$ for $l\le n$. Solve

$$
u\thinspace dQ-v\thinspace dP\equiv-\gamma\pmod{p^{2l}}
$$

with $u,v$ divisible by $p^l$, using the inverse matrix modulo $p^l$ after division by $p^l$. The identity

$$
\begin{aligned}
(P+u)d(Q+v)-P\thinspace dQ
&=u\thinspace dQ-v\thinspace dP\\
&\quad +d(Pv)+u\thinspace dv
\end{aligned}
$$

shows that replacing $\beta$ by $\beta+d(Pv)$ doubles the precision. Perform the last correction before stopping at finite $n$. At infinity take the limit in the restricted series ring, where differentiation and multiplication are continuous.

For $e=1$ and perfect $k$ one can instead ask for successive closedness of $\bar\alpha,C\bar\alpha,\ldots,C^{n-1}\bar\alpha$ for the Cartier operator $C$. A surviving weight is divided by $p$ at each iteration, and the coefficients acquire $p$-th roots. The first nontrivial closedness condition at an interior weight comes after $\min(v(i),v(j))$ divisions. Compare [Illusie, I, Corollary 2.3.14(a)](#illusie), for the local lifting of closed forms. Recovering a **pair** from a form uses the correction identity above.

For $e=1$ necessity also persists if a characteristic-zero solution reduces to the same pair at a prime above $p$ in an extension domain. Divide each integral linear expression $ib-ja$ by the common power of $p$ in $i,j$ **before** reduction. Its coefficients remain integral and it vanishes for the exact solution. No assertion about counting precision in a ramified ring is needed.

### Examples separating the levels

For any $r\ge1$ the pair

$$
(x-x^{p^r}y^{p^r-1},y)
$$

has a collision at $(0,1),(1,1)$ modulo $p$. The displayed representatives work through $p^r$. The error is $-p^r x^{p^r-1}y^{p^r-1}$. The test with $e=1$ excludes **every** lift modulo $p^{r+1}$. This extends the type of first obstruction in [Acosta Padilla, Proposition 5.2](#acosta).

For $(x+a^p,y+b^p)$ in characteristic $p$, $\bar\alpha=d(a^p y)$. Lifting a primitive and differentiating provides $\beta$ at all levels. For the pair $U,V$ with $z=x+x^p y$ in [Borisov, Gabber and Vasiu, Theorem 28.6](../finite-maps/covers.md#bgv), at an odd prime one has

$$
U\thinspace dV-x\thinspace dy
=d\left(\frac{x^py^2}{2}+
\frac{(xz)^{p(p-1)}z^2}{2}+(xz)^pV\right)
$$

in characteristic $p$. The method therefore lifts this pair through every precision. Van Rijn's earlier dated treatment of the same example uses a different primitive.

## Two algebraic constructions

### A radial change for the odd-prime family

[Van Rijn, §§6–7](modular.md#vanrijnlift), treats a polynomial representative $F_0$ with determinant $J\in 1+p\mathbb Z_p[x,y]$. Assume $p$ odd and $i+j+2$ a unit whenever $x^iy^j$ occurs in $J$. For the displayed odd-prime family the first coordinate has degrees zero or one modulo $p$ and the second has degrees one modulo $p$. The degrees of $J$ are therefore zero or minus one modulo $p$, as required.

With $D=x\partial_x+y\partial_y$, put

$$
A=\sum_{i,j}\frac{2J_{ij}}{i+j+2}x^iy^j,\qquad
\lambda^2 A(\lambda x,\lambda y)=1.
$$

Here $J_{ij}$ is the coefficient of $x^iy^j$ in $J$. Since $A\equiv1\bmod p$, Hensel's lemma gives $\lambda\equiv1\bmod p$ in the restricted ring. Write $\phi=(\lambda x,\lambda y)$ and $v=D\lambda/\lambda$. Differentiating the equation and using $(2+D)A=2J$ gives $(1+v)J(\phi)=A(\phi)$. Thus

$$
\det D(F_0\circ\phi)=J(\phi)\lambda^2(1+v)=1.
$$

This construction is algebraic. For the given integer representatives of $U,V$, $J(0,y)=1$, hence $\lambda(0,y)=1$. The output fixes $x=0$ pointwise. If it were a polynomial pair, the [one-line theorem](../curves/fibers.md#oneline) in characteristic zero would make it an automorphism. Its inverse would be integral by the inverse recursion and would invert the residue pair, contradicting the collision. This proves nonpolynomiality of **this choice**. The cited note also proves that the two outputs cannot both be rational by comparing field degrees.

### Which approximation is needed?

[Van der Put, §2.4](#putmw), gives Artin approximation for weakly complete power series rings and lifts morphisms between smooth affine schemes in this setting. In the finite residue field setting of Theorem 2.4.4(ii) the input is a map of smooth finitely generated residue algebras, and the output is a homomorphism between lifts. Preserving the determinant asks for an extra differential identity. An approximation theorem for a finite system of equations would require a way to express the identity in such a system.

[Crespo and Pelayo, Theorem 4.1](#cpdarboux), identify two $p$-adic analytic symplectic forms by a diffeomorphism between neighborhoods of a point. They use a version of Moser's method. In dimension two the volume constraint is the same kind of equality of forms. Here the map has to reduce to specified data, and the required domain contains a whole closed unit bidisc. The local theorem supplies neither this domain nor the algebraic degree estimate below.

### An implicit construction under the coefficient test

Theorem 392 of [Q0078](../../cases/Q0078.md) starts with any pair passing the infinite test, including the case $p=2$. There is a lift with both coordinates algebraic over $\mathop{\mathrm{Frac}}\nolimits(R)(X,Y)$, converging on some closed bidisc of radius greater than one. The field they generate has degree at most $(30d)^2$ for $d=\max(\deg P,\deg Q)$. A field degree bound by itself gives no bound on polynomial degree.

Two algebraic equations follow from the differential equation. After one correction let $F=(f,g)$, $M=DF$, $\Delta=\det M$, $t=2e$, and

$$
\delta=f\thinspace dg-x\thinspace dy-\eta\in p^t\Omega^1,\qquad d\eta=0.
$$

Write $z=(x,y)^{\mathsf T}$ locally in this argument. Choose

$$
A=M\begin{pmatrix}0&-1\\
1&1\end{pmatrix}
\begin{pmatrix}1&0\\
0&1/\Delta\end{pmatrix}
=\begin{pmatrix}a&b\\
c&h\end{pmatrix}.
$$

For an independent column $w=(u,v)^{\mathsf T}$ put $(r,s)^{\mathsf T}=Aw$. Change the source to $z+w=(X,Y)^{\mathsf T}$ and the output to $F+Aw=(P_\ast,Q_\ast)^{\mathsf T}$. Modulo an exact differential one has

$$
\begin{aligned}
P_\ast\thinspace dQ_\ast-X\thinspace dY&\equiv \eta+\delta+L_z(w)+B_z(w),\\
L_z(w)&=r\thinspace dg-s\thinspace df-u\thinspace dy+v\thinspace dx,\\
B_z(w)&=r(u\thinspace dc+v\thinspace dh)-\tfrac12u^2d(ac)\\
&\quad -uv\thinspace d(bc)-\tfrac12v^2d(bh).
\end{aligned}
$$

Indeed the removed potential is $fs-xv+acu^2/2+bcuv+bhv^2/2$. The determinant-one identity for $A$ cancels all $du,dv$ terms. Modulo $p$ the linear coefficient matrix of $L_z$ is invertible because $M^{-1}A-I$ has determinant one there. The denominator of $B_z$ divides $2\Delta^2$, using cancellation of the derivatives of the common denominator in $b\thinspace dh-h\thinspace db$.

Take $w=p^tW$, substitute $z=(X,Y)^{\mathsf T}-p^tW$ in the **coefficients** of $dx,dy$ and set both coefficients of

$$
\Delta^2\left(\delta/p^t+L_z(W)+p^t B_z(W)\right)
$$

equal to zero. The two equations are integral and linear with invertible linear part modulo $p$, since $p^t/2$ is divisible by $p$. The inverse modulo $p$ transforms the system into $W=E(X,Y)+pH(X,Y,W)$ with polynomial right side. This is a contraction on the unit ball. Increase the radius of the ball for $W$ slightly and then the bidisc radius slightly. The strict contraction persists by the finite polynomial estimates. Substituting the solution recovers a closed form, so the determinant is one. The solution is a simple isolated point over the rational function field. For the degree estimate one may take $\deg F\le m=3d$ after the first correction. Indeed the coefficients of the initial form $\beta$ have degree at most $2d-1$ by the weight construction. The inverse modulo $p^e$ uses cofactors of degree at most $d-1$ since the original determinant is one modulo $p^e$. Thus the first correction has degree at most $3d-2$. The equations after clearing denominators have total degrees at most $10m$ using $\deg\Delta\le 2m-2$ and $\deg a,\deg c,\deg(b\Delta),\deg(h\Delta)\le m-1$. Removing common curve factors leaves the simple point and its conjugates, so Bézout gives the bound.

## What forces polynomiality?

### One common bound

Fix a finite residue field and its Witt ring. A determinant-one polynomial lift of degree at most $E$ exists exactly when one can lift with this same bound at arbitrarily high finite precisions. Indeed the integral coefficient vectors with that bound form a compact space, and the congruence conditions are nested and closed. Compatibility of the witnesses is unnecessary. This argument is also in [van Rijn, §1](modular.md#vanrijnlift).

Failure of JC(2) is equivalent to the existence of some finite residue field, some determinant-one pair with a rational collision there and some such uniform degree bound. For the forward direction use the [normalized number field collision](arithmetic.md#moving-a-collision) at a prime of good reduction, unramified and away from denominators. The points $0,e_1$ stay distinct. For the reverse direction lift both points as at the start of this chapter. The equivalence does not prescribe which residue pair to use.

### Varying pairs and varying equations

Theorem 396 of [Q0078](../../cases/Q0078.md) gives a second condition equivalent to the existence of the lift of degree at most $E\ge1$, with the same finiteness assumption on the residue field. At arbitrarily high precisions $n$ require determinant-one lifts modulo $p^n$ such that

* their degrees $D_n$ are $o(n)$ along these precisions,
* each coordinate $h_n$ satisfies $A_n(x,y,h_n)\equiv0\bmod p^n$ for a polynomial in **three** variables of total degree at most $E$ with at least one unit coefficient.

The witnesses and the two relations may change at every step. In the easy direction use $T-h$ for a fixed polynomial coordinate $h$. In the other direction the key estimate for a coefficient $c$ of $h_n$ of degree $j>E$ is

$$
v(c)\ \ge\ \frac{(j-E)n}{ED_n}.
$$

The coordinate is nonzero modulo $p$ by the determinant condition. Set $u(s)=\log_p\Vert h_n\Vert_s$ for the multiplicative Gauss norm at radius $p^s$, so $u(0)=0$. For $0<s<n/(ED_n)$ the norm of $A_n(x,y,h_n)$ is less than one. But some term $a_i(x,y)h_n^i$ in the expansion in powers of $h_n$ has norm at least one by the unit coefficient. The largest norm must be attained by two or more indices. On each interval where the piecewise linear functions have constant slopes this yields

$$
(i-l)u(s)=\log_p\Vert a_l\Vert_s-\log_p\Vert a_i\Vert_s,\qquad i\ne l.
$$

The right side has absolute slope at most $E$. Hence $js-v(c)\le u(s)\le Es$. Pass to the endpoint to obtain the estimate. Truncation to degree $E$ preserves at least $\lceil n/(ED_n)\rceil$ digits, which tends to infinity. Compactness now applies.

The total degree in the relation matters. A relation of degree one in $T$ is available for any polynomial. Without a bound on the other degrees, even the determinant-one pair

$$
\left(x+\sum_{j\ge1}p^{j^2}y^j,\ y\right)
$$

has reductions of degree $O(\sqrt n)$ without being polynomial. Its reduction modulo $p$ is the identity. This example tests the inference about a series, without giving a noninvertible residue map.

For a **fixed** algebraic restricted pair which is not polynomial, the estimate forces the degrees of its reductions to grow at least linearly. Take fixed equations and any one nonzero coefficient beyond their degree bound. If the chosen pair is also overconvergent, as in the implicit construction, there is a linear upper bound too. Convergence at radius $p^s>1$ gives $v(c)\ge sj-O(1)$ for coefficients of total degree $j$. The whole family of other solutions to a lifting problem need not follow this particular growth law.

Two distinctions are worth keeping. [Aroca and Rond, p. 4](#arogap), recall bounded gaps between successive nonzero homogeneous parts of a fixed nonpolynomial algebraic power series in characteristic zero. Degrees surviving reduction also depend on the **valuations** of coefficients. [De Paula Miranda and Lelis, Remark 2](#mirandalelis), recall that a one-variable $p$-adic entire algebraic function is polynomial. Convergence on one disc larger than the unit disc leaves open a finite radius. The varying relations in Theorem 396 need their own estimate.

### A sharp cost under a graph hypothesis

Start with the collision $(0,0),(1,0)$ for the pair $(x-x^p,y)$ modulo $p$. Fixing the first coordinate at every precision gives the example from [Q0077](../../cases/Q0077.md)

$$
P=x-x^p,\qquad Q_n=y\sum_{j=0}^{n-1}p^jx^{j(p-1)}.
$$

The determinant is $1-(px^{p-1})^n$ and the collision persists. For any other $Q_n$ giving the same precision the coefficient of $y$ is forced by the inverse of $1-px^{p-1}$ modulo $p^n$. Thus $1+(n-1)(p-1)$ is the minimum degree of $Q_n$ with that $P$.

**[Q0078](../../cases/Q0078.md), Proposition 397.** Now let **both** $P,Q\in R[x,y]$ vary, subject to the same reduction $(x-x^p,y)$ and $J(P,Q)\equiv1\bmod p^n$. Set $r=1/(p-1)$. Suppose $Q(x,\psi(x))=0$ for an integral restricted series converging on the closed disc of radius $p^r$, with Gauss norm $\Vert\psi\Vert_r\le p^s$ for $s\ge0$. Then

$$
(\deg P+\deg Q-2)\max(r,s)\ge n.
\qquad\text{(1118)}
$$

For $s\le r$ this forces $\deg P+\deg Q-2\ge n(p-1)$, achieved by the displayed example with $\psi=0$. If $q=Q-y=\sum q_{ij}x^iy^j$, sufficient conditions for the graph are

$$
|q_{i0}|p^{ir}\le p^s,\qquad
|q_{ij}|p^{ir+(j-1)s}<1\quad(j\ge1).
\qquad\text{(1119)}
$$

Indeed $\psi\mapsto-q(x,\psi)$ then contracts on that ball, and iteration from zero preserves integrality. For $s=r$ the bounds hold if $\deg Q<p$ since $q$ is divisible by $p$.

To see the obstruction write $h=P(x,\psi)$. Differentiation gives

$$
h'Q_y(x,\psi)=J(P,Q)(x,\psi).
$$

Failure of (1118) would make the right side differ from one by norm less than one. Both factors have unit constant terms by reduction. By multiplicativity each has norm one and attains it only at its constant term, since the largest maximizing indices add. Yet $\bar\psi=0$ and $\bar h=x-x^p$, so the coefficient of $x^{p-1}$ in $h'$ has valuation one. That term has norm one at the given radius. This proves (1118). The existence of this graph is an extra hypothesis, and the odd-prime family $U,V$ has a different reduction.

### The image of a line

The natural choice of the primitive for $U,V$ in the implicit construction also permits a lift fixing $X=0$. The initial error form has coefficients divisible by $x$, and the first correction may be made with the same divisibility. At $X=0$ the implicit system then has the solution $W=0$, unique by contraction. Thus the [one-line obstruction](../curves/fibers.md#oneline) recurs for this different construction ([Q0079](../../cases/Q0079.md), Lemma 403).

[Van Rijn, §1](modular.md#vanrijnlift), allows a line $x=a+by$ lifting $x=0$ to vary with the precision, with an affine restriction of the lifting pair on that line. Such a family cannot have a common degree bound. Normalize the line and its image by affine changes reducing to the identity, use compactness and apply the same one-line argument.

[Q0079](../../cases/Q0079.md), [Theorem 405](straightening.md#a-different-lift-at-every-precision), measures a different restriction on **varying** lifts. Let the residue pair fix $x=0$ and have a rational collision. Assume the two conditions on $D_n$ and $A_n$ above. The residue field may now be infinite. Define $H_n$ modulo $p^n$ by

$$
H_n\big(Q_n(0,y)-Q_n(0,0)\big)=P_n(0,y).
$$

The inner polynomial reduces to $y$ and is invertible for composition modulo $p^n$ by successive correction. The conclusion is $\liminf_n \deg H_n/n>0$. Thus the degree needed to straighten the image of that line by a shear cannot also be sublinear. The theorem leaves open what happens when the shear has high degree. The [proof and a fixed-pair example](straightening.md) distinguish errors of valuation proportional to $n$ from errors whose valuation merely tends to infinity.

## A restriction on rational changes of variables

An obstruction of a different type is [van Rijn's critical curve argument](#vanrijncritical). Fix the **integer formulas** for $U,V$ at an odd prime and regard them as a map $F_0$ in characteristic zero. The note shows that no dominant rational maps $\alpha,\beta$ of the plane can make $\beta\circ F_0\circ\alpha$ have nonzero constant Jacobian.

**Divisorial argument.** Suppose a dominant rational plane map has a ramification curve of positive geometric genus, mapping onto a curve, with ramification index $e>1$. Resolve the precomposition $\alpha$ by [point blowups](#brosnan). A component above the ramification curve dominates it by properness. That component has positive genus by Riemann–Hurwitz, so it can be neither exceptional nor at infinity. At its generic point the original source area form has order zero. Pulling a two-form of order $m$ through a divisor of ramification index $r$ gives order $r(m+1)-1$ by differentiating a uniformizer and a separating residue parameter. Even allowing poles of the form supplied by $\beta$, the final order is $re(m+1)-1$, which cannot be zero.

**Checking the genus hypothesis.** With $u=xz$, $v=z/u^p$ and $N=2p-1$, the note transforms the critical equation into

$$
\begin{aligned}
u^N&=\frac{(p-1)v^{p-2}(v+p)}{pH(v)},\\
H(v)&=v^{p+1}+(p+1)v^p-(p-1)v+1.
\end{aligned}
$$

On the open set $xz\ne0$ this follows from differentiating the integer formulas before substituting. On $x=0$ the determinant is one, and on $z=0$ away from $x=0$ it is $1-p$. The polynomial $H$ is nonzero at $0,-p$. For the squarefreeness check a common zero of $H,H'$ would also annul the quadratic

$$
(p-1)v^2+(p+1)(p-2)v-(p+1)
$$

by taking $(p+1)(v+p)H-v(v+p+1)H'$. Substituting $v=w-1$ makes the quadratic Eisenstein at $p$. At a root, $v_p(w)=1/2$, but the linear term $p(p-1)w$ of $H(w-1)$ then has strictly smaller valuation than all other terms since $H(w-1)\equiv w^{p+1}\bmod p$ and $H(-1)=0$.

The right side of the equation for $u^N$ has a simple zero at $-p$, giving geometric irreducibility, and orders $p-2,1,-1,2$ at zero, $-p$, each of the $p+1$ roots of $H$, and infinity, respectively. Each order $a$ contributes $N-\gcd(N,a)$ to ramification of this cyclic cover. Its genus is

$$
p^2+p-\frac{3+\gcd(2p-1,p-2)}{2}>0.
$$

The first coordinate $u^p(v+1)$ is nonconstant there, as its $N$-th power has positive order at $-p$. The simple zero of the determinant gives ramification index two. This proves the required obstruction for the fixed formulas. Changing the coefficients by multiples of $p$ may change the critical curve. An algebraic substitution outside the rational function field also lies beyond the divisorial argument.

## Sources

### Acosta

Alfredo Luis Acosta Padilla. [An arithmetic obstruction to lifting planar Keller maps to characteristic zero](https://doi.org/10.5281/zenodo.23000148). Zenodo preprint, record 23000148 (27 September 2026), Lemmas 2.1 and 2.4, Theorems 3.1 and 3.3, Propositions 5.1–5.2 and Theorem 5.4, pp. 3–7.

### VanRijnFour

Roy van Rijn, jacobian-research. [The plane characteristic-two map has no Keller lift modulo four](https://github.com/royvanrijn/jacobian-research/blob/75a0b3bd6a107cd4a9fccbe9f7df20a51224aff9/verified/HUQ_KURUVILLA_PLANE_W2_OBSTRUCTION.md). Public research note, historical snapshot of 6 August 2026 UTC, §§1–4 and 6–7. The later computations of minimum degrees in the file are outside the check.

### Illusie

Luc Illusie. [Complexe de de Rham-Witt et cohomologie cristalline](https://doi.org/10.24033/asens.1374). Annales scientifiques de l'École Normale Supérieure, fourth series 12 (1979), 501–661, Part I, §§2.2–2.3, especially Corollary 2.3.14(a), [PDF p. 26](https://www.numdam.org/article/ASENS_1979_4_12_4_501_0.pdf#page=26).

### VanRijnCritical

Roy van Rijn, jacobian-research. [Positive-genus critical curves exclude rational corrections of the BGV seed](https://github.com/royvanrijn/jacobian-research/blob/d295b4cf642be87b7e9aef2d1c5595bb904ff95e/research/jacobian/mixed-characteristic-lifting/BGV_CRITICAL_GENUS_AND_RATIONAL_CORRECTIONS.md). Public research note, snapshot of 15 December 2026 UTC, §§1–4, especially (2), (5)–(13). The argument concerns the fixed characteristic-zero formulas.

### Brosnan

Patrick Brosnan. [Algebraic Surfaces, §4.6, Elimination of indeterminacy](https://math.umd.edu/~pbrosnan/notes/Surfaces/sect0035.html). University of Maryland lecture notes, Theorem 4.24. Used for a rational map from the projective plane to the projective plane.

### PutMW

Marius van der Put. [The cohomology of Monsky and Washnitzer](https://www.numdam.org/item/MSMF_1986_2_23__33_0/). Mémoires de la Société Mathématique de France, nouvelle série 23 (1986), p. 34 for the ground field and §2.4, Proposition 2.4.1 and Theorem 2.4.4(ii), pp. 36–37. The weak completion and its ordinary completion are distinguished on p. 36.

### CPDarboux

Luis Crespo and Álvaro Pelayo. [Darboux's Theorem in p-adic symplectic geometry](https://arxiv.org/abs/2508.15443v6). Version 6, 30 November 2026, Theorem B, p. 3, and §4, Theorem 4.1, pp. 16–17, for the local comparison.

### AroGap

Fuensanta Aroca and Guillaume Rond. [Support of Laurent series algebraic over the field of formal power series](https://arxiv.org/abs/1802.07083v2). Version 2, 31 August 2018, p. 4, comparison with ordinary power series following the introduction of the gap theorem.

### MirandaLelis

Bruno de Paula Miranda and Jean Lelis. [On the Exceptional Sets of p-adic Transcendental Analytic Functions](https://arxiv.org/abs/2407.13015v1). Version 1, 17 July 2024, Remark 2, p. 12. A one-variable observation in the proof of transcendence.
