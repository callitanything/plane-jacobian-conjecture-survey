# Étale maps between the plane and other surfaces

[Survey](../../README.md) · [Collisions and finite maps](../README.md#collisions-and-finite-maps) · [Notation](../../guides/README.md) · [Sources](#sources)

For the [surfaces defined by a polynomial with simple roots](#open-planes-and-special-lines), one can construct étale surjections **from** the plane of unbounded degree. Even if the target contains an open plane, the construction still has to avoid all the missing curves to give a map into that chart. A map **to** the plane from the whole surface leads to a [different obstruction](#what-a-return-map-would-have-to-do).

We work over $\mathbb C$ except where the characteristic is specified.

## The direction of the map

In [Miyanishi's terminology, §1, pp. 157–158](lines.md#mipseudo) an affine pseudo-covering is an étale map from an affine variety whose image misses a set of codimension at least two. On surfaces the omitted set is finite, possibly empty. A finite morphism is a much stronger requirement. By [Lemma 1.1](lines.md#mipseudo), for a quasi-finite map between smooth affine varieties of the same dimension, constant units on the source and torsion Picard group on the target suffice for the condition on the image. Indeed, some positive multiple of an omitted prime divisor would be principal. Its equation pulls back to a unit and dominance then makes the equation constant.

Two qualifications matter in applications.

* [Miyanishi, Theorem 1.1](#misub) classifies affine surfaces with **torsion divisor class group** admitting a quasi-finite morphism from the plane. The list consists of the plane, its quotients by small finite linear groups and log affine pseudo-planes. This author's use of $\mathbb Q$-factoriality imposes a condition on the global class group. Smoothness alone will not give it.
* [Theorem 2.9 of the Oberwolfach report](#miowr) concerns an étale morphism **to** the affine plane. It reports nonexistence for a source which is an affine pseudo-plane of type $\mathrm{ML}_0$ or a Platonic $\mathbb A^1$-fiber space. The short report does not include the proof. The same report also discusses maps *from* the plane. See [the comparison with the lecture notes](lines.md#a-distinction-in-the-literature) and [the count using two-forms](lines.md#what-is-counted).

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

where $a\ne0$ and the $b_i$ are distinct. For $X\ne0$ the coordinates are $X,Z$. Above zero there are $d$ disjoint lines $L_i$ given by $X=0$, $Z=b_i$. This is the elementary split case of [Dubouloz's definition](#dfs). In the charts of [Dubouloz and Poloni, §3.1](#dpol), retaining exactly one special line $L_i$ gives an open plane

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

On the chart $X\ne0$, track the smallest and largest exponents of $X$ in a Laurent expansion over $\mathbb C[Z]$. One shear fixes $X$, adds $Xa(X)$ to $Z$ and replaces $Y$ by $f(Z+Xa(X))/X$. The next interchanges the roles of $X$ and $Y$. Their Lemma 12 uses a reduced sequence of these automorphisms and $\deg f\ge3$. [Q0045](../../cases/Q0045.md) involves a quadratic, changes plane charts as well as surface coordinates and needs the order of a **product** of Jacobian factors. The recurrence has to be checked with those changes. Multiplying extreme exponents by a degree under polynomial substitution requires checking the constant term and possible ties.

## A cubic calculation

Take $m=2$, $f=z^2-1$ and call the surface $D$. [Dubouloz and Palka, Example 4.3](#dpal) give a family using Chebyshev polynomials. Their cubic member with scale one is

$$
\pi(x,y,z)=\big(x(4z^2-1),y,4z^3-3z\big).
$$

Put $A=4z^2-1$, $B=4z^3-3z$. Then $B^2-1=(z^2-1)A^2$ and $B'=3A$, so $\pi^\ast\omega_f=3\omega_f$. This proves étaleness across the zeros of $A$ as well. The field degree is three. A simple root of $B(z)=Z$ lifts any target with $X\ne0$, since each critical value also has a simple preimage. Each special line maps onto itself.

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

* **From a self-map.** For $f=Z^d-1$, [Dubouloz and Palka, Theorem D and (4.3)–(4.7)](#dpal) give an étale endomorphism of degree $1+d(m-1)$ by taking $(k,r,\alpha)=(d,m,1)$ in their notation. [Adachi, Remark 4.3](#adadan) deduces what happens on a plane chart. The polynomial $B$ fixes the roots of $f$ and takes the $d$ simple zeros of $A$ bijectively to those roots. Since $B'$ is proportional to $A^{m-1}$, even a critical value has $1+d(m-1)-m>0$ simple preimages. The same line-by-line calculation as above leaves exactly $d-1$ origins out of the image. The degree equals $N$ for $d=2$ and exceeds $N$ for $d\ge3$.
* **From a prescribed auxiliary polynomial.** [Cassidy, THM-3576](#cassidytwo) gives degree $1+m(m-1)$ onto the complement of one point for $f=Z(Z-\beta)$ with $\beta\ne0$. The difference from $2m-1$ is $(m-1)(m-2)$. [THM-3581](#cassidymany) allows several nonzero values. The following formulas explain why the target varies.

Choose a nonconstant squarefree $S$ with $S(0)\ne0$. Solve $P+mtP'=S^{m-1}$ coefficient by coefficient. Put $B=tP^m$ and let $V$ be the set of distinct values $B(\sigma)$ at roots $\sigma$ of $S$. Assume $0\notin V$. Put $E(Z)=\prod_{\beta\in V}(Z-\beta)$. For $t=u^m v$ the map is

$$
(X,Y,Z)=\left(uP(t)S(t),\thinspace v\frac{E(B(t))}{S(t)^m},\thinspace B(t)\right),
\qquad f(Z)=ZE(Z).
$$

Indeed $B'=(PS)^{m-1}$, so $B-B(\sigma)$ has order $m$ at $\sigma$ and the quotient in $Y$ is polynomial and nonzero there. Counting each value only once in $E$ is essential for this last assertion. The degree is $1+m(m-1)\deg S$, and precisely the points $(0,0,\beta)$ with $\beta\in V$ are omitted. [Prescribing the critical values](#prescribing-the-branching) lets one start with any given $f$ and then remove the omissions.

**An exact match of questions.** In [Borisov, Gabber and Vasiu, §2, pp. 13–14 and Remark 25.5, p. 115](covers.md#bgv), the surface $\mathbb S^2_{t-1,t^\ell,K}$ has equation $x(x-1)+y^{\ell+1}z=0$. The substitution $(x,y,z)=(Z,X,-Y)$ gives $f(Z)=Z(Z-1)$ and $m=\ell+1$. For **every $\ell\ge1$** both earlier constructions answer the finite-complement question over $\mathbb C$. [Adachi, Corollary 1.2](#adadan) also gives a surjection of degree $(2m-1)^2$ over every algebraically closed field of characteristic zero. The case $\ell=0$ in characteristic zero remains outside these constructions (Question 6.1).

## Degrees without equivariance

Work in characteristic zero. [Adachi, Proposition 6.2](#adadan) rules out a Galois extension for **any** étale map $\mathbb A^2\to D_f$ with finite complement. In particular its degree is at least three. Here is the argument.

1. Descend the coefficients to an algebraically closed subfield of finite transcendence degree over $\mathbb Q$ and embed it into $\mathbb C$. Étaleness, the dimension of the complement and the Galois property are invariant under extension of algebraically closed fields.
2. A plane chart in $D_f$ surjects on fundamental groups, since loops can be moved off the remaining complex lines. Thus $D_f$ is simply connected. Its Euler characteristic is $d$, by the $d$ special lines and the open set $\mathbb C^\ast\times\mathbb C$. The plane has Euler characteristic one.
3. For a Galois extension the normalization of $D_f$ in the source field would be finite étale by [Miyanishi, Lemma 1.2(2) and §3](lines.md#mipseudo). At the generic point of each divisor there is an étale sheet, hence all sheets are étale there by Galois symmetry. Purity excludes further branching. Simple connectivity makes the connected cover trivial. The source would then be an affine open in $D_f$ with finite complement. All regular functions extend by normality, so affineness makes that open the whole surface, contradicting the Euler characteristics.

Degrees one and two are Galois in characteristic zero. Consequently when $N=3$, equivalently $m=2$ and $d\in\lbrace2,3\rbrace$, the finite-complement construction has least possible degree even without equivariance. For $N\ge4$ the bounds for this minimum are $3$ and $N$. For surjections they are $3$ and $N^2$ for every $N$. [Questions 6.3 and 6.4](#adadan) ask whether the respective upper bounds are sharp.

## What a return map would have to do

Suppose $P,Q$ on $D_f$ satisfy $dP\wedge dQ=\omega_f$. The restriction to any one of the plane charts is Keller and cannot be an automorphism. Indeed, a polynomial inverse would extend $v=(Z-b_i)/X^m$ regularly over the other special lines. This contradicts its pole there. In this direction one does not even need surjectivity from the plane. A pair étale on the whole surface would also compose with the nonbirational surjection above.

[Dubouloz's Basel abstract](#basel) singles out the difficulty for $x^2z=y^2-1$ of getting such an obstruction from differential forms alone. Compare [Q0102](../../cases/Q0102.md), Proposition 611. On $U_m=\lbrace x^mz=y(y+1)\rbrace$, the form $\omega=x^{-m}dx\wedge dy$ is exact for $m\ge2$. The vector field $E=x\partial_x-mz\partial_z$ gives

$$
d(\iota_E\omega)=(1-m)\omega .
$$

Writing it as a wedge of two exact forms is stronger. If one component were homogeneous for weights $(1,0,-m)$, take the complementary weight of the other component. On $x\ne0$ the resulting pair $x^ap(y),x^bq(y)$ would satisfy

$$
a+b=1-m,\qquad apq'-bp'q=1.
$$

Each negative weight forces the corresponding polynomial to vanish at $0$ and $-1$. If both weights are nonpositive the left hand side vanishes there. With opposite signs its leading coefficient cannot cancel, and the polynomial on the negative side has degree at least two. Thus homogeneity already fails. Exactness by itself leaves the unrestricted wedge problem open.

A related formula on the open surface $xy=z^2-1$, $z\ne0$, gives a [nonfinite étale self-map](../polynomials/complements.md#an-example-where-parity-changes-the-image). Its image depends on the parity of an exponent. The unit $z$ obstructs a dominant map from the plane to this open set, since its pullback would be a constant.

## A line at infinity can have multiplicity

In a different construction the base of a ruling is $\mathbb P^1$. [Wright, Conjecture 3.2 and Theorem 3.3](#wrightlines) ask about Keller pairs in the particular subalgebra of $\mathbb C[X,Y]$ defined by his gluing and rule them out when $\alpha_1\ne0$. His remark after Theorem 4.3 is especially important. Knowing the support of an added fiber leaves its multiplicity undetermined. Using a line bundle chart requires extra information. For a sufficient geometric hypothesis see [changing the ruling](../curves/changing.md#turning-the-missing-curve-into-a-reduced-fiber).

In [Rodríguez Díaz, Theorem 3.5](#rdintegral), the additional assumption is that the integral closure $\bar A$ of $A=\mathbb C[P,Q]$ in $\mathbb C(x,y)$ is a primary $A$-submodule of $\mathbb C[x,y]$. In the proof on p. 4, the assertion that the fiber at infinity equals the given affine line *scheme-theoretically* needs a multiplicity argument. We could not verify this step from reducedness of the boundary. We therefore do not use the subsequent index restriction.

To see the two multiplicities in [Q0065](../../cases/Q0065.md), glue two plane charts with

$$
U=1/X,\qquad Y=U^3Y_1+U^2 .
$$

On the first take coordinates $x=X^2+Y$, $y=X+x^2$. The added line $U=0$ is the reduced support of the pole divisor of each coordinate. Yet $U^2x$ and $U^4y$ both restrict to $1$ there, so the fibers at infinity of the two projections have multiplicities two and four. The original $X$ gives multiplicity one. This illustrates the missing inference for a chosen projection. It supplies no étale polynomial extension with the primary-submodule hypothesis.

## Sources

### AdaDan

Ryosuke Adachi. [Étale surjections from the affine plane onto Danielewski surfaces](https://hexagonmath.org/2612.02925v1). Hexagon preprint v1, posted 16 December 2026. [PDF](https://hexagonmath.org/pdf/2612.02925v1), Theorems 1.1 and 1.3, Corollary 1.2 and Example 1.4 on p. 2, §§2–5, especially Remarks 4.3 and 5.1 on pp. 9–10, and §6, Proposition 6.2 and Questions 6.1, 6.3 and 6.4 on p. 11. The [disclosure](../../guides/README.md#preprint-disclosures) lists primarily AI-generated text and human understanding of some parts.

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

Adrien Dubouloz and Karol Palka. [The Jacobian Conjecture fails for pseudo-planes](https://arxiv.org/abs/1701.01425v2). Preprint, v2 (2018), introduction and Theorems B and C on pp. 1–2, Proposition 2.10 on p. 6, Example 2.12 on p. 7, Lemma 2.16 on p. 9, §3C beginning on p. 14, Theorem D and (4.3)–(4.7), pp. 17–19 and Example 4.3, pp. 20–21. For the quotients see §5A, (5.1)–(5.2), Lemma 5.1 and Corollary 5.2, pp. 21–22. For lifts see Example 2.11, p. 6, Proposition 5.5 and Remark 5.6, pp. 23–24. The cubic identity above can be checked independently of the ramification description in the proof.

### BCN

A. F. Beardon, T. K. Carne and T. W. Ng. [The Critical Values of a Polynomial](https://doi.org/10.1007/s00365-002-0506-1). Constructive Approximation 18 (2002), 343–354. [Text](https://hkumath.hku.hk/~ntw/publications/paper11.pdf), Lemma 2.1, pp. 344–345, and Theorem 6.2, p. 352, over the complex numbers.

### Basel

Adrien Dubouloz. [Surfaces de Danielewski et Conjecture Jacobienne](https://dubouloz.perso.math.cnrs.fr/GdTs/GdTAutos/Prog-Basel-09-11.pdf#page=2). Basel workshop abstract, November 2009, p. 2. Used for the question about differential obstructions.

### LROrders

Matthias Leuenberger and Andriy Regeta. [Automorphism Groups of Danielewski Surfaces](https://arxiv.org/abs/1710.06045v1). 2017 preprint, Proposition 6 on p. 7 and Lemmas 11–13 on pp. 12–14, especially the composition in the proof of Lemma 12.

### WrightLines

David Wright. [Affine surfaces fibered by affine lines over the projective line](https://doi.org/10.1215/ijm/1256068982). Illinois Journal of Mathematics 41 (1997). Checked passages from [p. 600](https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-41/issue-4/Affine-surfaces-fibered-by-affine-lines-over-the-projective-line/10.1215/ijm/1256068982.pdf#page=12), Conjecture 3.2 and Theorem 3.3, [p. 603](https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-41/issue-4/Affine-surfaces-fibered-by-affine-lines-over-the-projective-line/10.1215/ijm/1256068982.pdf#page=15), Theorem 4.3, and [p. 605](https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-41/issue-4/Affine-surfaces-fibered-by-affine-lines-over-the-projective-line/10.1215/ijm/1256068982.pdf#page=17), remark following Theorem 4.3.

### RDIntegral

Lázaro O. Rodríguez Díaz. [On the integrality of étale extensions of polynomial rings](https://arxiv.org/abs/2403.02219v2). Preprint, v2 (2024), Theorem 3.5 and its proof on p. 4 and Proposition 3.6 on p. 5.
