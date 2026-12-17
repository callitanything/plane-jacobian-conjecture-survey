# How many sheets can a given genus support?

[Survey](../../README.md) · [Curves and infinity](../README.md#curves-and-infinity) · [Notation](../../guides/README.md) · [Sources](#sources)

Let $F=(P,Q)$ be a complex Keller map with $\deg P>\deg Q$. The **geometric degree** is the number of inverse images of a general point. Each nontrivial intermediate cover has degree at most $\min(4g,3g+4)$, where $g$ is the genus of its own curve over $\mathbb C(P)$. In particular the bound applies to the geometric degree of the full map when that degree exceeds one. Put

$$
\begin{aligned}
&z=P,\quad q=Q,\quad \gamma=\deg Q/\deg P=e/d<1,\quad \gcd(e,d)=1,\\
&\mathbb C(z,q)\subsetneq M\subseteq\mathbb C(x,y),\qquad
N=[M:\mathbb C(z,q)].
\end{aligned}
$$

Use the following notation on smooth projective curves. A pole contributes its order to the degree, but just one to the number of poles.

| Function field over the indicated base | Genus | Pole orders | Number |
| --- | --- | --- | --- |
| $M/\mathbb C(z)$ | $g$ | $b_i$ for $q$ | $k$ |
| $M/\mathbb C(q)$ | $g'$ | $a_j$ for $z$ | $l$ |

**Project result.** Theorem 115 ([Q0031](../../cases/Q0031.md)) and Theorem 118 ([Q0032](../../cases/Q0032.md)) together give

$$
g\ge2,\qquad N\le\min(4g,3g+4).
\qquad\text{(276)}
$$

In the full field $N$ is the geometric degree of $F$. If the two total degrees coincide and exceed one, proportionality of the top terms allows a linear change of target to reach the strict inequality of degrees. Keep track of which component supplies $g$ after such a change.

## Several degree estimates with different inputs

* [Makar-Limanov, p. 10](../polynomials/newton.md#mlpolytope) identifies the degree of the full field extension with the degree in $x$ of a polynomial relation, using generation by $x$ over the output field. The ensuing estimate uses Newton data.
* [Jelonek, Theorem 4.6](../foundations/existence.md#loja) bounds the degree of the nonproperness set for a generically finite dominant separable map. From the plane to itself the bound for a nonempty set is $(\deg P\deg Q-\deg_{\rm geo}F)/\min(\deg P,\deg Q)$. This controls a curve in the target. To use Riemann–Hurwitz one also needs the multiplicities with which the covering branches over that curve.
* [Chau, Theorem 4.5 and the proof of Theorem C](fibers.md#chau99) relate the geometric degree to the Euler characteristics of the two general affine curves in the full field. The intermediate version below counts the poles of the function on the completed curve. Other punctures at which the function stays finite are included in the finite ramification calculation when they are ramified.
* The order of a cyclic action on a compact curve is a further integer. Compare the bounds $4G+2$ and $4G$ with one and at least two fixed points in genus $G\ge2$ in [Bujalance and Gromadzki, §3.4](#bujalance). We use the [one-boundary result of Kato](genus.md#katoborder). In an extremal case below the **degree of the map** is twice the **order of the rotation**.

## Two directions of a finite cover

Write $E$ for the nonproperness set. By [Chau's parametrizations](fibers.md#chau99), the two coordinates have degrees $dm,em$ on the normalization of each component for some positive integer $m$. Indeed the given parametrization has this ratio, and its generic multiplicity divides both coordinate degrees. In the finite normalization in $M$, sum $\sum f_i(e_i-1)$ over the prime divisors above the generic point of that component, with $f_i$ the residue degrees and $e_i$ the ramification indices. Multiply by $m$ and sum over the components to obtain an integer $D$.

A general transverse slice sees these multiplicities. Outside finitely many points the source and branch curves are smooth, the residue covers are unbranched and the transverse map is locally a power map. The coordinate slices in both directions are generically transverse. Thus

$$
2g-2+N+k=dD,\qquad 2g'-2+N+l=eD.
\qquad\text{(267)}
$$

For example, in the first equation the finite ramification is $dD$ and the contribution at infinity is $N-k$. In particular $D>0$.

Now cut the curve at large positive $z=R$ using the disks in the $v=q/R^\gamma$ sphere from [the rotation argument](genus.md#cutting-a-fiber-and-lifting-the-rotation). There are $r$ capped outer pieces of genera $G_i$, and

$$
g\ge\sum_i G_i+(d-1)(r-1).
\qquad\text{(268)}
$$

The lift $\varphi$ fixes every pole. The point $v=0$ is a regular value. The orbits there have lengths **$a_j$**, the pole orders in the *other* direction. Indeed these permutations come from taking $z$ around a large circle at $q=0$. The limiting centers are all nonzero, so this loop deforms off $E$ to a loop at any fixed general $q=q_0$ for sufficiently large radius. The latter winds around the poles of $z$ on that curve.

### The degree on one outer piece

Write $G$ for the genus, $w$ for the degree over the sphere, $h$ for the order of the lifted rotation on this piece, $p$ for the number of poles and $u$ for the number of orbits above zero. Use only the corresponding $b_i,a_j$ here. Then $d\mid h$, $a_j\mid h$ and $w=\sum b_i=\sum a_j$.

At a pole the tangent multiplier is $\exp(-2\pi i\gamma/b_i)$ by [the pole coordinate](differentials.md#why-a-single-parameter-works-at-a-pole). It is a primitive root of order $h$, hence

$$
c_i=\gamma h/b_i\in\mathbb Z_{>0},\qquad
\gcd(c_i,h)=1,\qquad b_i\le h-1.
\qquad\text{(269)}
$$

Riemann–Hurwitz for the cyclic quotient of genus $G_0$ gives

$$
\begin{aligned}
2G&=(p-2)(h-1)+\Delta,\\
\Delta&=2hG_0+\sum_{\mathcal O}(h-|\mathcal O|)\ge uh-w .
\end{aligned}
\qquad\text{(270)}
$$

The sum runs over short orbits away from the poles. The orbits over zero alone give the inequality. Each positive summand is at least $h/2$ and if larger is at least $2h/3$.

**[Q0031](../../cases/Q0031.md), Lemma 116.** For $G=0$ one has $w\le d$. For $G=1$ one has $w\le6$. For $G\ge2$ one has $w\le4G$ or $w=4G+2$. In the exceptional case

$$
\begin{aligned}
h=d=2G+1,\qquad e&=2G,\\
(b_i)=(2G,2G,2),\qquad (a_j)&=(2G+1,2G+1).
\end{aligned}
\qquad\text{(271)}
$$

**A sphere.** The two fixed points of the Möbius transformation lie over zero or infinity. All other orbits have length $h$. With one pole, the fixed point over zero is unramified, so $h=d$ and $w<h$ forces $w=1$. With two poles, their multipliers are inverse. Thus $\gamma(1/b_1+1/b_2)$ is an integer strictly between zero and two. One $b_i$ is one and the other $e/(d-e)$, so $d-e=1$ and $w=d$.

For the rest take $G>0$.

**At least four poles.** We have $w\le p(h-1)\le 2(p-2)(h-1)\le4G$.

**Three poles.** If $\Delta>0$, then $4G\ge2(h-1)+h>3(h-1)\ge w$. If $\Delta=0$ then $2G=h-1$, the quotient is a sphere with just the three pole orbits ramified, and the orbits over zero all have length $h$. Hence $w=h$ or $2h$. The latter gives $w=4G+2$ and

$$
2=\gamma(1/c_1+1/c_2+1/c_3).
$$

At least two $c_i$ must equal one. Writing $c$ for the third gives $\gamma=2c/(2c+1)$ and $d=2c+1$. A positive meridian at the image of the pole acts by $\varphi^{-c_i^{-1}}$, with inversion modulo $h$, by the tangent character in (269). The three meridians multiply to the identity. Thus $2+c^{-1}\equiv0\bmod h$, giving $h\mid 2c+1$. Since $d\mid h$, this proves (271).

**Two poles.** Here $2G=\Delta>0$. For $u=1$ we have $w\le h\le2\Delta$. For $u\ge3$, $\Delta\ge3h-w>h$, so $w<2\Delta$. Suppose $u=2$. Again $\Delta\ge h$ suffices. If $\Delta<h$, the quotient has genus zero and there is exactly one short orbit away from the poles. It must be over zero since $w<2h$. Thus $\Delta=2h-w$. When $\Delta\ge2h/3$ we have $w\le2\Delta$. The sole remaining value is $\Delta=h/2$.

In this last case the two orbit lengths are $h,h/2$. The relation $3/2=\gamma(1/c_1+1/c_2)$ forces $c_1=c_2=1$ and $\gamma=3/4$. The meridian product on the quotient sphere gives $h\mid h/2-2$ from the two contributions $-1$ and the involution. Since $4\mid h$, this forces $h=4$, $G=1$, $w=6$.

**One pole.** Kato gives $h\le4G+2$, hence $w\le4G+1$. Equality would give $w=h-1$, $h=4G+2$. There are at least two orbits over zero since $h-1$ cannot divide this $h$. Three or more would give $2G\ge-(h-1)+3h-(h-1)=h+2$. With two orbits both lengths are proper divisors of $h$, and they cannot both equal $h/2$. Hence $h-1\le h/2+h/3$ and $G\le1$. This completes the lemma.

### Combining the pieces

We know $g\ge2$ by [the small pole test](differentials.md#what-changes-in-genus-one). With $r\ge2$ use $w\le4G+d$ on each piece and $rd\le4(r-1)(d-1)$ in (268). This gives $N\le4g$. For $r=1$ the difference $g-G$ is a nonnegative multiple of $d$ by gluing. If $G=0$ this gives $g\ge d\ge N$, and $G=1$ gives $N\le6$. Thus $N>4g$ requires $G=g\ge2$ and (271). Substitution into (267) gives

$$
N=4g+2,\quad k=3,\quad (b_i)=(2g,2g,2),\quad D=3,\quad g'=g-1.
\qquad\text{(266)}
$$

In fact $g\ge3$ here. If $g'=1$ the small pole test with coordinates exchanged would require $a_j<d/e$ for some $j$, impossible since $a_j=d$ and $e=2g$. The exchanged ratio is nonintegral, so no subtraction in the target is needed. This finishes the argument of [Q0031](../../cases/Q0031.md).

## From a finite cover to a linear system

The second argument, [Q0032](../../cases/Q0032.md), uses the projective plane with coordinates $[z:q:1]$. We first compare the relevant hypotheses in the literature.

* [Lanteri and Palleschi, Theorem 4.1](#lpan) treat a regular surface embedded by a very ample divisor, with sectional genus at least two. Hyperellipticity of the general hyperplane section is equivalent to rationality of the surface with a ruling by conics. Their proof uses the Stein factorization of the adjoint map.
* [Haase and Schicho, Theorem 5](#haaseschicho) work with a nef and big divisor $H$ on a smooth rational surface. The bound $2\ell(-K\cdot H)\le H^2+9\ell^2$ uses the level $\ell=\sup\lbrace p/q:qH+pK\text{ effective},\ q>0\rbrace$. A positive multiple of a genus-zero pencil is one possible ending of the adjunction process.
* [Ciliberto, Dedieu and Mendes Lopes, §2.1 and Proposition 5.1](#cdml) start with a nondegenerate linearly normal surface of degree at least $2g-1$ in projective space of dimension at least three. On the minimal desingularization they prove nefness of the effective first adjoint and give the self-intersection calculation (5.1). For rational surfaces under the additional degree condition of Proposition 8.1, parts (iv) and (v) give the conic pencil and the lower bound $g-2$ in the surface case. Theorem 9.1(d) includes the hyperelliptic surfaces of degree $4g+4$ described there and their simple internal projections.

Here our line bundle comes from a map of degree $N>1$ **to the plane**. We have no very ample presentation of degree $N$ with the required sectional geometry. We include the common adjunction steps, then use information about which curves are missed by the source plane and which lie over infinity.

### Counting independent divisors

Let $S$ be the minimal resolution of the normalization of the projective plane in $M$. Write $\pi:S\to\mathbb P^2$ for the composite, $L$ for the pullback of the line at infinity, $K$ for the canonical divisor and $\rho$ for the Picard number. In this section use $r$ for the number of prime divisors ramified with index at least two **over curves meeting the affine target**. Let $s$ count the prime divisors contracted to points anywhere by $\pi$. In particular $r\ge1$ by (267).

We have $L$ nef, $L^2=N$ and

$$
L=\sum_i b_i B_i+Z,\qquad L\cdot B_i=1,\qquad \rho\ge k+r+s,
\qquad\text{(277)}
$$

where $B_i$ are curves mapping isomorphically onto the line at infinity, and $Z$ is effective with support over $o=[1:0:0]$. To see this, take $v=z/q$, $w=1/q$ away from $o$. Since $\gamma<1$, for bounded $v$ and sufficiently small nonzero $w$ we are in [the unbranched region (247)](genus.md#first-locate-the-branch-values). Locally each piece is $w=t^b$ and fills in smoothly. The line with $o$ removed is simply connected. Hence every curve over it is birational to the line, and the resulting finite birational morphism to a smooth line is an isomorphism.

A general $z=a$ pulls back to a smooth curve $C$ of genus $g$. It avoids the images of contractions and is smooth over the affine part by generic smoothness. The affine part is geometrically integral. At infinity the equation $v=aw$ gives one point per $B_i$, of pole order $b_i$ for $q$. If $\gcd_i b_i>1$, then $Z\ne0$ since otherwise $L\cdot B_1=1$ would be divisible by this gcd.

**Independence.** The dominant rational map from the affine source to $S$ is defined at the generic point of every plane curve. Both differentials there are invertible because their composite is $DF$. Thus no plane curve is contracted or maps into the listed $k+r+s$ divisors. A rational function whose divisor is supported on them pulls back to a unit at every prime of the plane and so is constant. By dominance it was constant already. The listed classes are independent in the Picard group. As in [the argument for differentials](differentials.md#why-the-forms-are-polynomial), $h^1(\mathcal O_S)=h^0(K)=0$. Thus $\mathop{\mathrm{Pic}}\nolimits^0(S)=0$, giving the rank bound.

Compare [Borisov, Proposition 2.1(3)](../finite-maps/covers.md#borstein), where the boundary of a sequence of blowups of the plane at infinity gives a basis, and [the localization sequence in a public project proposal](#ramgenus). With only a dominant rational map to an intermediate surface we have proved independence. This argument requires no open immersion from the whole source into that surface.

### What the adjoint system can see

Set $A=K+L$. By restriction to $C$ and the cohomology vanishings just used,

$$
h^0(S,A)=g,\qquad A\cdot L=2g-2,\qquad A^2=4g+6-N-\rho\ge0 .
\qquad\text{(278)}
$$

Here $|A|$ restricts to the complete canonical system of $C$. Hence each fixed curve is orthogonal to $L$. The nefness proof is the argument of [Proposition 5.1(i)](#cdml). If $A$ meets an irreducible curve negatively, effectivity forces its square to be negative and nefness of $L$ gives negative intersection with $K$. Adjunction then gives a smooth rational curve of square $-1$ orthogonal to $L$, impossible on the minimal resolution. Hodge decomposition and the exponential sequence give $b_2=\rho$, $b_1=0$. Noether's formula gives $K^2=10-\rho$ and yields (278). In particular $0\le A\cdot B_i=-1-B_i^2$.

Already (266) is impossible. Its three pole orders are all even, forcing $Z\ne0$ and $\rho\ge3+1+1=5$. But (278) would give $A^2=4-\rho<0$. Thus $N\le4g$.

**Small Picard ranks.** If $k+r+s\le3$ then $N\le2g$.

* For $k=1$ we have $L=NB_1+mT$ with a single contracted curve $T$ and $m>0$. Put $B_1^2=-c$, $T^2=-a$, $B_1\cdot T=t$. Here $c,a\ge1$ by nefness of $A$ and the Hodge index theorem. Then $-Nc+mt=1$, $Nt=ma$. Thus $\gcd(N,m)=1$ and $N\mid a$. Adjunction gives $K\cdot T\ge a-2\ge N-2$ and $K\cdot B_1=c-2$. Hence $2g-2\ge N(c-1)+m(N-2)\ge N-2$.
* Otherwise $k=2$, $s=0$. Write $B_i^2=-c_i$, $B_1\cdot B_2=t$. Then $tb_j=1+c_i b_i>b_i$ for $i\ne j$, so $t\ge2$. Consequently $2g-2=N+\sum(c_i-2)b_i=(t-1)N-2\ge N-2$.

We may assume $N>2g$, so $N\ge5$ and $\rho\ge4$. If the adjoint image is a surface in $\mathbb P^{g-1}$, its degree is at least $g-2$ by nondegeneracy. After resolving base points the moving part has square at least this degree. Restoring the fixed part can only increase the square since the difference is that part intersected with the sum of two nef divisors, the pullback of $A$ and the moving part. Thus $A^2\ge g-2$ and $N\le3g+8-\rho\le3g+4$. It remains to treat a curve image.

### The conic pencil

Resolve the adjoint map and take the Stein factorization. The base curve is dominated by the plane and hence rational. Use a coordinate $u\in M$ on it and let $U$ be a general connected fiber. The moving linear system comes from $\mathcal O(n)$ on this line with $n\ge g-1$. The fixed and exceptional parts are orthogonal to the pullback of $L$. Hence

$$
n(L\cdot U)=2g-2 .
$$

Here $L$ denotes its pullback. One may resolve away from $C$, since the canonical system there has no base point. The degree $L\cdot U$ of $C\to\mathbb P^1_u$ is at least two by the genus. Hence $n=g-1$, $L\cdot U=2$, and the system on the line is complete. The pencil was already free on $S$. Its general member pushed down to $S$ has nonnegative square, at most $4/N<1$ by the Hodge index theorem. Two general members therefore have no intersection.

The general $U$ maps isomorphically onto a conic. Indeed a double cover of a line would have equation $q=a(u)z+b(u)$ for the image over $\mathbb C(u)$, since $z,u$ are independent. Then $[M:\mathbb C(u,z)]=2$ and $N\ge5$ would give a strictly larger field than $\mathbb C(z,q)$ rational over $\mathbb C(z)$. This contradicts [the genus-zero exclusion](genus.md#statement-and-implications). Now $A\cdot U=0$ by adjunction. Writing $A\sim(g-1)U+Y$ with $Y$ fixed, we have $Y\cdot U=Y\cdot L=0$ and $Y^2=A\cdot Y\ge0$. The Hodge index theorem forces $Y=0$ since a nonzero effective divisor cannot be numerically trivial. Thus $A^2=0$.

Write sections as $H\thinspace dz\wedge dq$ allowing poles up to $L$. Pullback makes each $H$ polynomial on the plane. They have no common nonconstant factor, since its zero curve would map onto a fixed curve meeting $L$ positively. Write $u=f/h$ with coprime plane polynomials. Since the system on the line is complete, a basis has form $H_0u^j$ for $0\le j\le g-1$. Polynomiality at both ends gives $h^{g-1}\mid H_0$, and the common factor condition gives after scaling

$$
h^{g-1-j}f^j,\qquad 0\le j\le g-1 .
\qquad\text{(282)}
$$

At $B_i$ one has $dz\wedge dq=-w^{-3}dv\wedge dw$ of pole order $2b_i+1$. Since $B_i$ is not fixed, the least order of the functions (282) there is $b_i+1$. **In the full field** this gives $g-1\mid b_i+1$ by taking the minimum of the valuations of $f,h$. For a proper intermediate field only the products are known to lie in $M$, and pulling back a valuation can multiply its order.

Two further restrictions are decisive.

1. Every fiber of $u$ has a component outside the support of $L$. For any nonzero linear form in $f,h$ its power of exponent $g-1$ lies in the span of (282), with positive order at $B_i$. Hence the linear form is nonconstant and has an affine zero curve. At its generic point $[f:h]$ is defined and its image is a curve over the finite plane.
2. The general image conic misses $o$. Otherwise projection $q$ from $o$ would have degree one on the conic, giving $M=\mathbb C(u,q)$, contrary to the genus-zero exclusion with coordinates exchanged.

Write $L=T+V$ for the horizontal and vertical parts with respect to $u$. By the second restriction every component of $T$ is among the $B_i$. Hence $T\cdot U=2$ gives $\min b_i\le2$ and, in the full field, $g\le4$ by divisibility.

### Counting blowups in the fibers

Contract vertical smooth rational curves of square $-1$ successively, reaching $S_0$. A reducible fiber would have negative squares on its components by connectedness and intersection with the whole fiber. Since its canonical intersection is $-2$, adjunction would produce another contractible curve. If the fiber is $mD$ with irreducible support, then $D^2=0$, $mK_0\cdot D=-2$, where $K_0$ is the canonical class. Adjunction makes $K_0\cdot D$ even, hence $m=1$ and $D$ is a smooth rational curve. Thus $S_0$ is a smooth family of projective lines over a projective line and has Euler number four. If $j$ blowups recover $S$, then $\rho=2+j$ and (278) gives

$$
N=4g+4-j .
\qquad\text{(283)}
$$

Write $T_0,V_0,U_0$ for the pushforwards. We show $j\ge2g$.

**Reduced $T$.** There are two sections or one bisection. Then $\lambda=L\cdot T\le2$ and $p_a(T)\ge-1$. Since $K+L\sim(g-1)U$, adjunction gives $T^2=2p_a(T)-2g+\lambda$. Downstairs $K_0+T_0$ has degree zero on the generic rational fiber, hence restricts trivially. Move it to a vertical divisor and use the irreducible reduced fibers to get $K_0+T_0\sim aU_0$. Intersect with $T_0$ to obtain $a=p_a(T_0)-1$. Since $K_0^2=8$, we have $T_0^2=4(p_a(T_0)+1)$.

At each blowup the strict transform of $T_0$ has multiplicity $m\le2$ at the center since it meets the whole fiber in degree two. Its self-intersection and arithmetic genus decrease by $m^2$ and $m(m-1)/2$ respectively. Thus only centers with $m=1$ contribute to

$$
j\ge j_1=4(p_a(T)+1)-T^2
=2g+2p_a(T)+4-\lambda\ge2g .
\qquad\text{(284)}
$$

**A doubled section $T=2B$.** Here $L\cdot B=1$, so $g-1=A\cdot B=-1-B^2$. If $j_B$ blowups are on the successive transforms of $B_0$, then $B_0^2=-g+j_B$. Write $V_0=\sum_\alpha m_\alpha U_{0,\alpha}$ as a sum of fibers. Intersect $K_0+2B_0+V_0\sim(g-1)U_0$ with $B_0$ to find

$$
\sum_\alpha m_\alpha=g+1-B_0^2=2g+1-j_B .
\qquad\text{(285)}
$$

Track the pushforward of $L$ at each stage. At a blowup take its total transform and subtract the new exceptional curve once. This follows by pushing down $K+L\sim(g-1)U$ to both models and using the canonical class formula. The difference of the divisors is exceptional and its coefficient is fixed by the class. All stages are effective.

In each fiber track the **minimum** coefficient on its components, including zeros. A new exceptional coefficient is the multiplicity at the center minus one. Hence the minimum drops by at most one, and cannot drop at a center on the doubled section. Starting from $m_\alpha$ the minimum must reach zero by the first restriction above. Thus $j-j_B\ge\sum m_\alpha=2g+1-j_B$.

In either case $N\le2g+4$, completing (276) in the pencil case and proving the project bound.

## A control with a cuspidal branch curve

In [Q0032](../../cases/Q0032.md), Example 122, let $X=a/b$, $Y=b$ and take

$$
P=X^2-Y,\qquad Q=X^3-\tfrac32XY .
\qquad\text{(287)}
$$

The Jacobian in $X,Y$ is $-3Y/2$, so the Jacobian in $a,b$ is $-3/2$. The integral closure over the finite plane is $\mathbb C[P,X]$ by $X^3-3PX+2Q=0$ and $Y=X^2-P$. The finite branch curve $(t^2,t^3)$ has the requested polynomial parametrization. But $Q$ is cubic in $X$ over $\mathbb C(P)$, so [the rational intermediate test](genus.md#statement-and-implications) rules out polynomializing the pair by any rational input substitution while keeping a nonzero constant Jacobian. A polynomial automorphism of the output can always be undone. The rational pair itself lacks regularity on the entire source plane.

## Sources

### Bujalance

E. Bujalance and G. Gromadzki. [On fixed points of periodic self-homeomorphisms of compact topological surfaces](https://topology.nipissingu.ca/tp/reprints/v41/tp41018.pdf#page=9). Topology Proceedings 41 (2013), 361–376. §3.4, Theorems 3.4.1 and 3.4.2 on p. 368. We compare only the orientation-preserving setting of the holomorphic actions here.

### LPan

Antonio Lanteri and Marino Palleschi. [On the adjoint system to a very ample divisor on a surface and connected inequalities. Nota II](https://www.bdim.eu/item?fmt=pdf&id=RLINA_1981_8_71_6_166_0#page=2). Rendiconti, Accademia Nazionale dei Lincei, series 8, 71 (1981), 166–175. Theorem 4.1 and its use of Stein factorization, pp. 166–167, and Remark 5.1.

### HaaseSchicho

Christian Haase and Josef Schicho. [An inequality for adjoint rational surfaces](https://arxiv.org/abs/1306.3389v1). Version 1 (2013), §2 and Lemma 1 on p. 3, Theorem 5 and (1)–(2) on pp. 4–5.

### CDML

Ciro Ciliberto, Thomas Dedieu and Margarida Mendes Lopes. [On surfaces of high degree with respect to the sectional genus](https://arxiv.org/abs/2503.22299v2). Version 2 (2026), §2.1 on p. 3, Proposition 5.1(i), (iii) and (5.1) on p. 9, Proposition 8.1(iv)–(v) on p. 25 and Theorem 9.1(d) on p. 26.

### RamGenus

The dcposch/jc2 project. [Minimal-resolution ramification arithmetic genus](https://github.com/dcposch/jc2/blob/15dcad7b1e65e8cb3d39e9aaac1d4c44063ec4fc/box/minimal-resolution-ramification-genus-swarmHQ-20261107T0755Z/producer-proposal.md#L39-L51). Public working note dated 7 November 2026, opening hypotheses and lines 39–51. Only the divisor-class argument is compared. The proposal labels its overall conclusion as awaiting independent review.
