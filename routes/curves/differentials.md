# What the poles say about a holomorphic differential

[Survey](../../README.md) · [Curves and infinity](../README.md#curves-and-infinity) · [Notation](../../guides/README.md) · [Sources](#sources)

The [argument for a fixed component](genus.md) rules out a genus-zero intermediate curve. What can a differential on a positive genus curve tell us about the affine plane? The argument of [Q0030](../../cases/Q0030.md) uses adjunction to produce a space of polynomials on the plane whose dimension equals the genus of the intermediate curve and whose elements represent its regular differentials. An area estimate at each pole bounds its coefficients. For an elliptic curve a period estimate determines the **exact** degree of the first coefficient.

## Relative forms and the choice of model

For a fibration $f:S\to B$ of a smooth projective surface over a smooth curve, the relative canonical bundle is $\omega_f=\omega_S\otimes f^\ast\omega_B^{-1}$. Its direct image is the Hodge bundle in [Bieri, §3](#bieri). Bieri assumes fiber genus at least two there. We only borrow the terminology. Estimates on its degree often use a relatively minimal or semistable model. The question here is more local. We want the coefficients of individual differentials at points of a specified cover of a line.

* An elliptic curve over the base function field comes with a rational point. The poles below supply points. [Schütt and Shioda, §§2–3](#ellipticsurfaces) identify points of the generic curve with sections. Their elliptic surface is relatively minimal. With the conventions in §3.3 their Theorem 6.8 expresses its canonical bundle as a pullback and Corollary 6.9 gives the self-intersection of a section as $-\chi(\mathcal O_S)$. The resolution used below can still contain exceptional curves in fibers.
* In a family of stable curves obtained by plumbing nodes, periods can have logarithmic terms. [Hu and Norton, Theorem 4.2 and Corollary 4.6](#hunorton) describe the dependence on residues and intersections with the circles around the nodes. Below we only need a growth estimate in genus one. It will follow from positivity of the imaginary part of a period ratio on a half-plane, without constructing a stable model.
* For a general section of an ample system, compare [the public intermediate-field argument](fibers.md#sectiongenus) using adjunction. A fiber of a fixed projection has self-intersection zero. Vertical zero divisors are precisely what we still have to measure.

## A polynomial space on the plane

Keep the notation of [the preceding theorem](genus.md#statement-and-implications). In particular $J(P,Q)=c\ne0$ is constant, $z=P$, $q=Q$, $A=\mathbb C[x,y]$, $K=\mathbb C(z)$, and

$$
K(q)\subsetneq M\subseteq L=\mathbb C(x,y),\qquad
\gamma=\frac{\deg Q}{\deg P}=\frac ed,\qquad \gcd(e,d)=1,\quad d\ge2.
$$

The subtraction of a polynomial in $P$ from $Q$ has already been made if necessary. On the curve $C$ of $M/K$, write $p_i$ for the $k$ poles of $q$ and $b_i$ for their orders. Thus $\sum b_i=[M:K(q)]=N$. A pole order measured on a further cover may be larger.

**[Q0030](../../cases/Q0030.md), Theorem 110.** There is a complex vector space $V\subset M\cap A$ of dimension $g$, the genus of $C$. The map $H\mapsto H\thinspace dq$ sends a basis of $V$ to a basis of regular differentials over $K$. For $0\ne H\in V$ one has $\deg H\le\deg P-3$. In a formal local coordinate over $K$ with $q=t^{-b_i}$,

$$
\begin{aligned}
H\thinspace dq&=\sum_{j\ge1}a_{ij}(z)t^{j-1}\thinspace dt,\\
a_{ij}&\in\mathbb C[z],\qquad \deg a_{ij}<\gamma j/b_i.
\end{aligned}
\qquad\text{(253)}
$$

We use $\deg 0=-\infty$. Write $v_T(H)$ for the order of $H$ on an irreducible component $T$ of $P=\alpha$ in the plane. Each $T$ has a nonempty set $I(T)$ of pole indices, defined below. For $H\ne0$,

$$
\begin{aligned}
(z-\alpha)^{v_T(H)}&\mid a_{ij}(z) \quad(i\in I(T),\ j\ge1),\\
\sum_{i\in I(T)}
\left\lfloor\frac{b_i v_T(H)}{\gamma}\right\rfloor&\le 2g-2.
\end{aligned}
\qquad\text{(254)}
$$

### Why the forms are polynomial

Normalize $\mathbb P^1_z\times\mathbb P^1_q$ in $M$ and resolve to a smooth projective surface $S$ without changing the smooth locus. Write $F_a$ for the fiber divisor over $z=a$. A dominant rational map from $\mathbb P^2$ to $S$ pulls regular one-forms and two-forms back injectively by separability. They extend over the finitely many points of indeterminacy on $\mathbb P^2$ and therefore vanish. Hodge symmetry and Serre duality also give $H^1(S,\omega_S)=0$.

For general finite $a$, adjunction gives an isomorphism on the last two spaces of global sections in

$$
0\longrightarrow\omega_S\longrightarrow\omega_S(F_a)
\xrightarrow{\mathop{\mathrm{Res}}\nolimits}\omega_{F_a}\longrightarrow0.
$$

Write sections of $\omega_S(F_\infty)$ as $\Omega=H\thinspace dz\wedge dq$, $H\in M$. Dividing by $z-a$ gives sections of $\omega_S(F_a)$ with residue $H\thinspace dq$. This constructs $V$. Specialization to general $a$ precludes any nontrivial $K$-linear relation between the differentials of a basis.

Pull $\Omega$ back at the generic point of each affine divisor in the plane. The image has finite $z$, so $cH\thinspace dx\wedge dy$ is regular. Thus $H$ is polynomial. At the generic point of the line at infinity $\Omega/z$ pulls back regularly. The pole orders of $dx\wedge dy$ and $P$ there are $3$ and $\deg P$, giving the total degree bound.

### Why a single parameter works at a pole

Let $W$ be the normalization over finite $z$. On [the region (247)](genus.md#first-locate-the-branch-values) its cover splits into connected pieces of the form

$$
(z,t)\mapsto(z,t^{-b_i}),\quad
0<|t|\lt r_i(z)=D^{-1/b_i}(1+|z|)^{-\gamma/b_i}.
\qquad\text{(256)}
$$

Indeed its fundamental group downstairs is generated by one turn of $q$. The covering isomorphisms are holomorphic in local coordinates. Filling $t=0$ gives the actual normalization near **every** finite $z$. On a product of small disks in $z$ and $1/q$, take the closure of the graph of the isomorphism on the punctured product, equivalently its component of the finite fiber product. It maps finitely and birationally to each normal space, hence isomorphically to each. The resulting neighborhoods are smooth and unchanged on $S$.

To justify a formal coordinate over $K$, first take any uniformizer $u$ over $K$ at the rational pole and write $q=\beta(z)u^{-b_i}(1+O(u))$. Except at finitely many $z$ the value of $u/t$ at $t=0$ in (256) is single-valued holomorphic, and its $b_i$-th power equals $\beta$. It has at worst poles at the exceptions and at infinity and hence belongs to $K$. Expanding the remaining unit by the binomial series gives the matching $t\in K[[u]]$. This last step uses the completed local ring.

### Why the coefficient bound is strict

Expand $\Omega$ in (256) in the basis $t^{j-1}dz\wedge dt$. The coefficients $a_{ij}$ are entire. Near $F_\infty$ the form $\Omega/z$ is regular and has finite squared integral. In local coordinates the density of a two-form with coefficient $f$ is $|f|^2dA(z)dA(t)$, independent of coordinates. Orthogonality on each $t$ disk gives, for large $B$,

$$
\frac{\pi}{j}\int_{|z|>B}|a_{ij}(z)|^2r_i(z)^{2j}\frac{dA(z)}{|z|^2}<\infty .
\qquad\text{(257)}
$$

Orthogonality on the $z$ circles forces $\int_B^\infty R^{2l-2\gamma j/b_i-1}dR<\infty$ for each nonzero coefficient of $z^l$. Equality at $l=\gamma j/b_i$ gives logarithmic divergence. This proves (253).

### From a zero on the plane to a zero at a pole

Map $T$ to $W$ and take its image closure $T'$. The function $Q$ is nonconstant on $T$, so $T'$ is a component over $z=\alpha$ and maps finitely onto the $q$ sphere. Let $I(T)$ consist of the charts (256) in which $T'$ reaches $q=\infty$. The multiplicities of $T'$ and $T$ in their respective fibers are one, by the charts and the Keller condition. Thus the valuations agree on $M$.

The function $H$ is regular in these charts since $dq=-b_i t^{-b_i-1}dt$. Along $T'$ the same power of $z-\alpha$ divides the coefficient of $\Omega$, giving the divisibility in (254). By (253), for $j\le b_i v_T(H)/\gamma$ the coefficient is identically zero. Sum the resulting vanishing orders of $H\thinspace dq$ at the distinct poles and use the degree $2g-2$ of a canonical divisor. This proves (254). Different $T$ may have overlapping $I(T)$ on an intermediate cover.

## What changes in genus one

Suppose $g=1$, and take $0\ne H\in V$. It is nonconstant because $dq$ has poles. Since $H\thinspace dq$ has no zeros on $C$, each zero component $T$ of $H$ in the plane is vertical for $P$. Indeed a horizontal component would supply a zero on the generic affine fiber, where $Q$ is regular and its differential is nowhere zero. The right side of (254) vanishes. Thus for every such component we have

$$
b_i v_T(H)<\gamma\qquad (i\in I(T)).
\qquad\text{(255)}
$$

In particular **some $b_i<\gamma$**. Thus $\deg P>\deg Q$ forces $g\ge2$ (Corollary 111). The estimate at a specified pole is stronger than applying this degree comparison alone. When $\gamma<1$ the direction at infinity of the lines $P=\text{constant}$ already avoids the closure of the nonproperness set by its degree ratio.

### How many poles and which angles?

There are at least two poles. Otherwise (256) gives just one point above $q=\infty$ on every finite fiber of $W$, smooth there. Every component maps onto the $q$ sphere. Thus each fiber has one component, and for each $\alpha$ the order of $H$ must agree on all components of $P=\alpha$. Verticality and reducedness imply $H\in\mathbb C[P]$, impossible for a nonzero regular $H\thinspace dq$.

Consider the [capped outer surfaces](genus.md#the-contribution-from-each-outer-surface). The lifted rotation has tangent multiplier $\exp(-2\pi i\gamma/b_i)$ at $p_i$ by (256). A turn of the base with $q$ held fixed preserves $t$, and the rotation in $q$ supplies this multiplier.

* With a single outer piece, the sum of inner genera and the first Betti number of the gluing graph are divisible by $d\ge2$. So both vanish and the capped outer piece has genus one. An automorphism of order $h$ fixing a point multiplies a nowhere vanishing differential by a constant. The multiplier is therefore the same at every fixed point and has exact order $h$ by local linearization. The quotient has genus zero by Riemann–Hurwitz. In the sum $2h=\sum_j h(1-1/r_j)$ over branch values of the quotient, at least two indices $r_j$ equal $h$. After two such terms the remaining contribution is $2$ and each remaining term is at least $h/2$. Thus $h\le4$ and $k(h-1)\le2h$.
* With at least two outer pieces, [the graph estimate](genus.md#the-contribution-from-gluing) forces $r=d=2$, first Betti number one, and all pieces of genus zero. The sum $\sum_u(a_u-1)=2$ is a sum over even orbits. Two bivalent inner pieces are exchanged and every other inner vertex is a leaf. Connectivity forces each bivalent piece to join the two outer pieces. On each capped sphere the two cap centers corresponding to these connections are exchanged. A finite order Möbius transformation with an orbit of length two is an involution. Each sphere has two fixed points, with multiplier $-1$.

Consequently $d\mid h$ and there is a single $s$ coprime to $h$ with $1\le s<h$ and

$$
\frac{\gamma}{b_i}\equiv \frac{s}{h}\pmod{\mathbb Z}\qquad(1\le i\le k).
\qquad\text{(259)}
$$

The possibilities in Proposition 112 are $h=2$, $k\le4$, or $h=3$, $k\le3$, or $h=4$, $k=2$.

## Recovering an exact degree from a period

Theorem 113 ([Q0030](../../cases/Q0030.md)) gives, with an empty maximum taken as zero,

$$
\deg a_{i1}=\left\lfloor\frac{\gamma}{b_i}\right\rfloor
=\sum_{\alpha\in\mathbb C}
\max_{\substack{T\subset\lbrace P=\alpha\rbrace\\
i\in I(T)}}v_T(H).
\qquad\text{(260)}
$$

**At finite values.** In (256) the coefficient of $\Omega$ does not vanish on any general slice in genus one. Hence near each $(\alpha,0)$ it is a power $(z-\alpha)^\nu$ times a holomorphic unit. Its constant term in $t$ has that same order $\nu$. The component of $W_\alpha$ through this pole receives a component from the plane. Indeed the nonproperness set contains no line $z=\alpha$ by [its parametrizations](genus.md#first-locate-the-branch-values), so over a general point of the line the original cover surjects onto the intermediate one. Every relevant $T$ has $v_T(H)=\nu$ by the valuation comparison. This proves equality with the sum.

**At infinity.** Put $m_i=\deg a_{i1}$ and $u_i=\gamma/b_i-m_i>0$ by (253). On the outside of the fixed disks, make the change

$$
z=w^{-A_0},\qquad q=w^{-A_0\gamma}v,\qquad A_0=dN!.
\qquad\text{(261)}
$$

Over any sufficiently small neighborhood of a finite exterior $v$ the covering splits for $0<|w|\ll1$. Indeed the factor $d$ makes the rescaling single-valued and the remaining factorial kills the permutation of the sheets. This applies on each small $v$ disk meeting a collar across the boundary. The permutation killed by $N!$ is in the $w$ direction. The collar itself may have nontrivial covering monodromy around the circle. Here $H$ is holomorphic and nonzero on every sheet since $q$ is a local coordinate and $H\thinspace dq$ is nowhere zero. It extends meromorphically across $w=0$. After clearing denominators in its algebraic relation, multiplication by the leading coefficient gives a solution of a monic equation with holomorphic coefficients, hence a locally bounded function. It follows that $H$ is a power of $w$ times a holomorphic unit. The order is constant on each connected outer piece.

To measure the order near $p_i$ use $v=\xi^{-b_i}$, $t=w^{A_0\gamma/b_i}\xi$. A fixed sufficiently small $\xi$ disk works in (256). For $w\ne0$ the function $H/\xi^{b_i+1}$ is a holomorphic unit even at $\xi=0$. The same algebraicity argument gives meromorphic extension in $w$. At $\xi=0$ its value is

$$
-b_i^{-1}a_{i1}(w^{-A_0})\thinspace w^{A_0\gamma(b_i+1)/b_i}.
$$

Thus the exterior order of $H$ is $A_0(\gamma+u_i)$, and $u_i$ is common to the poles of a given outer piece. On compact sets of its finite $v$ part the fiber differential in the coordinate $v$ is $O(|z|^{-u_i})\thinspace dv$.

**An area test.** In the interior of each outer piece take a simple closed curve, avoiding the poles, that is nonseparating on the full curve. This is possible on the single genus-one piece. In the two-piece case a parallel to either connecting circle works because there is a second connection. Fix the projection of that cycle to the finite $v$ region once. Use homotopy lifting in (261) to follow this one path continuously in both angle and radius over an unwrapped sector of one turn, with $|z|$ sufficiently large. Its projected path is compact, so the estimate is uniform there. Thus the period $a(z)$ along the curve is $O(|z|^{-u_i})$.

Complete the cycle to an oriented homology basis and let $b(z)$ be the other period on the universal cover of $|z|>B$. Periods are holomorphic. Locally, integrating $\Omega$ on a cycle swept around the boundary of a small triangle gives the contour integral of its period times $dz$. This vanishes by Stokes on the chain swept over the triangle. Apply Morera's theorem. The Riemann bilinear relations give $a\ne0$, $\mathop{\mathrm{Im}}\nolimits(b/a)>0$ and

$$
\frac{\mathrm i}{2}\int_{F_z}(H\thinspace dq)\wedge\overline{H\thinspace dq}
=|a(z)|^2\mathop{\mathrm{Im}}\nolimits\big(b(z)/a(z)\big).
\qquad\text{(262)}
$$

With $z=B\exp(\zeta)$ the imaginary part is positive harmonic on the right half-plane. On $|\mathop{\mathrm{Im}}\nolimits\zeta|\le2\pi$ it grows at most linearly in $\mathop{\mathrm{Re}}\nolimits\zeta$ as the latter tends to infinity. Indeed for $s=(\zeta-1)/(\zeta+1)$ the upper Harnack factor $(1+|s|)/(1-|s|)$ is at most $|\zeta+1|^2/\mathop{\mathrm{Re}}\nolimits\zeta$.

If $u_i>1$, (262) is $O(|z|^{-2u_i}\log|z|)$, integrable against area on the base near infinity. By fiber integration $\Omega$ itself would then have finite squared integral on $S$. A meromorphic two-form with a pole diverges in a transverse disk at a general point of the pole divisor. Thus $\Omega$ would be regular, contradicting $H^0(S,\omega_S)=0$. We have $0<u_i\le1$, and (259) excludes equality. This proves (260).

## Which prime factors can be separated?

This part, Proposition 114, assumes $M=L$ and allows any positive genus. For a prime factor $f$ of $P-\alpha$ let $T=\lbrace f=0\rbrace$, and write $\nu_i(f)$ for its order on the generic curve at $p_i$. Put $\epsilon_i(T)=1$ if $i\in I(T)$ and zero otherwise. Whenever $p_i,p_j$ belong to the same outer piece,

$$
\frac{\gamma}{b_i}\nu_i(f)-\epsilon_i(T)
=\frac{\gamma}{b_j}\nu_j(f)-\epsilon_j(T).
\qquad\text{(263)}
$$

Indeed the components $T$ and $T'$ correspond bijectively in the full field by looking off the nonproperness set. In (256), away from $t=0$, the only possible divisor of $f$ is the given vertical component with multiplicity one. Thus

$$
f=t^{\nu_i(f)}(B_i(z)+O(t)),\qquad B_i(z)=\text{const}\cdot(z-\alpha)^{\epsilon_i(T)} .
$$

For the second assertion, division by $t^{\nu_i(f)}(z-\alpha)^{\epsilon_i(T)}$ gives a holomorphic unit. Its value at $t=0$ is rational in $z$ by the formal coordinate over $K$. As it is invertible at every finite point it is constant. Under (261) the same meromorphic extension and order comparison as above, applied to $f/\xi^{\nu_i(f)}$ near the pole, gives the common order $A_0(\gamma\nu_i(f)/b_i-\epsilon_i(T))$. This proves (263).

In genus one, $c_i=h\gamma/b_i$ is integral and coprime to $h$ by (259). Since $c_i b_i=(h/d)e$, we have $c_i\mid e$. If two poles on the same outer piece belong to different components at some $\alpha$, choose $T$ separating them. Now (263) implies $\gcd(c_i,c_j)\mid h$, hence $\gcd(c_i,c_j)=1$.

## A test for rational constructions

Set $\Phi(X)=X^3/3+X$, and write $a=\Phi'$. The rational pair

$$
Q=y/a(x),\qquad P=\Phi(x)+Q^2
\qquad\text{(264)}
$$

has $J(P,Q)=1$. For general $z=P$ the curve $Q^2=z-\Phi(x)$ is branched at three simple finite points and infinity, hence has genus one. Over $\mathbb C(P,Q)$ the field $\mathbb C(x,Q)$ has degree three. Thus a factorization $Q=f(s)$ of degree greater than one over $\mathbb C(P)$ would have to generate the whole field by $s$, contradicting genus one. This explains why checking the rational intermediate obstruction in **one** direction is insufficient for candidate constructions.

After the target change $(Q,P-Q^2)$ one sees $\Phi(x)$. If a rational input substitution $(X,Y)$ made the outputs $F,G$ polynomial in the original order, $\Phi(X)=F-G^2$ would make $X$ integral and hence polynomial. Then $J(F,G)=a(X)J(X,G)$ cannot be a nonzero constant. This last test works for any polynomial $\Phi$ of degree at least two.

## Sources

### Bieri

Maximilian Bieri. [On fibrations approaching the Arakelov equality](https://arxiv.org/abs/2010.11011v2). Version 2 (2020), §3, pp. 6–8. We use the definitions of the relative canonical sheaf and direct image. [Journal article](https://doi.org/10.1007/s00209-021-02847-y).

### EllipticSurfaces

Matthias Schütt and Tetsuji Shioda. [Elliptic Surfaces](https://arxiv.org/abs/0907.0298v3). Version 3 (2010), Definition 2.1 and the Weierstrass equations on pp. 3–4, Definition 3.1 and §3.3 on pp. 7–9, Theorem 6.8 and Corollaries 6.9 and 6.11 on pp. 26–27. For [the two nodes](../elliptic/nodes.md#from-the-diagram-to-the-lattice), see also §2.6, p. 5, Figure 4 and Table 1, pp. 13–14, Theorem 6.3 and Proposition 6.6, pp. 23–24, and §8.8, p. 41. The arXiv record spells the first surname Schuett.

### HuNorton

Xuntao Hu and Chaya Norton. [General Variational Formulas for Abelian Differentials](https://arxiv.org/abs/1706.05366v2). Version 2 (2018), Theorem 4.2 and (4.1) on pp. 22–23, Corollary 4.6 and (4.11) on pp. 28–29. This is a comparison of period problems.
