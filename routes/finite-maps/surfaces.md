# Étale maps between the plane and other surfaces

[Survey](../../README.md) · [Collisions and finite maps](../README.md#collisions-and-finite-maps) · [Notation](../../guides/README.md) · [Evidence](../../guides/README.md#how-to-weigh-the-evidence) · [Sources](#sources)

The surfaces $x^my=f(z)$, where $f$ has $d\ge2$ simple roots, all contain [open planes](#open-planes-and-special-lines). The exponent $m$ separates what is known about étale maps in each direction. In characteristic zero the comparison is as follows.

| Map required to be étale | $m=1$ | $m\ge2$ |
| --- | --- | --- |
| Plane to surface, finite complement | [Open](#maps-to-the-quadric) already for $d=2$ | [Exists](#prescribing-the-branching) for every $f$ |
| Plane onto surface | Open already for $d=2$ | [Exists](#a-surjection-after-composition) for every $f$, with unbounded degree |
| Surface to plane | [None](#no-map-to-the-plane-for-exponent-one) for any $f$ | [Open](#what-a-return-map-would-have-to-do). An example would refute JC(2) |
| Nonproper self-map of the surface | Open for $f=z^k-1$, $k\ge2$ | [Exists](#dpal) for $f=z^k-1$, $k\ge2$ |

The volume form is not exact for $m=1$ and exact for $m\ge2$, which explains the third row. A map from the plane to the surface gives a map into one of its plane charts only if the image avoids all the missing curves.

We work over $\mathbb C$ except where another field is specified. The constructions for $m\ge2$, their equivariant bounds and the nonexistence for $m=1$ hold over every algebraically closed field of characteristic zero.

## The direction of the map

In [Miyanishi's terminology, §1, pp. 157–158](lines.md#mipseudo) an affine pseudo-covering is an étale map between smooth affine varieties whose image misses a set of codimension at least two. On surfaces the omitted set is finite, possibly empty. A finite morphism is a much stronger requirement. By [Lemma 1.1](lines.md#mipseudo), for a quasi-finite map between smooth affine varieties of the same dimension, constant units on the source and torsion Picard group on the target suffice for the condition on the image. Indeed, suppose the generic point of a prime divisor is missed. A positive multiple of the divisor has a global equation. If its pullback vanishes anywhere, its zero set has a divisorial component by the principal ideal theorem. Quasi-finiteness forces this component to dominate the divisor. Thus the pullback is a unit, and dominance makes the equation constant.

Two qualifications matter in applications.

* [Miyanishi, Theorem 1.1](#misub) classifies normal affine surfaces with **torsion divisor class group** admitting a quasi-finite morphism from the plane. The list consists of the plane, its quotients by small finite linear groups and log affine pseudo-planes. This author's use of $\mathbb Q$-factoriality imposes a condition on the global class group. Smoothness alone will not give it.
* [Theorem 2.9 of the Oberwolfach report](#miowr) concerns an étale morphism **to** the affine plane. It reports nonexistence for a source which is an affine pseudo-plane of type $\mathrm{ML}_0$ or a Platonic $\mathbb A^1$-fiber space. For the pseudo-plane case take a genuine multiple fiber of multiplicity $d\ge2$. The phrase “at most one” in Definition 2.5 alone would also allow the plane, whose identity map is étale. The short report does not include the proof. For the same two classes see [Miyanishi, Theorem 3.3](lines.md#mipseudo) in the 2005 article. For pseudo-planes its proof compares the action of the covering group on a volume form with the invariance of the pullback. Its character has exponent $-n(d-1)$ with $0\lt n\lt d$, nonzero modulo $d$. The same report also discusses maps *from* the plane. See [the comparison with the lecture notes](lines.md#a-distinction-in-the-literature) and [the count using two-forms](lines.md#what-is-counted).

For the surfaces below one must check which surface is a quotient. For example, [Flenner and Zaidenberg, Theorem 1.1](#flenz) describe the universal cover and the cyclic action for an affine pseudo-plane of type $\mathrm{ML}_1$ with an effective $\mathbb C^\ast$-action. The equation $x^m y=z^d-1$ with $m>1$ describes the **cover** in their model. A map to this cover has a different target from a map to the pseudo-plane.

There is a close precedent with the plane as source. In [Miyanishi's lectures, pp. 106–107, Lemma 2.5.2 and the preceding construction](lines.md#milect), an open plane in a cyclic cover maps **onto the quotient**. The hypothesis of the lemma is a rational homology plane of negative logarithmic Kodaira dimension with the indicated ruling and a unique multiple fiber $dF$, where $F$ is an affine line and $d\ge2$. Lemma 2.5.5 allows further reduced reducible fibers and still assumes an irreducible multiple fiber. For $X^mY=f(Z)$ with simple roots the projection to $X$ has a **reduced** exceptional fiber. Applying these constructions to a quotient gives no automatic surjection onto its covering surface.

In [Lemmas 1.9, 1.10 and 1.13](lines.md#mipseudo) Miyanishi gives examples of pseudo-coverings from the plane, including surjections. For instance, Lemma 1.10 treats a cyclic $\mathbb A^1$-fiber space with two multiple fibers of multiplicities $m_1,m_2$ where $1<m_1<m_2$ and $m_1$ divides $m_2$. The proof constructs a non-Galois surjection of degree $m_2$. Whenever the map in these examples is not an isomorphism, the target has nontrivial fundamental group by Lemma 1.4 and Definition 1.5. The [simple connectivity argument below](#degrees-without-equivariance) distinguishes the surfaces $D_f$ from them. Lemma 1.9(2) rules out **Galois** pseudo-coverings in the simply connected cyclic case.

For the degree-two quotient compare [the maps in both directions](quotient.md#what-follows-already-from-factorization) and [the character of the action](quotient.md#why-the-character-of-the-action-matters).

## Open planes and special lines

Write

$$
D_f=\lbrace X^mY=f(Z)\rbrace,\qquad f(Z)=a\prod_{i=1}^d(Z-b_i),
\qquad m,d\ge 2,
$$

where $a\ne0$ and the $b_i$ are distinct. We write $D_{m,f}$ when the exponent has to be visible, in particular $D_{1,f}$ for $XY=f(Z)$. Without this index $m\ge2$. For $X\ne0$ the coordinates are $X,Z$. Above zero there are $d$ disjoint lines $L_i$ given by $X=0$, $Z=b_i$. This is the elementary split case of [Dubouloz's definition](#dfs). In the charts of [Dubouloz and Poloni, §3.1](#dpol), retaining exactly one special line $L_i$ gives an open plane

$$
X=u,\qquad Z=b_i+u^m v,\qquad
Y=av\prod_{j\ne i}(Z-b_j).
$$

The inverse $v=(Z-b_i)/X^m$ extends across $L_i$ by dividing $Y$ by the remaining factors. The two-form $\omega_f=X^{-m}dX\wedge dZ$ becomes $du\wedge dv$ on each chart. It is regular and nowhere zero. The class group is free of rank $d-1$. Indeed, inverting $X$ gives a factorial ring with units $cX^n$, so the only relation among the omitted primes is generated by $\mathop{\mathrm{div}}\nolimits(X)=\sum_i L_i$. This explains why the torsion hypothesis above matters.

[All open planes in this surface](planes.md) arise by retaining a single special line, even without specifying the projection. An open chart misses curves. Even an étale endomorphism of $D_f$ needs a pointwise analysis before one may claim that its restriction to a chart is a pseudo-covering.

**An order computation in a different family.** For $m=1$ and a polynomial $f$ with simple roots, [Leuenberger and Regeta, Proposition 6](#lrorders) write the form as

$$
\frac{dX\wedge dZ}{X}=-\frac{dY\wedge dZ}{Y}
=\frac{dX\wedge dY}{f'(Z)}.
$$

For another use of this form see [maps to the plane](#no-map-to-the-plane-for-exponent-one). On the chart $X\ne0$, track the smallest and largest exponents of $X$ in a Laurent expansion over $\mathbb C[Z]$. One shear fixes $X$, adds $Xa(X)$ to $Z$ and replaces $Y$ by $f(Z+Xa(X))/X$. The next interchanges the roles of $X$ and $Y$. Their Lemma 12 uses a reduced sequence of these automorphisms and $\deg f\ge3$. [Q0045](../../cases/Q0045.md) involves a quadratic, changes plane charts as well as surface coordinates and needs the order of a **product** of Jacobian factors. The recurrence has to be checked with those changes. Multiplying extreme exponents by a degree under polynomial substitution requires checking the constant term and possible ties.

## A cubic calculation

Take $m=2$, $f=z^2-1$ and call the surface $D$. [Dubouloz and Palka, Example 4.3, pp. 20–21](#dpal) give a family using Chebyshev polynomials. Their cubic member with scale one is

$$
\pi(x,y,z)=\big(x(4z^2-1),y,4z^3-3z\big).
$$

Put $A=4z^2-1$, $B=4z^3-3z$. Then $B^2-1=(z^2-1)A^2$ and $B'=3A$, so $\pi^\ast\omega_f=3\omega_f$. This proves étaleness across the zeros of $A$ as well. The field degree is three. A simple root of $B(z)=Z$ lifts any target with $X\ne0$, since each critical value also has a simple preimage. Each special line maps onto itself.

The formula has a version in every degree $e\ge2$. With the Chebyshev polynomials $T_e$ and $U_{e-1}$ put

$$
\eta_e(x,y,z)=\bigl(xU_{e-1}(z),y,T_e(z)\bigr),\qquad
T_e^2-1=(z^2-1)U_{e-1}^2,\qquad T_e'=eU_{e-1}.
$$

Then $\eta_e^\ast\omega_f=e\omega_f$, and $\pi=\eta_3$. A point with $X\ne0$, $Z\ne\pm1$ has $e$ preimages, all with $x\ne0$, so they lie in every plane chart. Restriction to a chart thus gives, for every $e\ge2$, a noninjective étale map from the plane to $D$. It is not proper, since a covering of $D$ by the plane would contradict the Euler characteristics two and one. The image has to be found separately, as follows for $e=3$. These maps commute with each other, which gives [two incomparable factorizations](composition.md#an-example-by-hand) of $\eta_{15}$.

To see how the plane covers this surface, follow [Adachi, Example 1.4](#adadan), from [Q0085](../../cases/Q0085.md). Start with the open chart $j$ retaining the line at $z=1$. Over $Z=-1$ there is a double root $z=1/2$ as well as the simple root $z=-1$. At the double root one can solve $x^2y=-3/4$ for every $y\ne0$. Thus $\pi j$ omits precisely $o=(0,0,-1)$. Now use the automorphism

$$
\tau(x,y,z)=(x,y+2z+x^2,z+x^2).
$$

It moves $o$ to $(0,-2,-1)$. That point is fixed by $\pi$ and also has preimages with $z=1/2$, $y=-2$, $x^2=3/8$. Therefore $\pi\tau\pi j$ is an étale **surjection** of degree nine. The cubic endomorphism is already in the literature. The extra step to check is how a missing point moves relative to the other sheets.

## Prescribing the branching

Fix the target $D_f$ in advance, including its roots $b_i$. The auxiliary surface $D_g$ may have different roots. The construction below is given in [Adachi, Theorems 1.1 and 1.3](#adadan) and in [Q0085](../../cases/Q0085.md), Theorem 440. For maps with a prescribed image, see also the [comparison with earlier constructions](#comparing-the-images).

Let the field be algebraically closed of characteristic zero or greater than

$$
N=1+r(m-1),\qquad r=\max(2,d-1).
$$

There is an étale map $\mathbb A^2\to D_f$ of degree $N$ omitting exactly $(0,0,b_i)$ for $2\le i\le d$, and an étale surjection of degree $N^2$. The former extension is non-Galois. For the actions $\lambda\cdot(u,v)=(\lambda u,\lambda^{-m}v)$ and $\lambda\cdot(X,Y,Z)=(\lambda X,\lambda^{-m}Y,Z)$ in characteristic zero, the minimum degree for an equivariant **étale** map with finite complement is $N$. Every equivariant étale map misses at least $d-1$ points. In particular, surjectivity requires breaking this symmetry.

### Prescribed critical values

The proof uses a polynomial $B$ of degree $N$ with $r$ critical points of index $m$ and distinct prescribed critical values. Over $\mathbb C$ this follows from [Beardon, Carne and Ng, Theorem 6.2](#bcn). Assign one $m$-cycle with the other sheets fixed at each value. The sum of the defects is $N-1$. The argument of their Lemma 2.1 also suggests a direct algebraic version. Fix $a_1=0$ and integrate term by term to obtain the polynomial of degree $N$ with chosen constant term and

$$
B'(z)=A(z)^{m-1},\qquad A(z)=\prod_{i=1}^r(z-a_i).
$$

The $r-1$ differences $B(a_i)-B(0)$ for $i>1$ are homogeneous of degree $N$. They vanish together only at the origin. If there are $s$ distinct points among the $a_i$, their combined multiplicity as roots of $B-B(0)$ would otherwise be $N-1+s$. Here all integration denominators through $N$ are invertible. The homogeneous map is finite, since its coordinate ideal contains all monomials of sufficiently high degree and induction on degree gives a finite module. Hence it is onto. Set $B(0)$ equal to the first prescribed value.

Prescribe $b_2,\dots,b_d$, including $b_1$ as well if $d=2$. Choose a simple preimage $c_i$ of each $b_i$. There are $N-m>0$ simple sheets even at each prescribed value. With $g=\prod_i(z-c_i)$ use

$$
\begin{aligned}
C(z)&=\frac{f(B(z))}{A(z)^m g(z)},\\
D_g&\longrightarrow D_f,\qquad
(x,y,z)\longmapsto (xA(z),yC(z),B(z)).
\end{aligned}
$$

Call this map $\pi$. Root multiplicities make $C$ polynomial and nonzero at the $c_i$ and $a_j$. On $xA(z)\ne0$ one has

$$
\pi^\ast\omega_f=\frac{B'(z)}{A(z)^{m-1}}\omega_g=\omega_g.
$$

Both forms extend without zeros to the entire surface, so $\pi$ is étale. The field extension $k(X,B(z))\subset k(X,z)$ has degree $N$. It is non-Galois because the indices $1,m$ over the same critical value remain distinct after adjoining the independent variable $X$.

### The image of the first map

Put $M_i=\lbrace x=0,z=c_i\rbrace$ in $D_g$, with origin $e_i=(0,0,c_i)$. It suffices to check closed points since the images are constructible.

* For $X\ne0$ take a simple root of $B(z)=Z$, then set $x=X/A(z)$ and $y=g(z)/x^m$.
* Each $M_i$ maps isomorphically onto $L_i$ by scaling $y$ by $C(c_i)$.
* For $i\ge2$, let $B(a_j)=b_i$. On $L_i$ with $Y\ne0$ there is another lift, with $z=a_j$, $y=Y/C(a_j)$ and $x^m=g(a_j)/y\ne0$. Conversely, any point with $x\ne0$ and $X=0$ has $z=a_j$ for some $j$, hence $Y\ne0$.

In particular $\pi$ is onto, and only $e_i$ maps to $(0,0,b_i)$. Keeping just $M_1$ of the special lines gives the plane chart $x=u$, $z=c_1+u^m v$. Restriction of $\pi$ to this chart gives the asserted equivariant map with finite complement.

### A surjection after composition

Repeat the finite-complement construction with target $D_g$ and the same $m,d$. Its missing points are $e_i$ for $i\ge2$. Apply the automorphism of $D_g$ given by

$$
x'=x,\qquad z'=z+x^m,\qquad
y'=y+\frac{g(z+x^m)-g(z)}{x^m}.
$$

The quotient is polynomial, and translation by $-x^m$ gives the inverse. The new missing points $(0,g'(c_i),c_i)$ have $y\ne0$. Their images under $\pi$ all have other preimages with $x\ne0$. Thus the composite with $\pi$ is onto. The field degrees multiply to $N^2$.

**Unbounded degrees for a fixed target.** [Adachi, Theorem 1.1(b)](#adadan) gives degree $N^n$ for every integer $n\ge2$. The case $n=2$ above works for every squarefree polynomial of degree $d$. For $n\ge3$, apply the induction hypothesis to $D_g$ and compose its surjection of degree $N^{n-1}$ with $\pi:D_g\to D_f$. The number $N$ stays fixed because $m$ and $d$ do. Over $\mathbb C$ this answers [Miyanishi, Remark 1.11(3), p. 164](lines.md#mipseudo) for each $D_f$, even with surjectivity required.

### A lower bound under equivariance

In characteristic zero, take an equivariant étale map from the plane to $D_f$. Comparison of monomial weights with $w=u^m v$ gives

$$
\begin{aligned}
X&=u A_0(w),& Z&=B_0(w),& Y&=v C_0(w),\\
f(B_0)&=w A_0^m C_0,& B_0'&=\lambda_0 A_0^{m-1}.
\end{aligned}
$$

Here $A_0,B_0,C_0$ are polynomials. The coefficient of $du\wedge dv$ in the pullback of $\omega_f$ is $B_0'/A_0^{m-1}$. Étaleness makes this a unit on the plane, hence a constant $\lambda_0\ne0$. Dominance gives $A_0\ne0$ and $B_0$ nonconstant. The field degree is $\deg B_0$, since $k(u,v)=k(X,w)$.

At an $e$-fold root of $A_0$ the order of $f(B_0)$ is exactly $1+e(m-1)$ by the derivative identity and simplicity of the roots of $f$. The order of $w A_0^m C_0$ is at least $me$, with strict inequality at zero or at any root of $C_0$. Consequently all roots of $A_0$ are simple and nonzero and $C_0$ vanishes at none of them. Also $B_0(0)$ is a root of $f$ and $B_0'(0)\ne0$, so $C_0(0)\ne0$. Relabel so that $B_0(0)=b_1$. Points with $u=0$ map to $L_1$. Points with $u\ne0$ and $X=0$ necessarily have $Y\ne0$. The other $d-1$ origins are always missed.

Finite complement requires a root of $A_0$ over each $b_i$ for $i\ge2$, or the whole line $L_i$ would be missing. This gives $\deg A_0\ge d-1$. If $\deg A_0=1$, then $\deg B_0=m$ and the only point above its unique critical value is the critical point. The whole locus with this $Z$ and $X\ne0$ would be missed. Hence $\deg A_0\ge2$ as well, giving $\deg B_0=1+(m-1)\deg A_0\ge N$.

### Extension to positive characteristic

[Adachi, Remark 5.1](#adadan) extends both the construction and the equivariant bounds to algebraically closed fields of characteristic $p>N$. For the converse, let $\alpha$ be an $e$-fold root of $A_0$ and let $\nu$ be the order there of $B_0-B_0(\alpha)$. We still have $\nu\ge me$. If $p$ divided $\nu$, the order of $B_0'$ would be at least $\nu$, contradicting $e(m-1)<me$. Thus $\nu=1+e(m-1)$ as before. For the degree estimate, if $p$ divides $\deg B_0$ then $\deg B_0\ge p>N$. Otherwise the derivative has degree $\deg B_0-1$ and the previous argument applies.

### Why the differential matters

For $m\ge3$ take $b_1=(-1)^m$, $b_2=0$, $f(Z)=Z(Z-b_1)$ and use the same equivariant form with

$$
\begin{aligned}
A_0(w)&=w-1,\qquad B_0(w)=(w-1)^m(w+1),\\
C_0(w)&=(B_0(w)-b_1)(w+1)/w.
\end{aligned}
$$

Since $B_0(0)=b_1$, this is polynomial and satisfies the surface equation. For $X\ne0$ there is always a root $w\ne1$ of $B_0(w)=Z$, even at $Z=0$ where one takes $w=-1$. Recover $u=X/A_0(w)$ and $v=w/u^m$. On $u=0$, the value $C_0(0)=b_1(1-m)\ne0$ gives all of $L_1$. On $w=1$, the value $C_0(1)=-2b_1$ gives all of $L_2$ except its origin. These are all preimages of $X=0$. This map has degree $m+1<2m-1$, but the coefficient $(m+1)w+m-1$ in the pullback of the two-form has zeros.

## Comparing the images

Over $\mathbb C$, two earlier constructions already give finite complements for every quadratic $f$ with simple roots. An affine change of $Z$ and a scaling of $Y$ identify all such targets for fixed $m$. For more roots, it matters which configurations the construction realizes.

* **From a self-map.** For $f=Z^d-1$, [Dubouloz and Palka, Theorem D, p. 18, and (4.2)–(4.7), pp. 17–18](#dpal) give an étale endomorphism of degree $1+d(m-1)$ by taking $(k,r,a,\alpha)=(d,m,1,1)$ in their notation. [Adachi, Remark 4.3](#adadan) deduces what happens on a plane chart. The polynomial $B$ fixes the roots of $f$ and takes the $d$ simple zeros of $A$ bijectively to those roots. Since $B'$ is proportional to $A^{m-1}$, even a critical value has $1+d(m-1)-m>0$ simple preimages. The same line-by-line calculation as above leaves exactly $d-1$ origins out of the image. The degree equals $N$ for $d=2$ and exceeds $N$ for $d\ge3$.
* **From a prescribed auxiliary polynomial.** [Cassidy, THM-3576](#cassidytwo) gives degree $1+m(m-1)$ onto the complement of one point for $f=Z(Z-\beta)$ with $\beta\ne0$. The difference from $2m-1$ is $(m-1)(m-2)$. [THM-3581](#cassidymany) allows several nonzero values. The following formulas explain why the target varies.

Choose a nonconstant squarefree $S$ with $S(0)\ne0$. Solve $P+mtP'=S^{m-1}$ coefficient by coefficient. Put $B=tP^m$ and let $V$ be the set of distinct values $B(\sigma)$ at roots $\sigma$ of $S$. Assume $0\notin V$. Put $E(Z)=\prod_{\beta\in V}(Z-\beta)$. For $t=u^m v$ the map is

$$
(X,Y,Z)=\left(uP(t)S(t),\thinspace v\frac{E(B(t))}{S(t)^m},\thinspace B(t)\right),
\qquad f(Z)=ZE(Z).
$$

Indeed $B'=(PS)^{m-1}$, so $B-B(\sigma)$ has order $m$ at $\sigma$ and the quotient in $Y$ is polynomial and nonzero there. Counting each value only once in $E$ is essential for this last assertion. The degree is $1+m(m-1)\deg S$, and every prescribed nonzero value has a simple preimage away from $S=0$. Indeed at most $m\deg S$ preimages counted with multiplicity lie on $S=0$, and the remaining ones avoid $P=0$ as well. For zero use $t=0$ with $P(0)=S(0)^{m-1}\ne0$. Hence all target points with $X\ne0$ occur. On $X=0$ the locus $u=0$ covers the line over zero, while $S(t)=0$ forces $v\ne0$ and gives every nonzero ordinate on each line over $V$. Thus precisely the points $(0,0,\beta)$ with $\beta\in V$ are omitted. [Prescribing the critical values](#prescribing-the-branching) lets one start with any given $f$ and then remove the omissions.

**An exact match of questions.** In [Borisov, Gabber and Vasiu, §2, pp. 13–14 and Remark 25.5, p. 115](covers.md#bgv), the surface $\mathbb S^2_{t-1,t^\ell,K}$ has equation $x(x-1)+y^{\ell+1}z=0$. The substitution $(x,y,z)=(Z,X,-Y)$ gives $f(Z)=Z(Z-1)$ and $m=\ell+1$. For **every $\ell\ge1$** both earlier constructions answer the finite-complement question over $\mathbb C$. [Adachi, Corollary 1.2](#adadan) also gives a surjection of degree $(2m-1)^2$ over every algebraically closed field of characteristic zero. The case $\ell=0$ in characteristic zero remains outside these constructions (Question 6.1). See [maps to the quadric](#maps-to-the-quadric) for the reason and for a surjection in positive characteristic.

## Degrees without equivariance

Work in characteristic zero with $m\ge2$. [Adachi, Proposition 6.4](#adadan) rules out a Galois extension for **any** étale map $\mathbb A^2\to D_f$ with finite complement. In particular its degree is at least three. For $d=2$, [Borisov, Gabber and Vasiu, Remark 25.5](covers.md#bgv) refer to [Miyanishi, Lemma 1.9(2)](lines.md#mipseudo) for the statement about Galois maps, and include $m=1$. Here is the argument.

1. Descend the coefficients to an algebraically closed subfield of finite transcendence degree over $\mathbb Q$ and embed it into $\mathbb C$. Étaleness, the dimension of the complement and the Galois property are invariant under extension of algebraically closed fields.
2. A plane chart in $D_f$ surjects on fundamental groups, since loops can be moved off the remaining complex lines. Thus $D_f$ is simply connected. Its Euler characteristic is $d$, by the $d$ special lines and the open set $\mathbb C^\ast\times\mathbb C$. The plane has Euler characteristic one.
3. For a Galois extension the normalization of $D_f$ in the source field would be finite étale by [Miyanishi, Lemma 1.2(2) and §3](lines.md#mipseudo). At the generic point of each divisor there is an étale sheet, hence all sheets are étale there by Galois symmetry. Purity excludes further branching. Simple connectivity makes the connected cover trivial. The source would then be an affine open in $D_f$ with finite complement. All regular functions extend by normality, so affineness makes that open the whole surface, contradicting the Euler characteristics.

Degrees one and two are Galois in characteristic zero. Consequently when $N=3$, equivalently $m=2$ and $d\in\lbrace2,3\rbrace$, the finite-complement construction has least possible degree even without equivariance. For $N\ge4$ the bounds for this minimum are $3$ and $N$. For surjections they are $3$ and $N^2$ for every $N$. [Questions 6.5 and 6.6](#adadan) ask whether the respective upper bounds are sharp.

## No map to the plane for exponent one

Let $k$ be algebraically closed of characteristic zero and let $f$ have $d\ge2$ simple roots. On $D_{1,f}=\lbrace xy=f(z)\rbrace$ use the nowhere vanishing form $\omega=dx\wedge dz/x$. **No étale map $D_{1,f}\to\mathbb A^2$ exists.**

[Adachi, Proposition 6.2](#adadan) states this for every such $f$. For $d=2$ the surface is the quadric $(\mathbb P^1\times\mathbb P^1)\setminus\Delta$, and over $\mathbb C$ the literature gives two attributions. [Wright, Theorem 1.3](#wrightlines) records the statement as unpublished work of Kumar, Murthy and Nori and sketches their proof that the volume form is not exact. [Peretz, Theorem 4](#peretzkeller) proves it for polynomials in the ring $\mathbb C[V,VU,VU^2+\alpha U]$, $\alpha\ne0$, and credits the idea to Makar-Limanov. Wright's Proposition 1.1 identifies this ring with the coordinate ring of the quadric. We leave priority open.

**The argument by cohomology.** An étale map $(P,Q)$ pulls the volume form of the plane back to a form without zeros. It equals $c\omega$ with $c\ne0$ constant, because all units on $D_{1,f}$ are constant. The pullback is also $d(P\thinspace dQ)$. This contradicts [Dubouloz, Kunyavskiĭ and Regeta, Proposition 6(1) and (4)](../elliptic/leading.md#dkr), by which the units are constant and $\omega$ has nonzero de Rham class for $d\ge2$.

**The argument by weights.** Peretz's calculation can be written for every $f$ and shows where each hypothesis enters. Define $\lbrace P,Q\rbrace$ by $dP\wedge dQ=\lbrace P,Q\rbrace\omega$. Then

$$
\lbrace x,z\rbrace=x,\qquad \lbrace y,z\rbrace=-y,\qquad \lbrace x,y\rbrace=f'(z).
$$

Give $x,y,z$ the weights $1,-1,0$. Every regular function is a unique finite sum of terms $x^ip(z)$ with $i\ge0$ and $y^iq(z)$ with $i>0$. The bracket adds weights. Two functions of $z$ have bracket zero. For $i\ge1$ substitution of $y=f/x$ gives

$$
\lbrace x^ip(z),y^iq(z)\rbrace=i\thinspace\frac{d}{dz}\bigl(f^ipq\bigr).
$$

Hence for any regular $P,Q$ the part of weight zero in $\lbrace P,Q\rbrace$ is $F'(z)$ for a polynomial $F$ divisible by $f$. If $\lbrace P,Q\rbrace=c\ne0$, then $F=cz+e$ in characteristic zero. A polynomial of degree one is not divisible by $f$, since $\deg f\ge2$.

**What happens without the hypotheses.** In the first three cases the conclusion itself changes.

* For $d=1$ the surface is the plane. With $f=z$, $P=x$ and $Q=y$ one has $F=z$.
* In characteristic $p$ the equation $F'=c$ has more solutions. Take $f=z(z-1)$ and $q=(z^p-z)/f$. The map $(x,y,z)\mapsto(y,xq(z))$ is étale, since $\lbrace y,xq\rbrace=-(fq)'=1$. For $p=2$ it is $(y,x)$, the finite double cover $z^2-z=xy$ of the plane. [Borisov, Gabber and Vasiu, p. 15 and Proposition 20.2(1)](covers.md#bgv) give finite étale maps from the quadric to the plane in every positive characteristic.
* Étaleness on a single plane chart already suffices for the contradiction over $k$, because a polynomial without zeros on the chart is constant. This fails when only real points are tested. By [Peretz, Remark 1](#peretzkeller), Pinchuk's pair lies in the real form of the ring above and its Jacobian has no real zero on the chart. That Jacobian is not constant, and [Wright, Proposition 1.2](#wrightlines) shows that it vanishes on the omitted line.
* For $m\ge2$ only the proof fails. The form is [exact](#what-a-return-map-would-have-to-do), and existence is open.

### Periods and maps between these surfaces

Over $\mathbb C$ one can see the nonzero class directly. [Kutzschebauch and Leuenberger, Proposition 2.1, pp. 3–4](../elliptic/descent.md#klflow), give simple connectivity and the dimension of complex cohomology. For the integral period group use the following calculation. Put $D=D_{1,f}$ and $U=D\setminus\bigcup_i L_i$. Excision and the Thom isomorphism identify $H_2(D,U;\mathbb Z)$ with $\mathbb Z^d$, one generator per line. Since $U\simeq\mathbb C^\ast\times\mathbb C$, its second homology vanishes and all the positive meridians represent the same generator of $H_1(U;\mathbb Z)$ under projection to $x$. The exact sequence of the pair gives

$$
 H_2(D;\mathbb Z)\simeq\ker\left(\mathbb Z^d\xrightarrow{\ \sum\ }\mathbb Z\right).
$$

Let $\gamma$ be a smooth simple arc from a root $a$ to a root $b$, avoiding all other roots, and let $S_\gamma$ be the sphere over it given by $\lvert x\rvert=\lvert y\rvert$. At each end the circle collapses to the origin on a special line. The coordinate $x$ is a local real two-dimensional parameter on the sphere there, since $\lvert f(z)\rvert=\lvert x\rvert^2$ and the root is simple. Thus it meets each endpoint line transversely once. Its class is the difference of their generators up to sign. Arcs forming a tree on the roots give an integral basis. Each circle over an interior point contributes $\oint dx/x=\pm2\pi i$ with constant sign. Hence

$$
\int_{S_\gamma}\omega=\pm2\pi i\thinspace(b-a).
$$

For the surface $x^my=f(z)$ with $m\ge2$, the sphere $\lvert x\rvert^m=\lvert y\rvert$ over $\gamma$ has period zero, because $\oint x^{-m}dx=0$.

**Project argument, checked.** Let $M_f$ be the additive group generated by the differences of the roots of $f$. On $D_{1,f}$ the periods of $\omega_f$ form the group $2\pi iM_f$. If $f,g$ have simple roots and $\varphi:D_{1,g}\to D_{1,f}$ is étale, then

$$
\varphi^\ast\omega_f=\lambda\omega_g,\qquad \lambda\in\mathbb C^\ast,\qquad \lambda M_g\subseteq M_f.
$$

The first relation uses constancy of units. For the inclusion, integrate over the image of each two-cycle. If $\deg f=1$, the target is the plane and $M_f=0$, so $\deg g=1$. This proves the nonexistence once more. For an étale self-map with $d\ge2$, multiplication by $\lambda$ preserves the finitely generated group $M_f$. Thus $\lambda$ is an algebraic integer of degree at most $\mathop{\mathrm{rank}}\nolimits M_f\le d-1$. It need not be rational. For $f=z^d-1$ and $\zeta^d=1$, the automorphism $(x,y,\zeta z)$ has $\lambda=\zeta$. This gives no relation between $\lambda$ and the field degree of $\varphi$.

## Maps to the quadric

All surfaces $D_{1,f}$ with $\deg f=2$ are isomorphic to $S=(\mathbb P^1\times\mathbb P^1)\setminus\Delta$. It is unknown whether an étale map $\mathbb A^2\to S$ with finite complement exists in characteristic zero. This is the case $\ell=0$ of [Borisov, Gabber and Vasiu, Remark 25.5](covers.md#bgv) and [Adachi, Question 6.1](#adadan). The construction for $m\ge2$ does not reach it, because $B'=A^{m-1}$ becomes constant and $B$ has no critical points. The remark excludes only maps with a Galois extension of function fields, by [Miyanishi, Lemma 1.9(2)](lines.md#mipseudo).

**In characteristic $p$ a surjection exists.** [Borisov, Gabber and Vasiu, Example 23.1 and §25, pp. 104 and 113–114](covers.md#bgv), start with

$$
\mathbb A^1\longrightarrow\mathbb P^1,\qquad t\longmapsto t^{-1}-t^{p^n},\qquad n\ge1.
$$

For $t\ne0$ the derivative is $-t^{-2}$, and $0$ goes to $\infty$ without ramification. The map is onto of degree $p^n+1$. Pull back a projection $S\to\mathbb P^1$, which is a bundle of affine lines. Over $\mathbb A^1$ the bundle is trivial, so the pullback is a plane, and it maps étale onto $S$. In characteristic zero this route gives only open immersions. An étale map $\mathbb A^1\to\mathbb P^1$ of degree $e$ extends to $\mathbb P^1$ with at most one ramification point, so $2e-2\le e-1$ and $e=1$.

### Two points that never meet

**Project argument, checked.** Write $[F,G]=F_uG_v-F_vG_u$ over $\mathbb C$. A morphism $\mathbb A^2\to S$ is a pair of maps to $\mathbb P^1$ that nowhere agree. Each pulls the tautological line bundle back to a trivial bundle since $\mathop{\mathrm{Pic}}\nolimits\mathbb A^2=0$. Choose a generator of each pullback to represent the two maps by the columns of

$$
G=\begin{pmatrix}
V_1 & W_1\\
V_2 & W_2
\end{pmatrix},\qquad V_i,W_i\in\mathbb C[u,v],\qquad \det G=1.
$$

Each column has no common zero, and the determinant has no zero because the two points differ. It is therefore constant and can be scaled to one. The matrix is unique up to right multiplication by a constant diagonal matrix of determinant one. For the calculation assume the map dominant, as every étale map here must be. In particular neither $V_2$ nor $W_2$ is identically zero. With $\alpha=V_1/V_2$ and $\beta=W_1/W_2$ one has $\alpha-\beta=1/(V_2W_2)$. The invariant form $d\alpha\wedge d\beta/(\alpha-\beta)^2$ on $S$ has no zeros and pulls back to

$$
\left[\frac{V_1}{V_2},V_2W_2\right]du\wedge dv
=\bigl([V_1,W_2]-[V_2,W_1]\bigr)\thinspace du\wedge dv.
$$

For the equality use $V_1W_2=1+V_2W_1$. Thus every étale map is given by $\det G=1$ and $[V_1,W_2]-[V_2,W_1]=c$ with a constant $c\ne0$. If $V_2$ is a nonzero constant, scale it to one. Then $W_1=V_1W_2-1$, and the condition becomes $[V_1,W_2]=c$. These are exactly the plane Keller maps, followed by the chart $\alpha\ne\infty$ of $S$.

An étale map with nonconstant $V_2$ can still be injective. Take

$$
\begin{aligned}
V_1&=1+v^2+uv^3,& W_1&=v+uv^2+uV_1,\\
V_2&=v,& W_2&=1+uv.
\end{aligned}
$$

The determinant is one. The brackets are $-2v^2-2uv^3$ and $-1-2v^2-2uv^3$, so $c=1$. For $v\ne0$ the identity $\alpha=1/v+V_2W_2$ with $V_2W_2=1/(\alpha-\beta)$ recovers $v$ and then $u$. For $v=0$ one has $\alpha=\infty$ and $\beta=u$. Leaving the chart $\alpha\ne\infty$ is therefore no evidence of a collision. The description uses that $S$ is the complement of the diagonal. We have no analogue for $m\ge2$.

### Two possible sources of collisions

**Project argument, checked.** Either of the following would give a noninjective étale map $\mathbb A^2\to S$ over $\mathbb C$. We know no example of any of the three.

1. A noninvertible plane Keller map. It is noninjective, since an injective polynomial self-map of $\mathbb C^2$ is onto by [Ax, Corollary 1](../foundations/scope.md#ax), and a bijective étale one is an automorphism. Compose it with a plane chart of $S$.
2. An étale self-map $\varphi$ of $S$ that is not an automorphism.

For the second, suppose first that $\varphi$ is injective. It is then an open immersion with affine image $S\setminus C$, where $C$ is empty or a curve with $r\ge1$ components. Indeed a regular function on the image extends over any isolated missing point by normality. Since the image is affine, this would extend its identity map over that point with values in the image, which is impossible after composing with the inclusion. We have $\mathop{\mathrm{Pic}}\nolimits S\cong\mathbb Z$ and only constant units on $S$. If $r\ge2$, a nontrivial combination of the components is principal and gives a nonconstant unit on $S\setminus C$. If $r=1$, the class of $C$ is either zero, with the same result, or nonzero, and then $S\setminus C$ has finite Picard group. Thus no nonempty boundary $C$ allows $S\setminus C\cong S$. With empty boundary the immersion is an automorphism. So $\varphi$ identifies two points when it is not an automorphism. A chart $\lbrace\alpha\ne o\rbrace$ with $o\in\mathbb P^1$ different from their first coordinates contains both, and the restriction of $\varphi$ to it is the required map.

Conversely, a noninjective étale map $\mathbb A^2\to S$ gives a noninvertible Keller map if its image lies in an open plane. Otherwise we know no such implication. For self-maps, [Dubouloz and Palka, Question 1.3](#dpal) ask whether every étale self-map of $xy=z^k-1$ is proper. For $k=1$ this is JC(2). For $k=2$ the factor $\lambda$ of the preceding section is the nonzero integer by which $\varphi^\ast$ acts on $\mathop{\mathrm{Pic}}\nolimits S$, and it is $\pm1$ for an automorphism. Indeed the first projection to $\mathbb P^1$ induces an isomorphism on Picard groups by localization, since removing the diagonal kills the class $(1,1)$. It also induces an isomorphism in integral cohomology since it is a locally trivial affine-line bundle. The first Chern class therefore takes a Picard generator to an integral cohomology generator in degree two. Naturality identifies the action on this generator with the multiplier on the nonzero complex volume class. We do not know whether $\lambda=\pm1$ forces an étale self-map to be an automorphism.

## What a return map would have to do

Now let $m\ge2$. We know no $m\ge2$ and $f$ for which the existence of an étale map $D_f\to\mathbb A^2$ has been decided. By [Adachi, §1.3](#adadan), an example would refute JC(2), since its composite with an étale map $\mathbb A^2\to D_f$ of degree $N>1$ is a noninvertible Keller map.

One plane chart already suffices. Suppose $P,Q$ on $D_f$ satisfy $dP\wedge dQ=\omega_f$. The restriction to any one of the plane charts is Keller and cannot be an automorphism. Indeed, a polynomial inverse would extend $v=(Z-b_i)/X^m$ regularly over the other special lines. This contradicts its pole there.

[Dubouloz's Basel abstract](#basel) singles out the difficulty for $x^2z=y^2-1$ of getting an obstruction from differential forms alone. For $m\ge2$ the form is exact for every $f$, so the obstruction by nonexactness used for $m=1$ no longer applies. [Adachi, after Remark 6.3](#adadan), writes

$$
\omega_f=d\left(\frac{X^{1-m}dZ}{1-m}\right),\qquad
X^{1-m}dZ=\frac{mY\thinspace dX+X\thinspace dY}{f'(Z)}.
$$

The second formula follows by differentiating $X^mY=f(Z)$. It shows that the primitive is regular on $X=0$, where $f'(Z)\ne0$. For $m=1$ [no primitive exists](#no-map-to-the-plane-for-exponent-one).

Compare [Q0102](../../cases/Q0102.md), Proposition 611, for the case $U_m=\lbrace x^mz=y(y+1)\rbrace$ with $\omega=x^{-m}dx\wedge dy$. There the vector field $E=x\partial_x-mz\partial_z$ gives the same primitive through $d(\iota_E\omega)=(1-m)\omega$.

Writing it as a wedge of two exact forms is stronger. If one component were homogeneous for weights $(1,0,-m)$, take the complementary weight of the other component. On $x\ne0$ the resulting pair $x^ap(y),x^bq(y)$ would satisfy

$$
a+b=1-m,\qquad apq'-bp'q=1.
$$

Each negative weight forces the corresponding polynomial to vanish at $0$ and $-1$. If both weights are nonpositive the left hand side vanishes there. With opposite signs its leading coefficient cannot cancel, and the polynomial on the negative side has degree at least two. Thus homogeneity already fails. Exactness by itself leaves the unrestricted wedge problem open. Only pairs on $U_m$ with a homogeneous component are excluded.

A related formula on the open surface $xy=z^2-1$, $z\ne0$, gives a [nonfinite étale self-map](../polynomials/complements.md#an-example-where-parity-changes-the-image). Its image depends on the parity of an exponent. The unit $z$ obstructs a dominant map from the plane to this open set, since its pullback would be a constant. On the whole quadric $z$ has zeros and all units are constant, so this obstruction disappears and [plane charts exist](#maps-to-the-quadric).

### Which surfaces could be used

The one-chart argument does not depend on the equation. Let $X$ be an irreducible surface with an open subset $U\cong\mathbb A^2$, $U\ne X$, and let $\psi:X\to\mathbb A^2$ be étale on $U$. Then the restriction of $\psi$ to $U$ is a noninvertible Keller map. If it had an inverse $\sigma:\mathbb A^2\to U$, then $\sigma\psi$ and the identity of $X$ would agree on $U$, hence everywhere, and $U$ would be $X$. [Dubouloz's abstract](#basel) recalls that every counterexample would be of this kind. Two tests can exclude every étale map from the whole of $X$ to the plane.

* **The volume form.** The pullback of $ds\wedge dt$ is exact and has no zeros. For $m=1$ no such form exists.
* **The canonical class.** The same pullback trivializes $K_X$. By [Miyanishi, Theorem 3.6](lines.md#mipseudo), pp. 175–176, an affine pseudo-plane of type $(d,r)$ has $\mathop{\mathrm{Pic}}\nolimits X\cong\mathbb Z/d$, generated by the reduced multiple fiber $F_0$, and $K_X\sim(r-2)F_0$. No étale map to the plane exists if $d\nmid r-2$.

The surfaces $D_f$ with $m\ge2$ pass both tests, since $\omega_f$ is exact and has no zeros. Passing them does not produce a map.

**A cuspidal cubic (project argument, checked).** The return question also arises for the complement of $y^2z=x^3$ in $\mathbb P^2_\mathbb C$. The map from $y^2z-x^3=1$ that sends a triple to its projective class is a finite étale cover of degree three. Indeed, on each projective chart the scale is a cube root of a unit. Setting $(X,Y,Z)=(y,-z,-x)$ gives $X^2Y=Z^3-1$, and the cube roots of unity act by scalar multiplication. Thus the complement is the quotient $S(3,2,2)$ of [Dubouloz and Palka, (1.1), p. 2](#dpal). An étale map from this complement to the plane would compose with the cover and the [surjection from the plane](#a-surjection-after-composition) to give a plane Keller map of degree greater than one.

**A contractible surface (project argument, checked).** For another test, consider the smooth contractible surface of [tom Dieck and Petrie, Theorem A(iii), p. 148](#tdpsurface), over $\mathbb C$. In their example interchange the two exponents by sending $(x,y,z)$ to $(-y,-x,-z)$. The equation becomes

$$
\frac{(1+xz)^2-(1+yz)^3}{z}=1 ,
$$

where division is in the polynomial ring. At $z=0$ the equation is $2x-3y=1$. On $z\ne0$ the surface has coordinates $u=1+xz$, $v=1+yz$, with $z=u^2-v^3$. The form $du\wedge dv/z$ extends without zeros, since near the missing line it equals $-dx\wedge dz/(3v^2)$ and $x,z$ are local coordinates. Every unit on the chart is $cz^j$ by irreducibility of $u^2-v^3$, and only constants remain units on the whole surface. Thus an étale map $(P,Q)$ to the plane would satisfy $J_{u,v}(P,Q)=c/z$ for a nonzero constant $c$.

This excludes a pair whose two entries are homogeneous on this chart for weights $(3,2)$ on $u,v$. Indeed, write such an entry as $g(u,v)/z^a$ in lowest terms with $a\ge0$. For $a>0$, regularity on the line forces $g(1,1)=0$. By homogeneity $g(t^3,t^2)=0$, so $z$ divides $g$, a contradiction. Two polynomial entries in $u,v$ cannot have the required Jacobian. This leaves the unrestricted question open.

**A return map without the plane as source.** [Kulikov, §3](#kulikovjac), constructs a simply connected smooth affine surface with an étale map to $\mathbb C^2$ of degree three whose image has finite complement. The branch curve is a plane quartic $B$ with three cusps, and the line at infinity meets it transversely in four points. The complement of $B$ in $\mathbb C^2$ has Euler characteristic $3$, and the smooth part of $B\cap\mathbb C^2$, over which one unramified sheet remains, has $-5$. The source has $3\cdot3-5=4$ and is not the plane. Simple connectivity therefore does not force such a map to be an isomorphism. This does not decide JC(2), as no étale map from the plane to this surface is given. For its behavior at infinity see [the comparison with an immersion](../curves/neighborhoods.md#a-covering-of-the-finite-plane-with-the-wrong-infinity).

## A line at infinity can have multiplicity

In a different construction the base of a ruling is $\mathbb P^1$. [Wright, Conjecture 3.2 and Theorem 3.3](#wrightlines) ask about Keller pairs in the particular subalgebra of $\mathbb C[X,Y]$ defined by his gluing and rule them out when $\alpha_1\ne0$. The [quadric](#no-map-to-the-plane-for-exponent-one) is the smallest case, with $\alpha_1$ as the only coefficient. His remark after Theorem 4.3 is especially important. Knowing the support of an added fiber leaves its multiplicity undetermined. Using a line bundle chart requires extra information. For a sufficient geometric hypothesis see [changing the ruling](../curves/changing.md#turning-the-missing-curve-into-a-reduced-fiber).

In [Rodríguez Díaz, Theorem 3.5](#rdintegral), the additional assumption is that the integral closure $\bar A$ of $A=\mathbb C[P,Q]$ in $\mathbb C(x,y)$ is a primary $A$-submodule of $\mathbb C[x,y]$. In the proof on p. 4, the assertion that the fiber at infinity equals the given affine line *scheme-theoretically* needs a multiplicity argument. We could not verify this step from reducedness of the boundary. We therefore do not use the subsequent index restriction.

To see the two multiplicities in [Q0065](../../cases/Q0065.md), glue two plane charts with

$$
U=1/X,\qquad Y=U^3Y_1+U^2 .
$$

On the first take coordinates $x=X^2+Y$, $y=X+x^2$. The added line $U=0$ is the reduced support of the pole divisor of each coordinate. Yet $U^2x$ and $U^4y$ both restrict to $1$ there, so the fibers at infinity of the two projections have multiplicities two and four. The original $X$ gives multiplicity one. This illustrates the missing inference for a chosen projection. It supplies no étale polynomial extension with the primary-submodule hypothesis.

## Sources

### AdaDan

Ryosuke Adachi. [Étale surjections from the affine plane onto Danielewski surfaces](https://hexagonmath.org/2612.02925v2). Hexagon preprint v2, dated 20 December 2026. [PDF](https://hexagonmath.org/pdf/2612.02925v2), Theorems 1.1 and 1.3, Corollary 1.2 and Example 1.4 on pp. 2–3, §1.3, pp. 3–4, §§2–5, especially Remarks 4.3 and 5.1 on pp. 9–11, and §6, Question 6.1, Propositions 6.2 and 6.4 and Remark 6.3 on p. 11 and Questions 6.5 and 6.6 on p. 12. Version 1 has different numbers from Proposition 6.2 onward. The [disclosure](../../guides/README.md#preprint-disclosures) lists primarily AI-generated text and human understanding of some parts.

### CassidyTwo

Eliott Cassidy. [Higher-exponent Belyi Keller collision tower](https://github.com/eliottcassidy2000/math/blob/6f947c9b4213d90f9038213bafe402e4554313ea/01-canon/theorems/THM-3576-higher-exponent-belyi-keller-collision-tower.md). Public research note THM-3576, August 2026, commit `6f947c9`. §§1 and 5, (1)–(6) and (22)–(24), for the map and its image.

### CassidyMany

Eliott Cassidy. [Critical-value multiarm Keller compiler and A13 carrier](https://github.com/eliottcassidy2000/math/blob/d306c458a9e5ba75fc4397c9b0c05e719168f18f/01-canon/theorems/THM-3581-critical-value-multiarm-keller-compiler-and-A13-carrier.md). Public research note THM-3581, August 2026, commit `d306c45`. §§1, 2, 4 and 6, (1)–(9), (12), (19) and (28)–(30), for the construction, degree and image.

### MiOWR

Masayoshi Miyanishi. [Affine pseudo-planes and affine pseudo-coverings](https://ems.press/content/serial-article-files/45993#page=38). Oberwolfach Report 19/2005, pp. 1110–1112, §2, definition and Lemma 2.1, discussion before Lemma 2.6 and Theorem 2.9. Report of a talk.

### MiSub

Masayoshi Miyanishi. [Q-factorial subalgebras of a polynomial ring](https://math.ac.vn/uploads/files/0702113.pdf). Acta Mathematica Vietnamica 32 (2007), 113–122. Terminology on p. 113, Theorem 1.1 and its proof on p. 115 and Theorem 1.2 on p. 116.

### FlenZ

Hubert Flenner and Mikhail Zaidenberg. [On a result of Miyanishi-Masuda](https://arxiv.org/abs/math/0506235v1). Preprint, v1 (2005), Theorem 1.1, p. 1. The action and hypotheses belong to the classification of pseudo-planes.

### DFS

Adrien Dubouloz. [Danielewski-Fieseler surfaces](https://arxiv.org/abs/math/0401225v3). Preprint, v3 (2004), introduction and Definition 0.1, pp. 1–2.

### DPol

Adrien Dubouloz and Pierre-Marie Poloni. [On a class of Danielewski surfaces in affine 3-space](https://arxiv.org/abs/math/0602549v2). Preprint, v2 (2006), pp. 2, 8–9, especially §3.1, Example 3.1 and the proof of Theorem 3.2.

### DPal

Adrien Dubouloz and Karol Palka. [The Jacobian Conjecture fails for pseudo-planes](https://arxiv.org/abs/1701.01425v2). Preprint, v2 (2018), introduction, (1.1) and Theorems A, B and C on pp. 1–2, Question 1.3 on p. 3, Proposition 2.10 on p. 6, Example 2.12 on p. 7, Lemma 2.16 on p. 9, §3C beginning on p. 14, and (4.2)–(4.7) on pp. 17–18. See Theorem D on p. 18 and the proof on pp. 19–20, then Example 4.3 on pp. 20–21. For the quotients see §5A, (5.1)–(5.2), Lemma 5.1 and Corollary 5.2, pp. 21–22. For lifts see Example 2.11, p. 6, Proposition 5.5 and Remark 5.6, pp. 23–24. The cubic identity above can be checked independently of the ramification description in the proof.

### BCN

A. F. Beardon, T. K. Carne and T. W. Ng. [The Critical Values of a Polynomial](https://doi.org/10.1007/s00365-002-0506-1). Constructive Approximation 18 (2002), 343–354. [Text](https://hkumath.hku.hk/~ntw/publications/paper11.pdf), Lemma 2.1, pp. 344–345, and Theorem 6.2, p. 352, over the complex numbers.

### Basel

Adrien Dubouloz. [Surfaces de Danielewski et Conjecture Jacobienne](https://dubouloz.perso.math.cnrs.fr/GdTs/GdTAutos/Prog-Basel-09-11.pdf#page=2). Basel workshop abstract, November 2009, p. 2. Used for the question about differential obstructions.

### LROrders

Matthias Leuenberger and Andriy Regeta. [Automorphism Groups of Danielewski Surfaces](https://arxiv.org/abs/1710.06045v1). 2017 preprint, Proposition 6 on p. 7 and Lemmas 11–13 on pp. 12–14, especially the composition in the proof of Lemma 12.

### PeretzKeller

Ronen Peretz. [On counterexamples to Keller's problem](https://doi.org/10.1215/ijm/1255986105). Illinois Journal of Mathematics 40 (1996), 293–303. The surface on p. 296, and Remark 1 and Theorem 4 with its proof, pp. 299–301, especially (3) on p. 300.

### TDPSurface

Tammo tom Dieck and Ted Petrie. [Contractible affine surfaces of Kodaira dimension one](https://doi.org/10.4099/math1924.16.147). Japanese Journal of Mathematics, New Series 16 (1990), 147–169. [Original text](https://www.jstage.jst.go.jp/article/math1924/16/1/16_1_147/_pdf/-char/en), p. 148, equations (1.0)–(1.1) and Theorem A(iii). See also Proposition (2.4) on p. 153 and the proof of Theorem C(i) on pp. 167–168.

### KulikovJac

Vik. S. Kulikov. [Generalized and local Jacobian problems](https://doi.org/10.1070/IM1993v041n02ABEH002265). English translation, 1993. [Text](https://www.mathnet.ru/eng/im920), §1, pp. 352–354, for the correspondence with subgroups of the fundamental group and §3, pp. 355–358, for the example of degree three.

### WrightLines

David Wright. [Affine surfaces fibered by affine lines over the projective line](https://doi.org/10.1215/ijm/1256068982). Illinois Journal of Mathematics 41 (1997), 589–605. Checked passages: Proposition 1.1, pp. 590–591, Proposition 1.2 and Theorem 1.3 with the sketch of its proof, [pp. 592–593](https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-41/issue-4/Affine-surfaces-fibered-by-affine-lines-over-the-projective-line/10.1215/ijm/1256068982.pdf#page=4), [p. 600](https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-41/issue-4/Affine-surfaces-fibered-by-affine-lines-over-the-projective-line/10.1215/ijm/1256068982.pdf#page=12), Conjecture 3.2 and Theorem 3.3, [p. 603](https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-41/issue-4/Affine-surfaces-fibered-by-affine-lines-over-the-projective-line/10.1215/ijm/1256068982.pdf#page=15), Theorem 4.3, and [p. 605](https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-41/issue-4/Affine-surfaces-fibered-by-affine-lines-over-the-projective-line/10.1215/ijm/1256068982.pdf#page=17), remark following Theorem 4.3.

### RDIntegral

Lázaro O. Rodríguez Díaz. [On the integrality of étale extensions of polynomial rings](https://arxiv.org/abs/2403.02219v2). Preprint, v2 (2024), Theorem 3.5 and its proof on p. 4 and Proposition 3.6 on p. 5.
