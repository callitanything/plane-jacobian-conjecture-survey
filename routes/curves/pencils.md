# Can one pencil realize the gonality on a family?

[Survey](../../README.md) · [Curves and infinity](../README.md#curves-and-infinity) · [Notation](../../guides/README.md) · [Sources](#sources)

The gonality of a general fiber can be much smaller than the degree on it of every pencil of bounded genus on the plane. Start with a dominant quasi-finite polynomial map of the complex plane of field degree $d>1$. For any fixed genus bound, suitable target coordinate changes keep that gonality equal to $d$ while making the gap arbitrarily large.

[Calabri and Ciliberto, Theorem 0.2](#calcrem), study a Cremona minimal model of a single irreducible plane curve. Their Remark 6.3 points out a difference between a linear system and its general member. For the use of two maps through their common image compare [Viray and Vogt, §6.1](#virvogt). Here the genus bound from the product of two curves is only the first step. The main difficulty is when a proposed function **already factors** through the chosen one on a general fiber.

## A uniform lower bound

Let $L=\mathbb C(x,y)$. A pencil is a nonconstant $r\in L$ with $\mathbb C(r)$ relatively algebraically closed in $L$. Allow base points. Write $g_L(r)$ for the genus on the smooth projective model of its geometric generic member. For $P$ with geometrically irreducible generic fiber, when $P,r$ are algebraically independent put

$$
l_P(r)=[L:\mathbb C(P,r)].
\qquad\text{(1444)}
$$

This is both the degree of $r$ on a general fiber of $P$ and the degree of $P$ on a general pencil member.

**Theorem 533 ([Q0096](../../cases/Q0096.md)).** Let $F_0$ be a dominant quasi-finite polynomial map of the complex plane, with field degree $d>1$. Given any positive integers $G,M$, an automorphism of its output gives a pair $(P,Q)$ with all three properties.

1. Every finite fiber of each component is irreducible as a polynomial. Its smooth projective model has genus greater than $G$.
2. On every finite fiber of $P$ and on its geometric generic fiber, $Q$ has degree $d$ and is the unique gonal map up to target automorphism.
3. Every pencil with $g_L(r)\le G$ is independent of $P$ and satisfies

$$
l_P(r)>M .
\qquad\text{(1445)}
$$

Thus in **any** rational coordinates $(r,u)$ on the input field the degree of $P$ as a rational function of $u$ over $\mathbb C(r)$ exceeds $M$. This does not give a lower bound for a change of coordinates fitted to just one complex fiber.

## Two costs for a function in the target field

Write $K=\mathbb C(p,q)$ for the target field inside $L$. Functions $p,q$ pull back to $P,Q$.

**Lemma 534.** On the smooth completion $\bar D$ of an irreducible affine plane curve assume that at every point at infinity $q$ has a pole and the pole order of $p$ is $n$ times that of $q$. Set $m=\deg(q\rvert_{\bar D})$ and take a reduced fraction $r=A(p,q)/B(p,q)$ with

$$
k=\max(\deg_p A,\deg_p B)>0,\quad
e=\max(\deg_q A,\deg_q B),\qquad 2e\lt n .
\qquad\text{(1446)}
$$

Then

$$
\deg(r\rvert_{\bar D})\ge km(n-2e)>0 .
\qquad\text{(1447)}
$$

Indeed the monomials $p^iq^j$ have distinct pole weights $ni+j$ for $0\le j\le e<n$. At each point at infinity the larger of the two pole orders is at least $kn$ times that of $q$. Their sum over infinity is thus at least $knm$. At a common finite zero $v$ let $j_v$ be the local intersection length. The power $\mathfrak m_v^{j_v}$ lies in the ideal $(A,B)$, so on each branch over $v$ the smaller vanishing order of $A,B$ is at most $j_v$ times the order of $q-q(v)$. For each fixed $v$ the latter orders sum to at most $m$. Closing each curve in its own bidegree in $\mathbb P^1\times\mathbb P^1$ gives $\sum_v j_v\le2ke$ by intersection, since there is no common component. A constant numerator or denominator gives no common zero. Subtract at most $2kem$ for the base points to get (1447).

**Lemma 535.** For each prime curve $D$ in the affine target write

$$
R_D=\sum_{E\mid D}(e_E-1)f_E
\qquad\text{(1448)}
$$

for ramification indices and residue degrees in the finite normalization in $L$. There are finitely many positive terms, and at least one since otherwise the connected cover would be étale outside a finite set in the simply connected plane and have degree one. Here removing finitely many points preserves simple connectivity in complex dimension two.

If $r\in K$ is a pencil in $L$, it is a pencil in $K$ as well, and

$$
2g_L(r)-2\ge d(2g_K(r)-2)+
\sum_{D:\ r|_D\text{ nonconstant}} R_D\thinspace\deg(r\rvert_{\bar D}).
\qquad\text{(1449)}
$$

Apply Riemann–Hurwitz on the smooth projective generic curves over $\mathbb C(r)$ with function fields $L,K$. A divisor $D$ on which $r$ varies gives a closed point on the target curve of degree $\deg(r\rvert_{\bar D})$. Each point upstairs has the further residue degree $f_E$. These give the stated summands, and any other valuations contribute nonnegatively.

## Why two changes of output suffice

Choose a reduced curve $D_\ast$ whose complement has a finite étale cover by restriction of $F_0$ and which contains every curve with positive $R_D$. Choose general linear coordinates $p_0,q_0$ with poles of equal orders on each branch at infinity of $D_\ast$. Avoiding its finitely many directions at infinity suffices. Make two successive changes

$$
q=q_0+c_1 h_1(p_0),\qquad p=p_0+c_2h_2(q)
$$

of sufficiently large degrees $n_1,n$ respectively, using [Lemma 526](translations.md#several-discs-in-a-single-graph) on the current image of the curve each time. After the first change $q$ has pole orders $n_1$ times those of $p_0$, so is finite on the affine curve and satisfies the growth hypothesis in the required direction. After the second change $p$ has pole orders $n$ times those of $q$.

The [discs and the ramification argument](translations.md#the-genus-cost-survives-every-intermediate-cover) apply at both steps. Over the punctured graph the pullback is a connected smooth curve. Each component of the affine fiber meets it by quasi-finiteness, with multiplicity one there. Thus even for this more general map the polynomial fiber is irreducible, and its smooth projective model contains the same covering part. This suffices for [(1433)](translations.md#the-genus-cost-survives-every-intermediate-cover) and [(1434)](translations.md#the-genus-cost-survives-every-intermediate-cover). Choosing both degrees large gives 1 and 2, including genera greater than $G$ on the geometric generic fibers.

Choose $n$ also satisfying

$$
(n-2)/2>M,\qquad n-2M>2G+2d-2.
\qquad\text{(1450)}
$$

If a pencil $r$ of genus at most $G$ were dependent on $P$, the two relatively algebraically closed one-variable fields would coincide, contrary to the genus bound for $P$. Suppose $l_P(r)\le M$. By [(1434)](translations.md#the-genus-cost-survives-every-intermediate-cover) on the geometric generic fiber $r$ is a rational function of $Q$ there. Normalize one nonzero coefficient of the reduced fraction to one. Uniqueness and Galois invariance then put all its coefficients in $\mathbb C(P)$. Hence $r\in K$ and $l_P(r)=de$ with $e>0$ the $q$-degree from (1446), by Gauss's lemma.

If $k=0$ then $\mathbb C(r)=\mathbb C(Q)$ by relative algebraic closure, impossible by the genus bound for $Q$. Otherwise take a curve with $R_D>0$. It is among the transformed components of $D_\ast$. Since $e\le M$, Lemmas 534 and 535 give

$$
2g_L(r)-2\ge -2d+R_D\thinspace km(n-2e)
\ge -2d+n-2M>2G-2,
\qquad\text{(1452)}
$$

a contradiction. This proves Theorem 533.

## A finite map passes all three tests

**Example 536.** Start with $(y,x^d)$ and take

$$
Q=x^d+c_1h_1(y),\qquad P=y+c_2h_2(Q).
\qquad\text{(1453)}
$$

For the first change the branch line $q_0=0$ projects finitely to $p_0$ and $q_0$ is bounded. That suffices for [Lemma 526](translations.md#several-discs-in-a-single-graph). The transformed line is $q=c_1h_1(p_0)$ and the rest of the proof applies. Yet on $x=0$ both $x$ derivatives vanish and the $y$ derivatives are the nonconstant polynomials $c_1h'_1(y)$ and $1+c_1c_2h'_2(c_1h_1(y))h'_1(y)$. Each has zeros. Both components have critical points, at disjoint sets of points.

A hypothetical Keller counterexample also admits the changes of Theorem 533 and retains **smoothness** on the affine part of every fiber. This distinction limits any argument using just the genera and pencil degrees. If curves may be contracted, the density argument for the punctured graph needs a separate check.

## Sources

### CalCrem

Alberto Calabri and Ciro Ciliberto. [Birational classification of curves on rational surfaces](https://doi.org/10.1215/00277630-2010-003). Nagoya Mathematical Journal 199 (2010), 43–93. Theorem 0.2, p. 45, Remark 6.3, p. 67.

### VirVogt

Bianca Viray and Isabel Vogt. [Isolated and parameterized points on curves](https://doi.org/10.2140/ent.2026.5.1). Essential Number Theory 5 (2026), §6.1, p. 33, Castelnuovo–Severi inequality and proof of Lemma 6.1.1.
