# A genus bound on every translate

[Survey](../../README.md) · [Curves and infinity](../README.md#curves-and-infinity) · [Notation](../../guides/README.md) · [Sources](#sources)

[Kaliman's reduction](../polynomials/exactness.md#kalreduction) already allows changes of output making every finite fiber irreducible for a hypothetical plane counterexample. In [Friedland, Corollary (5.2)](../polynomials/exactness.md#fri99), a Jacobian pair includes noninvertibility. With all fibers of the chosen component irreducible, the regular fiber has genus at least two. A polynomial change of the first output gives an arbitrarily large uniform genus lower bound on every nontrivial intermediate curve, including at exceptional fiber values. The argument builds many disjoint discs that each carry the full complement group.

## Several discs in a single graph

[Kaliman's uniform theorem](#kaluniform) gives an important comparison. For a fixed plane curve, Lemma 4.3 treats a graph with a large coefficient and a simple root over a good line. Proposition 4.8(ii),(iv) bounds the codimension of a bad set and gives surjectivity from the graph outside it under the no-vertical-line condition, in the graph family of §4. When that codimension exceeds one, the closure of the union of its translates in the constant-term direction is still proper. Here we need **disjoint parts of a graph**, each with surjectivity, to add their separate costs in ramification.

**Lemma 526 ([Q0095](../../cases/Q0095.md)).** Take a nonempty reduced complex plane curve $D$ in coordinates $p,q$ and write $V=\mathbb A^2\setminus D$. Suppose

$$
q:D\to\mathbb A^1\ \text{is finite},\qquad
|p|\le B(1+|q|)^\alpha\quad\text{on }D
\qquad\text{(1428)}
$$

with $B,\alpha>0$. Take a finite set $E$ outside which the projection is étale. Choose an integer $n\ge3$, $n>\alpha$, and a monic $h$ of degree $n$ with simple critical points and distinct critical values, injective on $E$, with $h(E)$ disjoint from the critical values. For instance use $h(q)=(q-\beta)^n-n(q-\beta)$ avoiding finitely many $\beta$. The critical values are independent of $\beta$ and the value difference at any two distinct fixed points is a nonzero polynomial in $\beta$.

For all sufficiently large $|c|$ and **every** $s\in\mathbb C$, the graph

$$
L_s=\lbrace p=s-ch(q)\rbrace
\qquad\text{(1429)}
$$

contains $n-2$ pairwise disjoint closed topological discs $\Delta$, each with boundary off $D$, meeting $D$ transversely in the smooth locus, and with

$$
\pi_1(\Delta\setminus D)\longrightarrow \pi_1(V)
\quad\text{surjective}.
\qquad\text{(1430)}
$$

**Proof.** A line $q=u$ for $u\notin E$, punctured by $D$, already surjects by the [vertical slice argument](transport.md#where-a-normal-image-comes-from). We will deform a compact disc containing its punctures.

Put $w=s/c$. For each fixed $w_0$ there are at least $n-2$ simple roots of $h(q)=w_0$ off $E$. A multiple root is then a single double root with all roots off $E$. Otherwise at most one root lies in $E$. Take disjoint small discs $W_j$ around the chosen simple roots with closures off $E$. Choose local inverse branches $\psi_j$ of $h$ near $w_0$ taking values there. Over these discs the curve consists of disjoint graphs $p=p_i(q)$ with $|p_i|<R$ for some common $R$. For $w$ near $w_0$ and large $|c|$ use

$$
|p|\le R,\qquad q=q_j(p)=\psi_j(w-p/c).
\qquad\text{(1431)}
$$

These discs lie on $L_s$. Deform by $q_j(\tau p)$, $0\le\tau\le1$. By Rouché's theorem each $p=p_i(q_j(\tau p))$ has exactly one solution inside, counted with multiplicity. These are distinct simple punctures moving continuously. An isotopy of the disc following the punctures gives a homotopy of maps from one fixed punctured disc into $V$. At $\tau=0$ we have surjectivity, hence also at $\tau=1$. A finite subcover gives a common bound on $|c|$ over a bounded closed set of $w$.

For large $|w|$ take $t^n=w$ and $q=tv$. Then $h(tv)/t^n$ tends to $v^n$. Around each root of unity of order dividing $n$, take small disjoint discs off zero. The implicit function theorem gives inverse branches on a fixed neighborhood of one for all large $|t|$. Scaling the discs by $t$ keeps them off $E$. By (1428) take $R=B_1(1+|t|)^\alpha$ for a fixed large $B_1$. Now the inverse branches are evaluated at $1-p/(cw)$, uniformly near one for $|p|\le R$ and $|c|\ge1$ since $n>\alpha$. The same homotopy works for all $n$ discs.

## The genus cost survives every intermediate cover

**Theorem 527.** Suppose $F=(P,Q)$ is a noninvertible complex Keller pair, with field degree $d>1$. Apply Lemma 526 to the nonproperness curve, with $\alpha=\deg P/\deg Q$. Its hypotheses follow from [Chau's parametrizations](boundary.md#chau04). On every component the second coordinate is nonconstant and the degrees occur in the indicated ratio, so the parametrizing line is finite over $q$ and the growth bound holds. Set

$$
P'=P+ch(Q).
\qquad\text{(1432)}
$$

Every fiber $P'=s$ is smooth irreducible in the affine plane and $Q$ has degree $d$ on its completion $C_s$. In every factorization of $Q$ through a smooth projective $Y$, with degrees $a,b$ in that order,

$$
2g(Y)\ge(n-4)(b-1),\qquad ab=d.
\qquad\text{(1433)}
$$

For any rational function $r$ on $C_s$ outside $\mathbb C(Q)$, taking $Y$ with field $\mathbb C(Q,r)$ gives

$$
\deg r\ge a(n-2)/2.
\qquad\text{(1434)}
$$

These conclusions also hold on the geometric generic fiber with the corresponding field of constants.

**Proof.** Smoothness is immediate from the unchanged nonzero Jacobian. The connected finite étale cover above $V$ has transitive monodromy. Even one punctured disc in $L_s$ has this whole image, so the cover over $L_s\setminus D$ is connected. It is dense in the fiber by quasi-finiteness and finiteness of $L_s\cap D$. This proves irreducibility and the degree statement since $Q$ is the pulled back graph coordinate.

There are already $d$ distinct points on $C_s$ over each point off $D$ on the graph. Every intermediate map of degree $b$ to that line is unramified there and its cover over each punctured disc is connected as an image of the first cover. The full inverse image of each disc on $Y$ is a connected compact surface with nonempty boundary. It has Euler characteristic at most one, costing at least $b-1$ in ramification. The contributions are disjoint. Hence $2g(Y)-2+2b\ge(n-2)(b-1)$. For $r$ as above compare (1433) with the genus bound $(b-1)(\deg r/a-1)$ for the image of $(Q,r)$ as in [Lemma 523](gonality.md#two-genus-comparisons).

For the geometric generic statement, choose a countable algebraically closed field of definition for the coefficients of the maps and the change of output. A violating factorization, the smooth models and identifications would be definable over a finitely generated extension of this field with the fiber parameter adjoined. Embed that extension into $\mathbb C$ over the countable field by sending a transcendence basis to algebraically independent numbers. This preserves the degrees and genera, giving a violation on a complex fiber. The embedding need not fix every complex constant.

## What is equivalent to existence?

**Corollary 528.** A plane counterexample exists if and only if there is a complex polynomial $P_\ast$ with all finite fibers irreducible as polynomials and a map of degree $d>1$ on the completed geometric generic fiber satisfying [the strict inequality (1421)](gonality.md#two-genus-comparisons) with the differential dual to $J(P_\ast,-)$.

Sufficiency is [Theorem 525](gonality.md#recovering-the-mate). For necessity take $n>2d+2$ in Theorem 527 and $P_\ast=P'$. Use $Q$ and $dQ/J(P,Q)$. This differential gives $\delta=0$ including above poles of $Q$, and (1433) gives $g(Y)>(b-1)^2$ for every $b>1$. The order of choice matters. We choose a new polynomial $P_\ast$ for each sufficiently large $n$.

## What happens to one side of a rectangle?

**Corollary 529.** Suppose the monomials of $P$ lie in the rectangle with opposite corners $(0,0)$ and $(A,B)$, with $A>B>0$ and coefficient one on $x^Ay^B$. After (1432) normalize the new corner coefficient to one. Then [condition (V)](thresholds.md#one-side-of-a-rectangle) has the same truth value as before. The genus of each piece on the side where $x$ has a pole stays fixed even as the genus of the whole curve increases.

**Proof.** Write $(A,B)=d_0(a_0,b_0)$ with $\gcd(a_0,b_0)=1$. For every positive irrational weight ratio the leading monomials of $P,Q$ have zero mutual Jacobian. Otherwise their bracket would have strictly positive weight. Thus the exponent of the leading monomial of $Q$ is a multiple of $(a_0,b_0)$. The largest such multiple wins at every positive irrational ratio. Letting the ratio tend to zero and infinity shows it is again a corner. Write the multiple as $e_0$, so $\alpha=d_0/e_0$. The new corner is $\lambda(A,B)$ with $\lambda=ne_0/d_0>1$.

Let $H$ be a horizontal curve for $P$ where $x$ has a pole. We use the input of [Theorem 517](thresholds.md#one-side-of-a-rectangle) that $Q$ is finite at its general point. The image of $H$ thus traces a component of the nonproperness curve. On the normalization of its completion the two coordinates have poles at the same single point by polynomial parametrization. Their orders are in ratio $d_0:e_0$, so the term of degree $n$ in $Q$ dominates in (1432). Hence $H$ stays horizontal with degree $m'_H=\lambda m_H$. Conversely on any such horizontal for $P'$, $Q$ and then $P$ are finite generically, and $P$ is nonconstant by [Chau's ratio](boundary.md#chau04). The same valuations occur on both resolutions since the varying output prevents their centers from being closed points.

At a general point of $H$ take $P$ as one local coordinate. The order of $dP\wedge dQ$ along $H$ equals $e_H-1$, by expansion in a transverse coordinate. This two-form only changes by a nonzero scalar. In the notation of [(1403)](thresholds.md#one-side-of-a-rectangle), using $d_0$ for the corner gcd,

$$
e'_H=e_H,\qquad c'_0=\lambda c_0,\qquad
T'=\lambda T,\qquad (N',\ell',g')=(N,\ell,g).
\qquad\text{(1436)}
$$

Indeed the integer generators defining $c_0$ all scale by $\lambda$. The rest follows from [(1403)](thresholds.md#one-side-of-a-rectangle).

The global genus estimate can even be realized after changing the outputs of an ordinary finite map with critical points. See [the obstruction for low-genus pencils](pencils.md).

## Sources

### KalUniform

Shulim Kaliman. [Uniform Zariski's Theorem On Fundamental Groups](https://arxiv.org/abs/alg-geom/9711033v1). Version 1 (1997), §4, Lemmas 4.3 and 4.6 and Proposition 4.8(ii),(iv), pp. 10–12. The compatibility in Proposition 4.8 concerns the full graph in that family.
