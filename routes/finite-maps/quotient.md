# From a pseudo-plane back to the plane

[Survey](../../README.md) · [Collisions and finite maps](../README.md#collisions-and-finite-maps) · [Notation](../../guides/README.md) · [Sources](#sources)

Work over $\mathbb C$. The surfaces

$$
D_{m,d}=\lbrace(y,V,Z):y^m V=Z^d-1\rbrace,\qquad m,d\ge2,
$$

contain open planes. For even $m$, $D_{m,2}$ also admits a fixed-point-free involution. Three maps have different implications for JC(2).

| Map required to be étale | Status in this comparison |
| --- | --- |
| $\mathbb A^2\to D_{m,2}$ | [A surjection exists](surfaces.md#prescribing-the-branching) for every $m\ge2$ ([Q0085](../../cases/Q0085.md)). |
| A self-map of the quotient $S(2,m,1)$ of degree greater than one, $m$ even | [Dubouloz and Palka, Theorems B and C](surfaces.md#dpal) supply examples. |
| $D_{m,2}\to\mathbb A^2$ or, for even $m$, $S(2,m,1)\to\mathbb A^2$ | Either would give a counterexample. Existence is unresolved in this analysis for $m\ge2$. For the surface $yV=Z^2-1$, the case $m=1$, [no such map exists](surfaces.md#no-map-to-the-plane-for-exponent-one). |

The last row has several equivalent formulations. The way to move between them already appears in the literature on the **second** row.

## The two charts and the quotient

For $d=2$ set

$$
Z=2xy^m-1,\qquad V=4x(xy^m-1).
$$

This chart omits the line $y=0,\ Z=1$. Recover $x=(Z+1)/(2y^m)=V/(2(Z-1))$ by using the denominator that is a unit locally. The chart omitting the other line uses $x'=(Z-1)/(2y^m)$ and on the overlap $x'=x-y^{-m}$. See [Masuda and Miyanishi, Lemma 2.6](#masudacover) with all correction coefficients zero and a sign change on the third coordinate. For general $d$, take each root $\alpha$ of $Z^d-1$ and the chart with $Z=\alpha+y^m x$.

Now write $m=2r$. The involution $(y,V,Z)\mapsto(-y,V,-Z)$ exchanges the two charts and acts rationally on the first by

$$
\iota(x,y)=(y^{-m}-x,-y).
$$

It is free, so the quotient map is finite étale. Every orbit meets the first chart. On $y\ne0$ both points belong to that chart. As [Dubouloz and Palka, (5.1)–(5.2)](surfaces.md#dpal) show for their more general family, the quotient here is

$$
\begin{aligned}
S(2,2r,1)&=\lbrace W^2=U(1+U^rV)\rbrace,\\
\pi(y,V,Z)&=(U,V,W)=(y^2,V,yZ).
\end{aligned}
\qquad\text{(731)}
$$

Indeed every regular function on the cover is uniquely $f(y,V)+Zg(y,V)$. Invariance makes $f$ even and $g$ odd in $y$. This gives exactly the displayed relation. A polynomial on the first plane invariant under the rational substitution $\iota$ extends regularly by transport to the other chart. Its ring is therefore $R=\mathbb C[U,V,W]$ with the relation in (731).

**[Q0058](../../cases/Q0058.md), Proposition 266.** An étale map from this quotient to the plane is equivalent to a Keller pair in $R$ on the first chart. Étaleness can be checked after pulling back by the surjective étale map of the chart to the quotient. In one direction the pulled-back Jacobian is a polynomial without zeros, hence constant. The two points in each orbit on $y\ne0$ certify a collision. For comparison with [Miyanishi's report, Theorem 2.9](surfaces.md#miowr), this quotient is of class $\mathrm{ML}_1$ by the converse after [Flenner and Zaidenberg, Theorem 1.1](surfaces.md#flenz). The exclusion there for pseudo-planes of class $\mathrm{ML}_0$ does not apply.

## What follows already from factorization

For even $m$, [Dubouloz and Palka, Theorem B (1.2)](surfaces.md#dpal) with $(k,r,a)=(2,m,1)$ allows degree $m$ on $S(2,m,1)$, using the congruence $m\bmod 2(m-1)$. This degree is divisible by $2$. Their Lemma 5.1 therefore gives an étale morphism

$$
j:S(2,m,1)\longrightarrow D_{m,2}
$$

through which the endomorphism factors as $\pi\circ j$. Thus a map from **either** surface to $\mathbb A^2$ gives one from the other by precomposition. This proves the existence equivalence of [Q0073](../../cases/Q0073.md), Proposition 353 directly from earlier work. The conclusion is about the existence of some invariant map. It does not assert that a given map descends.

On $D_{m,2}$ use

$$
(y,V,Z)\longmapsto
\left(yZ,\thinspace4V\frac{Z^m-1}{Z^2-1},\thinspace2Z^m-1\right).
\qquad\text{(1021)}
$$

The quotient in the middle is polynomial since $m$ is even. Substitution verifies the equation of $D_{m,2}$. The regular nowhere vanishing two-form $\omega=y^{-m}dy\wedge dZ$ pulls back to $2m\omega$, first on a dense open set, hence everywhere. The map is invariant. Precomposing by it achieves the same reduction. It is also the lift in the pattern of (4.6) and (5.6) with $t=1-Z^2$, $\lambda=1$, $\alpha=0$, $R_2=1$, $R_1=2(1-t)^{m/2}-1$ and $R_0=4(1-(1-t)^{m/2})/t$.

## A different quotient for every exponent

Keep $m\ge2$, now possibly odd, and form

$$
W_m=\lbrace(a,b,V):b^m=a(1+aV)\rbrace.
$$

This is $S(m,m,1)$ in [the same paper, §5A](surfaces.md#dpal). For even $m>2$ distinguish $W_m$ from the earlier degree-two quotient $S(2,m,1)$. The two covers used to obtain them are different.

**[Q0075](../../cases/Q0075.md), Theorem 371, surface part.** The following are equivalent for each fixed $m$. See [extension along an arc](../polynomials/arcs.md#the-two-charts-of-a-surface) for the remaining equivalent conditions.

1. There is an étale map $D_{m,2}\to\mathbb A^2$.
2. There is such a map from $D_{m,m}$ invariant under $(y,V,Z)\mapsto(\alpha y,V,\alpha^{-1}Z)$ for $\alpha^m=1$.
3. There is an étale map $W_m\to\mathbb A^2$.

For the first implication precompose with

$$
D_{m,m}\longrightarrow D_{m,2},\qquad
(y,V,Z)\longmapsto(yZ,4V,2Z^m-1).
\qquad\text{(1077)}
$$

The equation and pullback by $2m$ on the respective forms follow directly. For the converse, retain two of the special lines of $D_{m,m}$ and delete the rest. An affine change of $Z$ taking their labels to $\pm1$ identifies this open set with $D_{m,2}$. In the charts $Z=\alpha+y^m x$, the change simply scales $x$ by the slope of the affine change. This proves the assertion even over $y=0$.

The quotient in part 2 is given by $a=y^m,\ b=yZ$ and $V$ unchanged. A monomial $y^iZ^jV^k$ with $0\le j<m$ is invariant just when $i\equiv j\bmod m$, in which case it is a polynomial in $a,b,V$. One reduces to this range by $Z^m=1+aV$. The displayed hypersurface is irreducible by the primitive linear equation in $V$. The free action gives a finite étale quotient, proving the remaining equivalence.

**Which maps were already available?** [Corollary 5.2, equation (5.7)](surfaces.md#dpal) gives an open embedding $W_m\to D_{m,m}$. For an $m$-th root of unity $\eta\ne1$, its first and last coordinates are $b,1+(\eta-1)t$ with $t=-aV$. Over $b=0$ the latter takes values $1,\eta$. Relabel those two lines by $1,-1$. The resulting map $W_m\to D_{m,2}$ is $(a,b,V)\mapsto(b,4V,1+2aV)$, which recovers (1077) after the quotient. The surface equivalence can thus be derived using known maps. Extending the comparison to prescribed terms of a plane parametrization requires a separate argument.

### Why the character of the action matters

In [Borisov, Gabber and Vasiu, v1, Example 20.10](covers.md#bgv), p. 96, the characteristic-zero comparison uses type $(q,r)$ and identifies the case $r=q\ell$ with the hypersurface in Dubouloz and Palka (5.1). There is a problem if type is read in the sense of [Masuda and Miyanishi, Definition 2.1(3) and Lemma 2.2](#masudacover) as in that discussion. Already $\ell=1$ over $\mathbb C$ separates the definitions ([Q0075](../../cases/Q0075.md), Remark 372).

For type $(m,m)$ in the latter sense, remove from $\mathbb P^1\times\mathbb P^1$ a section $M$ of square zero and an irreducible curve of class $M+mL$ meeting $M$ at one point with multiplicity $m$, where $L$ is a fiber. Localization of the class group gives

$$
\mathop{\mathrm{Cl}}\nolimits=\frac{\mathbb Z M+\mathbb Z L}{\langle M,M+mL\rangle}
\simeq\mathbb Z/m,\qquad [K]=-2[L].
$$

For $m>2$ this canonical class is nonzero. On the smooth affine hypersurface $W_m$ it is zero by adjunction. On the cover with $y\mapsto\alpha y$, $Z\mapsto\alpha^e Z$ and $\alpha^m=1$, the multiplier of $\omega$ is $\alpha^{1-m+e}$. The choices $e=1,-1$ agree for $m=2$ and give different characters for $m>2$. The second choice is the one used for $W_m$. This prevents transferring an exclusion for one type to the other by matching the two integers alone. It concerns the stated identification in the comparison, without passing judgment on other assertions of the preprint.

## A necessary condition that symmetry makes automatic

The comparison with [Dubouloz, Kunyavskiĭ and Regeta, Proposition 6(1) and (4)](../elliptic/leading.md#dkr) explains why one should multiply a volume form by test functions. For surfaces $yV=p(Z)$ with simple roots and $\deg p\ge2$, the natural volume form has nonzero de Rham class. A wedge of two exact forms is exact, and the only units are constants. Hence these surfaces have [no étale map to the plane](surfaces.md#no-map-to-the-plane-for-exponent-one), as stated in [Adachi, Proposition 6.2](surfaces.md#adadan). In our two-chart model for $m\ge2$, put $T=xy^m-1$. Then

$$
dx\wedge dy=y^{-m}\thinspace dT\wedge dy
=d\left(\frac{y^{1-m}}{m-1}\thinspace dT\right).
$$

The primitive is regular on both charts, as $T=xy^m-1=x'y^m$. Exactness alone cannot exclude the desired map.

**[Q0057](../../cases/Q0057.md), Proposition 262 and [Q0073](../../cases/Q0073.md), Proposition 353.** Suppose $P,Q$ are regular on both charts with $J_{x,y}(P,Q)=j\in\mathbb C^\times$. For every polynomial $H$ we must have

$$
[y^{m-1}]\int_{-1}^0 H(P,Q)\thinspace dT=0,\qquad x=(T+1)y^{-m}.
\qquad\text{(714)}
$$

The integral acts on a polynomial in $T$ with Laurent polynomial coefficients. Choose a polynomial $K$ with $\partial_1K=H$. Write $K(P,Q)\thinspace dQ=M\thinspace dT+N\thinspace dy$. Comparing derivatives gives

$$
j y^{-m}\int_{-1}^0 H(P,Q)\thinspace dT
=N(0,y)-N(-1,y)-\partial_y\int_{-1}^0 M\thinspace dT.
$$

The endpoints are $x'=0$ and $x=0$. Thus the first two terms are polynomials and the derivative has no residue. This proves the condition. For a map étale on the whole surface the determinant on the first chart is indeed a nowhere zero polynomial.

**An exclusion.** Take $Q=C(y)+F(T,xT)$ for polynomials $C\in\mathbb C[y]$, $F\in\mathbb C[T,X]$ with $F(0,X)$ nonconstant. The last condition excludes the coordinate pair $P=x,Q=y$. Since $xT=x'(1+x'y^m)$, the component $Q$ is regular on both charts and restricts on $y=0$ in the second to $C(0)+F(0,x')$. If a polynomial mate on the first chart had a leading pole $y^{-b}A(x')$ in the second, its Jacobian with $Q$ would have a nonzero term of order $-b-1$. Hence the pair is polynomial and Keller on both charts. It cannot be invertible on either, since a polynomial inverse would make the transition regular there.

If $C'(0)=0$, then $Q_y(x,0)=0$ on the first chart and the Jacobian condition makes $Q_x(x,0)$ constant nonzero. The map would be injective on that line, impossible by [Gwoździewicz, Theorem 1.1](../curves/fibers.md#oneline). For $m=2$, taking $H(P,Q)=Q$ in (714) now gives a contradiction. The terms of $F$ involve only even powers of $y$ after substitution, so the selected coefficient is $C'(0)\ne0$.

**A limitation.** If $m$ is even and $P,Q$ are invariant under $\iota$, then $(y,T)\mapsto(-y,-1-T)$ preserves the integrand. The coefficient of $y^{m-1}$ is odd about $T=-1/2$. Thus every test vanishes before the Jacobian equation is used. Take for example $P=W,\ Q=-V/4$. With $s=xy^m$,

$$
J_{x,y}(P,Q)=(1-2s)^2-2ms(1-s).
$$

It is nonzero at $s=0,1$ and has two roots away from those values. The determinant can pass both special-line checks along with all of (714) and still have a zero.

## Moving the endpoints

Return to even $m=2r$. Use $v=y^{-2}$ and $w=W$ on the open set $y\ne0$. The substitution sends $U$ to $v^{-1}$ and $V$ to $v^r(vw^2-1)$. Write $T=vw^2$ in this section and put $V_i=v^i(T-1)$ for $0\le i\le r$. In the common function field,

$$
R_\ast:=R\cap\mathbb C[v,w]=\mathbb C[w,V_0,\ldots,V_r].
$$

Indeed $V_i=U^{r-i}V$. In any mixed monomial, reduce powers of $U$ using $U^{r+1}V=W^2-U$. The only possible remaining terms with a pole at $v=0$ are $U^i f_i(W)$ for $i>0$. Regularity forces these coefficients to vanish.

**[Q0062](../../cases/Q0062.md), Proposition 287.** There is a Keller pair in $R$ if and only if there are $P,Q\in R_\ast$ with

$$
J_{v,w}(P,Q)=c v^{r-1},\qquad c\in\mathbb C^\times.
$$

Given the latter, use $J_{x,y}(v,w)=4v^{1-r}$ on the dense open set to get a polynomial identity on the plane. In the other direction, start with an invariant Keller pair and substitute $x=v^r,\ y=w$. This sends

$$
(U,V,W)\longmapsto
\left(w^2,\ 4V_r(1+T+\cdots+T^{r-1}),\ w(2T^r-1)\right).
$$

The Jacobian gains the factor $rv^{r-1}$. This changes the pair. It does not prove that an arbitrarily given pair loses its poles when written in $v,w$.

Now set $v=Tw^{-2}$. The same primitive calculation on $T=0,1$ requires

$$
[w^{2r-1}]\int_0^1 T^{r-1}H(P,Q)\thinspace dT=0.
\qquad\text{(800)}
$$

The factor in the two-form is $cv^{r-1}w^{-2}=cT^{r-1}w^{-2r}$. At $T=0$ one has $v=0$, and at $T=1$ all the $V_i$ vanish. Both endpoints give polynomials in $w$, which is all the residue argument needs. In particular $w^{2r-1}$ cannot belong to $\mathbb C[P,Q]$ since it gives $1/r$ in this test. For example, the same $P=W,Q=-V/4$ that passed all of (714) becomes $P=w,Q=-V_r/4$. It fails (800) already with $H(P,Q)=P^{2r-1}$.

## Sources

### MasudaCover

Kayo Masuda and Masayoshi Miyanishi. [Affine pseudo-planes and cancellation problem](https://doi.org/10.1090/S0002-9947-05-04046-8). Transactions of the American Mathematical Society 357 (2005), 4867–4883. [Text](https://www.researchgate.net/publication/243080648_Affine_pseudo-planes_and_cancellation_problem), Definition 2.1(3), the convention before Lemma 2.2 and that lemma, pp. 4868–4870, and Lemma 2.6(1), (5)–(7), pp. 4873–4874.
