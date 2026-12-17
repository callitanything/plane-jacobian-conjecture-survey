# One pole, simple ramification and the full symmetric group

[Survey](../../README.md) · [Curves and infinity](../README.md#curves-and-infinity) · [Notation](../../guides/README.md) · [Sources](#sources)

How close can a second branch value lie without its ramification point entering the chosen component of the inverse disc? For a polynomial first component and a rational mate with one pole and Jacobian one, the ratio of scales can grow like an arbitrarily high power of the fiber parameter. This example tests attempts to deduce a [loop on a given set of sheets](transport.md) from distances between branch values.

## A rational mate and its obstruction

Fix integers $m,l\ge2$ and a monic squarefree polynomial $R$ of degree $l$ over $\mathbb C$. Set

$$
\begin{aligned}
z&=x^2y+x,\qquad S=xR(z),\qquad P=S^m+z,\\
H(p,S)&=m\int_0^S w^{m-2}R'(p-w^m)\thinspace dw,\\
Q&=1/x+H(P,S).
\end{aligned}
\qquad\text{(1409)}
$$

**A precedent.** [Vitushkin, §6, Examples 3 and 4](../arithmetic/bidisc.md#vitrational), has the following specializations of the formulas after exchanging input names. Replace $z$ by $x^2y$, take $m=2$ and use $R=z^2$ or $z^3$. The integral becomes $4zS+8S^3/3$ or $6z^2S+8zS^3+16S^5/5$, respectively. His outputs become $(3Q/8,P)$ or $(5Q/16,P)$. These powers have repeated roots. Passing from $x^2y$ to $x^2y+x$ would itself use a rational substitution $y\mapsto y+1/x$.

**Proposition 519 ([Q0094](../../cases/Q0094.md)).** The polynomial $P$ has no critical points, $J(P,Q)=1$, and the rational function $Q$ has a simple pole on $x=0$. A general fiber $P=p$ completes to $\mathbb P^1_S$. The restriction $K_p$ of $Q$ has degree $ml$ with poles at zero and infinity of orders $1$ and $ml-1$. The other points removed from the completion are

$$
S^m=p-\alpha,\qquad R(\alpha)=0.
\qquad\text{(1410)}
$$

These are exactly the ramification points over finite values, each of local degree two.

Indeed $z=P-S^m$, $x=S/R(z)$ and $y=(z-x)/x^2$, giving the function field $\mathbb C(P,S)$. On a fiber

$$
K_p(S)=\frac{R(p-S^m)}S+H(p,S),\qquad
K'_p(S)=-\frac{R(p-S^m)}{S^2}.
\qquad\text{(1411)}
$$

Now $J(S,z)=x^2R(z)$ and $dP\wedge dQ=-K'_P(S)\thinspace dS\wedge dz$, proving the Jacobian identity. On $x=0$ use $P=x+O(x^2)$. If $pR(p)\ne0$, neither $x=0$ nor $S=0$ occurs on the affine fiber. The inverse formulas give precisely the claimed punctures. The derivative gives the ramification and shows that the polynomial part of $K_p$ has leading coefficient $(-1)^{l+1}/(ml-1)$ in degree $ml-1$.

**Proposition 520.** No dominant rational input substitution can turn (1409) into a polynomial Keller pair. In fact the normalization of the target plane in the input field is

$$
Y=\lbrace SU=R(z)\rbrace,\qquad
\pi(S,z,U)=(S^m+z,U+H(S^m+z,S)).
\qquad\text{(1412)}
$$

It is smooth by squarefreeness. On $U\ne0$ use $U=1/x$ to recover the original open plane with $x\ne0$. Multiplying $K_p(S)=q$ by $S$ gives an integral equation for $S$ after division by a nonzero constant. Both $z$ and $U$ are integral too. Thus $\pi$ is finite. On $Y$, $dp\wedge dq=dz\wedge dU$ by the identity on $U\ne0$. Along $U=0$ the latter equals $(U/R'(z))\thinspace dS\wedge dU$ locally. Hence the étale locus is exactly $U\ne0$, isomorphic to $\mathbb G_m\times\mathbb A^1$. If a dominant rational substitution made the outputs polynomial, the integral coordinates would become polynomial by normality of the plane. A nonzero constant Jacobian would force this map to avoid $U=0$. Then $U$ would pull back to a unit, contradicting dominance.

Even replacing the mate arbitrarily with $P$ fixed cannot help. In the terminology of [kernels and the plinth ideal](../operators/kernels.md) one has

$$
\lbrace J(P,G):G\in\mathbb C[x,y]\rbrace\cap\mathbb C[P]=P\thinspace\mathbb C[P].
\qquad\text{(1413)}
$$

For one inclusion use that $PQ$ is polynomial. Conversely if $J(P,G)=a(P)$, then $G=a(P)Q+b(P)$ since the constants of the nonzero derivation over $\mathbb C(P)$ in $\mathbb C(P)(S)$ are $\mathbb C(P)$. If $a(0)\ne0$, cancellation of the pole at $x=0$ requires $b$ to have a pole at zero. This gives a pole at the other part of $P=0$, where $Q$ is regular. Such points occur for general $S$ by putting $z=-S^m$ and $x=S/R(z)$.

## Two different distance estimates

For $|p|$ large choose $t^m=p$. For bounded $z$ take

$$
S=t(1-z/p)^{1/m}
\qquad\text{(1414)}
$$

with the factor near one. Write $A_\alpha(t)$ for the point at $z=\alpha$ and $q_\alpha(t)$ for its $Q$-value. Use [the two thresholds](thresholds.md#two-thresholds-on-a-completed-curve) on this completed fiber.

**Proposition 521.** For distinct roots $\alpha,\beta$ of $R$ put $h=\min\lbrace k\ge0:\int_\alpha^\beta w^kR(w)\thinspace dw\ne0\rbrace$. Then $h\le l$ and

$$
\begin{aligned}
|q_\beta(t)-q_\alpha(t)|&\asymp |p|^{-1-1/m-h},\\
R_i(A_\alpha(t))&\asymp |p|^{-1-1/m}\qquad(i=1,2).
\end{aligned}
\qquad\text{(1415)}
$$

Values in groups with different $t$ have distance of order $|p|^{l-1/m}$. The monodromy group of $K_p$ for all sufficiently large $|p|$ is the symmetric group on $ml$ letters. At fixed $m$ every nonnegative integer occurs as $h$ as $R$ varies.

**Proof.** From (1411) and (1414), $dQ/dz=R(z)/(mS^{m+1})$, hence

$$
m t^{m+1}\bigl(Q(z)-q_\alpha(t)\bigr)
=\int_\alpha^z R(w)(1-w/p)^{-1-1/m}\thinspace dw .
\qquad\text{(1416)}
$$

At $\beta$ the power series in $1/p$ has coefficients equal to nonzero multiples of the indicated moments. If the first $l+1$ vanished one could multiply by a polynomial in $w$ of degree $l$ agreeing on the segment with $\overline{R(w)}$. The integral would be zero, contrary to positivity after division by $\beta-\alpha$. For different $t$, substitute $w=tv$ in $H$ and use $R(\alpha)=0$. Then

$$
\lim_{|p|\to\infty}t^{1-ml}q_\alpha(t)
=ml\int_0^1 v^{m-2}(1-v^m)^{l-1}\thinspace dv>0 .
$$

The exponent $ml-1$ is coprime to $m$. Thus the finite branch values are all distinct. Each finite meridian acts by a transposition. They generate a transitive group because the cover is connected and the base with infinity removed is a punctured plane. The graph of these transpositions is connected, yielding the full symmetric group.

For the thresholds the right side of (1416) converges uniformly on compact sets to $I(z)=\int_\alpha^z R(w)\thinspace dw$. Choose a small closed disc around $\alpha$ containing no other zero of $I$ or $R$. Below half the positive minimum of $|I|$ on its boundary the selected component cannot escape this disc for large $|p|$. Its degree is two by Rouché's theorem and the double zero at $\alpha$. For an upper bound choose a larger closed disc containing every root of $R$ and $I$ in its interior, then $C$ larger than the maximum of $|I|$ there. Take a still larger circle on which $|I|>2C$. The sublevel set of (1416) at $C$ contains the entire inner disc and its selected component stays inside the outer circle. On both circles Rouché's theorem counts $l+1$ zeros of the right side of (1416) inside. It suffices to count the central fiber with multiplicities since the map of each component to the disc is proper. The chart (1414) is injective in this range, so the selected component has degree $l+1>2$ and contains all $A_\beta(t)$ in the same group. Dividing by $m|t|^{m+1}$ proves the two bounds.

Finally take $R$ to be the monic normalization of

$$
\frac{d^n}{dz^n}(z^2-1)^{n+1}
\qquad\text{(1417)}
$$

for $n\ge0$. This is the [Rodrigues formula](#jacobirod) for a constant times $(1-z^2)P_n^{(1,1)}(z)$. Repeated Rolle gives $n$ distinct interior roots and the two simple endpoints. With $\alpha=-1,\beta=1$ integrate by parts $n$ times. The lower moments vanish and the moment of degree $n$ is a nonzero multiple of $\int_{-1}^1(z^2-1)^{n+1}\thinspace dz$. Thus $h=n$.

## Growth of the vertical critical values

For comparison with [(1403)](thresholds.md#one-side-of-a-rectangle), Proposition 522 gives the exponents and growth sum

$$
A=m(2l+1),\qquad B=ml,\qquad d=\gcd(A,B)=m,\qquad T=m(l-1).
\qquad\text{(1418)}
$$

Indeed, at fixed nonzero $x$ use $z$ as the second coordinate. Critical points satisfy $mR(z)^{m-1}R'(z)=-x^{-m}$. For each root $\alpha$ of $R$, there are $m-1$ roots at distance $O(|x|^{-m/(m-1)})$ with $P\to\alpha$. The remaining $l-1$ approach roots of $R'$ with multiplicities, and $P/x^m$ tends to a nonzero value. The equality $T=d$ occurs at $l=2$. The example has a pole for every $m,l$ and lies outside the polynomial-pair hypotheses of [(1403)](thresholds.md#one-side-of-a-rectangle).

## Sources

### JacobiRod

NIST Digital Library of Mathematical Functions. [Rodrigues formulas](https://dlmf.nist.gov/18.5#E5), §18.5(ii), (18.5.5) and Table 18.5.1, Jacobi row, consulted 16 December 2026. See also [the Laguerre expansion](lower.md#dlmflag) in the same section.
