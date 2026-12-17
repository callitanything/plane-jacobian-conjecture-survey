# Two pullbacks of area and a trivial field intersection

[Survey](../../README.md) · [Collisions and finite maps](../README.md#collisions-and-finite-maps) · [Notation](../../guides/README.md) · [Sources](#sources)

For polynomials $f,g$ in one variable, a nonconstant common **rational** function already forces a common polynomial. [Beals, Wetherell and Zieve, Theorem 3.1](#bwz), show that a common composite of least degree generates both the field and ring intersections in their respective senses. Even quadratic maps need not have one. [Pakovich, p. 3](#pakinter), uses $z^2$ and $(z-1)^2$. A common function must be invariant under $z\mapsto-z$ and $z\mapsto2-z$, hence under translation by two. In characteristic zero a finite pole would give infinitely many poles, and a periodic polynomial is constant.

The two-variable calculation in [Q0084](../../cases/Q0084.md) gives a contrasting result. Consider the two polynomial maps

$$
(x,z)\longmapsto(p,q),\qquad (x,z)\longmapsto(x,H)
$$

from [the quintic correction](../polynomials/deformation.md#a-correction-of-degree-five), with $z$ in place of the second input of $p,q$. Both have generically finite fibers. In addition

$$
dp\wedge dq=-\tfrac18 t^3D(x,z)\thinspace dx\wedge dz
=-\tfrac18 t^3 dx\wedge dH .
$$

The equality of pullbacks up to a scalar might suggest that some rational function can be read off from either target. The next calculation rules this out for this pair.

## Two successive coefficients at infinity

**Theorem 436.** Over any characteristic-zero field $L$ and for every $t\in L^\times$, in $L(x,z)$ we have

$$
L(p,q)\cap L(x,H)=L.
\qquad\text{(1200)}
$$

Thus every nonconstant rational function of the corrected outputs in [Theorems 433](../polynomials/deformation.md#a-correction-of-degree-five) and [435](../arithmetic/bidisc.md#an-algebraic-pair-in-every-residue-characteristic) has degree five over the input field.

Extend scalars to an algebraic closure. Constants descend since $L$ is algebraically closed in a purely transcendental extension. In descending powers of $z$ write

$$
\begin{aligned}
p&=az^2+a_1z+\cdots,\quad q=bz^3+b_1z^2+\cdots,\\
H&=cz^5+c_1z^4+\cdots,\\
a&=x^2(x^4+t^2/3),\quad b=x^5(x^4+t^2/2).
\end{aligned}
$$

The function $b^2/a^3$ is nonconstant. Thus no nonzero polynomial homogeneous for weights $(2,3)$ vanishes at $(a,b)$, since ratios of monomials of the same weight are powers of $b^2/a^3$. This also separates homogeneous rational functions of any one weight.

For nonzero rational $F$ expand at $\lambda=\infty$,

$$
F(\lambda^2 U,\lambda^3 V)
=\lambda^M A(U,V)+\lambda^{M-1}B(U,V)+\cdots ,
$$

where $A\ne0$, $M\in\mathbb Z$ and the coefficients are homogeneous of the indicated weights by rescaling $\lambda$. Then $F(p,q)$ has leading term $A(a,b)z^M$. If it lies in $L(x,H)$, expansion in $H$ forces $5\mid M$. The coefficient of $z^{M-1}$ comes only from the leading power $H^{M/5}$ since the next power begins five orders lower. Comparing gives

$$
A_U(a,b)a_1+A_V(a,b)b_1+B(a,b)=A(a,b)\frac{M c_1}{5c}.
$$

Replacing $x$ by $-x$ fixes $a,a_1,c,c_1$ and negates $b,b_1$. This is the action of $\lambda=-1$ on the leading pair, so only $B(a,b)$ has the opposite parity. Hence $B(a,b)=0$. Use $2UA_U+3VA_V=MA$ to obtain

$$
\begin{aligned}
0&=f(x)\frac{a A_U(a,b)}{A(a,b)}+g(x)\frac{b A_V(a,b)}{A(a,b)},\\
f&=a_1/a-2c_1/(5c),\qquad g=b_1/b-3c_1/(5c).
\end{aligned}
\qquad\text{(1201)}
$$

Replacing $x$ by $ix$ with $i^2=-1$ takes $(a,b)$ to $(-a,ib)$, the action of $\lambda=-i$. The two weight-zero fractions are unchanged. Direct substitution gives

$$
f(x)g(ix)-g(x)f(ix)
=\frac{-3t^5}{8x^6(t^2+2x^4)(t^2+3x^4)}\ne0.
\qquad\text{(1202)}
$$

The [symbolic check](../../tools/check_cusp.py) derives this equality from [(1193)](../polynomials/deformation.md#making-the-third-coefficient-different-on-two-components) and [(1195)](../polynomials/deformation.md#making-the-third-coefficient-different-on-two-components). The two equations force $A_U(a,b)=A_V(a,b)=0$. Weighted homogeneity gives $A_U=A_V=0$ identically. Thus $A$ is a nonzero constant and $M=0$. If $F-A$ were nonzero, it would have negative leading weight and the same argument would force weight zero again. This proves (1200). For the last assertion identify $z=Y$ and $H=y$ and use the prime degree five of the extension.

## When one polynomial would suffice

**Proposition 437.** Return to $k,K$ and $R=x(1+x^2y)$ in [the deformation](../polynomials/deformation.md). Suppose $P,Q\in k[x,y][[t]]$ satisfy $P_0=R^2$ and $J(P,Q)\in K^\times$. If

* $P\in K[x,y]$,
* every fiber of $P$ over $\overline K$ is integral, and
* $Q$ is algebraic over $K(x,y)$,

then $P$ has a polynomial mate and is not a coordinate. Such a pair would disprove JC(2). No such choice is obtained here. This criterion does not require the specific expansion for $Q$ in [(1196)](../polynomials/deformation.md#a-correction-of-degree-five).

**From an algebraic mate to a polynomial.** Scale $Q$ to normalize the determinant. The derivation $J(P,-)$ extends uniquely through separable algebraic extensions and commutes with conjugation. Thus taking the trace from $K(x,y,Q)$ to $K(x,y)$ and dividing by the degree gives a rational mate $S$.

Work over $\overline K$. Each irreducible pole divisor of $S$ is invariant under the derivation, since transversality would raise the pole order by one in $J(P,S)$. On an invariant curve $P$ is constant. Indeed at its general point either $dP$ vanishes or the Hamiltonian vector spans the tangent line, so in either case the tangential derivative vanishes. The integral fiber hypothesis makes its equation a scalar multiple of $P-c$, with multiplicity one. At a pole of order $m$, the residue class of $(P-c)^m S$ on that curve is killed by the derivation. The derivation is nonzero generically there by reducedness. Thus the class in its function field is constant. Subtract that constant times $(P-c)^{-m}$ and continue. This [removal of principal parts](../polynomials/exactness.md) gives a polynomial mate. A solution descends to $K$ by linear algebra up to the degree just obtained.

**Excluding a coordinate.** If $P$ were a coordinate over $\overline K$, the derivation would be locally nilpotent. In particular some positive power would kill $x$. Since polynomiality gives $P\in k[[t]][x,y]$, specialize this identity at $t=0$. For every $n\ge1$,

$$
J(R^2,-)^n x
=(2R)^n(-1)^n(1\cdot3\cdots(2n-1))x^{2n+1}\ne0,
$$

by $J(R,x)=-x^3$. This is a contradiction. Embedding the finitely generated field of the polynomial coefficients into $\mathbb C$ preserves the determinant and all these nonvanishings before specialization. Thus the resulting polynomial pair could not be an automorphism.

Theorem 436 rules out obtaining even the first polynomial by a nonconstant rational expression in the two outputs of [(1197)](../polynomials/deformation.md#a-correction-of-degree-five). Its proof uses the specific next coefficients of $p,q,H$. It does not rule out changing the correction.

## Sources

### BWZ

Robert M. Beals, Joseph L. Wetherell and Michael E. Zieve. [Polynomials with a common composite](https://arxiv.org/abs/0707.1552v2). Version 2 (2008), §3, Theorem 3.1, p. 4. The theorem treats two polynomials in one variable over a field.

### PakInter

Fedor Pakovich. [On intersections of function fields](https://arxiv.org/abs/2603.29609v2). Version 2 (13 November 2026), pp. 1–3, especially the pair of quadratics and its deck transformations on p. 3. This version treats maps of compact Riemann surfaces.
