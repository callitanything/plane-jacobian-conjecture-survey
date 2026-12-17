# Ramification in shrinking discs and the degree of a derivative

[Survey](../../README.md) · [Elliptic curves and cubic equations](../README.md#elliptic-curves-and-cubic-equations) · [Notation](../../guides/README.md) · [Sources](#sources)

For a complex plane Keller pair with $\deg Q/\deg P=e/d<1$ in lowest terms, let $\mathbb C(P,Q)\subsetneq M\subseteq\mathbb C(x,y)$. If $e\ge3$, the smooth projective curve of $M/\mathbb C(Q)$ has genus at least two. A derivative estimate on shrinking discs supplies the obstruction in genus one. A fixed-degree proper map of discs has a useful rigidity when its critical values converge to one point. [McMullen, Lemma 5.5](#mcmproper) controls the hyperbolic diameter of the inverse image of a compact set containing the critical values. We will measure derivatives using a **varying holomorphic differential**. This extra datum is what lets a lower bound on the disc compete with an upper bound on the plane.

There is a related use of differentials in [Friedland's monodromy argument](../curves/fibers.md#genus-bounds-and-their-scope). For a noninvertible plane Keller pair, [his Corollary (5.2)](../polynomials/exactness.md#fri99) gives genus at least two for the general curve of a component with **every** fiber irreducible. The result below restricts the degree ratio instead and also concerns intermediate curves. Check which curve carries the differential before applying either result.

## The comparison to be proved

Let $z=P,q=Q$ be a complex plane Keller pair. Use

$$
\begin{aligned}
J_{x,y}(z,q)&=j\in\mathbb C^\times,\qquad
\mathbb C(z,q)\subsetneq M\subseteq\mathbb C(x,y),\\
n&=\deg q,\qquad\deg q/\deg z=e/d,\qquad A=d/e,\\
2&\le e\lt d,\qquad \gcd(e,d)=1 .
\end{aligned}
\qquad\text{(514)}
$$

Write $C'$ for the smooth projective curve of $M/\mathbb C(q)$, $g'$ for its genus, $a_i$ for the orders of the $l$ poles of $z$ on it, and $N=\sum_i a_i=[M:\mathbb C(z,q)]$.

**[Q0048](../../cases/Q0048.md), Theorem 190.** If $e\ge3$, then $g'\ge2$.

By [the genus-zero result](../curves/genus.md#statement-and-implications) it suffices to consider $g'=1$. With $q$ as first component, [Proposition 112](../curves/differentials.md#how-many-poles-and-which-angles) gives a rotation of order $h$ and

$$
\begin{aligned}
0<\sigma&=s/h<1,\qquad A/a_i\in\mathbb Z+\sigma,\\
c_i&=hA/a_i\equiv s\pmod h,\qquad \gcd(s,h)=1,\qquad e\mid h .
\end{aligned}
\qquad\text{(515)}
$$

Take a nonzero polynomial $H\in M\cap\mathbb C[x,y]$ from [Theorem 110](../curves/differentials.md#a-polynomial-space-on-the-plane) and set $b=\deg H$. On the general curve $H\thinspace dz$ is a nowhere zero holomorphic differential.

For large positive $q$, put $v=z/q^A$. By [the branch value estimate and the lifted rotation](../curves/genus.md#first-locate-the-branch-values), the finite branch values approach finitely many nonzero centers. Use disjoint closed discs of equal small radius about them, with the set of centers invariant under the rotation. The inverse images of these discs give the **inner components**. The complement of their interiors is the **outer part**. The topological decomposition stabilizes as $q$ increases.

**Theorem 191.** Suppose $g'=1$ and the outer part is connected. For **at least one** inner component, the total ramification $\mu$ of $v$ on it satisfies

$$
\begin{aligned}
(A+\sigma)n+b&\le\mu\big((1-\sigma)n-b-2\big),\\
\frac{A+\sigma}{1-\sigma}&<\mu\le\frac{N+l}{e}.
\end{aligned}
\qquad\text{(516)}
$$

Here $\mu=\sum_p(\deg_p v-1)$, summing over the component, with unramified points contributing zero. The lower bound is the essential step. The upper bound just counts the other copies of this ramification under rotation.

## A derivative in the moving coordinate

Three statements about finite Blaschke products apply at different stages.

* [McMullen, Theorem 2.29](#mcmblaschke) gives the product representation for a proper holomorphic map from a disc to itself.
* [Celorrio Ramirez, Theorem 5.4.7](#celblaschke) gives the form with a **single** critical value. Up to automorphisms of source and target the map is a power. With several critical values tending to zero one must still prevent loss of degree at the boundary.
* [Dubinin, Theorem 1.1](#dubblaschke) bounds $(1-|w|^2)|f'(w)|$ from above using the size of the disc containing all critical values and $|f(w)|$. We need a lower bound for the derivative of order equal to the degree, in a coordinate obtained by integration.

**Lemma 192.** Let $f_\nu:U_\nu\to\mathbb D$ be proper holomorphic maps of fixed degree $m\ge1$ from Riemann surfaces biholomorphic to the unit disc. Let $\eta_\nu$ be holomorphic differentials without zeros and $p_\nu\in U_\nu$. Suppose

1. $f_\nu(p_\nu)\to0$,
2. all critical values tend uniformly to zero, and
3. on $r_1\le|f_\nu|\le r_2$ with fixed $0<r_1<r_2<1$, the ratio $|\eta_\nu/df_\nu|$ is bounded above and bounded away from zero uniformly for all large $\nu$.

For $\mathcal D_\nu g=dg/\eta_\nu$ one has

$$
\liminf_{\nu\to\infty}|(\mathcal D_\nu^m f_\nu)(p_\nu)|>0.
\qquad\text{(517)}
$$

**Concentration.** Choose a disc coordinate $w$ sending one zero to the origin. Put zero, $f_\nu(p_\nu)$ and all critical values in the **interior** of a closed target disc $K_\nu$ of positive radius tending to zero, centered at zero. The separating modulus tends to infinity. By [McMullen, Lemma 5.5(2)–(3)](#mcmproper) the separating modulus for $f_\nu^{-1}K_\nu$ is at least the target one divided by $m$, so its hyperbolic diameter tends to zero. This is where the fixed degree enters. All zeros and $w(p_\nu)$ tend to zero.

There is also a short direct proof. In the representation

$$
f_\nu(w)=\alpha_\nu\prod_{j=1}^m
\frac{w-b_{\nu j}}{1-\overline{b_{\nu j}}w},\qquad
|\alpha_\nu|=1,\quad b_{\nu1}=0 ,
$$

take a subsequence on which all parameters converge in the closed disc. On any sufficiently small fixed circle about zero, with radius below the moduli of all nonzero limiting zeros, the products stay bounded away from zero. For each large $\nu$ the inverse image of $K_\nu$ is connected. Over the complement of the interior of $K_\nu$ the map is an unbranched covering, so lifting radial retraction to the boundary and keeping the inside fixed gives a retraction of the disc onto that inverse image. It contains zero and cannot cross the chosen circle. This proves the same concentration even if one initially allowed a zero to escape.

**The varying differential.** From every subsequence take a further one with $\alpha_\nu\to\alpha$. Then $f_\nu\to\alpha w^m$ locally uniformly, with $|\alpha|=1$. Take $r$ with $r_1<r^m<r_2$. On $|w|=r$ the derivatives are bounded above and bounded away from zero. For $\eta_\nu=g_\nu(w)\thinspace dw$, both $g_\nu$ and $1/g_\nu$ are uniformly bounded there and hence inside. Take another locally uniformly convergent subsequence with limit $g$, $g(0)\ne0$. Convergence of derivatives on smaller discs gives

$$
(\mathcal D_\nu^m f_\nu)(p_\nu)\longrightarrow
\frac{m!\alpha}{g(0)^m}\ne0 .
$$

Indeed all terms involving lower derivatives of $\alpha w^m$ vanish at zero. Since this extraction works within every subsequence, (517) follows. The upper bound in the annulus hypothesis matters. With $m\ge2$, $f_\nu(w)=w^m$, $p_\nu=0$ and $\eta_\nu=\nu\thinspace dw$ the quantity in (517) is $m!/\nu^m$.

## Moving from the curve to the input plane

Under the connectedness assumption in Theorem 191, [the sum of the inner genera and the first Betti number of the gluing graph](../curves/genus.md#the-contribution-from-gluing) are each divisible by $e\ge2$ and hence zero. Each inner component has one boundary circle and genus zero. Its interior is biholomorphic to a disc by uniformization, since it is simply connected and carries a bounded nonconstant holomorphic function $v$.

On the curve with $q$ fixed take

$$
\eta=q^\sigma H\thinspace dz,\qquad \mathcal D g=dg/\eta .
\qquad\text{(518)}
$$

On compact sets over finite exterior values of $v$ we have

$$
0\lt c\le|\eta/dv|\le C .
\qquad\text{(519)}
$$

In fact in [the calculation following (261)](../curves/differentials.md#recovering-an-exact-degree-from-a-period) take $q=w^{-L},z=w^{-LA}v$ with sufficiently divisible $L$. The order of $H$ on each sheet is $L(A+\sigma)$ by [(260)](../curves/differentials.md#recovering-an-exact-degree-from-a-period) and (515). The remaining factor is a holomorphic unit. Multiplication by $q^{A+\sigma}$ gives the bounds. The radii of the deleted discs can be slightly reduced, so this applies on a fixed annulus inside each original circle.

Now take a general line through the origin of the input plane. For large positive real $q$ take preimages on this line. If $T$ is the absolute value of the line parameter, the leading forms give

$$
|q|\asymp T^n,\qquad |z|\asymp T^{An},\qquad |H|\asymp T^b .
\qquad\text{(520)}
$$

Map these points to $p$ on the corresponding general curve in the finite normalization. Along a subsequence $v(p)$ converges. The limit must be one of the centers. Otherwise shrink the fixed discs to apply (519) and get a contradiction from $|\eta/dv|=q^{A+\sigma}|H|\to\infty$.

Take the inner component containing $p$, passing to a subsequence with fixed covering degree $m$. After a fixed translation and scaling of the target to a unit disc, all three hypotheses of Lemma 192 hold by the choice of $p$, the branch values and (519). Absorb the fixed scale factor to obtain

$$
|(\mathcal D^m v)(p)|\ge c'>0 .
\qquad\text{(521)}
$$

On the plane, the derivation fixing $q$ and sending $z$ to one is $J_{x,y}(-,q)/j$. Its restriction to $M$ is $\partial_z$ by uniqueness of extension in characteristic zero. Put $D=H^{-1}\partial_z$ and $D_i=D^i z$. Then for $i\ge1$,

$$
\begin{aligned}
D_1&=1/H,\qquad \deg D_i\le-b+(i-1)(n-b-2),\\
\mathcal D^i v&=q^{-A-i\sigma}D_i .
\end{aligned}
\qquad\text{(522)}
$$

Each partial derivative lowers input degree by at least one for fractions, and $j$ is constant. The only new denominator is a power of $H$, whose order on the chosen line is controlled by (520). Thus (521) and (522) imply

$$
0\le -(A+\sigma)n-b+(m-1)\big((1-\sigma)n-b-2\big).
$$

Riemann–Hurwitz on a disc gives $\mu=m-1$. The last factor in parentheses is positive, yielding both lower bounds in (516). The orbit of this component has length divisible by $e$ and constant degree. The finite ramification of $z$ is $2N-(N-l)=N+l$, proving the upper bound.

The plane enters twice. Fixing one component leaves a curve on which (518) defines a derivation. The two-variable Jacobian expresses the same derivation on the input plane with a controlled denominator.

## Which orders remain?

For $e\ge3$, (515) and [Proposition 112](../curves/differentials.md#how-many-poles-and-which-angles) force $h=e\in\lbrace3,4\rbrace$ and a connected outer part. Now $a_i=d/c_i$, with at least one $c_i>h$ by [(255)](../curves/differentials.md#what-changes-in-genus-one).

* For $e=3$ there are at most three poles. When $\sigma=2/3$ all $c_i\ge2$, so $d+2<\mu\le d/2+1$. When $\sigma=1/3$ we need [Corollary 185](single.md#what-remains-after-excluding-two-large-poles) to exclude $c_i=1$. Then every $c_i\ge4$, so $(d+1)/2<\mu\le d/4+1$.
* For $e=4$ there are two poles. One $c_i$ is at least five, hence $N\le6d/5$. As $\sigma\ge1/4$, we have $(d+1)/3<\mu\le3d/10+1/2$, impossible for $d\ge5$.

This proves Theorem 190. Notice the one place where a **separate** exclusion of large poles is indispensable.

**Corollary 193.** With $g'=1$ and connected outer part, necessarily $e=2$ and one of the following holds, up to permutation.

$$
\begin{aligned}
h=4:\quad &\sigma=1/4,\quad l=2,\quad (a_1,a_2)=(2d,2t),\\
&d=(4f+1)t,\quad f,t\in\mathbb Z_{>0},\\
h=2:\quad &\sigma=1/2,\quad l\in\lbrace3,4\rbrace,\quad N+l\ge2d+4 .
\end{aligned}
\qquad\text{(523)}
$$

Indeed $d$ is odd and at least three. For $h=4$ the orders are $2d/c_i$. If $\sigma=3/4$ then $2d+3<\mu\le2d/3+1$. If $\sigma=1/4$ and both $c_i\ge5$, then $(2d+1)/3<\mu\le2d/5+1$. Both are impossible. Hence one $c_i=1$, and the other is a divisor $4f+1>4$ of $d$.

For $h=2$ we have $d+1<\mu\le(N+l)/2$ with integral $\mu$, giving the last inequality in (523). Each order is $d$ or at most $d/3$. Two poles do not suffice. With at most one of order $d$, equality must hold in $N+l\le d+3d/3+4$, forcing exactly $(d,d/3,d/3,d/3)$. Otherwise there are at least two of order $d$. The disconnected case requires a different argument.

## An independent construction on a cubic

The following test uses no hypothesis about the curve in (514). It introduces the parity argument for attempts to remove critical points by changing planes. Take independent variables $u,v$, complex constants $B,C,r,c$, a monic polynomial $A_0$ of degree $f\ge2$ and a polynomial $P_0$ of degree $L\ge1$ vanishing at zero. Start with

$$
\begin{aligned}
q&=uv^2-Cv-u^2-Bu,\qquad \xi=v-ru-c,\\
S&=u\xi^2-C\xi,\qquad Z=\xi A_0(S).
\end{aligned}
\qquad\text{(524)}
$$

Apply [one shear (397)](descent.md#two-changes-that-preserve-the-problem),

$$
\begin{aligned}
S_1&=S-P_0(Z),\qquad X=1/\xi,\quad X_1=A_0(S_1)/Z,\\
C_1&=C+P_0'(0)A_0(0),\qquad U=C_1X_1+S_1X_1^2,\quad V=1/X_1,\\
G_\ast&=\xi X_1=A_0(S_1)/A_0(S).
\end{aligned}
\qquad\text{(525)}
$$

**Proposition 194.** In this birational change the polynomial $Q(U,V)=q(u,v)$ has no polynomial mate $P$ with $J_{U,V}(P,Q)=1$.

**Lemma 195.** Give $u,v$ weights $2,1$ and measure a fraction by subtracting denominator weight. Suppose $t\ge1$ is an integer and a polynomial $G$ satisfies

$$
G=\xi^{t+1}A_0(S)^t(1+E),\qquad \deg_{2,1}E\le-4 .
\qquad\text{(526)}
$$

A polynomial solution of $J_{u,v}(z,q)=G$ would require

$$
r=c=C=0,\qquad t\text{ even},\qquad G(-B/2,0)=0 .
\qquad\text{(527)}
$$

To prove it, use $Y=v-C/(2u)$ in $\mathbb C[u,u^{-1},Y]$. This change preserves the determinant. Then

$$
q=uY^2-u^2-Bu-C^2/(4u),\qquad q_4=uY^2-u^2 .
$$

The even part of $G$ in $Y$ comes only from the odd part of $z$. If nonzero, its highest weighted terms must be in the image of the bracket with $q_4$, since

$$
J(u^iY^j,q_4)=(2i-j)u^iY^{j+1}+2j u^{i+1}Y^{j-1}.
\qquad\text{(528)}
$$

For positive odd $j$ the first coefficient is nonzero even for negative $i$. In the odd leading part take the largest $Y$-exponent. Its first term cannot cancel.

At fixed even weight, order the target monomials by $Y$-exponent $0,2,4,\ldots$. Each relation (528) joins two successive terms by nonzero coefficients. Assign value one to the first monomial, then successively choose the values of a linear functional killing these relations. It is nonzero on every monomial. Thus a single even monomial with nonzero coefficient cannot be the leading even part. Allowing negative powers of $u$ and only nonnegative powers of $Y$ is important for this argument.

When $r\ne0$ the leading term in (526) is a nonzero constant times a power of $u$, already impossible. Otherwise put $T=Y-c$, so $\xi=T+C/(2u)$ and $S=uT^2-C^2/(4u)$. For $m=(2f+1)t+1$ and $K=(4f+1)t+1$ we obtain

$$
G=u^{ft}T^m+\frac{(t+1)C}{2}u^{ft-1}T^{m-1}
+\text{terms of weight at most }K-4 .
\qquad\text{(529)}
$$

If $m$ is even the leading monomial is forbidden. If $m$ is odd and $c\ne0$ use $-mc\thinspace u^{ft}Y^{m-1}$ at weight $K-1$. If $m$ is odd and $c=0$ but $C\ne0$, the second term of (529) at weight $K-3$ is forbidden. This forces the constants and parity in (527). Evaluate the determinant at the critical point $(-B/2,0)$ of the remaining $q$ to finish.

**Applying the lemma.** The difference $A_0(S-P_0(Z))-A_0(S)$ is divisible by $Z$, so $G_\ast$ is polynomial and equals one at $\xi=0$. By [the two-form calculation (398)](descent.md#poles-in-the-two-charts), $J_{u,v}(U,V)=G_\ast$. For $U$ the only possible poles are at $\xi=0$, where $X_1=1/\xi+O(1)$ and $S_1=-C_1\xi+O(\xi^2)$ cancel them.

Write $u=CX+SX^2$. Then

$$
q=S+2(C+SX)(ru+c)+u(ru+c)^2-C(ru+c)-u^2-Bu .
$$

This belongs to the surface ring. On $V\ne0$ use $S_1=UV^2-C_1V$, $Z=V A_0(S_1)$ and the inverse shear, in which $X-X_1$ is polynomial in $S_1,Z$. At $V=0$ we have $X=1/V+O(1)$ and $S=-CV+O(V^2)$. These formulas prove polynomiality of $Q$.

If a mate existed, $z=P(U,V)$ would solve $J_{u,v}(z,q)=G_\ast$. It can have poles only on $G_\ast=0$. On each such component $\xi\ne0$ and $S_1=\alpha$ for some root of $A_0$. The function $Z$ varies there. Otherwise $S$ would also be constant. For $Z\ne0$ this fixes $\xi$ and then $u$. For $Z=0$ one has $S=\alpha$ and $G_\ast=1-\xi P_0'(0)A_0'(\alpha)$, which cannot vanish identically there.

Let $Z$ tend to infinity on the component. Then $S=\alpha+P_0(Z)$, $X=A_0(S)/Z$ and $u=CX+SX^2$ all diverge. For $r\ne0$ we have $q\sim r^2u^3$ and for $r=0$ we have $q\sim-u^2$. Thus $q$ is nonconstant on the component. At its general point a local equation for the component and $q$ are coordinates. A transverse derivative would raise the order of a pole of $z$, contradicting the regular determinant. Hence $z$ is polynomial.

Finally let $t=fL-1$ and let $\ell Z^L$ lead $P_0$. Then $G_\ast/(-\ell)^f$ satisfies (526). The weights of $\xi,S,Z$ are $1,4,4f+1$ for $r=0$ and $2,6,6f+2$ otherwise. Keeping only $-\ell Z^L$ in $S_1$ and only the top power in $A_0(S_1)$ costs at least five in relative weight. Apply the lemma after the corresponding constant scaling of $z$. It gives $r=c=C=0$ and $G_\ast(-B/2,0)=0$. There $\xi=0$, so $G_\ast=1$. This contradiction proves Proposition 194.

## Sources

### McmProper

Curtis T. McMullen. [Complex Dynamics and Renormalization](https://press.princeton.edu/books/paperback/9780691029818/complex-dynamics-and-renormalization). Princeton University Press, 1994. [Author's text](https://abel.math.harvard.edu/~ctm/papers/home/text/papers/real/book.pdf#page=72), §5.2, Lemma 5.5, pp. 67–68. Compare Theorem 5.6 on limits of proper maps. The lemma suffices here. The [annulus computation](sections.md#a-pole-of-the-modular-invariant) uses the extremal length inequality in the proof of Lemma 2.17, [PDF p. 26](https://abel.math.harvard.edu/~ctm/papers/home/text/papers/real/book.pdf#page=26).

### McmBlaschke

C. McMullen. [Advanced Complex Analysis](https://people.math.harvard.edu/~ctm/home/text/class/harvard/213a/23/html/home/course/course.pdf#page=67). Harvard Math 213a course notes, November 30, 2023, Theorem 2.29, p. 67.

### CelBlaschke

M. Eugenia Celorrio Ramirez. [Arens Regularity of Banach Function Algebras and Decomposable Blaschke Products whose Degree is a Power of 2](https://eprints.lancs.ac.uk/id/eprint/196605/). Lancaster University PhD thesis, 2023. [Theorem 5.4.7](https://eprints.lancs.ac.uk/id/eprint/196605/1/2023CelorrioRamirezphd.pdf#page=104), p. 104.

### DubBlaschke

V. N. Dubinin. [Distortion and critical values of the finite Blaschke product](https://arxiv.org/abs/2003.03884v1). 2020, v1, Theorem 1.1, p. 2.
