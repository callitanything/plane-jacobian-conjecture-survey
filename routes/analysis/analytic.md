# Global inversion from topology, flows and analysis

[Survey](../../README.md) · [Global analysis](../README.md#global-analysis) · [Notation](../../guides/README.md) · [Sources](#sources)

For a complex plane Keller map, a fiber of one component whose connected components are all simply connected already forces invertibility. A local inverse solves a differential equation. The difficult question is whether lifts remain defined and agree after continuation. One can ask for a section of a bundle, a global solution for every right hand side, or a norm inequality with equality. Each strategy uses a different space of functions or curves.

## Through a point or parallel to a line?

Let $F:\mathbb C^2\to\mathbb C^2$ be locally biholomorphic and $q$ a point of its image. There are two useful tests.

* **Lines through $q$.** Suppose every inverse image of a complex line through $q$ is connected and simply connected. Then $F^{-1}(q)$ is a singleton.
* **Parallel lines.** For a polynomial Keller map $(P,Q)$ it even suffices that **one fiber of $P$** have all its connected components simply connected. In this test the components need not initially be known to be connected to one another.

The first test is the geodesic argument of [Nollet and Xavier, Example 2.2](#nxlift) and [Xavier, Example 6](#xavsurvey). If two lifts $a,b$ existed, each inverse curve would join them by a unique geodesic for the induced metric. The curve is closed and complete, and its curvature is nonpositive since it is a complex curve in Euclidean space. The initial unit directions vary continuously with the line. Applying $DF(a)$ and normalizing gives a section of the Hopf map $S^3\to\mathbb P^1(\mathbb C)$. This is impossible already on second cohomology. For a different argument, Theorem 1.1 of the same paper uses conformal rigidity of domains in the sphere. Its Corollary 1.3 gives an algebraic criterion for an étale map, requiring connected rational pullbacks of **all** lines meeting the image.

A finite exceptional set in a pencil changes the conclusion. [Chen and Xavier, (1.1) and Theorem 2.1](#chenxav) give the bound

$$
\lvert F^{-1}(q)\rvert\le k
$$

if all but finitely many inverse lines through $q$ are connected and simply connected and each exception has at most $k$ components. Their metric hypothesis is a complete Kähler metric with negative holomorphic sectional curvature, available on Stein manifolds as explained on p. 2. The section on the punctured space of directions may now have indices at the missing points. The proof shows that exceeding the bound makes all those indices zero, which contradicts the degree of the tautological bundle. Compare the separate [algebraic pencil argument](../curves/fibers.md#chaupencil).

For the second test, [Braun, Dias and Venato-Santos, Proposition 1.8](#bdvtop) need only a polynomial submersion $P$. Each component of the chosen smooth affine fiber is then an affine line by the classification of smooth affine curves. Straighten one by the [embedding theorem](../curves/fibers.md#amline). The others are disjoint from it. The first coordinate in the straightened chart is a unit on each other line and hence is constant there. Thus the reduced fiber is a union of parallel lines. Its equation makes $P$ a polynomial in one coordinate, and absence of critical points forces degree one in that coordinate. For a Keller pair the remaining component is now linear in the other coordinate up to addition of a polynomial in the first.

In particular, the [Lê–Weber fibration condition](../curves/fibers.md#leweber) suffices. A locally trivial fibration over the contractible line has contractible fiber in this case. A submersion need not be locally trivial at infinity. For instance $P=x-x^2y$ has no critical points. The special fiber has a line and a punctured line, whereas the general fiber is a punctured line. The extra hypothesis that $P$ has a polynomial mate is substantial, as the [time form](../polynomials/exactness.md#bgrmates) illustrates.

There is a complementary test on the **target**. Let $D$ be a smooth connected hypersurface in $\mathbb C^n$, $n>1$, whose reduced defining polynomial gives a trivial fibration over a neighborhood of zero. If a local diffeomorphism from a simply connected manifold is a $d$-sheeted cover off $D$, then $d=1$ or $d$ is infinite by [Nollet, Taylor and Xavier, Theorem 1.1](#ntxsurg). In the polynomial Keller case, a full complement of sheets off such a $D$ suffices for invertibility. Their argument bounds a cut by the hypersurface and controls the topology of the complement by surgery. Smoothness and connectedness of the exceptional set alone are weaker assumptions.

## What surjectivity of an operator means

For $J(P,Q)=1$ put $D_P(h)=J(P,h)$ and let $\mathcal E$ be the space of entire functions on $\mathbb C^2$ with the topology of uniform convergence on compact sets. Compare

$$
1\in D_P(\mathbb C[x,y]),\qquad
\overline{D_P(\mathcal E)}=\mathcal E,\qquad
D_P(\mathcal E)=\mathcal E.
$$

The first holds by hypothesis. [Stein's closed image theorem](#steinclosed) identifies the last two under this polynomial Keller hypothesis. [Braun, Dias and Venato-Santos, p. 2](#bdvop) trace the density criterion to Stein in dimension two and to Krasiński and Spodzieja in higher dimension.

Choose a smooth connected general fiber $C$ of $P$, with nowhere vanishing [time form](../polynomials/exactness.md#the-form-that-measures-time) $\omega=dy/P_x=-dx/P_y$. On $C$ one has $dh=D_P(h)\omega$. Every period

$$
h\longmapsto \int_\gamma h\thinspace\omega,\qquad \gamma\subset C
$$

over a piecewise smooth closed loop is continuous on $\mathcal E$ and vanishes on the image. Density forces the vanishing of the periods of **every** polynomial multiple of $\omega$. These multiples give all regular differentials on $C$. By the [de Rham comparison for a smooth affine curve](../polynomials/exactness.md#bonnetcurve), $H^1(C,\mathbb C)=0$. The formula $2g+s-1$ for its dimension, where $s$ counts punctures, forces $C\simeq\mathbb A^1$. The second test above now applies. Conversely, in coordinates $P,Q$ the operator is $\partial_Q$ and every entire function has an entire primitive in $Q$. This argument needs the density of a linear space of functions. It does not follow from the single identity $D_P(Q)=1$. Compare the [polynomial image problem](../operators/moments.md#ewz).

**Changing to real variables.** For $G=(g_1,\ldots,g_n):\mathbb R^n\to\mathbb R^n$ set

$$
\Delta_i h=J(g_1,\ldots,g_{i-1},h,g_{i+1},\ldots,g_n).
$$

[Theorem 1.3 of Braun, Dias and Venato-Santos](#bdvop) makes bijectivity equivalent to surjectivity of $\Delta_i$ on $C^\infty(\mathbb R^n)$ for $n-1$ indices, for a smooth semialgebraic local diffeomorphism with $\mathop{\mathrm{codim}}\nolimits_{\mathbb R}S_G\ge2$. For polynomial maps the complex plane becomes $\mathbb R^4$ on splitting the variables. The [codimension condition](../curves/boundary.md#jelonek) is then automatic. One still needs three real operators. In their Lemma 2.2 a key test is whether compact arcs of integral curves with both endpoints in a fixed compact set stay in a common compact set. No whole trajectory may be trapped in a compact set either. This explains why local rectification alone gives too little.

## Two real dimensions

Let $(f,g):\mathbb R^2\to\mathbb R^2$ be $C^2$, normalized to take zero to zero, with $d=J(f,g)$ nowhere zero. Write $V_h=(h_y,-h_x)$ and $m=(f^2+g^2)/2$. [Sabatini, Theorem 2](#sabflow) proves injectivity if **one** of $V_f/d$, $V_g/d$, $V_m/d$ is complete. In the image coordinates these become translation or rotation fields. The assertion of completeness concerns their lifts for all real time. For the rotational field the proof extends the central region of the isochronous center to the whole plane. The commuting fields of Lemma 4 are only one ingredient.

[Braun, Jelonek and Michalska](#bjmspheres) give another test specific to the real plane. If the inverse images of all sufficiently large spheres under a nonconstant polynomial map $\mathbb R^2\to\mathbb R^m$ are connected, the map is proper. For a large regular radius, a connected inverse curve is a circle or a line. The first proof of Theorem 2.2 uses parity of Euler characteristics of algebraic fibers to exclude the line. Apply the parity statement to the squared norm and compare with a negative level. A circle separates by the Jordan theorem, and the polynomial map is unbounded on some line. The preimage of the smaller ball must therefore be bounded. Corollary 2.3 adds nonvanishing Jacobian for a plane diffeomorphism. The same preprint reports constant-Jacobian counterexamples to the sphere criterion in real dimensions at least three. The proof of that comparison includes computer algebra which we have not reproduced. In any case a complex plane has real dimension four.

## A vanishing cycle with a specified center

Set $J(u,v)=1$ and $(u,v)(0,0)=0$. Then

$$
H=\tfrac12(u^2+v^2)=\tfrac12(u+iv)(u-iv)
$$

has an isochronous Morse center at the origin. In the local coordinates $u,v$ the associated system is linear. The singular points of the affine zero level are exactly the common zeros of $u$ and $v$ because the two differentials are independent.

[Gavrilov, Theorem 4.1](#gaviso) gives a vanishing result on the **compact** Riemann surface of a nearby general level. It assumes a good polynomial (all fibers regular at infinity), only simple singularities and a single critical point on the indicated level, Morse and isochronous. [Dong, Theorem 1.2](#dongiso) gives a version with a unique singular point of the same type on the critical level and no zero-residue poles of the period form at infinity on nearby levels. Isochronicity without these extra hypotheses is insufficient.

Why is the condition on poles reasonable for this $H$? On a smooth level $H=t\ne0$ the time form is the pullback of $-du/v$ up to the choice of orientation. On the conic let $a=u+iv$, so $u-iv=2t/a$. The form is $-i\thinspace da/a$. On each component the map to the conic extends to a map between smooth projective curves. In a local parameter $s$, write $a=s^j b(s)$ with $b$ a unit. Then

$$
\frac{da}{a}=j\thinspace\frac{ds}{s}+\frac{db}{b}.
$$

A pole therefore has nonzero residue. This argument permits a branch at infinity to approach an ordinary point of the affine conic. There is simply no pole on such a branch.

**Where the choice of center matters.** [Gavrilov, Proposition 6.1](#gaviso) is stated as nonvanishing of the cycle for a noninjective map. In the proof on pp. 446–447 two distinct points over zero are joined first on $u+iv=0$ and then on $u-iv=0$. With connected inverse curves one can choose paths avoiding the other crossings, smooth the loop on a nearby level and intersect the vanishing cycle once. Locally the picture is $XY=2t$. A real hyperbolic arc crosses the circle $X=\sqrt{2t}\thinspace e^{i\theta}$, $Y=\sqrt{2t}\thinspace e^{-i\theta}$ transversely.

For a hypothetical noninvertible polynomial Keller map one can arrange precisely this picture at a **general** target value. Choose the value outside $S_F$ so there are several preimages, also avoiding the finitely many exceptional levels of the two prescribed linear combinations. Translate source and target. This uses [primitivity of Keller components](../curves/fibers.md) and leaves a valid example of the intersection calculation. Its critical level has several singular points.

[Dong, Corollary 1.3](#dongiso) concerns a **fixed** normalized map whose zero fiber has just one point. The last step cites Proposition 6.1. In that application the two points over zero required by the intersection argument are precisely what is missing. Noninjectivity somewhere allows translation to a different fiber, which changes the Hamiltonian and the cycle. We could not justify the transfer of the nonvanishing conclusion back to the specified center. This limits what we infer from the cited proof. It does not disprove the singleton-fiber implication.

A distinct use of Hamiltonians in [Q0086](../../cases/Q0086.md) starts with a cubic having nodal levels at $0$ and $1$. Its periods vary and satisfy

$$
c(1-c)I''+(1-2c)I'-\frac5{36}I=0.
$$

Here the reconstruction tests include conditions at infinity and a count of sheets. They do not use the singleton-fiber implication.

## Measuring when sheets meet

Instead of following one lift, prescribe data on **all** points $p_i$ over $w\notin S_F$, with $J(F)=1$. Write $\Omega_R=F^{-1}(B(w,R))$, let $V_R$ be the volume of the ball and set

$$
I_R(v)=\inf\left\lbrace\int_{\Omega_R}|h|^2:
h\text{ holomorphic},\quad h(p_i)=v_i\right\rbrace.
$$

The concavity theorem of [Guan, Mi and Yuan](#gmy) and its equality consequence yield the following application in [Q0113, Proposition 680](../../cases/Q0113.md#multi-point-extension-and-analytic-approximation).

$$
I_R(v)\le V_R\sum_i|v_i|^2.
$$

Equality holds exactly when the prescribed values agree within each connected component of $\Omega_R$. For the mechanism fix one component of $\Omega_R$ throughout and use the weight $4\log(\Vert F-w\Vert/R)$, trivial gain and no additional weight. The domains are weakly pseudoconvex, with the exhaustion $\Vert z\Vert^2+(s^2-\Vert F(z)-w\Vert^2)^{-1}$ at radius $s$. At the interpolation points the multiplier ideal is the maximal ideal by integration in the two local coordinates $F-w$.

The minimum is concave in $s^4$. On small balls it is linear by disjoint inverse branches and the mean value property. Equality at $R$ forces linearity throughout. On each component with nonzero data Corollary 1.4 gives a common minimizer, which is constant on the small inverse balls and hence constant throughout that component. Zero data pose no issue. Conversely, for constant data on a component, average any interpolant over its sheets above the ball outside $S_F$. The resulting holomorphic average extends across the exceptional curve by local square integrability. The mean value inequality gives the lower bound attained by the constant interpolant.

A path between any two lifts has bounded image. Consequently for large enough radii differing values on these lifts force strict inequality. To deduce injectivity by this route would require a reason for equality to persist as soon as some of the sheets join. A related caution about trajectories is [Q0083](../../cases/Q0083.md). There a global holomorphic time coordinate with nonzero derivative on an escape leaf can still have several sheets.

## The converse strategy via approximation

[Xavier, §10 and problem xv of §11](#xavsurvey) suggests approximating an entire local biholomorphism by **polynomial Keller maps**. Take

$$
G(z,w)=(e^z,we^{-z}).
$$

Its determinant is one and $G(0,0)=G(2\pi i,0)=(1,0)$. Take two small disjoint closed balls around the two lifts on which local inverse branches are defined near their centers. On their boundaries the distance of $G$ from $(1,0)$ has a positive minimum. Any continuous perturbation smaller there has the same nonzero local degree at that value on each ball. Thus a **single** sufficiently good polynomial approximation with everywhere constant nonzero determinant would give a counterexample. Compact approximation by unrestricted polynomials is insufficient. [Q0113](../../cases/Q0113.md) spells out the nonlinear correction needed for the determinant, and [Q0119](../../cases/Q0119.md) illustrates why high-order agreement along a chosen curve leaves room for a critical curve elsewhere.

The [dynamics of a single polynomial map](escape.md) gives another way to count coincidences. On high escaping leaves equality of times detects equality after some iterate. A [sum over the time fiber](timesums.md) shows why cancellation for a class of decaying rational functions is already decided by the first iterate.

For a pointwise disc theorem and a separate finite-cover criterion, see [lifting a coordinate disc](corner.md).

## Sources

### NXLift

Scott Nollet and Frederico Xavier. [Holomorphic injectivity and the Hopf map](https://arxiv.org/abs/math/0501196v1). Preprint, v1 (2005), Theorem 1.1 and Corollary 1.3 on p. 2, Fact 2.1 and Example 2.2 on pp. 3–4.

### ChenXav

Xiaoyang Chen and Frederico Xavier. [Finiteness of prescribed fibers of local biholomorphisms: a geometric approach](https://arxiv.org/abs/1409.4148v1). Preprint, v1 (2014), Theorem 1.1 and (1.1) on p. 1, the metric and index discussion on pp. 2–3, and Theorem 2.1 on p. 4.

### XavSurvey

Frederico Xavier. [Geometric and topological aspects of the passage from local to global invertibility](https://doi.org/10.1007/s40863-024-00482-z). São Paulo Journal of Mathematical Sciences 19 (2025), Article 10. §3, Example 6 and Theorem 3.1, §10 and §11, problem xv. Read the conjectures with the later [change in dimension three](../foundations/scope.md#afp) in mind.

### BDVTop

Francisco Braun, Luis Renato Gonçalves Dias and Jean Venato-Santos. [On Topological Approaches to the Jacobian Conjecture in ℂⁿ](https://arxiv.org/abs/1807.03782v1). Preprint, v1 (2018), Theorems 1.2 and 1.5 on pp. 2–3, Proposition 1.8 on p. 3, proof on p. 7. The second test uses the proposition about one fiber.

### NTXSurg

Scott Nollet, Laurence R. Taylor and Frederico Xavier. [Birationality of étale maps via surgery](https://arxiv.org/abs/0705.0524v2). Preprint, v2 (2007), Theorem 1.1, Corollaries 1.2–1.3, Remark 1.4 and discussion on pp. 2–4. The PDF title uses “maps” where the arXiv record uses “morphisms”.

### SteinClosed

Yosef Stein. [Linear differential operators related to the Jacobian Conjecture have a closed image](https://doi.org/10.1007/BF02796150). Journal d'Analyse Mathématique 54 (1990), 237–245. The publisher's abstract gives the full statement used here, including the space and the operator. The proof was unavailable.

### BDVOp

Francisco Braun, Luis Renato Gonçalves Dias and Jean Venato-Santos. [Surjectivity of linear operators and semialgebraic global diffeomorphisms](https://arxiv.org/abs/2110.01051v1). Preprint, v1 (2021), (1), historical discussion and Theorem 1.3 on p. 2, Lemmas 2.1–2.2 on p. 4, proof on p. 6. For the higher-dimensional density result their reference [17] is a secondary attribution.

### SabFlow

M. Sabatini. [Commutativity of flows and injectivity of nonsingular mappings](https://doi.org/10.4064/ap76-1-16). Annales Polonici Mathematici 76 (2001), conventions on p. 161, Lemmas 4–5 and Theorem 2, pp. 164–166.

### BJMSpheres

Francisco Braun, Zbigniew Jelonek and Maria Michalska. [Global invertibility of polynomial mappings and connectedness of preimages of large spheres](https://arxiv.org/abs/2610.33875v2). Preprint, v2 (October 2026), Lemma 1.1, p. 2, Theorem 2.2 and Corollary 2.3, p. 3, and Theorem 2.8, starting on p. 6. The parity result is quoted there from real algebraic geometry.

### GavIso

Lubomir Gavrilov. [Isochronicity of plane polynomial Hamiltonian systems](https://www.math.univ-toulouse.fr/~gavrilov/publications/20.pdf). Nonlinearity 10 (1997), 433–448, Definition 4, p. 436, Theorem 4.1, pp. 441–442, and Proposition 6.1 including its proof, pp. 446–447.

### DongIso

Guangfeng Dong. [Topological properties on isochronous centers of polynomial Hamiltonian differential systems](https://arxiv.org/abs/2104.12988v8). Preprint, v8 (2023), equations (1.2)–(1.3), Theorem 1.2 and Corollary 1.3, pp. 2–3, proofs on pp. 16–17. We have not independently verified the analytic continuation argument in Theorem 1.2.

### GMY

Qi’an Guan, Zhitong Mi and Zheng Yuan. [Concavity property of minimal L² integrals with Lebesgue measurable gain II](https://arxiv.org/abs/2211.00473v2). Preprint, v2 (2024), §1.1, condition (A), Definition 1.1, (1.1), Theorem 1.2 and Corollary 1.4 on pp. 2–3. The common minimizer in the corollary requires a positive finite minimum at some level.
