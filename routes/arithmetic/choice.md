# Choosing inverse images definably

[Survey](../../README.md) · [Arithmetic and change of characteristic](../README.md#arithmetic-and-change-of-characteristic) · [Notation](../../guides/README.md) · [Evidence](../../guides/README.md#how-to-weigh-the-evidence) · [Sources](#sources)

An automorphism of the plane has an inverse given by polynomials. A noninvertible Keller map has several inverse images over a general point. This chapter asks a weaker question over a valued field. Can one inverse image be chosen by **one formula**, built from polynomial equations and comparisons of valuations, uniformly over a large set of target points? At each input in an elementary extension, the local Galois action must fix the selected point. It may still permute all the other points.

The results neither assume nor decide the plane conjecture. They concern a given finite cover or finite group action, and the maps on which they are tested are defined on a cylinder. The [last section](#what-this-says-about-polynomial-maps-of-the-plane) lists which statements become empty if every plane Keller map is invertible.

## Setting and five terms

Let $K$ be an algebraically closed field with a nontrivial valuation $\nu$, valuation ring $\mathcal O$, maximal ideal $\mathfrak m$ and residue field $k$. Typical examples are the field of Puiseux series over $\mathbb C$ and $\mathbb C_p$. The value group may have any rank. In this chapter the target coordinates of a map are $U,V$, and $u,v$ denote coordinates on an auxiliary curve.

By [Marker, Theorem 4.4, p. 37](#markervf), the theory of such fields eliminates quantifiers in the language of rings with the relation $\nu(x)\le\nu(y)$. Every term below therefore has a reading without logic.

| Term | Geometric reading |
| --- | --- |
| Definable set | A finite Boolean combination of sets $\lbrace x:\nu(f(x))\le\nu(g(x))\rbrace$ with polynomials $f,g$ over $K$. This includes Zariski constructible sets. |
| Definable choice on $D$ | A rule selecting points of a finite set at each $x\in D$ whose graph is a definable set. Finitely many constants from $K$ are allowed. |
| Type of a tuple $z$ over $K$ | The Zariski locus $V$ of $z$ over $K$ together with the valuation induced on the function field $K(V)$. Two tuples have the same type when they have the same locus and induce the same valuation on its function field. |
| Generic point of the closed ball $\nu(x-c)\ge\nu(a)$ | A point $x$ such that the residue of $(x-c)/a$ is transcendental over $k$. Its type is the Gauss valuation on $K(x)$ with centre $c$ and radius $\nu(a)$. |
| Saturated extension $\mathbb U$ | A large algebraically closed valued field containing $K$ in which every such locus and valuation is realized by a point. |

Tuples of the same type are indistinguishable by formulas over $K$. Thus a definable rule at an input $x$ must select a union of whole types over $K,x$ in its finite fibre. For one point this requires a singleton orbit. For instance, $(Y-2)(Y^2-x)=0$ has the constant section $2$ even when the other two roots are indistinguishable. Over a field $L$ with henselization $L^h$, the valuation on $L^h$ extends uniquely to every algebraic extension ([Marker, Theorem 5.6, p. 50, and Lemma 5.21, p. 54](#markervf)). Thus points conjugate over the henselization of $K(x)$ have the same type over $K,x$.

## The square root of x

Choose a square root of $x$ (direct consequence, residue characteristic not two).

* On the residue class $x\in1+\mathfrak m$ the root with residue $1$ is unique by Hensel's lemma. It is a definable choice.
* On the whole unit sphere $\nu(x)=0$ no choice exists. At a generic point $x$ of the closed unit ball the residue field of $K(x)$ is $k(\bar x)$, and the residue extension $k(\sqrt{\bar x})/k(\bar x)$ already has degree two, so $\sqrt x$ is not in the henselization of $K(x)$. The two roots are conjugate over it and have the same type.
* On finitely many residue classes of units a choice exists. For each class choose a square root of a representative as a parameter. For any input in the class, lift the root with that same residue.

Geometrically, the decomposition group of the Gauss valuation in $K(\sqrt x)/K(x)$ is the whole Galois group.

## Roots of a rational function

**Theorem (project argument, checked).** Let $K$ have equicharacteristic zero. Take $f=c\prod_{a\in S}(X-a)^{m_a}$ with $c\in K^\times$, nonempty finite support $S$ of distinct zeros and poles and nonzero integer exponents $m_a$, an integer $q\ge2$ and $1\le\ell\le q$. For $x\notin S$ let $\gamma_x$ be the largest value $\nu(x-a)$, let $B_x=\lbrace y:\nu(y-x)>\gamma_x\rbrace$, and let $S_x$ be the nearest points of $S$. Group $S_x$ into parts $J$ that are closer to each other than $\gamma_x$, and put

$$
M_J=\sum_{a\in J}m_a,\qquad d_x=\frac{q}{\gcd\big(q,(M_J)_J\big)} .
$$

For a definable set $D$ off $S$, one can choose $\ell$ of the $q$ roots of $Y^q=f(x)$ definably on $D$ if and only if the points of $D$ with $d_x\nmid\ell$ lie in finitely many balls $B_x$. When finite, the number of these distinct balls is bounded by a constant depending only on the formula defining $D$, uniformly over all fields, parameters, $f$, $q$ and $\ell$. For a nonzero constant $f$ use $B_x=K$, $d_x=1$.

*Necessity.* Assume $S\ne\varnothing$. The balls $B_x$ partition the complement of $S$, since all distances to $S$ stay constant in a ball. After quantifier elimination discard balls containing any root of a nonzero polynomial in the domain tests. There are at most the sum of their degrees. For $x\in D$ in any remaining ball move to $x'=x+\lambda T$, where $\nu(\lambda)=\gamma_x$ and $\bar T=\xi$ is transcendental. The values of all test polynomials stay fixed. Indeed each root has distance value at most $\gamma_x$ from $x$, and transcendence rules out cancellation in the equality case. The same applies to every $a\in S$. The product $p$ of the chosen roots at $x'$ is fixed by all valued automorphisms over $K(T)$. In characteristic zero it therefore belongs to the henselization, whose residue field is $k(\xi)$. With $h\in K$ such that $h^q=f(x)^\ell$,

$$
\overline{p/h}^{\thinspace q}=\prod_{a\in S_x}\Big(1+\overline{\lambda/(x-a)}\thinspace\xi\Big)^{\ell m_a}\quad\text{in }k(\xi).
$$

The linear factors coincide exactly within each part, so $q\mid\ell M_J$ for all $J$. This is $d_x\mid\ell$.

*Sufficiency.* On each of the finitely many patterns of nearest points and parts with $d_x\mid\ell$, choose one $a_0\in S_x$ and a representative $a_J\in J$ for every part. Then $f(x)$ differs by a factor in $1+\mathfrak m$ from

$$
c\prod_{a\notin S_x,\ a\in S}(a_0-a)^{m_a}\prod_J(x-a_J)^{M_J}.
$$

Put $g=q/d_x$. Take a $g$-th root of the constant factor as a parameter, divide the exponents $M_J$ by $g$, and lift the unit correction uniquely in $1+\mathfrak m$. This gives a definable $g$-th root $b(x)$ of $f(x)$. Use the equations $Y^{d_x}=\zeta b(x)$ for $\ell/d_x$ distinct $g$-th roots of unity $\zeta$. On each exceptional ball choose $\ell$ roots at its centre $x_0$ and multiply by the unique $q$-th root of $f(x)/f(x_0)$ in $1+\mathfrak m$.

*Limits.* Constants for the choice need not be uniform. For $D=K$, $f=2$, $q=2$ and $\ell=1$, a parameter-free rule at zero would distinguish two conjugates over the trivially valued rationals. [Hrushovski and Kazhdan, Lemma 3.7, p. 23](#hkint), give a related finiteness statement for a definable family of disjoint balls. A definable set cuts all but finitely many of them trivially.

## The first obstruction at infinity

Fix coprime $n>m\ge2$, put $S=n+m$ and let $C$ be the curve $v^n-u^m=1$. Consider target points

$$
(U,V)=(t^{-n}u,\ t^{-m}v),\qquad (u,v)\in C,
$$

which tend to infinity along the weighted direction $(n,m)$ as $t\to0$. Let $F=(P,Q)$ be a regular map on an open set of the complex plane with constant Jacobian $c\ne0$ and generic degree $r$. Two hypotheses are used.

1. Near $C\times\lbrace0\rbrace$ in $C\times\mathbb A^1_t$, the equation $F(X,Y)=(U,V)$ defines a finite étale cover of degree $r$ over $t\ne0$.
2. As the direction tends to a point of $C$ and $t\to0$, $\lvert Y\rvert\to\infty$ on all sheets.

**Theorem (project argument, checked).** After $t=s^{r!}$ the normalization in the pulled-back cover is étale across $s=0$, by [Abhyankar's lemma](../curves/specialization.md#abhydiv). Its special fibre is a disjoint union of connected étale covers $D_j\to C$ of degrees $d_j$. On each $D_j$ the leading coefficient $\beta_j$ of $Y$ in $s$ is a **nonconstant** unit, no positive power of $\beta_j$ lies in $\mathbb C(C)$, and $d_j>1$.

*Decisive step.* Each local tame index is at most $r$ and divides $r!$, so the local Kummer covers split after base change and étale localization. Removing the generic pole of $Y$ along $D_j$ gives a regular function near that component. A zero on it would lie on a horizontal zero branch, contradicting hypothesis 2. Thus the leading coefficient is a unit. The form $\omega=mv\thinspace du-nu\thinspace dv$ has no zeros on $C$ and has order $mn-m-n-1\ge0$ at its one point at infinity, by the equation of $C$ and the pole orders $n,m$ of $u,v$. The chain rule gives

$$
c\thinspace dX\wedge dY=r!\thinspace s^{-r!S-1}\thinspace ds\wedge\omega .
$$

Let $p$ be the pole order of $Y$ along $D_j$. Adjoin a $p$-th root of the unit leading coefficient and reparametrize so that $Y=z^{-p}$ and $s=\alpha z+\cdots$ with $\alpha^p=\beta_j$, and expand $X=\sum_ix_iz^i$. Comparing the coefficients of $z^{-r!S-1}dz$ gives $cp\thinspace dx_{p-r!S}=r!\thinspace\alpha^{-r!S}\omega$, where $d$ differentiates along the curve. If $\beta_j$ were constant, after taking the smooth projective completion, $x_{p-r!S}$ would be a rational function on a smooth projective curve with a regular nonzero differential, which is impossible in characteristic zero. If a positive power descended to $C$, it would be a unit there by surjectivity and finiteness, hence constant because $C$ has only one point at infinity. This also excludes $d_j=1$.

**Theorem (project argument, checked).** Let $K\supset\mathbb C$ with $\mathbb C$ trivially valued, and fix $t\in\mathfrak m\setminus\lbrace0\rbrace$. Name one $r!$-th root of $t$ as a parameter and interpret the residue field as $\mathcal O/\mathfrak m$. Over $a\in C(\mathcal O)$ the inverse images correspond definably to the points of $\coprod_j D_j$ over $\bar a\in C(k)$. Every definable subset of the inverse relation is, outside finitely many residue classes of $C(\mathcal O)$, the union of a **fixed** set of components. A definable partial choice of one inverse is defined on only finitely many residue classes, with a bound uniform in the parameters and in $t$ for a fixed formula.

*Decisive step.* Finiteness extends the lifts over $\mathcal O$, and étaleness over this strictly henselian ring identifies them with their reductions. In an extension all $a$ with reduction generic over $k$ on $C$ have one type, with residue field $k(\bar a)$ for $K(a)$. Each connected component remains irreducible over $k$. Its residue extension at the generic point has degree $d_j$, so the $d_j$ lifts are conjugate over the henselization of $K(a)$. They have the same type and $d_j>1$. The component pattern is therefore fixed at generic reduction. Infinitely many exceptional classes would, by compactness, give an exception at a generic reduction. The same argument for a partial choice with unbounded numbers of classes, now allowing all parameters and $t$ to vary, gives a choice at a generic reduction in some model, a contradiction.

**The plane test (project argument, checked).** After automorphisms of source and target, a noninvertible complex plane Keller map satisfies hypotheses 1 and 2 for some coprime $n>m\ge2$. Thus any definable partial inverse over $C(\mathcal O)$ meets only finitely many residue classes in its domain. An automorphism has a section over all of $C(\mathcal O)$.

To choose the degrees, whenever one degree divides the other, subtract a scalar multiple of a power of the smaller component from the larger (either one in a tie). This lowers the degree sum. Indeed the leading homogeneous forms have zero Jacobian, so their powers of the same degree are proportional by Euler's identity. A component of degree one makes the pair triangular after an affine change. Thus both degrees must stay above one. After ordering the remaining degrees, write them as $kn,km$ with $n,m$ coprime. Choose a general $X$-axis and rescale the outputs so that $P,Q$ are monic in $X$ of degrees $kn,km$.

For hypothesis 1 use [Chau, Theorem 1, equation (2), pp. 203–204](../curves/boundary.md#chau04), with the [source variables exchanged](../curves/boundary.md#leading-terms-and-one-point-at-infinity). Each component of the nonproper set has a polynomial parametrization with leading terms $\xi^{hn},\xi^{hm}$ for some $h>0$. Along such a component, if $t\to0$ and $(t^nU,t^mV)$ tends to a point of $C$, then $\xi$ must escape to infinity and $t\xi^h$ stays bounded. Any limit $w$ of the latter gives $(u,v)=(w^n,w^m)$, impossible on $C$. Thus the closure of the bad locus misses $C\times\lbrace0\rbrace$ (over $\mathbb C$ the two closures of a constructible set, Euclidean and Zariski, agree). Off the nonproper set the map is finite étale of degree $r$.

For hypothesis 2, if $Y$ stays bounded along a sequence, then $X$ must escape to infinity. Monicity gives $P/X^{kn}\to1$ and $Q/X^{km}\to1$, so replacing $t\xi^h$ by $tX^k$ gives the same contradiction.

**A map on a cylinder (project argument, checked).** Let $A,B$ be monic of degrees $n,m$ with $mA'B-nAB'=c\ne0$. Apply [Zannier, Theorem 1, pp. 113–114](../foundations/existence.md#dz), to monic $A^m,B^n$ with the two lists of multiplicities $m$ repeated $n$ times and $n$ repeated $m$ times. The resulting degree bound $nm-n-m+1$ on $B^n-A^m$ makes $mA'B-nAB'$ constant by differentiation. Such pairs therefore exist, and the map below is of the form in [Pinchuk, Theorem 4.1](../elliptic/deficit.md#pinquasi). The Pinchuk comparison was not checked against the original. With $w=X/Y^{S-1}$ put $F=(Y^nA(w),Y^mB(w))$ on $Y\ne0$. It has Jacobian $c$ and satisfies both hypotheses with $r=nm$ and **one** component $D_1$, connected because $H=B^n-A^m$ has simple roots by $H'A-mHA'=-cB^{n-1}$. Indeed with $h=tY$ the source over $C$ has equation $h^{nm}H(w)=1$. A simple zero of $H$ gives irreducibility by Eisenstein for $1/h$, and $u^mB(w)^n-v^nA(w)^m=0$ has leading coefficient $-1$ and degree $nm$. The equations for $h^n,h^m$ make $h$ integral locally since $A,B$ are coprime. The identity for $H$ makes $h^{-1}$ integral too. Each generic root gives a unique $h$ by coprimality of $n,m$. The determinant gives étaleness and $Y=h/t$ tends to infinity locally. A definable subset of the inverse relation therefore has generic size $0$ or $nm$.

For $n=3$, $m=2$ one can take $A=w^3+3w$, $B=w^2+2$, $c=12$ and $H=3w^2+8$ (direct calculation). The map is

$$
F(X,Y)=\left(\frac{X^3}{Y^9}+\frac{3X}{Y},\ \frac{X^2}{Y^6}+2Y^2\right),
$$

with Jacobian $12$. The term $X^3Y^{-9}$ shows that it is not polynomial.

## Two merging branches, worked by hand

A finer question fixes two inverse images that merge at infinity.

**Theorem (project argument, checked).** Keep $K\supset\mathbb C$ and $t$ as above. Let $m\ge2$, $n=m+1$, $L=nm$ and $nI(Z)=Z^n+\sum_{j=1}^n b_jZ^{n-j}$ with $b_j\in\mathbb C$. On $Y\ne0$ put

$$
Z=X/Y,\qquad Q=I'(Z)+Y,\qquad P=\frac nm\big(ZQ-I(Z)\big).
$$

Take $(U,V)=(t^{-n}u,t^{-m}v)$ with $(u,v)\in C(K)\setminus\mathcal O^2$. These directions are parametrized by $z=v/u\in\mathfrak m\setminus\lbrace0\rbrace$. Indeed $A=uz^n=vz^m$ is the unique root of $A^m(A-1)=z^L$ with residue one. Writing $\tau=tz$, $w=\tau Z$, the inverse equation is

$$
R(w)=w^n-nAw+mA+\sum_{j=1}^n b_j\tau^jw^{n-j}=0.
$$

Reconstruct $Y=V-I'(w/\tau)$ and $X=Yw/\tau$. Since $R'(w)=-n\tau^mY$, exactly the simple roots give inverse images on the cylinder. The reduction has $n-2$ simple roots and a double root at $1$. The simple roots always give inverse images named by their residues.

Suppose some $b_j\ne0$, let $r$ be the least such $j$, and put $M=L-r$, $\rho=r\nu(t)/M$. At exactly $M$ points $z_i$ of value $\rho$ the two remaining roots coincide in the extended $(Z,Y)$ coordinates, at $Y=0$. Only the $n-2$ simple inverses remain there. Off these points the two additional inverse images are definably identified with the roots of

$$
B^2=z^r\prod_{i=1}^M(z-z_i).
$$

*Why these are the exceptional points.* Put $\Delta=\mathrm{disc}_w R$. At $\tau=0$ it is a nonzero constant times $A^m(A-1)=z^L$, by taking the product over the critical points $w^m=A$. At $A=1$ the first perturbation $b_r\tau^r$ at the double root has nonzero coefficient in the discriminant. Indeed the critical point near one moves by a multiple of $\tau^r$, and its motion affects the critical value only at higher order. The other critical values are units. Thus for a polynomial $U_0$ and $cU_0(0,1)\ne0$,

$$
\Delta=z^r\bigl(cz^M+t^r U_0(tz,A)\bigr).
$$

Scale $z=\lambda\xi$ with $\lambda^M=t^r$. At value $\rho$ the parenthesis divided by $t^r$ reduces to $c\bar\xi^M+U_0(0,1)$. Its $M$ simple roots lift uniquely together with $A$, by Hensel's lemma. Dividing the parenthesis by $c\prod_i(z-z_i)$ gives a unit of residue one off the zeros. For unequal valuations this follows by the dominant term, and at equal valuation by reduction away from the residual roots. Near a lifted root use the difference quotient in $\xi$. The quotient for $A$ has positive value by its defining equation, so the quotient for the scaled parenthesis reduces to the derivative of the displayed residual polynomial. This gives the same unit even arbitrarily near a zero. The simple roots of $R$ away from residue one are individually definable, so the remaining quadratic is definable. Its discriminant differs from $\Delta$ by a definable square off the exceptional points. Taking a fixed square root of $c$ and the unique square root of the unit in $1+\mathfrak m$ gives the stated model.

By the theorem on roots, the pair has a definable choice on every sphere $0\lt\nu(z)\lt\rho$, and on each sphere above $\rho$ when $r$ is even. The sphere at $\rho$ with the exceptional points removed has none. When $r$ is odd neither has any sphere above $\rho$. Indeed the totals for the nearest clusters on a generic residue class of each sphere are $L$ below $\rho$, the separate multiplicities $r,1,\ldots,1$ at $\rho$, and $r$ above $\rho$. If all $b_j$ vanish, the discriminant is a constant times $z^L$ with $L$ even and there is a choice throughout the punctured disc.

A choice from the whole fibre always exists, by any one of the $n-2$ simple residue roots. The map moves the point of the curve $\big(\tfrac nm(ZI'-I),\ I'\big)$ by $Y$ along its tangent direction $(\tfrac nmZ,1)$, as in the tangent sweep of [Gao, §3](../finite-maps/trace.md#gaotrace).

**Example (direct consequence).** Take $m=2$, $n=3$ and $3I=Z^3+bZ$ with $b\in\mathbb C^\times$, so $r=2$, $M=4$ and $\rho=\nu(t)/2$. The map is

$$
P=\frac{X^3}{Y^3}+\frac32X,\qquad Q=\frac{X^2}{Y^2}+Y+\frac b3,
$$

with Jacobian $3/2$. Put $A=uz^3=vz^2$. It is the unit with $A^2(A-1)=z^6$ and $\bar A=1$. With $w=tzX/Y$ the equations $P=U$, $Q=V$ become

$$
w^3-(3A-bt^2z^2)\thinspace w+2A=0,
$$

whose reduction is $(w-1)^2(w+2)$. The root near $-2$ is named by its residue. Off the exceptional parameters the roots $w_1,w_2$ near $1$ form the pair, and $w_1-w_2$ is determined by a square root of the discriminant, since $w_1+w_2$ and $(w_1-w_3)(w_2-w_3)$ are definable. The discriminant is

$$
\begin{gathered}
108\thinspace z^2g(z),\\
g(z)=z^4-bt^2A^2+\tfrac{b^2}{3}t^4z^2A-\tfrac{b^3}{27}t^6z^4 .
\end{gathered}
$$

Thus, where $g\ne0$, choosing one of the pair amounts to choosing a square root of $g$.

* If $\nu(z)<\rho$, then $g/z^4\in1+\mathfrak m$, and $z^2$ times the root in $1+\mathfrak m$ is a choice.
* If $\nu(z)>\rho$, then $g/(-bt^2)\in1+\mathfrak m$, and $t\sqrt{-b}$ times the root in $1+\mathfrak m$ is a choice. No root of $t$ is needed.
* If $\nu(z)=\rho$, write $z=\lambda\xi$ with $\lambda^4=bt^2$. Then $g/\lambda^4$ has residue $\bar\xi^4-1$. At a generic point of this sphere this is not a square in $k(\bar\xi)$, and the two roots have the same type. The sphere meets infinitely many of the balls $B_x$ of the theorem on roots with $d_x=2$, one for each residue $\bar\xi$ with $\bar\xi^4\ne1$, so it has no choice.

## Finite groups acting on fibres

Fix a finite group $W$ acting definably on the right on a definable $X\subseteq K^m$. A definable action need not be algebraic. For example a permutation exchanging two field constants and fixing every other element fixes a generic point of the line. To interpret the action geometrically, embed $z$ as the tuple $(zw)_{w\in W}$ of all its translates, including $z$ itself. The group acts on these tuples by coordinate permutations. This definable embedding preserves point stabilizers and types in both directions. The added coordinates are algebraic over $K(z)$, since a unary definable singleton lies among the zeros of the nonzero polynomials in its quantifier-free tests. Thus field and residue transcendence degrees and rational rank are unchanged. In the next three definitions $V$ is the Zariski locus of the **embedded** $z$ over $K$.

* $P(z)$ is the **point stabilizer**. Its elements fix $z$ and hence fix $V$ pointwise.
* $J(z)$ is the **type stabilizer**. Its elements send $z$ to a tuple of the same type. They map $V$ to itself and preserve the valuation on $K(V)$.
* $d(z)=\dim V$, $s(z)$ the transcendence degree of the residue field extension and $t(z)$ the increase of the rational rank of the value group. Abhyankar's inequality gives $s+t\le d$. The triple $(r,s,r-s)$ means equality, an Abhyankar valuation.

Among elements of $W$ preserving $V$, the action on $V$ has kernel $P(z)$. In the resulting group of automorphisms, $J(z)/P(z)$ is the decomposition group of the valuation on $K(V)$ by quantifier elimination. For a family of finite sets over $x$, the **image** at $x$ is the group of permutations of the fibre induced by automorphisms of $\mathbb U$ over $K$ and $x$. Equivalently it is the permutation image of the absolute Galois group of the henselization of $K(x)$. A choice on a domain containing this input requires a fixed point. A **frame** orders the fibre, or for a free transitive group action chooses one element as origin. The image is then a labelled subgroup, up to conjugation when one changes the frame.

**Retraction ([Hrushovski and Loeser, Theorem 11.1.1, pp. 154–155](#hlbook)).** For $X$ definable in a quasi-projective variety, the space $\widehat X$ of stably dominated types retracts by deformation onto some $\Upsilon$ homeomorphic to a definable subset of a power of the value group with $\infty$. By clause 2, if a finite algebraic group acts on the variety and preserves $X$, the retraction can be chosen equivariant. With a purity condition $\Upsilon$ is a **skeleton** ([Definition 11.1.2, p. 155](#hlbook)).

**Uniformity for containment (project argument, checked).** For each characteristic pair, existence of a complete type fixed by a specified subgroup is first-order in the family parameters. Here is the extra argument needed beyond retraction of a single set.

* Apply the endpoint map to a simple point in the extension realizing the invariant type. This gives an endpoint whose ordered tuple of value-group coordinates is fixed. Indeed two distinct labels in its finite orbit have different positions in the lexicographic order on that orbit. The position is definable over the base after enumerating the finite coordinate set there. By elementarity a fixed label exists over the base, giving a fixed type on the image. Clauses 5 and 6 make the image types strongly stably dominated.
* In a sufficiently saturated model this last existence test is a small union of definable conditions, using the parametrizations in [Hrushovski and Loeser, Proposition 8.2.11, pp. 112–113](#hlbook). On each piece membership is definable by the type coordinates, and equality with a translate by Lemma 8.2.9, p. 111.
* On the other hand, existence of an invariant type is an intersection of definable conditions. For each finite list of formulas, every assignment of their parameters must allow one tuple agreeing with all its translates on the list. Compactness gives a type from these finite tests. In the space of parameter types the condition is therefore both closed and open, hence given by a single formula. Any auxiliary parameters in the union can be dropped by projecting both complementary closed sets, since the intersection description already uses none.

## Which stabilizers occur

**Theorem (project argument, checked).** Let $W$ act definably on $X\subseteq K^m$ and let $D\subseteq X$ be definable. For every labelled triple of subgroups and dimension $(P,J,d)$ one can compute a quantifier-free condition on the parameters under which some $z\in D(\mathbb U)$ has $P(z)=P$, $J(z)=J$ and $d(z)=d$. Always $P(z)\trianglelefteq J(z)$. This holds in every characteristic pair and every rank of the value group, uniformly in a definable family.

*Decisive step.* Fix $P$. On the points with point stabilizer $P$, the group $A=N_W(P)/P$ acts freely. Record which translates stay in $D$,

$$
M(z)=\lbrace a\in A:za\in D\rbrace,\qquad M(za)=a^{-1}M(z).
$$

Use a pattern $M$ containing the identity. Its stabilizer $A_M$ under left translation acts freely and transitively on $zA_M$ by the right action. The whole orbit stays inside $D$. Encode it by the coefficients of the product of the monic linear forms $T-\sum u_iZ_i$ for its distinct elements $u$. Unique factorization recovers the set. Over this code the image in the frame $z$ is $J(z)/P$, since any type-preserving translate has the same pattern. The code and $z$ are interalgebraic, so dimensions agree.

The reduction now needs two further project arguments. We outline them because the retraction alone only tests containment. The proofs use compactness, quantifier elimination and the valuation theory of a single closed ball.

*Limits.* The tuple may vary with a test. The algorithm gives no complexity bound or test for equality of the types of two prescribed tuples.

**Intermediate subgroups (project argument, checked).** If $(P,J,d)$ occurs with $d\ge1$, then for $1\le s\le r\le d$ some $z'\in D(\mathbb U)$ has $P(z')=P$, $J(z')=G$ and invariants $(r,s,r-s)$ for $G=J$ and $G=P$. If $d\ge2$, this holds for **every** $G$ with $P\le G\le J$. For $G=P$ one may also take $s=0$.

### Preserving the permutation image

Here is the dimension-one step used in both results. Work with a tuple consisting of an input and a frame. First fix its point stabilizer and exclude each unwanted translate from the type stabilizer by one separating formula. Intersect the translates of these conditions and of the prescribed domain under the desired stabilizer. Retraction on this invariant subset gives the same stabilizers, now with equal field and residue transcendence degrees and unchanged value group, by [Hrushovski and Loeser, Proposition 8.1.2, p. 105](#hlbook). For a nontrivial permutation image the common degree must be positive.

Let $x$ encode the whole orbit, $E=K(x)$, $L=E^{\mathrm{alg}}$. Choose a tuple $U_1$ of units in $E$ lifting a residue transcendence basis. Then $L=K(U_1)^{\mathrm{alg}}$. Take a vector $a$ and scalars $T_1,T_2$ of units with independent residues over $k_L$. Put

$$
\begin{aligned}
 b&=U_1-aT_1,\qquad U_2=aT_2+b,\qquad C=K(a,b)^{\mathrm{alg}},\\
 M_i&=K(U_i)^{\mathrm{alg}}(a,T_i).
\end{aligned}
$$

The positions $T_1,T_2$ have the same type over $C$ by independence on reduction. Thus elements of $C$ definable over $M_1$ are definable over $M_2$ too. Every valued automorphism of $L$ over $E$ extends while fixing $K(U_2,T_1,T_2)^{\mathrm{alg}}$ pointwise. Indeed the residues of $(U_2,T_1,T_2)$ are independent over $k_L$, by solving for $a$ from the two positions. Every finite test on the tuple over $L$ can be realized in $K$ by avoiding finitely many residual zeros. For an auxiliary tuple algebraic over these entries and $K$, retain polynomial equations with nonzero leading coefficients for its coordinates and first quantify out the auxiliary tuple. Apply quantifier elimination to this test and specialize the independent tuple as before. The retained equations force the witnesses into the algebraically closed field $K$. This finite satisfiability permits the extension by homogeneity.

The extension fixes $a,b$ and $M_2$, hence fixes all elements of $C$ definable over $M_1$. For each finite tuple from $C$, its finite orbit over $M_1$ has a code in this intersection by the product construction above. Its image is therefore in that orbit. By homogeneity we can correct the extension by an automorphism over $M_1$ to fix all of $C$, retaining its action on $L$. Thus adjoining $C$ preserves the finite permutation image. Over $C$ the field $C(x)$ is finite over $C(T_1)$ and both transcendence degrees are one.

Choose one transcendental coordinate and polynomial equations over $C$ making all others algebraic over it. Require the corresponding equations and nonzero coefficient tests on each desired translate. These are conditions on a definable invariant set, so the first-order containment test descends the existence of suitable coefficients from $C$ to $K$. The original separating formulas still exclude all unwanted translates. Retract again on this subset. The equations bound the field dimension by one and the nontrivial image excludes dimension zero.

### Changing the subgroup and the dimensions

On an open domain of continuity, sufficiently close inputs admit a unique matching of their frames in disjoint small balls around the old frames. At the dimension-one input the separation and closeness thresholds may be chosen in the original value group by elementarity of the algebraic closure of its field. Retain a transcendental coordinate $u$. Every other coordinate is algebraic over $K(u)$.

To restrict a nontrivial image $H$ to a proper subgroup $H'$ in ambient dimension at least two, encode the subset $pH'$ of the frame orbit, with $p$ the chosen frame. One scalar separates the finitely many conjugate codes by a general linear projection over $K$. Its stabilizer among automorphisms fixing the input is precisely the inverse image of $H'$. Add a sufficiently small nonzero multiple of this scalar to the second coordinate. The old coordinate is recoverable as the unique closest root of its polynomial over $K(u)$, so the new input recovers the scalar as well. Matching frames gives exactly $H'$.

To reach $(r,s,r-s)$ perturb $r-1$ coordinates other than $u$ by small multiples of $s-1$ units of independent residues and $r-s$ elements of rationally independent new values, independent over the algebraic closure of the old input field. Again the old coordinates are recoverable. Every old automorphism extends fixing these new elements by the minimum rule for polynomial values. The resulting field has the indicated invariants because adjoining the recovered algebraic coordinates is a finite extension. For trivial image one may start at a ground-field point and perturb $r$ coordinates, including the case $s=0$.

For an arbitrary domain remove its open part of continuity. Quantifier elimination puts the remainder on finitely many hypersurfaces. Indeed at an algebraically independent input the domain tests are locally constant, and after a common Frobenius power if necessary, the finite outputs continue by lifting simple roots. For a tuple, choose a primitive element of the finite separable extension generated by the powered coordinates. Express them in that element and clear the denominators, which stay nonzero locally. Polynomial equalities in the graph tests then persist by divisibility by its minimal polynomial. For a common Frobenius power, raise the tests to that power too and recover the original coordinates by the continuous inverse Frobenius. A general projection is finite on each hypersurface, with a degree bound. Order the finite preimages over the projection and a frame over each of them. In the resulting permutation group on blocks, the stabilizer of a block induces exactly the old image on that block. The dimensions are unchanged under finite projection. Induction on ambient dimension applies, since a point of dimension at least two still has that dimension after projection. To retain a smaller group on a chosen block, take the inverse image of that group in the block stabilizer.

### Computing the test

At a dimension-one input with unchanged values and residue dimension one, a transcendental coordinate is a closed-ball generic. Otherwise if $\nu(u-c)$ had no maximum over $c\in K$, one could approximate $u$ more closely than every zero and pole of any given rational function, forcing trivial residue extension. At a maximum the scaled residue must be transcendental. The other coordinates lie on finite projections of curves with this coordinate as base.

Here are the effective steps, with degree bounds found by search.

1. For the ball generic write $u=c+aT$ with $\xi=\bar T$ transcendental. The valuation of every polynomial in $T$ is the minimum coefficient value. For a uniformly finite fibre make all tuples separable over $K(T)$ by a common Frobenius power in positive characteristic. The orbit size of a powered tuple equals the degree of its residue extension. Indeed [Kuhlmann, Theorem 1.1, p. 2](radius.md#kuhlstable), gives defectlessness, the value group is divisible, and the separable embeddings split according to the prolongations of the valuation.
2. A polynomial expression in the powered tuples over $K(T)$ can be chosen integral with residues generating these extensions and distinguishing the orbits. Each finite extension of $k(\xi)$ has only finitely many intermediate fields. In positive characteristic its purely inseparable part above a given separable part is determined by degree, since the latter field has degree $p$ over its $p$-th powers. Lift residue generators separately, and separate two distinct orbits by a polynomial having different values of the valuation there, using quantifier elimination. Rescale so the lesser value is zero. Replacing an expression $v$ by $1/(v-b)$ for a unit $b$ avoiding the finitely many integral residues makes it integral everywhere and preserves this distinction. Inversion on the finite set is polynomial by reduction modulo minimal polynomials. A general linear combination avoids proper intermediate fields and equalities between distinct orbits, including conjugate equalities.
3. Consequently one can certify the orbits by factoring the product of the linear factors of the resulting residues over $k(\xi)$. Each orbit gives a power of one irreducible factor. Require that no irreducible factor occur twice, allowing inseparable factors. The existence established above guarantees a certificate. With bounded degrees, clearing denominators, testing irreducibility of primitive bivariate polynomials and evaluating at the ball generic are first-order tests. Enumerate the bounds. Compactness gives a uniform successful bound and effective quantifier elimination verifies it. For frames $p$, the elements $w$ in the image are precisely those with $pw$ in the orbit of $p$. Effective quantifier elimination here can itself be obtained by enumerating proofs of equivalence to quantifier-free formulas. The degrees in the resulting unary coordinate tests bound finite projections and the inseparability exponents needed above.
4. For containment, enumerate the finite formula tests for invariant types, giving decreasing conditions $\alpha_n$. For a nontrivial subgroup, also enumerate increasing degree bounds for the curve equations, testing all images containing the subgroup at a ball generic with the ordered blocks just described. This gives increasing conditions $\gamma_n$. Their union equals the intersection of the $\alpha_n$ by the dimension-one step. Hence for some $n$ the implication $\alpha_n\Rightarrow\gamma_n$ holds universally on valid data. Interleave formal proof searches over the recursive axioms of algebraically closed nontrivially valued fields. Compactness and completeness guarantee termination. Trivial containment is nonemptiness.
5. For exact occurrence use the open and finite-projection decomposition above. In dimension at least two the open part allows passage from containment to the exact subgroup with any permitted positive dimension. On the line use the ball test directly for a nontrivial group. The trivial group occurs in dimension one precisely on an infinite unary domain. In dimension zero only the trivial group occurs, on any nonempty domain. This completes the induction and explains why the finite tests suffice.

The comparisons made for this chapter did not locate the exact test or the intermediate subgroup result for this setting.

**Example. Dimension one excludes, dimension two realizes (project argument, checked).** Let the residue characteristic differ from two and $i^2=-1$. Let $W$ be the dihedral group of order eight generated by $z\mapsto iz$ and $z\mapsto1/z$ on $K^\times$, and $G$ the subgroup generated by $z\mapsto-z$ and $z\mapsto1/z$. The elements are $z\mapsto i^kz^{\pm1}$, and they send $u^2+u^{-2}$ to $(-1)^k(u^2+u^{-2})$. So $G$ consists of the elements with $k$ even.

* On the line no point has $J(z)=G$. Suppose $G\le J(z)$. Then $\nu(z)=0$, since $z\mapsto1/z$ is in $J(z)$ and $\nu(z)$, $-\nu(z)$ are distinguished over $K$. If $\bar z\in k$, a lift $c\in K$ gives $\nu(z-c)>0=\nu(-z-c)$, contradicting $z\mapsto-z$ in $J(z)$. Hence $\bar z$ is transcendental. Then all eight transforms are units of transcendental residue and have the same type, so $J(z)=W$.
* With a second coordinate fixed by $W$, take units $u,T$ with algebraically independent residues and $0\ne\pi\in\mathfrak m$. The point $z=(u,\ u^2+u^{-2}+\pi T)$ has $P(z)=1$, $J(z)=G$ and invariants $(2,2,0)$. Indeed elements outside $G$ change the sign of $u^2+u^{-2}$, which has nonzero residue, and the second coordinate remembers that residue.

**Example. A skeleton can lose stabilizers (project argument, checked).** Let $d\ge3$ and let $S_d$ permute $z_1,\dots,z_d$ on

$$
X=\lbrace(z,y)\in(\mathcal O\setminus\lbrace0\rbrace)^{d+1}:z_i\ne z_j\text{ for }i\ne j\rbrace .
$$

There is an equivariant retraction onto a skeleton, given by the values $\nu(z_i)$, $\nu(y)$, on which the stabilizers are exactly the Young subgroups. Yet one fibre of the retraction contains, for every $G\le S_d$, a type with stabilizer $G$: take $T=(T_1,\dots,T_d)$ with independent transcendental residues and the point $\big(T,\ \sum_{g\in G}\prod_iT_{g(i)}^{\thinspace i}\big)$. Projection to $T$ identifies its locus with affine space and carries the type to the generic type of the unit polydisc, so it is strongly stably dominated ([Hrushovski and Loeser, Proposition 8.1.2, p. 105](#hlbook)). The cyclic group of a $d$-cycle is absent from the skeleton. Every field point has trivial stabilizer, and a different retraction can keep selected stabilizers.

## One curve for several actions

Fix $m\ge1$ and finitely many definable families of uniformly finite sets over $S_i\subseteq K^m$. For each prescribe a permutation image $H_i$ in some frame at an input $x_i$ of positive transcendence degree. Also prescribe finitely many definable sets $R_j$ in which to choose points $y_j\in K^m$. Can one integral closed affine curve over $K$ meet all these requirements, allowing different inputs? If no positive-dimensional input is prescribed, add a trivial one on the whole space.

**Pieces of continuity (project argument, checked).** Affine $m$-space has a finite cover by nonempty sets $U_\alpha$, each Zariski open and smooth in an integral closed $V_\alpha$, on which every $S_i\cap U_\alpha$ is relatively open for the valuation topology and the finite frames vary continuously as unordered sets. Near an input the frames can be matched in disjoint small balls. This gives local matching without a global definable enumeration. At a generic point every polynomial test vanishes identically or has locally constant value. The continuity argument above applies on a smooth open part. Recurse on the lower-dimensional closed remainder, separating the loci of different fibre sizes as needed.

**Theorem (project argument, checked).** The following are equivalent.

1. One integral closed affine curve over $K$ meets all requirements.
2. For every finite list of polynomials over $K$ there are witnesses such that each polynomial either is nonzero at every input $x_i$, or vanishes at every $x_i$ and every $K$-point $y_j$.
3. All requirements are met inside one piece $U_\alpha$, with the $K$-points in $V_\alpha$.

In 1 one can also require invariants $(1,1,0)$ at every input. Failure is therefore detected by a finite list of polynomials.

*Decisive step.* For the first implication the positive-dimensional inputs on an integral curve are generic and hence have the same vanishing ideal. For the second use the equations of each $V_\alpha$ and of its boundary $V_\alpha\setminus U_\alpha$. A piece containing one input then contains them all, with the marked points in its closure.

Conversely, move the inputs inside their common piece to invariants $(1,1,0)$ with unchanged images as above. If the closure of the piece is a curve we are done. In higher dimension take equations cutting out the union of the input curves near their generic points. Choose a linear coordinate separating the function field of each curve, and enough general linear combinations of the equations that their differentials together with this coordinate have full rank on the smooth piece at every input. Multiply by factors through the marked points and nonzero at all inputs. Perturb the equations in sufficiently high degree among equations vanishing at the marks. Successive general cuts are integral after reduction by Bertini, and a nonempty Zariski open of the coefficient space meets any prescribed valuation-open neighbourhood. With the separating coordinate fixed, the rank condition gives Hensel lifting in both directions for sufficiently close coefficients. The old and new inputs are mutually definable over $K$ by uniqueness in the matching balls. Their stabilizers in the valued-field automorphism group therefore agree. The corresponding local matching of frames preserves each image.

*Limits.* No joint image at one input is required. The witnesses may change with the list. The criterion itself was not found in the comparisons made. By [Dèbes and Ghazi, Theorem 4.2, p. 11](#debesghazi), a $G$-cover of the line over $\kappa(x)$ with $p\nmid\lvert G\rvert$ and good reduction has specializations with group $G$ and prescribed Galois residue extensions with groups embedding in $G$ at finitely many rational places, when $\kappa$ is pseudo algebraically closed with every finite cyclic group as a quotient of its absolute Galois group, or finite and large. There is no curve condition, and $\kappa$ is not algebraically closed. Jarden's form of Krasner's lemma for henselian fields was not available.

**Examples (project argument, checked).** In equicharacteristic zero, on the plane with coordinates $x,y$:

* Require the exchange of the two square roots of $x$ on the unit part of $y=0$, and passage through $(0,0)$. The line $y=0$ works. With $(0,1)$ instead no curve works: the polynomial $y$ vanishes at the inputs but not at $(0,1)$.
* For fourth roots of $x$ on the unit parts of $x=y$ and $x=y^2$, an image of order four forces the first curve and order two the second; $x-y$ separates them.

**Coefficients (project argument, checked).** Work in equicharacteristic zero. Let $0<\nu(b)<\infty$ and let $\alpha$ be the root of $X^2=1+b$ with residue $1$.

* Require the exchange of square roots of $y$ on each of $x=\pm\alpha$, $\nu(y)=0$. No common curve exists, yet no list of polynomials over $\mathbb Q(b)$ detects this, because $X^2-(1+b)$ is irreducible there. Indeed the valuation on $\mathbb Q$ is trivial, so $b$ has to be transcendental and $1+b$ has a simple zero as a rational function of $b$. The polynomial $X-\alpha$ detects it.
* One exchange of square roots of $y$ on $0<\nu(x)<\infty$, $\nu(y)=0$ is met by the line $x=\pi$ for any $\pi$ of positive finite value, but by no curve over the algebraic numbers in $K$.

**Descent of the tests (project argument, checked).** Coefficients definable from the parameters suffice for an obstruction list. First take the continuity pieces over the algebraic closure of the parameter field. The equations of closures can be taken there by putting each bounded-degree space of vanishing polynomials in reduced row echelon form, and components are defined over that algebraically closed field.

For a resulting list $P_{c,i}$ with coefficient tuple $c$, let $O$ be its finite orbit under valued-field automorphisms over the parameters in a saturated extension. For each nonempty subset $A$ of the indices take all coefficients in the variables $T_i$ of

$$
\prod_{c'\in O}\left(\sum_{i\in A} T_i P_{c',i}(X)\right).
$$

They are polynomials in $X$ with definable coefficients. They vanish together exactly when some conjugate list vanishes on $A$. Given witnesses passing these new tests, choose an inclusion-maximal simultaneous vanishing pattern at one input. Every other input admits that exact pattern for some conjugate, and every marked point admits at least this much vanishing. The empty pattern works as well. Existence for each requirement with this pattern is first-order by the image test, or directly for a marked point. The coefficient tuples have the same type over the parameters, so the witnesses can be chosen independently for the original list, a contradiction.

## What this says about polynomial maps of the plane

The general results on choosing an inverse use hypotheses 1 and 2. A map on a cylinder satisfies both, and the merging branches also occur on a cylinder. The results on stabilizers and curves apply to finite actions. The [plane test](#the-first-obstruction-at-infinity) uses polynomiality on the whole plane to verify the two hypotheses for a hypothetical counterexample.

| Statement | Scope | Concerns plane maps? | If every plane Keller map is invertible |
| --- | --- | --- | --- |
| Roots of a rational function | One function, uniform bound for a fixed domain formula; equicharacteristic zero | No | Unaffected |
| First obstruction, definable parts of the inverse relation | One map with hypotheses 1 and 2; $K\supset\mathbb C$ | Through the plane test | Unaffected; the cylinder map satisfies them |
| Plane test | One map with complex coefficients | Yes | The noninvertible case is empty. Every automorphism still gives a section. |
| Two merging branches | The family in $t$ for fixed $I$; equicharacteristic zero | No, cylinder only | Unaffected |
| Exact stabilizers, intermediate subgroups | Definable families; every characteristic pair and rank | No | Unaffected; empty when applied to a counterexample |
| Skeleton and dihedral examples | One action each; dihedral example residue characteristic not two | No | Unaffected |
| One curve for several actions | Fixed parameters in $K$ | No | Unaffected; empty when applied to a counterexample |

The results locate where a choice fails, but do not show that a noninvertible Keller map exists or that it does not. Compare the use of valuations at infinity in [degree growth](../curves/growth.md) and the [complementary theorem of Ax](../foundations/scope.md#ax): an injective endomorphism of a variety over an algebraically closed field is surjective.

## Sources

### MarkerVF

David Marker. [Model theory of valued fields](https://homepages.math.uic.edu/~marker/valued_fields.pdf). Lecture notes, University of Illinois at Chicago, Fall 2018 version. Theorem 4.4, p. 37, Theorem 5.6, p. 50, and Definition 5.20 and Lemma 5.21, p. 54. The notes attribute the theorem to Robinson, whose original was not consulted.

### HLBook

Ehud Hrushovski and François Loeser. [Non-archimedean tame topology and stably dominated types](https://webusers.imj-prg.fr/~francois.loeser/HL_book.pdf). Author-hosted text of Annals of Mathematics Studies 192, Princeton University Press, 2016. Proposition 8.1.2, p. 105, Lemma 8.2.9, p. 111, Proposition 8.2.11, pp. 112–113, and Theorem 11.1.1 and Definition 11.1.2, pp. 154–155. The proofs were not checked here.

### HKInt

Ehud Hrushovski and David Kazhdan. [Integration in valued fields](https://arxiv.org/abs/math/0510133v3). arXiv version 3. Lemma 3.7, p. 23.

### DebesGhazi

Pierre Dèbes and Nour Ghazi. [Specializations of Galois covers of the line](https://pro.univ-lille.fr/fileadmin/user_upload/pages_pros/pierre_debes/A48-DebesGhazi1.pdf). Author manuscript dated 16 February 2011. Theorems 4.1 and 4.2, pp. 10–11. Published pagination not checked.
