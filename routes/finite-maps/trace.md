# Trace forms, derivatives and the degree of a determinant

[Survey](../../README.md) · [Collisions and finite maps](../README.md#collisions-and-finite-maps) · [Notation](../../guides/README.md) · [Evidence](../../guides/README.md#how-to-weigh-the-evidence) · [Sources](#sources)

Let $P,Q\in R=\mathbb C[x,y]$ have $J(P,Q)=1$. Use target coordinates $z=P$ and $q=Q$. Put

$$
B=\mathbb C[z,q],\qquad K=\mathbb C(z,q),\qquad L=\mathbb C(x,y).
$$

There are two natural rings between $B$ and $L$ to which one might apply a target-linear functional. One is the integral closure of $B$ in $L$. There the field trace always works. The other is $R$. **Any nonzero $B$-linear functional on $R$ with values in $B$ would already prove invertibility.** This is why controlling poles of traces of *all* source polynomials is such a strong requirement.

## Where the functional must be defined

The [trace argument of dcposch/jc2](#nonzerodual) works with the full polynomial ring. Write $T=\mathop{\mathrm{Tr}}\nolimits_{L/K}$. Given a nonzero $\varphi:R\to B$ as above, extend scalars to $K$. The localization of $R$ is $L$ since it is a finitely generated algebraic domain over $K$. By separability $\varphi_K=T(c\thinspace\cdot)$ for some $c\in L^\times$. Clear a denominator in $R$ to obtain a nonzero element of the ideal

$$
I=\lbrace h\in R:T(hR)\subseteq B\rbrace.
$$

The two derivations lifting the target partial derivatives are

$$
\partial_z=Q_y\partial_x-Q_x\partial_y,\qquad
\partial_q=-P_y\partial_x+P_x\partial_y .
$$

They preserve $B$ and $R$. They commute with $T$ because they extend uniquely to a normal closure and commute there with each $K$-embedding. Thus for either derivation $D$, any $h\in I$ and $a\in R$,

$$
T((Dh)a)=D T(ha)-T(hDa)\in B.
$$

Consequently $I$ is stable under both source partial derivatives as well, by the chain rule. An element of least total degree in $I\setminus\lbrace0\rbrace$ is constant. Now $T(R)\subset B$. Applying this to all powers of each $a\in R$ puts the coefficients of its field characteristic polynomial in $B$ by Newton's identities. So $R$ is finite over $B$, which gives [invertibility](covers.md#two-maps-with-different-advantages). Conversely an automorphism gives $R=B$.

## The finite module and its dual

Take $K\subsetneq M\subseteq L$, $b=[M:K]$, and let $A$ be the integral closure of $B$ in $M$. With this choice, $A\subset R$ since $R$ is integrally closed. In general the source plane maps dominantly to $Y=\mathop{\mathrm{Spec}}\nolimits A$. It embeds as an open set when $M=L$.

* **Finiteness.** As in [Gao, Proposition 5.2](#gaotrace), scale a field basis to make its members integral over $B$. The matrix of field traces of their pairwise products has entries in $B$ and nonzero determinant $\delta$. For $h\in A$ solve for its coordinates from its traces against the basis. They lie in $\delta^{-1}B$. The ring $B$ is Noetherian, so $A$ is a finite $B$-module. This argument allows zeros of $\delta$.
* **A global basis.** At a closed point of $Y$, normality and [Serre's criterion](#serrenormal) give depth two. Both surfaces have dimension two there and the fiber has dimension zero, so [miracle flatness](#miracle) applies. This proves local freeness on the target, since the finite module can be tested at closed points. [Suslin's Theorem A](#suslin) gives freeness over $B$ since $b>3/2$.
* **A perfect pairing.** The [discriminant of a finite locally free morphism](#disc) detects étaleness. Being free as a module does not force the trace determinant to be a unit. In fact every such nontrivial intermediate surface has [a ramified prime and canonical class of infinite order](covers.md#the-argument-for-the-intermediate-field).

Use the [trace dual](#dedekind)

$$
W=\lbrace c\in M:\mathop{\mathrm{Tr}}\nolimits_{M/K}(cA)\subseteq B\rbrace
\simeq \mathop{\mathrm{Hom}}\nolimits_B(A,B).
$$

For a prime divisor $E$ of $Y$ with ramification index $e$ over the target, let $v_E$ have value group $\mathbb Z$. Then

$$
c\in W\quad\Longleftrightarrow\quad
v_E(c)\ge 1-e\quad\text{for every such }E.
$$

To check this, localize at a prime divisor $D$ of the target. After completion and unramified extension to algebraically closed residue field, the normalization splits into the branches above $D$. Each $E$ contributes $f_E$ branches where $f_E$ is its residue degree. In characteristic zero the residue extension is separable and the unit in a uniformizer equation has an $e$-th root after this base change. In each factor one can write $s=t^e$ for the target and source uniformizers. In the basis $1,t,\ldots,t^{e-1}$, the trace of $t^j$ is zero unless $e\mid j$, when it is $e s^{j/e}$. Keeping all Laurent coefficients gives [the poles of one particular trace](#the-trace-of-one-power). Thus the dual is $t^{1-e}$ times the ring and the trace determinant has order $e-1$ in $s$. Intersecting the height-one localizations of the normal base gives the global criterion.

The pulled-back volume form $dz\wedge dq$ has a **zero** of order $e-1$. Dividing a regular form by it may introduce a **pole** of that order. A global nowhere-zero generator of the canonical module would be an extra hypothesis, as [Speyer](#speyer) pointed out in 2009.

### Two ways to lose the obstruction

Each source curve maps to a curve, with ramification index one, by étaleness. At its generic image in $Y$ the index is also one by multiplicativity. So every $c\in W$ is regular on the source in codimension one and

$$
A\subseteq W\subseteq R .
$$

For $M=L$ see [the public calculation of relative duality, §§1–4](covers.md#sourcedual). It identifies two pitfalls.

1. **Taking products.** Closure of $W$ under multiplication would make it a finite $B$-algebra, hence $W=A$. Even $\mathop{\mathrm{Tr}}\nolimits_{M/K}(h^2)\in B$ for all $h\in W$ would give this by polarization and the double-dual identity $W^\vee=A$. At a ramified prime $W$ is strictly larger than $A$.
2. **Deleting a divisor.** Take $z=t^2$, $q=v/(2t)$ on $t\ne0$. This map has Jacobian one and the finite normalization is $\mathbb C[t,q]$. Here $1/t$ lies in the trace dual, whereas $\mathop{\mathrm{Tr}}\nolimits(1/t^2)=2/z$. The open source admits $t$ as a nonconstant unit.

### The trace of one power

The argument at the start needs traces of all source polynomials.

**A lower bound for one denominator (project argument, checked).** For a noninvertible map, one explicit power of a coordinate already has a trace with a denominator of large degree. The hypothesis is empty if every plane Keller map is invertible.

Take $M=L$ and the source coordinates of [Q0106](../../cases/Q0106.md), Theorem 635, with $P$ nonconstant on every boundary divisor of $Y$. Let $\nu$ be the order along $1/x=0$ with $xy$ transcendental in the residue field, and put $\iota=[\mathbb Z:\nu(K^\times)]$. By [Q0107](../../cases/Q0107.md), Corollary 645, $\iota\ge2$. For a boundary divisor $E$ on which $x$ has a pole let $p_E$ be the pole order. For each image $C$ of such divisors, take the maximum only over divisors above $C$ at which $x$ has a pole. Put

$$
b_C=\max_{E\mapsto C}\left\lfloor\frac{\iota p_E}{e_E}\right\rfloor,\qquad
d_C=[\mathbb C(C):\mathbb C(z)].
$$

Let $m_C$ be the pole order of $T(x^\iota)$ along $C$, zero if there is no pole, and let $h_0(z,q)$ be the denominator of $T(x^\iota)$ in lowest terms. Then $0\le m_C\le b_C$ and

$$
\sum_C b_Cd_C\ \ge\ \deg_q h_0=\sum_C m_Cd_C\ \ge\ \deg_yP>0.
$$

**The upper bound.** Near a general point of $C$ write $x=t^{-p_E}c(z,t)$ on each polar branch, with $s=t^{e_E}$. Summing $x^\iota$ over the $e_E$ roots $t$ leaves only exponents divisible by $e_E$. Hence no power below $s^{-b_C}$ occurs. Contributions of different branches may cancel, so $b_C$ is only an upper bound for $m_C$. An irreducible equation of $C$ has degree $d_C$ in $q$, which gives the equality.

**The lower bound.** Put $D=\deg_xP-\deg_yP$ and $m=D/\iota$. By [Q0110](../../cases/Q0110.md), Theorem 664, large general fibers of $P$ provide $m$ distinct polynomials $\Lambda_\alpha$, and $m$ divides $\deg_yP$. Substitute

$$
z=\tau^D,\qquad q=\tau^{-D}\big(\Lambda_\alpha(\tau)+Z\big).
$$

By [Q0107](../../cases/Q0107.md), Proposition 643, $x^{-\iota}T(x^\iota)$ has residue $\iota$ at $\nu$. Write $w=xy$ and $B_0=\deg_y P$. On a general branch [Q0110](../../cases/Q0110.md) gives $P=x^D(aw^{B_0}+O(1/x))$ and $Z=w/D+O(1/\tau)$, since $J(P,Q)=1$. Thus $x^\iota$ has leading term a nonzero constant times $\tau^\iota w^{-B_0/m}$. The trace residue now gives a nonzero constant times $Z^{-B_0/m}$ as the coefficient of $\tau^\iota$ in $T(x^\iota)$. The leading coefficient of $h_0$ therefore vanishes at $Z=0$ to order at least $\deg_yP/m$. By Rouché's theorem $h_0$ has at least that many zeros near each $\Lambda_\alpha(\tau)$ for large $\tau$. The $m$ discs in the $\tau^Dq$ plane may be chosen disjoint since the centers are distinct polynomials in $\tau$, so $\deg_qh_0\ge\deg_yP$.

The estimate bounds a weighted sum. It does not determine a single $m_C$, and it is not known whether all the poles are simple. No upper bound for the sum that contradicts it is known here.

## A lower bound for the degree of every nonzero determinant

Let $r\ge1$. Test a $B$-bilinear pairing on $A^r$ satisfying $\mathcal T(au,v)=\mathcal T(u,av)$ for $a\in A$. Moving scalars between basis vectors over $A$ shows that it has the form

$$
\mathcal T(u,v)=\sum_{i,j=1}^r
\mathop{\mathrm{Tr}}\nolimits_{M/K}(c_{ij}u_i v_j),\qquad c_{ij}\in W.
$$

Choose two lists of $rb$ elements of $A^r$ and let $\Delta$ be the determinant of the resulting pairing matrix. Write $C=(c_{ij})$, $H=\det C$ and $m=\max(\deg P,\deg Q)$. The degree $\deg_B$ counts **total degree in the target variables**.

**[Q0123](../../cases/Q0123.md), Theorem 969.** Fix any ramified prime $E$ above a curve $D$ of degree $d$. Write $e=e_E>1$, $f=f_E$. Extend its valuation to $w$ on $L$ with $w|_M=v_E$. Put $\rho=\max(0,-w(x),-w(y))$. Then

$$
\Delta\ne0\quad\Longrightarrow\quad
\frac{\deg_B\Delta}{r}\ge
\frac{df(e-1)}{1+dfm\rho}>0.
\qquad\text{(2552)}
$$

Neither symmetry nor a choice of a global basis is needed.

**Proof.** Assume $\Delta\ne0$. Over $K$ the two lists must be bases and $H\ne0$. In local bases over the discrete valuation ring of any target curve $D'$, the form is a direct sum of $r$ trace forms with $C$ acting on one input. After splitting the field extension, the determinant of this action is the product of the conjugates of $H$, hence its norm. Each of the two lists introduces an additional integral determinant factor. The local computation above gives

$$
v_{D'}(\Delta)\ge\sum_{E'\mid D'} f_{E'}
\big(v_{E'}(H)+r(e_{E'}-1)\big).
\qquad\text{(2553)}
$$

Every summand is nonnegative by the bound on the entries of $C$. Compare [the norm containment for the different](#normdiff). Here the entries belong to the **dual**, so the possibility of poles has to be retained.

At any source curve both indices in the tower are one. For the corresponding $E'$ the summand bounds the order of $H$ there by the order of $\Delta(P,Q)$. Since the entries are source polynomials, this gives

$$
\begin{aligned}
H&\mid \Delta(P,Q) &&\text{in }\mathbb C[x,y],\\
\deg_{x,y} H&\le m\deg_B\Delta,\\
v_E(H)=w(H)&\ge-\rho m\deg_B\Delta .
\end{aligned}
\qquad\text{(2554)}
$$

The last step bounds each monomial at the initially chosen ramified prime. Apply (2553) at $D$ itself, keeping just the term for $E$. Then

$$
\deg_B\Delta\ge d\thinspace v_D(\Delta)
\ge df\big(r(e-1)-\rho m\deg_B\Delta\big),
$$

which proves the assertion.

**What would suffice.** Take $M=L$, now allowing $b=1$ as well. The existence of a sequence of such nonzero determinants with $r\to\infty$ and $\deg_B\Delta=o(r)$ is equivalent to invertibility. For $B=R$ one simply takes the identity pairing. For a noninvertible pair [the birational case](../foundations/scope.md#equivalent-endpoints-over-the-complex-numbers) forces $b>1$, and (2552) rules out the sequence. Avoiding zeros over a finite list of target curves gives no total degree estimate. Even among polynomials of arbitrarily high degree one can avoid divisibility by each of a given finite list of primes.

For comparison, drop étaleness and take $z=x$, $q=y^2$. With basis $1,y$ the pairing given by the coefficient of $y$ in a product has determinant $-1$. The trace multiplier here is $1/(2y)$, which has a pole on the source. Taking direct sums keeps its degree zero. The step that fails is (2554), at the source divisor $y=0$.

## A decrease that works once

Now take $M=L$, $N=[L:K] > 1$, and assume $\deg P>\deg Q$. With a fixed $B$-basis $(h_a)$ of $A$, write

$$
\begin{aligned}
\Delta(C)&=\det\big(T(c_{ij}h_a h_b)\big)_{(i,a),(j,b)},\\
\Delta(C)&=\Delta(1)^r\mathop{\mathrm{Nm}}\nolimits_{L/K}(H).
\end{aligned}
\qquad\text{(2556)}
$$

Here $\Delta(1)$ is the ordinary trace determinant, and $\Delta(c)$ denotes the rank-one construction for $c\in W$. The norm calculation in the proof of (2553) now gives equality. A change of basis multiplies the determinant by a nonzero constant.

### The places over the line at infinity

Let $v_1,\ldots,v_k$ be the integer-normalized extensions to $L$ of the valuation at the target line at infinity. Put $b_i=-v_i(q)$. Write $g$ for the genus of the smooth projective model of a general fiber $P=a$. For $H\ne0$, [Q0124](../../cases/Q0124.md), Lemma 970, gives the following formula using the infinity calculation of [Q0032](../../cases/Q0032.md), Lemma 119.

$$
\begin{aligned}
d_0=\deg_B\Delta(1)&=2g-2+N+k,\\
\deg_B\Delta(C)&=rd_0-\sum_{i=1}^k v_i(H),&
\sum_{i=1}^k b_i&=N.
\end{aligned}
\qquad\text{(2557)}
$$

Each place over the line at infinity has residue degree one. This accounts for the unweighted sum of valuations in the degree formula.

1. By the [parametrizations of the nonproper values](../curves/boundary.md#leading-terms-and-one-point-at-infinity), their projective closures meet infinity only at $[1:0:0]$ in coordinates $[z:q:1]$. Over the remaining affine line use $u=z/q$ and $s=1/q$. Away from the nonproper values the $N$ distinct points of the source fill the entire normalization fiber of length $N$, so the normalization is étale there. This gives an unramified cover of a small bidisc punctured along $s=0$ near each point at infinity in this chart. Its connected pieces have the form $s=t^{b_i}$ with $u$ unchanged, by the cyclic fundamental group. Filling in $t=0$ gives the normalization. The induced cover on the reduced boundary is étale over the entire affine $u$-line, hence trivial there. Thus each residue degree is one.
2. Take a projective resolution of the normalization of the projective target in $L$ that is an isomorphism over its smooth locus. On the resulting smooth rational surface the pullback of a general line is smooth and irreducible. This follows from Bertini since the system has no base points and its image has dimension two. The pullback of $z=a$ for general $a$ is also smooth, by generic smoothness in the finite chart and $u=a t^{b_i}$ at infinity. It has no extra components over the affine boundary. Indeed each omitted curve maps either to a point avoided by a general line of this pencil or to a nonproperness curve with nonconstant first projection.
3. The affine fiber of $P$ is generically irreducible. Otherwise [Bodin's Theorem 2.2](#bodin) gives $P=r(h)$ with $\deg r>1$ and $r,h$ rational functions. Put one pole of $r$ at infinity by changing the intermediate coordinate. Then $h$ has no affine divisorial pole, so it is a polynomial. Since $h$ takes every complex value, $r$ is polynomial too. A zero of $r'$ would produce critical points of $P$. Thus both smooth pullbacks in Step 2 have genus $g$ by adjunction, since their divisor classes agree.
4. Cut the finite branch curves transversely by the general line, avoiding all exceptional points. At each intersection the local contribution of a branch of index $e$ to Riemann–Hurwitz is $e-1$, exactly its contribution to the trace discriminant. Hence finite ramification contributes $d_0$. The infinity contribution is $\sum_i(b_i-1)=N-k$. This gives $2g-2=-2N+d_0+N-k$. The degree of a nonzero target polynomial is its pole order at infinity. Apply the valuation formula for the norm in (2556) to finish (2557).

### The exact boundary of differentiation

For $U,V\in A$ put $\lbrace U,V\rbrace=U_xV_y-U_yV_x$. The first estimate of [Q0124](../../cases/Q0124.md), Theorem 971, is

$$
\begin{aligned}
\lbrace U,V\rbrace&\in W,\\
\deg_B\Delta(\lbrace U,V\rbrace)
&\le\deg_B\Delta(U)+\deg_B\Delta(V)-d_0-2N .
\end{aligned}
\qquad\text{(2558)}
$$

Here and below write a determinant degree only for a nonzero argument. At affine prime divisors, $dU\wedge dV=\lbrace U,V\rbrace\thinspace dz\wedge dq$ is regular. Its ratio with $dz\wedge dq$ has order at least $1-e$, exactly the condition for $W$. At infinity the coordinate computation gives

$$
\partial_z=t^{b_i}\partial_u,\qquad
\partial_q=-t^{b_i}\left(u\partial_u+\frac{t}{b_i}\partial_t\right).
$$

Both derivations increase $v_i$ by at least $b_i$. Use $\lbrace U,V\rbrace=U_zV_q-U_qV_z$ and sum the valuation bounds in (2557). Similarly for $h\in A$ and a nonzero constant direction $D=\alpha\partial_z+\beta\partial_q$,

$$
Dh\in W,\qquad
\deg_B\Delta(Dh)\le\deg_B\Delta(h)-N.
\qquad\text{(2559)}
$$

Can we iterate? For each such $D$ the exact condition on $h\in W$ is

$$
Dh\in W\quad\Longleftrightarrow\quad h\in A .
\qquad\text{(2560)}
$$

Indeed, take $h\in W\setminus A$. By normality it has a pole along some affine $E$, say of order $l$ with $1\le l\le e-1$. The image equation $p(z,q)=0$ gives a component of the nonproperness curve. At its general point the finite normalization has fiber of length $N$ with a nonreduced branch, so fewer than $N$ distinct points can remain on the source plane. Apply [Jelonek's criterion](../curves/boundary.md#jelonek). The two components of the polynomial parametrization have unequal positive degrees, so this curve is not a line. Hence $p\nmid Dp$. Otherwise degree forces $Dp=0$ and the irreducible polynomial $p$ depends on only one linear coordinate.

Near a general smooth point take local coordinates with $p=t^e$ and one additional coordinate lifted from the base. Write $h=t^{-l}a$ with $a$ a unit. Then

$$
Dt=\frac{Dp}{e}t^{1-e},\qquad
v_E(Da)\ge1-e,\qquad v_E(Dh)=-l-e<1-e .
$$

The differentiated unit has strictly higher order in the product rule. This proves (2560). An earlier [public note on adjoint sections](#adjderiv) gives the local loss $1-2e$ for $l=e-1$ and a transverse direction. The plane parametrization above makes **every** nonzero constant direction transverse at the generic point. In the deleted-divisor example $z=t^2$, $q=v/(2t)$, the branch curve is a line. The function $1/t$ lies in the dual outside the integral closure but $\partial_q(1/t)=0$.

The transversality used here holds for more than constant directions. At a boundary divisor on which $x$ has a pole, every polynomial coordinate of the target restricts to a polynomial of degree at least two in the parameter of the divisor. Otherwise the image curve would be isomorphic to the affine line, against [Chau, Theorem 4](../curves/fibers.md#chausimple). The [leading term of the corresponding derivative](../polynomials/primitives.md#a-right-side-that-no-output-coordinate-integrates) follows, with a consequence for polynomial primitives.

### Where low degrees actually occur

For clarity, take $S$ to be a resolution as in Step 2 and $\mathcal L$ the pullback of the line at infinity. Dividing sections of $K_S+\mathcal L$ by $dz\wedge dq$ gives a subspace $V\subset W$. These sections are rational two-forms with at most the poles allowed by $\mathcal L$. Thus their ratios meet the required affine valuation bounds. By adjunction along a general line pullback and $H^0(K_S)=H^1(K_S)=0$ on this rational surface, $\dim V=g$. In the infinity chart, $dz\wedge dq$ has order $-2b_i-1$. Consequently $v_i(c)\ge b_i+1$ for every nonzero $c\in V$. Combining (2552) and (2557) gives [Q0124](../../cases/Q0124.md), Corollary 972,

$$
1\le\deg_B\Delta(c)\le d_0-N-k=2g-2.
\qquad\text{(2561)}
$$

**Which genus does this exclude?** If $g=1$, the space $V$ has a nonzero element, and (2561) would give $1\le0$. For $g=0$ the space is zero and the estimate is vacuous. In this setting the [adjoint map argument](../curves/conics.md) already gives the stronger bound $g\ge3$. Both calculations concern the higher-degree component $P$ in the full source field. The [genus-one argument](../../guides/genus-one.md) also treats a prescribed component of lower degree and the intermediate fields strictly above $K$.

**Why the derivative stops here.** For $0\ne c\in A$, the norm in (2556) is polynomial, so $\deg_B\Delta(c)\ge d_0$. Hence every nonzero element of $V$ lies outside $A$. Formula (2560) puts its derivative outside the trace dual in every nonzero constant direction. The degree drop and the obstruction to another step occur on different sides of the same inclusion.

**Several directions at once (project argument, checked).** Let $h\in R$ and let $T(h)$ have a pole of order $m\ge1$ along an irreducible curve $C$. Then at most $m-1$ of the constant directions transverse to $C$ admit a polynomial $g$ with $Dg=h$. One further direction is possible only if $C$ is a line. Indeed, if $D_1,\ldots,D_n$ are pairwise nonproportional and each solves the equation, then $h=D_1\cdots D_ng$ for one polynomial $g$, by [exactness of closed one-forms](../polynomials/primitives.md#several-directions). Taking traces gives $T(h)=D_1\cdots D_nT(g)$. For a local equation $f$ of $C$ and a unit $v$,

$$
D(f^{-k}v)=f^{-k-1}\left(-kv\thinspace Df+f\thinspace Dv\right),
$$

so each transverse derivative raises a pole order by exactly one and creates none. Hence $m\ge n+1$. For an invertible map traces of polynomials have no poles, and the statement is empty.

## Sources

### NonzeroDual

The dcposch/jc2 project. [A nonzero target-linear functional forces plane Keller invertibility](https://github.com/dcposch/jc2/blob/db01d6034600ce8e85ed706db2d4e8fa4359f4fe/xmodel/nonzero-dual-criterion-swarmHQ-root-20260923T154100Z.md). Public working note, 23 September 2026, statement and proof. The proof above uses its ideal argument. The existence of the functional is a hypothesis.

### GaoTrace

Shuhong Gao. [Counterexamples to the Jacobian conjecture in dimensions greater than two](https://arxiv.org/abs/2608.00222v2). Preprint, 4 November 2026 version. §5.3, Proposition 5.2, pp. 34–35, for the normalization argument. For the three-variable example see §3.4, pp. 8–9, and the proof of Theorem A.1, step 2, p. 55.

### SerreNormal

The Stacks Project Authors. [Serre's criterion for normality](https://stacks.math.columbia.edu/tag/031S). Lemma 10.157.4, tag 031S, accessed 16 December 2026.

### Miracle

The Stacks Project Authors. [Miracle flatness](https://stacks.math.columbia.edu/tag/00R4). Lemma 10.128.1, tag 00R4, accessed 16 December 2026.

### Suslin

A. A. Suslin. [On projective modules over polynomial rings](https://doi.org/10.1070/SM1974v022n04ABEH001708). Mathematics of the USSR-Sbornik 22 (1974), 595–602. [English translation](https://www.mathnet.ru/php/getFT.phtml?jrnid=sm&option_lang=eng&paperid=3484&what=fullteng), Theorem A on p. 595.

### Disc

The Stacks Project Authors. [Discriminant of a finite locally free morphism](https://stacks.math.columbia.edu/tag/0BVH). §49.3 and Lemma 49.3.1, accessed 16 December 2026.

### Dedekind

The Stacks Project Authors. [The Dedekind different](https://stacks.math.columbia.edu/tag/0BW0). §49.8, definition of the complementary module and Lemma 49.8.2, accessed 16 December 2026.

### NormDiff

The Stacks Project Authors. [Norm and discriminant](https://stacks.math.columbia.edu/tag/0BW8). Lemma 49.9.5, tag 0BW8, including the determinant comparison in the proof, accessed 16 December 2026.

### Speyer

David Speyer. [How not to prove the Jacobian conjecture](https://sbseminar.wordpress.com/2009/05/27/how-not-to-prove-the-jacobian-conjecture/). Secret Blogging Seminar, 27 May 2009. Discussion of Step 3 and the canonical module. A proposed example at the end is explicitly tentative.

### Bodin

Arnaud Bodin. [Reducibility of rational functions in several variables](https://arxiv.org/abs/math/0510434v3). Version of 2007, §2, Theorem 2.2, (3) implies (1), pp. 2–4.

### AdjDeriv

The dcposch/jc2 project. [ROOT terminal intake — adjoint derivation discriminator](https://github.com/dcposch/jc2/blob/15dcad7b1e65e8cb3d39e9aaac1d4c44063ec4fc/box/adjoint-derivation-discriminator-astra-20260912/ROOT-INTAKE.md). Public working note, 12 September 2026, local calculation for a transverse derivative. The extension to all nonzero constant directions above uses extra geometric information.
