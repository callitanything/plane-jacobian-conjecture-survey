# What iteration can detect on an escaping leaf

[Survey](../../README.md) · [Global analysis](../README.md#global-analysis) · [Notation](../../guides/README.md) · [Sources](#sources)

Iteration raises two different questions about a complex polynomial map with constant nonzero Jacobian. How does its **image** change? How many points on one escaping leaf can eventually have the **same** image?

[Peretz, Chau, Gutierrez and Campbell, Theorem 1 and Corollary 3](#iteratedimages), answer the first question. The nested images stabilize at an open, simply connected, cofinite subset of the plane. Their Theorem 2 makes JC(2) equivalent to injectivity on every cofinite subset mapped onto itself. Surjectivity on the stable image is automatic. The missing step is injectivity.

For Hénon automorphisms [Hubbard and Oberste-Vorth, Theorem 7.2](#hov), identify leaves with $\mathbb C$ and prove density on their levels. The intermediate cover in [Bonnot, Radu and Tanase, Theorem 1.5](#brt), gives a particularly useful comparison. For $H=(P(x)-ay,x)$ with $P$ monic centered of degree $d$ and $a\ne0$, the lift has the form

$$
(\zeta,w)\longmapsto(\zeta^d,(a/d)w+Q(\zeta)).
$$

The $d$ choices of a root on this cover do not count inverse images in the original plane. Indeed the plane map is an automorphism. Theorem 1.4 there even gives quartic maps with different Jacobian determinants and biholomorphic escaping sets. We follow [Q0083](../../cases/Q0083.md) to see where the geometric degree of a Keller map actually enters.

## Choosing the map to iterate

Let $N$ be the geometric degree. Change input and output coordinates linearly, write the map as $(P,Q)$ and apply a polynomial shear on the target. Iterate the **resulting** map

$$
\begin{gathered}
G=(P+Q^k,Q),\quad m=\deg Q,\quad
d=km>\max(N,\deg P),\quad k\ge2,\quad m\mid k. \\
\text{(1179)}
\end{gathered}
$$

These changes preserve geometric degree and invertibility. They need not be conjugations.

**Lemma 423.** Choose $Q$ nonvanishing as a linear projection on all directions at infinity of the original nonproper value set. Choose the input direction $q=[1:0:0]$ off its inverse image at infinity and away from the zeros of $Q_m$. Normalize $Q_m(1,0)=1$. Then the nonproper value set $\Gamma$ of $G$ has all its ends in the direction $q$, with $|y|\to\infty$, $x/y^k\to1$. Indeed the original first output was $O(|Q|)$ there. Also $q$ avoids the closure of $G^{-1}\Gamma$.

Write $s=y/x,t=1/x$ near $q$. In local coordinates $(1/z,w/z^2)$ we have

$$
\begin{aligned}
dx\wedge dy&=d\log z\wedge dw,\\
G(z,w)&=(z^d,Aw+h(z)),\qquad A=J(G)/d,\quad h(z)=O(z^{d+m}).
\end{aligned}
\qquad\text{(1180)}
$$

Here $d\log z$ denotes the differential $dz/z$ and $h$ is meromorphic at infinity. In fact $s'=O(t^{d-m})$ and $t'=t^d U(s,t)$, where $U(0,0)=1$. On a small invariant polydisc let

$$
\tau=t\exp\left(\sum_{j\ge0}d^{-j-1}(\log U)\circ G^j\right)
$$

with $\log U(0,0)=0$. Uniform convergence gives $\tau\circ G=\tau^d$. Write the area form as $\tau^{-3}V_0(s,\tau)ds\wedge d\tau$ with $V_0(0,0)=1$. Set $z=1/\tau$ and $w=\tau^{-2}\int_0^s V_0(\sigma,\tau)d\sigma$. Pullback of the form determines $\partial_w(w\circ G)=A$. Evaluation at $s=0$ bounds $h$. Compare [Favre and Jonsson, Theorem 3.1(b)](#favredyn), for local forms on a compactification under hypotheses on the dynamical degrees and eigenvaluation. The chart here is obtained directly after (1179).

For $\varepsilon>0$ small and $R$ large put

$$
V=\lbrace|z|>R,\ |w|<\varepsilon|z|^2\rbrace,\qquad D(c)=V\cap\lbrace z=c\rbrace.
$$

Then $G(V)\subset V$, with the bound on the second coordinate improved by a factor of four, and $G(V)\cap\Gamma=\varnothing$. For some $\delta>0$ small and $M$ large there is an invariant region

$$
T=\lbrace|y|>M,\ |x/y^k-1|<\delta\rbrace\subset V
$$

on which $G$ is injective. Both the ends of $\Gamma$ and all sufficiently distant points of $G(V)$ lie in $T$, since $|Q|$ is comparable to $|x|^m$ in $V$. On $T$, $|Q|$ is comparable to $|y|^d$.

For injectivity, suppose two distinct sequences with equal images satisfy $|y_i|\to\infty$, $x_i/y_i^k\to1$. After passing to a subsequence $z_2=\eta z_1$ with $\eta^d=1$. Since $Q_i\sim x_i^m$ and $z_i\sim x_i$, one gets $\eta^m=1$. Also $w_i\sim x_i y_i$, so

$$
A(w_2-w_1)=h(z_1)-h(\eta z_1)=O(|z_1|^{1+1/k}).
$$

The Laurent powers are integers. Thus the right side is $O(|z_1|)$, so $w_2/w_1\to1$ and $y_2/y_1\to\eta^{-1}$. This gives $\eta^{k+1}=1$. Since $m\mid k$ we get $\eta=1$, and the chart separates the points, a contradiction.

## Why a single disc sees the whole cover

Put $B_n=\bigcup_{j=0}^{n-1}G^j(\Gamma)$. The images are closed algebraic curves when $\Gamma$ is nonempty, since each iterate restricted to $\Gamma$ is proper by its behavior on the ends. Outside $B_n$ the iterate $G^n$ is a cover of degree $N^n$, by taking one inverse image at a time.

**Lemma 424.** There is a single $B>R$ such that for every $n\ge1$ and $|c|>B^{d^n}$ the punctured disc induces a surjection

$$
\pi_1(D(c)\setminus B_n)\longrightarrow\pi_1(\mathbb C^2\setminus B_n).
\qquad\text{(1183)}
$$

Every intersection is transverse, smooth on $B_n$ and in $|w|<\varepsilon|c|^2/4$, with a unique representation $G^j(a)$, $a\in\Gamma$, $0\le j<n$. The full inverse image $(G^n)^{-1}D(c)$ is connected.

Indeed at an intersection,

$$
d^n\log B<\log|c|\le\log^+\Vert G^j a\Vert+C
\le d^j(\log^+\Vert a\Vert+C').
$$

Thus the original points $a$ are uniformly far out on smooth ends where $z$ is a local coordinate, being meromorphic with a pole on each normalized end. The identity $z\circ G^j=z^{d^j}$ gives transversality. Trace equal images back inside $T$. Different depths would give a point in $\Gamma\cap G(V)$, and equal depths would give the same starting point. This also gives smoothness since $G$ is locally biholomorphic and the restrictions are proper. The direction of $\Gamma$ and the improved bound for $G(V)$ give the claimed location.

For fixed $n$ the punctures move without collision or crossing the boundary as $c$ varies in this range. In the normalized disc coordinate $w/c^2$ use local isotopies moving the punctures. The image of the fundamental group is unchanged up to conjugacy. At arbitrarily large $|c|$ use smaller discs

$$
(1-\lambda)z+\lambda x=c,\qquad |s|<\rho,\qquad 0\le\lambda\le1.
$$

For small fixed $\rho$, the disc at $\lambda=0$ fits inside $D(c)$. The reciprocal of the left side and $s$ give local coordinates at $q$ uniformly in $\lambda$. Along every end the leading pole term is independent of $\lambda$ since $z/x\to1$. Thus punctures remain transverse and interior for sufficiently large $|c|$ with $n$ now fixed. At $\lambda=1$ the disc contains every intersection with $x=c$. Projection of $B_n$ to $x$ is finite, so this line gives the surjection by the [monic projection argument](../polynomials/paths.md#choosing-the-endpoints). This proves (1183). The inverse image of the ambient complement is a connected Zariski open subset, so the monodromy over the disc is transitive. Restoring the existing points above the punctures preserves connectedness by the local inverse theorem.

For a noninvertible map these same discs see [the entire iterated wreath product](iteration.md).

Compare [Jelonek, Theorem 1.1](#jelspheres), on inverse images of large balls and spheres. Here the disc sits in a particular analytic coordinate and the constant $B$ must work for **all** iterates.

## Time on the leaf

On $\mathcal U=\bigcup_{n\ge0}G^{-n}V$ define, wherever $G^n$ lands in $V$,

$$
g=d^{-n}\log|z\circ G^n|,\qquad
\alpha=d^{-n}(G^n)^\ast(dz/z).
\qquad\text{(1185)}
$$

The expressions agree on overlaps, $\alpha$ is closed and nowhere zero, and $\mathop{\mathrm{Re}}\nolimits\alpha=dg$. A leaf $L$ is a maximal connected integral curve of $\ker\alpha$ with its intrinsic topology. Its time form is the restriction of any local $\beta$ satisfying $\alpha\wedge\beta=dx\wedge dy$.

**Theorem 425.** This form has a global holomorphic primitive $W$ with nowhere vanishing derivative. Every leaf is parabolic in the sense that each subharmonic function bounded above is constant. This is the [Liouville property of Bost, §2.1.2](../arithmetic/reductions.md#bostleaves) in dimension one.

Fix $p\in L$. For all sufficiently large $n$ let $(b_n,w_n)$ be the chart coordinates of $G^n p$. Take the component $L_n$ through $p$ of $(G^n)^{-1}D(b_n)$. These increase and exhaust $L$, since a compact path in the leaf eventually lies in one $G^{-n}V$, where $z\circ G^n$ is constant along it. Set

$$
W|_{L_n}=A^{-n}(w\circ G^n-w_n),\qquad
\Delta_n=\lbrace\xi:|A^n\xi+w_n|<\varepsilon|b_n|^2\rbrace.
$$

The formulas agree by (1180). Locally the extension satisfies $\alpha\wedge dW=dx\wedge dy$. The discs $\Delta_n$ increase, and $w_n/b_n^2\to0$ gives, for large $n$,

$$
\lbrace|\xi|\le r_n\rbrace\subset\Delta_n,\quad r_n=\tfrac12\varepsilon |A|^{-n}|b_n|^2,\quad
\log r_n=2d^n g(p)+O(n+1).
\qquad\text{(1187)}
$$

**Completing a finite stage.** Even without the height bound of Lemma 424, $D(b_n)$ meets $B_n$ in finitely many points. Extend $g$ by zero off $\mathcal U$. It is continuous there because

$$
g(u)=\lim_j d^{-j}\log^+\Vert G^j u\Vert.
$$

Indeed outside $\mathcal U$ use $\Vert G u\Vert\le C(1+\Vert u\Vert)^m$ whenever $G u\notin V$. A distant image outside the cone has second coordinate comparable in size to the image. The normalized logarithms with a suitable constant times $d^{-j}$ added are decreasing, giving upper semicontinuity and hence continuity at zeros. On each normalized component of $B_n$, the function is harmonic where positive and tends to infinity at the ends. It cannot be constant and positive on an open subset, since it would then have this value on a whole connected component of its positive set, also closed by continuity. Apply this to a disc slightly larger than the closed chart disc, whose image under $G$ is still in $V$ by the improved bound and compactness. No common component is possible.

After deleting the finitely many corresponding values and their preimages, $L_n$ is a connected cover of the punctured $\Delta_n$ with at most $N^n$ sheets. Fill in each punctured-disc cover by the local power map, restoring any existing center. This adds finitely many points to $L_n$ to make a finite branched cover of $\Delta_n$.

**Energy estimate.** For compact $K\subset L$ fix $M_0>1+\sup_K |W|$. Pull back the cutoff equal to one inside radius $M_0$, zero outside $r_n$ and linear in log radius between. On the completion its Dirichlet energy is at most

$$
\frac{2\pi N^n}{\log(r_n/M_0)}\longrightarrow0
\qquad\text{(1188)}
$$

by conformal invariance and $N<d$. Cut off also around each added point with disjoint tiny logarithmic cutoffs missing $K$ and total energy less than $1/n$. Multiplying the cutoffs and extending by zero yields compactly supported $\chi_n$ equal to one near $K$ with energy tending to zero. Exponentiating after subtracting an upper bound reduces the subharmonic test to $0\le u\le1$. Integration by parts with $\chi_n^2 u$ gives

$$
\int\chi_n^2|\nabla u|^2\le4\int u^2|\nabla\chi_n|^2 .
$$

For nonsmooth $u$ first convolve locally and use the estimate with a fixed smaller cutoff to obtain local Sobolev regularity by weak compactness. Approximate the nonnegative test function by nonnegative smooth functions using a partition of unity and convolution. Thus the gradient vanishes on every compact set. The subharmonic representative is constant by the mean value limit.

## High leaves and eventual coincidences

**Theorem 426.** Increase $B$ so there are no omitted values at height $g>\log B$ and a point of $V$ at such height maps into $T$. Only finitely many values are omitted, since the pullback of the equation of each nonproper value curve is nonconstant and its zero set maps to a constructible dense subset of that curve by quasi-finiteness. On a leaf at this height the following hold.

* $L$ is dense in its level of $g$.
* $W$ is onto and $W(u)=W(v)$ if and only if $G^n u=G^n v$ for some $n$. For $N=1$ it is biholomorphic. For $N>1$ every value has countably infinitely many inverse images.
* Over any bounded open disc the inverse image consists of one part admitting a finite completion to a possibly disconnected finite branched cover and disjoint discs each mapping biholomorphically. The latter are countably infinite in number if $N>1$. Off a closed discrete subset the map is a covering, and each loop moves only finitely many sheets.

Here Lemma 424 makes $L_n$ the **full** inverse image. For any other point at the same height, take a common iterate landing in $V$. Its $z$ has the same modulus as the chosen one. Approximate its argument by multiplying the chosen coordinate by roots of unity of orders $d^j$ and lift back by a local inverse. This proves density.

Over a point of $D(b_n)$ inverse images can encounter $\Gamma$ at only one depth by uniqueness in Lemma 424. Even there at least one preimage remains by height. At other steps all $N$ remain. Thus there are at least $N^{n-1}$ preimages. Use (1187) for surjectivity and countability, and compare two points in a common $L_n$ for eventual equality.

For a bounded disc $D\subset\Delta_n$ let $Y_r(\xi)$ be the point with coordinates $(b_r,A^r\xi+w_r)$ for $r\ge n$. We have $GY_r=Y_{r+1}$, and $Y_r(D)\subset T$ for $r\ge n+1$. For these $r$ the disc $Y_{r+1}$ avoids $\Gamma$ and has $N$ lifts. Any lift other than $Y_r$ avoids $B_r$. Otherwise it meets $G^j(a)$ for $j<r$, $a\in\Gamma$, and the growth estimate in Lemma 424 puts $a$ in $T$. Injectivity on $T$ forces the lift to meet $Y_r$, impossible. Thus passage from $L_r$ to $L_{r+1}$ adds $(N-1)N^r$ disjoint discs over $D$. Complete the initial part in $L_{n+1}$ as above. Each bounded disc contains only finitely many possible failures of covering and only the finite part can contribute to a loop's permutation.

## What needs both plane coordinates?

**Corollary 429.** For $r\ge2$ the following bound is uniform in the time value $\xi$ on a high leaf. The graph $u\mapsto(W(u),u)$ is a proper holomorphic embedding into $\mathbb C^3$.

$$
\lvert \lbrace u\in L:W(u)=\xi,\ \Vert u\Vert\le r\rbrace\rvert
\le C(1+\log r)^{\log N/\log k}.
\qquad\text{(1189)}
$$

If $m=1$, take affine coordinates $(t,Q)$ on the source alone. The constant Jacobian gives $P=at+f(Q)$ with $a\ne0$. Thus $N=1$ and the assertions follow from the biholomorphic time. No conjugacy to a triangular map is needed. Otherwise the bound on growth while outside $V$ gives for the first entry time $e\ge1$

$$
d^{e-1}\log B\lt g(G^{e-1}u)\le C' m^{e-1}(1+\log^+\Vert u\Vert).
$$

Use $g\le \log^+\Vert\cdot\Vert+O(1)$. Thus every point of norm at most $r$ on the leaf has entered $V$ by a common stage $s\le C''+\log(1+\log r)/\log k$. One step later it lies in $T$. Equal times force equal images by stage $s+1$ by eventual coincidence and injectivity on $T$. The bound $N^{s+1}$ holds even over special points by perturbing the common value using disjoint local inverse neighborhoods. This gives (1189).

For properness take a sequence whose times and plane coordinates converge. Increase $s$ to include the times and their limit in $\Delta_s$. Both $G^{s+1}u$ and $Y_{s+1}(W(u))$ lie in $T$ and eventually have the same iterate, hence agree. In the limit the same identity puts the limit point in $L_{s+1}$, and a local inverse gives convergence in the leaf topology. This proves properness. The graph is an injective immersion.

**Proposition 427, an abstract comparison.** For $1<N<d$ take sheets $0,1,\ldots$ and radii $R_n=\exp(d^n)$. Place distinct positive points $a_i$ in increasing order, in $(R_{n-1},R_n)$ for $N^{n-1}\le i<N^n$. Use meridians from zero via the upper half-plane acting by $(0,i)$. They freely generate by exhaustion, and transitivity gives a connected covering of the punctured plane. Restore the centers of the unmoved sheets over each $a_i$, leaving the exchanged pair punctured. The result is a locally biholomorphic surjection with infinitely many points over every value.

Over $|W|<R_n$ the component through sheet zero has degree $N^n$ off the punctures and the rest are plain discs. These components exhaust the surface by lifting bounded paths from a base point. The estimate (1188) applies again with outer radius $R_n/2$. Thus parabolicity, infinite fibers and the finite completion property on bounded discs are compatible. The example has no specified pair of plane coordinates undergoing the same polynomial dynamics. For a test using rational functions of those coordinates see [sums over a time fiber](timesums.md).

## Sources

### IteratedImages

Ronen Peretz, Nguyen Van Chau, Carlos Gutierrez and L. Andrew Campbell. [Iterated Images and the Plane Jacobian Conjecture](https://arxiv.org/abs/math/0411245v2). Version 2 (2005), §1, Theorem 1, Corollary 3 and Theorem 2, pp. 2–3.

### HOV

John H. Hubbard and Ralph W. Oberste-Vorth. [Hénon mappings in the complex domain I: the global topology of dynamical space](https://www.numdam.org/item/PMIHES_1994__79__5_0/). Publications Mathématiques de l'IHÉS 79 (1994), §7, Theorem 7.2, pp. 32–34.

### BRT

Sylvain Bonnot, Remus Radu and Raluca Tanase. [Hénon mappings with biholomorphic escaping sets](https://link.springer.com/content/pdf/10.1186/s40627-017-0010-9.pdf#page=3). Complex Analysis and its Synergies 3 (2017), article 3, Theorems 1.4 and 1.5, pp. 2–3.

### FavreDyn

Charles Favre and Mattias Jonsson. [Dynamical compactifications of ℂ²](https://annals.math.princeton.edu/2011/173-1/p06). Annals of Mathematics 173 (2011), §3, Theorem 3.1, especially part (b), p. 222. The hypotheses include a nondivisorial eigenvaluation and $\lambda_2<\lambda_1^2$.

### JelSpheres

Zbigniew Jelonek. [On the preimage of a sphere by a polynomial mapping](https://doi.org/10.1007/s00229-020-01239-6). Manuscripta Mathematica (2021), Theorem 1.1, p. 272. The theorem uses an irreducible complex affine source of dimension greater than one and a semialgebraic norm.
