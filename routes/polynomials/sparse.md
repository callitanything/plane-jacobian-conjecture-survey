# Three weights in one component

[Survey](../../README.md) · [Polynomials on the plane](../README.md#polynomials-on-the-plane) · [Notation](../../guides/README.md) · [Sources](#sources)

Give $x,y$ weights $-p,q$ with $p,q$ positive integers. Count the integers $-pi+qj$ occurring in $Q-Q(0,0)$. A nonconstant monomial of weight zero still counts. A polynomial in $x^q y^p$ with its constant term deleted can have arbitrarily many monomials of just one weight. If a component of a complex plane Keller pair has at most three such weights, the pair is an automorphism. Changing coordinates can change this count.

## Which support condition?

| Setting | What is counted | What follows |
| --- | --- | --- |
| [Oka, Lemma 3.1 and Theorem 3.2](../foundations/parameters.md#okaboundary) | A single outer face of a plane Keller component | Proportional powers when the leading bracket vanishes, and a rational Jacobian mate for the face under the hypotheses of Theorem 3.2 |
| [Santibáñez-Leal, Theorems 4.3–4.6](#planarweight) | A linear vertex or a specified leading edge, with some lower terms allowed | A restriction on the entire component |
| [Shaska, Theorem 3.4](newton.md#shaska) | Two algebraic $\mathbb G_m$-actions making the whole Keller map equivariant, with nontrivial source action | Invertibility |
| [Bavula and Levandovskyy, Theorem 1.1 and Corollary 2.3](#blmass) | Mass at most two on both members of a Weyl pair, or mass one on one of them | Generation of the first Weyl algebra |
| [Guccione, Guccione and Valqui, Corollary 4.3](#ggvmass) | Mass at most four on just one member of a Weyl pair | The same generation conclusion |
| [Shaik, Theorem 1.1](#shaikmass) | Mass at most six on just one member of a Weyl pair | A preprint reports the corresponding generation result |
| [Q0060, Theorem 276](#the-three-weight-theorem) | At most three weights across one whole plane component after deleting the scalar term | Invertibility and a normal form when both axis degrees exceed one |

For the Weyl results the algebra in characteristic zero has generators $X,Y$ with $[Y,X]=1$. Mass counts all nonzero homogeneous parts in degrees $\deg X=1,\deg Y=-1$. For example, $(YX)^iX$ has mass one for every $i\ge0$. The pair in question satisfies a unit commutator, with order chosen to fix its sign. The condition $[Y,X]=1$ respects this grading. Independently varying the two opposite weights would give $YX$ a nonzero degree unless their sum were zero. Even for equal magnitudes, a polynomial Jacobian equation does not supply a Weyl pair with the same support. See [the first correction to a Poisson bracket](variation.md#what-the-first-correction-means). The number of terms of a univariate square in [Shaik, Theorem 1.2](#shaikmass) is a further, auxiliary count.

## An earlier line theorem covers four exclusions

Let $(P,Q)$ be any complex plane Keller pair. If $P(x,0)=ax+b$ with $a\ne0$, then

$$
P=ax+f(y).
$$

Indeed [Gwoździewicz, Theorem 1.1](../curves/fibers.md#oneline) gives an automorphism by injectivity on the line $y=0$. Subtract $Q((P-b)/a,0)$ from $Q$. The new second coordinate is irreducible and divisible by $y$, hence a nonzero scalar times $y$. The Jacobian equation now forces $P_x=a$.

Apply this to [Santibáñez-Leal, §4.2](#planarweight), with the Newton polygon defined to contain the origin.

* If $x$ is a vertex and the linear part is $x$, a higher pure power of $x$ would put that vertex inside a segment. Thus $P(x,0)=x+b$. The displayed conclusion gives the full dichotomy in Theorem 4.6.
* In Theorem 4.5 the leading part for weights $(m,-k)$ is $x\varphi(x^ky^m)$ with $k,m\ge1$, $\varphi(0)\ne0$ and $\deg\varphi\ge1$. A strictly lower tail allows no positive pure power of $x$. The restriction is again affine linear, but $P$ has a mixed term. This is impossible.
* Taking $k=u-1$, $m=v$ and $\varphi(z)=1+az$ gives Theorems 4.4 and 4.3 for $u\ge2$, $v\ge1$, $a\ne0$, with and without a lower tail. The zero-tail case is also explicit in [Oka, Example 5.1](../foundations/parameters.md#okaboundary), with $\psi(t)=at$.

The preprint gives a weight calculation and discusses possible overlap in §8. The implication above uses a hypothesis that survives all the listed tails. The case with both axis degrees large requires another argument.

## The three-weight theorem

**[Q0060](../../cases/Q0060.md), Theorem 276.** For a complex polynomial pair with $J_{x,y}(P,Q)=c\ne0$ constant, suppose that for some $p,q>0$ as above the count for $Q$ is at most three. Then the pair is an automorphism. If $\deg Q(x,0),\deg Q(0,y)\ge2$, after possibly exchanging $x,y$ there are a positive integer $m$ and nonzero constants $a_\ast,c_\ast,d_\ast$ such that

$$
Q-Q(0,0)=(a_\ast x+c_\ast y^{m+1})^2+d_\ast y .
\qquad\text{(763)}
$$

The proof uses the classical comparison of leading powers twice after a change of variables. One comparison at finite roots ensures that the degree of the leading term in the last comparison at infinity stays positive.

### The axes determine the three terms

If $Q$ is linear along an axis, use injectivity there. If constant there, the Jacobian equation makes the other coordinate linear on the axis, and the same theorem applies. Now assume the two degrees are $n,D\ge2$. Delete the constant term and take $p,q$ coprime. We need weights $-pn,qD$, and the gradient at the origin requires either $-p$ or $q$. Interchange the variables and reverse the weights if necessary so the third weight is $q$.

The polynomial $Q_x(0,y)$ cannot vanish identically, since $Q_y(0,y)$ would be a nonzero constant. Some weight $-p+qj$ therefore occurs. It exceeds $-pn$, so it is divisible by $q$ and $q=1$. Set $m=p$, $\ell=mn$, $N=\ell+1$, $M=\ell+D$ and $Z=xy^m$. In $\mathbb C[Z,y,y^{-1}]$ we have

$$
\begin{aligned}
Q&=y^{-\ell} A(Z)+y B(Z)+y^D C(Z),\\
\mathop{\mathrm{ord}}\nolimits_0 A&=n,\qquad B(0)C(0)\ne0 .
\end{aligned}
\qquad\text{(764)}
$$

The order follows from polynomiality and the pure term of degree $n$. With the sign of $c$ adjusted if necessary,

$$
J_{Z,y}(P,Q)=c y^{-m}.
\qquad\text{(765)}
$$

Choose a polynomial mate of minimal $Z$-degree. Its restriction to each axis is nonconstant by the Jacobian equation, so it has both positive and negative powers of $y$ in this ring.

### Ratios of exponents

Use a variable $t$ tending formally to infinity and an independent variable $v$. Allow fractional powers of $t$ with bounded denominators. Write

$$
\begin{aligned}
P&=t^u h(v)+\cdots,\qquad Q=t^b f(v)+\cdots,\\
J_{v,t}(P,Q)&=t^{K-1}\eta(v)+\cdots,\qquad hf\eta\ne0 .
\end{aligned}
$$

When $b>0$ and $u+b>K$, coefficient comparison gives

$$
b h'f-u h f'=0,\qquad h\ \text{proportional to }f^{u/b}.
\qquad\text{(766)}
$$

The second statement means equality of powers up to a scalar after clearing denominators. Compare [Oka, Proposition (2.7)](#okapowers) and [the proof of Theorem 5.2](../foundations/parameters.md#okaboundary) for the leading comparison and subtraction of powers.

Put $Z=t$, $y=t^\sigma v$. As functions of $\sigma$ the leading exponents $u,b$ are maxima of finitely many affine functions. We have

$$
\begin{aligned}
K&=1+(1-m)\sigma,\\
b&=\max(\deg A-\ell\sigma,\deg B+\sigma,\deg C+D\sigma).
\end{aligned}
$$

Here $u>0$ by the two axis terms of $P$, and $b>0$ with $b\ge K$. Indeed $\max(n-\ell\sigma,D\sigma)-K$ has minimum $((n-1)(D-1)-1)/(\ell+D)\ge0$ at $\sigma=n/(\ell+D)$. Wherever the leading terms are single monomials their $v$-exponents are the slopes of $u,b$, so (766) gives $u'b-ub'=0$ with derivatives in $\sigma$. Checking rational $\sigma$ in each interval suffices. By continuity

$$
u(\sigma)=\alpha b(\sigma),\qquad \alpha\in\mathbb Q_{>0}.
\qquad\text{(767)}
$$

An integer $\alpha$ would let us subtract a scalar multiple of $Q^\alpha$ at $\sigma=0$ to lower the $Z$-degree. Hence $\alpha$ is nonintegral. Holding $Z$ fixed and taking $y=t$ or $t^{-1}$ gives the same ratio by the two limiting slopes. In those comparisons $K$ is $1-m$ or $m-1$ and $b$ is $D$ or $\ell$, so (766) still applies. The coefficients at the two extremes of $P$ in $y$ are proportional to $C^\alpha$ and $A^\alpha$.

### Why a square appears

As $\sigma$ increases, dominance passes from $A$ to $C$. A tie of just two terms gives a Laurent binomial $f$ with a simple nonzero root, impossible by (766)–(767). All three lines must meet. There

$$
v^\ell f(v)=a_0+b_0v^N+c_0v^M,\qquad a_0 b_0 c_0\ne0.
$$

Every root multiplicity is divisible by the denominator of $\alpha$. The derivative has only simple nonzero roots. Therefore that denominator is two and every root is double. At each root both $v^{M-N}$ and $v^N$ are determined by the two equations for a double root. There are at most $\gcd(M,N)$ such roots. Since $M/2$ are needed and $0<N<M$, we get $N=M/2$, $D=N+1$ and $b_0^2=4a_0c_0$.

The extreme coefficients of $P$ force $A=a^2$, $C=g^2$ in $\mathbb C[Z]$. The triple tie gives $\deg B=\deg a+\deg g$. Choose signs so the top term cancels in $R=B-2ag$. Then

$$
\begin{aligned}
Q&=y^{1-N}(a(Z)+y^N g(Z))^2+yR(Z),\\
e&=\deg a\ge1,\quad l=\deg g\ge0,\\
d&=\deg R\lt e+l,\quad R(0)=B(0)\ne0 .
\end{aligned}
\qquad\text{(768)}
$$

### Finite roots of the top coefficient

At a root $\xi$ of $g$ put $k=\mathop{\mathrm{ord}}\nolimits _ \xi g$ and $h_0=\mathop{\mathrm{ord}}\nolimits _ \xi R$. We claim

$$
2k\le(N+1)h_0 .
\qquad\text{(769)}
$$

Otherwise $h_0<k$ so $\mathop{\mathrm{ord}}\nolimits_\xi B=h_0$. Take $y=t$, $Z=\xi+t^{-\lambda}v$ with $\lambda=N/(2k-h_0)$. The two top terms have the same exponent

$$
\begin{aligned}
b&=1-\lambda h_0=N+1-2k\lambda>0,\\
f(v)&=b_1v^{h_0}+c_1v^{2k},\qquad b_1c_1\ne0.
\end{aligned}
$$

The $A$ term is lower and $K=1-m-\lambda<0$. In $P$, the coefficient at $y^{\alpha(N+1)}$ is proportional to $g^{2\alpha}$. Its first term at $\xi$ supplies $v^{2k\alpha}$ at exponent $\alpha b$ in $t$. Smaller powers of $y$ cannot cancel it. In general the exponent for $v^i$ is at most $\alpha(N+1)-\lambda i$. Hence $u\ge\alpha b$, and strict inequality forces $\deg h<2k\alpha$. But (766) gives $\deg h=2ku/b$, ruling out strict inequality. Equality is impossible too, by a simple nonzero root of $f$ and nonintegrality of $\alpha$. This proves (769).

Sum (769) over the distinct roots. We obtain $2l\le(N+1)d$. At the triple tie

$$
\sigma=\frac{e-l}{N},\qquad
d+\sigma\ge\frac{(N-1)d+2e}{2N}>0 .
\qquad\text{(770)}
$$

### A branch at infinity

Use this $\sigma$ with $Z=t$, $y=t^\sigma v$. The top exponent of $Q$ is $b_\ast=2e+(1-N)\sigma$. Cancel the square along a formal branch and then move away from it by setting

$$
\begin{aligned}
v_0(t)^N&=-\frac{a(t)}{t^{e-l}g(t)},\\
\lambda&=\frac{e+l-d}{2}>0,\qquad v=v_0(t)+t^{-\lambda}W .
\end{aligned}
\qquad\text{(771)}
$$

The first equation has a unit solution in $\mathbb C[[t^{-1}]]$. Its constant term is a simple root of the binomial inside the top square. The leading coefficient of $Q$ in $W,t$ is now $f(W)=c_2W^2+c_3$ with $c_2c_3\ne0$. Indeed the square contributes at $b_\ast-2\lambda=d+\sigma=b>0$, just where the term $yR(t)$ contributes its nonzero constant in $W$. By (765) the new $K$ is $1+(1-m)\sigma-\lambda$. If $e+l\ge2$ then

$$
b-K=\frac{d+e+l}{2}-1+\frac{m(e-l)}N\ge0 .
\qquad\text{(772)}
$$

This is immediate for $e\ge l$. For $e<l$ use $m/N<1/2$ to get a strict lower bound $d/2+e-1$.

Before (771), $P$ has leading exponent $\alpha b_\ast$ and leading coefficient vanishing to order $2\alpha$ at $v_0(\infty)$ by (766). After substitution the exponent for $W^i$ is at most $\alpha b_\ast-\lambda i$, with equality for $i=2\alpha$. This follows by expanding Laurent monomials about the unit $v_0(t)$. Only finitely many powers of $W$ contribute at each exponent of $t$. Thus $u\ge\alpha b$. If $e+l\ge2$, (772) allows (766). Strict inequality $u>\alpha b$ would give $\deg h<2\alpha$ while (766) gives $2u/b$. Equality contradicts the simple roots of $f$.

We are left with $e=1$, $l=0$, hence $n=2$, $a=a_\ast Z$, $g=c_\ast$ and $R=d_\ast$ constant. This is (763). Conversely put $P_0=a_\ast x+c_\ast y^{m+1}$. The pair $P_0,Q$ has determinant $a_\ast d_\ast$ and recovers $y$ and then $x$ polynomially. In these coordinates every other mate has nonzero constant partial derivative in $P_0$, so is a nonzero scalar multiple of $P_0$ plus a polynomial in $Q$. This proves the theorem.

## An application to construction

**[Q0060](../../cases/Q0060.md), Corollary 277.** The [two-chart construction](../finite-maps/quotient.md#the-two-charts-and-the-quotient) motivates the following component. For even $m\ge2$ put $n=2(m-1)$, $\ell=mn$, $Z_0=2xy^m-1$. Take an odd polynomial $B_0$ and an even polynomial $C_0$ with $B_0(1)C_0(1)\ne0$. Set

$$
\begin{aligned}
Q={}&y^{-\ell}(Z_0^2-1)^n Z_0^{2(m+2)}\\
&+y B_0(Z_0)+y^{\ell+2} C_0(Z_0).
\end{aligned}
\qquad\text{(762)}
$$

The expression is polynomial because $Z_0^2-1=4xy^m(xy^m-1)$. The weights for $(-m,1)$ are $-\ell,1,\ell+2$. The degrees on the two axes are $n,\ell+2$. But the first summand gives $x$-degree $2n+2(m+2)=6m>n$, with no cancellation by the other weights. In (763), even after exchanging the axes, the full $x$-degree equals the degree on $y=0$. There is no polynomial mate for (762), even without any symmetry requirement on that mate.

## Sources

### OkaPowers

Mutsuo Oka. [On the boundary obstructions to the Jacobian problem](https://doi.org/10.2996/kmj/1138036806). Kodai Mathematical Journal 6 (1983), 419–433. Proposition (2.7), pp. 420–421, on proportional powers of weighted homogeneous rational functions.

### PlanarWeight

Felipe Santibáñez-Leal. [Planar Keller Maps after the Counterexample: Weight-Class Exclusions, a Chart Atlas, and a Conditional Exclusion of the Degree Pair (72,108) by Independent Proofs of Cases 1 and 2](https://doi.org/10.5281/zenodo.24358296). Zenodo preprint, v0.38, 19 November 2026. §4.2, pp. 13–15, Theorems 4.3–4.6, and the author's comparison in §8, p. 62. Only the general support conditions enter here.

### BLMass

V. V. Bavula and V. Levandovskyy. [A Remark on the Dixmier Conjecture](https://doi.org/10.4153/S0008439519000122). Canadian Mathematical Bulletin 63 (2020), 6–12. [Published text](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/9B13849B2F981EF776E9D1F5098829A5/S0008439519000122a.pdf/remark_on_the_dixmier_conjecture.pdf), pp. 7 and 11, Theorem 1.1 and Corollary 2.3.

### GGVMass

Jorge A. Guccione, Juan J. Guccione and Christian Valqui. [Number of homogeneous components of counterexamples to the Dixmier conjecture](https://arxiv.org/abs/2402.11135v1). Preprint, 2024, §4, Theorem 4.2, Corollary 4.3 and Remark 4.4, p. 12. [Journal record](https://doi.org/10.1080/00927872.2024.2407991), Communications in Algebra 53 (2025), 1307–1319. Numbering follows v1.

### ShaikMass

Idris Ali Shaik. [The rank-one Dixmier conjecture for elements of mass at most six](https://hexagonmath.org/2610.00273v1). Hexagon preprint v1, posted 15 October 2026. [Theorems 1.1 and 1.2](https://hexagonmath.org/pdf/2610.00273v1#page=2), pp. 2–3. We compare the statements only. We have not checked the proof or the reported formalization. The [disclosure](../../guides/README.md#preprint-disclosures) lists a mix of human and AI writing and human understanding of all parts.
