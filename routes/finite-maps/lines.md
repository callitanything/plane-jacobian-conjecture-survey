# Fibrations by affine lines and a nowhere vanishing two-form

[Survey](../../README.md) · [Collisions and finite maps](../README.md#collisions-and-finite-maps) · [Notation](../../guides/README.md) · [Sources](#sources)

An étale map from a smooth surface $S$ **to** the plane supplies a regular two-form that never vanishes. In fact the form is exact,

$$
dP\wedge dQ=d(P\thinspace dQ).
$$

On an affine surface fibered by lines over a complete curve, these two properties put different constraints on the singular fibers. Here a **singular fiber** means a nonreduced or reducible fiber, even when the reduced components are smooth disjoint lines. If the form has no zeros, every fiber has a rational **boundary number** $\beta_p\ge0$ and the sum over all fibers satisfies $\sum_p\beta_p\lt2$. This allows at most one nonreduced fiber. If the form is also exact, there is exactly one singular fiber and its complement is the plane. The [opposite direction of the map](surfaces.md) does not provide this pullback argument.

For the condition on the minimum multiplicity that allows an étale map **from** the plane, see [Theorem 486](domination.md).

## A distinction in the literature

[Wright, Theorem 4.3](surfaces.md#wrightlines) starts with a hypothetical plane counterexample. He gets a **normal** affine surface containing an open plane, with a map to $\mathbb P^1$ restricting to a coordinate projection there. One fiber has support the added curve. His map to the affine plane is required to be étale on the open plane. One cannot assume smoothness of the entire surface, reducedness of that fiber or étaleness along it on this basis. He leaves the multiplicity of the curve in its fiber open, even in a case where his surface is smooth (p. 605).

Below, a fiber is **nonreduced** if some component has multiplicity greater than one. It is **multiple** if the gcd of all its multiplicities is greater than one, as in Miyanishi's papers. A fiber with multiplicities $(2,3)$ is nonreduced but not multiple.

**Bounds without a two-form.** For a smooth affine surface over $\mathbb P^1$, a finite fundamental group ([Miyanishi 2005, Lemma 1.4](#mipseudo)) or a coordinate ring inside a polynomial ring ([Miyanishi 1981, Theorem 4.11.1](#minoncomplete)) allows at most three multiple fibers. Three have the Platonic multiplicities below. Neither statement restricts reduced fibers.

For a smooth affine surface, the following three sources by Miyanishi differ in scope.

* [Oberwolfach report, Definition 2.5 and Theorem 2.9](surfaces.md#miowr). A Platonic fibration has base $\mathbb P^1$, irreducible fibers and three multiple fibers of multiplicities $(2,2,m)$ for $m\ge2$, $(2,3,3)$, $(2,3,4)$ or $(2,3,5)$ up to permutation. The report states that the surface admits no étale map to the plane. It gives no proof at this point.
* [Journal of Algebra, 2005, Theorems 3.3 and 3.5](#mipseudo). Theorem 3.3 states the nonexistence of an étale map to the plane from an affine pseudo-plane of type $\mathrm{ML}_0$ or a Platonic $\mathbb A^1$-fiber space. In the pseudo-plane case the proof uses a multiple fiber of multiplicity at least two. Theorem 3.5 states a similar conclusion for a rational homology plane of type $\mathrm{ML}_0$ or a Platonic space and any affine target with trivial canonical divisor. In reading the rational homology plane clause one must likewise exclude the affine plane itself, by the identity map. In the Platonic part of the proof of Theorem 3.3 the author assumes the canonical divisor of the source is trivial, passes to a finite étale cover and retains one component in each reducible fiber. Lemma 3.4 identifies the result with $\mathbb P^1\times\mathbb P^1$ minus the diagonal. The last step invokes the first case of the proof. Its covering-group invariance argument needs a factorization through the quotient. For this surface itself, nonexistence is the [theorem of Kumar, Murthy and Nori](#why-exactness-forces-an-exceptional-fiber).
* [Lectures, Theorem 2.5.6 and Remark 2.5.9](#milect). The first rules out such a map with a possible exception for $(2,2,m)$ with $m>5$. The remark concerns maps to affine surfaces with trivial canonical divisor and retains the exception. It comes from an [inequality stated as a conjecture](#the-inequality-in-miyanishis-lectures).

The results below exclude even a nowhere vanishing form when two fibers are nonreduced. This proves the Platonic part of Theorem 3.5 for all the listed multiplicities, including the exception in the lectures.

**The article of 2006.** [Miyanishi's geometric approach](#miapproach) concerns étale **endomorphisms** and does not treat Platonic spaces. For the plane, Theorem 1.10 says that a Keller map is an automorphism if it maps a general line of a parallel family isomorphically onto its image. A general line always maps birationally onto its image (Lemma 1.2(3)), so the missing condition is that the image be **smooth**. This is a case of his conjectural generalized Sard property. He reports no significant results confirming it (p. 1015).

## What is counted

**Project result ([Q0089](../../cases/Q0089.md), Theorem 488).** Let $\rho:S\to C$ be a surjection from a smooth irreducible affine complex surface onto a smooth complete curve. Assume that its generic fiber over $\mathbb C(C)$ is an affine line and that the reduction of every closed fiber is a finite disjoint union of affine lines. The condition on closed fibers holds automatically on a smooth affine surface ([Adachi, Lemma 2.2, pp. 6–7](#adafibers)). It applies even when a component occurs with multiplicity greater than one. Put

* $s$ equal to the number of **nonreduced** fibers, including a fiber with some component of multiplicity greater than one even if the gcd of all component multiplicities is one,
* $r$ equal to the number of **reduced reducible** fibers.

If $\omega$ is a nowhere vanishing regular two-form on $S$, then

$$
C\simeq\mathbb P^1,\qquad 2s+r<4.
\qquad\text{(1330)}
$$

If also $\omega=d\alpha$ for a regular one-form $\alpha$, then $s=1$, $r=0$, **every** component of the unique nonreduced fiber has multiplicity at least two and deleting this fiber gives $\mathbb A^2$.

There is no hypothesis of domination by the plane. We [derive (1330) from a stronger inequality](#the-restriction-on-components) and also give a [direct proof](#zeros-and-the-growth-of-regular-functions) by counting functions.

### A test of the distinction

Take $S=(\mathbb P^1\times\mathbb P^1)\setminus\Delta$. The diagonal is an ample section of square two. Thus $S$ is affine, its canonical bundle is trivial by the formula $K_{\mathbb P^1\times\mathbb P^1}\sim-2\Delta$, and projection gives an affine-line bundle with no degenerate fibers. By the exact case of Theorem 488, **no** nowhere vanishing regular two-form on $S$ is exact. [Dubouloz, Lemmas 9 and 11 and the text after Lemma 11](#dubcomplete), gives on the same surface other fibrations over $\mathbb P^1$ with a unique singular fiber, irreducible of any prescribed multiplicity $m\ge2$. For each $m\ge4$ his Theorem 1 gives infinitely many classes. Here (1330) does not see the multiplicity. The boundary number defined next is $2-2/m^2$ ([Adachi, Proposition 7.10(a), p. 45](#adafibers)). Neither count detects that the form is not exact.

## The boundary number of a fiber

[Adachi](#adafibers) replaces the two counts by one rational number for each fiber, computed on a compactification.

**Definition ([Definition 1.4, p. 3](#adafibers)).** Let $\rho:S\to C$ be a fibration by affine lines on a smooth affine surface over a smooth projective curve of genus $g$. Extend it to $\bar\rho:V\to C$ on a smooth projective surface $V$ containing $S$. A general fiber misses one point of $\mathbb P^1$, so exactly one component $T$ of $V\setminus S$ is not contained in a fiber, and $T$ is a section.

Let $D_p$ be the set of boundary components over $p$, and let $F_p$ be the component of $\bar\rho^{-1}(p)$ that meets $T$. Suppose $D_p$ is nonempty. It is connected and contains $F_p$, since the boundary of an affine surface is connected. Its intersection matrix is negative definite, since it is a proper part of a fiber. There is therefore a unique rational divisor $G_p=\sum_{E\in D_p}g_E E$ with $G_p\cdot F_p=-1$ and $G_p\cdot E=0$ for the other components. All $g_E$ are positive. Define

$$
\beta_p=(K_V+T)\cdot G_p=g_{F_p}+\sum_{E\in D_p}g_E(-2-E^2).
\qquad\text{(A)}
$$

The second expression is adjunction on the smooth rational curves $E$. Use $G_p=0$, $g_{F_p}=0$ and $\beta_p=0$ in all sums if $D_p$ is empty.

**Sign, for every fiber.** The number does not depend on $V$. It is nonnegative and vanishes exactly when the fiber is reduced and irreducible ([Propositions 2.10–2.11, pp. 10–11](#adafibers)). No condition on $K_S$ is used. In fact contracting curves of square $-1$ in $D_p$ leaves $\beta_p$ unchanged. If $D_p$ is still nonempty at the end, all $E^2\le-2$ and (A) gives $\beta_p\ge g_{F_p}>0$.

**Inequality, for the whole fibration ([Theorem 1.5, p. 4, and Theorem 2.13, p. 12](#adafibers)).** If the canonical class of $S$ is torsion, in particular if it is trivial, then

$$
\sum_{p\in C}\beta_p\lt2-2g.
\qquad\text{(B)}
$$

Hence $C\simeq\mathbb P^1$ and the sum is less than two.

**Proof.** Put $\Lambda=T+\sum_pG_p$. It is orthogonal to every curve in every $D_p$, so $\Lambda^2=\Lambda\cdot T=T^2+\sum_pg_{F_p}$. Since $K_S$ is torsion, $K_V$ is numerically $-2T+\sum_pZ_p$ with $Z_p$ supported on $D_p$. For nonempty $D_p$ the coefficient of $F_p$ in $Z_p$ is $-Z_p\cdot G_p=-(K_V+2T)\cdot G_p=-\beta_p-g_{F_p}$. Intersect with $T$ and use $K_V\cdot T+T^2=2g-2$ to get

$$
T^2=2-2g-\sum_p(\beta_p+g_{F_p}),\qquad
\Lambda^2=2-2g-\sum_p\beta_p .
\qquad\text{(C)}
$$

The boundary of an affine surface is the support of an effective ample divisor $J$ ([Miyanishi 2024, Lemma 2.1.1, p. 191](#miaffine)). Let $\gamma>0$ be its coefficient at $T$. Then $J-\gamma\Lambda$ is supported on the $D_p$, is orthogonal to $\Lambda$ and has square at most zero. Thus $0\lt J^2\le\gamma^2\Lambda^2$, which proves (B).

### The restriction on components

For the fiber over $p$ define a number from its multiplicities $m_i$ alone,

$$
\delta_p=
\begin{cases}
1-1/k & \text{if it is reduced with }k\text{ components},\\
\max_{m_i\ge2}\left(1+(m_i-2)/m_i^2\right) & \text{if it is nonreduced}.
\end{cases}
\qquad\text{(D)}
$$

If a nowhere vanishing regular two-form exists on **the full inverse image** $\rho^{-1}(U)$ of an open neighborhood $U$ of $p$ in the base, then $\beta_p\ge\delta_p$ ([Theorem 5.6, p. 28](#adafibers)). The reason is given [below](#the-smallest-order-of-a-leading-coefficient). The requirement on the full inverse image matters. The canonical bundle is trivial on the reduced fiber, a disjoint union of affine lines. Since $S$ is affine, a generator there lifts to a global section. Its nonvanishing locus contains the whole fiber but may omit parts of nearby fibers.

A nonreduced fiber has $\delta_p\ge1$ and a reduced reducible one has $\delta_p\ge1/2$. With trivial $K_S$ this gives

$$
s+\frac r2\le\sum_p\delta_p\le\sum_p\beta_p\lt2,
$$

which is (1330). The exact values of $\delta_p$ give more.

**Theorem ([Adachi, Theorem 1.1, pp. 2–3](#adafibers)).** Suppose $K_S$ is trivial and $C$ is projective. The fibration as a whole satisfies the following.

* At most one fiber is nonreduced.
* If all fibers are reduced, at most three are reducible. Three with $k_1,k_2,k_3$ components satisfy $1/k_1+1/k_2+1/k_3>1$.
* Beside a nonreduced fiber there is at most one other singular fiber, and it is reduced. If the first has a component of multiplicity $m\ge3$ and the second has $k$ components, then $k\lt m^2/(m-2)$.

Each item is $\sum_p\delta_p\lt2$ written out. The last bound is $1+(m-2)/m^2+1-1/k\lt2$. For $m=2$ this inequality alone gives no bound on $k$. The count (1330) allows three reduced fibers with $(3,3,3)$, $(2,4,4)$ or $(2,3,6)$ components, and a fiber with a component of multiplicity three beside a reduced fiber with nine components. The theorem excludes all four, since $\sum_p\delta_p\ge2$. The second item is sharp by the first example below. Which pairs $(m,k)$ occur in the last item is open ([Question 8.2, p. 48](#adafibers)).

### Examples to check by hand

**Several reduced components.** Blow up $k\ge2$ distinct points on one fiber of a Hirzebruch surface, away from a section $T$. Remove $T$ and the proper transform $F'$ of the fiber. The $k$ exceptional curves become a reduced fiber with $k$ components. Here $F'^2=-k$, $G_p=F'/k$ and (A) gives $\beta_p=1/k+(k-2)/k=1-1/k$. Do this on three fibers of the surface with $T^2=-1$. The canonical bundle of $S$ is trivial, and

$$
\Lambda^2=-1+\frac1{k_1}+\frac1{k_2}+\frac1{k_3}.
$$

If this is positive, the points can be placed so that $S$ is affine ([Proposition 7.3, p. 37](#adafibers)).

**Torsion is not enough for the theorem.** Over each of two fibers of the surface with $T^2=-1$, let $D_p$ be a chain $F_p,E_2,E_1$ of curves of square $-2$. Then $G_p=\frac34F_p+\frac12E_2+\frac14E_1$, since its intersection numbers with these curves are $-\frac32+\frac12$, $\frac34-1+\frac14$ and $\frac12-\frac12$. By (A), $\beta_p=3/4$. An affine surface of this kind exists with canonical class of order two and **two** fibers $2\mathbb A^1$ ([Remark 5.10, pp. 32–33](#adafibers)). It satisfies (B) with sum $3/2$, and $\Lambda^2=-1+3/2=1/2$ agrees with (C). As $\beta_p=3/4\lt1=\delta_p$, neither base point has an open neighborhood whose full inverse image admits a nowhere vanishing regular two-form.

### The inequality in Miyanishi's lectures

[Miyanishi, §2.5, pp. 117–121](#milect), uses the divisor $\Lambda$ for three irreducible multiple fibers over $\mathbb P^1$. He excludes $(2,2,m)$ with $m>5$ because he is “not able to prove an inequality $\alpha m>k$” (p. 121). Conjecture 2.5.8 is printed with the same inequality, $\alpha m>k$, for a multiple fiber $mF$ of a fibration with irreducible fibers. Here $k$ is the coefficient of the closure of $F$ in the canonical divisor presentation from the blow-ups on p. 117 and $\alpha=g_{F_p}$.

The **opposite** inequality $k>\alpha m$ holds for each such fiber ([Adachi, Remark 2.16, pp. 13–14](#adafibers)). The whole fiber has intersection zero with $G_p$ and $F_p\cdot G_p=-1$, so $\bar F\cdot G_p=1/m$ for the closure $\bar F$. After the reduction to the minimal section $T$ on p. 119 of the lectures, the chosen canonical divisor is $-2T+k\bar F$ plus terms orthogonal to $G_p$. Thus

$$
\beta_p=(K_V+T)\cdot G_p=\frac km-\alpha>0 .
$$

The first row of the table in Lemma 2.5.7, with $m=2$, $k=h$ and $\alpha=h/4$, gives $\alpha m=h/2\lt k$. Suppose $K_S$ is trivial, as it is when $S$ has an étale map to a surface with trivial canonical bundle. In the case $(2,2,m)$ the two double fibers then contribute at least $\delta_p=1$ each to (B), so $k>\alpha m$ at the third already contradicts (B). The printed direction differs. We found no correction by the author.

## Two integral translates

**Lemma 489.** Let $R$ be a discrete valuation ring with normalized valuation $v$. Take $B$ in its fraction field with $v(B)=-h<0$. If $A(z)=\sum_{i=0}^n a_i z^i$ satisfies $A(z),A(z+B)\in R[z]$, then

$$
v(a_n)\ge h\lceil n/2\rceil .
\qquad\text{(1331)}
$$

Assume $a_n\ne0$. Write $-M$ for the minimum coefficient valuation of $A(Bw)$. If $M\le0$ then $v(a_n)\ge hn$. Otherwise multiply by $\pi^M$ for a uniformizer $\pi$ and reduce. The resulting polynomial is nonzero of degree at most $n$. Before reduction, the coefficient of $w^i$ has valuation at least $M-hi$. The expansion in $w-1$ has the same bound because $A(Bw)=A(B(w-1)+B)$. The reduction therefore has zeros at $0,1$ of orders at least $\lceil M/h\rceil$. Hence $M\le h\lfloor n/2\rfloor$, giving (1331) from $v(a_n)\ge hn-M$.

The ceiling in (1331) can be attained. For $q=\lceil n/2\rceil$ take $A(z)=\pi^{hq}z^q(z-B)^{n-q}$. Before translating, integrality uses $q\ge n-q$. After translating, the factor $(z+B)^q$ consumes exactly the available power of $\pi$.

**More than two translates ([Adachi, Lemma 4.1, p. 18](#adafibers)).** Let $c_1,\dots,c_k$ satisfy $v(c_i-c_j)\le-h\lt0$ for $i\ne j$, and suppose $A(z+c_i)\in R[z]$ for all $i$. If $A$ has degree $n$, then

$$
v(a_n)\ge hn\frac{k-1}k.
\qquad\text{(E)}
$$

Extend $v$ to an algebraic closure and let $z_1,\dots,z_n$ be the roots of $A$. By Gauss's lemma, integrality of $A(z+c_i)$ gives $v(a_n)\ge\sum_l\max(0,-v(z_l-c_i))$. For each root at most one index $i$ gives a term less than $h$. Sum over $i$. For $k=2$ and odd $n$, (1331) is stronger by $h/2$.

## How poles arise

**Lemma 490.** Keep the surface, fibration and nowhere vanishing form of Theorem 488. Fix a base point $p$ and a component of multiplicity $m>1$. Retain just that component over $p$, take the base change $u=t^m$ in a local parameter $u$ and normalize. On the resulting surface choose two of the components over $p$. There are fiber coordinates $w_0,w_1$ on charts containing the respective components for which the pulled-back form is $dt\wedge dw_i$ and

$$
w_1-w_0=B(t),\qquad h=-v_t(B)\ge2.
\qquad\text{(1332)}
$$

Here one may take two successive components under the cyclic action. If the original fiber has two components of multiplicity one, retain them directly with $t=u$. Then the same construction gives $h\ge1$, improved to $h\ge2$ when $\omega$ is exact.

**Existence of charts.** Work over a small affine neighborhood of $p$ on which $u$ is étale with the single zero $p$ and the fibration is a product away from $p$. Deleting finitely many fiber components preserves affineness, since each is locally defined by one equation on a smooth surface. The morphism to the base is affine by the closed graph embedding.

After retaining the component of multiplicity $m>1$ the normalized cover is finite étale over the retained surface. Indeed, locally $u$ is a unit $v$ times $x^m$, where $x$ cuts out the smooth component. Solve $w^m=v$ étale locally. Normalization then separates the $m$ branches of $t^m=s_0^m$ for that rescaled parameter $s_0$. The cover of the retained line is trivial since $\mathbb A^1_{\mathbb C}$ has no nontrivial connected finite étale covers. A generator $\sigma$ with $t\mapsto\zeta t$, $\zeta$ a primitive root of unity of order $m$, permutes the $m$ lines cyclically. Each has multiplicity one over the new base.

In either case, retaining one simple line at a time gives a Zariski locally trivial affine-line bundle by [Dubouloz, Definition 1 and Proposition 3](#dubcylinder), since the morphism is affine and all scheme fibers are reduced and irreducible. On a product chart the form is a unit times $dt\wedge dw_i$. The unit comes from the base, so we may rescale $w_i$ to absorb it. Any change of coordinates of a line over a field is affine-linear, and comparing forms makes the slope one. The translation $B$ has a pole. Otherwise the section $w_0=0$ would extend to both charts over $p$ with distinct specializations, contrary to separatedness.

**Cyclic cancellation.** When $m>1$, use a common neighborhood stable under $\sigma$ and choose

$$
w_i=\zeta^{-i}w_0\circ\sigma^{-i},\qquad B_i=w_{i+1}-w_i
$$

with indices modulo $m$. Invariance of the pulled-back form gives the required normalization. In the completed local field,

$$
B_{i+1}(\zeta t)=\zeta^{-1}B_i(t),\qquad \sum_i B_i=0.
\qquad\text{(1333)}
$$

The coefficients of $t^{-1}$ are all equal and sum to zero. Thus each pole has order at least two. Summing consecutive translations gives the same conclusion for any two distinct components since their translation still has a pole.

**Exactness for two simple components.** Write $\omega=d\alpha$. The one-form $\alpha+w_i\thinspace dt$ is closed. Integrate its $dw_i$ coefficient as a polynomial in $w_i$. Subtracting this differential leaves a multiple of $dt$ independent of $w_i$ by closedness. Thus on the chart the form equals $dH_i+\lambda_i$ with $H_i$ regular and $\lambda_i$ a regular base form. Subtract the two decompositions and restrict to the generic section $w_0=0$. We obtain $B(t)\thinspace dt$ as a rational differential of a function plus a form regular at $p$. Its residue vanishes, again ruling out a simple pole.

## Zeros and the growth of regular functions

**Proof of (1330).** Use a local parameter $u$ on $C$. Choose a coordinate $y$ on the generic line so that $\omega=du\wedge dy$. A unit relating the form to an initial coordinate lies in $\mathbb C(C)^\ast$ and can be absorbed. For a regular function on $S$ write

$$
A=a_n(u)y^n+\cdots+a_0(u).
$$

The leading term defines a rational section $a_n(u)(\partial/\partial u)^{\otimes n}$ of $T_C^{\otimes n}$. Indeed if $u=u(t)$, a normalized coordinate for $dt$ has the form $w=(du/dt)y+b(t)$. The new leading coefficient is $a_n(u(t))(du/dt)^{-n}$. This also describes the effect of a ramified change of base.

Use $v_p(a_n)$ for the order in a regular parameter at $p$. A component of multiplicity one gives $v_p(a_n)\ge0$ by using the product chart retaining this line. At a reduced reducible fiber take two such charts. On both of them the coefficients of $A$ are integral at $p$, and the two expressions differ by translation. Lemmas 489–490 give

$$
\begin{aligned}
v_p(a_n)&\ge\lceil n/2\rceil,\\
v_p(a_n)&\ge n\quad\text{if }\omega=d\alpha.
\end{aligned}
\qquad\text{(1334)}
$$

At a nonreduced fiber choose **one** component of multiplicity $m>1$. Pull back to the charts for $u=t^m$. The leading coefficient has order $m v_p(a_n)-(m-1)n$. Applying (1331) with $h\ge2$ gives

$$
m v_p(a_n)-(m-1)n\ge2\lceil n/2\rceil,\qquad v_p(a_n)\ge n.
\qquad\text{(1335)}
$$

Let $L_n$ consist of the regular functions of fiber degree at most $n$. Then $L_0=\mathbb C$. A pole of a base function would remain a pole on every component above that value, and a complete curve has only constant regular functions. For $n>0$, taking the coefficient of $y^n$ embeds $L_n/L_{n-1}$ in the space of sections of $T_C^{\otimes n}$ with the prescribed zeros. After subtracting their divisor the line bundle has degree

$$
n(2-2g)-ns-r\lceil n/2\rceil,\qquad g=g(C).
\qquad\text{(1336)}
$$

If $2-2g\le s+r/2$, all these degrees are nonpositive. Each section space has dimension at most one, so $\dim L_n\le n+1$. Choose two algebraically independent regular functions on the affine surface, both in some $L_d$. Their monomials of total degree at most $N$ give $\binom{N+2}{2}$ independent elements of $L_{dN}$, a contradiction for large $N$. Thus $2-2g>s+r/2$, proving (1330). For an exact form, (1334) allows the stronger subtraction $nr$ in (1336), giving $s+r\le1$.

### The smallest order of a leading coefficient

Apply (E) instead of (1331). For a reduced fiber with $k$ components take $h=1$. For a component of multiplicity $m$ use all $m$ translates on the cover, with $h=2$. The two bounds become

$$
v_p(a_n)\ge n\left(1-\frac1k\right),\qquad
m v_p(a_n)-(m-1)n\ge2n\frac{m-1}m .
$$

Thus $v_p(a_n)\ge n\delta_p$ in both cases, and the growth argument gives $\sum_p\delta_p\lt2-2g$ without a completion.

**A minimum over all positive degrees.** Fix a nowhere vanishing regular two-form on $\rho^{-1}(U)$ for an open neighborhood $U$ of $p$. The smallest value of $v_p(a_n)/n$, allowing $n\ge1$ to vary and $U$ to shrink, is $\beta_p$ ([Theorems 5.8–5.9, pp. 30–31](#adafibers)). Use functions of fiber degree $n$ regular on the entire inverse image of the chosen neighborhood. Let $D_p$ be nonempty and let $Z_f$ be the closure of the divisor of such a function $f$. The bound follows from the identity ([Proposition 3.5, p. 16](#adafibers))

$$
v_p(a_n)=n\beta_p+Z_f\cdot G_p+(T\cdot Z_f)_{T\cap F_p},
\qquad\text{(F)}
$$

whose last two terms are nonnegative. The last one is a local intersection number. In two cases a product of fiber coordinates attains the bound.

* **Reduced fiber with two components.** If $w_1-w_0$ has a pole of order $h$, take $f=u^h w_0w_1$. Then $n=2$, $v_p(a_n)=h$ and $\beta_p=h/2$.
* **Irreducible fiber of multiplicity $m\ge2$.** On the cover $u=t^m$ let $h_j\ge2$ be the pole order of $w_j-w_0$ and put $e=h_1+\cdots+h_{m-1}$. Under the cyclic generator the product $t^e w_0\cdots w_{m-1}$ is multiplied by $\zeta^e$, since the coordinates are cyclically permuted with a common factor $\zeta^{-1}$. Thus the power $(t^e w_0\cdots w_{m-1})^m$ descends to $S$ and has degree $n=m^2$. Comparing the leading coefficients gives $mv_p(a_n)-(m-1)m^2=me$. This gives ([Proposition 5.3, pp. 25–27](#adafibers))

$$
\beta_p=\frac{m-1}m+\frac e{m^2}\ge1+\frac{m-2}{m^2}.
\qquad\text{(G)}
$$

For both products, in the chart of each special line the indicated power of the parameter cancels the poles of all the other factors. What remains on the line is its own coordinate times a unit, up to the final power. After shrinking the base the zero sets consist of the zero sections in these charts. These sections are proper over the base and thus closed in the completion above the neighborhood. Their images after the finite cyclic cover are closed as well. Consequently the closure of the zero divisor misses the vertical boundary and both error terms in (F) vanish.

Under the same hypothesis on the full inverse image, removing one component of a fiber with several components strictly lowers $\beta_p$ ([Lemma 5.5, p. 27](#adafibers)).

## Why exactness forces an exceptional fiber

The residue computation below gives another proof of the obstruction of Kumar, Murthy and Nori on the diagonal complement in $\mathbb P^1\times\mathbb P^1$. [Wright, Theorem 1.3, pp. 592–593](surfaces.md#wrightlines), states the result and sketches a proof using a grading. No morphism from this surface to the plane is étale on the complement of a fiber of the projection. Indeed, on that open plane the ratio of the pulled-back area form to a global nowhere vanishing two-form would be an invertible polynomial, hence a nonzero constant. The same identity holds everywhere by density, contradicting the obstruction to exactness.

Suppose every fiber contains a component of multiplicity one. Keep one such component at each exceptional value. This removes only finitely many curves. The remaining surface is affine and by the same bundle criterion it is locally a product over $\mathbb P^1$. It trivializes over either standard affine chart. Indeed affine-linear transition maps have a linear part defining a line bundle, trivial on $\mathbb A^1$. The resulting translation cocycle splits by vanishing of the first cohomology of the structure sheaf on the affine chart.

Let $t=u^{-1}$ on the overlap and choose normalized fiber coordinates $y,w$ so $\omega=du\wedge dy=dt\wedge dw$. Then

$$
w=-u^2 y+B(u),\qquad B\in\mathbb C[u,u^{-1}].
$$

Translations of $y$ by polynomials in $u$ remove terms of degree at least two in $B$. Translations of $w$ by polynomials in $t$ remove the nonpositive powers. Thus we may assume $B(u)=cu$. The case $c=0$ gives a zero section, impossible since an affine variety contains no complete curve.

If $\omega=d\alpha$, the forms $\alpha+y\thinspace du$ and $\alpha+w\thinspace dt$ are closed on their charts. Each is exact there by polynomial integration on the plane. Subtract on the overlap,

$$
w\thinspace dt-y\thinspace du=-c\thinspace du/u.
$$

The restriction to $y=0$ is exact and has residue $-c$ at zero, forcing $c=0$. This contradiction proves that one fiber has **no** simple component. Since $s+r\le1$, every other fiber is reduced irreducible. Over the complement of this value the affine-line bundle is trivial over $\mathbb A^1$. This proves the last assertion of Theorem 488.

For the [diagonal complement](#a-test-of-the-distinction), use coordinates $u,v$ on the factors. Over finite $u$ put $y=1/(v-u)$, which includes $v=\infty$ as $y=0$. Over finite $t=1/u$ put $w=1/(1/v-1/u)$. On the overlap $w=-u^2y-u$. The surviving term has $c=-1$. Every unit is constant since it is constant on each affine line and descends to the complete base. Thus rescaling the nowhere vanishing form cannot make its residue obstruction disappear.

## If a hypothesis is dropped

In each row the conclusion itself can fail, not only the proof.

| Dropped hypothesis | What fails | Example |
| --- | --- | --- |
| $S$ affine | At most three reducible fibers | Take a Hirzebruch surface with a section $T$ of square $-n$, $n\ge2$. Blow up two points off $T$ on each of $n+2$ fibers. Remove $T$ and the proper transforms of these fibers. The canonical bundle is trivial |
| $C$ complete | At most three reducible fibers | $a(x)y=z(z-1)$ with projection $x$ and form $dx\wedge dz/a(x)$, where $a$ has only simple roots. Each root gives two reduced lines |
| $S$ affine or $C$ complete | A singular fiber for an exact form | The cotangent bundle of $\mathbb P^1$ with form $d(-y\thinspace du)=d(-w\thinspace dt)$, or the projection of the affine plane onto a line |
| $K_S$ trivial, assuming only torsion | At most one nonreduced fiber | The [torsion example](#examples-to-check-by-hand). Inequality (B) remains true |

## Scope of the application

**Étale maps to a surface with trivial canonical bundle.** Such a map pulls a nowhere vanishing two-form back to $S$. If two fibers of $\rho$ are nonreduced, no such map exists. In particular there is none for a Platonic fiber space, which has three. For the fiber description over $\mathbb P^1$ see [Miyanishi, Lemma 1.4.3(1)](#milect).

**Étale maps to the plane.** Here the form is exact. By Theorem 488 there is one singular fiber $F$, all its components have multiplicity at least two and $S\setminus F\simeq\mathbb A^2$. The restriction to this plane is a Keller map. It is not invertible, since otherwise $S\to\mathbb A^2$ followed by the inverse would map $S$ to $S\setminus F$ and be the identity on a dense set ([Adachi, Remark 6.2, p. 35](#adafibers)). Thus the plane conjecture implies that no such $S$ exists. The converse is not claimed. Wright's map is known to be étale only on the open plane, so Theorem 488 does not apply to it.

**Exact forms do occur.** For $m\ge2$ let $X_m$ be the surface $x^my=z(z-1)$. It is fibered over $\mathbb P^1$ by $(z:x^m)=(y:z-1)$, with unique singular fiber $mL$, $L=\lbrace x=0,\ z=1\rbrace$. The form

$$
\frac{dz\wedge dx}{x^m}=d\left(\frac{x^{1-m}dz}{m-1}\right)
$$

extends to $X_m$ without zeros, and its primitive is regular ([Adachi, Proposition 7.9, pp. 44–45](#adafibers)). To compute $\beta_p$, use the cover $v^m-t^my=1$ with $x=vt$ and $z=v^m$. The $m$ lines over $t=0$ are $v=\zeta^{-i}$, where $\zeta$ is a primitive root of unity of order $m$. The fiber coordinates are $w_i=-m(v-\zeta^{-i})/t^m$. Their differences have poles of order $m$, so (G) gives $\beta_p=2-2/m$. For $m=2$ this surface is also written $x(x-1)+y^2z=0$, and $\beta_p=1$ is the lower bound. The construction of Proposition 7.8 with $c=1$ and $c'=0$ attains the lower bound in (G) with an exact form for every $m\ge2$ (pp. 41, 43–44).

It is open whether $X_m$ has an étale map to the plane (Question 8.1, p. 48). There is a surjective étale map in the other direction, $\mathbb A^2\to X_m$ ([Adachi, Corollary 1.2](surfaces.md#adadan)). For $m=1$ the surface is the diagonal complement, and the theorem of Kumar, Murthy and Nori excludes an étale map to the plane.

The results only concern a surface carrying the stated fibration. Producing that fibration on a hypothetical counterexample's normalization and controlling what happens along its boundary are separate steps.

[Dubouloz, Examples 7–8 and Theorem 9](#dubcylinder), separates components by replacing the base with a smooth algebraic space. The proof here needs only his Proposition 3.

## Sources

### MiLect

Masayoshi Miyanishi. [Lectures on Geometry and Topology of Polynomials – Surrounding the Jacobian Conjecture](https://arxiv.org/abs/1504.07179v1). Lecture notes, v1 (2015). See also [the preface, p. ii](https://arxiv.org/pdf/1504.07179v1#page=4), Lemma 2.2.1 on p. 69, Example 2.2.6 on pp. 79–80 and Theorem 2.3.4 on p. 91 for [curve complements and a comparison surface](../polynomials/complements.md). For affine lines see Lemma 1.4.3(1)–(2) on p. 20, Lemma 2.5.2 and its context on pp. 106–107, Lemma 2.5.5 on pp. 114–115, Theorem 2.5.4(4) on p. 110, terminology on p. 114 and the use of three multiple fibers on p. 119, Theorem 2.5.6 on [p. 116](https://arxiv.org/pdf/1504.07179v1#page=122), Conjecture 2.5.8 and Remark 2.5.9 on [p. 121](https://arxiv.org/pdf/1504.07179v1#page=127). Theorem 2.5.4 itself has additional covering hypotheses.

### MiPseudo

Masayoshi Miyanishi. [Affine pseudo-coverings of algebraic surfaces](https://doi.org/10.1016/j.jalgebra.2005.01.042). Journal of Algebra 294 (2005), 156–176. Printed edition, §1, pp. 157–160, Lemmas 1.1, 1.2(2) and 1.4 and Definition 1.5, pp. 162–167, Lemmas 1.9, 1.10 and 1.13 and Remark 1.11(3) on p. 164. See also §3, pp. 173–175, especially Theorem 3.3, Lemma 3.4 and Theorem 3.5.

### MiApproach

Masayoshi Miyanishi. [A geometric approach to the Jacobian conjecture in dimension two](https://doi.org/10.1016/j.jalgebra.2006.02.020). Journal of Algebra 304 (2006), 1014–1025. The generalized Sard property and its status, pp. 1014–1015, Lemma 1.2(3), p. 1016, Theorem 1.5, p. 1018, Theorem 1.10, p. 1020, and Theorem 2.3 for affine pseudo-planes, p. 1022. Example 3.4, p. 1024, shows that the property can fail for a finite map that is not étale.

### AdaFibers

Ryosuke Adachi. [Singular Fibers of Affine Line Fibrations on Surfaces with Trivial Canonical Bundle](https://hexagonmath.org/2612.04431v3). Hexagon preprint v3 (2026). Main statements on pp. 2–4, boundary in §2, pp. 6–14, leading coefficients in §§3–5, pp. 14–33, étale maps to the plane on pp. 34–35, examples in §7, pp. 35–47, and questions on p. 48. Its [disclosure](../../guides/README.md#preprint-disclosures) describes the text as primarily AI-generated and reports human understanding of some parts.

### MiNoncomplete

Masayoshi Miyanishi. [Non-complete Algebraic Surfaces](https://doi.org/10.1007/BFb0090459). Lecture Notes in Mathematics 857, Springer (1981). Chapter I, Theorem 4.11.1, pp. 87–88. For rational surfaces, the section at the boundary is in the proof of Lemma 4.4, pp. 52–53.

### MiAffine

Masayoshi Miyanishi. [Affine Algebraic Geometry: Geometry of Polynomial Rings](https://lccn.loc.gov/2023031983). Series on University Mathematics 11, World Scientific (2024). Lemma 2.1.1, p. 191, on the boundary of an affine surface.

### DubCylinder

Adrien Dubouloz. [A¹-cylinders over smooth A¹-fibered surfaces](https://arxiv.org/abs/2002.12838v1). Preprint, v1 (2020), Definition 1 and Proposition 3, p. 2, Examples 7–8 and Theorem 9, pp. 2–3. The PDF title includes “affine” before “surfaces”.

### DubComplete

Adrien Dubouloz. [Fibrations by affine lines on rational affine surfaces with irreducible boundaries](https://arxiv.org/abs/2205.15098v1). Preprint, v1 (2022), Theorem 1, p. 1 and §1.2, p. 3 between Lemma 3 and Theorem 4, for the class group and canonical divisor. Example 6, p. 4, for the diagonal, and Lemmas 9 and 11, pp. 4–5, for the pencils with one multiple fiber.
