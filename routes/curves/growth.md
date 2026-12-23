# Valuations at infinity and degree growth

[Survey](../../README.md) · [Curves and infinity](../README.md#curves-and-infinity) · [Notation](../../guides/README.md) · [Evidence](../../guides/README.md#how-to-weigh-the-evidence) · [Sources](#sources)

What does iterating a polynomial map of the plane reveal about its behavior at infinity? The degrees of the iterates have an exponential growth rate $\lambda_1$, possibly one. Favre and Jonsson attach to that rate a valuation fixed up to scaling by the map. When $\lambda_1>1$, the change of variables formula forces one of its two numerical invariants, the thinness, to vanish for Keller maps. The other invariant, the skewness, is then zero for automorphisms. A positive value in this setting would certify a counterexample. A [preprint by Adachi](#kellereigen) narrows the search to infinitely singular valuations.

Work over $\mathbb C$. In this chapter $F$ is a dominant polynomial self-map of the plane, with source and target **identified**. Composing with different automorphisms on the two sides preserves invertibility but changes the iterates. The main sources are [Favre and Jonsson 2007](#eigenval), called *Eigenvaluations* below, and [Favre and Jonsson 2011](../analysis/escape.md#favredyn), called *Compactifications*. We report their theorems and explain the decisive steps. The proofs in those papers were not checked in full.

## Two dynamical degrees

Let $\deg F$ be the larger degree of the two components. The **first dynamical degree** is

$$
\lambda_1=\lim_{n\to\infty}(\deg F^n)^{1/n}.
$$

The limit exists because $\deg F^{n+m}\le\deg F^n\deg F^m$. The **second dynamical degree** $\lambda_2$ is the number of points in a general fiber, called $N$ elsewhere in the survey. Both are unchanged by conjugation with a polynomial automorphism. They satisfy $\lambda_2\le\lambda_1^2$ by Bézout's theorem applied to the iterates.

Two running examples have small degree.

* The Hénon map $h=(y,\ y^2-x)$ is an automorphism with Jacobian one. The second component of $h^n$ satisfies $y_n=y_{n-1}^2-y_{n-2}$, so $\deg h^n=2^n$. Here $\lambda_1=2$, $\lambda_2=1$.
* The map $f=(y,\ y^3-x^2)$ has Jacobian $2x$ and is not a Keller map. The recursion $y_n=y_{n-1}^3-y_{n-2}^2$ gives $\deg f^n=3^n$. Here $\lambda_1=3$, $\lambda_2=2$.

**Growth ([Eigenvaluations, Theorem A′, p. 310](#eigenval)).** The number $\lambda_1$ is a quadratic integer. If $\lambda_1>1$, either $\lambda_1^n\le\deg F^n\le D\lambda_1^n$ for a constant $D$, or $F$ is conjugate by a polynomial automorphism to a **skew product** $(P(x),Q(x,y))$. When $\lambda_2<\lambda_1^2$, [Boucksom, Favre and Jonsson](#bfjgrowth) give the sharper estimate

$$
\deg F^n=b\thinspace\lambda_1^n+O(\lambda_2^{n/2}),\qquad b>0 .
$$

[Compactifications, Theorem B, p. 212](../analysis/escape.md#favredyn), adds that the degrees satisfy a linear recursion with integer coefficients. Its order can exceed two.

**The extreme case ([Compactifications, Theorem C, p. 213, and Propositions 5.1–5.3, p. 228](../analysis/escape.md#favredyn)).** Suppose $\lambda_2=\lambda_1^2$. If $\deg F^n/\lambda_1^n$ is unbounded, $F$ is conjugate to a skew product with $\deg P=\lambda_1$. If it is bounded and $\lambda_1>1$, then $F$ is proper. If $\deg F^n$ itself is bounded, $F$ is an automorphism.

## The tree of valuations at infinity

A compactification of the plane by blowing up points at infinity has finitely many boundary curves. We call each of them a **prime at infinity**. The tree records the primes of all these compactifications together.

Here a **valuation** on $\mathbb C[x,y]$ means a real semivaluation trivial on nonzero constants. We allow the value $+\infty$ on a nonzero polynomial, and convergence means pointwise convergence on polynomials. A valuation $\nu$ on $\mathbb C[x,y]$ is centered at infinity if $\nu(L)<0$ for a general affine function $L$. Normalize it by $\nu(L)=-1$. These valuations form the space $\mathcal V_0$. For a prime $E$ put

$$
b_E=-\mathop{\mathrm{ord}}\nolimits_E(L),\qquad
\nu_E=b_E^{-1}\mathop{\mathrm{ord}}\nolimits_E .
$$

The line at infinity of the projective plane gives $\nu_E=-\deg$. Write $\nu\le\mu$ if $\nu(P)\le\mu(P)$ for every polynomial $P$. With this order $\mathcal V_0$ is a tree with root $-\deg$. Besides the **divisorial** valuations proportional to some $\mathop{\mathrm{ord}}\nolimits_E$, it contains three kinds of limits ([Compactifications, §§1.2–1.3, pp. 215–216](../analysis/escape.md#favredyn)).

* An **irrational** valuation is monomial at the intersection of two primes, with weights of irrational ratio.
* A **curve** valuation evaluates a polynomial on a formal branch at infinity and divides its order by the intersection multiplicity of the branch with the line at infinity. A polynomial vanishing on the branch has value $+\infty$.
* An **infinitely singular** valuation is $P\mapsto\mathop{\mathrm{ord}}\nolimits_{x=\infty}P(x,\varphi(x))$ up to scaling, in suitable affine coordinates with $x$ having a pole, for a series $\varphi$ in fractional powers of $x$ whose strictly decreasing rational exponents have unbounded denominators.

Two functions measure the distance from the root.

* **Skewness** $\alpha$ decreases from $\alpha(-\deg)=1$. If two primes $E,E'$ meet, then $\lvert\alpha(\nu_E)-\alpha(\nu_{E'})\rvert=1/(b_Eb_{E'})$. It is also a self-intersection number. On a compactification containing $E$ let $Z_E$ be the divisor at infinity with $Z_E\cdot D=\mathop{\mathrm{ord}}\nolimits_E(D)$ for every $D$ supported at infinity. Then $\alpha(\nu_E)=Z_E^2/b_E^2$ ([Compactifications, Lemma A.2, p. 243](../analysis/escape.md#favredyn)).
* **Thinness** $A$ increases from $A(-\deg)=-2$. On a prime it is the normalized log discrepancy of the area form,

$$
A(\nu_E)=\frac{a_E}{b_E},\qquad a_E=1+\mathop{\mathrm{ord}}\nolimits_E(dx\wedge dy).
$$

Thus $A(\nu_E)=0$ exactly when $dx\wedge dy$ has a simple pole along $E$. The two functions are related by $A(\nu)=-2-\int_{-\deg}^{\nu}m\thinspace d\alpha$, where the multiplicity $m\ge1$ is nondecreasing on the tree ([Eigenvaluations, Theorem A.3, p. 341](#eigenval)). It is a finite integer on divisorial and irrational valuations and infinite at infinitely singular ends ([Compactifications, p. 230](../analysis/escape.md#favredyn)).

**The subtree.** Let $\mathcal V_1$ be the set of $\nu\in\mathcal V_0$ with $\alpha(\nu)\ge0$ and $A(\nu)\le0$. [Eigenvaluations, Theorem A.7, p. 342](#eigenval), shows that it is a subtree and lists its ends.

| End of the subtree | Skewness | Thinness |
| --- | --- | --- |
| Pencil valuation of a rational pencil with one place at infinity | $0$ | $<0$ |
| Divisorial valuation of a prime along which $dx\wedge dy$ has a simple pole | $>0$ | $0$ |
| Infinitely singular | $\ge0$ | $\le0$ |

The simplest pencil valuation belongs to the lines $x=\text{const}$. It has $\nu(x)=0$, $\nu(y)=-1$, $\alpha=0$, $A=-1$.

## The action of a nonproper map

Pull functions back by $F$ and evaluate. For $\nu\in\mathcal V_0$ put

$$
d(F,\nu)=-\nu(L\circ F)\ge0,\qquad
F_\ast\nu(P)=\nu(P\circ F),\qquad
F_\bullet\nu=\frac{F_\ast\nu}{d(F,\nu)} .
$$

The last expression is a point of $\mathcal V_0$ whenever $d(F,\nu)>0$. We use the pullback convention of [Eigenvaluations, p. 334](#eigenval). [Compactifications, §2.1, p. 218](../analysis/escape.md#favredyn), sets $F_\ast\nu=0$ when $d(F,\nu)=0$. On the positive locus the conventions agree. For the root, $d(F,-\deg)=\deg F$. Composing gives

$$
\deg F^n=\prod_{k=0}^{n-1}d\big(F,F_\bullet^k(-\deg)\big).
$$

So the degrees of all iterates can be read along **one orbit** in the tree.

If $d(F,\nu_E)=0$, a general point of $E$ is sent to the finite plane. By [Compactifications, Proposition 2.1, p. 218](../analysis/escape.md#favredyn), such an $E$ exists exactly when $F$ is not proper. [Eigenvaluations, Proposition 7.2, pp. 334–335](#eigenval), describes the valuations where $d(F,\cdot)$ first reaches zero. There are finitely many. Each corresponds to a prime mapped onto a rational curve in the target with one place at infinity. These curves lie in the [nonproperness set](boundary.md).

**The subtree survives ([Compactifications, Proposition 2.2, p. 219](../analysis/escape.md#favredyn)).** For every dominant $F$, proper or not, $d(F,\cdot)>0$ on $\mathcal V_1$ and $F_\bullet$ maps $\mathcal V_1$ into itself. The proof starts with the valuations that have $A<0$ and are negative on every nonconstant polynomial. If $\nu$ is negative on $P\circ F$ for all such $P$, then $F_\bullet\nu$ is negative on all such $P$. The bound on $A$ comes from the next formula, and $\mathcal V_1$ is the closure of this set. To obtain strict positivity on the closure, use [Eigenvaluations, Theorems 7.3–7.4, p. 336](#eigenval). The continuous extension of $F_\bullet$ preserves the closed subtree but sends each first zero to a curve valuation, which lies outside the subtree.

## The Jacobian formula

**([Eigenvaluations, Lemma 7.6, p. 337](#eigenval)).** On the locus $d(F,\nu)>0$, in particular on $\mathcal V_1$,

$$
A(\nu)+\nu(JF)=d(F,\nu)\thinspace A(F_\bullet\nu).
$$

We use only the positive locus even though the printed statement names its closure. At a first zero, extending the normalized action does not define the product $0\cdot\infty$. For instance, for $F=(x,xy)$ and monomial weights $\nu_t(x)=t$, $\nu_t(y)=-1$ with $0<t\le1$, one has $d=1-t$, $A=t-1$ and $\nu_t(JF)=t$. At $t=1$ the left side equals one and the quotient defining $F_\bullet$ is undefined.

The paper reduces this to the change of variables formula. For divisorial valuations the calculation is short. Let $F$ map a prime $E$ onto a prime $E'$ and let $k$ be the coefficient of $E$ in the pullback of $E'$. Then $F_\ast\mathop{\mathrm{ord}}\nolimits_E=k\mathop{\mathrm{ord}}\nolimits_{E'}$, so $k\thinspace b_{E'}=b_E\thinspace d(F,\nu_E)$. At a general point of $E$ the order of the pullback of $du\wedge dv$ is $k(a_{E'}-1)+k-1$. It also equals $a_E-1+\mathop{\mathrm{ord}}\nolimits_E(JF)$. Hence $a_E+\mathop{\mathrm{ord}}\nolimits_E(JF)=k\thinspace a_{E'}$. Divide by $b_E$.

**Constant Jacobian.** For every Keller map, invertible or not, $\nu(JF)=0$. Where $d(F,\nu)>0$ the map divides thinness by the local degree growth,

$$
A(F_\bullet\nu)=\frac{A(\nu)}{d(F,\nu)},\qquad
A\big(F_\bullet^n(-\deg)\big)=-\frac{2}{\deg F^n}.
$$

One immediate consequence is that a Keller map of degree at least two contracts the line at infinity of the projective plane. Otherwise $-\deg$ would be fixed by $F_\bullet$, and the formula would give $-2=-2/\deg F$.

**Primes sent to the finite plane (project argument, checked).** Let $F$ be a Keller map and $E$ a prime at infinity with $d(F,\nu_E)=0$. Then $A(\nu_E)\ge1/b_E>0$. Indeed $P,Q$ are regular at a general point of $E$, so $dP\wedge dQ$ has order at least zero along $E$. It is a nonzero constant times $dx\wedge dy$. Hence $a_E\ge1$. This agrees with the fact that such primes lie outside $\mathcal V_1$. An automorphism has no such prime.

## A Hénon map computed by hand

Take $h=(y,\ y^2-x)$ and use coordinates $z=1/y$, $w=x/y$ at the point $p=[0:1:0]$ at infinity. The boundary is $z=0$. The lift of $h$ is

$$
(z,w)\longmapsto\left(\frac{z^2}{1-zw},\ \frac{z}{1-zw}\right).
$$

It fixes $p$, is superattracting there, and contracts the line at infinity to $p$. Its Jacobian determinant is $z^3/(1-zw)^3$, while $dx\wedge dy=z^{-3}dz\wedge dw$. The pullback therefore preserves the form.

**First step in the tree.** For $0\le t\le1$ let $\nu_t$ be the monomial valuation with $\nu_t(z)=1$, $\nu_t(w)=t$. It has $\nu_t(x)=t-1$, $\nu_t(y)=-1$. The segment joins $-\deg$ at $t=0$ to the pencil valuation of $x=\text{const}$ at $t=1$. The exceptional curve of the blowup of $p$ gives the endpoint, so

$$
\alpha(\nu_t)=1-t,\qquad A(\nu_t)=-2+t .
$$

Since $h^\ast x=y$ and $h^\ast y=y^2-x$, we get $d(h,\nu_t)=2$. The image $v=h_\bullet(-\deg)$ satisfies

$$
v(x)=-\tfrac12,\qquad v(y)=-1,\qquad v(y-x^2)=-\tfrac12 .
$$

The last value holds because $(y-x^2)\circ h=-x$. A monomial valuation with the same weights on $x,y$ would give $-1$. So the path from the root to $v$ first follows $\nu_t$ up to $t=1/2$ and then turns toward the curve $y=x^2$. The multiplicity is one on the first part and two on the second. In the coordinates $(x,y-x^2)$ the valuation $v$ is half of minus the degree. Hence $b=2$, $a=-2$ and $A(v)=-1$. The integral formula gives $-2+\tfrac12+2\big(\tfrac12-\alpha(v)\big)=-1$, so $\alpha(v)=1/4$.

**All steps.** An automorphism preserves the intersection numbers that define skewness. Hence $\alpha(h_\bullet\nu)=\alpha(\nu)/d(h,\nu)^2$, in agreement with $1/4$. On the whole orbit of the root $d(h,\cdot)=2$.

| Valuation | Skewness | Thinness |
| --- | --- | --- |
| $-\deg$ | $1$ | $-2$ |
| $h_\bullet(-\deg)$ | $1/4$ | $-1$ |
| $h_\bullet^n(-\deg)$ | $4^{-n}$ | $-2^{1-n}$ |
| Limit $\nu_\ast$ | $0$ | $0$ |

**The limit as a series (project argument, checked).** It suffices to calculate far enough to determine orders of polynomials. In generalized series with rational exponents ordered from largest to smallest, put

$$
T(x)=\sum_{j\ge1}2^{1-j}x^{-1+3/2^j},\qquad Y(x)=x^2-T(x).
$$

The exponents of $T$ decrease to $-1$ and have unbounded denominators. The series begins with $x^{1/2}+\tfrac12x^{-1/4}$. Put $u=Y(x)$. We claim $T(u)=x+O(x^{-2})$, where the error has no exponent above $-2$. Indeed $u^{1/2}=x-T(x)/(2x)+O(x^{-2})$. For $j\ge2$ replacing $u$ by $x^2$ in the corresponding term of $T(u)$ makes an error of order at most $x^{-2}$. The resulting terms sum to $T(x)/(2x)$, cancelling the correction. These expansions are well defined since the supports are reverse well ordered and the binomial corrections lower exponents by at least $3/2$ per step.

Now $h(x,u)=(u,u^2-x)$ and $u^2-x=Y(u)+O(u^{-1})$. For any nonzero polynomial $P$, factor $P(u,v)$ in $v$ over the Puiseux series at infinity. By Newton–Puiseux each root has bounded denominators, so its difference from $Y(u)$ has a leading exponent strictly above $-1$. Replacing $Y(u)$ by $u^2-x$ preserves the order of every factor. Substituting $u\sim x^2$ doubles orders. Hence

$$
\nu(P)=\tfrac12\mathop{\mathrm{ord}}\nolimits_{x=\infty}P(x,Y(x))
\quad\text{satisfies}\quad h_\ast\nu=2\nu.
$$

This normalized valuation dominates $-\deg$, hence also each $h_\bullet^n(-\deg)$ by pullback and division by the same factor two. By [Compactifications, Theorem 2.4 and Example 2.12, pp. 219 and 221](../analysis/escape.md#favredyn), the orbit converges to an infinitely singular valuation. This limit is maximal in the tree, so it equals $\nu$.

## Eigenvaluations

**Existence ([Compactifications, Proposition 2.3, p. 219](../analysis/escape.md#favredyn)).** For every dominant $F$ there is $\nu_\ast\in\mathcal V_1$ with

$$
F_\ast\nu_\ast=\lambda_1\nu_\ast .
$$

It is called an **eigenvaluation**. The proof uses the regular tree map property. Each segment of $\mathcal V_1$ admits a finite subdivision on whose pieces $F_\bullet$ is a homeomorphism onto its image ([Definition 4.4 and Theorem 7.4](#eigenval)).

**Uniqueness and attraction ([Theorem 2.4, p. 219](../analysis/escape.md#favredyn)).** If $\lambda_2<\lambda_1^2$, then $\nu_\ast$ is the only valuation in $\mathcal V_0$ with $\alpha\ge0$ and this equation. If $\alpha(\nu)>0$, then $F_\bullet^n\nu\to\nu_\ast$. At most one valuation with $\alpha=0$ is not attracted, and that one is fixed.

The decisive step turns valuations into divisor classes. By the Hodge index theorem the intersection form on classes at infinity has one positive direction. For $\lambda_2<\lambda_1^2$ the spectral theorem for the induced operators on the completed space of divisor classes gives convergence after rescaling ([Compactifications, Theorem A.8, p. 245](../analysis/escape.md#favredyn)). The hypothesis is needed. For $(x^2,y^2)$ one has $\lambda_2=\lambda_1^2=4$, and every monomial valuation with nonpositive weights in $x,y$ is fixed.

**Types and local forms.** Assume $\lambda_2<\lambda_1^2$. Curve valuations do not occur. The table combines [Propositions 2.5 and 2.6, p. 220, and Theorems 3.1, 4.1 and 4.3, pp. 222–225](../analysis/escape.md#favredyn).

| Type | Degrees | Lift to a suitable compactification |
| --- | --- | --- |
| Divisorial | $\lambda_1$ an integer, $\lambda_1\le\lambda_2$ | A prime $E_\ast$ is mapped onto itself |
| Irrational | $\lambda_1$ irrational | $(z^aw^b,\ z^cw^d)$ at the intersection of two primes |
| Infinitely singular | $\lambda_1$ an integer | $(z^{\lambda_1},\ \mu z^cw+P(z))$ at a point of one prime $z=0$ |

In the last row $c\ge1$, $\mu\ne0$ and $P$ is a nonzero polynomial with $P(0)=0$. In the last two rows the fixed point is superattracting. If $F$ is not conjugate to a skew product, some iterate contracts **every** prime of the compactification to it.

The inequality in the first row is a count of sheets. The number $\lambda_1$ is the coefficient of $E_\ast$ in its own pullback, and this is at most the topological degree near $E_\ast$. It follows that $\nu_\ast$ is not divisorial when $\lambda_2<\lambda_1$. If in addition $\lambda_1$ is an integer, $\nu_\ast$ is infinitely singular ([Example 2.13, pp. 221–222](../analysis/escape.md#favredyn)).

**The two examples.** For both $h$ and $f$ the eigenvaluation is infinitely singular. Their thinness differs. From $f_\ast\nu_\ast=3\nu_\ast$ we get $\nu_\ast(y)=3\nu_\ast(x)$, so $\nu_\ast(x)=-1/3$ and $\nu_\ast(y)=-1$. The Jacobian formula reads $A(\nu_\ast)-\tfrac13=3A(\nu_\ast)$. Hence $A(\nu_\ast)=-1/6$ for $f$, compared with $0$ for the Keller map $h$.

**The exponent for a Keller map (project argument, checked).** Suppose $\nu_\ast$ is infinitely singular and $F$ is a Keller map in the form of the last row. Let $E$ be the prime $z=0$. Comparing orders of $dx\wedge dy$ before and after pullback gives $\lambda_1(a_E-1)+(\lambda_1-1)+c=a_E-1$, or

$$
c=-a_E(\lambda_1-1).
$$

For $h$ on the projective plane, $a_E=-2$, $\lambda_1=2$ and $c=2$. This matches the order $\lambda_1-1+c=3$ of the determinant above. The relation is satisfied by automorphisms and gives no contradiction.

## What follows for a Keller map

**The second degree is at most the first.** [Zhang, Theorem, pp. 1–2](#zhangdeg), proves that a Keller pair $(P,Q)$ over an algebraically closed field of characteristic zero satisfies

$$
[k(x,y):k(P,Q)]\le\min(\deg P,\deg Q).
$$

Every iterate of a Keller map is a Keller map, and its field degree is $\lambda_2^n$. So $\lambda_2^n\le\deg F^n$. Taking roots gives

$$
\lambda_2\le\lambda_1 .
$$

The identity has $\lambda_1=\lambda_2=1$. Without the Keller hypothesis even the weak inequality can fail, as $(x^2,y^2)$ has $\lambda_2=4>\lambda_1=2$.

**Noninvertible Keller maps.** Suppose $F$ is a noninvertible Keller map. Then $\lambda_2\ge2$, since a [birational Keller map is an automorphism](../foundations/scope.md#equivalent-endpoints-over-the-complex-numbers). Consequently $\lambda_1\ge2$ and $\lambda_2\le\lambda_1<\lambda_1^2$. The following statements are direct consequences of the results above.

* The eigenvaluation $\nu_\ast$ is unique among normalized valuations with nonnegative skewness. It attracts every valuation of positive skewness.
* Its thinness is zero. The Jacobian formula at $\nu_\ast$ reads $A(\nu_\ast)=\lambda_1A(\nu_\ast)$.
* It is an end of $\mathcal V_1$, because $A$ increases strictly away from the root.
* It is not a pencil valuation, since those in $\mathcal V_1$ have $A<0$.
* It is not irrational. If $E$ and $E'$ meet, one of $\nu_E,\nu_{E'}$ lies above the other in the tree, so the rational numbers $A(\nu_E)$ and $A(\nu_{E'})$ differ. The thinness of a normalized monomial valuation at the intersection interpolates linearly between them. It is irrational when the ratio of weights is, and cannot be zero.
* It is therefore divisorial or infinitely singular, the only types left in the [table above](#eigenvaluations). In both, $\lambda_1$ is an integer.
* For some constant $D$ and all $n$, $\lambda_1^n\le\deg F^n\le D\lambda_1^n$. The other alternative in Theorem A′ is a skew product. Its Jacobian $P'(x)\thinspace\partial_yQ$ is constant only if $P$ is affine and $Q=cy+q(x)$, which gives an automorphism.

The strict inequality $\lambda_2<\lambda_1^2$ can also be obtained without Zhang's theorem. In Theorem C a skew product or a map with bounded degrees would be an automorphism here. In the remaining case $F$ is proper, and a [proper Keller map is an automorphism](../foundations/scope.md#equivalent-endpoints-over-the-complex-numbers).

**What automorphisms already satisfy.** Every item in the list also holds for plane automorphisms with $\lambda_1>1$. For them [Compactifications, Example 2.12, p. 221](../analysis/escape.md#favredyn), adds that $\nu_\ast$ is infinitely singular with $\alpha(\nu_\ast)=0$. The list therefore describes noninvertible Keller maps without separating them from automorphisms.

## Strict inequality for noninvertible Keller maps

**[Adachi, Theorem 1.2, p. 2](#kellereigen).** The preprint states that every noninvertible Keller map of $\mathbb C^2$ satisfies

$$
\lambda_2<\lambda_1 .
$$

This eliminates the divisorial alternative in the [list above](#what-follows-for-a-keller-map). A divisorial eigenvaluation would give $\lambda_1\le\lambda_2$ by the sheet count in [Compactifications, Proposition 2.6, p. 220](../analysis/escape.md#favredyn). Thus the eigenvaluation in $\mathcal V_1$ must be **infinitely singular**. The result gives no example of a noninvertible Keller map.

**Where strictness enters.** The proof compares thinness and skewness on the segment from $-\deg$ to $\nu_\ast$. Write $\mu\wedge\nu$ for the last common point of the paths from the root to $\mu$ and $\nu$. Let $Z_\nu$ denote the class at infinity attached to a normalized valuation. On a model containing $E$, the divisor $Z_E/b_E$ represents $Z_{\nu_E}$. For $\mu\in\mathcal V_0$ the intersection number is

$$
Z_{\nu_E}\cdot Z_\mu=\alpha(\nu_E\wedge\mu)
$$

by [Compactifications, Lemma A.2, p. 243](../analysis/escape.md#favredyn) and [Adachi, (2.1), p. 3](#kellereigen).

**Positive skewness.** If $\alpha(\nu_\ast)>0$, the ratio $-A/\alpha$ attains its maximum $M$ on this segment at a divisorial valuation $\nu'$ with $A(\nu')<0$. Write $\nu'=\nu_{E'}$. For each prime $E_i$ mapping onto $E'$ let $\nu_i=\nu_{E_i}$ and let $f_i$ be the degree of the map on the prime. [Lemma 2.2 and Proposition 3.1, pp. 4–6](#kellereigen) give the following comparison with weights $w_i=f_i b_{E_i}/b_{E'}$.

$$
\begin{gathered}
\lambda_2\lvert A(\nu')\rvert=\sum_i w_i\lvert A(\nu_i)\rvert\\
{}\le M\sum_i w_i\alpha(\nu_i\wedge\nu_\ast)
< M\lambda_1\alpha(\nu').
\end{gathered}
$$

For the equality, the ramification indices $e_i$ satisfy $a_{E_i}=e_i a_{E'}$ and $\sum_i e_i f_i=\lambda_2$. The first inequality uses $A(\nu_i\wedge\nu_\ast)\le A(\nu_i)<0$ and the choice of $M$.

For the second, intersect $F^\ast Z_{\nu'}$ with $Z_{\nu_\ast}$. By adjointness the result is $\lambda_1\alpha(\nu')$. The primes $E_i$ contribute the weighted sum of skewnesses. At least one prime mapped onto a curve in the finite plane contributes a further positive term. Since $M\alpha(\nu')=\lvert A(\nu')\rvert$, this gives the claim.

**Zero skewness.** If $\alpha(\nu_\ast)=0$, the endpoint is infinitely singular by the [table of ends](#the-tree-of-valuations-at-infinity) and $A(\nu_\ast)=0$. [Lemmas 4.1–4.2 and the proof of Theorem 1.2, pp. 6–7](#kellereigen) give a starting point $\nu_0<\nu_\ast$ whose normalized iterates increase to $\nu_\ast$. Taking $\nu_0$ close enough, we have $d(F,\cdot)=\lambda_1$ on $[\nu_0,\nu_\ast]$.

The [argument on p. 7](#kellereigen) uses lower semicontinuity of the local multiplicity and its infinite value at $\nu_\ast$ to show that $m$ is unbounded **before** the endpoint, on $[\nu_0,\nu_\ast)$. Put $C=2/\alpha(\nu_0)$. Choose a divisorial $\nu'\in(\nu_0,\nu_\ast)$ with $m(\nu')>C$, then choose $n$ with $F_\bullet^n\nu_0>\nu'$. Integrating $m$ from $\nu'$ to $\nu_\ast$ gives the first inequality below. The second comes from the pullback estimate for $F^n$, since $F_\ast^n\nu_0=\lambda_1^n F_\bullet^n\nu_0$ and $\nu'\wedge F_\bullet^n\nu_0=\nu'$.

$$
\lambda_2^n m(\nu')\alpha(\nu')
\le \lambda_2^n\lvert A(\nu')\rvert
\le C\lambda_1^n\alpha(\nu').
$$

Now $\alpha(\nu')>0$ and $m(\nu')>C$ force $\lambda_2<\lambda_1$.

## A criterion for a counterexample

**([Compactifications, Proposition 2.8, pp. 220–221](../analysis/escape.md#favredyn)).** Let $F$ be a dominant polynomial map with $\lambda_1>1$. Suppose some $\nu_\ast\in\mathcal V_0$, divisorial or not, satisfies

$$
F_\ast\nu_\ast=\lambda_1\nu_\ast,\qquad
\alpha(\nu_\ast)>0=A(\nu_\ast).
$$

Then $F$ is a noninvertible Keller map.

*Decisive step.* The Jacobian formula gives $\nu_\ast(JF)=0$. In $\mathcal V_1$ positive skewness implies $\nu(P)\le-\alpha(\nu)\deg P$ for every nonconstant polynomial $P$ ([Eigenvaluations, Theorem A.7(ii), p. 342](#eigenval)). So $JF$ is constant. If $F$ were an automorphism, the rule $\alpha(F_\bullet\nu)=\alpha(\nu)/d(F,\nu)^2$ would give $\alpha(\nu_\ast)=\alpha(\nu_\ast)/\lambda_1^2$ and hence $\alpha(\nu_\ast)=0$.

The constant Jacobian is a **conclusion** here. To use the criterion one would need a polynomial map and an eigenvaluation with these two values. The proposition gives no such map. Nor does it say that every noninvertible Keller map satisfies the condition. By the list above its thinness is zero, but the arguments of this chapter do not determine $\alpha(\nu_\ast)$.

**The divisorial case.** [Eigenvaluations, Remark 7.8, p. 338](#eigenval) singles out this case as one that might never occur. [Adachi, Theorem 1.1, p. 2](#kellereigen) rules it out for every dominant polynomial self-map of $\mathbb C^2$. There is no divisorial $\nu$ with $\alpha(\nu)>0=A(\nu)$ and $F_\ast\nu=\lambda\nu$ for any $\lambda>1$. To see how the two results fit together, suppose such a $\nu$ exists. It lies in $\mathcal V_1$, so the polynomial bound above gives

$$
\alpha(\nu)\deg F^n\le d(F^n,\nu)=\lambda^n\le\deg F^n .
$$

Taking roots gives $\lambda=\lambda_1$. The criterion would make $F$ a noninvertible Keller map, and [strict inequality](#strict-inequality-for-noninvertible-keller-maps) would contradict the divisorial sheet count ([Remark 4.3, p. 7](#kellereigen)).

## An étale map that exists

The Jacobian formula uses little about the plane. The following calculation isolates what it says on any surface.

**A residue along an invariant prime (project argument, checked).** Let $\omega$ be a nowhere vanishing regular two-form on a smooth affine surface and $\eta$ an endomorphism with $\eta^\ast\omega=c_0\omega$, $c_0\ne0$. Let $E$ be a prime at infinity such that $\eta$ restricts to a **dominant** map $g:E\to E$. Suppose the coefficient $\ell$ of $E$ in $\eta^\ast E$ is not one. Then $\omega$ has a simple pole along $E$, and its residue $\rho$ satisfies $g^\ast\rho=(c_0/\ell)\rho$.

At a general point let $u=0$ define $E$ and put $k=\mathop{\mathrm{ord}}\nolimits_E\omega$. Comparing orders gives $\ell k+\ell-1=k$, or $(\ell-1)(k+1)=0$. For $k=-1$ write $\omega=(du/u)\wedge\rho'$ and restrict the pullback to $E$. The logarithmic differential contributes the factor $\ell$. If $g$ is constant, this comparison at a general point fails, and so can the conclusion about the pole. The Hénon map $h$ contracts the line at infinity to $p$. There $\ell=2$, but $dx\wedge dy$ has a pole of order three.

**The example.** On $S=\lbrace x^2y=z^2-1\rbrace$ take

$$
\eta_d(x,y,z)=\big(x\thinspace U_{d-1}(z),\ y,\ T_d(z)\big),\qquad d\ge2,
$$

with Chebyshev polynomials $T_d$ and $U_{d-1}$. This is the family of [Dubouloz and Palka, Example 4.3](../finite-maps/surfaces.md#dpal), with their parameter equal to one. The map is étale of degree $d$ and not proper. Its cubic member appears in [another chapter](../finite-maps/surfaces.md#a-cubic-calculation).

**The double cover (project argument, checked).** On the double cover $y=s^2$ of the open set $y\ne0$ put $t=z+sx$. Then

$$
\begin{gathered}
z=\frac{t+t^{-1}}2,\qquad x=\frac{t-t^{-1}}{2s},\\
\eta_d(s,t)=(s,t^d),\qquad
\omega=\frac{dx\wedge dz}{x^2}=-\frac{ds\wedge dt}{t}.
\end{gathered}
$$

The covering involution is $(s,t)\mapsto(-s,t^{-1})$. Let $E$ be the prime at infinity of $S$ given by $t=0$.

* The form $\omega$ has a simple pole along $E$, so the analogue of thinness is zero.
* The coefficient of $E$ in its pullback is $d$, and $\eta_d$ is the identity on $E$. Here $c_0=\ell=d$, as in the residue formula.
* The degrees of the iterates, measured in $x,y,z$, grow like $d^n$. So $\lambda_1=\lambda_2=d$. Thus [strict inequality](#strict-inequality-for-noninvertible-keller-maps) fails for this noninvertible étale map of a smooth affine surface ([Adachi, Remark 4.4, p. 7](#kellereigen)).
* Among real valuations of the **function field** trivial on constants, $\mathop{\mathrm{ord}}\nolimits_E$ is, up to scaling, the only valuation at infinity multiplied by $d$. Indeed each invariant $y-c$ has finite value and hence value zero. The valuation is trivial on $\mathbb C(y)$, so any extension to the cover is trivial on $\mathbb C(s)$. We have $\nu(z)<0$, since otherwise the surface equation gives $\nu(x)\ge0$ and a center on $S$. After applying the involution if necessary, $\nu(t)>0$. Distinct powers of $t$ have distinct values over $\mathbb C(s)$, which determines the valuation.

The restriction to the function field is essential. On the fiber $y=1$ take $s=1$ and substitute the displayed Laurent polynomials for $x,z$. Order at $t=0$ gives a curve semivaluation at infinity. The substitution $t\mapsto t^d$ multiplies it by $d$, but it takes value $+\infty$ on $y-1$ whereas $\mathop{\mathrm{ord}}\nolimits_E(y-1)=0$.

A constant multiplier on the area form, étaleness and nonproperness are therefore compatible with an invariant prime along which the form has a simple pole. The example gives no plane Keller map. We have not defined skewness or an analogue of $\mathcal V_1$ on $S$. A conclusion special to the plane must use more than the Jacobian formula, for instance the global tree or the fact that both coordinates are polynomials on the whole plane.

## Related results

For a noninvertible plane Keller map the [strict inequality](#strict-inequality-for-noninvertible-keller-maps) supplies the degree hypothesis in both results below for the original map. The height theorem also requires algebraic coefficients.

**Escape rate.** If $\lambda_2<\lambda_1$, [Compactifications, Theorem D, p. 214](../analysis/escape.md#favredyn), shows that

$$
G^+=\lim_{n\to\infty}\lambda_1^{-n}\log^+\lVert F^n\rVert
$$

exists locally uniformly, is continuous, nonzero and plurisubharmonic, and satisfies $G^+\circ F=\lambda_1G^+$. Where $G^+=0$, the quantity $\log^+\lVert F^n\rVert$ grows at most like $(\lambda_2+\varepsilon)^n$ for every $\varepsilon>0$. The proof is written out for the monomial local form. For the other form the authors leave the similar argument to the reader (p. 240).

**Heights.** In this paragraph $h$ denotes the standard logarithmic height on $\mathbb P^2$. For maps defined over the algebraic numbers with $\lambda_2<\lambda_1$, [Jonsson and Wulcan, Main Theorem, p. 1207](#jwheights), construct a canonical height $\widehat h=\lim\lambda_1^{-n}h\circ F^n$ on $\mathbb A^2(\overline{\mathbb Q})$. It is finite everywhere on this set, does not vanish identically and satisfies $\widehat h\circ F=\lambda_1\widehat h$. At a point of canonical height zero, $\limsup h(F^n(p))^{1/n}\le\lambda_2$.

**Changing the map before iterating.** To study invertibility one may first compose on the target with an automorphism. The [chapter on iteration](../analysis/escape.md#choosing-the-map-to-iterate) chooses a map $G=(P+Q^k,Q)$ of degree $d>N$ from a Keller map of geometric degree $N$. This is a project argument. Its local form $(z^d,\ Aw+h(z))$, with $z$ large near infinity, gives $\lambda_1(G)=d$ and $\lambda_2(G)=N$. So $\lambda_2(G)<\lambda_1(G)$, and the two theorems above apply to $G$, with algebraic coefficients in the case of heights. They concern the orbits of $G$, which need not resemble those of the original map.

**Large topological degree.** For a dominant rational self-map of the projective plane with $\lambda_2>\lambda_1$, [Guedj, Theorem 2.1, p. 1596](#guedjlarge), constructs an invariant measure as the limit of normalized pullbacks of any smooth probability measure. By the inequality from Zhang's theorem no plane Keller map satisfies this hypothesis.

**One variable.** A [bound for the contact order of a composite with the identity](specialization.md#a-related-bound-by-dynamics) also uses attracting fixed points. It depends on critical points, which a Keller map does not have.

## Which statements could be empty?

| Statement | Automorphisms with growing degrees | If JC(2) is true |
| --- | --- | --- |
| Tree, subtree, Jacobian formula, existence of an eigenvaluation | Hold | Remain statements about all dominant polynomial maps |
| Division of thinness, $\lambda_2\le\lambda_1$ | Hold | Remain statements about automorphisms |
| The list for noninvertible Keller maps | Holds for them too | Empty as stated for noninvertible maps |
| $\lambda_2<\lambda_1$ and an infinitely singular eigenvaluation for noninvertible Keller maps | Both hold | Empty as stated for noninvertible maps |
| Positive thinness of a prime sent to the finite plane | No such prime | Empty |
| Criterion with positive skewness and zero thinness | Hypothesis fails | Its hypothesis is never satisfied |
| Exclusion of the divisorial case of the criterion | Holds | Remains a statement about all dominant polynomial maps |
| Residue formula and the maps on $S$ | The formula applies whenever the hypotheses hold. The example uses another surface. | Unaffected |

## Sources

### Eigenval

Charles Favre and Mattias Jonsson. [Eigenvaluations](https://doi.org/10.1016/j.ansens.2007.01.002). Annales scientifiques de l'École Normale Supérieure 40 (2007), 309–349. [Published PDF](https://www.numdam.org/article/ASENS_2007_4_40_2_309_0.pdf). Theorem A′, p. 310, Definition 4.4, p. 323, Proposition 7.2, Theorems 7.3–7.4 and Lemma 7.6, pp. 334–337, Theorem 7.7 and Remark 7.8, p. 338, Theorems A.3 and A.7, pp. 341–342. For the 2011 paper see [FavreDyn](../analysis/escape.md#favredyn).

### BFJgrowth

Sébastien Boucksom, Charles Favre and Mattias Jonsson. [Degree growth of meromorphic surface maps](https://arxiv.org/abs/math/0608267v3). arXiv version 3 (2007), Main Theorem, p. 1. The theorem concerns dominant meromorphic self-maps of compact Kähler surfaces.

### ZhangDeg

Yitang Zhang. [The Jacobian conjecture and the degree of field extension](https://docs.lib.purdue.edu/dissertations/AAI9215703/). PhD thesis, Purdue University, December 1991. Theorem on pp. 1–2. The proof is in Chapter 3 and was not checked in full here.

### KellerEigen

Ryosuke Adachi. [Divisorial Eigenvaluations and the Topological Degree of Plane Keller Maps](https://hexagonmath.org/2612.06045v1). Hexagon preprint v1, dated 22 December 2026. [PDF](https://hexagonmath.org/pdf/2612.06045v1), Theorems 1.1–1.2, p. 2, §2.1, p. 3, Lemma 2.2, pp. 4–5, Proposition 3.1, pp. 5–6, Lemmas 4.1–4.2 and the proof of Theorem 1.2, pp. 6–7, and Remarks 4.3–4.4, p. 7. The [disclosure](../../guides/README.md#preprint-disclosures) describes the text as primarily AI-generated and reports human understanding of some parts.

### JWheights

Mattias Jonsson and Elizabeth Wulcan. [Canonical heights for plane polynomial maps of small topological degree](https://intlpress.com/site/pub/files/_fulltext/journals/mrl/2012/0019/0006/MRL-2012-0019-0006-a003.pdf). Mathematical Research Letters 19 (2012), 1207–1217. Main Theorem, p. 1207.

### GuedjLarge

Vincent Guedj. [Ergodic properties of rational mappings with large topological degree](https://doi.org/10.4007/annals.2005.161.1589). Annals of Mathematics 161 (2005), 1589–1607. Theorem 2.1, p. 1596.
