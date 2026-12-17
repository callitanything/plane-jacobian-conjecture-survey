# Fields of definition of units and étale functions

[Survey](../../README.md) · [Curves and infinity](../README.md#curves-and-infinity) · [Notation](../../guides/README.md) · [Sources](#sources)

Fix a nonconstant $P\in\mathbb C[x,y]$ with all fibers $P-c$ irreducible. Put

$$
\begin{aligned}
K&=\mathbb C(t),\quad \Gamma=\mathop{\mathrm{Gal}}\nolimits(\bar K/K),\\
U&=\lbrace P=t\rbrace\subset\mathbb A^2_K,\qquad
M=\mathcal O(U_{\bar K})^\times/\bar K^\times .
\end{aligned}
\qquad\text{(1023)}
$$

Consider a regular function $q$ on an extension of $U$ with $dq$ nowhere zero. This defines an étale morphism to the affine line. We do not require it to be finite or surjective. When does its existence give a polynomial mate for the fixed $P$? All units remain constant after an abelian extension, or an extension whose normal closure has prime-power degree. For a noncritical $P$, constant units on the geometric generic fiber give a descent criterion for a polynomial mate. Other extensions can introduce nonconstant units.

## Three unit groups

* **Over $K$.** The curve $U$ is smooth and geometrically integral. Each component of the critical locus of $P$ lies in a single level, in characteristic zero. Factorization at bounded degree is a constructible condition, so a geometric generic factorization would give reducible complex fibers. Unique factorization on the plane and the irreducibility assumption give
  $\mathcal O(U)=\mathbb C[x,y]_{\mathbb C[P]\setminus\lbrace0\rbrace}$,
  $\mathcal O(U)^\times=K^\times$ and $\mathop{\mathrm{Pic}}\nolimits(U)=0$. Compare [Daigle, (18)](fibers.md#daigle) for the rank over the original base in his setting.
* **Over $\bar K$.** A rational function on the smooth projective completion is a unit on $U_{\bar K}$ exactly when its divisor is supported on the boundary. Two such functions with the same divisor differ by a scalar, since a regular function on a complete integral curve is constant. This identifies $M$ with the principal divisors supported on that finite boundary. Compare [Chen, Vemulapalli and Zhang, §3](generic.md#cvzunits) for curves embedded as closed subvarieties of a torus. Even $P=x$ gives a curve outside that setting. Thus $M$ is free of finite rank with action through a finite group. Taking norms shows $M^\Gamma=0$ since a fixed class has a positive multiple represented by a unit over $K$. This does not force $M=0$. Compare [Harpaz, Wei and Wittenberg, proof of Corollary 4.7](#hwwunits), where vanishing of geometric first étale cohomology with finite cyclic coefficients gives divisibility of units by Kummer theory, forcing a finitely generated free quotient to vanish. We have no such vanishing assumption.
* **Over finite extensions.** Which subgroups of $\Gamma$ can fix a nonzero vector of $M$? For an extension $L/K$, a nonzero fixed vector for $\mathop{\mathrm{Gal}}\nolimits(\bar K/L)$ gives a nonconstant unit over $L$ by taking a norm. We give two obstructions and then a family with nonconstant geometric units.

## Two cases in which units stay constant

**[Q0074](../../cases/Q0074.md), Theorem 354.** For a finite extension $L/K$ inside $\bar K$, all units on $U_L$ are constant if either

1. $L/K$ is abelian, or
2. its **normal closure** has degree a power of a single prime.

For the abelian case the planar geometry of the boundary is important. For the second case the cohomology of a lattice suffices.

### A one-dimensional character would give a cyclic root

Suppose $M\otimes\mathbb C$ contains a one-dimensional representation of character $\chi$. It is nontrivial. At a boundary point $p$ where the eigenvector has a nonzero coefficient, the stabilizer must act trivially on the line. Thus the cyclic extension $L_\chi=\bar K^{\ker\chi}$ lies in $K(p)$.

Resolve the pencil of $P$ by point blowups at infinity. The boundary is a tree of rational curves. The fiber over infinity is connected by Stein factorization since the geometric generic fiber is integral. It is a subtree, and each horizontal component meets it in exactly one point. Hence $K(p)$, the function field of such a horizontal component, is rational and has one place above infinity. The same holds for $L_\chi$ by Lüroth's theorem and extension of places. Its cyclic group fixes that place and acts by affine maps in a coordinate with pole there. Translate by a common fixed point obtained by averaging, then rescale. Since $t$ generates the invariant field and has no other poles, for $r=[L_\chi:K]$ we obtain

$$
L_\chi=\mathbb C(s),\qquad s^r=t-c .
\qquad\text{(1025)}
$$

Indeed the invariants of a rotation of order $r$ in a coordinate $u$ form $\mathbb C(u^r)$ and the generator $t$ must be affine linear in $u^r$.

Taking invariants under $\ker\chi$ commutes with extension of the coefficient lattice to $\mathbb C$, since the action factors through a finite group. Thus there is a nonconstant unit on $U_{L_\chi}$. But its ring is the localization of

$$
\mathbb C[x,y,s]/(s^r-P+c)
\qquad\text{(1026)}
$$

by nonzero polynomials in $s$. The [constant-unit theorem and localization argument](roots.md#passing-to-the-generic-fiber) rule this out. Hence the complexified lattice has no one-dimensional constituent. A nonconstant unit over a finite abelian extension would give just such a constituent by taking the span of its translates.

### Prime power normal closure

The continuous cohomology groups satisfy

$$
H^1(\Gamma,\mathcal O(U_{\bar K})^\times)=0,\qquad
H^2(\Gamma,\bar K^\times)=0,\qquad H^1(\Gamma,M)=0 .
\qquad\text{(1027)}
$$

For the first equality a unit cocycle gives descent data on the trivial line bundle, and the descended line bundle is trivial by $\mathop{\mathrm{Pic}}\nolimits(U)=0$. For the second apply [the consequence of Tsen's theorem](#tsenunits) to $K=\mathbb C(t)$. The last equality follows from the unit exact sequence. As $M^\Gamma=0$, multiplication by any prime $\ell$ now gives

$$
(M/\ell M)^\Gamma=0 .
\qquad\text{(1028)}
$$

If a nonzero sublattice carries an action through an $\ell$-group, replace it by the intersection of its rational span with $M$. The action still factors through that group, and reduction of the saturated lattice injects into $M/\ell M$. The number of fixed points in this nonzero representation over $\mathbb F_\ell$ is a multiple of $\ell$ by counting orbits. It includes zero, hence includes a nonzero vector. This contradicts (1028). The translates of a class defined over $L$ give such a lattice if the normal closure has degree a power of $\ell$.

## Descending a derivative

**[Q0074](../../cases/Q0074.md), Theorem 354, second assertion.** If in addition $P$ has no critical points, the following are equivalent.

* There is a polynomial $Q$ with $J(P,Q)=1$.
* There is an étale function on $U_L$ for some extension covered by either part of the theorem.
* There is an étale function on $U_{\bar K}$ whose differential has $\Gamma$-invariant divisor on the smooth projective completion.

Use $D=J(P,-)$ and $\omega(D)=1$. An étale function $q$ gives the unit $dq/\omega$. Over the specified $L$ the ratio is constant, so the divisor is invariant. In the third case the divisor of the ratio is invariant and its class belongs to $M^\Gamma$. Thus the ratio is again constant. Divide $q$ by that constant and take normalized trace from a finite extension of definition. This gives $DR=1$ on $U$. Its only possible denominators are products of $P-c$. At a pole of order $j$ the leading coefficient $(P-c)^j R$ along that curve is constant since the induced nonzero derivation kills it. Subtract that constant divided by $(P-c)^j$ and repeat to obtain a polynomial mate. Conversely a mate gives $dq=\omega$ already over $K$.

**On the extra hypothesis.** A subsequent observation to [Q0074](../../cases/Q0074.md) removes the assumption of no critical points in this equivalence. Smoothness of the generic fiber suffices for the ratio. At a special fiber the argument with the leading term takes place at its generic point. At least one partial derivative of $P$ is nonzero and has degree smaller than $P-c$, so the induced derivation is nonzero there. If a critical point does exist the three conditions are therefore all false.

**A change of characteristic.** Compare [Zapponi, Proposition 2.2](#zapforms). In positive characteristic a primitive can have poles invisible in its differential. The proof modifies a primitive by powers of exponent $p$ to arrange a specified pole set and obtain a finite étale cover of the affine line. In characteristic zero changing a primitive on a fixed connected curve only changes a constant.

## Units that appear after base change

**[Q0074](../../cases/Q0074.md), Theorem 355.** Let $n\ge3$, $k\ge1$, $m=kn$ and let $h\in\mathbb C[w]$ be monic of degree $n$. Assume

$$
h+c\ \text{is never a }d\text{th power for }c\in\mathbb C
\text{ and }d\text{ prime dividing }m .
\qquad\text{(1029)}
$$

Solve $h(A)=x^{-m}$ for a Laurent series with leading term $x^{-k}$. After multiplication of the equation by $x^m$ the unknown $x^kA$ has simple initial root $1$. Write $A_0$ for the truncation through degree $m-k-1$, and $\lambda$ for the next coefficient. Set

$$
X=1/x,\qquad w=A_0(x)+x^{m-k}y,\qquad P=X^m-h(w).
\qquad\text{(1030)}
$$

This gives a polynomial on the plane without critical points, with every fiber irreducible, and with **no rational mate**. Yet for $B=\lbrace b\in\bar K:h(b)=-t\rbrace$ there is a $\Gamma$-equivariant description

$$
\begin{aligned}
u_b&=(w-b)/X^k,\qquad \prod_{b\in B}u_b=1,\\
\mathbb Z^B/\mathbb Z\mathbf1&\simeq M,\qquad
(a_b)\longmapsto\Big[\prod_b u_b^{a_b}\Big].
\end{aligned}
\qquad\text{(1031)}
$$

The geometric rank is $n-1$. Over a finite extension $L$ a nonconstant unit exists exactly when $h(w)+t$ factors nontrivially over $L$.

**The affine chart.** Taylor expansion about $A$ works because $h'(A)$ has leading term $nx^{-(m-k)}$. In degree $i\ge2$ the order of the term is at least $i(m-k)-k(n-i)=(i-1)m$. Hence $P$ has no negative powers and $P(0,y)=n(\lambda-y)$. For $x\ne0$ use the coordinates $X,w$ and $P_X=mX^{m-1}\ne0$. This proves smoothness. The field obtained by adjoining one root of $X^m=h(w)+c$ to $\mathbb C(w)$ contains all the roots. If its degree were $e<m$, the subgroup of order $e$ in $\mu_m$ would fix $X^e$. Then $h+c$ would be a power with exponent $m/e$ in $\mathbb C(w)$ and hence in $\mathbb C[w]$. This contradicts (1029). The missing line $x=0$ supplies no factor.

**The points at infinity.** On the smooth completion $C$ of $U$, the function $w$ has degree $m$. Over each $b\in B$ there is one point $p_b$, with local parameter $X$ since $h(w)+t$ has simple roots. Over infinity there are $n$ points $r_\zeta$ with uniformizer $x$ and $x^kw$ taking the values $\zeta^n=1$. Indeed the equation in $x,x^kw$ has these simple roots at $x=0$. Each point is $K$-rational, and the affine chart (1030) retains just $r_1$. Thus

$$
C_{\bar K}\setminus U_{\bar K}=\lbrace p_b:b\in B\rbrace
\amalg\lbrace r_\zeta:\zeta\ne1\rbrace.
\qquad\text{(1032)}
$$

Riemann–Hurwitz gives $2g-2=-2m+n(m-1)+n(k-1)$, or $g=(n-1)(kn-2)/2$. There are $2n-1\ge5$ punctures. Compare the three punctures in [Artal Bartolo, Cassou-Noguès and Luengo Velasco, Figure 2](../elliptic/models.md#acl). Their construction and the [rational changes of plane](../elliptic/models.md#rationalchange) illustrate the importance of specifying which points of a complete curve remain in the affine chart.

**All units.** In the divisor of any unit the order at every $r_\zeta$ vanishes. A norm to $K$ gives a constant and would multiply the order at a rational point by the extension degree. The rotations of $X$ by elements of $\mu_m$ on $C$ fix every $p_b$. They therefore preserve the divisor of the unit and act on it by scalars, even though they need not preserve $U$. The eigenbasis $1,X,\ldots,X^{m-1}$ over $\bar K(w)$ gives the unit up to a scalar as $X^j\prod_b(w-b)^{a_b}$, since the rational factor has no other finite zeros or poles. The order at $r_\zeta$ is zero exactly for $j=-k\sum_b a_b$. This proves generation. The formula

$$
\mathop{\mathrm{div}}\nolimits(u_b)=m p_b-k\sum_{b'\in B}p_{b'}
\qquad\text{(1033)}
$$

gives all relations, proving (1031). A proper orbit in $B$ gives a nonconstant unit by multiplying its generators. In the transitive case every coefficient of an invariant divisor is the same on $B$ and the divisor has degree zero, so it vanishes.

**The differential.** Direct calculation gives $J(X,w)=-x^{m-k-2}$ and

$$
J(P,w)=-mX^{k+1},\qquad \omega=-\frac{dw}{mX^{k+1}} .
\qquad\text{(1034)}
$$

The order of $\omega$ at $p_b$ is $m-k-2\ge0$, at each $r_\zeta$ it is zero and it has neither zeros nor poles elsewhere. A nonzero regular differential on a complete curve cannot be the differential of a rational function in characteristic zero. Thus $J(P,Q)=1$ has no rational solution.

**Two related computations.** [Das, Lemma 1.1 and Theorem 1.2](#dasbranch) studies torsion generated by branch points for $y^d=f(x)$ over $\mathbb Q$, with $d$ odd and coprime to the degree of $f$. The orbit sizes enter an equation for the invariant classes modulo $d$. Here the degree $n$ divides $m$ and the object in (1031) is the full free lattice of units modulo scalars. [Kronberg, Theorem 3.46 and Lemma 3.51](#kronunits) exhibits a norm-one unit on a different cubic cover. With $E=x^k+1$, $M_0=E^3+1$ and $y^3=(M_0^3-1)/E^3$, the norm of $M_0-Ey$ is $1$. Such a calculation exhibits one unit. To show completeness in (1031) we needed the rationality of the $r_\zeta$ and the norm to the original base field.

## All étale functions in this family

**[Q0074](../../cases/Q0074.md), Theorem 356.** In (1030) there is no étale function on $U_{\bar K}$ for $k>1$. When $k=1$ all of them are

$$
q=R(w),\qquad R:\mathbb P^1_{\bar K}\setminus B\longrightarrow
\mathbb A^1_{\bar K}\quad\text{étale}.
\qquad\text{(1035)}
$$

In particular one may take $1/(w-b)$. The least degree of a field extension admitting an étale function is then $n$ or $n/2$. Each alternative occurs.

The ratio $dq/\omega$ is a unit. After rescaling, (1031) and (1034) give

$$
dq=F\thinspace dw,\quad F=X^{-j}\prod_b(w-b)^{a_b},\quad
j=k+1+k\sum_b a_b .
\qquad\text{(1036)}
$$

Project $q$ in the function field to the character $\xi\mapsto\xi^{-j}$ for the action $X\mapsto\xi X$ of $\mu_m$. The differential is unchanged, so the projection changes $q$ by at most a constant. Write $q$ for the projection from now on. Then $S=q/F$ belongs to $\bar K(w)$. Logarithmic differentiation of $X^m=\prod_b(w-b)$ gives

$$
\begin{aligned}
S'+\sum_b\frac{\alpha_b}{w-b}S&=1,\\
\alpha_b&=a_b-j/m,\qquad \sum_b\alpha_b=-1-1/k.
\end{aligned}
\qquad\text{(1037)}
$$

This asks for a primitive in the same function field. [Combot, Definition 1](#combint) discusses the broader question of elementary integration, which allows logarithms.

If $m\nmid j$, every $\alpha_b$ is nonintegral. At $b$, the leading term on the left for a function $S$ of order $v$ has order $v-1$ and coefficient multiplied by $v+\alpha_b\ne0$. Thus $v=1$. At every other finite point a pole would give an uncanceled leading term in $S'$. Hence $S$ is a polynomial of degree $d\ge n$. The coefficient of degree $d-1$ on the left is its leading coefficient times $d-1-1/k\ne0$. This contradicts (1037).

It follows that $m\mid j$, so $q\in\bar K(w)$ and $k=1$ since $j\equiv1\bmod k$. Now $w$ maps $U_{\bar K}$ onto $\mathbb P^1_{\bar K}\setminus B$ and is étale there. At finite values outside $B$ we have $X\ne0$ and at $r_1$ there is a simple pole. Regularity and the étale condition for $R$ can therefore be tested by pullback, proving (1035).

If $q$ is defined over $L$ so is $R$, by uniqueness. On the complete line the divisor of $dR$ has degree $-2$ and support in $B$. Sum its conjugates over the embeddings of $L/K$. The result has equal coefficients at the $n$ roots, since $h(w)+t$ is irreducible over $K$ by linearity in $t$ and Gauss's lemma. Thus

$$
n\mid 2[L:K].
\qquad\text{(1038)}
$$

The extension $K(b)$ has degree $n$ and suffices, which gives the alternatives for the minimum.

**[Q0074](../../cases/Q0074.md), Example 357.** Always take $k=1$.

* For odd $n\ge3$ take $h=w^n-nw$. The critical points are simple and their values are distinct, so every fiber contains a simple root and (1029) holds. The minimum is $n$. When $n=3$ we have $A_0=x^{-1}+x$. The cubic $w^3-3w+t$ has nonsquare discriminant $27(4-t^2)$. Thus an extension of prime degree three with normal closure of degree six suffices. This is why Theorem 354 uses the normal closure.
* For $n=4r$, $r\ge3$, take $h=H(w^4)$ with $H(v)=v^r-rv$. Every fiber of $H$ contains a nonzero simple root, including the roots of $v^{r-1}=r$ for the zero fiber. This gives (1029). For $b\in B$ take

$$
L=K(b^2),\qquad R(w)=\frac{w}{w^2-b^2},\qquad
R'(w)=-\frac{w^2+b^2}{(w^2-b^2)^2}.
\qquad\text{(1039)}
$$

The finite poles of $R$ and the finite zeros of $R'$ lie in $B$, and $R$ has a simple zero at infinity. The degree $[L:K]=n/2$ follows from $t=-H((b^2)^2)$. This attains the smaller bound.

## A surface and the missing plane

**[Q0074](../../cases/Q0074.md), Proposition 358.** For $k=1$ put

$$
\begin{aligned}
Y&=\lbrace(x,y,b):P(x,y)=-h(b)\rbrace,\\
\pi&:Y\to\mathbb A^2,\qquad (x,y,b)\mapsto(b,q),\\
q&=x/u_b,\qquad u_b=x(w-b).
\end{aligned}
\qquad\text{(1040)}
$$

The integral smooth affine surface $Y$ has an étale map $\pi$ of function-field degree $n$ with image

$$
\Phi(b,q)=q^n\big(h(b+1/q)-h(b)\big)\ne0 .
\qquad\text{(1041)}
$$

There is no dominant morphism from the plane to $Y$.

Indeed $Y$ is smooth over the $b$-line with geometrically integral generic fiber, hence integral. The regular function $u_b$ equals $1$ at $x=0$ and has no zero for $x\ne0$ since $h(w)-h(b)=X^n$. Thus $q$ is regular. Extend $D$ by fixing $b$. It generates the relative tangent bundle over the $b$-line, and (1034) gives

$$
Dq=n/u_b^2 .
\qquad\text{(1042)}
$$

This proves étaleness. Moreover $\Phi=u_b^{-n}$. For $q\ne0$, $\Phi\ne0$, each of the $n$ roots of $T^n=\Phi$ gives $x=q/T$, $w=b+1/q$ and a unique $y$ by (1030). At $q=0$ we have $\Phi=1$ and just one point $x=0$, $y=\lambda+h(b)/n$. This proves the image and degree assertions. The unit $u_b$ is nonconstant. Its pullback under a dominant morphism from the plane would remain nonconstant, an impossibility.

**A general constraint.** Suppose $P$ has no critical points and all fibers are irreducible. For any nonconstant polynomial $\rho$ consider $Y_\rho=\lbrace P=\rho(s)\rbrace$. A dominant plane morphism to $Y_\rho$ forces all its units to be constant. Each $s-a$ is prime, so the same cancellation as for [a cyclic cover](roots.md#passing-to-the-generic-fiber) then gives only constant units on the generic fiber over $\mathbb C(s)$. If in addition $(s,q)$ is étale on the surface, $Dq$ is already a nonzero constant there. Take normalized trace to $\mathbb C[x,y]$ and divide by this constant. The result is a polynomial mate for $P$. Indeed the algebra is free with basis $1,s,\ldots,s^{\deg\rho-1}$, and $D$ fixes $s$ and $P$, so it commutes with the trace computed from the multiplication matrix.

## Sources

### HWWUnits

Yonatan Harpaz, Dasheng Wei and Olivier Wittenberg. [Rational points on fibrations with few non-split fibres](https://arxiv.org/abs/2109.03547v2). Version 2, 2022, p. 26, proof of Corollary 4.7. We use the comparison with the Kummer argument only.

### TsenUnits

The Stacks project authors. [Galois cohomology, Lemma 59.67.12](https://stacks.math.columbia.edu/tag/03RG). Tag 03RG, consulted 16 December 2026. Cohomology of the multiplicative group over a field of transcendence degree one over an algebraically closed field.

### ZapForms

Leonardo Zapponi. [On the 1-pointed curves arising as étale covers of the affine line in positive characteristic](https://arxiv.org/abs/math/0309386v1). Preprint, 2003, pp. 2–3, Lemma 2.1 and Proposition 2.2.

### DasBranch

Ankita Das. [Rational Torsion and Ramification Constraints on Odd Superelliptic Jacobians](https://arxiv.org/abs/2611.06193v1). Preprint, 2026, §1, pp. 3–4, Lemma 1.1, Theorem 1.2 and Corollary 1.3, and Remark 4.1 on p. 12.

### KronUnits

Max Kronberg. [Explicit Construction of Rational Torsion Divisors on Jacobians of Curves](https://oops.uni-oldenburg.de/2747/). Dissertation, University of Oldenburg, repository record 2016. [§3.8, pp. 131–133](https://oops.uni-oldenburg.de/2747/1/kroexp15.pdf#page=133), Theorem 3.46 and Lemma 3.51. In the example distinguish the two closed points at infinity over $\mathbb Q$ from the three geometric points.

### CombInt

Thierry Combot. [Elementary Integration of Superelliptic Integrals](https://arxiv.org/abs/2103.04134v1). Preprint, 2021, pp. 1–2, especially Definition 1 on p. 1.
