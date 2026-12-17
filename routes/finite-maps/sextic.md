# A cubic correction and a finite map of degree six

[Survey](../../README.md) · [Collisions and finite maps](../README.md#collisions-and-finite-maps) · [Notation](../../guides/README.md) · [Sources](#sources)

For a polynomial self-map of affine space in characteristic zero, [Jędrzejewicz, Theorem 5.1](../polynomials/exactness.md#jedrsquare), characterizes the Jacobian condition by squarefreeness after substituting into irreducible polynomials. [De Bondt and Yan, Corollary 2.2](#dysquare), extend the test to all squarefree polynomials. The related irreducibility test in [Jędrzejewicz, Theorem 5.2](../polynomials/exactness.md#jedrsquare), attributed there to Bakalarski, characterizes automorphisms. These tests apply to polynomials on the target. A polynomial in an **extra variable** describes a different problem, illustrated by the sextic below.

[Q0085](../../cases/Q0085.md) gives the [formal correction](../polynomials/correction.md) in two steps. A cubic equation changes the inputs on a surface, and a polynomial map takes the surface to the plane. The surface-to-plane map is finite of degree six, and no rational plane map followed by it gives a polynomial Keller pair. The [monodromy of the sextic](monodromy.md) gives a stronger result after pullback to the plane.

## The finite map

**Lemma 443.** Take any field of characteristic zero and a nonzero constant $\tau$. The map from $D=\lbrace s^2z=v(v-1)\rbrace$ to the plane,

$$
p=s^2+\tau v+\tau^2z/12,\qquad
q=s^3+\tfrac34\tau s(2v-1)+\tfrac12\tau^2sz,
$$

is finite of degree six. Over $q\ne0$ put $W=p-\tau/2$. Adjoining $s$ with the following relation recovers the source there.

$$
\begin{aligned}
H(s;W,q)={}&8s^6-84Ws^4+176qs^3\\
&+(81\tau^2/4-144W^2)s^2+48qWs-4q^2=0 .
\end{aligned}
\qquad\text{(1230)}
$$

Indeed put $a=\tau(v-1/2)$, $b=\tau^2z$. Then $W=s^2+a+b/12$ and $q=s^3+3sa/2+sb/2$, so

$$
a=\frac{-2q-10s^3+12sW}{9s},\qquad
b=\frac{8q+4s^3-12sW}{3s}.
\qquad\text{(1231)}
$$

Substitution gives $81s^2(s^2 b-a^2+\tau^2/4)=H$. On $q\ne0$ the variable $s$ is a unit on both sides. These [checkable identities](../../tools/check_cusp.py) give inverse ring maps, with the monic form of the sextic giving rank six. The ring is a domain since it is the coordinate ring of this open subset of the irreducible surface. Globally $s$ is integral over the target, and $a^2-\tau^2/4=12s^2(W-s^2-a)$ gives integrality of $a$, hence of $b$.

**Consequence for input changes.** No rational map from the plane to $D$ can be followed by this map to give a polynomial Keller pair. Such a rational map would be dominant. By finiteness and integral closedness all three coordinates would be polynomial. By [(1227)](../polynomials/correction.md#the-cubic-equation-that-suffices), a nonconstant polynomial factor $1+2\tau z(2v-1)/3$ would then divide the composite determinant. The other differential factor comes from a regular two-form.

Also $p$ alone on $D$ has a critical point over the algebraic closure. In the chart $(s,v)$ take $s^4=\tau^2/96$, $z=12s^2/\tau^2$, $v=(1-12s^2/\tau)/2$. Then $s^2z=v(v-1)$ and $dp=0$. This prevents a regular mate on all of $D$ with wedge product a nonzero scalar multiple of the volume form.

## Rational combinations of the outputs

**Theorem 444.** Use $K=k((t))$ and the [standard solution](../polynomials/correction.md#the-cubic-equation-that-suffices) for $S=xV$, $T=V^2$, $V=1+x^2y$, $\tau=t$. Every nonconstant rational function over $K$ in its two outputs has degree exactly three over $K(x,y)$.

Since $Z=y(V+1)$, equation [(1228)](../polynomials/correction.md#the-cubic-equation-that-suffices) gives

$$
x^2=\frac29 t(2V^2-1)(V^2-1)\frac{\alpha^3}{1-\alpha}.
\qquad\text{(1232)}
$$

A root in $K(x,V)$ would give a rational function of $x$ over $K(V)$ whose composition with a degree-three map has degree two. This is impossible, so the extension has degree three.

Put $v=V^2$, $w=\alpha/(xV)$, $c(v)=2t(2v-1)v(v-1)/9$, $h=w+c(v)w^3=1/(xV)$. The two fields

$$
K(v,w),\qquad K(x,y)=K(V,h)
$$

have respective degrees three and two over $K(v,h)$, so this base is their intersection. In particular it suffices to rule out $F(p,q)\in K(v,h)$ for a nonconstant rational function $F$, since the outputs lie in $K(v,w)$.

Write $F$ in lowest terms. After substitution the numerator and denominator are coprime in $K(v)[w,w^{-1}]$. A common nonunit would yield a curve on $D$ with $s\ne0$ mapping to their finite common zero set, contrary to finiteness. A reduced quotient in $h$ over $K(v)$ also stays coprime in the Laurent ring by Bézout. Its units are scalar multiples of powers of $w$ over $K(v)$. Thus a nonconstant numerator or denominator $f$ of $F$ would satisfy

$$
f(p,q)=w^j G(h),\qquad j\in\mathbb Z,\quad G\in K(v)[h].
\qquad\text{(1233)}
$$

Use weights $(2,1)$ and let $f_i$ be the part of weight $i$, with top weight $n>0$. Put $u=v(v-1)$, $a=t^2u/12$, $b=t^2u/2$. Then

$$
p=aw^2+tv+w^{-2},\qquad
q=bw+\tfrac34t(2v-1)w^{-1}+w^{-3}.
$$

The monomials of $f_n(a,b)$ give distinct powers of $u$. Hence $A(u)=f_n(a,b)$ is nonzero of degree at most $n$. Thus $n=j+3l$ where $l=\deg_h G$. Compare the coefficients of $w^{n-2}$. The terms of weight $n-1$ cannot contribute, and the next lower power of $h$ starts three orders down. With negative subscripts interpreted as zero we get

$$
\begin{aligned}
f_{n-2}(a,b)+tv\thinspace\partial_1 f_n(a,b)
+\tfrac34t(2v-1)\partial_2 f_n(a,b)
=\frac{lA(u)}{c(v)} .
\end{aligned}
\qquad\text{(1234)}
$$

Take the part changing sign under $v\mapsto1-v$. Put $B=a\partial_1 f_n(a,b)$ and $C=b\partial_2 f_n(a,b)$. Since $(2v-1)^2=4u+1$, the odd part, the weighted Euler identity and the derivative in $u$ respectively give

$$
4B+C=\frac{3l A}{4u+1},\qquad 2B+C=n A,\qquad B+C=u A'.
$$

Consequently

$$
\frac{u A'}A=\frac{3n}2-\frac{3l}{2(4u+1)}.
$$

At infinity the left side tends to $\deg A\le n$ while the right tends to $3n/2$. This contradiction proves the claim.

## What changes for the earlier quintic?

**Proposition 449.** The [uncorrected pair (1193)](../polynomials/deformation.md#making-the-third-coefficient-different-on-two-components) also admits no rational input substitution giving a polynomial Keller pair. This time the original map is **nonfinite**. Let the first input $X$ tend to infinity with $R=X(1+X^2Y)$ fixed. Both outputs remain finite. The determinant supplies the missing argument.

Suppose a rational substitution $(X,Y)$ worked. It is dominant. Take a divisorial valuation along an irreducible curve in its source plane and write $V=1+X^2Y$.

* If $X$ has a pole, then $R$ is regular. Otherwise $R^2$ alone would have the largest pole in $p=R^2+tV+t^2(V-1)(2V-1)/(6X^2)$. Put $U=1/X$. Then $V=UR$, $Y=U^2(UR-1)$ and $dX\wedge dY=-U\thinspace dU\wedge dR$. The factor $D$ of [(1195)](../polynomials/deformation.md#making-the-third-coefficient-different-on-two-components) is a polynomial in $Y,V$. It stays regular and the composite determinant vanishes along the curve.
* If $X$ vanishes and $Y$ has a pole, the term $t^2Y(2V-1)/6$ in $p$ dominates when $V$ has a pole. Otherwise regularity of $p$ forces $2V-1$ to have zero residue. Then $X^2Y$ is a unit, and $t^3XY^2/4$ alone has the largest pole in $q$.
* If $X$ is a unit and $Y$ has a pole, the leading coefficients in $Y$ are $X^2(X^4+t^2/3)$ and $X^5(X^4+t^2/2)$. Their residues cannot both vanish.

Thus $X,Y$ are polynomial. But $D(X,Y)$ is nonconstant and cannot divide a nonzero constant. This complements the [obstruction for output substitutions](intersection.md).

## Sources

### DYSquare

Michiel de Bondt and Dan Yan. [Irreducibility properties of Keller maps](https://arxiv.org/abs/1304.0634v3). Version 3 (2016 upload), Corollary 2.2, p. 5, including the quantifier over all squarefree polynomials.
