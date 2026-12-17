# How much does it cost to straighten a line?

[Survey](../../README.md) · [Arithmetic and change of characteristic](../README.md#arithmetic-and-change-of-characteristic) · [Notation](../../guides/README.md) · [Sources](#sources)

Over an algebraically closed field of characteristic zero a polynomial self-map of the plane with determinant one is invertible as soon as it is [injective on one line](../curves/fibers.md#oneline). For lifts of a positive characteristic example, one can try to preserve such a line modulo higher powers of $p$. This leads to **three** degrees to keep apart. They are the degree of the lifting pair, the degree of an equation satisfied by a coordinate and the degree of a shear on the target. The last of these can grow even for a fixed polynomial automorphism.

Use a complete discrete valuation ring $R$ of characteristic zero with uniformizer $p$, $v(p)=1$, $|p|=p^{-1}$ and residue field $k$. Assume the restriction to $x=0$ of the residue pair is $(0,y)$ as a polynomial identity over $k$. Write

$$
a(y)=P(0,y),\qquad B(y)=Q(0,y)-Q(0,0).
$$

Since $B\equiv y\bmod p$, it has a polynomial inverse for composition modulo every $p^n$. Correct an inverse one digit at a time using $B'\equiv1\bmod p$. Both one-sided inverses exist by the same procedure, so they agree. Thus $H(B)=a$ defines a unique polynomial $H$ modulo $p^n$. Subtracting $H(V-Q(0,0))$ from the target coordinate $U$ puts the image in $U=0$. Count the degree of the zero correction as zero.

## A fixed polynomial pair

Suppose $P,Q\in R[x,y]$ satisfy $J(P,Q)=1$ exactly and $B=\sum b_j y^j$ has degree at least two. Define

$$
r=\min_{j\ge2,\thinspace b_j\ne0}\frac{v(b_j)}{j-1},\qquad
M=\max\lbrace j\ge2:v(b_j)=(j-1)r\rbrace.
\qquad\text{(1135)}
$$

**[Q0079](../../cases/Q0079.md), Proposition 404.** Write $H=\sum h_j Z^j\in R[\negthinspace[Z]\negthinspace]$ for the formal solution, and let $D_n=\deg(H\bmod p^n)$. The radius of $H$ is $p^r$, with failure of convergence on the boundary over the algebraic closure, and

$$
\frac1{Mr}\le\liminf_n\frac{D_n}n
\le\limsup_n\frac{D_n}n=\frac1r .
\qquad\text{(1136)}
$$

First, over an algebraically closed field of characteristic zero the parametrization $(a,B)$ is birational onto its image. The smooth completion of the normalization is dominated by a projective line, hence has genus zero. Only the point at infinity of the source can map to a missing point. The affine normalization is therefore an affine line. A polynomial of degree at least two mapping to that line would have a critical point, forcing $a'=B'=0$ there, impossible by the determinant.

Take $|\lambda|=p^r$. The polynomial $B(\lambda T)/\lambda$ has integral coefficients, unit linear coefficient and reduction of degree $M$. Its formal inverse is integral. With $\Vert\cdot\Vert_s$ the Gauss norm at radius $p^s$, this gives $|h_j|p^{rj}\le C_0=\Vert a\Vert_r$. For general $w$ in the closed disc of radius $p^r$ there are exactly $M$ distinct roots of $B(y)=w$ there. Indeed factor $(B(\lambda T)-w)/\lambda$ into linear factors, normalizing each to Gauss norm one on the unit disc. The factors still linear after reduction correspond precisely to the roots in the disc. Avoid the finitely many critical values. By birationality, after omitting finitely many more values, $a$ separates these roots. Convergence on the boundary would allow substitution of $B$ on the whole closed disc, contradicting this separation. Thus $\liminf_j v(h_j)/j=r$. The definition of $D_n$ and the subsequence $n=v(h_j)+1$ for finite valuations realizing this limit give the upper limit in (1136).

For the lower limit choose two of the roots and put $C=|a(y_1)-a(y_2)|>0$. Truncate $H$ at $D_n$ using its actual coefficients to get $H^{[n]}$. The coefficients of $E_n=a-H^{[n]}(B)$ lie in $p^nR$, and $\Vert E_n\Vert_r\ge C$. An index $i$ attaining this norm satisfies $ri\ge n+\log_p C$. For any sufficiently small fixed $\eta>0$, we have $\Vert B\Vert_{r+\eta}=p^{r+M\eta}$, so

$$
C p^{i\eta}\le\Vert E_n\Vert_{r+\eta}
\le\max\big\lbrace\Vert a\Vert_{r+\eta}, C_0 p^{M D_n\eta}\big\rbrace.
$$

This gives $i\le M D_n+O(1)$ and proves the other bound.

For example $(x+p y^2,y+x+p y^2)$ is a composition of two elementary shears. Here $r=1$ and $M=2$. Its correction has at least linear growth although the pair has degree two. A collision in the residue field plays no role in this example or in Proposition 404.

## A different lift at every precision

**[Q0079](../../cases/Q0079.md), Theorem 405.** Assume a determinant-one residue pair with two distinct $k$-points having the same image, still restricting to $(0,y)$ on $x=0$. Along an unbounded sequence of precisions $n$ take lifts $P_n,Q_n\in R[x,y]$ satisfying all three requirements.

1. $J(P_n,Q_n)\equiv1\bmod p^n$.
2. Their degrees are $o(n)$.
3. Each coordinate satisfies modulo $p^n$ an equation in $x,y,T$ with uniformly bounded **total** degree and at least one unit coefficient. The equation can depend on the coordinate and on $n$.

Form $a_n,B_n$ as above and let $H_n(B_n)\equiv a_n\bmod p^n$. Then

$$
\liminf_n\frac{\deg H_n}{n}>0.
\qquad\text{(1137)}
$$

Here $k$ can be infinite. The proof must turn the correction into a polynomial over a field of characteristic zero. Its own algebraic equation with bounded degree and good precision is **not assumed**.

### Two ways of discarding errors

Suppose that $\deg H_n=o(n)$ on a subsequence. Lift the corrections to $R[Z]$ with these same degrees. Fix a nonprincipal ultrafilter on the subsequence and use “almost all” in this sense. For finitely many variables $\mathbf z$ write $w_n(f)$ for the minimum coefficient valuation of $f_n\in R[\mathbf z]$, using $+\infty$ for zero. In the product of the polynomial rings take

$$
\begin{aligned}
\mathfrak a&=\lbrace f:\exists c>0,\ w_n(f)\ge cn\text{ for almost all }n\rbrace,\\
\mathfrak b&=\lbrace f:\forall k'>0,\ w_n(f)\ge k'\text{ for almost all }n\rbrace.
\end{aligned}
$$

Both are prime ideals, with $\mathfrak a\subset\mathfrak b$. The Gauss valuation is additive on products. The two tests ask whether the ultralimit of $w_n(f)/n$ is positive and whether that of $w_n(f)$ is infinite, respectively, in $[0,+\infty]$. Denote the quotient domains by $\mathcal A_{\mathbf z},\mathcal B_{\mathbf z}$, omitting subscripts for scalars. They have characteristic zero, contain $\mathcal A[\mathbf z],\mathcal B[\mathbf z]$ respectively by finiteness of the coefficient lists, and admit substitution by integral polynomial sequences and differentiation. These operations preserve the respective error bounds.

For scalars the second quotient is the separated quotient of an ultraproduct of discrete valuation rings. Compare [Schoutens, Lemma 5.1](#schoutens), and the value group construction of [Benoist, Remark 7.6(i)](#benoiststein). The first quotient retains, for example, the element represented by $p^{\lfloor\sqrt n\rfloor}$, which vanishes in the second one.

### Algebraicity survives restriction

Set $K=\mathop{\mathrm{Frac}}\nolimits(\mathcal A)$. In the fraction field of $\mathcal A_{x,y}$ the classes $P,Q$ are algebraic over $K(x,y)$. Indeed one of the finitely many coefficient positions in each bounded equation is a unit for almost all $n$. The errors lie in $\mathfrak a$. After clearing denominators and cancelling any common power of $x$ in each equation, specialize to $x=0$. The equations remain nonzero, so $a,B$ are algebraic over $K(y)$.

The substitution $\mathcal A_Z\to\mathcal A_y$ sending $Z$ to $B$ is injective. Each substitution by $B_n$ preserves the minimum valuation since reduction sends a primitive polynomial to the same nonzero polynomial in $y$. Thus $B$ is transcendental over $K$. The field $K(y,B,a)$ has transcendence degree one, so $a$ is algebraic over $K(B)$. As the substitution sends $H$ to $a$, it follows that $H$ is algebraic over $K(Z)$.

### From an algebraic equation to a polynomial

For any of $f=P,Q,H$ lift a nonzero relation over $\mathcal A[\mathbf z]$ to polynomials $A_n(\mathbf z,T)$ of bounded degree $E\ge1$. For some $c>0$ and almost all $n$,

$$
w_n(A_n(\mathbf z,f_n))\ge cn,\qquad w_n(A_n)\lt cn/2.
$$

The second inequality holds because some coefficient is nonzero in $\mathcal A$. Divide out the largest common power of $p$. The resulting relation has a unit coefficient and at least $\lfloor cn/2\rfloor$ digits of accuracy. Translate $f_n$ by one and adjust the equation if needed to have nonzero reduction of $f_n$. The [coefficient estimate of Q0078, Lemma 395](lifting.md#varying-pairs-and-varying-equations) works in one or two variables. Every coefficient of degree greater than $E$ has valuation at least

$$
\frac{\lfloor cn/2\rfloor}{E\max(1,\deg f_n)}.
$$

This bound tends to infinity, so all three classes in the second quotient are polynomials. The use of $\mathfrak a$ first ensured enough precision even after division by the common power of $p$.

Over $\mathcal B$ these polynomials satisfy $J(P,Q)=1$ and $P(0,y)=H(Q(0,y)-Q(0,0))$. Differentiating on the line gives

$$
1=Q_y(0,y)\big(P_x(0,y)-H'(B(y))Q_x(0,y)\big).
$$

Hence $Q(0,y)$ is affine linear with nonzero slope in characteristic zero. Over an algebraic closure of $\mathop{\mathrm{Frac}}\nolimits(\mathcal B)$ the one-line theorem implies invertibility. Yet at each precision one can lift both points to have the same prescribed lift of the common image modulo $p^n$, solving two invertible linear systems one digit at a time. Their classes in $\mathcal B^2$ are distinct already by reduction and have identical images. This is the contradiction.

Thus an attempt to [lift a collision](lifting.md#the-image-of-a-line) under the stated degree and equation bounds must allow a large correction. The argument gives no contradiction when only the correction grows.

**Why require sublinear degree?** With fixed prime $p$, take

$$
P_n=x-x^p,\qquad Q_n=y\sum_{i=0}^{n-1}(p x^{p-1})^i.
$$

The two residue points $(0,0)$ and $(1,0)$ collide. Both $(1-px^{p-1})Q_n-y$ and $J(P_n,Q_n)-1$ vanish modulo $p^n$. Thus the equation bound holds and the correction is zero at every precision, while $\deg Q_n=1+(p-1)(n-1)$.

## Sources

### Schoutens

Hans Schoutens. [Asymptotic homological conjectures in mixed characteristic](https://msp.org/pjm/2007/230-2/pjm-v230-n2-p10-p.pdf#page=17). Pacific Journal of Mathematics 230 (2007), pp. 437 and 441–442, especially Lemma 5.1 in the published numbering. The separated quotient kills elements in every standard power of the maximal ideal.

### BenoistStein

Olivier Benoist. [On the field of meromorphic functions on a Stein surface](https://www.math.ens.psl.eu/~benoist/articles/Steinsurface.pdf#page=39). Journal für die reine und angewandte Mathematik 835 (2026), Remark 7.6(i), pp. 101–102. The valuation group contains the standard integers as a convex subgroup. See the prime ideal defined by valuations above those integers.
