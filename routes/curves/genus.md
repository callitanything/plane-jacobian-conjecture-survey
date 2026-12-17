# A fixed component and intermediate curves of genus zero

[Survey](../../README.md) · [Curves and infinity](../README.md#curves-and-infinity) · [Notation](../../guides/README.md) · [Sources](#sources)

A complex plane Keller map is invertible if the general fiber of one specified component is rational. More generally, for a Keller pair $(P,Q)$ and a field $\mathbb C(P,Q)\subsetneq M\subseteq\mathbb C(x,y)$, the curve of $M/\mathbb C(P)$ has genus at least one. If every fiber of $P$ is irreducible, the genus is at least two. A fixed component, a general direction and an entire pencil have different hypotheses. See [the comparison of fiber hypotheses](fibers.md#read-the-quantifiers-first) and [the change between the two versions of Chau's announcement](fibers.md#which-version-says-what).

This chapter gives the project argument of [Q0029](../../cases/Q0029.md), Theorem 108 and Corollary 109. Its conclusion for one component would answer [Lê's Conjecture 3.2](fibers.md#lequestion) affirmatively. The assertion was already proposed in the literature. The argument below is presented for scrutiny, with no claim of priority. It does not require the later genus-one analysis.

## Statement and implications

Suppose $J(P,Q)=c\in\mathbb C^\times$ for $P,Q\in A=\mathbb C[x,y]$. Set $z=P$, $K=\mathbb C(z)$ and $L=\mathbb C(x,y)$. Consider **any** field

$$
K(Q)\subsetneq M\subseteq L,\qquad N=[M:K(Q)] > 1 .
\qquad\text{(244)}
$$

The general level of $P$ is geometrically integral by [the irreducibility argument](../polynomials/primitives.md#which-poles-can-be-subtracted). In particular $K$ is algebraically closed in $L$. Write $C$ for the smooth geometrically integral projective curve of $M$ over $K$, $g$ for its genus, and $k$ for the **number** of geometric poles of $q=Q$ on $C$. The orders of the poles sum to $N$. The case $M=L$ is allowed. A pole of $q$ can only have points at infinity above it in the completed general fiber of $P$.

**Project theorem.** One has $g\ge1$. If all $P-\alpha$ are irreducible then $g\ge2$. All poles of $q$ are $K$-rational. After subtracting a polynomial in $P$ from $Q$, write the degree ratio as $\deg Q/\deg P=e/d$ in lowest terms with $d\ge2$. Then

$$
2g\ge(k-2)(d-1),\qquad d\le4g+2.
\qquad\text{(245)}
$$

**Why it matters.** If the general fiber of $P$ is rational, apply the first assertion to $M=L$. Only $[L:K(Q)]=1$ is possible. A reduced fraction $U/V$ in the birational inverse would send the curve $V(P,Q)=0$ into the finite set $U=V=0$ under $(P,Q)$ if $V$ were nonconstant. Local invertibility forbids this. Thus the inverse is polynomial.

There is also a restriction on constructions. If $Q=f(s)$ for $s\in L\setminus K$ and $f\in K(T)$, then $\deg f=1$. Indeed $s$ is transcendental over $K$, and $[K(s):K(Q)]=\deg f$. Any larger degree gives a rational intermediate curve. This applies even if one first seeks a rational parametrization and plans to remove the denominators by a dominant rational input substitution. For example the obstruction in [Q0027](../../cases/Q0027.md), Proposition 102 survives adding any function of $P$ to the second output. A dominant substitution preserves the rational function field of the original two inputs as a subfield, with the same degree over the output field.

## Tools from the literature

Three parts of the proof use different information about a cover.

| Input | What it controls here |
| --- | --- |
| [Jelonek, Proposition 6](boundary.md#jelonek) and [Chau, Theorem 4.4 (E1)](fibers.md#chau99) | The *location* and motion of all finite branch values of the intermediate function. |
| [Kato, Theorem 1](#katoborder) | The order of an automorphism fixing one point on a positive genus surface. The automorphism will act on a surface obtained by filling boundary circles. |
| The [polynomial](#dougherty) and [two-pole](#arnoldll) Lyashko–Looijenga maps | What bounded critical values can say about coefficients. We give elementary boundedness proofs and explain the change of coordinates in each comparison. |

The result of [Friedland, Corollary (5.2)](../polynomials/exactness.md#fri99) already gives the genus bound two **for the full field** when all fibers are irreducible. A lower bound upstairs alone gives no such bound for $M$. Another difference concerns whether the target line can be held fixed. Compare the **general** section statements in [this public note](fibers.md#sectiongenus) and [its discussion of the full field](fibers.md#fullgenus).

## First locate the branch values

If $\deg P=1$, one may take $P=x$, and $Q$ is linear in $y$ with constant leading coefficient. There is then no field (244). When $m=\deg P\ge2$ divides $n=\deg Q$, the highest homogeneous terms have zero Jacobian. By Euler's identity $Q_n=aP_m^{n/m}$ for a scalar $a$. Replace $Q$ by $Q-aP^{n/m}$ until divisibility stops. The degree drops each time, the determinant stays nonzero, and the field $K(Q)$ and poles on $C$ are unchanged. Put $\gamma=e/d$ for the resulting ratio.

Let $E$ be the locus of target points with fewer than $[L:K(Q)]$ preimages in the plane. It is the nonproperness set by Jelonek's criterion, since each preimage has multiplicity one. A general linear change of the source and constant scalings make the two polynomials monic of their respective total degrees in $y$. Chau's theorem therefore gives a finite union of polynomially parametrized curves

$$
(z,q)=(A_j(t),B_j(t)),\qquad \deg B_j/\deg A_j=\gamma
$$

for $E$, also in the original coordinates. These descriptions imply two facts.

1. On $E$ we have $|q|<D(1+|z|)^\gamma$ for a constant $D$.
2. On $z=R\exp(i\theta)$, $0\le\theta\le2\pi$, all the points of $E_z$ in the coordinate $v=q/R^\gamma$ are uniformly within $o(1)$ of the centers

$$
\lambda\exp(i\gamma\theta),\qquad \lambda\in\Lambda\subset\mathbb C^\times.
\qquad\text{(246)}
$$

Indeed, for $\deg A_j=a$ and leading coefficient $\alpha$, the ratios $t/R^{1/a}$ approach the simple roots of $\alpha u^a=\exp(i\theta)$ uniformly as $R$ tends to infinity. Evaluate the leading term of $B_j$ there. The resulting finite set $\Lambda$ at angle zero is stable under multiplication by $\rho=\exp(2\pi i\gamma)$. Each orbit has length $d$ even when several curves give the same orbit.

Normalize $\mathbb A^1_z\times\mathbb P^1_q$ in $M$, obtaining a finite map $\pi:W\to\mathbb A^1\times\mathbb P^1$. Over the affine target the plane maps to this normalization by integral closedness of $A$. Off $E$ in that target the original cover is finite étale. So is the intermediate cover, for example by taking the quotient of a finite étale Galois closure by the corresponding subgroup.

The projection of $W$ to the $z$-line is proper, with generic fiber $C$. After removing finitely many values of $z$ we have a smooth family of connected projective curves $C_z$ of genus $g$ over an open set $B$. Indeed the image of the nonsmooth locus is closed, and we may then use semicontinuity of $h^0(\mathcal O)$ and constancy of Euler characteristic in a flat projective family. Shrink $B$ so that the reduced pole locus is finite étale there of degree $k$, with locally constant pole multiplicities. Every finite branch value of $q$ on $C_z$ belongs to $E_z$. This set cannot be empty. Otherwise removing the poles gives a connected unbranched cover of the complex line of degree $N>1$.

**Why each pole is rational.** On the region

$$
U=\lbrace(z,q):|q|>D(1+|z|)^\gamma\rbrace
\qquad\text{(247)}
$$

the normalization is an unbranched cover. Contract $z$ along the line to zero, keeping $q$ fixed. For any loop in $B$ one can choose a constant $q$ of sufficiently large modulus. The loop at this $q$ acts trivially on every sheet by the contraction, which can pass through exceptional values of $z$. Over the loop, the connected components over a sufficiently large circle in $q$ correspond continuously to individual poles by the local power map at each pole. One circle works along the whole loop by compactness. Hence pole monodromy is trivial. Each connected component of the finite étale pole locus over $B$ has degree one, proving rationality over $K$.

## Cutting a fiber and lifting the rotation

Take $R$ large enough that the loop lies in $B$. Around the distinct centers at $\theta=0$ choose pairwise disjoint small closed disks of equal radius avoiding zero. Rotate them by $\exp(i\gamma\theta)$. Increase $R$ so that all finite branch values and indeed all of $E_z$ stay strictly inside their union all the way around.

Cut $C_R$ along the preimages of the boundary circles. Call the connected pieces over the disks *inner surfaces* and those over the complementary closed region *outer surfaces*. Every outer surface contains a pole. After removing infinity each outer piece is a finite covering of the same connected region in the base, so it reaches the puncture. Filling over infinity adds poles.

### The action on pieces

Off the disks and infinity, lift the paths that rotate $v$ and move $z$ together. On returning to $C_R$ this gives an isomorphism $\varphi$ covering $v\mapsto\rho v$. The inverse uses the reverse paths, and the lift is holomorphic in the unbranched local coordinate $v$. Near infinity the paths stay in (247). There one may first do the whole $z$ loop at constant $v$ and then rotate $v$, by a homotopy fixing the endpoints. The first motion fixes every sheet, the second stays in the same neighborhood of a pole. The lift therefore extends across the poles and fixes each one. In particular **every outer surface is fixed as a set**.

Inside the disks we need only topological transport. The moving inverse images form a compact smooth family with boundary over the angle interval. The projection is a submersion also on the boundary because $v$ is unramified there. Extend the vector field of the boundary transport from a collar to the interior using a partition of unity, keeping projection $\partial/\partial\theta$. Integrating it gives a diffeomorphism compatible with the outer lift. It permutes the inner pieces, preserving genus, number of boundary circles and incidence with each fixed outer piece. **Every orbit of inner pieces has length divisible by $d$** since it projects to an orbit of disks.

### The contribution from each outer surface

Let $g_i$ and $k_i$ be its genus and number of poles. Fill each boundary circle of covering degree $\mu$ by a disk mapping with local model $\xi\mapsto\xi^\mu$ over the center. This is holomorphic gluing since a connected finite cover of an annular collar is classified by degree. With coordinates centered at the successive disk centers the lift of the rotation acts by a scalar on these disk coordinates, and thus extends over the caps.

The resulting compact curve has an automorphism of finite order $h_i$ divisible by $d$. Indeed its $d$-th power acts over the identity on the sphere and is determined by its permutation on one ordinary fiber. It fixes the $k_i$ poles. Riemann–Hurwitz for the cyclic quotient gives

$$
2g_i-2\ge-2h_i+k_i(h_i-1),\qquad
2g_i\ge(k_i-2)(d-1).
\qquad\text{(248)}
$$

For $k_i=1$ use nonnegativity in the second inequality.

If $g_i>0$, then $h_i\le4g_i+2$ by [Kato](#katoborder). To see why the one-boundary theorem applies, linearize the cyclic action at a pole by averaging a local coordinate against the inverse tangent character. Remove one small invariant open disk. The restricted action is faithful on the surface with one boundary circle. In genus one the fixed point is crucial, since translations of an elliptic curve can have arbitrarily high order.

### The contribution from gluing

Use one vertex per piece and one edge per common boundary circle, allowing parallel edges. Write $r$ for the number of outer vertices, $a_u$ for the valence of an inner vertex $u$. This connected bipartite graph has

$$
b_1=1-r+\sum_u(a_u-1)\ge(d-1)(r-1).
\qquad\text{(249)}
$$

Indeed keep just one inner vertex per orbit, with all its incident edges. This still connects the outer vertices since all members of an orbit have the same outer neighbors. Thus the sum over representatives is at least $r-1$, and the original sum is at least $d$ times that much.

Euler characteristic gives $g$ as the sum of the genera of all pieces plus $b_1$. Since $\sum_i k_i=k$, (248) and (249) give

$$
2g\ge(k-2r)(d-1)+2(d-1)(r-1)=(k-2)(d-1).
$$

As soon as $g>0$ we also have $d\le4g+2$. A positive genus outer piece gives this by the order bound. If every outer genus is zero and $r\ge2$, then $g\ge d-1$. If all outer genera vanish and $r=1$, both the sum of inner genera and $b_1=\sum_u(a_u-1)$ are divisible by $d$.

## The two genus-zero cases

Suppose $g=0$. We have $1\le k\le2$, and a rational pole identifies $C$ with $\mathbb P^1_K$. Each choice of coordinate and its inverse spread out over some nonempty open subset of the $z$-line. Work there, removing also any exceptional values at which a coefficient has a pole or a degree drops. On **bounded** sets of the remaining $z$ the finite branch values are uniformly bounded by (247), even near the removed points.

We use one property of the affine plane repeatedly. Fix a dense Zariski open set $U_0$ on which a rational function is regular. If **every** point $p$ of the plane has a Euclidean neighborhood $V_p$ on which the function is bounded when restricted to $V_p\cap U_0$, then it is polynomial. A denominator in lowest terms would give unbounded values near a general point of one of its prime divisors.

### One pole

Put the pole at infinity. Translate the parameter $s$ to remove the next coefficient, so that

$$
q=f_z(s)=a(z)s^N+\sum_{j=0}^{N-2}b_j(z)s^j,\qquad a\in K^\times,\quad b_j\in K .
\qquad\text{(250)}
$$

At each allowed $z$ put $w=a(z)^{1/N}s$, choosing any root. The resulting monic centered polynomial has coefficients $B_j=b_j a^{-j/N}$. They are uniformly bounded on bounded sets of $z$.

This is the compactness behind the [polynomial Lyashko–Looijenga map](#dougherty), which records the critical values with multiplicities. Here is a short direct proof. If $T=\max_j|B_j|^{1/(N-j)}$ tends to infinity, substitute $w=T u$ and divide the polynomial by $T^N$. Pass to a convergent subsequence of coefficients. The limit is monic and centered with at least one lower coefficient of modulus one. Continuity of the roots of the derivative implies that every finite critical value in the limit is zero. If there were $l$ distinct roots of the limit, the derivative would have exactly $N-l$ zeros there with multiplicity. These must exhaust its $N-1$ zeros. Hence $l=1$ and the limit is $u^N$, a contradiction.

Where $z=P$ and $q=Q$ are bounded on the plane, $w$ is bounded by the monic equation. Consequently $H=a(P)s^N\in L$ is polynomial. It cannot vanish identically on a component of $P-\alpha$. Otherwise $w$ would tend to zero near that component, and boundedness of the $B_j$, including $B_0=b_0\in K$, would force $Q=b_0(\alpha)$ along it. This would contract a curve.

Every $P-\alpha$ is nonempty and reduced. Along each component $H$ has order zero, so $N\mid\mathop{\mathrm{ord}}\nolimits_\alpha a$ for every finite $\alpha$. Factoring the rational function gives an $N$-th root in $K$. We may therefore take $w\in L$. It is polynomial by integral closedness, and all $B_j\in K$ are polynomials in $z$ by boundedness at every finite value. Writing $Q=f^\ast(P,w)$ gives

$$
c=f^\ast_w(P,w)J(P,w).
$$

Since $P,w$ are algebraically independent and $N>1$, the first factor is a nonconstant polynomial. This is impossible.

### Two poles

Choose $s$ to put the poles at zero and infinity. Then

$$
\begin{aligned}
q=f_z(s)&=\sum_{j=-r}^{t} c_j(z)s^j,\qquad r,t>0,\quad r+t=N,\\
&c_{-r}c_t\ne0,\qquad c_j\in K .
\end{aligned}
\qquad\text{(251)}
$$

We need each **term** $c_j(P)s^j$ to be polynomial on the plane. The coefficients by themselves change if $s$ is multiplied by an element of $K^\times$.

**The interpolation proof.** Fix upper bounds on $|z|,|q|$ and choose $R_0$ strictly larger than this bound on $|q|$ and all the corresponding finite branch moduli. For each allowed $z$,

$$
A_z=\lbrace s\in\mathbb C^\times:|f_z(s)|\le R_0\rbrace
$$

is a closed annulus separating zero from infinity. In fact the preimage of the punctured exterior disk is an unbranched cover. Each connected component is a punctured disk filled by a pole, giving exactly two open disks. Their closures are disjoint since the boundary is unbranched.

For $s_0\in A_z$, the set $A_z/s_0$ is connected, contains one and meets the negative real ray. Choose points $v_i$ in it with $|v_i-1|=i/(2N)$ for $0\le i\le N$. They are separated by at least $1/(2N)$ and have modulus at most $3/2$. At these points the degree $N$ polynomial $v^r f_z(s_0v)$ has modulus at most $(3/2)^rR_0$. Lagrange interpolation bounds all its coefficients $c_j(z)s_0^j$ uniformly. Now use $z=P$, $q=Q$, $s_0=s$ on the plane. Local boundedness gives the required polynomiality.

**The literature comparison.** The same estimate can also be read off from [Arnol'd, §3](#arnoldll) with the following conversion. See also [Lando, §4.1.1](#landoll). For fixed $z$ choose $a^t=c_t$ and $b^r=c_{-r}$. Use

$$
W=as,\qquad Z=b/s,\qquad WZ=\tau=ab .
$$

The function becomes a sum of a monic polynomial in $W$ of degree $t$ and a monic polynomial in $Z$ of degree $r$, with one common constant term counted once. The normalized data consist of the lower coefficients and $\tau$. The map to the monic polynomial of the $r+t$ finite critical values, counted with multiplicity, extends polynomially across $\tau=0$. The extended map has just the origin over the polynomial $T^{r+t}$.

This last fact and positive weights suffice. Assign weights $r,t$ to $W,Z$ respectively, so $\tau$ has weight $r+t$ and the constant term weight $rt$. A coefficient of $W^j$ has weight $(t-j)r$ and a coefficient of $Z^j$ weight $(r-j)t$. Scaling by these weights multiplies every critical value by the scaling factor to the power $rt$. If the data were unbounded with bounded critical values, divide by the maximum of their absolute values raised to the reciprocal of their respective weights, using weighted scaling. A subsequence would converge to nonzero data mapping to $T^{r+t}$. Hence the normalized data are bounded. With $q$ bounded as well, neither $W$ nor $Z$ can tend to infinity. The other would tend to zero by $WZ=\tau$, leaving an uncancelled monic leading term. This bounds each original term.

The **extension** across $\tau=0$ matters. For $s+\tau/s$ the two critical values are $\pm2\sqrt{\tau}$, bounded as $\tau\to0$ even as the second pole disappears. Another normalization occurs in [Lando and Zvonkine](#landozv). They work with stable genus-zero maps with simple poles over infinity and compute degrees on strata. Their counting formula has a different input from (251), which allows arbitrary orders at the two poles.

**Return to the plane.** Any prime divisor of a zero or pole of $s$ on the affine plane lies over some $P=\alpha$. Otherwise both extreme coefficients would be units at its generic point and one extreme term of (251) would give a pole of $Q$. Put $\delta=J(P,-)/c$. For a prime factor $h$ of $P-\alpha$ we have $h\mid\delta h$, by the product rule and reducedness. Thus $\delta s/s$ is polynomial by factorization in $A$. Now

$$
1=\delta Q=\frac{\delta s}{s}\sum_{j=-r}^{t}j c_j(P)s^j.
\qquad\text{(252)}
$$

Both factors are polynomial, and the sum is nonconstant as a Laurent polynomial in the transcendental element $s$ over $K$. This contradicts $A^\times=\mathbb C^\times$, finishing the exclusion of genus zero.

## The extra hypothesis in genus one

If every $P-\alpha$ is irreducible then $(A\otimes_{\mathbb C[P]}K)^\times=K^\times$. Indeed every prime dividing the numerator of a unit must divide a polynomial in $P$.

If $g=1$, choose a nonzero regular differential $\eta$ on $C$ over $K$. It has no zeros. The smooth affine generic fiber of $P$ maps to $C$ since a rational map of smooth curves to a proper curve extends. Its image avoids the poles of $q$ because $Q$ is regular there. The pullback $dQ$ of $dq$ has no zeros by the Jacobian condition. Hence the pullback of $dq/\eta$ is a unit of the displayed ring. But $dq/\eta\in M$ has poles, so cannot belong to $K$. This proves the last assertion of the theorem.

For the role of vertical divisors when irreducibility fails, see [differentials and poles](differentials.md#what-changes-in-genus-one).

The proof isolates where the hypotheses enter. Fixing one coordinate in dimension two leaves a curve. Characteristic zero gives the degree cancellation, separability and the stated pole behavior of $dq$. The complex topology controls the lift at infinity, while polynomiality on the **whole affine plane** forces (252) to be a product of units. A rational map with poles on that plane need not satisfy this last constraint.

## Sources

### KatoBorder

Takao Kato. [On the number of automorphisms of a compact bordered Riemann surface](https://doi.org/10.2996/kmj/1138846525). Kōdai Mathematical Seminar Reports 24 (1972), 224–233. Theorem 1, p. 224, and §3, pp. 225–226. The proof includes the punctured surface with its puncture fixed.

### Dougherty

Michael Dougherty and Jon McCammond. [Geometric Combinatorics of Polynomials II: Polynomials and Cell Structures](https://arxiv.org/abs/2410.03047v1). Version 1 (2024). Abstract, Theorem C on p. 4, Theorem 7.3, Definition 7.4 and Remark 7.6 on pp. 48–49, Theorem 14.4 on p. 73. The rectangle can contain any fixed bounded set of critical values.

### ArnoldLL

V. I. Arnol'd. [Topological Classification of Trigonometric Polynomials and Combinatorics of Graphs with an Equal Number of Vertices and Edges](https://www.mathnet.ru/eng/faa501). Funktsional. Anal. i Prilozhen. 30, no. 1 (1996), 1–17. Russian text, §3, pp. 7–12. The definition on a hyperbola, polynomial extension, the fiber over zero and positive weights are the relevant parts. We compute the weights directly from the defining equation above. [Russian original DOI](https://doi.org/10.4213/faa501).

### LandoLL

S. K. Lando. [Ramified coverings of the two-dimensional sphere and the intersection theory in spaces of meromorphic functions on algebraic curves](https://www.mathnet.ru/eng/rm511). Russian Mathematical Surveys 57 (2002), 463–533. §4.1.1, pp. 501–504, (4.1), Theorem 4.1, Lemma 4.3 and the weights after the degeneration to two lines. [English translation DOI](https://doi.org/10.1070/rm2002v057n03abeh000511).

### LandoZv

Sergei Lando and Dimitri Zvonkine. [Counting ramified coverings and intersection theory on spaces of rational functions I (Cohomology of Hurwitz spaces)](https://arxiv.org/abs/math/0303218v1). Version 1 (2003), Theorems 3–4 on pp. 3–4, the simple poles on p. 8 and the degree on a stratum on p. 14.
