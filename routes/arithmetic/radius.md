# How far does an algebraic branch converge?

[Survey](../../README.md) · [Arithmetic and change of characteristic](../README.md#arithmetic-and-change-of-characteristic) · [Notation](../../guides/README.md) · [Sources](#sources)

A branch can stop when another sheet collides with it. A polynomial equation can also have a repeated root when two regular branches take the same value. In residue characteristic $p$ there is a third issue. Even a cover without branch points in an open disc can give an inverse series with smaller radius. The bound below controls this loss in terms of residue characteristic, cover degree and ramification above the center.

For example consider $Z^2=(T-a)^2(1+T)$, $a\ne-1$. The normalization has parameter $z=Z/(T-a)$ with $T=z^2-1$. At $T=a$ the two values of $Z$ coincide, yet both points on the normalization are unramified in characteristic zero. This matters when the function being expanded is chosen for its behavior at infinity.

## Three kinds of input

| Reference | Local input | Radius information |
| --- | --- | --- |
| [Kiehne, Theorem 1.1](#kiehne), attributed there to Brown, Dwork and Robba | In positive residue characteristic, degree $n<p$, convergent integral coefficients, nonvanishing leading coefficient and simple roots on the punctured disc | Puiseux convergence on the unit disc. Theorem 1.2 gives a variant with generalized resultants. |
| [Dwork, Theorem D–R](#dworkpuiseux) | Complete discretely valued field of characteristic zero, the splitting field at most tamely ramified for the Gauss valuation, zeros of the discriminant and leading coefficient excluded from the punctured disc | Unit radius as a lower bound in the base variable. |
| [Veneziano and Zannier, Proposition 3.2](#vzdisc) | For an irreducible equation $Q(u,Z)=0$, exactly $\deg_Z Q$ distinct local analytic solutions at every point of the punctured disc, tameness and separable residue extensions for the factors over the Gauss completion | After the pole and fractional power are accounted for, the remaining series has radius at least one. Distinct germs may share a value. |
| [Bilu and Borichev, Theorem 4.4](#bilubor) | A separable polynomial equation in the dependent variable. Use the least modulus $\sigma$ of a nonzero root of its resultant with its derivative. We use $\sigma=+\infty$ for an empty set. | For an ordinary series the lower bound is $\sigma$ when $n<p$, including the complex case in their convention, and $\sigma/(np^{1/(p-1)})$ for $p\le n$. |

The last source attributes the small-prime estimate to Dwork and van der Poorten. The comparison here uses the actual statements in the table. We have not established priority for the estimate below.

## A bound from the cover

**[Q0077](../../cases/Q0077.md), Lemma 386.** Let $k$ be a complete algebraically closed field of characteristic zero with a nontrivial nonarchimedean absolute value. Let $p$ be its residue characteristic, with $|p|=p^{-1}$ if $p>0$. On a smooth connected projective curve over $k$ take a degree $n$ morphism $T:Y\to\mathbb P^1$ and $f\in k(Y)$ regular above all finite values. At an unramified point over zero take its expansion in $T$. Suppose there are no branch values in $0<|T|<\delta$, and let $e_0$ be the lcm of ramification indices of **all** points over zero. Then its radius satisfies

$$
\begin{aligned}
R&\ge c(p,n)^{e_0}\delta,\\
c(p,n)&=
\begin{cases}
1 & p=0\ \text{or}\ p>n,\\
p^{-\lfloor\log_p n\rfloor-1/(p-1)} & 0\lt p\le n.
\end{cases}
\end{aligned}
\qquad\text{(1096)}
$$

Over $\mathbb C$ the bound is $\delta$ by continuation. The loop generating the fundamental group of the punctured disc fixes the chosen sheet. For nonarchimedean $k$, the power of $p$ in the denominator before the factorial loss is at most $n$. A center with $e_0>1$ costs a separate power in (1096). The bound does not uniformly improve every row of the table.

### Degree and residue degree

First suppose the cover unramified over the entire disc. Take $0<r=|s|<\delta$ and $w=T/s$. Complete $k(T)$ in the unit Gauss norm for $w$ and call the resulting field $K_r$. For each field factor $E$ of $k(Y)\otimes_{k(T)}K_r$ write $m=[E:K_r]$. Then

$$
m=[\widetilde E:\widetilde k(\bar w)].
$$

Here a tilde denotes the residue field. The Gauss valuation on $k(T)$ has no transcendence defect since the residue extension has transcendence degree one and the value group stays the same. By [Kuhlmann, Theorem 1.1](#kuhlstable), $k(T)$ is defectless since $k$ is algebraically closed. Thus for a finite extension its degree equals the sum of ramification index times residue degree over all prolongations.

**Passage to the completion.** Here is a direct argument in our characteristic-zero setting. Take a primitive element of $E$ and approximate its monic minimal polynomial by one of the same degree over $k(T)$. Hensel's lemma in $E$ gives a root $\theta_0$ arbitrarily close to the original simple root. By Krasner's lemma $K_r(\theta_0)=E$. The approximating polynomial is irreducible over $K_r$, hence over $k(T)$, and the valuation has only one prolongation to $k(T)(\theta_0)$. Indeed all its roots are conjugate over the complete field, and every prolongation is obtained by embedding into an algebraic closure of the completion. By density the value group and residue field agree with those of $E$. The original value group is divisible and admits no proper finite-index enlargement in an ordered group. The degree formula gives the assertion.

This distinction is useful for citations. The [generalized stability paper, p. 29](#kuhlstable), invokes a completion result. Theorem 5.2 of the [cited preprint](#kuhlclass) explicitly assumes positive **field** characteristic, which differs from the mixed characteristic considered here. Its [subsequent correction](#kuhlerr) concerns a different lemma.

### The derivative bound

The finite residue extension is simple even if inseparable. In characteristic $p>0$ the field $\widetilde E$ has degree $p$ over its $p$-th powers by comparing degrees with the rational function field in $\bar w$ over the perfect field $\widetilde k$. Choose a residue element separating the distinct embeddings and outside $\widetilde E^p$. The forbidden sets are finitely many proper linear subspaces over the infinite constant field. The remaining extension after adjoining the element is purely inseparable by the embeddings, and separable because its differential generates the space of differentials over $\widetilde k$. In residue characteristic zero apply the ordinary primitive element theorem.

Choose a nonzero primitive residue element and lift it to $\theta$ of norm one. Then $1,\theta,\dots,\theta^{m-1}$ form an orthonormal basis of $E$ over $K_r$. Divide a linear combination by a coefficient of largest norm and reduce. Linear independence of the residue classes precludes cancellation. The monic minimal polynomial $G$ of $\theta$ has integral coefficients and $|G'(\theta)|\ge|m|$ by the leading term and orthonormality. On $K_r$ the derivation $\partial=d/dT$ has norm at most $1/r$ by the quotient rule and continuity. Differentiate $G(\theta)=0$, then expand arbitrary elements in the basis. This gives

$$
|\partial f|\le (r|m|)^{-1}|f|,\qquad
|f_j|\le (r|m|)^{-j}|j!|^{-1}|f|,\qquad f_j=\partial^jf/j!.
\qquad\text{(1097)}
$$

If $|m|=1$ we can remove the factorial loss. Substitution $T\mapsto T+sZ$ sends the unit ball of $K_r$ to integral series in $Z$. For a rational function normalize the denominator to norm one, invert its expansion with unit constant term and then pass to the completion coefficient by coefficient. Expand the coefficients of $G$ this way. With initial root $\theta$, all higher coefficients of a lifted root are integral since $G'(\theta)$ is a unit. The basis gives integral expansions of the entire unit ball of $E$. Uniqueness of the Taylor homomorphism on a separable extension identifies coefficient $j$ with $s^j f_j$. For $f\ne0$ choose a **constant** $b\in k^\times$ with $|b|=|f|$, possible since the value group has not changed. Applying the integral estimate to $f/b$ gives $|f_j|\le r^{-j}|f|$. Dividing by a basis coefficient in $K_r$ would also differentiate that coefficient.

### From the generic norm to a specified point

The $f_j$ are regular throughout the inverse image of the disc since the morphism there is étale. The coefficients of the characteristic polynomial of multiplication by $f_j$ over $k(T)$ are rational with no pole on the disc, by integrality at each finite point there. If $|f_j|\le M_j$ on every Gauss factor, the coefficient of degree $n-i$ has Gauss norm at most $M_j^i$ by symmetric functions. Its absolute value at zero is at most this norm. The specialized monic equation gives $|f_j|\le M_j$ at our chosen point, where the value is the $j$-th series coefficient.

Use the largest of the finitely many norms of $f$ at this $r$. When $p\le n$ is positive, each $|m|$ is at least $p^{-\lfloor\log_p n\rfloor}$. Use (1097) and $\lim_j|j!|^{1/j}=p^{-1/(p-1)}$. Otherwise use the integral Taylor estimate. Let $r$ increase to $\delta$. The values $r$ are dense by divisibility and nontriviality.

If other sheets ramify at zero, set $T=U^{e_0}$ and normalize. In the completed local rings a uniformizer to the ramification index gives $T$ after absorbing a unit, possible in characteristic zero. The pullback is now unramified above zero. On the component containing our branch the degree is at most $n$, the disc has radius $\delta^{1/e_0}$ and the series has radius $R^{1/e_0}$. This proves (1096).

**Sharp examples.** Put $T=u^{p^h}-1$, $f=u$, $u(0)=1$, $h\ge1$. The only finite branch value is $-1$, so take $\delta=1$ and $e_0=1$. The absolute value of the binomial coefficient of index $j$ is $p^{hj}/|j!|$. Equality follows for all these degrees. [Veneziano and Zannier, Remark 3.3 and §4.3](#vzdisc), already discuss $h=1$ and attribute the example to Dwork and Robba. The example concerns covers alone.

## The finite places in the product bound

Use [the number-field setup and Hankel determinants](arithmetic.md#a-bound-using-branch-values) for a noninvertible pair $F$ with determinant one. Allow general coefficients and a point $a$ over the number field $K$. With $T=Q-Q(a)$ on the completed component of $P=P(a)$, let $A$ consist of the nonzero finite branch values for $n>1$. For $n=1$ use the union of finite poles of the inverse coordinates in $T$. In this case zero is regular, and absence of such poles would give a polynomial lift of a line, excluded by [Chau, Lemma 1(iii)](arithmetic.md#chaugaussian). Set $b=\lvert A\rvert$, $\delta_v=\min_{\alpha\in A}|\alpha|_v$, with the normalized local weights $w_v$ of the linked chapter. For finite $v$ put

$$
\begin{aligned}
m_v&=c(p_v,n)^{e_0}\delta_v,\\
M_v&=\begin{cases}
\max(1,m_v)&F,a\text{ integral at }v,\\
m_v&\text{otherwise}.
\end{cases}
\end{aligned}
\qquad\text{(1102)}
$$

Only finitely many factors differ from one. **[Q0077](../../cases/Q0077.md), Theorem 389** gives

$$
\prod_{v\mid\infty}\delta_v^{w_v}
\prod_{v\nmid\infty} M_v^{w_v}
\ \le\space
\begin{cases}
4^{-1/b}& n>1,\\
1&n=1 .
\end{cases}
\qquad\text{(1103)}
$$

For $n=1$ the common radius of the two rational inverse coordinates is exactly $\delta_v$. At integral data the inverse coefficients are integral by solving in each degree, hence $M_v=\delta_v$ also there. Apply the product formula to any one pole value in a splitting field. The minimum at each place is invariant under changing the prolongation.

For $n>1$ use a primitive element regular above finite values. Since it is regular on the affine component it is polynomial in the input coordinates over $K$. At each integral place its inverse series has radius at least one, allowing a fixed denominator, and the coefficients are integral outside a finite set of places. Together with (1096) the radius is at least $M_v$. For each $0<r<M_v$ bound coefficient $j$ by $C_r r^{-j}$. In $H_l=\det(a_{i+j})_{0\le i,j<l}$ the sum of the indices of every product is $l(l-1)$, so

$$
\limsup_l |H_l|_v^{1/l^2}\le M_v^{-1}.
\qquad\text{(1104)}
$$

Combine the [archimedean estimate](arithmetic.md#a-bound-using-branch-values) $4^{-1/b}/\delta_v$ with the product formula along the infinitely many nonzero determinants. The omitted finite places have integral determinants and $M_v=1$. This proves (1103) even on a special fiber. The inequality allows equality.

## Sources

### Kiehne

Ursel Kiehne. [Zeros of polynomials over valued fields](https://gdz.p.sub.uni-goettingen.de/download/pdf/PPN243919689_0305/LOG_0006.pdf#page=4). Journal für die reine und angewandte Mathematik 305 (1979), 37–59, §1, Theorems 1.1–1.2, pp. 39–40. [DOI](https://doi.org/10.1515/crll.1979.305.37).

### DworkPuiseux

Bernard M. Dwork. [Puiseux expansions](https://www.numdam.org/item/GAU_1982-1983__10_2_A1_0/). Groupe d'étude d'analyse ultramétrique 10 (1982–1983), no. 2, talk 14, 11 April 1983. Question I and Theorem D–R under H1 and H2, pp. 14-01 to 14-02.

### VZDisc

Francesco Veneziano and Umberto Zannier. [On the Disk of Convergence of Algebraic Power Series](https://arxiv.org/abs/2512.00452v1). Version 1, 29 November 2025, example and Corollary 1.2, pp. 2–3, Proposition 3.2 and Remark 3.3, p. 9, Remark 3.5, p. 11, and §4.3, p. 13.

### BiluBor

Yuri Bilu and Alexander Borichev. [Remarks on Eisenstein](https://arxiv.org/abs/1112.2290v2). Version 2, 21 December 2011, Theorem 4.4, p. 8. We use its theorem statement for comparison and leave the original small-prime argument cited there unchecked.

### KuhlStable

Franz-Viktor Kuhlmann. [Elimination of Ramification I: The Generalized Stability Theorem](https://arxiv.org/abs/1003.5678v1). Version 1, 29 March 2010, Theorem 1.1 on p. 2 and the end of its proof on p. 29, with reference K6 on p. 31.

### KuhlClass

Franz-Viktor Kuhlmann. [A classification of Artin-Schreier defect extensions and a characterization of defectless fields](https://arxiv.org/abs/1003.5639v1). Version 1, 29 March 2010, Theorem 5.2, pp. 47–48. The arXiv record has a singular title and the PDF uses “characterizations”.

### KuhlErr

Franz-Viktor Kuhlmann. [Correction and notes to the paper “A classification of Artin-Schreier defect extensions and characterizations of defectless fields”](https://arxiv.org/abs/1812.01836v1). Version 1, 5 December 2018, pp. 1–2 on Lemma 4.12.
