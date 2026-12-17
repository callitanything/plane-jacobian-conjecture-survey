# A genus bound that would produce a polynomial mate

[Survey](../../README.md) · [Curves and infinity](../README.md#curves-and-infinity) · [Notation](../../guides/README.md) · [Sources](#sources)

The gonality of a smooth projective curve is the least degree of a nonconstant map to the projective line. A small gonality alone gives little control on the differential of a proposed mate. Instead, compare the genus of **every intermediate curve** with a number measuring where a given differential vanishes more than ramification would predict.

The key calculation takes place first on $\mathbb P^1\times\mathbb P^1$, then on the compactified tangent bundle of $\mathbb P^1$. The [reverse implication](translations.md) uses topology to create high genus on all the intermediate curves. Together the two implications give an existence criterion equivalent to a counterexample. No pair meeting the criterion is known.

## Two genus comparisons

Work over an algebraically closed field $k$ of characteristic zero. Let $C$ be a smooth connected projective curve, $q:C\to\mathbb P^1$ of degree $d>1$, and $\omega$ a nonzero rational differential on $C$. Let $e_A$ be the local degree of $q$ at $A$. Define

$$
\delta=\sum_{A\in C}\max(0,1+\mathop{\mathrm{ord}}\nolimits_A\omega-e_A).
\qquad\text{(1419)}
$$

For each factorization into maps of smooth connected projective curves write

$$
C\xrightarrow{\rho}Y\xrightarrow{q_Y}\mathbb P^1,
\qquad a=\deg\rho,\quad b=\deg q_Y,\quad ab=d.
\qquad\text{(1420)}
$$

Require, for every such factorization with $b>1$, including $Y=C$,

$$
g(Y)>(b-1)(b-1+\delta/a).
\qquad\text{(1421)}
$$

There are only finitely many intermediate fields since the separable extension has a finite normal closure.

**Lemma 523 ([Q0095](../../cases/Q0095.md)).** Under (1421), $q$ realizes the gonality and is unique up to a target automorphism. Moreover $\omega=q^\ast\eta$ for a rational differential $\eta$ on the projective line.

**Proof.** If $r\notin k(q)$ has degree at most $d$, take $k(Y)=k(q,r)$. Here $b>1$. The image of $(q,r)$ in the product of two projective lines has normalization $Y$ and arithmetic genus

$$
(b-1)(\deg(r)/a-1)\le(b-1)^2.
$$

This contradicts (1421). A nonconstant element of $k(q)$ of degree at most $d$ is a linear fractional transform of $q$. This proves the first assertion. Compare [Roé and Xarles, Theorem 2](#roexar), where the uniqueness criterion assumes simplicity. Here the inequalities on proper intermediate curves matter when $q$ factors.

In a coordinate $z$ on the target put $W=dq/\omega$, writing $q$ also for $z\circ q$. Under a coordinate change $W$ is multiplied by $dz'/dz$. Thus we are measuring poles of a section of $q^\ast T\mathbb P^1$. Its order is $e_A-1-\mathop{\mathrm{ord}}\nolimits_A\omega$ when computed in a regular coordinate at $q(A)$. Over infinity use $d(1/q)/\omega$. The total pole degree is precisely $\delta$.

If $W\notin k(q)$ take $k(Y)=k(q,W)$. Now the section descends to $q_Y^\ast T\mathbb P^1$ and its poles have total degree $\delta/a$. Compactify the tangent bundle by the infinity section $E$ and write $f$ for a fiber class. The normal bundle of $E$ is the dual of the tangent bundle, so $E^2=-2$. Also $E\cdot f=1$, $f^2=0$, and adjunction gives $K_S=-2E-4f$. The graph on $Y$ maps to an integral curve $B$ on this surface with normalization $Y$, because the two functions generate $k(Y)$. Its intersection with $E$ counts the poles and its degree over the base is $b$. Therefore

$$
\begin{aligned}
B&\sim bE+(2b+\delta/a)f,\\
g(Y)&\le 1+B\cdot(B+K_S)/2\\
&=(b-1)(b-1+\delta/a).
\end{aligned}
\qquad\text{(1423)}
$$

This is the usual arithmetic genus calculation on a Hirzebruch surface, as in [Borodzik and Moe, Definition 2.1 and (2.3)](#bornhirz) with $e=2$ and type $(\delta/a,b)$. It only uses the class of $B$. No cuspidality assumption is needed for adjunction. This contradicts (1421), hence $W=w(q)$ and $\eta=dz/w(z)$ works.

## How many values can be missed?

Let $P\in\mathbb C[x,y]$ be nonconstant with **every** $P-\lambda$ irreducible as a polynomial. Write $K=\mathbb C(t)$ and $k=\overline K$. Let $U_0=\lbrace P=t\rbrace$ over $K$, with smooth completion $C_0$, and $U,C$ their extensions to $k$. Generic smoothness holds in characteristic zero. A geometric factorization would specialize to a factorization for general complex values. As in the [analysis of units](units.md), the ring

$$
R=\mathcal O(U_0)=\mathbb C[x,y]_{\mathbb C[P]\setminus\lbrace0\rbrace}
\quad\text{is factorial},\qquad R^\times=K^\times .
\qquad\text{(1424)}
$$

Indeed the only inverted primes up to associates are $P-\lambda$. Units after extending to $k$ can be different.

**Lemma 524.** If $q$ realizes the gonality and is unique up to target automorphism, $q(U)$ misses at most one value. If it misses one, choose coordinates so $q\in R$.

**Proof.** By [Roé and Xarles, Theorem 1(1)](#roexar), the unique gonal map over the separable closure gives a map of the same degree over $K$ to a genus-zero curve. Its plane conic model has a point by [Tsen's theorem](#tsenconic). Hence after a target change we may use a $K$-map to $\mathbb P^1$. Present it as $[A:B]$ for coprime $A,B\in R$. They have no common zero, even over $k$, since the ring is a factorial smooth curve ring and they generate the unit ideal.

Suppose exactly $r>0$ values $c_i$ are missed. These form a Galois-stable set. Use $L_i=A-c_iB$ for a finite value and $L_i=B$ for infinity. Each is a geometric unit on $U$. Their product is invariant, lies in $R$ and has no geometric zeros on $U$. Thus it belongs to $K^\times$. Put $F_i=q^\ast[c_i]$. Ratios have divisors $F_i-F_j$, and summing the divisors of the $L_j$ gives zero. Hence

$$
r\thinspace\mathop{\mathrm{div}}\nolimits L_i=rF_i-\sum_{j=1}^r F_j .
\qquad\text{(1425)}
$$

For $r>1$ disjointness of the fibers makes $L_i$ nonconstant of pole degree $(r-1)d/r<d$, a contradiction. For $r=1$ the missing value is $K$-rational. Put it at infinity to obtain a regular function on $U_0$.

## Recovering the mate

Take $D=J(P,-)$ and its dual relative differential on the generic fiber,

$$
\omega(D)=1,\qquad \omega=-dx/P_y=dy/P_x
\qquad\text{(1426)}
$$

where each formula is used with nonzero denominator. It has neither zeros nor poles on $U$. Thus $\delta$ can be computed at infinity.

**Theorem 525.** If there exists $q:C\to\mathbb P^1$ of degree $d>1$ satisfying (1421) for this $\omega$, then $\delta=0$ and there is $Q\in\mathbb C[x,y]$ with

$$
J(P,Q)=1,\qquad [\mathbb C(x,y):\mathbb C(P,Q)]=d .
\qquad\text{(1427)}
$$

Neither absence of critical points of $P$ on the plane nor absence of poles or ramification of $q$ on $U$ is assumed.

**Proof.** By Lemma 523 write $\omega=q^\ast\eta$. The differential $\eta$ has a pole. Pullback at local degree $e$ takes order $j$ to $e(1+j)-1$. Thus every pole is a missing value for $q(U)$. By Lemma 524 we may assume the only missing value is infinity and $q\in R$. At every finite value there is a point of $U$ above it, so $\eta$ has order zero there. Thus $\eta=c\thinspace dz$ with $c\in k^\times$. Since $Dq=1/c$ belongs to $K(C_0)$ and $C_0$ is geometrically integral, $c\in K^\times$. Now $S=cq\in R$ satisfies $DS=1$ and $dS=\omega$, yielding $\delta=0$.

One must still remove denominators over finite fibers. At a pole on $f=P-\lambda$ write $S=f^{-j}A$ with $j>0$ and $A$ a unit at the generic point. Then $DA=f^j$, so the residue of $A$ in the function field of $f=0$ is killed by the induced derivation. This derivation is nonzero since one partial of $f$ is nonzero of smaller degree. In characteristic zero its constants on this one-variable field are $\mathbb C$. Subtract the resulting constant times $f^{-j}$ from $S$ to lower the pole order without introducing any other finite pole. Repeating produces a polynomial $Q$ with the same derivative. This last argument is also used for [rational mates](../polynomials/exactness.md). The target changes, scaling and translations preserve the degree over the generic fiber, giving (1427).

In particular if such a $P$ has a critical point anywhere, every proposed $q$ of degree greater than one must have an intermediate curve violating (1421). The converse existence question needs the [uniform genus construction](translations.md). It does not follow from the gonality alone.

## Why the strict inequality matters

**Example 530.** Take $P=y^2-x^5$ and $q=x$. Every $P-s$ is irreducible because $x^5+s$ is never a square. The geometric generic fiber has genus two, with a double cover branched at five finite points and infinity. At the unique point at infinity the orders of $x,y$ are $-2,-5$, so $-dx/(2y)$ has order two there. This gives $\delta=1$. Only $a=1,b=2$ occurs in (1421), and both sides equal two. The origin is critical. There is no polynomial mate.

**Example 531.** For the abstract differential assertion take arbitrary $d>1$ and $h\ge0$. With coprime squarefree polynomials $R,S$ of degrees $2d+h,h$ respectively take the smooth completion of

$$
W^d=R(z)/S(z),\qquad q=z,\qquad \omega=dz/W.
\qquad\text{(1438)}
$$

A simple zero gives degree $d$. The finite zeros and poles are totally ramified, whereas $W/z^2$ has $d$ distinct nonzero limiting values above infinity. The tangent section has just $h$ simple poles above the zeros of $S$, giving $\delta=h$. The intermediate fields are $k(z,W^a)$. For $b>1$ each has the same $2d+2h$ branch values, all totally ramified. For $b=1$ there is no branching. Thus

$$
g(Y)=(b-1)(d+h-1)\ge(b-1)(b-1+h/a).
\qquad\text{(1439)}
$$

Among $b>1$ equality occurs just for $Y=C$. Still $W\notin k(z)$, so $\omega$ does not descend.

## Sources

### RoeXar

Joaquim Roé and Xavier Xarles. [Galois descent for the gonality of curves](https://archive.intlpress.com/site/pub/files/_fulltext/journals/mrl/2018/0025/0005/MRL-2018-0025-0005-a010.pdf#page=2). Mathematical Research Letters 25 (2018), 1567–1589. Definition of uniqueness and Theorem 1(1), p. 1568, Theorem 2, p. 1569.

### BornHirz

Maciej Borodzik and Torgunn Karoline Moe. [Topological obstructions for rational cuspidal curves in Hirzebruch surfaces](https://arxiv.org/abs/1410.4464v2). Version 2 (2014), §2.1, Definition 2.1, Remark 2.2 and (2.3), p. 3.

### TsenConic

The Stacks project authors. [Tsen's theorem](https://stacks.math.columbia.edu/tag/03RD). Theorem 59.67.10, Tag 03RD, consulted 16 December 2026. Apply the $C_1$ property to one quadratic equation in three variables.
