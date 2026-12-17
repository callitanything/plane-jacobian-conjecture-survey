# Can the adjoint map have a curve as its image?

[Survey](../../README.md) · [Curves and infinity](../README.md#curves-and-infinity) · [Notation](../../guides/README.md) · [Sources](#sources)

Suppose $F=(P,Q)$ is a noninvertible complex plane Keller map with $\deg P>\deg Q$. On a resolution of the full source field, the adjoint system of the pullback of a line has a surface as its image. It follows that the general fiber of $P$ has genus at least three and that the smooth projective model of the pullback of a general target line is nonhyperelliptic. The proof uses information both at infinity and over the finite plane.

Keep the conventions of [the degree bound](degree.md). Over $\mathbb C$, take a Keller pair $z=P,q=Q$ with $\deg P>\deg Q$. Set

$$
\mathbb C(z,q)\subsetneq M\subseteq\mathbb C(x,y),\qquad
N=[M:\mathbb C(z,q)].
\qquad\text{(288)}
$$

Let $S$ be the minimal resolution of the normalization of the target projective plane in $M$, $\pi$ the map to that plane, $K$ a canonical divisor, $L$ the pullback of the line at infinity. Write $g,g'$ for the genera over $\mathbb C(z),\mathbb C(q)$ and $b_i,a_j$ for the orders of the poles of $q,z$ on the respective smooth projective curves. Write $k,l$ for their counts.

**[Q0033](../../cases/Q0033.md), Theorem 123.** In the full field $M=\mathbb C(x,y)$ the image of $|K+L|$ is a surface. In particular $g\ge3$. The smooth projective model of the pullback of a general affine line is nonhyperelliptic.

**Proposition 124.** For any $M$ as in (288), if $N\ge5$ and the image is a curve, then up to reordering

$$
\begin{aligned}
(b_i)&=(N-1,1),\ (N-2,1,1)\ \text{or}\ (N-2,2),\\
(a_j)&=(N-1,1),\qquad 1\le g'\lt g .
\end{aligned}
\qquad\text{(289)}
$$

## Where the affine plane matters

* In the full field the lower bound $N\ge5$ comes from the exclusions recalled in [Orevkov, §1](boundary.md#orevthree) and [Domrina's theorem](boundary.md#domsecond). This argument gives no such bound for a proper intermediate extension of the output field.
* For an étale endomorphism of a normal irreducible complex affine surface, [Gurjar and Miyanishi, Theorem 1](#gmsingular) describe the normalization of the target in the source field. Its complement of the open source is a disjoint union of affine lines. Each contains at most one singular point, necessarily a cyclic quotient singularity. We will use the affine line assertion when the original surface is the plane.
* For the plane, if that affine normalization has **at least three singular points**, [an earlier proposition of the same authors](#gmaone) gives a nontrivial Makar-Limanov invariant, the intersection of the kernels of locally nilpotent derivations. The particular normalization forced below would be smooth.
* A caveat about a different result appears in [Dubouloz and Palka, p. 1 and §3C](../finite-maps/surfaces.md#dpal). It concerns a 1999 argument on $\mathbb Q$-homology planes with noncyclic fundamental group and the exception with group $\mathbb Z_2\ast\mathbb Z_2$. The result about the affine complement used here is from 2008.

## A single exceptional fiber

Assume the hypotheses of Proposition 124. By [the conic pencil argument](degree.md#the-conic-pencil), there is a morphism $u:S\to\mathbb P^1$ with connected fibers. A general fiber $U$ maps isomorphically to a conic avoiding $o=[1:0:0]$, with

$$
U^2=0,\qquad L\cdot U=2,\qquad K+L\sim(g-1)U .
$$

Write $L=T+V$ for its horizontal and vertical parts relative to $u$. The horizontal part is a bisection, two sections or a doubled section. Each prime in it maps isomorphically to the line at infinity, so $\lambda=L\cdot T$ is respectively $1,2,2$. Then $L\cdot V=N-\lambda>0$. Each fiber has a component mapping onto a curve meeting the finite plane.

**Lemma 125.** All of $V$ lies in a single reduced fiber which is a chain

$$
\begin{aligned}
U_\ast&=C_0+C_1+\cdots+C_n+D,\qquad n\ge1,\\
C_0^2&=D^2=-1,\qquad C_i^2=-2\quad(1\le i\le n).
\end{aligned}
\qquad\text{(290)}
$$

The ends map isomorphically to the line at infinity and to the closure of a line $q=\alpha$, respectively. All inner curves map to $o$ and $\pi^{-1}(o)\subset U_\ast$. Moreover

$$
\begin{aligned}
V&=\sum_{i=0}^n m_i C_i,\qquad m_0=N-\lambda,\quad m_i\ge1,\\
m_n&=1,\qquad T\cdot D=0,\\
n+1&=N-\lambda+\sum_{i=0}^n i(T\cdot C_i).
\end{aligned}
\qquad\text{(291)}
$$

Indeed the support of $L$ is connected. In a disjoint splitting both summands would have nonnegative square by nefness, one positive, contrary to the Hodge index theorem. By [the description over infinity](degree.md#counting-independent-divisors) each prime of $T$ can meet the rest only at its unique point over $o$. Every connected component of $V$ must attach there. If there are two horizontal primes, they meet either directly or via a connected component of $V$. Hence all attachments have one $u$-value.

This fiber has a component of positive $L$-degree in $V$ and another outside the support of $L$. Since its total degree is two, each has degree and multiplicity one. To see its shape, reverse [the contractions to a smooth ruling](degree.md#counting-blowups-in-the-fibers). At each stage the pushforward of $L$ is nef and the adjoint relation persists. Adjunction therefore bounds each fiber component's square below by $-2$. The first blowup produces two curves of square $-1$. Blowing up a smooth point of a fiber on a curve of square $-1$ extends the chain. Blowing up the intersection of the initial pair leaves only one curve of square $-1$, of multiplicity two, and thereafter the only such curve still has multiplicity two. This cannot give the two degree-one components.

The coefficient at $C_0$ is $N-\lambda\ge3$, so $D$ cannot meet it directly since $L\cdot D=1$. The intervening components contract to the same point at infinity, necessarily $o$, and $D$ maps to a line through it. Thus $1=L\cdot D=m_n+T\cdot D$. With $m_{n+1}=0$, intersecting successively with the $C_i$ gives

$$
m_{i+1}-m_i=1-\sum_{j=0}^i T\cdot C_j .
$$

Sum this identity using $\sum T\cdot C_i=2$ to get (291). Every point over $o$ lies in the chain or on a horizontal prime at its point of attachment.

## The other direction of the cover

The coefficients of $T$ and the value of $m_0$ give the three lists of $b_i$. To read the other direction, normalize $\mathbb P^1_z\times\mathbb A^1_q$ in $M$. For $q$ on a bounded disk and $|z|$ large the cover avoids the finite branch locus by [the polynomial parametrizations](genus.md#first-locate-the-branch-values). Near infinity it fills in by $1/z=\tau^{a_j}$ on each piece, uniformly for $q$ on the disk. Enlarge the disk to include both $\alpha$ and a general value. Over finite $z$ the image of $D$ in this normalization gives a component of degree one over $q=\alpha$. Its closure still has degree one, hence some $a_j=1$.

On a general $q$-curve the function $u$ has degree two since projection by $q$ from $o$ has degree two on the general conic. All poles of $z$ there map to $o$, so they share one $u$-value. As their orders sum to $N>1$, there are exactly two, each simple **for the map $u$**, with $z$-orders $N-1,1$.

Write the total pullback of that line as $D'+Z$, strict transform plus $\sum_{i=1}^n z_i C_i$. Here $z_i\ge1$, since the line passes through $o$ and avoids all other contraction images. Use $K\cdot Z=L\cdot Z=0$ to obtain

$$
\begin{aligned}
g'&\le p_a(D')=g+\tfrac12 Z^2\\
&=g-\tfrac12\sum_{i=0}^n(z_{i+1}-z_i)^2\le g-1,\qquad z_0=z_{n+1}=0 .
\end{aligned}
\qquad\text{(292)}
$$

[The genus-zero exclusion](genus.md#statement-and-implications) gives $g'\ge1$. This proves Proposition 124.

## Comparing the two systems of differentials

Continue under the curve-image hypothesis, now in the **full field**. We show that it would force

$$
\begin{aligned}
g&=2,\quad g'=1,\quad N=6,\quad \deg P/\deg Q=5/4,\\
(b_i)&=(4,2),\qquad(a_j)=(5,1),\qquad T=2B_\ast,
\end{aligned}
\qquad\text{(293)}
$$

where $B_\ast$ is a section. This is Lemma 126.

Choose the value of $u$ at $U_\ast$ to be zero and write $u=f/h$ as in [(282)](degree.md#the-conic-pencil). Then $f,h$ themselves are rational functions on $S$. Identify two-forms by their coefficient $H$ in $H\thinspace dz\wedge dq$. The space of forms with poles bounded by $L$ consists of the binary forms of degree $g-1$ in $f,h$. The [space for the direction](differentials.md#a-polynomial-space-on-the-plane) $q$, denoted by $W$, is a subspace of dimension $g'$. On a common resolution the pole divisor of $q$ is bounded by the pullback of $L$. Regular canonical forms pull back regularly under blowups and descend by checking prime divisors. This comparison of spaces needs no arithmetic condition on the degree ratio.

Let the binary gcd of $W$ have degree $\delta$. After removal of this gcd the series on the $u$-line is free of base points. On the smooth model of the general $q$-curve the forms $H\thinspace dz$ give the complete canonical series, so comparing the two morphisms gives

$$
2g'-2=2(g-1-\delta).
$$

The equality includes $g'=1$, when both maps are constant. A common linear factor has an affine zero curve on which $u$ takes the corresponding value generically, by [(282)](degree.md#the-conic-pencil) and its first consequence. If $q$ varied on such a curve we would have a common zero on a general $q$-fiber since $z$ is a local coordinate there. Thus the image lies on a line $q=\text{constant}$ whose closure meets $o$. The fiber of $u$ must therefore be $U_\ast$. By the dimension count,

$$
W=f^{g-g'}\mathop{\mathrm{span}}\nolimits_{\mathbb C}
\lbrace h^{g'-1-j}f^j:0\le j\le g'-1\rbrace.
\qquad\text{(294)}
$$

At a pole of $z$ on the general $q$-curve, $dz$ has order $-a_j-1$ and $u$ has order one. Since the canonical series is free of base points, the minimum order of the coefficients is

$$
a_j+1=(g-1)\nu_j(h)+g-g'.
\qquad\text{(295)}
$$

Taking differences gives $g-1\mid N-2$. At $C_0$ the full-field divisibility in [(282)](degree.md#the-conic-pencil) gives $g-1\mid N-\lambda+1$. Therefore $g-1\mid3-\lambda$.

If $g>2$, this forces $g=3,\lambda=1,k=2$. At the simple pole (295) now forces $g-g'$ even, so $g'=1$. By [(267)](degree.md#two-directions-of-a-finite-cover) the reverse degree ratio is $(N+6)/(N+2)$, strictly between one and two. But $W$ is spanned by $f^2$. Every component of its affine zero divisor is vertical over $q$ and has multiplicity at least two, contradicting [(255)](differentials.md#what-changes-in-genus-one) with the directions exchanged.

Thus $g=2$, $g'=1$, and the reverse ratio $\gamma'=1+k/(N+2)$ again lies strictly between one and two. The common angle [(259)](differentials.md#how-many-poles-and-which-angles) gives $\gamma'(1-1/(N-1))\in\mathbb Z$. It must be one, giving $(k-1)(N-2)=4$. As $N\ge5$, we get $k=2,N=6,\gamma'=5/4$. In the original direction $d=5>g+1$, so [(268)](degree.md#two-directions-of-a-finite-cover) allows only one outer piece. The orbit of length one over zero forces the order of its lift to be five, by the tangent multiplier at this unramified point. By [(269)](degree.md#the-degree-on-one-outer-piece) each $b_i$ divides four. This gives (293).

## A second affine chart

**Lemma 127.** Under the full-field curve-image hypothesis, removing $U_\ast$ and $B_\ast$ gives an affine plane with (296), (298) and degrees $(4,3,5)$ for $(B,A,C)$. Its critical cubic (297) is reduced and isomorphic to $\mathbb C^\times$. On its completion $t$ has one simple pole where $z,q$ are finite and one double pole.

We first identify the chart. The section $B_\ast$ misses $C_0$. Its only possible intersection would be the node with $C_1$ over $o$, where its intersection with the whole fiber would be at least two. It therefore meets $C_i$ for some $i\ge1$. By (291) this forces $n+1=4+2i\ge6$. But [(283)](degree.md#counting-blowups-in-the-fibers) allows just $4g+4-N=6$ blowups in total and the chain already costs $n+1$. Thus $n=5,i=1$, and the other fibers are smooth projective lines. Equality in (292) forces $z_1=\cdots=z_5=1$.

Use $t$ on the base agreeing with $z/q$ on $B_\ast$, so the exceptional fiber is at $t=\infty$. Over finite $t$ the ruling is a trivial projective bundle with section $B_\ast$. Indeed the direct image of its degree-one line bundle has rank two and the relative linear system realizes the projective bundle. The quotient line for the section and its kernel are free over $\mathbb C[t]$, so the sequence splits. Removing the section gives an affine plane.

On each fiber $q$ has pole order two at that section, while $z-tq$ has pole order at most one. The quadratic leading coefficient of $q$ in the fiber coordinate is a polynomial in $t$ without zeros. Completing the square and rescaling gives coordinates $t,v$ with

$$
q=v^2+B(t),\qquad z=tq+A(t)v+C(t).
\qquad\text{(296)}
$$

For general $q$, the double cover $v^2=q-B(t)$ has genus one and two points over infinity. Since the finite roots are simple, $\deg B=4$. At the two points $v$ has opposite leading coefficients. To give orders five and one for $z$, the terms $Av,C$ must have the same order five. Thus $\deg A=3,\deg C=5$. With $\beta a_3\ne0$, we have

$$
[t^4]B=-\beta^2,\qquad[t^3]A=a_3,\qquad[t^5]C=-a_3\beta .
\qquad\text{(298)}
$$

### Counting the missing curves

The **original** affine plane embeds in $S$ over the finite plane. Its lift to the normalization is quasi-finite and birational, hence open by Zariski's Main Theorem, and that open set is smooth. The missing prime divisors form a basis of $\mathop{\mathrm{Pic}}\nolimits(S)$ by localization, since the original plane is factorial with only constant units. Here $\rho=2+6=8$. Seven classes come from $B_\ast,C_0,\ldots,C_5$. There is a ramification prime over a finite curve by [(267)](degree.md#two-directions-of-a-finite-cover). Thus exactly one further prime $R$ occurs, and there are no contractions over the finite plane. Over it $S$ is the finite normalization.

By [Gurjar and Miyanishi](#gmsingular), the part of $R$ there is an affine line. It has one point at infinity on its smooth completion. The branch parametrization with degree ratio $5:4$ shows that $z,q$ both go to infinity there and the image is $o$, so $t$ also has a pole.

Write $J_\pi\sim K+3L$ for the divisor of the differential determinant and $\epsilon$ for the multiplicity of $R$. At $B_\ast$ the coefficient is one. Since $J_\pi\cdot U=4$, we get $\epsilon(R\cdot U)=3$. The finite ramification on the general $z$-curve gives $\epsilon(R\cdot L)=N+2g-2+k=10$. Hence $\epsilon=1$ and $R\cdot U=3$. Also $J_\pi\cdot D=2$. The contracted $C_5$ contributes at least one and $D$ itself maps generically into the unramified plane, so $R\cdot D\le1$.

In the chart of (296), the determinant is $2D_3$ with

$$
D_3(t,v)=v^3+A'(t)v^2+(B(t)+C'(t))v-\tfrac12 A(t)B'(t).
\qquad\text{(297)}
$$

Its divisor is the restriction of $R$ with coefficient one. Thus $D_3$ is irreducible. Put $X=v/t^2$. As $t\to\infty$, $D_3(t,t^2X)/t^6$ tends to

$$
X^3+3a_3X^2+(-5a_3\beta-\beta^2)X+2a_3\beta^2 .
\qquad\text{(299)}
$$

This has the root $\beta$, which cannot be triple by the quadratic and constant coefficients. On the completion of $R$, $X$ is regular at each pole of $t$ by the monic equation. Its limiting values, counted with the local degrees of $t$, give these three roots. Hence there are at least two poles. Outside the unique point over infinity they can occur only on $D$. Thus $R\cdot D=1$, a transverse intersection in the finite part with $t$ having a simple pole there by (290). The remaining pole has order two. **The cubic in the chart is an affine line with one finite point removed.**

## Comparing two cubic equations

**Lemma 128.** No polynomial chart with these degrees and leading coefficients can have the critical cubic and pole behavior of Lemma 127.

Parameterize $D_3=0$ by $w\in\mathbb C^\times$ with $w=0$ the simple pole. After scaling $w$ and translating $t$,

$$
t=w^2+d_0 w+c/w,\qquad c\ne0 .
\qquad\text{(300)}
$$

For the translation subtract the corresponding multiple of $q$ from $z$. This keeps (296) and the degree conditions. Since $w^3+d_0w^2-tw+c=0$ expresses $1/w$ as a polynomial in $t,w$, both $(1,w,w^2)$ and $(1,v,v^2)$ are bases of the coordinate ring over $\mathbb C[t]$. Write $v=H_0(t)+H_1(t)w+H_2(t)w^2$. For the three conjugates,

$$
\frac{v_i-v_j}{w_i-w_j}=H_1-(d_0+w_k)H_2,\qquad \lbrace i,j,k\rbrace=\lbrace1,2,3\rbrace.
$$

The product over the three pairs is a ratio of Vandermonde determinants, hence the nonzero constant determinant of a basis change. It is the norm of $H_1-(d_0+w)H_2$, which is consequently a unit $\mu w^s$.

At $w=0$ both $q,z$ remain finite, so (296) and (298) give $v/t^2\to\beta$. The two sheets near the other pole have the same limit as each other, different from $\beta$ by (299). Take $w_i$ the small root and $w_j,w_k$ the two large roots of sizes comparable with $|t|^{1/2}$. On the left the numerator grows like $|t|^2$ in absolute value, the denominator like $|t|^{1/2}$. Thus $s=3$. Comparing coefficients in

$$
H_1-(d_0+w)H_2=\mu(-d_0w^2+tw-c)
$$

gives $d_0=0,\ H_1=-\mu c,\ H_2=-\mu t$. Divide $v$ by $-\mu$ and both outputs by $\mu^2$, using the new coefficient names henceforth. The small root then determines the leading term of $H$ in

$$
v=H(t)+cw+tw^2,\qquad t=w^2+c/w,\qquad H=\beta t^2+pt+r .
\qquad\text{(301)}
$$

To compute the polynomial of $Y=cw+tw^2$, reduce $Y,Yw,Yw^2$ using $w^3=tw-c$. The multiplication matrix and its characteristic polynomial are

$$
\begin{aligned}
M_Y&=
\begin{pmatrix}
0&-tc&-c^2\\
c&t^2&0\\
t&c&t^2
\end{pmatrix},\\
\Phi(Y)&=Y^3-2t^2Y^2+(t^4+2c^2t)Y+c^4-2c^2t^3.
\end{aligned}
$$

Then $D_3(t,v)=\Phi(v-H)$. Compare the quadratic and constant coefficients in $v$ to get

$$
A'=-3H-2t^2,\qquad AB'/2+\Phi(-H)=0.
\qquad\text{(302)}
$$

At the small root $w=c/t+O(t^{-4})$ so $Y=2c^2/t+O(t^{-4})$. Boundedness of $q$ there and integration of $A'$ give

$$
\begin{aligned}
B&=-H^2-4\beta c^2t+b,\\
A&=-(\beta+2/3)t^3-\tfrac32pt^2-3rt+a .
\end{aligned}
\qquad\text{(303)}
$$

Substitute in the second identity of (302). Read the coefficients in this order, using the preceding row each time.

| Power of $t$ | Coefficient | Consequence |
| --- | --- | --- |
| $6$ | $\beta(3\beta^2-2\beta-3)/3$ | $3\beta^2-2\beta-3=0$ |
| $5$ | $2p$ | $p=0$ |
| $4$ | $2(\beta+6)r/3$ | $r=0$ |
| $0$ | $c^2(c^2-2a\beta)$ | $a=c^2/(2\beta)$ |
| $3$ | $-\beta c^2/3$ | Impossible |

This proves Lemma 128. The chart calculation uses the existence of **both** bases. A rational parametrization of a singular cubic would only supply the basis on its normalization.

## From a surface image to the general section

The curve image has been excluded in the full field. By [(278)](degree.md#what-the-adjoint-system-can-see) the system has dimension $g-1\ge1$. Its image must therefore be a surface, giving $g\ge3$.

Write $\psi$ for the adjoint map. Its restriction to a general line pullback is the complete canonical map by the restriction argument for [(278)](degree.md#what-the-adjoint-system-can-see), also applicable with $P+\lambda Q$ in place of $P$. Suppose these curves were hyperelliptic. For general $x\in S$ and a general line through $\pi(x)$, the conjugate point $y\ne x$ on the pullback has $\psi(y)=\psi(x)$. The incidence variety here is a projective line bundle over $S$, and the ramification points of the canonical double cover can be avoided on the general curve. There are only finitely many choices of $y$ for fixed general $x$ since $\psi$ is generically finite. Each with $\pi(y)\ne\pi(x)$ would specify just one line. Hence $\pi(y)=\pi(x)$ for the general pair of point and line.

For general fixed $\lambda$, on the geometric generic curve over $\mathbb C(P+\lambda Q)$ the line coordinate $q$ is thus invariant under the hyperelliptic involution. The combined map $(\pi,\psi)$ has rational image on this curve and degree two. Its field $\mathbb C(z,q,\psi)$, generated by the outputs and ratios of adjoint sections, therefore has index two in $M$ and is strictly larger than the output field since $N\ge5$. The genus-zero exclusion applied to $P+\lambda Q$ is a contradiction. This finishes Theorem 123.

For comparison, in [the rational model (287)](degree.md#a-control-with-a-cuspidal-branch-curve) change the outputs to $P=z+q^2,\ Q=q$. For fixed $X\ne0$ the image is now a conic

$$
P=Q^2+X^2/3+2Q/(3X).
$$

All these conics pass through $o$. For general $Q$, the function $P$ is rational in $X$ of degree three. At $Q=0$ the formula on $X\ne0$ reduces to $P=X^2/3$. Avoiding $o$ in the actual pencil was essential.

## Sources

### GMSingular

Rajendra Vasant Gurjar and Masayoshi Miyanishi. [The Jacobian Problem for singular surfaces](https://projecteuclid.org/journals/journal-of-mathematics-of-kyoto-university/volume-48/issue-4/The-jacobian-problem-for-singular-surfaces/10.1215/kjm/1250271317.pdf). Journal of Mathematics of Kyoto University 48 (2008), 757–764. Theorem 1, p. 757 and the open embedding in §3, p. 759. [DOI](https://doi.org/10.1215/kjm/1250271317).

### GMAone

R. V. Gurjar and M. Miyanishi. [Automorphisms of Affine Surfaces with A¹-Fibrations](https://projecteuclid.org/journals/michigan-mathematical-journal/volume-53/issue-1/Automorphisms-of-affine-surfaces-with-A1-fibrations/10.1307/mmj/1114021083.pdf). Michigan Mathematical Journal 53 (2005), 33–55. Lemma 2.2(2)–(3), pp. 35–36, and §5, Example 2, proposition and proof, pp. 52–53. [DOI](https://doi.org/10.1307/mmj/1114021083).
